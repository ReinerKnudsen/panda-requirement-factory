#!/usr/bin/env python3
"""Project-scoped GitLab issue access with a local, ignored bot token file."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENV_NAME = '.env.analyst'
TOKEN_KEY = 'GITLAB_ANALYST_TOKEN'
PHASES = ('RE-Eingang', 'RE-Analyse', 'RE-Umfang-zur-Sichtung', 'RE-Umfang-bestaetigt', 'RE-Design', 'RE-QS')


class AccessError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise AccessError('GitLab-Weiterleitung abgelehnt; kanonische Projekt-URL prüfen.')


def project_location(url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise AccessError('Eine HTTPS-Projekt-URL ohne Zugangsdaten, Query oder Fragment angeben.')
    path = parsed.path.strip('/')
    if path.endswith('.git'):
        path = path[:-4]
    if len(path.split('/')) < 2 or any(p in ('', '.', '..', '-') for p in path.split('/')) or '%' in path:
        raise AccessError('Kanonische Projekt-URL mit Namespace und Projekt angeben.')
    return 'https://' + parsed.netloc, path


def git_check(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)


def local_token(root, key=TOKEN_KEY):
    root = Path(root).resolve()
    top = git_check(root, 'rev-parse', '--show-toplevel')
    if top.returncode or Path(top.stdout.strip()).resolve() != root:
        raise AccessError('Die Wurzel des Fachprojekt-Checkouts angeben.')
    secret = root / ENV_NAME
    if secret.is_symlink() or not secret.is_file():
        raise AccessError('Lokale reguläre .env.analyst fehlt; keine Anmeldung wird ersatzweise verwendet.')
    if git_check(root, 'ls-files', '--error-unmatch', '--', ENV_NAME).returncode == 0:
        raise AccessError('.env.analyst ist versioniert; Zugriff bis zur Klärung abgebrochen.')
    if git_check(root, 'check-ignore', '-q', '--', ENV_NAME).returncode != 0:
        raise AccessError('.env.analyst wird nicht nachweislich von Git ignoriert.')
    if os.name == 'posix' and secret.stat().st_mode & 0o077:
        raise AccessError('Dateirechte begrenzen: chmod 600 .env.analyst')
    if secret.stat().st_size > 65536:
        raise AccessError('Unerwartet große .env.analyst; Inhalt lokal prüfen.')
    values = []
    for line in secret.read_text(encoding='utf-8-sig').splitlines():
        match = re.fullmatch(r'\s*(?:export\s+)?' + re.escape(key) + r'\s*=\s*(.*?)\s*', line)
        if match:
            value = match[1]
            if value.startswith(('"', "'")):
                if len(value) < 2 or value[-1] != value[0]:
                    raise AccessError('Tokenwert hat unvollständige Anführungszeichen.')
                value = value[1:-1]
            values.append(value)
    if len(values) != 1 or not values[0] or any(c.isspace() for c in values[0]):
        raise AccessError(f'Genau einen nichtleeren {key} ohne Leerzeichen hinterlegen.')
    return values[0]


class Transport:
    def __init__(self, base, token):
        self.base, self.token = base, token
        self.opener = build_opener(NoRedirect())

    def __call__(self, method, endpoint, payload=None):
        body = json.dumps(payload).encode() if payload is not None else None
        request = Request(self.base + '/api/v4/' + endpoint, data=body, method=method,
                          headers={'PRIVATE-TOKEN': self.token, 'Accept': 'application/json',
                                   'Content-Type': 'application/json'})
        try:
            with self.opener.open(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            raise AccessError(f'GitLab-Zugriff fehlgeschlagen (HTTP {error.code}); Token, Rolle und Ziel prüfen.') from None
        except (URLError, TimeoutError, ValueError, OSError):
            raise AccessError('GitLab-Antwort nicht erreichbar oder nicht auswertbar; TLS und Verbindung prüfen.') from None


class Analyst:
    def __init__(self, project_url, token, transport=None):
        base, path = project_location(project_url)
        self.token = token
        self.call = transport or Transport(base, token)
        self.user = self.call('GET', 'user')
        self.project = self.call('GET', 'projects/' + quote(path, safe=''))
        if not isinstance(self.user, dict) or not isinstance(self.project, dict):
            raise AccessError('Unerwartete GitLab-Antwort bei der Identitätsprüfung.')
        project_id = self.project.get('id')
        if not isinstance(project_id, int) or self.project.get('path_with_namespace') != path:
            raise AccessError('GitLab-Antwort passt nicht zum beauftragten Projekt.')
        username = self.user.get('username', '')
        if self.user.get('bot') is not True or not username.startswith(f'project_{project_id}_bot_'):
            raise AccessError('Zugang ist nicht der Projektbot dieses Fachprojekts; keine persönliche Anmeldung als Ersatz.')
        self.prefix = f'projects/{project_id}/'

    def issue_path(self, iid):
        if not isinstance(iid, int) or iid < 1:
            raise AccessError('Positive Issue-Nummer angeben.')
        return self.prefix + f'issues/{iid}'

    def check(self):
        return {'bot': {k: self.user.get(k) for k in ('id', 'username', 'name')},
                'project_id': self.project['id'], 'read_access_verified': True,
                'write_access_verified': False}

    def show(self, iid):
        issue = self.call('GET', self.issue_path(iid))
        if not isinstance(issue, dict):
            raise AccessError('Unerwartete Issue-Antwort.')
        return issue

    def comments(self, iid, page=1):
        if page < 1:
            raise AccessError('Positive Seitennummer angeben.')
        notes = self.call('GET', self.issue_path(iid) + '/notes?' + urlencode({'page': page, 'per_page': 100, 'sort': 'asc'}))
        if not isinstance(notes, list):
            raise AccessError('Unerwartete Kommentar-Antwort.')
        return {'page': page, 'may_have_more': len(notes) == 100, 'comments': notes}

    def write(self, iid, kind, body, expected=None):
        if not body.strip() or self.token in body:
            raise AccessError('Leerer Text oder Zugangsdaten im Beitrag; nichts veröffentlicht.')
        endpoint = self.issue_path(iid)
        if kind == 'comment':
            return self.call('POST', endpoint + '/notes', {'body': body})
        current = self.show(iid)
        if not expected or current.get('updated_at') != expected:
            raise AccessError('Issue wurde zwischenzeitlich geändert; neu lesen und Entwurf abgleichen.')
        # GitLab offers no atomic compare-and-swap here; the session must coordinate writers.
        return self.call('PUT', endpoint, {'description': body})

    def phase(self, iid, name, expected):
        if name not in PHASES:
            raise AccessError('Unbekannte RE-Phase.')
        current = self.show(iid)
        if not expected or current.get('updated_at') != expected:
            raise AccessError('Issue wurde zwischenzeitlich geändert; Phase nach erneutem Lesen prüfen.')
        labels = current.get('labels', [])
        remove = [label for label in PHASES if label != name and label in labels]
        if name in labels and not remove:
            return current
        return self.labels(iid, [name], remove)

    def labels(self, iid, add, remove):
        payload = {}
        for field, names in (('add_labels', add), ('remove_labels', remove)):
            if names:
                if any(not name.strip() or ',' in name or self.token in name for name in names):
                    raise AccessError('Ungültiger Labelname.')
                payload[field] = ','.join(names)
        if not payload:
            raise AccessError('Mindestens ein hinzuzufügendes oder zu entfernendes Label angeben.')
        return self.call('PUT', self.issue_path(iid), payload)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, required=True)
    parser.add_argument('--project-url', required=True)
    commands = parser.add_subparsers(dest='operation', required=True)
    commands.add_parser('check')
    for name in ('show', 'comments', 'comment', 'describe', 'labels', 'phase'):
        command = commands.add_parser(name)
        command.add_argument('issue', type=int)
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
        output = json.dumps(result, ensure_ascii=False)
        print(output.replace(token, '[REDACTED]'))
        return 0
    except (AccessError, OSError, UnicodeError, ValueError, TypeError):
        # No raw network errors, secret values or response bodies in failure reports.
        error = sys.exc_info()[1]
        message = str(error) if isinstance(error, AccessError) else 'Zugriff oder Eingabedatei nicht auswertbar.'
        print(json.dumps({'error': message.replace(token, '[REDACTED]') if token else message}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
