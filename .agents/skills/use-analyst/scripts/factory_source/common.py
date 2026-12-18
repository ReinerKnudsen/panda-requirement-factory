"""Pieces every connector shares: errors, phases, local token file, safe HTTP opener."""
from __future__ import annotations

import os
from pathlib import Path
import re
import subprocess
from urllib.request import HTTPRedirectHandler, build_opener

ENV_NAME = '.env.analyst'
ENTRY = 'RE-Eingang'
PHASES = ('RE-Eingang', 'RE-Analyse', 'RE-Umfang-zur-Sichtung', 'RE-Umfang-bestaetigt', 'RE-Design', 'RE-QS')
# Colour (hex, no '#') and description for newly created phase labels; existing labels stay as they are.
PHASE_LABELS = {
    'RE-Eingang': ('6B7280', 'Featureidee aufgenommen'),
    'RE-Analyse': ('1D4ED8', 'Fachlichen Featureumfang gemeinsam klären'),
    'RE-Umfang-zur-Sichtung': ('D97706', 'Umfangsentwurf zur RE-Sichtung vorgelegt'),
    'RE-Umfang-bestaetigt': ('15803D', 'RE hat den referenzierten Featureumfang bestätigt'),
    'RE-Design': ('7C3AED', 'Feature nach ausdrücklichem Auftrag an Requirements Designer übergeben'),
    'RE-QS': ('0891B2', 'Konsistenzprüfung durch Integrator'),
}


class AccessError(Exception):
    """A refusal that is safe to show: no token, no raw response body."""


def git_check(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)


def local_token(root, key):
    """Read exactly one value for `key` from the ignored, private .env.analyst of the checkout."""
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


def no_redirect(source_name):
    """A redirect handler that refuses every redirect, so a token never travels to another host."""
    class NoRedirect(HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            raise AccessError(f'{source_name}-Weiterleitung abgelehnt; kanonische URL prüfen.')
    return NoRedirect


def opener(source_name):
    return build_opener(no_redirect(source_name)())


def guard_text(body, token):
    """Refuse empty contributions and anything that contains the token."""
    if not body.strip() or (token and token in body):
        raise AccessError('Leerer Text oder Zugangsdaten im Beitrag; nichts veröffentlicht.')


def positive(number, what='Issue-Nummer'):
    if not isinstance(number, int) or isinstance(number, bool) or number < 1:
        raise AccessError(f'Positive {what} angeben.')
    return number
