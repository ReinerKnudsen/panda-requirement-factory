"""GitHub Issues connector: one repository, a machine account or GitHub App, labels and flat comments.

GitHub comments have no threads. Answers name the question they answer:
"F2.1: Ja, aber nur innerhalb von 14 Tagen." (see model.question_ids).
"""
from __future__ import annotations

from datetime import datetime
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request

from .base import Connector
from .common import ENTRY, PHASE_LABELS, PHASES, AccessError, guard_text, no_redirect, opener, positive
from .model import AUTOMATION, BOT, HUMAN, Actor

API = 'https://api.github.com'
NAME = re.compile(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})')
REPO = re.compile(r'[A-Za-z0-9._-]{1,100}')


def project_location(url):
    """Accept exactly https://github.com/<owner>/<repo> and return (owner, repo)."""
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or parsed.hostname != 'github.com' or parsed.port or parsed.username
            or parsed.password or parsed.query or parsed.fragment):
        raise AccessError('Eine Repository-URL der Form https://github.com/<owner>/<repo> angeben.')
    parts = parsed.path.strip('/').removesuffix('.git').split('/')
    if len(parts) != 2 or not NAME.fullmatch(parts[0]) or not REPO.fullmatch(parts[1]) or parts[1] in ('.', '..'):
        raise AccessError('Eine Repository-URL der Form https://github.com/<owner>/<repo> angeben.')
    return parts[0], parts[1]


NoRedirect = no_redirect('GitHub')


def transport_args(url, token):
    return (token,)


class Transport:
    def __init__(self, token):
        self.token = token
        self.opener = opener('GitHub')

    def __call__(self, method, endpoint, payload=None):
        body = json.dumps(payload).encode() if payload is not None else None
        request = Request(API + '/' + endpoint, data=body, method=method,
                          headers={'Authorization': 'Bearer ' + self.token, 'Accept': 'application/vnd.github+json',
                                   'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json',
                                   'User-Agent': 'requirement-factory'})
        try:
            with self.opener.open(request, timeout=30) as response:
                raw = response.read()
                return json.loads(raw) if raw else {}
        except HTTPError as error:
            raise AccessError(f'GitHub-Zugriff fehlgeschlagen (HTTP {error.code} bei {method} {endpoint.split("?")[0]}); '
                              'Token, Rechte und Repository prüfen.') from None
        except (URLError, TimeoutError, ValueError, OSError):
            raise AccessError('GitHub-Antwort nicht erreichbar oder nicht auswertbar; TLS und Verbindung prüfen.') from None


