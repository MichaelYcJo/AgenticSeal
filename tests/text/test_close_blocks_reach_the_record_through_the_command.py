"""A close block reaches a round record through `agentic close`, and no writer
puts one in by hand (#1867, S14).

Each case reads the file in the tree and pins a sentence of it. What the
cases cannot pin is a fix pass acting on the sentence: the first fix pass of a
run on the release that carries this text is the first to run it, since a
crafter spawned before then follows the installed release's text
(`frame/plan.md` *Phases*, the row's *Verified by* cell).
"""

import os

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences of two files, none of them code.

FIX_PASS = os.path.join(ROOT, "skills", "implement", "fix-pass.md")
ORCHESTRATION = os.path.join(ROOT, "skills", "code-review", "orchestration.md")
CLOSE_BLOCKS = "## The close blocks, last"
SESSION = "## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer"


def _close_blocks():
    return flattened(section(read(FIX_PASS), CLOSE_BLOCKS))


def _orchestrator_paragraph(opening):
    """The one paragraph of the session's section of the orchestration file
    that opens with OPENING, flattened."""
    found = [
        flattened(block)
        for block in section(read(ORCHESTRATION), SESSION).split("\n\n")
        if flattened(block).startswith(opening)
    ]
    assert len(found) == 1, found
    return found[0]


def test_the_fix_pass_writes_a_closes_file_and_runs_the_command():
    """S14: one closes block per finding in a file outside the working tree,
    then `agentic close`."""
    text = _close_blocks()
    assert (
        "writes one closes block per finding it answers into a closes file "
        "outside the working tree, in its scratch directory" in text
    )
    assert "`agentic close <round record> <closes file>`" in text
    assert "`closes: <n>`" in text


def test_the_fix_pass_writes_no_close_block_into_the_record_by_hand():
    """S14."""
    text = _close_blocks()
    assert "writes no close block into the record by hand" in text
    assert "each line spelt as `lib/fields.py` reads it" not in text


def test_a_refusal_is_corrected_in_the_closes_file_or_named_as_the_commands_error():
    """S14: the pass corrects its closes file and runs the command again, or
    names the refusal in its hand-back as contract rule 18 asks."""
    text = _close_blocks()
    assert (
        "Where the command refuses, the pass corrects its closes file and runs "
        "it again" in text
    )
    assert "contract rule 18" in text


def test_the_opening_names_the_orchestrator_as_a_party_of_the_section():
    """S14: the orchestrator opens the section for a close block it writes
    with no fix pass."""
    text = flattened(read(FIX_PASS).split("\n## ", 1)[0])
    assert (
        "the orchestrator also opens *The close blocks, last* for a close "
        "block it writes with no fix pass" in text
    )


def test_every_close_block_the_orchestrator_writes_goes_through_the_command():
    """S14: those of its own pass and those of a finding it closes with no fix
    pass."""
    text = _orchestrator_paragraph(
        "**Where `routing.md` answers `Implementation` with `the session`, the orchestrator makes"
    )
    assert (
        "Every close block the orchestrator writes, those of its own pass and "
        "those of a finding it closes with no fix pass, reaches the record "
        "through `agentic close`, as `skills/implement/fix-pass.md` *The close "
        "blocks, last* gives it" in text
    )
