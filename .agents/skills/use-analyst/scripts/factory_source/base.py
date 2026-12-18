"""What every connector offers the Factory.

A connector implements a few primitives against its tracker (show, comments,
write, phase, candidates, ...). The Factory-level operations below are built on
top of them once, so GitLab, GitHub and Linear behave the same.
"""
from __future__ import annotations

from dataclasses import replace

from .common import AccessError
from .model import Contribution, Feature, as_dict, question_ids, split_phase
from .ticket import merge_draft


class Connector:
    name = ''            # registry key, e.g. "github"
    token_key = ''       # default variable in .env.analyst
    capabilities = frozenset()

    # --- primitives every connector implements -------------------------
    def check(self): raise NotImplementedError
    def show(self, iid): raise NotImplementedError
    def comments(self, iid, page=1): raise NotImplementedError
    def write(self, iid, kind, body, expected=None): raise NotImplementedError
    def phase(self, iid, name, expected): raise NotImplementedError
    def issue_url(self, iid): raise NotImplementedError
    def same_issue(self, reference, iid): raise NotImplementedError
    def candidates(self, enabled_at): raise NotImplementedError
    def contributions(self, iid): raise NotImplementedError

    # --- Factory-level operations --------------------------------------
    def feature(self, iid):
        issue = self.show(iid)
        phase, others = split_phase(issue.get('labels') or [])
        return Feature(ref=int(issue['iid']), url=issue.get('web_url') or self.issue_url(iid),
                       title=issue.get('title') or '', body=issue.get('description') or '',
                       phase=phase, labels=others, version=issue.get('updated_at') or '',
                       open=issue.get('state') == 'opened')

    def add_contribution(self, iid, body):
        return self.write(iid, 'comment', body)

    def update_draft(self, iid, draft, expected_version):
        """Replace only the Factory section of the description (see ticket.py)."""
        current = self.show(iid)
        if not expected_version or current.get('updated_at') != expected_version:
            raise AccessError('Issue wurde zwischenzeitlich geändert; neu lesen und Entwurf abgleichen.')
        return self.write(iid, 'describe', merge_draft(current.get('description') or '', draft), expected_version)

    def set_phase(self, iid, name, expected_version):
        return self.phase(iid, name, expected_version)

    @staticmethod
    def contribution(id, author, created_at, body, reply_to=None):
        return Contribution(id=str(id), author=author, created_at=created_at or '', body=body or '',
                            reply_to=str(reply_to) if reply_to else None, question_ids=question_ids(body))

    def summary(self, iid):
        """Feature plus its dialog, as the analyst reads it."""
        return {'feature': as_dict(self.feature(iid)), 'contributions': as_dict(answered(self.contributions(iid)))}


def answered(contributions):
    """A thread reply without its own question id answers the question it replies to."""
    by_id = {c.id: c for c in contributions}
    return [replace(c, question_ids=list(by_id[c.reply_to].question_ids))
            if c.reply_to in by_id and not c.question_ids else c
            for c in contributions]
