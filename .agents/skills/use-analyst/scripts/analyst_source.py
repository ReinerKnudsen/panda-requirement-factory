#!/usr/bin/env python3
"""Analyst access to the product project's Requirement source, as named in factory-source.json.

  python3 analyst_source.py --project-root <checkout> check
  python3 analyst_source.py --project-root <checkout> dialog 12
"""
from __future__ import annotations

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from factory_source import registry  # noqa: E402,F401
from factory_source.cli import main  # noqa: E402

if __name__ == '__main__':
    sys.exit(main())
