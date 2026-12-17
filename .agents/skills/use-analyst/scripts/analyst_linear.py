#!/usr/bin/env python3
"""Team-scoped Linear issue access with a local, ignored app token file.

Same commands and output shape as analyst_gitlab.py, so the analyst and the
dispatcher can work with either source. An issue is addressed by its number
within the bound team: issue 12 in team SLE is SLE-12.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import importlib.util
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

API_URL = 'https://api.linear.app/graphql'
TOKEN_KEY = 'LINEAR_ANALYST_TOKEN'
ENTRY = 'RE-Eingang'
PHASES = ('RE-Eingang', 'RE-Analyse', 'RE-Umfang-zur-Sichtung', 'RE-Umfang-bestaetigt', 'RE-Design', 'RE-QS')
CLOSED_STATES = ['completed', 'canceled', 'duplicate']


def _sibling(name):
    """Load the GitLab helper next to this file; it owns the shared .env.analyst checks."""
    path = Path(__file__).resolve().with_name(name)
    spec = importlib.util.spec_from_file_location('factory_' + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_gitlab = _sibling('analyst_gitlab.py')
AccessError = _gitlab.AccessError
ENV_NAME = _gitlab.ENV_NAME


def local_token(root):
    return _gitlab.local_token(root, TOKEN_KEY)


def project_location(url):
    """Accept exactly https://linear.app/<workspace>/team/<KEY> and return (workspace, KEY)."""
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or parsed.hostname != 'linear.app' or parsed.port or parsed.username
            or parsed.password or parsed.query or parsed.fragment):
        raise AccessError('Eine Linear-Team-URL der Form https://linear.app/<workspace>/team/<KEY> angeben.')
    parts = parsed.path.strip('/').split('/')
    if len(parts) != 3 or parts[1] != 'team' or not re.fullmatch(r'[a-z0-9-]+', parts[0]) \
            or not re.fullmatch(r'[A-Z0-9]{1,10}', parts[2]):
        raise AccessError('Eine Linear-Team-URL der Form https://linear.app/<workspace>/team/<KEY> angeben.')
    return parts[0], parts[2]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise AccessError('Linear-Weiterleitung abgelehnt.')


class Transport:
    """Sends one GraphQL request and returns its data block, never raw error bodies."""

    def __init__(self, token):
        self.token = token
        self.opener = build_opener(NoRedirect())

    def __call__(self, query, variables=None):
        body = json.dumps({'query': query, 'variables': variables or {}}).encode()
        request = Request(API_URL, data=body, method='POST',
                          headers={'Authorization': 'Bearer ' + self.token,
                                   'Content-Type': 'application/json', 'Accept': 'application/json'})
        try:
            with self.opener.open(request, timeout=30) as response:
                answer = json.load(response)
        except HTTPError as error:
            raise AccessError(f'Linear-Zugriff fehlgeschlagen (HTTP {error.code}); Token, Rechte und Team prüfen.') from None
        except (URLError, TimeoutError, ValueError, OSError):
            raise AccessError('Linear-Antwort nicht erreichbar oder nicht auswertbar; TLS und Verbindung prüfen.') from None
        if not isinstance(answer, dict) or answer.get('errors') or not isinstance(answer.get('data'), dict):
            raise AccessError('Linear hat die Anfrage abgelehnt; Rechte, Team und Issue prüfen.')
        return answer['data']


ISSUE_FIELDS = '''id identifier number title description url updatedAt
  completedAt canceledAt archivedAt team { key } labels(first: 100) { nodes { id name } }'''

IDENTITY = '''query($key: String!) {
  viewer { id name displayName app }
  organization { urlKey }
  teams(filter: { key: { eq: $key } }) { nodes { id key name } }
}'''


