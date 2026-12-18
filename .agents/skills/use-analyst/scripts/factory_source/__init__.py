"""Source-independent access to Requirement sources (GitLab, GitHub Issues, Linear).

The Factory only speaks its own small model (see model.py). Everything that is
specific to one tracker lives in exactly one connector module. Which connector a
product project uses is written in its factory-source.json (see config.py).

Only the Python standard library is used, so the helper runs in any product
checkout without extra packages.
"""
