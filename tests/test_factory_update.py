"""Version migration tests in disposable repositories; no external access."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / '.agents/skills/initialize-factory/scripts'
sys.path.insert(0, str(SCRIPTS))
import initialize_project as initializer
import update_project as updater

URL = 'https://gitlab.example.test/team/requirements'
BASE = '# Anfang\n\n' + '\n'.join(f'Absatz {n}' for n in range(12)) + '\n\n# Ende\n'


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True, stderr=subprocess.PIPE).strip()


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.project, self.factory = self.base/'project', self.base/'method'
        for path in (self.project, self.factory):
            path.mkdir()
            git(path, 'init', '-b', 'main')
            git(path, 'config', 'user.name', 'Local Test')
            git(path, 'config', 'user.email', 'local@example.test')
        git(self.factory, 'remote', 'add', 'origin', 'https://gitlab.example.test/team/method.git')
        asset = self.factory/'templates/factory-projekt.md'
        asset.parent.mkdir(parents=True)
        asset.write_bytes((ROOT/'templates/factory-projekt.md').read_bytes())
        self.source = self.factory/updater.TEMPLATE
        self.source.parent.mkdir(parents=True)
        self.previous = self.version(BASE)
        initializer.apply(initializer.plan(self.project, self.factory, self.previous, URL, {'po': 'Fachlich benannte Person'}))
        self.template = self.project/updater.TEMPLATE
        self.config = self.project/'factory.md'

    def version(self, text):
        self.source.write_text(text)
        git(self.factory, 'add', '.')
        git(self.factory, 'commit', '-m', 'Method version')
        return git(self.factory, 'rev-parse', 'HEAD')

    def plan(self, target):
        return updater.plan_update(self.project, self.factory, target, URL)

    def test_update_preserves_project_context_and_repeats_without_changes(self):
        self.config.write_text(self.config.read_text()+'\nProjektkonvention: beibehalten.\n')
        target = self.version('## Idee\n\n## Nutzen\n')
        result = self.plan(target)
        initializer.apply(result)
        self.assertEqual(self.template.read_text(), '## Idee\n\n## Nutzen\n')
        text = self.config.read_text()
        self.assertIn('Fachlich benannte Person', text)
        self.assertIn('Projektkonvention: beibehalten.', text)
        self.assertEqual(initializer.table_value(text, updater.COMMIT_KEY), target)
        self.assertNotIn(f'git show {self.previous}:', text)
        self.assertIn(f'git show {target}:', text)
        self.assertEqual(self.plan(target)['changes'], {})

    def test_non_overlapping_project_changes_are_merged(self):
        self.template.write_text(BASE.replace('Absatz 1\n', 'Lokale Ergänzung\n'))
        target = self.version(BASE.replace('Absatz 10\n', 'Neue Methodenergänzung\n'))
        initializer.apply(self.plan(target))
        self.assertIn('Lokale Ergänzung', self.template.read_text())
        self.assertIn('Neue Methodenergänzung', self.template.read_text())
        # Initialization after the update must not create another template.
        self.assertEqual(initializer.plan(self.project, self.factory, target, URL, {})['changes'], {})
        self.assertFalse((self.project/'.gitlab/issue_templates/Feature-Factory.md').exists())

    def test_overlapping_changes_do_not_write_partial_results(self):
        self.template.write_text(BASE.replace('Absatz 4\n', 'Lokale Entscheidung\n'))
        target = self.version(BASE.replace('Absatz 4\n', 'Abweichende neue Vorgabe\n'))
        config_before, template_before = self.config.read_bytes(), self.template.read_bytes()
        with self.assertRaises(ValueError):
            self.plan(target)
        self.assertEqual(self.config.read_bytes(), config_before)
        self.assertEqual(self.template.read_bytes(), template_before)
        self.assertNotIn('<<<<<<<', self.template.read_text())

    def test_legacy_alternative_is_updated_without_touching_custom_template(self):
        alternative = self.project/'.gitlab/issue_templates/Feature-Factory.md'
        self.template.rename(alternative)
        self.template.write_text('Eigene Projektvorlage\n')
        target = self.version('Kurze neue Vorlage\n')
        result = self.plan(target)
        self.assertEqual(result['template'], '.gitlab/issue_templates/Feature-Factory.md')
        initializer.apply(result)
        self.assertEqual(alternative.read_text(), 'Kurze neue Vorlage\n')
        self.assertEqual(self.template.read_text(), 'Eigene Projektvorlage\n')

    def test_ambiguous_template_binding_requires_resolution(self):
        (self.project/'.gitlab/issue_templates/Feature-Factory.md').write_text(BASE)
        target = self.version('Neue Vorlage\n')
        with self.assertRaises(ValueError):
            self.plan(target)
        self.assertEqual(initializer.table_value(self.config.read_text(), updater.COMMIT_KEY), self.previous)

    def test_explicit_template_binding_resolves_legacy_ambiguity(self):
        alternative = '.gitlab/issue_templates/Feature-Factory.md'
        (self.project/alternative).write_text(BASE)
        self.config.write_text(updater.replace_row(self.config.read_text(), updater.TEMPLATE_KEY, alternative,
                                                   insert_after=updater.COMMIT_KEY))
        target = self.version('Neue Vorlage\n')
        initializer.apply(self.plan(target))
        self.assertEqual((self.project/alternative).read_text(), 'Neue Vorlage\n')
        self.assertEqual(self.template.read_text(), BASE)

    def test_downgrade_is_rejected(self):
        target = self.version('Neue Vorlage\n')
        initializer.apply(self.plan(target))
        with self.assertRaises(ValueError):
            self.plan(self.previous)
        self.assertEqual(initializer.table_value(self.config.read_text(), updater.COMMIT_KEY), target)

    def test_source_working_copy_does_not_change_pinned_update(self):
        target = self.version('Versionierte neue Vorlage\n')
        self.source.write_text('Nicht committierter Ersatz\n')
        initializer.apply(self.plan(target))
        self.assertEqual(self.template.read_text(), 'Versionierte neue Vorlage\n')

    def test_simultaneous_change_is_preserved(self):
        target = self.version('Neue Vorlage\n')
        result = self.plan(target)
        self.template.write_text('Zwischenzeitliche Bearbeitung\n')
        config_before = self.config.read_bytes()
        with self.assertRaises(ValueError):
            initializer.apply(result)
        self.assertEqual(self.template.read_text(), 'Zwischenzeitliche Bearbeitung\n')
        self.assertEqual(self.config.read_bytes(), config_before)

    def test_missing_binding_requires_initialization(self):
        self.config.unlink()
        target = self.version('Neue Vorlage\n')
        with self.assertRaises(ValueError):
            self.plan(target)
        self.assertFalse(self.config.exists())

    def test_foreign_binding_is_not_changed(self):
        self.config.write_text(self.config.read_text().replace(URL, URL+'-other'))
        target = self.version('Neue Vorlage\n')
        with self.assertRaises(ValueError):
            self.plan(target)
        self.assertEqual(self.template.read_text(), BASE)

    def test_symlink_is_rejected(self):
        target = self.version('Neue Vorlage\n')
        self.template.unlink()
        outside = self.base/'outside.md'
        outside.write_text('Erhalten\n')
        self.template.symlink_to(outside)
        with self.assertRaises(ValueError):
            self.plan(target)
        self.assertEqual(outside.read_text(), 'Erhalten\n')

    def test_cli_plan_apply_and_repeat(self):
        target = self.version('Neue Vorlage\n')
        args=[sys.executable,str(SCRIPTS/'update_project.py'),'--project-root',str(self.project),
              '--project-url',URL,'--factory-root',str(self.factory),'--factory-ref',target]
        planned=json.loads(subprocess.check_output(args,text=True))
        self.assertFalse(planned['applied'])
        self.assertEqual(self.template.read_text(),BASE)
        applied=json.loads(subprocess.check_output([*args,'--apply'],text=True))
        self.assertTrue(applied['applied'])
        repeated=json.loads(subprocess.check_output([*args,'--apply'],text=True))
        self.assertEqual(repeated['changes'],[])


if __name__ == '__main__':
    unittest.main()
