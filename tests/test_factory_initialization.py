"""Local integration tests; no project data, GitLab access or model calls."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / '.agents/skills/initialize-factory/scripts/initialize_project.py'
spec = importlib.util.spec_from_file_location('factory_init', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
URL = 'https://gitlab.example.test/team/requirements'


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True, stderr=subprocess.PIPE).strip()


class InitializationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.factory, self.project = self.base / 'method', self.base / 'project'
        for path in (self.factory, self.project):
            path.mkdir()
            git(path, 'init', '-b', 'main')
            git(path, 'config', 'user.name', 'Local Test')
            git(path, 'config', 'user.email', 'local@example.test')
        for relative in ('.gitlab/issue_templates/Feature.md', 'templates/factory-projekt.md'):
            target = self.factory / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / relative).read_bytes())
        git(self.factory, 'remote', 'add', 'origin', 'https://gitlab.example.test/team/method.git')
        git(self.factory, 'add', '.')
        git(self.factory, 'commit', '-m', 'Fixture')
        self.commit = git(self.factory, 'rev-parse', 'HEAD')

    def plan(self, **context):
        return module.plan(self.project, self.factory, self.commit, URL, context)

    def test_initialization_and_repeat_preserve_completed_context(self):
        first = self.plan()
        self.assertEqual(len(first['changes']), 3)
        self.assertEqual(first['conflicts'], [])
        module.apply(first)
        config = self.project / 'factory.md'
        config.write_text(config.read_text().replace('Offen – im Fachprojekt zu benennen', 'Projektverantwortung benannt'))
        before = config.read_bytes()
        second = self.plan(po='Andere vorgeschlagene Person')
        self.assertEqual(second['changes'], {})
        module.apply(second)
        self.assertEqual(config.read_bytes(), before)
        self.assertIn(self.commit, config.read_text())
        self.assertIn(URL, config.read_text())

    def test_existing_rules_remain_intact(self):
        rules = 'Bestehende Regeln\n\nErhalte die lokalen Konventionen.\n'
        (self.project / 'AGENTS.md').write_text(rules)
        module.apply(self.plan())
        self.assertTrue((self.project / 'AGENTS.md').read_text().startswith(rules.rstrip()))
        self.assertEqual((self.project / 'AGENTS.md').read_text().count(module.BEGIN), 1)

    def test_custom_template_is_preserved_and_alternative_is_reusable(self):
        original = self.project / '.gitlab/issue_templates/Feature.md'
        original.parent.mkdir(parents=True)
        original.write_text('Projektvorlage mit eigenen Regeln\n')
        first = self.plan()
        self.assertEqual(first['template'], '.gitlab/issue_templates/Feature-Factory.md')
        module.apply(first)
        self.assertEqual(original.read_text(), 'Projektvorlage mit eigenen Regeln\n')
        self.assertEqual(self.plan()['changes'], {})

    def test_template_conflict_does_not_partly_install(self):
        directory = self.project / '.gitlab/issue_templates'
        directory.mkdir(parents=True)
        for name in ('Feature.md', 'Feature-Factory.md'):
            (directory / name).write_text('Eigene vorhandene Vorlage\n')
        result = self.plan()
        self.assertTrue(result['conflicts'])
        with self.assertRaises(ValueError):
            module.apply(result)
        self.assertFalse((self.project / 'factory.md').exists())
        self.assertFalse((self.project / 'AGENTS.md').exists())

    def test_assets_come_from_pinned_commit(self):
        (self.factory / '.gitlab/issue_templates/Feature.md').write_text('Uncommitted replacement\n')
        result = self.plan()
        self.assertNotIn('Uncommitted replacement', result['changes']['.gitlab/issue_templates/Feature.md'])

    def test_changed_binding_is_not_overwritten(self):
        module.apply(self.plan())
        config = self.project / 'factory.md'
        content = config.read_text().replace(f'| GitLab-Arbeitsprojekt | {URL} |', f'| GitLab-Arbeitsprojekt | {URL}-other |')
        config.write_text(content + '\nAlte URL nur als Notiz: ' + URL)
        result = self.plan()
        self.assertTrue(result['conflicts'])
        with self.assertRaises(ValueError):
            module.apply(result)
        self.assertEqual(config.read_text(), content + '\nAlte URL nur als Notiz: ' + URL)

    def test_symlink_cannot_escape_target_project(self):
        elsewhere = self.base / 'elsewhere'
        elsewhere.mkdir()
        (self.project / '.gitlab').symlink_to(elsewhere, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.plan()
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_concurrent_change_is_preserved(self):
        (self.project / 'AGENTS.md').write_text('Vorher\n')
        result = self.plan()
        (self.project / 'AGENTS.md').write_text('Neue Nutzeränderung\n')
        with self.assertRaises(ValueError):
            module.apply(result)
        self.assertEqual((self.project / 'AGENTS.md').read_text(), 'Neue Nutzeränderung\n')
        self.assertFalse((self.project / 'factory.md').exists())

    def test_credentials_are_not_persisted(self):
        with self.assertRaises(ValueError):
            module.plan(self.project, self.factory, self.commit, 'https://secret@gitlab.example.test/team/requirements', {})
        git(self.factory, 'remote', 'set-url', 'origin', 'https://name:secret@gitlab.example.test/team/method')
        with self.assertRaises(ValueError):
            self.plan()
        self.assertFalse((self.project / 'factory.md').exists())

    def test_methods_repository_is_not_a_product_target(self):
        with self.assertRaises(ValueError):
            module.plan(self.factory, self.factory, self.commit, URL, {})

    def test_cli_plan_apply_and_repeat(self):
        command = [sys.executable, str(SCRIPT), '--project-root', str(self.project), '--project-url', URL,
                   '--factory-root', str(self.factory), '--factory-ref', self.commit]
        planned = json.loads(subprocess.check_output(command, text=True))
        self.assertFalse(planned['applied'])
        self.assertFalse((self.project / 'factory.md').exists())
        applied = json.loads(subprocess.check_output([*command, '--apply'], text=True))
        self.assertTrue(applied['applied'])
        repeated = json.loads(subprocess.check_output([*command, '--apply'], text=True))
        self.assertEqual(repeated['changes'], [])


if __name__ == '__main__':
    unittest.main()
