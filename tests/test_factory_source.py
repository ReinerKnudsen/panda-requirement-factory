"""Tests for the source-independent layer: model, ticket layout, config, GitHub connector, CLI."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.agents/skills/use-analyst/scripts'))
from factory_source import base, cli, config, github, gitlab, linear, registry, ticket  # noqa: E402
from factory_source.common import AccessError  # noqa: E402

TOKEN = 'github_pat_synthetic'
REPO = 'https://github.com/acme/webshop'


def gh_issue(number=12, labels=('RE-Eingang', 'Kunde'), **changes):
    issue = {'number': number, 'title': 'Retouren', 'body': 'Anliegen\n- Retouren online', 'state': 'open',
             'html_url': f'{REPO}/issues/{number}', 'updated_at': '2026-12-18T09:00:00Z',
             'labels': [{'name': n} for n in labels]}
    issue.update(changes)
    return issue


class FakeGitHub:
    def __init__(self):
        self.calls = []
        self.issue = gh_issue()
        self.events = [{'id': 501, 'event': 'labeled', 'label': {'name': 'RE-Eingang'}, 'created_at': '2026-12-18T08:00:00Z',
                        'actor': {'id': 3, 'login': 'reiner', 'type': 'User'}}]
        self.comments = [{'id': 1, 'user': {'id': 9, 'login': 're-analyst', 'type': 'User'}, 'created_at': '2026-12-18T09:01:00Z',
                          'body': 'F1.1: Gilt das auch für Gutscheine?'},
                         {'id': 2, 'user': {'id': 3, 'login': 'reiner', 'type': 'User'}, 'created_at': '2026-12-18T09:05:00Z',
                          'body': 'F1.1: Nein.\nF1.2: Ja, 14 Tage.'}]

    def __call__(self, method, endpoint, payload=None):
        self.calls.append((method, endpoint, payload))
        if endpoint == 'repos/acme/webshop':
            return {'full_name': 'acme/webshop', 'has_issues': True, 'default_branch': 'main'}
        if endpoint == 'user':
            return {'id': 9, 'login': 're-analyst', 'type': 'User'}
        if endpoint.startswith('repos/acme/webshop/issues?'):
            return [self.issue, gh_issue(13, pull_request={'url': 'x'})]
        if '/events' in endpoint:
            return self.events
        if endpoint.endswith('/comments') and method == 'POST':
            return {'id': 3, 'body': payload['body']}
        if '/comments' in endpoint:
            return self.comments
        if method == 'PATCH':
            self.issue = dict(self.issue, body=payload['body'], updated_at='2026-12-18T10:00:00Z')
            return self.issue
        if endpoint.endswith('/labels') or '/labels/' in endpoint:
            return []
        if endpoint == 'repos/acme/webshop/issues/12':
            return self.issue
        if endpoint == 'repos/acme/webshop/issues/13':
            return gh_issue(13, pull_request={'url': 'x'})
        raise AssertionError(endpoint)


class TicketTests(unittest.TestCase):
    def test_draft_is_appended_once_and_replaced_without_touching_the_rest(self):
        first = ticket.merge_draft('Anliegen\n| Tabelle | bleibt |', 'Ziel\n- A')
        self.assertTrue(first.startswith('Anliegen\n| Tabelle | bleibt |\n\n=== RE-Entwurf (Factory) ===\nZiel\n- A\n'))
        second = ticket.merge_draft(first + 'Nachsatz eines Menschen\n', 'Ziel\n- B')
        self.assertIn('Ziel\n- B', second)
        self.assertNotIn('- A', second)
        self.assertTrue(second.endswith('Nachsatz eines Menschen\n'))
        self.assertEqual(ticket.draft_of(second), 'Ziel\n- B')

    def test_end_marker_stands_apart_from_a_trailing_list(self):
        body = ticket.merge_draft('Anliegen', 'Offen\n- letzte Zeile')
        self.assertIn('- letzte Zeile\n\n=== Ende RE-Entwurf ===', body)
        self.assertEqual(ticket.draft_of(body), 'Offen\n- letzte Zeile')

    def test_a_thread_reply_answers_the_question_it_replies_to(self):
        from factory_source.model import Actor
        me = Actor(id='1', name='bot', kind='bot', is_self=True)
        q = base.Connector.contribution('q', me, 't1', 'F1.1: Wer darf bearbeiten?')
        a = base.Connector.contribution('a', me, 't2', 'Alle mit Link.', reply_to='q')
        self.assertEqual(base.answered([q, a])[1].question_ids, ['F1.1'])

    def test_markers_in_the_draft_or_broken_sections_are_refused(self):
        with self.assertRaises(AccessError):
            ticket.merge_draft('', 'x\n=== Ende RE-Entwurf ===')
        with self.assertRaises(AccessError):
            ticket.merge_draft('=== RE-Entwurf (Factory) ===\nohne Ende', 'neu')


class ConfigTests(unittest.TestCase):
    def test_connector_is_guessed_from_the_url(self):
        self.assertEqual(config.build(REPO).connector, 'github')
        self.assertEqual(config.build('https://gitlab.example.test/a/b').connector, 'gitlab')
        self.assertEqual(config.build('https://linear.app/acme/team/MAT', repository=REPO).token, 'LINEAR_ANALYST_TOKEN')
        with self.assertRaises(AccessError):
            config.build('https://linear.app/acme/team/MAT')

    def test_round_trip_and_no_token_values(self):
        cfg = config.build(REPO)
        self.assertEqual(config.parse(cfg.to_json()), cfg)
        bad = json.loads(cfg.to_json())
        bad['credentials']['token'] = 'github_pat_123'
        with self.assertRaises(AccessError):
            config.parse(json.dumps(bad))
        bad['credentials'] = {'file': '../secrets', 'token': 'X_TOKEN'}
        with self.assertRaises(AccessError):
            config.parse(json.dumps(bad))

    def test_engine_defaults_to_codex_and_is_checked(self):
        self.assertEqual(config.build(REPO).engine, 'codex')
        older = {'version': 1, 'connector': 'github', 'url': REPO}
        self.assertEqual(config.parse(json.dumps(older)).engine, 'codex')
        cfg = config.build(REPO, engine='claude')
        self.assertEqual(config.parse(cfg.to_json()).engine, 'claude')
        with self.assertRaises(AccessError):
            config.parse(json.dumps({**older, 'engine': 'gemini'}))

class GitHubTests(unittest.TestCase):
    def setUp(self):
        self.fake = FakeGitHub()
        self.bot = github.GitHubConnector(REPO, TOKEN, self.fake)

    def test_setup_labels_creates_only_missing_phase_labels(self):
        fake = self.fake
        original = fake.__call__
        def call(method, endpoint, payload=None):
            if endpoint.startswith('repos/acme/webshop/labels?'):
                fake.calls.append((method, endpoint, payload))
                return [{'name': 'RE-Eingang', 'color': 'ff0000'}, {'name': 'bug'}]
            return original(method, endpoint, payload)
        self.bot.call = call
        result = self.bot.setup_labels()
        self.assertEqual(result['existing'], ['RE-Eingang'])
        self.assertEqual(len(result['created']), 5)
        posts = [c for c in fake.calls if c[0] == 'POST' and c[1].endswith('/labels')]
        self.assertEqual([p[2]['name'] for p in posts], result['created'])
        self.assertEqual(posts[0][2]['color'], '1D4ED8')

    def test_only_repository_urls_and_no_classic_tokens(self):
        for url in ('https://github.com/acme', 'https://github.com/acme/webshop/issues', 'http://github.com/a/b',
                    'https://user:pw@github.com/a/b', 'https://gitlab.com/a/b'):
            with self.assertRaises(AccessError):
                github.project_location(url)
        with self.assertRaises(AccessError):
            github.GitHubConnector(REPO, 'ghp_classic', self.fake)

    def test_feature_splits_phase_from_other_labels(self):
        feature = self.bot.feature(12)
        self.assertEqual((feature.ref, feature.phase, feature.labels, feature.version),
                         (12, 'RE-Eingang', ['Kunde'], '2026-12-18T09:00:00Z'))
        with self.assertRaises(AccessError):
            self.bot.show(13)

    def test_dialog_reads_question_ids_from_flat_comments(self):
        dialog = self.bot.contributions(12)
        self.assertEqual([c.question_ids for c in dialog], [['F1.1'], ['F1.1', 'F1.2']])
        self.assertTrue(dialog[0].author.is_self)
        self.assertEqual(dialog[0].author.kind, 'bot')  # machine account is type User on GitHub
        self.assertEqual(dialog[1].author.kind, 'human')

    def test_phase_switch_keeps_foreign_labels(self):
        self.bot.phase(12, 'RE-Analyse', '2026-12-18T09:00:00Z')
        writes = [(m, e, p) for m, e, p in self.fake.calls if m in ('POST', 'DELETE')]
        self.assertEqual(writes, [('POST', 'repos/acme/webshop/issues/12/labels', {'labels': ['RE-Analyse']}),
                                  ('DELETE', 'repos/acme/webshop/issues/12/labels/RE-Eingang', None)])
        with self.assertRaises(AccessError):
            self.bot.phase(12, 'RE-QS', 'stale')

    def test_draft_update_checks_version_and_keeps_the_request(self):
        self.bot.update_draft(12, 'Ziel\n- Retouren in 14 Tagen', '2026-12-18T09:00:00Z')
        body = [p for m, e, p in self.fake.calls if m == 'PATCH'][0]['body']
        self.assertTrue(body.startswith('Anliegen\n- Retouren online\n\n=== RE-Entwurf (Factory) ==='))
        with self.assertRaises(AccessError):
            self.bot.update_draft(12, 'x', '2026-12-18T09:00:00Z')  # version moved on
        with self.assertRaises(AccessError):
            self.bot.add_contribution(12, 'enthält ' + TOKEN)

    def test_only_a_human_label_after_activation_starts_work(self):
        self.assertEqual(list(self.bot.candidates('2026-12-18T07:00:00+00:00')), [(12, 501)])
        self.assertEqual(list(self.bot.candidates('2026-12-18T08:30:00+00:00')), [])
        for actor in ({'id': 9, 'login': 're-analyst', 'type': 'User'}, {'id': 5, 'login': 'auto[bot]', 'type': 'Bot'}):
            self.fake.events[0]['actor'] = actor
            self.assertEqual(list(self.bot.candidates('2026-12-18T07:00:00+00:00')), [])

    def test_issue_addressing(self):
        self.assertEqual(self.bot.issue_url(12), REPO + '/issues/12')
        self.assertTrue(self.bot.same_issue(REPO + '/issues/12', 12))
        self.assertFalse(self.bot.same_issue('https://github.com/acme/other/issues/12', 12))
        self.assertEqual(self.bot.project['id'], 'acme-webshop')


class ThreadTests(unittest.TestCase):
    def test_gitlab_replies_point_to_the_first_note_of_their_discussion(self):
        def call(method, endpoint, payload=None):
            if endpoint == 'user':
                return {'id': 7, 'bot': True, 'username': 'project_42_bot_x', 'name': 'RE-Analyst'}
            if endpoint.startswith('projects/team%2Freq'):
                return {'id': 42, 'path_with_namespace': 'team/req', 'web_url': 'https://gitlab.example.test/team/req'}
            if '/discussions' in endpoint:
                return [{'notes': [{'id': 1, 'body': 'F1.1: Frage', 'created_at': '1', 'author': {'id': 7, 'bot': True}},
                                   {'id': 2, 'body': 'Antwort', 'created_at': '2', 'author': {'id': 3}}]},
                        {'notes': [{'id': 3, 'body': 'label', 'system': True, 'created_at': '3', 'author': {}}]}]
            raise AssertionError(endpoint)
        bot = gitlab.GitLabConnector('https://gitlab.example.test/team/req', 'synthetic', call)
        dialog = bot.contributions(5)
        self.assertEqual([(c.id, c.reply_to, c.author.kind) for c in dialog], [('1', None, 'bot'), ('2', '1', 'human')])


class CliTests(unittest.TestCase):
    def test_analyst_source_reads_the_config_and_hides_the_token(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            subprocess.run(['git', 'init', '-b', 'main', str(root)], check=True, capture_output=True)
            (root / '.gitignore').write_text('.env.analyst\n')
            secret = root / '.env.analyst'
            secret.write_text('GITHUB_ANALYST_TOKEN=' + TOKEN + '\n')
            secret.chmod(0o600)
            (root / 'factory-source.json').write_text(config.build(REPO).to_json())
            fake = FakeGitHub()
            fake.issue = gh_issue(body='Anliegen mit ' + TOKEN)
            output = io.StringIO()
            with patch.object(github, 'Transport', return_value=fake), contextlib.redirect_stdout(output):
                code = cli.main(['--project-root', str(root), 'feature', '12'])
            self.assertEqual(code, 0)
            self.assertNotIn(TOKEN, output.getvalue())
            self.assertEqual(json.loads(output.getvalue())['phase'], 'RE-Eingang')

    def test_registry_knows_every_supported_source(self):
        self.assertEqual(set(registry.CONNECTORS), set(config.DEFAULT_TOKENS))
        for name in registry.CONNECTORS:
            self.assertEqual(registry.module(name).Analyst.token_key, config.DEFAULT_TOKENS[name])


if __name__ == '__main__':
    unittest.main()
