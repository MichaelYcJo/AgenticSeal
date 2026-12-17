"""Step 2 of #2017, phase 2: a session ends each commit with `AICD-Routing:`.

The texts that state what a session's commit carries name `AICD-Routing`, and
the texts that state what a reader takes keep naming `IADD-Routing` beside it,
as a commit written before this release still carries the old key. The check
that reads both keys stands in `tests/skills/test_chain_check.py`, the settle's
reader in `tests/skills/test_no_item_commits.py` and
`tests/skills/test_settle.py`.
"""

import os

import pytest
from conftest import ROOT
from conftest import flattened as flat

# No TARGET: its cases hold one fact, the trailer's key, across the convention
# a session reads and the documents that state what its commit carries.

# Each text that states what a session's commit carries, with the sentence
# that names the key it writes.
WRITES = [
    ("skills/commit-pr-convention/SKILL.md", "ends with one `AICD-Routing:` trailer"),
    (
        "skills/commit-pr-convention/SKILL.md",
        "AICD-Routing: 1792935671-the-orchestrator-writes-the-declaration",
    ),
    ("skills/implement/routing-question.md", "trailer `AICD-Routing: no work item`"),
    ("skills/settle/SKILL.md", "`AICD-Routing: no work item` as their trailer"),
    ("docs/checks/the-fold.md", "the trailer `AICD-Routing: no work item`"),
    ("docs/checks/the-routing-check.md", "commits carry no `AICD-Routing` trailer"),
    ("docs/checks/the-routing-check.md", "trailer, `AICD-Routing:`, naming"),
    ("docs/layout/one-root-by-lifetime.md", "carry no `AICD-Routing` trailer"),
    ("docs/layout/one-root-by-lifetime.ko.md", "`AICD-Routing` 트레일러가 없으니"),
    ("docs/method/iadd.md", "carries `AICD-Routing: no work item`"),
    ("docs/method/iadd.md", "| `AICD-Routing:` | the trailer of a session's commit"),
    ("docs/releasing/branch-and-release.md", "`AICD-Routing: no work item`. Where"),
    ("docs/releasing/release-checklist.md", "trailer `AICD-Routing: no work item`"),
    ("skills/implement/scripts/agentic.py", "carry no `AICD-Routing` trailer"),
]

# Each text that states which keys a reader takes, with the one place it says
# so. The key a session wrote before this release stays readable.
READS = [
    "docs/checks/the-pull-request-check.md",
    "docs/checks/the-routing-check.md",
    "docs/running/the-review-and-parity-arms.md",
    "docs/running/what-a-script-gates.md",
    "skills/settle/SKILL.md",
    "skills/settle/scripts/no_item_commits.py",
    "skills/settle/scripts/settle.py",
    "skills/code-review/scripts/chain_check.py",
]


def text(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return flat(f.read())


@pytest.mark.parametrize("path, sentence", WRITES)
def test_a_text_that_states_what_a_commit_carries_names_the_aicd_key(path, sentence):
    """S6: the sentence names `AICD-Routing`, and the same sentence in the old
    key does not stand beside it."""
    assert sentence in text(path)
    assert sentence.replace("AICD-Routing", "IADD-Routing") not in text(path)


@pytest.mark.parametrize("path", READS)
def test_a_text_that_states_what_a_reader_takes_names_both_keys(path):
    """S7: a reader still takes a commit in the old key, so each text that says
    which keys it takes names both."""
    body = text(path)
    assert "IADD-Routing" in body, path
    assert "AICD-Routing" in body, path
