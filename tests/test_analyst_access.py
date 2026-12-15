"""Bot access tests with synthetic credentials and mocked GitLab transport."""
import contextlib
import importlib.util
import io
from pathlib import Path
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'.agents/skills/use-analyst/scripts/analyst_gitlab.py'
spec=importlib.util.spec_from_file_location('analyst_access',SCRIPT)
access=importlib.util.module_from_spec(spec)
spec.loader.exec_module(access)
TOKEN='synthetic-bot-credential'
URL='https://gitlab.example.test/team/requirements'


class Fake:
    def __init__(self,bot=True,username='project_42_bot_random',path='team/requirements'):
        self.calls=[]
        self.bot,self.username,self.path=bot,username,path
    def __call__(self,method,endpoint,payload=None):
        self.calls.append((method,endpoint,payload))
        if endpoint=='user':return {'id':7,'bot':self.bot,'username':self.username,'name':'RE-Analyst'}
        if endpoint=='projects/team%2Frequirements':return {'id':42,'path_with_namespace':self.path}
        if '/notes?' in endpoint:return [{'id':n} for n in range(100)]
        return {'updated_at':'version-1','description':'Vorhandener Entwurf'}


class AccessTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        subprocess.run(['git','init','-b','main',str(self.root)],check=True,capture_output=True)
        (self.root/'.gitignore').write_text('.env.analyst\n')
        self.secret=self.root/'.env.analyst'
        self.secret.write_text('GITLAB_ANALYST_TOKEN='+TOKEN+'\n')
        self.secret.chmod(0o600)

    def test_literal_file_is_loaded_without_shell_or_environment_changes(self):
        self.secret.write_text('GITLAB_ANALYST_TOKEN="'+TOKEN+'"\n$(touch should-not-exist)\n')
        with patch.dict(os.environ,{'GITLAB_TOKEN':'human-credential'}):
            self.assertEqual(access.local_token(self.root),TOKEN)
            self.assertEqual(os.environ['GITLAB_TOKEN'],'human-credential')
        self.assertFalse((self.root/'should-not-exist').exists())

    def test_missing_token_never_uses_personal_credentials(self):
        self.secret.write_text('OTHER_VALUE=value\n')
        with patch.dict(os.environ,{'GITLAB_TOKEN':'human-credential'}):
            with self.assertRaises(access.AccessError):access.local_token(self.root)

    def test_phase_switch_preserves_other_labels_and_removes_previous_phase(self):
        fake=Fake()
        def transport(method,endpoint,payload=None):
            value=fake(method,endpoint,payload)
            if method=='GET' and endpoint.endswith('/issues/1'):
                value['labels']=['RE-Analyse','Fachthema']
            return value
        bot=access.Analyst(URL,TOKEN,transport)
        bot.phase(1,'RE-Design','version-1')
        self.assertEqual(fake.calls[-1],('PUT','projects/42/issues/1',{'add_labels':'RE-Design','remove_labels':'RE-Analyse'}))
        self.assertNotIn('Fachthema',fake.calls[-1][2]['remove_labels'])

    def test_phase_switch_rejects_stale_or_unknown_target(self):
        fake=Fake();bot=access.Analyst(URL,TOKEN,fake)
        with self.assertRaises(access.AccessError):bot.phase(1,'RE-QS','old-version')
        with self.assertRaises(access.AccessError):bot.phase(1,'invented','version-1')
        self.assertFalse(any(c[0]=='PUT' for c in fake.calls))

    def test_tracked_or_unignored_secret_is_refused(self):
        subprocess.run(['git','-C',str(self.root),'add','-f','.env.analyst'],check=True,capture_output=True)
        with self.assertRaises(access.AccessError):access.local_token(self.root)
        subprocess.run(['git','-C',str(self.root),'rm','--cached','.env.analyst'],check=True,capture_output=True)
        (self.root/'.gitignore').write_text('')
        with self.assertRaises(access.AccessError):access.local_token(self.root)

    def test_duplicate_or_empty_token_is_refused(self):
        for text in ('GITLAB_ANALYST_TOKEN=\n',f'GITLAB_ANALYST_TOKEN={TOKEN}\nGITLAB_ANALYST_TOKEN=other\n'):
            self.secret.write_text(text)
            with self.assertRaises(access.AccessError):access.local_token(self.root)

    @unittest.skipUnless(os.name=='posix','POSIX file modes')
    def test_broad_file_permissions_are_refused(self):
        self.secret.chmod(0o644)
        with self.assertRaises(access.AccessError):access.local_token(self.root)

    def test_human_or_foreign_project_bot_is_refused(self):
        for fake in (Fake(bot=False,username='human'),Fake(username='project_999_bot_random'),Fake(path='other/project')):
            with self.assertRaises(access.AccessError):access.Analyst(URL,TOKEN,fake)
            self.assertFalse(any(method!='GET' for method,_,_ in fake.calls))

    def test_comment_and_description_use_only_the_resolved_project(self):
        fake=Fake();bot=access.Analyst(URL,TOKEN,fake)
        bot.write(3,'comment','Beauftragter Beitrag')
        self.assertEqual(fake.calls[-1],('POST','projects/42/issues/3/notes',{'body':'Beauftragter Beitrag'}))
        bot.write(3,'describe','Neuer Entwurf','version-1')
        self.assertEqual(fake.calls[-1],('PUT','projects/42/issues/3',{'description':'Neuer Entwurf'}))

    def test_secret_in_comment_and_stale_description_are_refused(self):
        fake=Fake();bot=access.Analyst(URL,TOKEN,fake)
        for kind,body,expected in [('comment',TOKEN,None),('describe','Entwurf','old-version')]:
            with self.assertRaises(access.AccessError):bot.write(3,kind,body,expected)
        self.assertFalse(any(method in ('POST','PUT') for method,_,_ in fake.calls))

    def test_other_labels_are_not_replaced_and_pagination_is_visible(self):
        fake=Fake();bot=access.Analyst(URL,TOKEN,fake)
        bot.labels(3,['RE-Analyse'],['RE-Eingang'])
        self.assertEqual(fake.calls[-1][2],{'add_labels':'RE-Analyse','remove_labels':'RE-Eingang'})
        self.assertTrue(bot.comments(3)['may_have_more'])
        self.assertFalse(bot.check()['write_access_verified'])

    def test_cross_host_redirect_is_rejected(self):
        with self.assertRaises(access.AccessError):
            access.NoRedirect().redirect_request(None,None,302,'redirect',{},'https://other.example.test')

    def test_transport_uses_header_and_sanitizes_errors(self):
        transport=access.Transport('https://gitlab.example.test',TOKEN)
        class Reject:
            def open(inner,request,timeout):
                self.assertEqual(request.get_header('Private-token'),TOKEN)
                raise HTTPError(request.full_url,401,TOKEN,None,None)
        transport.opener=Reject()
        with self.assertRaises(access.AccessError) as caught:transport('GET','user')
        self.assertNotIn(TOKEN,str(caught.exception))

    def test_cli_check_keeps_secret_out_of_output(self):
        output=io.StringIO()
        with patch.object(access,'Transport',return_value=Fake()),contextlib.redirect_stdout(output):
            status=access.main(['--project-root',str(self.root),'--project-url',URL,'check'])
        self.assertEqual(status,0)
        self.assertNotIn(TOKEN,output.getvalue())
        self.assertIn('RE-Analyst',output.getvalue())

    def test_windows_utf8_bom_comment_is_read_without_bom(self):
        body=self.root/'comment.md';body.write_bytes(b'\xef\xbb\xbf'+ 'Fachliche Übergabe'.encode('utf-8'))
        fake=Fake();output=io.StringIO()
        with patch.object(access,'Transport',return_value=fake),contextlib.redirect_stdout(output):
            status=access.main(['--project-root',str(self.root),'--project-url',URL,'comment','3','--body-file',str(body)])
        self.assertEqual(status,0)
        self.assertEqual(fake.calls[-1][2],{'body':'Fachliche Übergabe'})

    def test_url_credentials_and_insecure_urls_are_refused(self):
        for value in ('http://gitlab.example.test/team/project','https://user:secret@gitlab.example.test/team/project','https://gitlab.example.test/team/project?token=secret'):
            with self.assertRaises(access.AccessError):access.project_location(value)


if __name__=='__main__':unittest.main()
