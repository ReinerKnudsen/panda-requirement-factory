"""No inference or real GitLab: trigger boundaries and persistent start protection."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import subprocess
import unittest
from unittest.mock import patch
from types import SimpleNamespace

SCRIPTS=Path(__file__).resolve().parents[1]/'scripts'
sys.path.insert(0,str(SCRIPTS))
import factory_dispatch as d


class Bot:
    prefix='projects/7/'
    project={'id':7,'web_url':'https://gitlab.example.test/g/p','default_branch':'main'}
    user={'id':10}
    def __init__(self):
        self.issue={'iid':1,'project_id':7,'state':'opened','labels':['RE-Eingang'],'updated_at':'version-1'}
        self.events=[{'id':2,'label':{'name':'RE-Eingang'},'action':'add','user':{'id':20},'created_at':'2026-12-15T12:00:00Z'}]
    def call(self,method,endpoint):
        assert method=='GET'
        return self.events if 'resource_label_events' in endpoint else [self.issue]
    def show(self,iid):return self.issue
    def issue_path(self,iid):return self.prefix+f'issues/{iid}'
    def phase(self,iid,name,expected):
        assert expected==self.issue['updated_at']
        self.issue['labels']=[name]


class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'journal.sqlite3';self.bot=Bot()
        self.start='2026-12-15T11:00:00+00:00'

    def test_human_label_add_after_enabling_is_candidate(self):
        self.assertEqual(list(d.candidates(self.bot,self.start)),[(1,2)])

    def test_existing_labels_not_replayed(self):
        self.assertEqual(list(d.candidates(self.bot,'2026-12-15T13:00:00+00:00')),[])

    def test_bot_add_and_removed_label_do_not_start(self):
        self.bot.events[0]['user']['id']=10
        self.assertEqual(list(d.candidates(self.bot,self.start)),[])
        self.bot.events[0]['user']['id']=20;self.bot.events[0]['action']='remove'
        self.assertEqual(list(d.candidates(self.bot,self.start)),[])

    def test_latest_remove_wins_even_with_stale_issue_list(self):
        self.bot.events.append(dict(self.bot.events[0],id=3,action='remove'))
        self.assertEqual(list(d.candidates(self.bot,self.start)),[])

    def test_conflicting_phases_are_not_guessed(self):
        self.bot.issue['labels'].append('RE-Analyse')
        self.assertEqual(list(d.candidates(self.bot,self.start)),[])

    def test_design_and_qs_block_accidental_analysis_start(self):
        for phase in ('RE-Design','RE-QS'):
            self.bot.issue['labels']=['RE-Eingang',phase]
            self.assertEqual(list(d.candidates(self.bot,self.start)),[])

    def test_issue_and_work_item_routes_have_same_identity(self):
        base=self.bot.project['web_url']
        for route in ('issues','work_items'):
            self.assertTrue(d.same_issue(base+f'/-/{route}/1',base,1))
            self.assertTrue(d.same_issue(base+f'/-/{route}/1/?view=details#note_3',base,1))

    def test_other_project_host_or_iid_not_the_same_issue(self):
        base=self.bot.project['web_url']
        for url in (base+'/-/issues/2',base+'other/-/issues/1','https://other.invalid/g/p/-/issues/1','http://[invalid'):
            self.assertFalse(d.same_issue(url,base,1))

    def test_foreign_project_rejected(self):
        self.bot.issue['project_id']=8
        with self.assertRaises(ValueError):list(d.candidates(self.bot,self.start))

    def test_no_second_automatic_round_even_for_new_event(self):
        d.setup(self.path,'https://gitlab.example.test/g/p')
        self.assertTrue(d.reserve(self.path,1,2))
        d.job_state(self.path,1,'waiting','run-id')
        self.assertFalse(d.reserve(self.path,1,3))

    def test_restart_preserves_enable_time_and_reservation(self):
        old=d.setup(self.path,'https://gitlab.example.test/g/p')
        d.reserve(self.path,1,2)
        self.assertEqual(d.setup(self.path,old['url'])['enabled_at'],old['enabled_at'])
        self.assertFalse(d.reserve(self.path,1,2))
        with self.assertRaises(ValueError):d.setup(self.path,'https://gitlab.example.test/g/other')

    def test_one_local_watcher_at_a_time(self):
        d.setup(self.path,'https://gitlab.example.test/g/p')
        with d.single_dispatcher(self.path):
            with self.assertRaises(OSError):
                with d.single_dispatcher(self.path):pass

    def test_failed_preparation_visible_and_no_automatic_retry(self):
        d.setup(self.path,self.bot.project['web_url']);d.reserve(self.path,1,2)
        with patch.object(d.subprocess,'run',side_effect=OSError('synthetic')):
            d.launch(self.path,self.bot,1,2,Path(self.temp.name),Path('/helper.py'),Path(self.temp.name)/'trees')
        data=d.activity.snapshot(self.path)
        self.assertEqual(data['runs'][0]['status'],'cancelled')
        self.assertFalse(d.reserve(self.path,1,2))

    def test_isolated_branch_and_explicit_wait_survive_process_exit(self):
        origin=Path(self.temp.name)/'origin';origin.mkdir()
        def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.PIPE)
        git(origin,'init','-b','main')
        git(origin,'-c','user.name=Test','-c','user.email=test@example.test','commit','--allow-empty','-m','Initial')
        root=Path(self.temp.name)/'project'
        subprocess.check_call(['git','clone','-q',str(origin),str(root)])
        d.setup(self.path,self.bot.project['web_url']);d.reserve(self.path,1,2)
        seen={}
        test=self
        class FakeProcess:
            returncode=0
            def communicate(self,prompt):
                seen['prompt']=prompt.decode()
                row=d.activity.snapshot(test.path)['runs'][0]
                d.activity.change(test.path,row['id'],'waiting','Antwort im Issue benötigt')
            def poll(self):return 0
        def start(command,**kwargs):seen['command']=command;return FakeProcess()
        with patch.object(d,'start_process',side_effect=start):
            d.launch(self.path,self.bot,1,2,root,Path('/helper.py'),Path(self.temp.name)/'trees')
        row=d.activity.snapshot(self.path)['runs'][0]
        self.assertEqual(row['status'],'waiting')
        self.assertEqual(self.bot.issue['labels'],['RE-Analyse'])
        self.assertNotEqual(row['workspace'],str(root))
        self.assertIn('codex/re-feature-1-2',git(Path(row['workspace']),'branch','--show-current').decode())
        self.assertIn('--approve-for-me',seen['command'])
        self.assertNotIn('--dangerously-bypass-approvals-and-sandbox',seen['command'])
        self.assertIn('starte selbst keine',seen['prompt'])
        self.assertEqual(git(root,'status','--porcelain'),b'')

    def test_separate_credential_checkout_is_explicit_and_both_remotes_checked(self):
        root=Path(self.temp.name)/'project';creds=Path(self.temp.name)/'bot'
        seen=[]
        helper=SimpleNamespace(project_location=lambda url:None,local_token=lambda p:seen.append(p) or 'synthetic',
                               Analyst=lambda url,token:self.bot,AccessError=ValueError)
        with patch.object(d,'load_helper',return_value=helper),patch.object(d.activity,'location',return_value=self.path),patch.object(d.subprocess,'check_output',return_value=self.bot.project['web_url']) as remote:
            code=d.main(['--project-root',str(root),'--credential-root',str(creds),'--project-url',self.bot.project['web_url'],'--analyst-helper','/helper.py','init'])
        self.assertEqual(code,0)
        self.assertEqual(seen,[creds.resolve()])
        self.assertEqual({call.args[0][2] for call in remote.call_args_list},{str(root.resolve()),str(creds.resolve())})


    def test_factory_source_json_replaces_url_and_helper_arguments(self):
        root=Path(self.temp.name)/'project'
        common,config,_=d.source_package()
        cfg=config.build('https://linear.app/acme/team/MAT',repository='https://github.com/acme/webshop')
        opened=[]
        registry=SimpleNamespace(open_source=lambda checkout,given:opened.append((checkout,given)) or (given,self.bot))
        with patch.object(d,'source_package',return_value=(common,SimpleNamespace(load=lambda r:cfg),registry)),\
             patch.object(d.activity,'location',return_value=self.path),\
             patch.object(d.subprocess,'check_output',return_value='https://github.com/acme/webshop.git'):
            code=d.main(['--project-root',str(root),'init'])
        self.assertEqual(code,0)
        self.assertEqual(opened,[(root.resolve(),cfg)])
        with patch.object(d.activity,'location',return_value=self.path):
            self.assertEqual(d.main(['--project-root',str(root),'--project-url','https://x.test/a/b','init']),2)

    def test_prompt_names_only_the_checkout_when_the_source_comes_from_config(self):
        origin=Path(self.temp.name)/'origin';origin.mkdir()
        def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.PIPE)
        git(origin,'init','-b','main')
        git(origin,'-c','user.name=Test','-c','user.email=test@example.test','commit','--allow-empty','-m','Initial')
        root=Path(self.temp.name)/'project'
        subprocess.check_call(['git','clone','-q',str(origin),str(root)])
        d.setup(self.path,self.bot.project['web_url']);d.reserve(self.path,1,2)
        seen={}
        class FakeProcess:
            returncode=0
            def communicate(self,prompt):seen['prompt']=prompt.decode()
            def poll(self):return 0
        with patch.object(d,'start_process',return_value=FakeProcess()):
            d.launch(self.path,self.bot,1,2,root,Path('/analyst_source.py'),Path(self.temp.name)/'trees',from_config=True)
        self.assertIn('/analyst_source.py mit --project-root',seen['prompt'])
        self.assertNotIn('--project-url',seen['prompt'])

    def test_run_starts_exactly_the_named_issue_once(self):
        started=[];d.setup(self.path,self.bot.project['web_url'])
        answer=d.run_once(self.path,self.bot,1,lambda iid,event:started.append((iid,event)) or True)
        self.assertEqual(answer,{'issue':1,'started':True,'event':2,'ok':True})
        self.assertEqual(started,[(1,2)])
        again=d.run_once(self.path,self.bot,1,lambda iid,event:started.append((iid,event)))
        self.assertFalse(again['started']);self.assertEqual(len(started),1)

    def test_run_ignores_enable_time_but_not_who_set_the_label(self):
        # Old event: the label event is the trigger, so it still counts ...
        self.bot.events[0]['created_at']='2020-01-01T00:00:00Z'
        d.setup(self.path,self.bot.project['web_url'])
        self.assertTrue(d.run_once(self.path,self.bot,1,lambda i,e:True)['started'])
        # ... but a label set by the bot itself never starts a run.
        other=Bot();other.events[0]['user']={'id':10}
        path=Path(self.temp.name)/'other.sqlite3';d.setup(path,other.project['web_url'])
        self.assertFalse(d.run_once(path,other,1,lambda i,e:self.fail('started'))['started'])

    def test_check_decides_without_starting_or_reserving(self):
        d.setup(self.path,self.bot.project['web_url'])
        self.assertTrue(d.run_once(self.path,self.bot,1,lambda i,e:self.fail('started'),check=True)['would_start'])
        self.assertTrue(d.reserve(self.path,1,2))

    def test_run_needs_issue_and_issue_needs_run(self):
        with patch.object(d.activity,'location',return_value=self.path):
            self.assertEqual(d.main(['--project-root',self.temp.name,'run']),2)
            self.assertEqual(d.main(['--project-root',self.temp.name,'--issue','1','scan']),2)

    def test_claude_engine_gets_its_own_branch_and_command(self):
        origin=Path(self.temp.name)/'origin';origin.mkdir()
        def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.PIPE)
        git(origin,'init','-b','main')
        git(origin,'-c','user.name=Test','-c','user.email=test@example.test','commit','--allow-empty','-m','Initial')
        root=Path(self.temp.name)/'project'
        subprocess.check_call(['git','clone','-q',str(origin),str(root)])
        d.setup(self.path,self.bot.project['web_url']);d.reserve(self.path,1,2)
        seen={}
        class FakeProcess:
            returncode=0
            def communicate(self,prompt):seen['prompt']=prompt.decode()
            def poll(self):return 0
        def start(command,**kwargs):seen.update(command=command,cwd=kwargs['cwd']);return FakeProcess()
        with patch.object(d,'start_process',side_effect=start):
            ok=d.launch(self.path,self.bot,1,2,root,Path('/analyst_source.py'),Path(self.temp.name)/'trees',
                        from_config=True,engine='claude')
        self.assertTrue(ok)
        row=d.activity.snapshot(self.path)['runs'][0]
        self.assertIn('claude/re-feature-1-2',git(Path(row['workspace']),'branch','--show-current').decode())
        self.assertEqual(seen['command'][:2],['claude','-p'])
        self.assertEqual(seen['cwd'],row['workspace'])
        self.assertIn('use-analyst/SKILL.md',seen['prompt'])

    def answering(self,comments,labels=('RE-Analyse',)):
        from factory_source.model import Actor,Contribution
        me=Actor(id='10',name='bot',kind='bot',is_self=True);re_=Actor(id='20',name='re',kind='human',is_self=False)
        self.bot.issue['labels']=list(labels)
        self.bot.contributions=lambda iid:[Contribution(id=str(i),author=me if who=='bot' else re_,created_at=f'2026-12-18T20:0{i}:00Z',
                                                        body=body,question_ids=[q for q in ['F1.1','F1.2'] if body.startswith(q)])
                                           for i,(who,body) in enumerate(comments)]

    def test_answer_with_question_id_starts_follow_up(self):
        self.answering([('bot','F1.1: Wer?'),('re','F1.1: Die Disposition.')])
        started=[]
        answer=d.answer_once(self.bot,1,lambda iid,event:started.append((iid,event)) or True)
        self.assertEqual((answer['started'],started),(True,[(1,'1')]))

    def test_no_follow_up_without_new_answer_or_outside_analysis(self):
        self.answering([('re','F1.1: Die Disposition.'),('bot','Danke, eingearbeitet.')])
        self.assertFalse(d.answer_once(self.bot,1,lambda i,e:self.fail('started'))['started'])
        self.answering([('bot','F1.1: Wer?'),('re','Nur ein Kommentar ohne ID')])
        self.assertFalse(d.answer_once(self.bot,1,lambda i,e:self.fail('started'))['started'])
        self.answering([('bot','F1.1: Wer?'),('re','F1.1: Die Disposition.')],labels=('RE-Design',))
        self.assertFalse(d.answer_once(self.bot,1,lambda i,e:self.fail('started'))['started'])

    def test_follow_up_continues_on_the_branch_of_the_earlier_round(self):
        origin=Path(self.temp.name)/'origin';origin.mkdir()
        def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.PIPE)
        git(origin,'init','-b','main')
        git(origin,'-c','user.name=Test','-c','user.email=test@example.test','commit','--allow-empty','-m','Initial')
        git(origin,'branch','claude/re-feature-1-2')
        root=Path(self.temp.name)/'project'
        subprocess.check_call(['git','clone','-q',str(origin),str(root)])
        d.setup(self.path,self.bot.project['web_url'])
        self.bot.issue['labels']=['RE-Analyse']
        seen={}
        class FakeProcess:
            returncode=0
            def communicate(self,prompt):seen['prompt']=prompt.decode()
            def poll(self):return 0
        self.bot.phase=lambda *a:self.fail('phase must not change')
        with patch.object(d,'start_process',return_value=FakeProcess()):
            ok=d.launch(self.path,self.bot,1,'77',root,Path('/analyst_source.py'),Path(self.temp.name)/'trees',
                        from_config=True,engine='claude',follow_up=True)
        self.assertTrue(ok)
        row=d.activity.snapshot(self.path)['runs'][0]
        self.assertEqual(git(Path(row['workspace']),'branch','--show-current').decode().strip(),'claude/re-feature-1-2')
        self.assertIn('Fortsetzung der Analyse',seen['prompt'])

if __name__=='__main__':unittest.main()
