#!/usr/bin/env python3
"""Local, worktree-shared Factory activity journal and read-only dashboard (stdlib)."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import threading
from urllib.parse import urlsplit
import uuid

STATES = ('queued', 'running', 'waiting', 'completed', 'failed', 'cancelled')
TERMINAL = {'completed', 'failed', 'cancelled'}
OVERVIEW_KINDS = {'focus', 'decision', 'discovery'}
TRANSITIONS = {
    'queued': {'running', 'cancelled'},
    'running': {'waiting', *TERMINAL},
    'waiting': {'running', *TERMINAL},
}


def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds')


def location(root):
    root = Path(root).resolve()
    common = subprocess.check_output(
        ['git', '-C', str(root), 'rev-parse', '--git-common-dir'],
        stderr=subprocess.PIPE, text=True).strip()
    return (root / common).resolve() / 'factory-activity' / 'activity.sqlite3'


@contextmanager
def database(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path, timeout=15)
    con.row_factory = sqlite3.Row
    try:
        con.execute('PRAGMA foreign_keys=ON')
        con.executescript('''
            CREATE TABLE IF NOT EXISTS runs (
                id TEXT PRIMARY KEY, role TEXT NOT NULL, title TEXT NOT NULL,
                issue TEXT NOT NULL, input_ref TEXT NOT NULL,
                workspace TEXT NOT NULL, session TEXT NOT NULL,
                status TEXT NOT NULL, detail TEXT NOT NULL, result TEXT NOT NULL,
                created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
                heartbeat_at TEXT, version INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS events (
                sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL REFERENCES runs(id),
                at TEXT NOT NULL, status TEXT NOT NULL, detail TEXT NOT NULL,
                result TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS overview_items (
                id TEXT PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL,
                summary TEXT NOT NULL, source TEXT NOT NULL, recommendation TEXT NOT NULL,
                status TEXT NOT NULL, outcome TEXT NOT NULL,
                updated_at TEXT NOT NULL, version INTEGER NOT NULL);
            CREATE UNIQUE INDEX IF NOT EXISTS one_open_focus
                ON overview_items(kind) WHERE kind='focus' AND status='open';
            CREATE TABLE IF NOT EXISTS overview_events (
                sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                item_id TEXT NOT NULL REFERENCES overview_items(id),
                at TEXT NOT NULL, payload TEXT NOT NULL);
        ''')
        con.execute('BEGIN IMMEDIATE')
        yield con
        con.commit()
    except BaseException:
        con.rollback()
        raise
    finally:
        con.close()


def read_run(con, run_id):
    row = con.execute('SELECT * FROM runs WHERE id=?', (run_id,)).fetchone()
    if row is None:
        raise ValueError('Unbekannte Auftrags-ID.')
    return dict(row)


def create(path, *, role, title, issue='', input_ref='', workspace='', session=''):
    if not role.strip() or not title.strip() or not input_ref.strip():
        raise ValueError('Rolle, Auftrag und Eingabestand sind erforderlich.')
    at, run_id = now(), str(uuid.uuid4())
    with database(path) as con:
        con.execute('INSERT INTO runs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (
            run_id, role, title, issue, input_ref, workspace, session,
            'queued', '', '', at, at, None, 1))
        con.execute('INSERT INTO events(run_id,at,status,detail,result) VALUES (?,?,?,?,?)',
                    (run_id, at, 'queued', '', ''))
        return read_run(con, run_id)


def change(path, run_id, state, detail='', result='', expected_version=None):
    with database(path) as con:
        row = read_run(con, run_id)
        if expected_version is not None and row['version'] != expected_version:
            raise ValueError('Auftrag wurde zwischenzeitlich geändert; aktuellen Stand lesen.')
        if state not in TRANSITIONS.get(row['status'], set()):
            raise ValueError(f"Unzulässiger Übergang: {row['status']} → {state}.")
        if state == 'waiting' and not detail.strip():
            raise ValueError('Bei Rückfragen ist anzugeben, worauf gewartet wird.')
        if state == 'completed' and not result.strip():
            raise ValueError('Zum Abschluss ist ein Ergebnisverweis erforderlich.')
        if state in {'failed', 'cancelled'} and not detail.strip():
            raise ValueError('Fehler beziehungsweise Abbruch benötigen einen Grund.')
        at = now()
        con.execute('''UPDATE runs SET status=?,detail=?,result=?,updated_at=?,
                       heartbeat_at=?,version=version+1 WHERE id=?''',
                    (state, detail, result, at, at if state == 'running' else row['heartbeat_at'], run_id))
        con.execute('INSERT INTO events(run_id,at,status,detail,result) VALUES (?,?,?,?,?)',
                    (run_id, at, state, detail, result))
        return read_run(con, run_id)


def heartbeat(path, run_id):
    with database(path) as con:
        row = read_run(con, run_id)
        if row['status'] != 'running':
            raise ValueError('Aktivmeldungen gelten nur für laufende Aufträge.')
        con.execute('UPDATE runs SET heartbeat_at=? WHERE id=?', (now(), run_id))


def put_overview(path, item):
    """Version-checked assistant-maintained reading view, not a second backlog."""
    required = {'id', 'kind', 'title', 'summary', 'source', 'expected_version'}
    if not isinstance(item, dict) or not required <= item.keys():
        raise ValueError('Übersichtseintrag benötigt ID, Art, Titel, Kurzstand, Quelle und expected_version.')
    if set(item) - required - {'recommendation'}:
        raise ValueError('Unbekannte Felder im Übersichtseintrag.')
    for key in required - {'expected_version'}:
        if not isinstance(item[key], str) or not item[key].strip() or len(item[key]) > 4000:
            raise ValueError(f'Ungültiges Übersichtsfeld: {key}.')
    recommendation = item.get('recommendation', '')
    if not isinstance(recommendation, str) or len(recommendation) > 4000:
        raise ValueError('Ungültiger Vorschlag.')
    if item['kind'] not in OVERVIEW_KINDS:
        raise ValueError('Art muss focus, decision oder discovery sein.')
    if type(item['expected_version']) is not int or item['expected_version'] < 0:
        raise ValueError('expected_version muss eine nichtnegative Ganzzahl sein.')
    with database(path) as con:
        old = con.execute('SELECT * FROM overview_items WHERE id=?', (item['id'],)).fetchone()
        if (old['version'] if old else 0) != item['expected_version']:
            raise ValueError('Übersicht zwischenzeitlich geändert; aktuellen Stand lesen.')
        if old and (old['kind'] != item['kind'] or old['status'] != 'open'):
            raise ValueError('Art und abgeschlossene Einträge erhalten; für neue Sachverhalte neue ID verwenden.')
        if item['kind'] == 'focus' and con.execute(
                "SELECT 1 FROM overview_items WHERE kind='focus' AND status='open' AND id<>?",
                (item['id'],)).fetchone():
            raise ValueError('Es gibt bereits einen aktuellen Fokus; diesen fortschreiben oder begründet abschließen.')
        at = now()
        row = dict(id=item['id'], kind=item['kind'], title=item['title'], summary=item['summary'],
                   source=item['source'], recommendation=recommendation, status='open', outcome='',
                   updated_at=at, version=item['expected_version'] + 1)
        con.execute('''INSERT INTO overview_items VALUES (:id,:kind,:title,:summary,:source,
                       :recommendation,:status,:outcome,:updated_at,:version)
                       ON CONFLICT(id) DO UPDATE SET title=excluded.title,summary=excluded.summary,
                       source=excluded.source,recommendation=excluded.recommendation,
                       updated_at=excluded.updated_at,version=excluded.version''', row)
        con.execute('INSERT INTO overview_events(item_id,at,payload) VALUES (?,?,?)',
                    (row['id'], at, json.dumps(row, ensure_ascii=False)))
        return row


def close_overview(path, item_id, expected_version, outcome):
    if not outcome.strip():
        raise ValueError('Erledigung oder Zurückstellung benötigt einen Ergebnis-/Weiterführungsverweis.')
    with database(path) as con:
        old = con.execute('SELECT * FROM overview_items WHERE id=?', (item_id,)).fetchone()
        if not old or old['version'] != expected_version or old['status'] != 'open':
            raise ValueError('Übersichtseintrag unbekannt, geändert oder bereits abgeschlossen.')
        row = dict(old)
        row.update(status='closed', outcome=outcome, updated_at=now(), version=expected_version + 1)
        con.execute('''UPDATE overview_items SET status=:status,outcome=:outcome,
                       updated_at=:updated_at,version=:version WHERE id=:id''', row)
        con.execute('INSERT INTO overview_events(item_id,at,payload) VALUES (?,?,?)',
                    (row['id'], row['updated_at'], json.dumps(row, ensure_ascii=False)))
        return row


def snapshot(path, stale_seconds=120):
    # Read-only connection: serving the board never changes worker states.
    con = sqlite3.connect(Path(path).as_uri() + '?mode=ro', uri=True, timeout=15)
    con.row_factory = sqlite3.Row
    try:
        con.execute('BEGIN')
        runs = [dict(r) for r in con.execute('SELECT * FROM runs ORDER BY created_at DESC')]
        events = [dict(e) for e in con.execute('SELECT * FROM events ORDER BY sequence')]
        has_overview = con.execute("SELECT 1 FROM sqlite_master WHERE name='overview_items'").fetchone()
        items = [dict(r) for r in con.execute('SELECT * FROM overview_items ORDER BY updated_at DESC')] if has_overview else []
        has_dispatch = con.execute("SELECT 1 FROM sqlite_master WHERE name='dispatch_health'").fetchone()
        service = con.execute('SELECT * FROM dispatch_health WHERE id=1').fetchone() if has_dispatch else None
        service = dict(service) if service else None
    finally:
        con.close()
    at = datetime.now(timezone.utc)
    if service:
        service['stale'] = (at - datetime.fromisoformat(service['updated_at'])).total_seconds() > 120
    for row in runs:
        row['stale'] = row['status'] == 'running' and (
            not row['heartbeat_at'] or
            (at - datetime.fromisoformat(row['heartbeat_at'])).total_seconds() > stale_seconds)
    return {'as_of': at.isoformat(), 'stale_seconds': stale_seconds,
            'runs': runs, 'events': events, 'overview': items, 'dispatcher': service}


def server(path, port=8765):
    html = Path(__file__).with_suffix('.html').read_bytes()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            # Only same-origin browser reads; no remote binding or mutation endpoint.
            host = self.headers.get('Host', '')
            allowed = {f'127.0.0.1:{self.server.server_port}', f'localhost:{self.server.server_port}'}
            origin = self.headers.get('Origin')
            if (host not in allowed or self.headers.get('Sec-Fetch-Site') == 'cross-site'
                    or (origin and origin not in {f'http://{h}' for h in allowed})):
                self.send_error(403)
                return
            route = urlsplit(self.path).path
            if route == '/':
                body, mime = html, 'text/html; charset=utf-8'
            elif route == '/api/activity':
                body, mime = json.dumps(snapshot(path), ensure_ascii=False).encode(), 'application/json; charset=utf-8'
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass

    return ThreadingHTTPServer(('127.0.0.1', port), Handler)


def track(path, run_id, command, result, interval=15, workspace=None):
    """Track an explicitly supplied process; never guesses a worker command."""
    if not command:
        raise ValueError('Ein expliziter Prozessaufruf nach -- ist erforderlich.')
    if not result.strip():
        raise ValueError('Ein erwarteter Ergebnisverweis ist erforderlich.')
    change(path, run_id, 'running')
    stop = threading.Event()

    def pulse():
        while not stop.wait(interval):
            try:
                heartbeat(path, run_id)
            except ValueError:
                # Waiting is explicit and must not be changed by a heartbeat.
                pass
            except sqlite3.Error:
                print('Aktivmeldung fehlgeschlagen; Übersicht kann veraltet sein.', file=sys.stderr)

    thread = threading.Thread(target=pulse, daemon=True)
    thread.start()
    process = None
    try:
        process = subprocess.Popen(command, cwd=workspace)
        code = process.wait()
    except KeyboardInterrupt:
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        code = 130
    except OSError:
        code = 127
    finally:
        stop.set()
        thread.join()
    # A supervisor may already have recorded an explicit terminal state.
    with database(path) as con:
        row = read_run(con, run_id)
    if row['status'] not in TERMINAL:
        try:
            change(path, run_id,
                   'completed' if code == 0 else 'cancelled' if code == 130 else 'failed',
                   '' if code == 0 else f'Prozessende mit Exitcode {code}.',
                   result if code == 0 else '', expected_version=row['version'])
        except ValueError:
            print('Status parallel geändert; Abschluss bitte anhand des Prozessendes prüfen.', file=sys.stderr)
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest='operation', required=True)
    add = sub.add_parser('create', help='Auftrag registrieren, startet keinen Worker')
    for field in ('role', 'title', 'input-ref'):
        add.add_argument('--' + field, required=True)
    for field in ('issue', 'session'):
        add.add_argument('--' + field, default='')
    update = sub.add_parser('status')
    update.add_argument('run_id')
    update.add_argument('state', choices=STATES)
    update.add_argument('--detail', default='')
    update.add_argument('--result', default='')
    update.add_argument('--expected-version', type=int)
    pulse = sub.add_parser('heartbeat')
    pulse.add_argument('run_id')
    sub.add_parser('list')
    overview = sub.add_parser('overview-put', help='Lesesicht aus führenden Unterlagen pflegen')
    overview.add_argument('--body-file', type=Path, required=True)
    close = sub.add_parser('overview-close', help='Eintrag mit Ergebnisverweis abschließen')
    close.add_argument('item_id')
    close.add_argument('--expected-version', required=True, type=int)
    close.add_argument('--outcome', required=True)
    serve = sub.add_parser('serve')
    serve.add_argument('--port', type=int, default=8765)
    wrapped = sub.add_parser('track')
    wrapped.add_argument('run_id')
    wrapped.add_argument('--result', required=True)
    raw = list(sys.argv[1:] if argv is None else argv)
    command = []
    if '--' in raw:
        split = raw.index('--')
        raw, command = raw[:split], raw[split + 1:]
    args = parser.parse_args(raw)
    if command and args.operation != 'track':
        parser.error('Ein Prozessaufruf ist nur mit track zulässig.')
    try:
        path = location(args.project_root)
        if args.operation == 'create':
            output = create(path, role=args.role, title=args.title, issue=args.issue,
                            input_ref=args.input_ref, workspace=str(args.project_root.resolve()), session=args.session)
        elif args.operation == 'status':
            output = change(path, args.run_id, args.state, args.detail, args.result, args.expected_version)
        elif args.operation == 'heartbeat':
            heartbeat(path, args.run_id)
            output = {'heartbeat': 'ok', 'run_id': args.run_id}
        elif args.operation == 'overview-put':
            if args.body_file.stat().st_size > 32768:
                raise ValueError('Übersichtseintrag zu groß; nur kurze Zusammenfassung und Quellenverweis ablegen.')
            output = put_overview(path, json.loads(args.body_file.read_text(encoding='utf-8-sig')))
        elif args.operation == 'overview-close':
            output = close_overview(path, args.item_id, args.expected_version, args.outcome)
        elif args.operation == 'track':
            return track(path, args.run_id, command, args.result, workspace=args.project_root.resolve())
        else:
            with database(path):
                pass
            if args.operation == 'list':
                output = snapshot(path)
            else:
                with server(path, args.port) as httpd:
                    print(f'Factory-Übersicht: http://127.0.0.1:{httpd.server_port}', flush=True)
                    try:
                        httpd.serve_forever()
                    except KeyboardInterrupt:
                        pass
                return 0
        print(json.dumps(output, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, sqlite3.Error, subprocess.CalledProcessError) as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
