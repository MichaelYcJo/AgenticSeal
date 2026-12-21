"""A build phase had no committed record, and what it discovered reached the
next phase only if the orchestrator retyped it into the next spawn prompt.

Issue #107 is the worked failure: phase 4 of an earlier work item moved a
rule out of `agents/crafter.md` into an interim home, and phase 5 removed that
interim home before the rule had actually reached anywhere else — the rule
left the repository with nothing recording that it had gone missing. #121
is the broader version: a phase's discoveries have no durable home at all,
so they live only in a transcript the next phase's session never opens.

`templates/records/sdd-phase.md` gives the build side the same committed,
per-segment record the review chain already has in `templates/records/sdd-round.md`
(`docs/forms/the-round-record.md` *The round record*). This module pins:

  one section        the title and `## What this phase found`, with a
                     placeholder rather than a filled claim. The field
                     table copied the file name and `plan.md`'s Status
                     cell, and `## What this phase was asked` copied the
                     plan's Delivers cell, so both left with #1148
  `## Removes`        what a work item takes out of the tree is named once,
                     in `frame/design.md`'s `## Removes`, which the review reads
                     (#835): the design template ships its table, and the
                     framer's writes name it. A per-phase table was a second
                     record of the same fact, and the one section leaves it
                     no room
  the paths          the crafter's definition and the skill name the record's
                     path and its template; why each section exists is the
                     proofer's to read (#1005 took the template's comments)

The placeholder check reads through the same `readable` `chain_check.py`
itself loads, which blanks fenced lines and keeps no comment state, because a
record carries no comment (#1012).
"""

import importlib.util
import os

import pytest
from conftest import ROOT, read, section

# No TARGET: its cases hold the phase record and the design's sections across their two templates, agents/crafter.md, agents/framer.md and skills/implement/SKILL.md.

PHASE_TEMPLATE = os.path.join(ROOT, "templates", "records", "sdd-phase.md")
CRAFTER_AGENT = os.path.join(ROOT, "agents", "crafter.md")
IMPLEMENT_SKILL = os.path.join(ROOT, "skills", "implement", "SKILL.md")

SPEC_TEMPLATE = os.path.join(ROOT, "templates", "records", "sdd-design.md")
FRAMER_AGENT = os.path.join(ROOT, "agents", "framer.md")


