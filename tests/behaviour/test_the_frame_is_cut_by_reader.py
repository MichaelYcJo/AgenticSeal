"""The frame is cut into files by the party that opens them (#2069, phase 1).

The framer's grounds stand in `frame/grounding.md`, which only the
orchestrator's reading of the frame, a later framer and a proofer that disputes
a fact open. The crafter and the inspector open no part of it, so each pays
nothing for it at a spawn. The rule for what a record holds stands in contract
rule 6, and the principle in the root's README.

The cases read the templates and the definitions in the tree. How each
definition words its step is the proofer's to read.
"""

import os

from conftest import ROOT, flat, read, section

# No TARGET: the cases read files of the tree, none of them one unit's.

DESIGN = ("templates", "records", "sdd-design.md")
PLAN = ("templates", "records", "sdd-plan.md")
GROUNDING = ("templates", "records", "sdd-grounding.md")
ROUND = ("templates", "records", "sdd-round.md")
README = ("templates", "setup", "agentory-README.md")


def headings(text, level="## "):
    """The level-2 headings of TEXT, in order."""
    return [line for line in text.split("\n") if line.startswith(level)]


def test_the_design_template_holds_no_grounding_and_opens_with_the_commit():
    """S1, H2: the design opens with the commit line directly under its title,
    and holds no grounding section."""
    design = read(*DESIGN)
    assert "## Grounding" not in design
    lines = design.split("\n")
    assert lines[0].startswith("# Design: ")
    assert lines[1] == ""
    assert lines[2] == "The tree as read at `<commit>`."
    assert design.count("The tree as read at") == 1


def test_the_grounding_template_holds_the_three_headings_of_h1():
    """S1, H1: the clauses, the facts and the alternatives dropped, with the
    table of the last."""
    grounding = read(*GROUNDING)
    assert headings(grounding) == [
        "## Policy clauses",
        "## Facts",
        "## Alternatives dropped",
    ]
    assert "| Approach | Failure scenario | Why dropped |" in grounding
    assert "| Policy clause | What it fixes for this work |" in grounding
    assert "The tree as read at" not in grounding, "the grounding states no commit"


def test_the_plan_template_holds_no_technical_context_and_no_rejected_row():
    """S1, H1: the plan opens with its alternatives table, which holds the
    `chosen` and the `left to the build` rows, and the dropped alternatives
    stand in the grounding."""
    plan = read(*PLAN)
    assert headings(plan) == [
        "## Alternatives considered",
        "## Phases",
        "## Overlap with the release",
        "## Operational impact",
        "## Judgments of the run",
    ]
    assert "The tree as read at" not in plan
    alternatives = flat(*PLAN)
    assert "`chosen`" in alternatives and "`left to the build`" in alternatives
    assert "`rejected`" not in section(plan, "## Alternatives considered")


def test_the_round_template_labels_no_confirmation():
    """S3, *Scope* item 2: a confirmation's two lines hold no `executed or
    read` label, which no later step acts on."""
    text = read(*ROUND)
    assert "executed or read" not in text
    assert "What holds: " in text and "What matched: " in text


def test_the_crafter_and_the_inspector_open_no_part_of_the_grounding():
    """S2: the crafter's and the inspector's steps say the party opens no part
    of `frame/grounding.md`; the proofer names the one moment it opens it, and
    the orchestrator's reading names it among what it reads."""
    crafter = flat("agents", "crafter.md")
    inspector = flat("agents", "inspector.md")
    assert "Open no part of `frame/grounding.md`" in crafter
    assert "Open no part of `frame/grounding.md`" in inspector
    proofer = flat("agents", "proofer.md")
    assert (
        "Open `frame/grounding.md` only before you write a finding that disputes "
        "a fact or a decision the frame states" in proofer
    )
    reading = flat("skills", "implement", "frame-reading.md")
    assert "`frame/design.md`, `frame/grounding.md` and `frame/plan.md`" in reading
    fold = flat("skills", "implement", "fold-and-reframe.md")
    assert "`frame/design.md`, `frame/grounding.md`, `frame/plan.md`" in fold


def test_the_framer_writes_the_grounding_from_its_template():
    """S2, *Scope* item 4: the framer's definition names the file and the
    template it starts from, and the first frame's order writes it after the
    design."""
    framer = flat("agents", "framer.md")
    assert "`frame/grounding.md`, from `templates/records/sdd-grounding.md`" in framer
    assert "`## The original's output surface`" in framer
    framing = flat("skills", "implement", "framing.md")
    assert (
        "Write `frame/design.md`, then `frame/grounding.md`, then `plan.md`" in framing
    )


def test_the_rule_stands_in_contract_rule_6_and_the_core_is_not_asked_for_it():
    """S3, *Scope* item 1, A8: rule 6 of the contract states what a record
    holds and how it labels a claim, the orchestrator's step cites rule 6, and
    the core says nothing of it, since its text bounds the hook's print."""
    contract = read("skills", "agent-contract", "SKILL.md")
    rule = flat_between(contract, "## 6 You return a report", "## 7 ")
    for fact in (
        "A record under `agentory/threads/` holds what a later step acts on",
        "writes a path whole at its first mention and names the file plainly after",
        "labels a claim `unverified` with who answers it",
        "labels a claim `executed` with its command where a later step re-runs or "
        "samples the claim",
        "writes no label for what was read",
    ):
        assert fact in rule, f"contract rule 6 lost {fact!r}"
    step = flat_between(
        read("skills", "implement", "orchestration.md"),
        "## Orchestrator: the order inside a ticket",
        "2. The framer writes",
    )
    assert "follows contract rule 6" in step


def test_the_readme_template_and_its_copy_state_the_principle_and_are_equal():
    """S3: the root's README states that a record is written for the parties
    that read it and that a person reads `docs/`, the pull request body and the
    release note, and this repository's copy is the template."""
    template = read(*README)
    assert template == read("agentory", "README.md")
    said = " ".join(template.split())
    for fact in (
        "is written for the parties that read it, in the form their definitions "
        "agree on",
        "A person reads `docs/`, the pull request body and the release note",
        "no part of a record under `agentory/threads/` is written for a person",
        "`skills/agent-contract/SKILL.md` rule 6",
        "frame/grounding.md",
    ):
        assert fact in said, f"the README states no {fact!r}"


def test_no_document_says_a_record_is_for_people():
    """S3, G18: the three sentences that said a record or a part of one is for
    people name the parties that read it."""
    config = flat("templates", "setup", "config.md")
    assert "The records have a human audience too" not in config
    assert "`frame/grounding.md`" in section(
        read("templates", "setup", "config.md"), "## Record language"
    )
    assert "in tables for people" not in flat("docs", "forms", "the-inspection.md")
    assert "severity is for people" not in flat("docs", "forms", "the-round-record.md")
    assert "the orchestrator acts on its severity" in flat(
        "docs", "forms", "the-round-record.md"
    )


def test_the_layout_lists_the_grounding_and_its_readers():
    """S2, *Scope* item 7: the layout document lists the file, its readers and
    the files that leave with the directory."""
    layout = read("docs", "layout", "the-record-layout.md")
    assert "| `frame/grounding.md` |" in layout
    said = " ".join(layout.split())
    assert "no crafter and no inspector opens it" in said
    assert "`frame/design.md`, `frame/grounding.md`, `frame/plan.md`" in said
    assert os.path.exists(os.path.join(ROOT, *GROUNDING))


def flat_between(text, start, end):
    """The whitespace-flattened text from the first START to the next END."""
    at = text.index(start)
    return " ".join(text[at : text.index(end, at + len(start))].split())
