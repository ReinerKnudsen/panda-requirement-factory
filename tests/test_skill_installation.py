"""Pinned installation behavior without touching actual user skill directories."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('skill_install',ROOT/'scripts/install_factory_skills.py')
installer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'method';self.root.mkdir()
        self.dest=Path(self.temp.name)/'skills'
        def git(*args):return subprocess.check_output(['git','-C',str(self.root),*args],stderr=subprocess.PIPE,text=True).strip()
        self.git=git
        git('init','-b','main');git('config','user.name','Local Test');git('config','user.email','local@example.test')
        for name in (*installer.SELECTED,*installer.MAINTENANCE):
            path=self.root/'.agents/skills'/name;path.mkdir(parents=True)
            (path/'SKILL.md').write_text('Versionierter Skill\n')
        git('add','.');git('commit','-m','Fixture');self.commit=git('rev-parse','HEAD')

    def test_default_installation_and_repeat(self):
        result=installer.install(self.root,self.commit,self.dest)
        self.assertEqual(result['skills'],['use-analyst'])
        self.assertFalse((self.dest/'initialize-factory').exists())
        self.assertEqual(installer.install(self.root,self.commit,self.dest)['changed'],[])

    def test_local_customization_is_preserved(self):
        installer.install(self.root,self.commit,self.dest)
        target=self.dest/'use-analyst/SKILL.md';target.write_text('Lokale Anpassung\n')
        with self.assertRaises(ValueError):installer.install(self.root,self.commit,self.dest)
        self.assertEqual(target.read_text(),'Lokale Anpassung\n')

    def test_new_commit_updates_only_managed_unchanged_files(self):
        installer.install(self.root,self.commit,self.dest)
        target=self.root/'.agents/skills/use-analyst/SKILL.md';target.write_text('Neue Version\n')
        self.git('add','.');self.git('commit','-m','Update');new=self.git('rev-parse','HEAD')
        installer.install(self.root,new,self.dest)
        self.assertEqual((self.dest/'use-analyst/SKILL.md').read_text(),'Neue Version\n')

    def test_legacy_installation_is_adopted_only_from_recorded_version(self):
        import json
        target=self.dest/'use-analyst'
        target.mkdir(parents=True)
        (target/'SKILL.md').write_text('Versionierter Skill\n')
        reference=target/'references';reference.mkdir()
        (reference/'local-factory.json').write_text(json.dumps({'factory_root':str(self.root),'factory_ref':self.commit}))
        (self.root/'.agents/skills/use-analyst/SKILL.md').write_text('Neue Version\n')
        self.git('add','.');self.git('commit','-m','Update');new=self.git('rev-parse','HEAD')
        installer.install(self.root,new,self.dest)
        self.assertEqual((target/'SKILL.md').read_text(),'Neue Version\n')

    def test_tampered_manifest_cannot_target_files_outside_skill(self):
        import json
        target=self.dest/'use-analyst';target.mkdir(parents=True)
        outside=self.dest/'keep';outside.write_text('Erhalten\n')
        (target/installer.RECORD).write_text(json.dumps({'files':{'../keep':installer.digest(outside.read_bytes())}}))
        with self.assertRaises(ValueError):installer.install(self.root,self.commit,self.dest)
        self.assertEqual(outside.read_text(),'Erhalten\n')

    def test_maintenance_is_explicit_and_uncommitted_content_is_not_copied(self):
        (self.root/'.agents/skills/use-analyst/private-local-file').write_text('Nicht übernehmen\n')
        result=installer.install(self.root,self.commit,self.dest,True)
        self.assertEqual(len(result['skills']),3)
        self.assertFalse((self.dest/'use-analyst/private-local-file').exists())


if __name__=='__main__':unittest.main()
