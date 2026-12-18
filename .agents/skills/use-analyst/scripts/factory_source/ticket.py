"""Ticket layout every source shares.

The description has two parts. People write the "Anliegen" freely; the Factory
only ever replaces the text between the two markers:

    Anliegen
    - Was soll erreicht werden, für wen, warum

    === RE-Entwurf (Factory) ===
    Ziel
    - ...
    === Ende RE-Entwurf ===
"""
from __future__ import annotations

from .common import AccessError

START = '=== RE-Entwurf (Factory) ==='
END = '=== Ende RE-Entwurf ==='


def draft_of(body):
    """The current Factory draft, or None if the ticket has none yet."""
    body = body or ''
    if START not in body:
        return None
    start = body.index(START) + len(START)
    end = body.find(END, start)
    return body[start:end if end >= 0 else len(body)].strip('\n')


def merge_draft(body, draft):
    """Return the description with only the Factory section replaced; everything else stays byte for byte."""
    body, draft = body or '', draft.strip('\n')
    if START in draft or END in draft:
        raise AccessError('Der Entwurf darf die Abschnittsmarkierungen nicht selbst enthalten.')
    # Blank line before the end marker: Markdown sources (Linear) would otherwise pull it
    # into a trailing list item.
    block = f'{START}\n{draft}\n\n{END}'
    if body.count(START) > 1 or body.count(END) > 1:
        raise AccessError('Mehrere Factory-Abschnitte in der Beschreibung; bitte von Hand bereinigen.')
    if START not in body:
        return (body.rstrip('\n') + '\n\n' if body.strip() else '') + block + '\n'
    head, rest = body.split(START, 1)
    if END not in rest:
        raise AccessError('Factory-Abschnitt ohne Endmarkierung; bitte von Hand bereinigen.')
    tail = rest.split(END, 1)[1]
    return head + block + tail
