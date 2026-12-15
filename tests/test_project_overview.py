"""Assistant-maintained project summary: migration, provenance and concurrent edits."""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('overview_activity',ROOT/'scripts/factory_activity.py')
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)


class OverviewTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'activity.sqlite3'

    def item(self,**changes):
        return dict({'id':'Q-01','kind':'decision','title':'Umfang klären',
                     'summary':'Zuständigkeit bestätigt; Ausgestaltung noch offen.',
                     'source':'https://gitlab.example.test/group/project/-/issues/1#note_1',
                     'expected_version':0},**changes)

    def test_create_update_and_audit_keep_source_and_partial_clarification(self):
        a.put_overview(self.path,self.item())
        a.put_overview(self.path,self.item(expected_version=1,recommendation='Begrenzten Entwurf prüfen'))
        row=a.snapshot(self.path)['overview'][0]
        self.assertEqual(row['version'],2)
        self.assertIn('noch offen',row['summary'])
        with sqlite3.connect(self.path) as con:
            events=con.execute('SELECT payload FROM overview_events ORDER BY sequence').fetchall()
        self.assertEqual(len(events),2)
        self.assertEqual(json.loads(events[0][0])['recommendation'],'')

    def test_overview_never_creates_worker_or_confirms_feature(self):
        a.put_overview(self.path,self.item(kind='discovery'))
        data=a.snapshot(self.path)
        self.assertEqual(data['runs'],[])
        self.assertEqual(data['events'],[])
        self.assertEqual(data['overview'][0]['status'],'open')

    def test_single_focus_and_deliberate_switch(self):
        a.put_overview(self.path,self.item(id='focus-1',kind='focus'))
        with self.assertRaises(ValueError):a.put_overview(self.path,self.item(id='focus-2',kind='focus'))
        a.close_overview(self.path,'focus-1',1,'Abschluss im Arbeits-Issue festgehalten')
        a.put_overview(self.path,self.item(id='focus-2',kind='focus'))
        self.assertEqual(len([r for r in a.snapshot(self.path)['overview'] if r['status']=='open']),1)

    def test_close_keeps_evidence_and_does_not_reopen(self):
        a.put_overview(self.path,self.item())
        with self.assertRaises(ValueError):a.close_overview(self.path,'Q-01',1,'')
        row=a.close_overview(self.path,'Q-01',1,'Übernommen in Feature-Issue, Kommentar 2')
        self.assertEqual(row['status'],'closed')
        self.assertTrue(row['source'].endswith('#note_1'))
        with self.assertRaises(ValueError):a.put_overview(self.path,self.item(expected_version=2))

    def test_racing_edits_do_not_overwrite_newer_summary(self):
        a.put_overview(self.path,self.item())
        def update(i):
            try:
                a.put_overview(self.path,self.item(expected_version=1,summary=f'Änderung {i}'))
                return True
            except ValueError:return False
        with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(update,range(2)))
        self.assertEqual(sorted(results),[False,True])
        self.assertEqual(a.snapshot(self.path)['overview'][0]['version'],2)

    def test_invalid_missing_fields_and_typo_rejected(self):
        for changes in ({'source':''},{'kind':'feature'},{'expected_version':True},{'expected_version':-1},{'title':None}):
            with self.assertRaises(ValueError):a.put_overview(self.path,self.item(**changes))
        bad=self.item();bad.pop('expected_version')
        with self.assertRaises(ValueError):a.put_overview(self.path,bad)
        with self.assertRaises(ValueError):a.put_overview(self.path,self.item(typo='oops'))

    def test_worker_history_survives_old_schema_migration(self):
        r=a.create(self.path,role='Designer',title='Beispielauftrag',input_ref='Snapshot')
        a.change(self.path,r['id'],'running')
        with sqlite3.connect(self.path) as con:
            con.execute('DROP TABLE overview_events');con.execute('DROP TABLE overview_items')
        self.assertEqual(a.snapshot(self.path)['overview'],[])
        a.put_overview(self.path,self.item())
        data=a.snapshot(self.path)
        self.assertEqual(data['runs'][0]['id'],r['id'])
        self.assertEqual([e['status'] for e in data['events']],['queued','running'])

    def test_kind_change_and_stale_closure_rejected(self):
        a.put_overview(self.path,self.item())
        with self.assertRaises(ValueError):a.put_overview(self.path,self.item(kind='focus',expected_version=1))
        with self.assertRaises(ValueError):a.close_overview(self.path,'Q-01',0,'Verweis')

    def test_cli_writes_and_closes_utf8_file(self):
        root=Path(self.temp.name)/'repo';root.mkdir()
        subprocess.check_call(['git','-C',str(root),'init','-q'])
        body=Path(self.temp.name)/'item.json';body.write_text(json.dumps(self.item(),ensure_ascii=False),encoding='utf-8-sig')
        cmd=[sys.executable,str(ROOT/'scripts/factory_activity.py'),'--project-root',str(root)]
        result=json.loads(subprocess.check_output([*cmd,'overview-put','--body-file',str(body)]))
        self.assertEqual(result['title'],'Umfang klären')
        subprocess.check_output([*cmd,'overview-close','Q-01','--expected-version','1','--outcome','Im Issue geklärt'])
        data=json.loads(subprocess.check_output([*cmd,'list']))
        self.assertEqual(data['overview'][0]['status'],'closed')
        self.assertEqual(subprocess.check_output(['git','-C',str(root),'status','--porcelain']),b'')


if __name__=='__main__':unittest.main()