class Analyst:
    """Linear counterpart of analyst_gitlab.Analyst, bound to one team."""

    def __init__(self, project_url, token, transport=None):
        workspace, key = project_location(project_url)
        self.token, self.key = token, key
        self.call = transport or Transport(token)
        data = self.call(IDENTITY, {'key': key})
        self.user = data.get('viewer')
        teams = (data.get('teams') or {}).get('nodes') or []
        if not isinstance(self.user, dict) or (data.get('organization') or {}).get('urlKey') != workspace \
                or len(teams) != 1 or teams[0].get('key') != key:
            raise AccessError('Linear-Antwort passt nicht zum beauftragten Workspace und Team.')
        if self.user.get('app') is not True:
            raise AccessError('Zugang ist kein App-Akteur dieses Workspaces; keine persönliche Anmeldung als Ersatz.')
        self.team = teams[0]
        # Same keys the dispatcher reads from the GitLab project. Linear knows no repository,
        # so the default branch comes from the local checkout.
        self.project = {'id': key, 'web_url': f'https://linear.app/{workspace}/team/{key}'}
        self.workspace = workspace

    # --- addressing -------------------------------------------------------
    def identifier(self, iid):
        if not isinstance(iid, int) or iid < 1:
            raise AccessError('Positive Issue-Nummer angeben.')
        return f'{self.key}-{iid}'

    def issue_url(self, iid):
        return f'https://linear.app/{self.workspace}/issue/{self.identifier(iid)}'

    def same_issue(self, reference, iid):
        """Linear issue URLs may carry a title slug: /issue/SLE-12/some-title."""
        try:
            value = urlsplit(reference)
            parts = value.path.strip('/').split('/')
            return (value.scheme == 'https' and value.netloc.lower() == 'linear.app' and len(parts) >= 3
                    and parts[0] == self.workspace and parts[1] == 'issue' and parts[2] == self.identifier(iid))
        except (ValueError, TypeError, AccessError):
            return False

    # --- reading ----------------------------------------------------------
    def _raw_issue(self, iid):
        data = self.call(f'query($id: String!) {{ issue(id: $id) {{ {ISSUE_FIELDS} }} }}', {'id': self.identifier(iid)})
        issue = data.get('issue')
        if not isinstance(issue, dict) or (issue.get('team') or {}).get('key') != self.key:
            raise AccessError('Issue gehört nicht zum gebundenen Team.')
        return issue

    @staticmethod
    def _normalize(issue):
        """GitLab-like shape: iid, state opened/closed, label names, updated_at."""
        closed = any(issue.get(k) for k in ('completedAt', 'canceledAt', 'archivedAt'))
        return {'iid': int(issue['number']), 'identifier': issue['identifier'], 'id': issue['id'],
                'title': issue.get('title'), 'description': issue.get('description') or '',
                'state': 'closed' if closed else 'opened', 'web_url': issue.get('url'),
                'labels': [label['name'] for label in (issue.get('labels') or {}).get('nodes', [])],
                'updated_at': issue['updatedAt']}

    def check(self):
        return {'bot': {k: self.user.get(k) for k in ('id', 'name', 'displayName')},
                'project_id': self.key, 'read_access_verified': True, 'write_access_verified': False}

    def show(self, iid):
        return self._normalize(self._raw_issue(iid))

    def _pages(self, query, variables, path):
        """Follow Linear cursors; path names the connection inside the data block."""
        after = None
        for _ in range(100):
            data = self.call(query, dict(variables, after=after))
            for step in path:
                data = (data or {}).get(step)
            if not isinstance(data, dict) or not isinstance(data.get('nodes'), list):
                raise AccessError('Unerwartete Linear-Listenantwort.')
            yield data['nodes']
            info = data.get('pageInfo') or {}
            if not info.get('hasNextPage'):
                return
            after = info.get('endCursor')
        raise AccessError('Mehr als 100 Seiten; Auswahl vor weiterer Verarbeitung begrenzen.')

    def comments(self, iid, page=1):
        if page < 1:
            raise AccessError('Positive Seitennummer angeben.')
        query = '''query($id: String!, $after: String) { issue(id: $id) { team { key }
          comments(first: 100, after: $after, orderBy: createdAt) {
            nodes { id body createdAt updatedAt url parent { id } user { id name displayName } }
            pageInfo { hasNextPage endCursor } } } }'''
        self._raw_issue(iid)  # team binding check before reading the discussion
        pages = self._pages(query, {'id': self.identifier(iid)}, ('issue', 'comments'))
        for number, nodes in enumerate(pages, 1):
            if number == page:
                break
        else:
            nodes = []  # fewer pages than requested
        nodes = sorted(nodes, key=lambda c: c['createdAt'])
        return {'page': page, 'may_have_more': len(nodes) == 100, 'comments': nodes}

    def history(self, iid):
        query = '''query($id: String!, $after: String) { issue(id: $id) {
          history(first: 100, after: $after) {
            nodes { id createdAt addedLabelIds removedLabelIds actor { id app } botActor { id } }
            pageInfo { hasNextPage endCursor } } } }'''
        for nodes in self._pages(query, {'id': self.identifier(iid)}, ('issue', 'history')):
            yield from nodes

    def label_ids(self, names):
        """Team label first, workspace label otherwise; ambiguous names are refused."""
        query = '''query($names: [String!], $after: String) {
          issueLabels(first: 100, after: $after, filter: { name: { in: $names } }) {
            nodes { id name isGroup team { key } } pageInfo { hasNextPage endCursor } } }'''
        found = {}
        for nodes in self._pages(query, {'names': list(names)}, ('issueLabels',)):
            for label in nodes:
                team = (label.get('team') or {}).get('key')
                if label.get('isGroup') or team not in (None, self.key):
                    continue
                found.setdefault(label['name'], {})[team] = label['id']
        result = {}
        for name in names:
            options = found.get(name, {})
            if self.key in options:
                result[name] = options[self.key]
            elif None in options:
                result[name] = options[None]
            else:
                raise AccessError(f'Label {name} ist im Team {self.key} nicht eingerichtet.')
        return result

    # --- writing ----------------------------------------------------------
    def write(self, iid, kind, body, expected=None):
        if not body.strip() or self.token in body:
            raise AccessError('Leerer Text oder Zugangsdaten im Beitrag; nichts veröffentlicht.')
        current = self._raw_issue(iid)
        if kind == 'comment':
            data = self.call('''mutation($input: CommentCreateInput!) {
              commentCreate(input: $input) { success comment { id url } } }''',
                             {'input': {'issueId': current['id'], 'body': body}})
            return self._success(data, 'commentCreate')
        if not expected or current.get('updatedAt') != expected:
            raise AccessError('Issue wurde zwischenzeitlich geändert; neu lesen und Entwurf abgleichen.')
        # Like GitLab, Linear offers no compare-and-swap here; the session must coordinate writers.
        return self._update(current['id'], {'description': body})

    def phase(self, iid, name, expected):
        if name not in PHASES:
            raise AccessError('Unbekannte RE-Phase.')
        current = self.show(iid)
        if not expected or current.get('updated_at') != expected:
            raise AccessError('Issue wurde zwischenzeitlich geändert; Phase nach erneutem Lesen prüfen.')
        remove = [label for label in PHASES if label != name and label in current['labels']]
        if name in current['labels'] and not remove:
            return current
        return self.labels(iid, [name], remove)

    def labels(self, iid, add, remove):
        names = list(add) + list(remove)
        if not names:
            raise AccessError('Mindestens ein hinzuzufügendes oder zu entfernendes Label angeben.')
        if any(not n.strip() or self.token in n for n in names):
            raise AccessError('Ungültiger Labelname.')
        ids = self.label_ids(names)
        current = self._raw_issue(iid)
        changes = {}
        if add:
            changes['addedLabelIds'] = [ids[n] for n in add]
        if remove:
            changes['removedLabelIds'] = [ids[n] for n in remove]
        return self._update(current['id'], changes)

    def _update(self, issue_id, changes):
        data = self.call(f'''mutation($id: String!, $input: IssueUpdateInput!) {{
          issueUpdate(id: $id, input: $input) {{ success issue {{ {ISSUE_FIELDS} }} }} }}''',
                         {'id': issue_id, 'input': changes})
        result = self._success(data, 'issueUpdate')
        return self._normalize(result['issue']) if result.get('issue') else result

    @staticmethod
    def _success(data, name):
        result = data.get(name)
        if not isinstance(result, dict) or result.get('success') is not True:
            raise AccessError('Linear hat die Änderung nicht bestätigt.')
        return result

    # --- dispatcher support ----------------------------------------------
    def candidates(self, enabled_at):
        """Yield (number, history id) for a new human-set RE-Eingang, as the GitLab dispatcher does."""
        query = f'''query($key: String!, $after: String) {{
          issues(first: 100, after: $after, filter: {{
            team: {{ key: {{ eq: $key }} }},
            labels: {{ some: {{ name: {{ eq: "{ENTRY}" }} }} }},
            state: {{ type: {{ nin: {json.dumps(CLOSED_STATES)} }} }} }}) {{
            nodes {{ {ISSUE_FIELDS} }} pageInfo {{ hasNextPage endCursor }} }} }}'''
        entry_id = None
        start = datetime.fromisoformat(enabled_at)
        for nodes in self._pages(query, {'key': self.key}, ('issues',)):
            for raw in nodes:
                if (raw.get('team') or {}).get('key') != self.key:
                    raise ValueError('Issue gehört nicht zum gebundenen Team.')
                issue = self._normalize(raw)
                if issue['state'] != 'opened' or set(issue['labels']) & set(PHASES) != {ENTRY}:
                    continue
                if entry_id is None:
                    entry_id = self.label_ids([ENTRY])[ENTRY]
                relevant = [h for h in self.history(issue['iid'])
                            if entry_id in (h.get('addedLabelIds') or []) + (h.get('removedLabelIds') or [])]
                if not relevant:
                    continue
                event = max(relevant, key=lambda h: h['createdAt'])
                actor = event.get('actor') or {}
                if (entry_id in (event.get('addedLabelIds') or []) and actor.get('id')
                        and actor['id'] != self.user['id'] and actor.get('app') is not True
                        and not event.get('botActor')
                        and datetime.fromisoformat(event['createdAt'].replace('Z', '+00:00')) >= start):
                    yield issue['iid'], event['id']


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--project-root', type=Path, required=True)
    parser.add_argument('--project-url', required=True, help='https://linear.app/<workspace>/team/<KEY>')
    commands = parser.add_subparsers(dest='operation', required=True)
    commands.add_parser('check')
    for name in ('show', 'comments', 'comment', 'describe', 'labels', 'phase'):
        command = commands.add_parser(name)
        command.add_argument('issue', type=int, help='Nummer im Team, zum Beispiel 12 für SLE-12')
        if name == 'comments':
            command.add_argument('--page', type=int, default=1)
        if name in ('comment', 'describe'):
            command.add_argument('--body-file', type=Path, required=True)
        if name == 'describe':
            command.add_argument('--expected-updated-at', required=True)
        if name == 'phase':
            command.add_argument('phase_name', choices=PHASES)
            command.add_argument('--expected-updated-at', required=True)
        if name == 'labels':
            command.add_argument('--add', action='append', default=[])
            command.add_argument('--remove', action='append', default=[])
    args = parser.parse_args(argv)
    token = None
    try:
        project_location(args.project_url)
        token = local_token(args.project_root)
        bot = Analyst(args.project_url, token)
        op = args.operation
        if op == 'check': result = bot.check()
        elif op == 'show': result = bot.show(args.issue)
        elif op == 'comments': result = bot.comments(args.issue, args.page)
        elif op == 'phase': result = bot.phase(args.issue, args.phase_name, args.expected_updated_at)
        elif op == 'labels': result = bot.labels(args.issue, args.add, args.remove)
        else:
            if args.body_file.resolve() == (args.project_root / ENV_NAME).resolve():
                raise AccessError('Die Zugangsdatei ist kein Beitragstext.')
            result = bot.write(args.issue, 'comment' if op == 'comment' else 'describe',
                               args.body_file.read_text(encoding='utf-8-sig'), getattr(args, 'expected_updated_at', None))
        print(json.dumps(result, ensure_ascii=False).replace(token, '[REDACTED]'))
        return 0
    except (AccessError, OSError, UnicodeError, ValueError, TypeError, KeyError):
        # No raw network errors, secret values or response bodies in failure reports.
        error = sys.exc_info()[1]
        message = str(error) if isinstance(error, AccessError) else 'Zugriff oder Eingabedatei nicht auswertbar.'
        print(json.dumps({'error': message.replace(token, '[REDACTED]') if token else message}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
