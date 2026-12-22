"""A frame lists each statement of a fact the work rewrites.

#2111: in one release each work item drew the main finding of its first round
from a sentence elsewhere in the tree that still stated the fact the change
had rewritten, and in one of them the frame's own search had printed that
sentence and judged it in `frame/grounding.md`, which no builder opens. The
list now stands in `frame/design.md`, and each party that acts on it cites it.
Each case holds what one acceptance row of the work item's design asks of a
text. Whether a party makes the read is the party's act, which no case holds.
"""

import os
import re

from conftest import flattened, read, section
from test_a_change_reads_its_sentences_against_the_code import holds, said

# No TARGET: its cases hold the texts that state the list of #2111.

SECTION = "## Statements of a rewritten fact"
NEW_STEPS = "## The statements the frame lists"
REMOVED = "## Each fact the change removed or changed"
TEMPLATE = os.path.join("templates", "records", "sdd-design.md")
PLAN_TEMPLATE = os.path.join("templates", "records", "sdd-plan.md")
SENTENCES = os.path.join("skills", "implement", "sentences-against-the-code.md")
CITED = "`skills/implement/sentences-against-the-code.md`"
IMPLEMENT = os.path.join("skills", "implement", "SKILL.md")
READING = os.path.join("skills", "implement", "frame-reading.md")
CRAFTER = os.path.join("agents", "crafter.md")
FRAMER = os.path.join("agents", "framer.md")
PROOFER = os.path.join("agents", "proofer.md")
AGENT_SET = os.path.join("docs", "running", "the-agent-set.md")
FRAMING = os.path.join("skills", "implement", "framing.md")
GROUNDING = os.path.join("templates", "records", "sdd-grounding.md")
KEEP = os.path.join("skills", "verify", "SKILL.md")


def test_the_design_template_holds_the_section_and_its_form():
    """Row A1."""
    text = read(TEMPLATE)
    headings = re.findall(r"^## .+$", text, re.MULTILINE)
    assert headings == [
        "## Scope",
        "## User scenarios & acceptance *(mandatory)*",
        "## User flow",
        "## Data & interfaces",
        "## Rule changes",
        SECTION,
        "## Removes",
    ]
    body = section(text, SECTION)
    assert "\n### R1 " in body
    assert "\n```\n" in body
    assert "| Statement | The build |" in body
    holds(
        flattened(body),
        (
            "moves or removes",
            "`rewritten`",
            "`removed`",
            "`stands`",
            "`The search printed no other statement.`",
            "Where the work rewrites no fact",
            "*The no-change block*",
        ),
        "the template's section",
    )


def test_the_framer_lists_the_statements_in_the_section():
    """Row A2. The checklist item's clauses are pinned by
    `tests/text/test_a_frame_names_what_the_build_fills.py`."""
    job = said(FRAMER, "## Job")
    holds(
        job,
        (
            "each fact it rewrites with the statements of it "
            "(`## Statements of a rewritten fact`)",
            "Each fact the work rewrites, with every statement of it the "
            "search printed",
        ),
        "the framer's Job",
    )


def test_a_search_cells_lines_stand_in_the_section_too():
    """Row A2. The rule on a search cell names the same home for a changed
    line as the checklist item, and neither the grounding template nor the
    keep-file text sends a framer elsewhere."""
    rules = said(FRAMING, "## Rules")
    cell = rules.split("**A search you write into a cell is run")[1]
    cell = cell.split("**A phase is verified by its suites")[0]
    holds(
        cell,
        (
            "is a row of `## Statements of a rewritten fact` of "
            "`frame/design.md` under the fact it states",
            "also a `## Removes` row where the build takes it out",
            "`frame/grounding.md` holds no copy of the run",
        ),
        "the rule on a search cell",
    )
    assert "of a search cell" not in said(GROUNDING, "## Facts")
    keep = said(KEEP)
    holds(
        keep,
        ("changes or removes by the facts, each an `R<n>`",),
        "the keep-file text",
    )
    assert "changes or removes by that phase's *Scope* items" not in keep


def test_the_phase_cites_the_facts_it_rewrites():
    """Row A3."""
    phases = said(PLAN_TEMPLATE, "## Phases")
    holds(
        phases,
        (
            "the design's *Scope* items by number",
            "the handovers the phase delivers by number",
            "`## Statements of a rewritten fact` whose statements the phase "
            "rewrites, by its `R<n>`",
        ),
        "the plan template's Phases",
    )


def test_the_builder_of_the_citing_phase_rewrites_the_statements():
    """Row A4."""
    holds(
        said(SENTENCES, NEW_STEPS),
        (
            "whose *Delivers* cell cites a fact",
            "rewrites each statement the fact's table marks `rewritten`",
            "takes out each it marks `removed`",
            "reads each it marks `stands` against what the phase wrote",
            "A `stands` statement that still states the old fact is "
            "rewritten, named or written as a gap",
            "*no* of the frame",
        ),
        "the section on the frame's statements",
    )
    paragraph = said(IMPLEMENT).split("**A statement HEAD contradicts is fixed")[1]
    holds(
        paragraph,
        (f"{CITED} *The statements the frame lists*",),
        "the paragraph of skills/implement/SKILL.md",
    )
    steps = said(CRAFTER)
    step_5 = steps[steps.index("5. Read what the phase") : steps.index("6. Commit")]
    holds(
        step_5,
        ("cites an `R<n>`", f"{CITED} *The statements the frame lists*"),
        "step 5 of the crafter's order",
    )
    holds(
        said(CRAFTER, "## Job"),
        ("in a phase whose *Delivers* cell cites an `R<n>`",),
        "the crafter's writes",
    )


def test_the_builders_own_search_reads_the_frames_list_too():
    """Row A5."""
    holds(
        said(SENTENCES, REMOVED),
        (
            "`## Removes`, `## Rule changes`, `## Statements of a rewritten "
            "fact` and *Scope*",
            "neither is a place the frame's table names as `stands` that the "
            "build left as its row says",
        ),
        "the search for each fact",
    )


def test_the_orchestrators_reading_looks_for_the_three_things():
    """Row A6."""
    holds(
        said(READING, "## The frame is read against the issue at the spawn"),
        (
            "`## Statements of a rewritten fact` it looks for three things",
            "changes and the section does not hold",
            "prints and the fact's table does not name",
            "`stands` row whose reason the fact, as the work leaves it, makes false",
        ),
        "the reading of the frame",
    )


def test_the_round_reads_each_listed_statement():
    """Row A7."""
    rules = said(PROOFER, "## Rules")
    holds(
        rules,
        (
            "`## Statements of a rewritten fact`, and `## Removes`",
            "**A finding round reads each statement the frame lists of a "
            "rewritten fact.**",
            "read the statement at the target against the fact as the work leaves it",
            "is a finding located at that statement",
        ),
        "the proofer's rules",
    )


def test_the_policy_states_the_split_and_names_this_case():
    """Row A8."""
    text = said(AGENT_SET)
    lead = "**The framer lists each fact the work rewrites"
    assert lead in text
    paragraph = text.split(lead)[1].split("## What each party writes")[0]
    holds(
        paragraph,
        (
            "in `frame/design.md`",
            "costs a read at the frame and not a round",
            "still runs for every fact the change removed or changed",
            "check: tests/text/"
            "test_the_frame_lists_each_statement_of_a_rewritten_fact.py",
        ),
        "the policy's rule",
    )
