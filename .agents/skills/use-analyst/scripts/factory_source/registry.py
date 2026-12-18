"""Connector name -> module. A new source is one module plus one line here."""
from __future__ import annotations

from importlib import import_module

from . import config as source_config
from .common import local_token

CONNECTORS = {'gitlab': 'gitlab', 'github': 'github', 'linear': 'linear'}


def module(name):
    return import_module(f'{__package__}.{CONNECTORS[name]}')


def open_source(root, cfg=None, transport=None):
    """Read factory-source.json (unless given), the token from .env.analyst, and connect.

    Returns (config, connector). The connector has checked that it acts as a
    technical identity of exactly this project, repository or team.
    """
    cfg = cfg or source_config.load(root)
    impl = module(cfg.connector)
    impl.project_location(cfg.url)
    connector_class = getattr(impl, 'Analyst')
    return cfg, connector_class(cfg.url, local_token(root, cfg.token), transport)
