"""Linear helper tests with synthetic credentials and a mocked GraphQL transport."""
import contextlib
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'.agents/skills/use-analyst/scripts/analyst_linear.py'
spec=importlib.util.spec_from_file_location('analyst_linear',SCRIPT)
linear=importlib.util.module_from_spec(spec)
spec.loader.exec_module(linear)
sys.path.insert(0,str(ROOT/'scripts'))
import factory_dispatch as dispatch

TOKEN='synthetic-linear-credential'
URL='https://linear.app/acme/team/SLE'
LABELS={'RE-Eingang':'l-in','RE-Analyse':'l-an','RE-QS':'l-qs'}


def raw_issue(**changes):
    issue={'id':'uuid-12','identifier':'SLE-12','number':12,'title':'Feature','description':'Entwurf',
           'url':'https://linear.app/acme/issue/SLE-12/feature','updatedAt':'2026-12-17T10:00:00.000Z',
           'completedAt':None,'canceledAt':None,'archivedAt':None,'team':{'key':'SLE'},
           'labels':{'nodes':[{'id':'l-in','name':'RE-Eingang'},{'id':'x','name':'Kunde'}]}}
    issue.update(changes)
    return issue


class Fake:
    """Answers by the first GraphQL field the query asks for."""
    def __init__(self,app=True,workspace='acme'):
        self.app,self.workspace=app,workspace
        self.issue=raw_issue()
        self.history=[{'id':'h-1','createdAt':'2026-12-17T09:00:00.000Z','addedLabelIds':['l-in'],
                       'removedLabelIds':[],'actor':{'id':'human','app':False},'botActor':None}]
        self.calls=[]
    def __call__(self,query,variables=None):
        self.calls.append((query,variables))
        if 'viewer' in query:
            return {'viewer':{'id':'app-user','name':'RE-Analyst','displayName':'re-analyst','app':self.app},
                    'organization':{'urlKey':self.workspace},'teams':{'nodes':[{'id':'t','key':'SLE','name':'Sleepy'}]}}
        if 'issueLabels' in query:
            nodes=[{'id':i,'name':n,'isGroup':False,'team':{'key':'SLE'}} for n,i in LABELS.items() if n in variables['names']]
            return {'issueLabels':{'nodes':nodes,'pageInfo':{'hasNextPage':False}}}
        if 'commentCreate' in query:
            return {'commentCreate':{'success':True,'comment':{'id':'c-1','url':'u'}}}
        if 'issueUpdate' in query:
            return {'issueUpdate':{'success':True,'issue':self.issue}}
        if 'issues(' in query:
            return {'issues':{'nodes':[self.issue],'pageInfo':{'hasNextPage':False}}}
        if 'history(' in query:
            return {'issue':{'history':{'nodes':self.history,'pageInfo':{'hasNextPage':False}}}}
        if 'comments(' in query:
            return {'issue':{'team':{'key':'SLE'},'comments':{'nodes':[{'id':'c','createdAt':'2026-12-17T09:00:00Z'}],
                                                              'pageInfo':{'hasNextPage':False}}}}
        return {'issue':self.issue}


