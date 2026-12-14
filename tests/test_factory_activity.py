"""Activity journal behavior, concurrent worktrees, process tracking and HTTP boundaries."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import importlib.util
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('activity', ROOT/'scripts/factory_activity.py')
activity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)


class ActivityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)/'data/activity.sqlite3'

    def create(self, **kw):
        return activity.create(self.path, role='Designer', title='Beispielauftrag', input_ref='commit:example', **kw)

    def test_explicit_states_and_unchanged_history(self):
        r = self.create()
        activity.change(self.path, r['id'], 'running')
        activity.change(self.path, r['id'], 'waiting', 'Antwort auf Q-01 im Arbeits-Issue')
        activity.change(self.path, r['id'], 'running')
        activity.change(self.path, r['id'], 'completed', result='entwurf.md')
        data = activity.snapshot(self.path)
        self.assertEqual([e['status'] for e in data['events']], ['queued','running','waiting','running','completed'])
        self.assertEqual(data['runs'][0]['result'], 'entwurf.md')
        with self.assertRaises(ValueError):
            activity.change(self.path, r['id'], 'running')

    def test_missing_context_and_missing_consequences_rejected(self):
        with self.assertRaises(ValueError):
            activity.create(self.path, role='Designer', title='Auftrag', input_ref='')
        r = self.create()
        with self.assertRaises(ValueError):activity.change(self.path, r['id'], 'completed', result='draft.md')
        activity.change(self.path, r['id'], 'running')
        for state in ('waiting','completed','failed','cancelled'):
            with self.assertRaises(ValueError):activity.change(self.path, r['id'], state)
        self.assertEqual(len(activity.snapshot(self.path)['events']), 2)

    def test_heartbeat_does_not_inflate_timeline_or_resume_waiting(self):
        r=self.create();activity.change(self.path,r['id'],'running')
        for _ in range(3):activity.heartbeat(self.path,r['id'])
        self.assertEqual(len(activity.snapshot(self.path)['events']),2)
        activity.change(self.path,r['id'],'waiting','Rückfrage')
        with self.assertRaises(ValueError):activity.heartbeat(self.path,r['id'])
        self.assertEqual(activity.snapshot(self.path)['runs'][0]['status'],'waiting')

    def test_stale_is_uncertain_not_an_automatic_failure(self):
        r=self.create();activity.change(self.path,r['id'],'running')
        old=(datetime.now(timezone.utc)-timedelta(minutes=4)).isoformat()
        with sqlite3.connect(self.path) as con:con.execute('UPDATE runs SET heartbeat_at=?',(old,))
        data=activity.snapshot(self.path)
        self.assertTrue(data['runs'][0]['stale'])
        self.assertEqual(data['runs'][0]['status'],'running')
        activity.heartbeat(self.path,r['id'])
        self.assertFalse(activity.snapshot(self.path)['runs'][0]['stale'])

    def test_concurrent_events_preserved_and_version_checked(self):
        runs=[self.create() for _ in range(10)]
        with ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(lambda r:activity.change(self.path,r['id'],'running'),runs))
        self.assertEqual(len(activity.snapshot(self.path)['events']),20)
        with self.assertRaises(ValueError):
            activity.change(self.path,runs[0]['id'],'waiting','Antwort',expected_version=1)

    def test_process_exit_recorded_without_capturing_command_output(self):
        r=self.create()
        self.assertEqual(activity.track(self.path,r['id'],[sys.executable,'-c','pass'],'draft.md',.01),0)
        self.assertEqual(activity.snapshot(self.path)['runs'][0]['status'],'completed')
        r=self.create()
        self.assertEqual(activity.track(self.path,r['id'],[sys.executable,'-c','raise SystemExit(4)'],'draft.md'),4)
        self.assertEqual(activity.snapshot(self.path)['runs'][0]['status'],'failed')

    def test_missing_process_is_a_visible_failed_run(self):
        r=self.create()
        self.assertEqual(activity.track(self.path,r['id'],[str(Path(self.temp.name)/'missing')],'draft.md'),127)
        self.assertEqual(activity.snapshot(self.path)['runs'][0]['status'],'failed')

    def test_worktrees_share_journal_but_other_projects_do_not(self):
        repo=Path(self.temp.name)/'repo';repo.mkdir()
        def git(*args):return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.PIPE)
        git('init','-b','main');git('-c','user.name=Test','-c','user.email=test@example.test','commit','--allow-empty','-m','Initial')
        wt=Path(self.temp.name)/'worktree';git('worktree','add','-b','designer',str(wt))
        self.assertEqual(activity.location(repo),activity.location(wt))
        r=activity.create(activity.location(repo),role='Analyst',title='Fragen klären',input_ref='HEAD')
        self.assertEqual(activity.snapshot(activity.location(wt))['runs'][0]['id'],r['id'])
        other=Path(self.temp.name)/'other';other.mkdir()
        subprocess.check_call(['git','-C',str(other),'init','-q'])
        self.assertNotEqual(activity.location(repo),activity.location(other))
        self.assertEqual(git('status','--porcelain'),b'')

    def test_readonly_http_live_updates_and_host_origin_checks(self):
        r=self.create()
        httpd=activity.server(self.path,0)
        thread=threading.Thread(target=httpd.serve_forever,daemon=True);thread.start()
        self.addCleanup(httpd.server_close);self.addCleanup(httpd.shutdown)
        base=f'http://127.0.0.1:{httpd.server_port}'
        with urlopen(base) as response:
            self.assertIn(b'Timeline',response.read())
            self.assertIn("frame-ancestors 'none'",response.headers['Content-Security-Policy'])
        activity.change(self.path,r['id'],'running')
        with urlopen(base+'/api/activity') as response:
            self.assertEqual(json.load(response)['runs'][0]['status'],'running')
        for headers in ({'Host':'attacker.invalid'},{'Origin':'https://attacker.invalid'},{'Sec-Fetch-Site':'cross-site'}):
            with self.assertRaises(HTTPError) as error:urlopen(Request(base+'/api/activity',headers=headers))
            self.assertEqual(error.exception.code,403)
        with self.assertRaises(HTTPError) as error:urlopen(Request(base+'/api/activity',data=b'{}'))
        self.assertEqual(error.exception.code,501)

    def test_cli_track_accepts_options_after_id(self):
        repo=Path(self.temp.name)/'repo';repo.mkdir()
        subprocess.check_call(['git','-C',str(repo),'init','-q'])
        base=[sys.executable,str(ROOT/'scripts/factory_activity.py'),'--project-root',str(repo)]
        r=json.loads(subprocess.check_output([*base,'create','--role','Designer','--title','Beispiel','--input-ref','snapshot']))
        subprocess.check_call([*base,'track',r['id'],'--result','draft.md','--',sys.executable,'-c',"from pathlib import Path; Path('draft.md').write_text('Beispiel')"])
        data=json.loads(subprocess.check_output([*base,'list']))
        self.assertEqual(data['runs'][0]['status'],'completed')
        self.assertTrue((repo/'draft.md').exists())


if __name__ == '__main__':unittest.main()