class GitHubConnector(Connector):
    name = 'github'
    token_key = 'GITHUB_ANALYST_TOKEN'
    capabilities = frozenset({'push_events'})

    def __init__(self, project_url, token, transport=None):
        owner, repo = project_location(project_url)
        if token.startswith('ghp_'):
            raise AccessError('Klassischer Personal Access Token abgelehnt; Fine-grained Token eines Maschinenkontos '
                              'oder Installations-Token einer GitHub App verwenden.')
        self.token, self.owner, self.repo = token, owner, repo
        self.call = transport or Transport(token)
        repository = self.call('GET', f'repos/{owner}/{repo}')
        if not isinstance(repository, dict) or repository.get('full_name', '').lower() != f'{owner}/{repo}'.lower():
            raise AccessError('GitHub-Antwort passt nicht zum beauftragten Repository.')
        if not repository.get('has_issues', True):
            raise AccessError('Issues sind in diesem Repository abgeschaltet.')
        self.user = self._identity(token)
        self.prefix = f'repos/{owner}/{repo}/'
        # Same keys the dispatcher reads; the id becomes part of a folder name, so no slash.
        self.project = {'id': f'{owner}-{repo}', 'web_url': f'https://github.com/{owner}/{repo}',
                        'default_branch': repository.get('default_branch')}

    def _identity(self, token):
        """A GitHub App installation (ghs_) acts as <app>[bot]; a fine-grained token acts as its account."""
        if token.startswith('ghs_'):
            return {'id': None, 'login': None, 'type': 'Bot', 'app_installation': True}
        user = self.call('GET', 'user')
        if not isinstance(user, dict) or not user.get('id'):
            raise AccessError('Unerwartete GitHub-Antwort bei der Identitätsprüfung.')
        return {'id': user['id'], 'login': user.get('login'), 'name': user.get('name'), 'type': user.get('type')}

    # --- addressing -------------------------------------------------------
    def issue_path(self, iid):
        return self.prefix + f'issues/{positive(iid)}'

    def issue_url(self, iid):
        return self.project['web_url'] + f'/issues/{positive(iid)}'

    def same_issue(self, reference, iid):
        try:
            value = urlsplit(reference)
            return (value.scheme == 'https' and value.netloc.lower() == 'github.com'
                    and value.path.rstrip('/').lower() == f'/{self.owner}/{self.repo}/issues/{iid}'.lower())
        except (ValueError, TypeError):
            return False

    # --- reading ----------------------------------------------------------
    def check(self):
        return {'bot': {k: self.user.get(k) for k in ('id', 'login', 'name', 'type')},
                'project_id': self.project['id'], 'read_access_verified': True, 'write_access_verified': False}

    def _raw_issue(self, iid):
        issue = self.call('GET', self.issue_path(iid))
        if not isinstance(issue, dict) or issue.get('number') != iid:
            raise AccessError('Unerwartete Issue-Antwort.')
        if issue.get('pull_request'):
            raise AccessError('Nummer gehört zu einem Pull Request, nicht zu einem Issue.')
        return issue

    @staticmethod
    def _normalize(issue):
        """GitLab-like shape: iid, state opened/closed, label names, updated_at."""
        return {'iid': issue['number'], 'title': issue.get('title'), 'description': issue.get('body') or '',
                'state': 'opened' if issue.get('state') == 'open' else 'closed', 'web_url': issue.get('html_url'),
                'labels': [label['name'] for label in issue.get('labels') or [] if isinstance(label, dict)],
                'updated_at': issue.get('updated_at')}

    def show(self, iid):
        return self._normalize(self._raw_issue(iid))

    def comments(self, iid, page=1):
        positive(page, 'Seitennummer')
        self._raw_issue(iid)
        notes = self.call('GET', self.issue_path(iid) + '/comments?' + urlencode({'page': page, 'per_page': 100}))
        if not isinstance(notes, list):
            raise AccessError('Unerwartete Kommentar-Antwort.')
        return {'page': page, 'may_have_more': len(notes) == 100, 'comments': notes}

    def pages(self, endpoint):
        for page in range(1, 101):
            data = self.call('GET', endpoint + ('&' if '?' in endpoint else '?') + urlencode({'per_page': 100, 'page': page}))
            if not isinstance(data, list):
                raise ValueError('Unerwartete GitHub-Listenantwort.')
            yield from data
            if len(data) < 100:
                return
        raise ValueError('Mehr als 100 Seiten; Auswahl vor weiterer Verarbeitung begrenzen.')

    def is_self(self, user):
        user = user or {}
        if self.user.get('app_installation'):
            return False  # an installation token cannot ask who it is; its posts carry type Bot
        return user.get('id') == self.user.get('id')

    def actor(self, user):
        user = user or {}
        is_self = self.is_self(user)
        # A machine account is type "User" on GitHub; its own posts still count as the bot's.
        kind = BOT if user.get('type') == 'Bot' or is_self else HUMAN
        return Actor(id=str(user.get('id', '')), name=user.get('login') or '', kind=kind, is_self=is_self)

    def contributions(self, iid):
        self._raw_issue(iid)
        return [self.contribution(c.get('id'), self.actor(c.get('user')), c.get('created_at'), c.get('body'))
                for c in self.pages(self.issue_path(iid) + '/comments')]

    # --- writing ----------------------------------------------------------
    def write(self, iid, kind, body, expected=None):
        guard_text(body, self.token)
        current = self.show(iid)
        if kind == 'comment':
            return self.call('POST', self.issue_path(iid) + '/comments', {'body': body})
        if not expected or current.get('updated_at') != expected:
            raise AccessError('Issue wurde zwischenzeitlich geändert; neu lesen und Entwurf abgleichen.')
        # GitHub offers no compare-and-swap here; the session must coordinate writers.
        return self._normalize(self.call('PATCH', self.issue_path(iid), {'body': body}))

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
        path = self.issue_path(iid) + '/labels'
        if add:
            self.call('POST', path, {'labels': list(add)})
        for name in remove:
            self.call('DELETE', path + '/' + quote(name, safe=''))
        return self.show(iid)

    def setup_labels(self):
        """Create the missing phase labels of the repository; existing ones keep colour and text."""
        existing = {label.get('name') for label in self.pages(self.prefix + 'labels')}
        created = []
        for name, (color, description) in PHASE_LABELS.items():
            if name not in existing:
                self.call('POST', self.prefix + 'labels', {'name': name, 'color': color, 'description': description})
                created.append(name)
        return {'created': created, 'existing': [n for n in PHASE_LABELS if n in existing]}

    # --- dispatcher support ----------------------------------------------
    def candidates(self, enabled_at):
        """Yield (number, event id) for each open issue whose latest RE-Eingang was added by a person."""
        start = datetime.fromisoformat(enabled_at)
        for issue in self.pages(self.prefix + 'issues?' + urlencode({'state': 'open', 'labels': ENTRY})):
            if issue.get('pull_request'):
                continue
            current = self._normalize(issue)
            if set(current['labels']) & set(PHASES) != {ENTRY}:
                continue
            iid = current['iid']
            events = [e for e in self.pages(self.issue_path(iid) + '/events')
                      if e.get('event') in ('labeled', 'unlabeled') and (e.get('label') or {}).get('name') == ENTRY]
            if not events:
                continue
            event = max(events, key=lambda e: (e.get('created_at') or '', e.get('id') or 0))
            actor = event.get('actor') or {}
            if (event.get('event') == 'labeled' and actor.get('type') == 'User' and not self.is_self(actor)
                    and datetime.fromisoformat(event['created_at'].replace('Z', '+00:00')) >= start):
                yield iid, event['id']


Analyst = GitHubConnector
