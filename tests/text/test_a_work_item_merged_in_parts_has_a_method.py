"""The method says how a work item merged in parts goes on (#2145).

`skills/implement/merged-in-parts.md` tells the orchestrator how to take a
work item on after one of its pull requests merged. A case holds each
statement of `STATEMENTS`, and another holds the sentence of
`skills/implement/start-of-a-run.md` that sends the orchestrator there.
"""

import os

import pytest
from conftest import ROOT, flattened, read

# No TARGET: its cases read skills/implement/merged-in-parts.md and the sentence of skills/implement/start-of-a-run.md that names it.

METHOD = os.path.join(ROOT, "skills", "implement", "merged-in-parts.md")
ORCHESTRATION = os.path.join(ROOT, "skills", "implement", "start-of-a-run.md")

STATEMENTS = {
    "the branch": "Cut the later branch from the base after the earlier part merged.",
    "the earlier closes": "The earlier rounds' closes stand by the record the base holds",
    "the records left as merged": (
        "Leave each round record and each closed row of `gaps.md` that the base "
        "holds as it merged."
    ),
    "what the part owes": (
        "The later part owes what commits after a last round owe on one branch"
    ),
    "the spawn prompts": (
        "git may hold no commit an earlier close names, so such a fix is read in "
        "the tree at HEAD."
    ),
    "the diff from a missing target": (
        "Where it does not, a diff from that `target:` is taken from a commit "
        "that `git merge-base --all HEAD <base>` prints and that holds the record."
    ),
    "the gate and the inspection": (
        "The later part takes a gate run, or the check `Test runner` names, and "
        "an inspection of its own."
    ),
    "the drawing": (
        "Until the later part has its own inspection, `agentic path` draws no "
        "step to come"
    ),
}


@pytest.mark.parametrize("statement", STATEMENTS)
def test_the_method_states(statement):
    assert flattened(STATEMENTS[statement]) in flattened(read(METHOD))


def test_the_orchestration_sends_the_orchestrator_to_the_method():
    assert flattened(
        "**A work item that goes on after one of its pull requests merged** "
        "follows `skills/implement/merged-in-parts.md` before the first commit "
        "of the later branch."
    ) in flattened(read(ORCHESTRATION))