class LinearHelperTests(unittest.TestCase):
    def setUp(self):
        self.fake=Fake();self.bot=linear.Analyst(URL,TOKEN,self.fake)

    def test_only_team_urls_accepted(self):
        self.assertEqual(linear.project_location(URL),('acme','SLE'))
        for url in ('http://linear.app/acme/team/SLE','https://linear.app/acme/team/SLE/all',
                    'https://user:pw@linear.app/acme/team/SLE','https://evil.test/acme/team/SLE',
                    'https://linear.app/acme/project/SLE'):
            with self.assertRaises(linear.AccessError):linear.project_location(url)

    def test_personal_account_and_foreign_workspace_rejected(self):
        with self.assertRaises(linear.AccessError):linear.Analyst(URL,TOKEN,Fake(app=False))
        with self.assertRaises(linear.AccessError):linear.Analyst(URL,TOKEN,Fake(workspace='other'))

    def test_show_has_gitlab_like_shape(self):
        issue=self.bot.show(12)
        self.assertEqual((issue['iid'],issue['state'],issue['labels']),(12,'opened',['RE-Eingang','Kunde']))
        self.assertEqual(self.fake.calls[-1][1],{'id':'SLE-12'})

    def test_issue_of_other_team_refused(self):
        self.fake.issue=raw_issue(team={'key':'MAT'})
        with self.assertRaises(linear.AccessError):self.bot.show(12)

    def test_describe_needs_current_version(self):
        with self.assertRaises(linear.AccessError):self.bot.write(12,'describe','Neu','stale')
        self.bot.write(12,'describe','Neu',self.fake.issue['updatedAt'])
        self.assertEqual(self.fake.calls[-1][1],{'id':'uuid-12','input':{'description':'Neu'}})

    def test_token_never_posted(self):
        with self.assertRaises(linear.AccessError):self.bot.write(12,'comment','x '+TOKEN,None)
        self.assertFalse(any('commentCreate' in q for q,_ in self.fake.calls))

    def test_phase_swaps_only_re_labels(self):
        self.bot.phase(12,'RE-Analyse',self.fake.issue['updatedAt'])
        self.assertEqual(self.fake.calls[-1][1]['input'],{'addedLabelIds':['l-an'],'removedLabelIds':['l-in']})

    def test_human_label_add_after_enabling_is_candidate(self):
        self.assertEqual(list(self.bot.candidates('2026-12-17T08:00:00+00:00')),[(12,'h-1')])
        self.assertEqual(list(self.bot.candidates('2026-12-17T10:00:00+00:00')),[])

    def test_app_automation_and_removal_do_not_start(self):
        for change in ({'actor':{'id':'app-user','app':True}},{'actor':None,'botActor':{'id':'b'}},
                       {'addedLabelIds':[],'removedLabelIds':['l-in']}):
            self.fake.history=[dict(self.fake.history[0],**change)]
            self.assertEqual(list(self.bot.candidates('2026-12-17T08:00:00+00:00')),[])

    def test_label_set_at_creation_counts_as_entry_event(self):
        # Linear writes no history entry for labels given when the issue is created.
        self.fake.history=[]
        self.fake.issue.update(createdAt='2026-12-17T09:00:00.000Z',creator={'id':'human','app':False})
        self.assertEqual(list(self.bot.candidates('2026-12-17T08:00:00+00:00')),[(12,'uuid-12')])
        self.assertEqual(list(self.bot.candidates('2026-12-17T10:00:00+00:00')),[])
        self.fake.issue['creator']={'id':'app-user','app':True}
        self.assertEqual(list(self.bot.candidates('2026-12-17T08:00:00+00:00')),[])

    def test_conflicting_phases_are_not_guessed(self):
        self.fake.issue['labels']['nodes'].append({'id':'l-qs','name':'RE-QS'})
        self.assertEqual(list(self.bot.candidates('2026-12-17T08:00:00+00:00')),[])

    def test_dispatcher_uses_linear_identity(self):
        self.assertEqual(list(dispatch.candidates(self.bot,'2026-12-17T08:00:00+00:00')),[(12,'h-1')])
        self.assertEqual(dispatch.issue_url(self.bot,12),'https://linear.app/acme/issue/SLE-12')
        self.assertTrue(dispatch.known_issue(self.bot,'https://linear.app/acme/issue/SLE-12/feature',12))
        self.assertFalse(dispatch.known_issue(self.bot,'https://linear.app/acme/issue/SLE-1',12))
        self.assertFalse(dispatch.known_issue(self.bot,'https://linear.app/other/issue/SLE-12',12))

    def test_default_branch_comes_from_checkout(self):
        with tempfile.TemporaryDirectory() as temp:
            origin,root=Path(temp)/'origin',Path(temp)/'project'
            subprocess.run(['git','init','-q','-b','trunk',str(origin)],check=True)
            subprocess.run(['git','-C',str(origin),'-c','user.name=T','-c','user.email=t@example.test','commit','-q','--allow-empty','-m','x'],check=True)
            subprocess.run(['git','clone','-q',str(origin),str(root)],check=True)
            self.assertEqual(dispatch.default_branch(self.bot,root),'trunk')

    def test_cli_reads_linear_token_and_hides_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            subprocess.run(['git','init','-b','main',str(root)],check=True,capture_output=True)
            (root/'.gitignore').write_text('.env.analyst\n')
            secret=root/'.env.analyst';secret.write_text('LINEAR_ANALYST_TOKEN='+TOKEN+'\n');secret.chmod(0o600)
            self.assertEqual(linear.local_token(root),TOKEN)
            output=io.StringIO()
            with patch.object(linear,'Transport',return_value=Fake()),contextlib.redirect_stdout(output):
                code=linear.main(['--project-root',str(root),'--project-url',URL,'show','12'])
            self.assertEqual(code,0)
            self.assertNotIn(TOKEN,output.getvalue())
            self.assertIn('SLE-12',output.getvalue())


if __name__=='__main__':unittest.main()