def reader_module():
    """`lib/lines.py`, whose `readable` is the same reader
    `chain_check.py` loads for `trail/rounds/round-N.md`. A second implementation
    here would be free to drift from what actually reads these records."""
    spec = importlib.util.spec_from_file_location(
        "agentic_phase_reader_for_tests",
        os.path.join(ROOT, "lib", "lines.py"),
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def template_lines():
    return reader_module().readable(read(PHASE_TEMPLATE))


# --- the template is its title and one section -------------------------------


def test_the_template_is_its_title_and_the_found_section():
    """#1148. Every other section the template carried copied another
    record: the asked section copied the plan's Delivers cell."""
    lines = [line.strip() for line in template_lines() if line.strip()]
    # The title the crafter copies into `trail/phases/phase-N.md`, with the
    # phase and the work item filled in.
    assert lines[0] == "# Phase <N>: <work-item-id>", lines[0]
    headings = [line for line in lines if line.startswith("## ")]
    # The one heading the crafter writes under and the next phase's crafter
    # opens.
    assert headings == ["## What this phase found"], headings


def test_the_found_section_ships_a_placeholder():
    body = section(read(PHASE_TEMPLATE), "## What this phase found")
    assert body.strip(), "`## What this phase found` has no content"
    text = " ".join(body.split())
    # A placeholder in angle brackets, which the crafter replaces with what
    # its phase found.
    assert text.startswith("<") and text.endswith(">"), (
        f"`## What this phase found` ships `{text}` — a template must offer a "
        "placeholder, not a filled-in claim"
    )


def test_the_spec_template_carries_the_removes_section_above_the_mark():
    """S8 of #835. The section ships with the three-column table and a
    placeholder row, and the framer's mark is still the last line. What a
    work item removing nothing writes in its place is the proofer's to read
    in `docs/running/the-agent-set.md` *What each party writes, and when*."""
    raw = read(SPEC_TEMPLATE)
    body = section(raw, "## Removes").split("\n")
    rows = [line.strip() for line in body if line.strip().startswith("|")]
    # The header row the framer copies into `frame/design.md`'s `## Removes`,
    # whose three columns the proofer reads each row by.
    assert rows[0] == "| Removes | Coordinate | Where it lands, or why it can go |"
    assert len(rows) == 3, rows
    cells = [c.strip() for c in rows[2].strip("|").split("|")]
    assert all(c.startswith("<") and c.endswith(">") for c in cells), cells
    assert raw.index("## Removes") < raw.index("Framed <date> by <who>")
    # The framer's mark, which `chain_check.py#MARK_RE` matches on the last
    # line of `frame/design.md`.
    assert raw.rstrip("\n").splitlines()[-1] == (
        "Framed <date> by <who>, before the build."
    )


def test_the_spec_template_carries_the_rule_changes_section_above_removes():
    """#953, as #2069 shapes it. The section ships above `## Removes` with the
    header `Rule` and `Document` of its table, and the framer, who fills it, is
    pointed at the one statement of its form."""
    raw = read(SPEC_TEMPLATE)
    rows = [
        ln for ln in section(raw, "## Rule changes").splitlines() if ln.startswith("|")
    ]
    assert rows[0] == "| Rule | Document |", rows
    assert raw.index("## Rule changes") < raw.index("## Removes")
    framer = " ".join(read(FRAMER_AGENT).split())
    # The citation the framer resolves for the grammar of the section it
    # fills: the path and the heading in italics.
    assert "`skills/settle/rule-changes.md` *Rule changes*" in framer
    # The heading that citation resolves to.
    assert (
        "## Rule changes"
        in read(os.path.join(ROOT, "skills", "settle", "rule-changes.md")).splitlines()
    )


def test_the_spec_template_leaves_the_codes_coordinates_to_the_build():
    """#1702, design *Scope* items 2 and 4. A framer fills the template's
    placeholders, and one that asks for the code's coordinates asks for what
    the build decides. *Data & interfaces* keeps its heading, and holds the
    handovers since #1712. What each placeholder asks is the proofer's to
    read."""
    raw = read(SPEC_TEMPLATE)
    # The heading `skills/implement/fix-pass.md` and the fold read a unit's
    # name under, which earlier designs carry too.
    assert "\n## Data & interfaces\n" in raw
    # The two requests the template made, a unit of code by its coordinates
    # and a line number, which `agents/framer.md` *A frame states the plan
    # and leaves the code to the build* leaves to the build.
    for request in ("the code's coordinates", "file:line"):
        assert request not in raw, f"the design template still asks for {request!r}"


def test_the_spec_template_numbers_the_handovers_and_grounds_each_assumption():
    """#1712, design *Scope* items 3, 5 and 7, *Data & interfaces* H2. A
    phase stood on another with no stated handover, and a plan rested on a
    structure nobody read. *Data & interfaces* holds the handovers as
    numbered rows a phase cites, `frame/grounding.md` *Facts* asks for each
    structural assumption as a row of its own (#2069 moved the section out of
    the design), and *Scope* cites the guide for what is the build's in place
    of a second list of it. What else each placeholder asks is the proofer's
    to read."""
    raw = read(SPEC_TEMPLATE)
    flat = {
        heading: " ".join(section(raw, heading).split())
        for heading in ("## Scope", "## Data & interfaces")
    }
    flat["## Facts"] = " ".join(
        section(read("templates", "records", "sdd-grounding.md"), "## Facts").split()
    )
    missing = [
        f"{heading}: {fact!r}"
        for heading, fact in (
            # A handover's number (H2), its first row, and who reads it.
            ("## Data & interfaces", "`H<n>`"),
            ("## Data & interfaces", "| H1 |"),
            ("## Data & interfaces", "| Read by |"),
            # Each assumption the plan stands on, as a row of its own.
            ("## Facts", "structural assumption"),
        )
        if fact not in flat[heading]
    ]
    assert not missing, f"the design template no longer says {missing}"
    # The list of what is the build's, and the sentence on the code's own
    # interfaces, which the guide's table states (design `## Removes`).
    stale = [
        f"{heading}: {gone!r}"
        for heading, gone in (
            ("## Scope", "the names and arguments of functions"),
            ("## Data & interfaces", "The code's own interfaces are the build's"),
        )
        if gone in flat[heading]
    ]
    assert not stale, f"the design template still says {stale}"


def test_the_framer_is_told_it_writes_the_removes_section():
    """S8 of #835. The framer's writes name the section, because a frame
    that does not know it owes one ships without it. What its report says of
    the section, and why a removal is named at the frame, are the proofer's
    to read."""
    flat = " ".join(read(FRAMER_AGENT).split())
    # The heading `## Removes`, which the framer writes into
    # `frame/design.md` and the proofer reads against the diff.
    assert "what the work removes (`## Removes`)" in flat


# --- phase 2: crafter is told to write the record, and where ------------------
#
# `agents/crafter.md` is read by every spawn, so the instruction to write
# `trail/phases/phase-N.md` at each phase's close belongs there, and the skill's
# file-set table names the path and the template beside it.


def test_crafter_is_told_to_write_the_phase_record():
    """When the crafter writes the record, and what goes in it, are the
    proofer's to read in the crafter's rule."""
    crafter = read(CRAFTER_AGENT)
    # The path the crafter writes the record to.
    assert "trail/phases/phase-N.md" in crafter, (
        "agents/crafter.md does not name `trail/phases/phase-N.md` — a spawned "
        "crafter has no instruction pointing it at the file to write"
    )
    # The template path the crafter opens to start the record.
    assert "templates/records/sdd-phase.md" in crafter, (
        "agents/crafter.md does not name the template a phase record starts from"
    )


# --- phase 2: the skill carries the file-set row and the copy instruction ---


def test_the_file_set_names_the_orchestrator_beside_the_builder_for_the_closing_memo():
    """#1702, design *Scope* item 22, round 1's finding 2. The record of a
    run on the real path the orchestrator takes is the promise's row of
    `gaps.md`, which the builder writes and the orchestrator closes, so the
    file set names both. What the orchestrator writes there is the
    proofer's to read."""
    rows = [
        line
        for line in read(IMPLEMENT_SKILL).splitlines()
        if line.startswith("| `gaps.md` |")
    ]
    assert len(rows) == 1, rows
    cells = [c.strip() for c in rows[0].strip().strip("|").split("|")]
    # The *Written by* cell, the third of the row, and the two parties in it.
    for party in ("the builder", "the orchestrator"):
        assert party in cells[2], (
            f"the `gaps.md` row's *Written by* cell names no {party}"
        )


def test_skill_file_set_table_carries_the_phase_row():
    skill = read(IMPLEMENT_SKILL)
    # The path of the phase record, which the builder writes.
    assert "trail/phases/phase-N.md" in skill, (
        "skills/implement/SKILL.md's SDD file-set table has no `trail/phases/phase-N.md` row"
    )
    # The template path the builder starts the record from.
    assert "templates/records/sdd-phase.md" in skill, (
        "skills/implement/SKILL.md does not name the template the "
        "`trail/phases/phase-N.md` row starts from"
    )


def test_the_skill_names_the_records_one_section():
    """#1148. What the phase was asked is the plan's Delivers cell, and a
    scope a spawn adds is a fold into the plan before the spawn, so the skill
    names the one section. Where the ask and the commit stand is the
    proofer's to read."""
    skill = " ".join(read(IMPLEMENT_SKILL).split())
    # The path `trail/phases/phase-N.md` and its one heading
    # `## What this phase found`, which the crafter writes and the next
    # phase's crafter opens.
    assert (
        "`trail/phases/phase-N.md` holds one section, `## What this phase found`"
        in (skill)
    )
    # The citation a reader resolves for where a scope a spawn adds is
    # folded (#1442): the path and the heading in italics, in the file #2032
    # cut from the order of `skills/implement/orchestration.md`.
    assert (
        "`skills/implement/decisions-after-the-frame.md` "
        "*Orchestrator: a decision made after the frame is committed*), so the "
        "record copies neither" in skill
    )


def test_the_record_holds_what_another_context_acts_on_and_quotes_a_commands_line():
    """#1926, design *Scope* item 4, row A11 and handover H3. The records
    cost 6% to 8% of a run, and #1922 found the inspector withholding on a
    record's sentence about a mutation run. The paragraph on the record says
    what a reader in another context acts on, names each reader, quotes a
    `seen red` or a mutation claim as the command and its last line, and
    names the builder that resumes as a reader of what the next phase
    needs."""
    skill = section(read(IMPLEMENT_SKILL), "### 3. The SDD file set")
    paragraph = next(
        " ".join(part.split())
        for part in skill.split("\n\n")
        if part.startswith("**`trail/phases/phase-N.md` holds one section")
    )
    for fact in (
        "what a reader in another context acts on",
        # Each kind of content and its reader.
        "for the framer and the round",
        "for the next phase's builder and for a builder that resumes",
        "for the inspector",
        # H3: the command and the line it printed, and the words that stay.
        "the command as typed, then the last line it printed",
        "The words `seen red` stay in the sentence that introduces the block",
        # What it holds no more.
        "no account of what the diff shows",
        "no sentence about what a run showed beside the run's own line",
        # A phase that found none of these still writes the file.
        "one sentence that says so",
        "`skills/code-review/scripts/run_path.py`",
        # The resuming builder's reading.
        "the Status cells of *Phases*",
        "the commits of the phase that has not closed",
    ):
        assert fact in paragraph, f"the paragraph on the phase record lost {fact!r}"


# --- phase 2: carrier consistency ---------------------------------------------
#
# The files that point at the record from prose have to name its path the
# same way for a reader to find it by grepping any one of them: the
# bracket-free form the file is created with, `phase-N.md`, matching how they
# write `round-N.md` for the sibling record.

PROSE_CARRIERS = (
    ("agents", "crafter.md"),
    ("skills", "implement", "SKILL.md"),
)


@pytest.mark.parametrize("parts", PROSE_CARRIERS)
def test_the_phase_record_path_is_spelled_the_same_in_every_prose_carrier(parts):
    text = read(os.path.join(ROOT, *parts))
    # The path of the phase record, which a reader greps for in each file.
    assert "trail/phases/phase-N.md" in text, "/".join(parts)
