#!/usr/bin/env python3
"""Older entry point for the gitlab source, kept so bound Factory versions keep working.

The implementation lives in factory_source/gitlab.py. New calls use analyst_source.py,
which reads the source from factory-source.json in the product checkout.
"""
from __future__ import annotations

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from factory_source import gitlab as _impl  # noqa: E402
from factory_source.cli import legacy_main  # noqa: E402
from factory_source.common import ENV_NAME, PHASES, AccessError  # noqa: E402,F401
from factory_source.common import local_token as _local_token  # noqa: E402

Analyst = _impl.Analyst
Transport = _impl.Transport
NoRedirect = _impl.NoRedirect
project_location = _impl.project_location
transport_args = _impl.transport_args
TOKEN_KEY = 'GITLAB_ANALYST_TOKEN'


def local_token(root, key=TOKEN_KEY):
    return _local_token(root, key)


class _Here:
    """This script's current names, read at call time (tests may replace Transport)."""
    def __getattr__(self, name):
        return globals()[name]


def main(argv=None):
    return legacy_main(_Here(), argv, __doc__.splitlines()[0])


if __name__ == '__main__':
    sys.exit(main())
