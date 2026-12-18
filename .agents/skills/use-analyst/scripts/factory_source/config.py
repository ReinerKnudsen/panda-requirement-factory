"""factory-source.json: which source a product project uses. Written by the initializer.

Example for GitHub:

    {"version": 1, "connector": "github",
     "url": "https://github.com/acme/webshop",
     "credentials": {"file": ".env.analyst", "token": "GITHUB_ANALYST_TOKEN"},
     "engine": "claude"}

"engine" names the AI that runs the workers (claude or codex). Missing means codex,
which is what every project used before the choice existed.

No secret ever goes into this file, only the name of the variable in .env.analyst.
JSON instead of YAML because the helper must run with the Python standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from .common import ENV_NAME, AccessError

CONFIG_NAME = 'factory-source.json'
DEFAULT_TOKENS = {'gitlab': 'GITLAB_ANALYST_TOKEN', 'github': 'GITHUB_ANALYST_TOKEN', 'linear': 'LINEAR_ANALYST_TOKEN'}
ENGINES = ('codex', 'claude')
DEFAULT_ENGINE = 'codex'


@dataclass(frozen=True)
class SourceConfig:
    connector: str
    url: str
    token: str
    repository: str | None = None   # Git remote; needed where the source is not a Git host (Linear)
    engine: str = DEFAULT_ENGINE    # which AI runs the workers for this project

    def to_json(self):
        data = {'version': 1, 'connector': self.connector, 'url': self.url,
                'credentials': {'file': ENV_NAME, 'token': self.token}}
        if self.repository:
            data['repository'] = self.repository
        data['engine'] = self.engine
        return json.dumps(data, indent=2, ensure_ascii=False) + '\n'


def guess_connector(url):
    host = (urlsplit(url).hostname or '').lower()
    if host == 'linear.app':
        return 'linear'
    if host == 'github.com':
        return 'github'
    return 'gitlab'


def checked_engine(engine):
    if engine not in ENGINES:
        raise AccessError(f'{CONFIG_NAME}: engine ist {" oder ".join(ENGINES)}.')
    return engine


def build(url, connector=None, repository=None, engine=DEFAULT_ENGINE):
    connector = connector or guess_connector(url)
    if connector not in DEFAULT_TOKENS:
        raise AccessError(f'Unbekannte Quelle {connector}; erlaubt sind {", ".join(DEFAULT_TOKENS)}.')
    checked_engine(engine)
    if connector == 'linear' and not repository:
        raise AccessError('Für Linear die Git-URL des Fachprojekts als repository angeben.')
    return SourceConfig(connector, url.rstrip('/'), DEFAULT_TOKENS[connector], repository and repository.rstrip('/'), engine)


def parse(text):
    try:
        data = json.loads(text)
    except ValueError:
        raise AccessError(f'{CONFIG_NAME} ist kein gültiges JSON.') from None
    if not isinstance(data, dict) or data.get('version') != 1:
        raise AccessError(f'{CONFIG_NAME}: version 1 erwartet.')
    connector, url = data.get('connector'), data.get('url')
    credentials = data.get('credentials') or {}
    if connector not in DEFAULT_TOKENS or not isinstance(url, str):
        raise AccessError(f'{CONFIG_NAME}: connector ({", ".join(DEFAULT_TOKENS)}) und url angeben.')
    if credentials.get('file', ENV_NAME) != ENV_NAME:
        raise AccessError(f'{CONFIG_NAME}: Zugangsdaten liegen ausschließlich in {ENV_NAME}.')
    token = credentials.get('token') or DEFAULT_TOKENS[connector]
    if not re.fullmatch(r'[A-Z][A-Z0-9_]{2,63}', token):
        raise AccessError(f'{CONFIG_NAME}: credentials.token ist ein Variablenname, kein Tokenwert.')
    repository = data.get('repository')
    if repository is not None and not isinstance(repository, str):
        raise AccessError(f'{CONFIG_NAME}: repository als URL angeben.')
    if connector == 'linear' and not repository:
        raise AccessError(f'{CONFIG_NAME}: Für Linear repository (Git-URL des Fachprojekts) angeben.')
    engine = checked_engine(data.get('engine', DEFAULT_ENGINE))
    return SourceConfig(connector, url.rstrip('/'), token, repository and repository.rstrip('/'), engine)


def load(root):
    path = Path(root) / CONFIG_NAME
    if not path.is_file():
        raise AccessError(f'{CONFIG_NAME} fehlt im Fachprojekt; Factory-Initialisierung ausführen.')
    return parse(path.read_text(encoding='utf-8'))
