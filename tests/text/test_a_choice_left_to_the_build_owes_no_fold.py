"""A builder's choice under a `left to the build` row is written down and
owes the framer no fold.

Issue #1750. An orchestrator of another repository judged row by row that a
choice a builder took under a `left to the build` row goes to no framer, and
no sentence of this plugin stated it, so each builder's account of such a
choice cost a decision and a spawn. `skills/implement/orchestration.md`
now says it beside the list of what a decision is, says that a count of what
the build produced is no statement a fold answers, and has the reading of
the frame at the spawn look for a fact the frame's checklist names that the
frame neither states nor leaves. `skills/implement/SKILL.md` has the builder
write what it took where the reader reads it, and a row whose ground the
build finds false is a gap.

Each case reads the file in the tree and pins a sentence of it. What the
cases cannot pin is an orchestrator acting on the sentence, which is read
at the run.
"""

import os

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences of the implement skill's files.

SKILL = os.path.join(ROOT, "skills", "implement", "SKILL.md")
ORCHESTRATION = os.path.join(ROOT, "skills", "implement", "orchestration.md")
# The paragraphs on a decision made after the frame, cut from the order of
# `ORCHESTRATION` in #2032.
DECISIONS = os.path.join(ROOT, "skills", "implement", "decisions-after-the-frame.md")
DECISIONS_HEADING = "## Orchestrator: a decision made after the frame is committed"
FRAME_READING = os.path.join(ROOT, "skills", "implement", "frame-reading.md")


def _paragraph(text, opening):
    """The one block of TEXT that begins with OPENING, flattened."""
    blocks = [b for b in text.split("\n\n") if b.lstrip("\n").startswith(opening)]
    assert len(blocks) == 1, f"the text holds {len(blocks)} blocks opening {opening!r}"
    return flattened(blocks[0])


def _decision_paragraph():
    return _paragraph(
        section(read(DECISIONS), DECISIONS_HEADING),
        "**A decision made after the frame is committed is written into the frame",
    )


def _builder_paragraph():
    return _paragraph(
        section(read(SKILL), "## Procedure"),
        "The frame also names what it leaves",
    )


def test_a_choice_taken_under_a_left_row_is_no_decision():
    """S7. The sentence stands beside the list of what a decision is, which
    it limits, and says nothing goes to the framer and no sentence of the
    frame is rewritten."""
    text = _decision_paragraph()
    assert (
        "A choice a builder took under a `left to the build` row of the frame, "
        "and an answer a builder gave a question that a row of "
        "`frame/questions.md` gives to `the work`, is no decision" in text
    )
    assert "the orchestrator sends nothing to the framer for it" in text
    assert "no sentence of the frame is rewritten for it" in text


def test_a_row_whose_ground_the_build_found_false_is_still_a_decision():
    """S9, the orchestrator's side: the row is a gap, which the list of a
    decision names."""
    text = _decision_paragraph()
    assert "a row whose ground the build found false is a gap" in text
    assert "which is a decision" in text


def test_a_count_of_what_the_build_produced_is_not_folded():
    """S10. The count joins the name, the argument and the coordinate, and
    the paragraph's own sentence on a promise the build changed stays."""
    text = _paragraph(
        section(read(DECISIONS), DECISIONS_HEADING),
        "**A name is not folded.**",
    )
    assert (
        "an argument of one, a coordinate or a count of what the build produced" in text
    )
    assert "the lines a file came out at or the cases a test file holds" in text
    assert "only where the build changed a promise" in text


def test_the_reading_at_the_spawn_looks_for_a_fact_of_the_checklist():
    """S11. The reading looks for a fact of the checklist that the work meets
    and the frame neither states nor leaves, and for a row whose reader
    stands outside the run."""
    text = flattened(
        section(
            read(FRAME_READING), "## The frame is read against the issue at the spawn"
        )
    )
    assert (
        "*Each fact of the checklist is stated, or left to the build in so many words*"
        in text
    )
    assert "that the work meets and the frame neither states nor leaves" in text
    assert (
        "a `left to the build` row whose reader is another program or a person outside the run"
        in text
    )


def test_the_builder_writes_what_it_took_where_the_reader_reads_it():
    """S8. Under a row that names a reader, the builder writes what it took
    in the phase record, and a fix pass where the sentences below give a gap."""
    text = _builder_paragraph()
    assert "Where the row names a reader" in text
    assert (
        "the builder writes what it took in `trail/phases/phase-N.md`'s `## What this phase found`"
        in text
    )
    assert "where that reader reads it" in text
    assert "in a fix pass where the sentences below give a gap a fix pass fills" in text


def test_a_row_whose_ground_the_build_finds_false_is_a_gap_of_the_frame():
    """S9. A reader the row does not name breaks on the choice, or the reader
    it names cannot read the record, so the choice is a gap and reaches the
    frame as every gap does (#2065: written into the frame in place, and by
    a framer only where it leaves a design choice open)."""
    text = _builder_paragraph()
    assert "Where the build finds the row's ground false" in text
    assert "a reader the row does not name breaks on the choice" in text
    assert "the reader it names cannot read the record it names" in text
    assert "the choice is a gap of the frame" in text
    assert "it reaches the frame as every gap does" in text
