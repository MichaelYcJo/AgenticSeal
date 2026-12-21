"""Where the work is going is decided in the first minute, and written down.

The rule spans several documents — the orchestrator's half of the skill
states it, the policy says what the gate does with it, the framer's
definition says what the framer writes, and the template is what gets
written. What these cases read is the facts a reader acts on across them:
the answers `lib/routing.py` parses, the template's placeholders, the
box table the person is asked, and the citations between the files. The
rule's sentences are the proofer's to read.

The rule: how a work item is routed is asked in one batch before the first
edit, and the answer goes into `agentory/threads/<work-item-id>/routing.md`
rather than being re-derived at every commit.

The second axis is not decoration. Opening a pull request is an outward-facing
act, and asked at the end it IS a mid-round prompt — the thing this release
removes. And the answer had to be recorded rather than inferred, because
"routed to the chain, not reviewed yet" and "nobody decided anything" were
byte-identical to the gate: one row of the old table said work routed to the
chain "needs no marker at all", which was true only after the first review
mark landed and false for every commit before it.
"""

import os
import re

import pytest
from conftest import (
    ROOT,
    flattened,
    load_lib_module,
    load_module,
    opening,
    read,
    section,
)

# No TARGET: its cases hold the routing rule across the orchestration, the routing question, the policy, the routing template and lib/routing.py, and walk every agent definition and every committed routing.md.

# The reader of `routing.md`, whose constants are each row's label and the
# answers it accepts.
routing = load_lib_module("routing.py", "agentic_routing_for_waiver")
# The chain check, whose `TRAILER` and `NO_WORK_ITEM` spell the trailer a
# session writes, with its value under `direct`.
chain = load_module(
    os.path.join(ROOT, "skills", "code-review", "scripts", "chain_check.py"),
    "agentic_chain_check_for_waiver",
)
NO_WORK_ITEM_TRAILER = f"`{chain.TRAILER}: {chain.NO_WORK_ITEM}`"


def or_joined(answers):
    """ANSWERS as a row of the orchestrator's table offers them, each a code
    span, joined by `or`."""
    return " or ".join(f"`{answer}`" for answer in answers)


AXES = (
    *routing.REVIEW_ANSWERS,
    *routing.DESTINATION_ANSWERS,
    # The third axis. Its answers are `crafter` and `the session`; only the
    # second is pinned, because `crafter` appears in these documents for a dozen
    # unrelated reasons -- it is the name of the agent one of them IS -- and
    # would pass on any of them.
    routing.BY_SESSION,
)


# The routing section — the rows an answer writes, the file, the four
# combinations — is `implement`'s orchestrator half since #292: the session
# that asks reads `orchestration.md`, and no crafter spawn preloads it.
ORCH = ("skills", "implement", "orchestration.md")

# The routing question itself — the tables the person is asked, the
# shape of the asking, the ceiling, the mark and the two language keys — is
# `routing-question.md` since #1477, with question 3 on the merge since
# #1682, which the orchestrator opens when it puts the batch to a person.
# Each case reads the file its sentence stands in.
QUESTION = ("skills", "implement", "routing-question.md")

# The route the orchestrator chooses under `agentic`, *Under agentic*, and the
# orchestrator's reading of the frame at the spawn are files of their own
# since #2032, each opened at the step that needs it.
AGENTIC = ("skills", "implement", "agentic-route.md")
UNDER_AGENTIC = "## Under agentic"
FRAME_READING = ("skills", "implement", "frame-reading.md")


def in_force(rel, section):
    """The policy in force at SECTION of REL, flattened: the section as the
    policy root holds it, with each pending `## Rule changes` item for that
    section applied, a `change` replacing its `from` and an `add` appended
    (`skills/implement/SKILL.md` *Document layout*). #1148 moved the routing
    rows' grounds from the orchestration skill to the policy root through its rule changes, so these cases read
    the grounds where they stand before the settle and after it alike."""
    from conftest import load_lib_module, load_module

    rules = load_module(
        os.path.join(ROOT, "skills", "settle", "scripts", "rule_changes.py"),
        "agentic_rule_changes_for_waiver",
    )
    config = load_lib_module("config.py", "agentic_config_for_waiver")
    text = read(*rel.split("/"))
    span, why = rules.section_lines(text, section)
    assert span, f"{rel}: {why}"
    lines = rules.reader().gfm_lines(text)
    body = flattened("\n".join(lines[span[0] - 1 : span[1]]))
    home = os.path.join(ROOT, "agentory")
    policy = config.policy_root(home)
    for op, _item in rules.pending(home, policy):
        if op.file != rel or op.section != section:
            continue
        if op.kind == "change" and flattened(op.old) in body:
            body = body.replace(flattened(op.old), flattened(op.new))
        elif op.kind == "add":
            body += " " + flattened(op.new)
    return body


# The two policy sections the routing rows cite for their grounds (#1148).
DECLARATION = (
    "docs/running/the-review-and-parity-arms.md",
    "The declaration, and where the check went",
)
SPAWN_COSTS = ("docs/running/the-agent-set.md", "What a spawn costs")


def cites(rel, section):
    """A citation of SECTION of REL in the shape the skills write one."""
    return f"`{rel}` *{section}*"


def checkbox_tables(text):
    """Every table of boxes in `text`, as a list of its body rows.

    Found by the header naming a box rather than by position, because the
    question's shape is what changes and a reader looking for `| Checkbox |`
    exactly once is a reader that finds nothing the day it becomes two
    questions. What stays true across every shape is that a table of boxes
    has a column named for one.
    """
    lines = text.splitlines()
    tables = []
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        header = [c.strip() for c in line.strip("|").split("|")]
        if not any(c in ("Checkbox", "Box") for c in header):
            continue
        rows = []
        for body in lines[i + 2 :]:
            if not body.startswith("|"):
                break
            rows.append(body)
        tables.append(rows)
    return tables


def test_the_implementation_row_offers_the_answers_the_parser_reads():
    """Round 1, M1: the count said three, the table showed two, nothing red.

    The `AXES` tuple cannot carry this one. `the session` occurs nine times
    in `skills/implement/SKILL.md` and only two of them are about the axis,
    so the row is read by its label and its answers are read in it."""
    rows = [
        ln
        for ln in read(*ORCH).splitlines()
        if ln.startswith(f"| {routing.IMPLEMENTATION} |")
    ]
    assert len(rows) == 1, (
        f"the axes table has {len(rows)} `{routing.IMPLEMENTATION}` rows; the "
        "count beside it promises exactly one"
    )
    # The answers `lib/routing.py#IMPLEMENTATION_ANSWERS` accepts, which the
    # orchestrator copies into `routing.md`'s row.
    assert or_joined(routing.IMPLEMENTATION_ANSWERS) in rows[0], (
        "the row lost the vocabulary, so a session reads a third axis with no answers"
    )


def test_the_optional_row_cites_where_its_criterions_grounds_stand():
    """#120: the row asked `crafter` · `the session` and never said how to
    answer, so it was answered by habit — and #263 is where that habit was
    measured against the same class of change done in the parent session.

    The criterion stands where the orchestrator, who fills the row, reads how
    the work is routed: `skills/implement/orchestration.md` *What the answer
    writes*. Since #1148 the skill states the criterion in one sentence and
    the grounds stand in the policy root, `docs/running/the-agent-set.md` *What a
    spawn costs*, which the skill cites. Since #2032 the citation stands in
    the **Implementation** bullet of `skills/implement/agentic-route.md`
    *Under agentic*, which *What the answer writes* cites for the
    criterion. The criterion's sentence and its grounds are the proofer's
    to read."""
    tpl = " ".join(read(*AGENTIC).split())
    # The citation `docs/running/the-agent-set.md` *What a spawn costs*, which a
    # reader who questions the criterion resolves to its grounds.
    assert cites(*SPAWN_COSTS) in tpl, (
        "the criterion no longer cites where its grounds stand"
    )


def test_the_template_PARSES_into_the_THIRD_axis_it_ships():
    """Round 1, M4: `| Implementor | Crafter the agent |` shipped green.

    Every check on this file compared strings the test itself supplied, so
    the one reader that decides whether a declaration means anything --
    `parse()` -- had never been pointed at the template a session copies. A
    corrupt third row costs nothing at the gate, which is exactly why nothing
    else would ever report it."""
    import sys

    sys.path.insert(0, os.path.join(ROOT, "lib"))
    import routing

    template = read("templates", "records", "sdd-routing.md")
    parsed = routing.parse(template)
    assert parsed is not None, "the template no longer parses as a declaration"
    assert parsed["review"] == routing.CHAIN
    assert parsed["destination"] == routing.OPEN_PR

    # Shipped as a PLACEHOLDER, unlike the other two, and that is the whole
    # point: a wrong answer in the first two makes the file no declaration, so
    # the pull request's check reads the branch as undeclared, and a wrong answer
    # here is never contradicted by anything. So copy-and-never-revisit has to land on
    # "not answered" rather than on a confident `crafter` nobody performed.
    assert parsed["implementation"] is None, (
        "the template pre-answers the one axis nothing checks, which makes "
        "the commonest mistake produce a WRONG record instead of no record"
    )
    # Round 2: `is None` is satisfied by an empty cell and by `TBD`, and both
    # were green. `parse()` cannot tell them apart -- all three are outside
    # the vocabulary -- but a PERSON can, and the person is who the
    # placeholder is for. An empty cell reads as "nothing to fill in"; `TBD`
    # reads as an answer somebody will get to. Only the shipped text says
    # what the two choices are.
    assert "| Implementation | <crafter, or: the session> |" in template, (
        "the placeholder TEXT is the half a person reads, and a blank cell "
        "or `TBD` parses identically while reading as answered"
    )

    # The label, which the placeholder cannot exercise. Substituting each
    # documented answer must yield that answer -- `| Implementor | … |` or a
    # backticked value reads as unanswered forever, silently, in every work
    # item that copies this file.
    rows = [ln for ln in template.splitlines() if ln.startswith("| Implementation |")]
    assert len(rows) == 1, "the template has no single `Implementation` row"
    for answer in routing.IMPLEMENTATION_ANSWERS:
        filled = template.replace(rows[0], f"| Implementation | {answer} |")
        assert routing.parse(filled)["implementation"] == answer, (
            f"the template's row does not accept `{answer}`, so a session "
            "filling it in as instructed still records nothing"
        )
    # The substitution above renames with the constants, so it cannot see the
    # template drift from the parser. The answers the placeholder offers a
    # person are read out and compared, as the fourth axis's case does.
    stated = offered(template, routing.IMPLEMENTATION)
    assert stated, (
        "the placeholder no longer states the third axis's two answers, so "
        "a person reads no vocabulary at the row"
    )
    assert stated == routing.IMPLEMENTATION_ANSWERS, (
        f"the template offers {stated} and the parser accepts "
        f"{routing.IMPLEMENTATION_ANSWERS}; a session filling the row in as "
        "instructed would record nothing"
    )


def test_the_template_PARSES_into_the_FOURTH_axis_it_ships():
    """The fourth axis's vocabulary is read out of the template, never retyped.

    `lib/routing.py`'s `parse()` docstring promises that
    `templates/records/sdd-routing.md` is the only spelling a session should copy and
    that a test parses the file so the two cannot drift. This is that test for
    the `Planning` row: every constant the parser accepts is substituted into
    the template's own row and parsed back, so a row labelled `Planner` or a
    vocabulary that moved in one file only is red here rather than silent in
    every work item that copies the file.

    Shipped as a placeholder for the reason the third axis is: nothing
    contradicts a wrong answer in either, so copy-and-never-revisit has to land
    on "not answered".
    """
    import sys

    sys.path.insert(0, os.path.join(ROOT, "lib"))
    import routing

    template = read("templates", "records", "sdd-routing.md")
    parsed = routing.parse(template)
    assert parsed is not None, "the template no longer parses as a declaration"
    assert parsed["planning"] is None, (
        "the template pre-answers the fourth axis, which makes the commonest "
        "mistake produce a WRONG record instead of no record"
    )
    # The template's placeholder row, which `offered` below parses for the
    # two answers a person reads at the row.
    assert "| Planning | <framer, or: the session> |" in template, (
        "the placeholder TEXT is the half a person reads, and a blank cell or "
        "`TBD` parses identically while reading as answered"
    )

    rows = [ln for ln in template.splitlines() if ln.startswith("| Planning |")]
    assert len(rows) == 1, "the template has no single `Planning` row"
    for answer in routing.PLANNING_ANSWERS:
        filled = template.replace(rows[0], f"| Planning | {answer} |")
        assert routing.parse(filled)["planning"] == answer, (
            f"the template's row does not accept `{answer}`, so a session "
            "filling it in as instructed still records nothing"
        )
    # The vocabulary is READ OUT of the template and compared, rather than
    # each constant being looked for inside it. Substituting the constants
    # into the row above is self-consistent by construction -- rename
    # `BY_FRAMER` and the substitution renames with it -- so on its own it
    # cannot see the two files drift apart. This direction can: the answers
    # the comment offers a person have to BE the answers the parser accepts.

    stated = offered(template, routing.PLANNING)
    assert stated, (
        "the placeholder no longer states the fourth axis's two answers, so "
        "a person reads no vocabulary at the row"
    )
    assert stated == routing.PLANNING_ANSWERS, (
        f"the template offers {stated} and the parser accepts "
        f"{routing.PLANNING_ANSWERS}; a session filling the row in as "
        "instructed would record nothing"
    )


def offered(template, label):
    """The two answers the template's LABEL row offers a person, read out of
    its placeholder `<first, or: second>`; None where the row has no such
    placeholder."""
    m = re.search(
        rf"^\| {re.escape(label)} \| <([^,>]+), or: ([^>]+)> \|$", template, re.M
    )
    return m.groups() if m else None


@pytest.mark.parametrize(
    "label, answers, key",
    [
        (routing.AUTOMATION, routing.AUTOMATION_ANSWERS, "automation"),
        (routing.MERGE, routing.MERGE_ANSWERS, "merge"),
    ],
)
def test_the_template_PARSES_into_the_NEWEST_row_it_ships(label, answers, key):
    """The fifth row and the sixth, on the terms the third and fourth have.

    `Automation` is a property of the run, and `Merge` a permission the
    person grants for it (#1682). Each is read out of the template and
    parsed back, so a row labelled `Automated` or `Merged`, or a vocabulary
    that moved in one file only, is red here rather than silent in every
    work item that copies the file.

    Shipped as a placeholder, and for these rows the reason is sharper than
    for the two above. An absent `Automation` row means nobody was ever
    asked; a pre-answered one means a question nobody put reads as a promise
    somebody made. That is #151's shape, which is the thing the row exists
    to end. A pre-answered `Merge` row would grant a permission nobody gave.
    """
    template = read("templates", "records", "sdd-routing.md")
    parsed = routing.parse(template)
    assert parsed is not None, "the template no longer parses as a declaration"
    assert parsed[key] is None, (
        f"the template pre-answers `{key}`, which makes the commonest "
        "mistake produce a WRONG record instead of no record"
    )
    rows = [ln for ln in template.splitlines() if ln.startswith(f"| {label} |")]
    assert len(rows) == 1, f"the template has no single `{label}` row"
    # The `<` that opens a placeholder cell, the shape a person reads as a
    # row to fill and
    # `test_no_committed_declaration_still_carries_a_template_placeholder`
    # refuses in a committed declaration.
    assert rows[0].split("|")[2].strip().startswith("<"), (
        f"the `{label}` row stopped shipping a placeholder a person reads"
    )
    for answer in answers:
        filled = template.replace(rows[0], f"| {label} | {answer} |")
        assert routing.parse(filled)[key] == answer, (
            f"the template's `{label}` row does not accept `{answer}`, so "
            "a session filling it in as instructed still records nothing"
        )
    # The vocabulary READ OUT of the placeholder, the direction that can see
    # the two files drift. Substituting the constants is self-consistent by
    # construction; what the person reads has to BE what the parser takes.
    stated = offered(template, label)
    assert stated, f"the placeholder no longer states `{label}`'s two answers"
    assert stated == answers, (
        f"the template offers {stated} for `{label}` and the parser accepts {answers}"
    )


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def labelled_table(text, first_column, second_column):
    """The body rows of the table whose header is exactly those two columns.

    Question 1 is `| Order | Label | Description |` and question 2 is
    `| Order | Box | Checked | Not checked |`, so the pair names one of them
    without either being found by position in the file. Question 3's table
    also opens `| Order | Label |` and stands after question 1's, so a case
    reads it out of its own section.
    """
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        header = cells(line)
        if header[:2] != [first_column, second_column]:
            continue
        rows = []
        for body in lines[i + 2 :]:
            if not body.startswith("|"):
                break
            rows.append(cells(body))
        return rows
    raise AssertionError(f"no table headed `| {first_column} | {second_column} |`")


def test_both_questions_offer_four_options():
    """S1, and #911. One batch before the first edit, and the boxes only
    where they mean something.

    The two questions used to go in one call, so a person pressing an
    answer other than `manual` (then `per axis`) was shown four boxes that
    meant nothing under it. Question 1's call now holds no box, and the
    boxes follow in a second call only under `manual`, at once and before
    the first edit. So both tables have to be there; the sentence that says
    when each is asked is the proofer's to read. Question 1 holds four
    answers since #1459.
    """
    skill = read(*QUESTION)
    # The rows of each table, which the orchestrator puts to the person as
    # the options of one `AskUserQuestion` question, four at most.
    assert len(labelled_table(skill, "Order", "Label")) == 4, (
        "question 1 does not offer exactly four options"
    )
    assert len(labelled_table(skill, "Order", "Box")) == 4, (
        "question 2 does not offer exactly four boxes"
    )


def test_question_1_spells_the_mark_of_its_marked_answer():
    """#1376 phase 4, the owner's rule of 2026-11-06: the person chooses the
    route even for a small change, so the ladder no longer skips question 1.
    Since #1459 the mark is `agentic`'s every time: a mark read off the
    ladder recommended the full chain for nearly every item, and `agentic`
    reads the ladder per item itself. The case reads the mark's spelling;
    when question 1 is put, which answer is marked and the order the options
    keep are the proofer's to read."""
    skill = flattened(read(*QUESTION))
    # The suffix the orchestrator writes after the marked option's label in
    # question 1's `AskUserQuestion` call.
    assert "` (Recommended)`" in skill, "the mark's spelling is gone"


def test_question_1_lists_the_four_modes_in_the_owners_order():
    """#1459, the owner's decision of 2026-11-09: the four answers are named
    as modes and listed `agentic`, `complete`, `manual`, `direct`, so the
    exit stays last. A mode's name does not say what it does, so the cell
    beside `agentic` has to say that `direct` is among its choices: a person
    pressing it is leaving a change that touches no source and no text an
    agent or a check reads to land with no agent. #1704 gave `direct` that
    condition under `agentic`, where the cell named a two-line fix before;
    shown red with the cell as it stood then."""
    rows = labelled_table(read(*QUESTION), "Order", "Label")
    # The labels the orchestrator puts to the person in question 1's
    # `AskUserQuestion` call, in that order; label and position are the fact.
    labels = [r[1].strip("*") for r in rows]
    assert labels == ["agentic", "complete", "manual", "direct"], (
        f"question 1 offers {labels}, not the owner's four modes in order"
    )
    # The label `direct`, which a person reads in `agentic`'s description as
    # one of the routes the orchestrator may take.
    assert "`direct`" in rows[0][2], (
        "`agentic`'s description does not say it may choose `direct`"
    )
    # The condition `skills/implement/agentic-route.md` *Under agentic*
    # gives `direct`, which the person reads before pressing the answer.
    assert "touches no source and no text an agent or a check reads" in rows[0][2], (
        "`agentic`'s description does not say when it chooses `direct`"
    )


def test_the_boxes_are_in_the_stated_order():
    """S5. The first box is a property of the run; the three below name
    parties, in the order they run.

    Asserted as an ORDER rather than as a membership, because the defect it
    guards against is positional: a reader meeting four boxes of apparently
    the same kind reads the first as a fourth party to switch on. Swap the
    first two rows and the boxes are all still present. Whether the section
    says the order is load-bearing is the proofer's to read.
    """
    rows = labelled_table(read(*QUESTION), "Order", "Box")
    boxes = [r[1] for r in rows]
    # The box labels in the order the orchestrator puts them to the person
    # in question 2's `AskUserQuestion` call; label and position are the fact.
    assert "run end to end" in boxes[0], (
        f"the property-of-the-run box is at position {boxes.index(next(b for b in boxes if 'run end to end' in b)) + 1}, "
        "not first. The order is the specification: a party box read first "
        "makes the run's own property look like a fifth party"
    )
    for i, party in enumerate(("crafter", "proofer", "pull request"), start=1):
        assert party in boxes[i], (
            f"box {i + 1} is `{boxes[i]}`; the three party boxes follow the "
            "run's property in the order they run"
        )


def test_the_ceiling_is_stated_beside_the_shape():
    """S7. The next person meets the constraint instead of discovering it:
    the section states the cap on a question's options. Where the room for
    the fourth box came from, and what a fifth does to the shape, are the
    proofer's to read. Since #1459 question 1 sits at four too, so the
    paragraph names it beside question 2.
    """
    raw = read(*QUESTION)
    skill = flattened(raw)
    # The value four, the most options the harness's `AskUserQuestion`
    # takes per question, which bounds the boxes the orchestrator puts.
    assert "at most four options per question" in skill, "the cap is unstated"
    lead = "**The ceiling.**"
    assert lead in raw, "the ceiling paragraph was renamed; this case is blind"
    ceiling = flattened(raw[raw.index(lead) :].split("\n\n", 1)[0])
    # The name `Question 1`, which a person adding a fifth answer to the
    # routing question reads to meet the cap there too.
    assert "question 1" in ceiling.lower(), "the ceiling does not name question 1"


def test_question_3_offers_the_two_merge_answers_the_parser_reads():
    """S9 of #1682. The merge into the release branch is delegated by the
    person's answer to question 3, and by nothing else. Each of its two
    answers writes one value of the `Merge` row, which `agentic pr-merge`
    reads in its one spelling, so the value an answer writes has to BE an
    answer `lib/routing.py` accepts, in the order the question offers
    them: the delegation first, then the merge left to the person.

    Neither answer carries the mark: the answer grants a permission, and a
    mark would propose the grant. When the question is put, in which call,
    and why it is not a fifth box, are the proofer's to read.
    """
    rows = labelled_table(
        section(read(*QUESTION), "## Question 3, the merge"), "Order", "Label"
    )
    assert len(rows) == 2, f"question 3 offers {len(rows)} answers, not two"
    for row, answer in zip(rows, routing.MERGE_ANSWERS, strict=True):
        # The row the answer writes, as the table's `Writes` cell gives it
        # to the orchestrator that copies it into `routing.md`.
        assert f"`{routing.MERGE}` = `{answer}`" in row[3], (
            f"question 3's answer {row[1]} does not write "
            f"`{routing.MERGE}` = `{answer}`"
        )
        # The suffix question 1's marked answer carries.
        assert "(Recommended)" not in row[1], (
            f"question 3 marks {row[1]}, proposing a permission the person grants"
        )


def test_the_section_gives_the_automation_row_its_two_answers():
    """S2 at the document: the table of what the answer writes gives the
    `Automation` row's two answers. Why the row exists is the policy's, which
    `test_the_policy_tables_the_review_answers_and_the_skill_cites_it` reads
    the skill citing, and the proofer's to read.
    """
    rows = [
        ln
        for ln in read(*ORCH).splitlines()
        if ln.startswith(f"| {routing.AUTOMATION} |")
    ]
    assert len(rows) == 1, (
        f"the section has {len(rows)} `{routing.AUTOMATION}` rows; the "
        "declaration has one"
    )
    # The answers `lib/routing.py#AUTOMATION_ANSWERS` accepts, which the
    # orchestrator copies into `routing.md`'s row.
    assert or_joined(routing.AUTOMATION_ANSWERS) in rows[0], (
        "the row lost its vocabulary"
    )


def test_agentic_writes_automation_yes_and_is_offered_no_no():
    """S6 of #1681, and #1675's second *Done when* line: under `agentic` the
    orchestrator writes `Automation` `yes` for every item. A run that may
    stop to ask is the person's choice, made by leaving box 1 unchecked under
    `manual`, and the orchestrator choosing it for them is the AI deciding to
    ask the person first.

    Read where the orchestrator reads what to write under `agentic`: the
    *Automation* bullet of `skills/implement/agentic-route.md` *Under
    agentic*, and the paragraph of `skills/implement/routing-question.md`
    *What each answer writes* that opens with what `agentic` writes. Before
    #1681 the bullet offered `no` where an item reached outside the
    repository. Whether the two passages give the grounds #1675 gives is the
    proofer's to read.
    """
    yes = f"`{routing.AUTOMATION_YES}`"
    no = f"`{routing.AUTOMATION_NO}`"
    lines = section(read(*AGENTIC), UNDER_AGENTIC).splitlines()
    # The bullet the orchestrator reads for the `Automation` row it writes
    # under `agentic`, from its label to the next bullet or blank line.
    lead = f"- **{routing.AUTOMATION}**:"
    starts = [i for i, ln in enumerate(lines) if ln.startswith(lead)]
    assert len(starts) == 1, f"*Under agentic* has {len(starts)} `{lead}` bullets"
    bullet = [lines[starts[0]]]
    for ln in lines[starts[0] + 1 :]:
        if not ln.strip() or ln.startswith("- "):
            break
        bullet.append(ln)
    bullet = flattened("\n".join(bullet))
    assert yes in bullet, "the *Automation* bullet does not give `agentic` `yes`"
    assert no not in bullet, (
        "the *Automation* bullet offers the orchestrator `no` under `agentic`"
    )
    # The paragraph of *What each answer writes* that opens with what
    # `agentic` writes, which the orchestrator copies into `routing.md`.
    paragraphs = [
        flattened(p)
        for p in section(read(*QUESTION), "## What each answer writes").split("\n\n")
    ]
    agentic = [p for p in paragraphs if p.startswith("**Under `agentic`")]
    assert len(agentic) == 1, (
        "*What each answer writes* holds no one paragraph opening with what "
        "`agentic` writes"
    )
    row = f"`{routing.AUTOMATION}` = "
    assert row + yes in agentic[0], (
        "*What each answer writes* does not give `agentic` `Automation` = `yes`"
    )
    assert row + no not in agentic[0], (
        "*What each answer writes* offers `agentic` `Automation` = `no`"
    )


def agentic_bullet(label):
    """The bullet of `skills/implement/agentic-route.md` *Under agentic* that
    opens with LABEL in bold, from its label to the next bullet or blank
    line, flattened."""
    lines = section(read(*AGENTIC), UNDER_AGENTIC).splitlines()
    lead = f"- **{label}**:"
    starts = [i for i, ln in enumerate(lines) if ln.startswith(lead)]
    assert len(starts) == 1, f"*Under agentic* has {len(starts)} `{lead}` bullets"
    bullet = [lines[starts[0]]]
    for ln in lines[starts[0] + 1 :]:
        if not ln.strip() or ln.startswith("- "):
            break
        bullet.append(ln)
    return flattened("\n".join(bullet))


def agentic_paragraph(opening):
    """The paragraph of `skills/implement/agentic-route.md` *Under agentic*
    whose text opens with OPENING, flattened."""
    found = [
        flattened(p)
        for p in section(read(*AGENTIC), UNDER_AGENTIC).split("\n\n")
        if flattened(p).startswith(opening)
    ]
    assert len(found) == 1, (
        f"*Under agentic* holds {len(found)} paragraphs opening {opening!r}"
    )
    return found[0]


SMALL_CHANGE = "### A small change"


def test_the_test_of_a_small_change_is_stated_once_outside_under_agentic():
    """#1704 and #1725, A1 of their work item's design: the test of a small
    change is stated once, in its own subsection of the orchestrator's file
    and outside *Under agentic*, with one counted clause and two judged
    clauses, and the default of the count stands there. Shown red at the
    tree before the subsection was written, where the file's headings held
    no such heading. Since #2032 *Under agentic* stands in a file of its
    own, which a ticket answered otherwise does not open, and the
    subsection stays where every routing answer reads it (A6 of #2032's
    plan). Whether the clauses read as H1 states them is the proofer's to
    read."""
    text = read(*ORCH)
    # The heading every other text cites the test by, and its place: the
    # orchestrator's file, which every ticket opens, and not the file of
    # the routes under `agentic`.
    headings = [ln for ln in text.splitlines() if ln.startswith("#")]
    assert SMALL_CHANGE in headings, "the test of a small change has no heading"
    assert "### Under agentic" not in headings, (
        "*Under agentic* stands in the orchestrator's file again"
    )
    assert SMALL_CHANGE not in read(*AGENTIC), (
        "*A small change* stands in the file of the routes under `agentic`"
    )
    body = flattened(section(text, SMALL_CHANGE))
    missing = [
        fact
        for fact in (
            # The leads of the three clauses.
            "**The counted clause.**",
            "**The first judged clause.**",
            "**The second judged clause.**",
            # The key a repository sets the count by, its member, and the
            # default where the key does not set it (H2).
            "`agentory/config.json`'s `Small change` key",
            "`lines`",
            "50 where the key does not set it",
            # The module that reads the counted clause after the last round
            # record (H3).
            "`lib/small_change.py`",
        )
        if fact not in body
    ]
    assert not missing, f"*A small change* no longer states {missing}"


def test_the_small_changes_default_count_is_one_number_in_three_places():
    """#1704 and #1725, A1's half that phase 3 of their work item delivers:
    the default of the key's `lines` stands in *A small change*, in
    `templates/setup/config.md` *Small change* and in
    `lib/small_change.py#LINES_DEFAULT` as one number, and *A small change*
    cites that section for the key and its globs and states no glob. Shown
    red at the tree before the section was written, where the subsection
    cited no section of the template."""
    small = load_lib_module("small_change.py", "small_change_for_the_waiver")
    test = flattened(section(read(*ORCH), SMALL_CHANGE))
    key = section(read("templates", "setup", "config.md"), "## Small change")
    # The member's row of the section's table: its name, then its value,
    # then what a member left out reads as.
    [row] = [ln for ln in key.splitlines() if ln.startswith(f"| `{small.LINES}` |")]
    # The default as each text writes it, beside the module's value.
    default = small.LINES_DEFAULT
    assert f"{default} where the key does not set it" in test, test
    assert row.endswith(f"| {default} |"), row
    # The citation by which the test names the key's one home.
    assert "`templates/setup/config.md` *Small change*" in test, test
    # No glob of the key stands in the test; the section holds each default.
    for glob in small.TESTS_DEFAULT:
        assert glob not in test, f"*A small change* states the glob {glob}"
        assert f"`{glob}`" in key, f"*Small change* lost the default glob {glob}"


def test_the_review_bullet_routes_by_what_the_item_needs():
    """#1929 S3 and S4: the Review bullet sends a change `straight to the PR`
    where the issue fixes it and the two judged clauses of *A small change*
    hold, never by the counted clause; every other change takes one review,
    and a refactor of wiring or a change that removes, moves or narrows a
    test keeps the default of three. The sentence on a small change stays
    out of the paragraph on work whose done is a person's eye (#1704)."""
    bullet = agentic_bullet(routing.REVIEW)
    assert f"`{routing.DIRECT}` where the issue fixes the change" in bullet, bullet
    assert (
        "the first and the second judged clause of "
        "`skills/implement/orchestration.md` *A small change*" in bullet
    )
    assert "the counted clause is no ground for the route" in bullet
    assert f"`{routing.CHAIN}` with one review" in bullet
    assert "its first finding round is where the orchestrator weighs" in bullet
    assert "The one review caps nothing" in bullet
    assert "*No fix that no round reads*" in bullet
    assert "a `must` keeps its fix pass" in bullet
    assert "A refactor of wiring" in bullet
    assert "moves, splits or reconnects the calls between modules" in bullet
    assert "removes, moves or narrows an existing test" in bullet
    assert f"keeps the default of three and never goes `{routing.DIRECT}`" in bullet
    assert "where a change is both, the default holds" in bullet
    assert "*Why this way* says which the item takes" in bullet
    assert "small by *A small change*" not in bullet
    eye = agentic_paragraph(
        "**Work whose done is a person's eye is not routed through review rounds.**"
    )
    assert "small" not in eye, (
        "the paragraph on work whose done is a person's eye still routes a small change"
    )


def test_the_review_chain_leaves_the_counts_of_rounds_to_the_run():
    """#1929 Scope item 6: the review chain's orchestration names the point
    of weighing for the default and for one review, and states neither count."""
    ends = flattened(
        section(
            read("skills", "code-review", "orchestration.md"),
            "## Orchestrator: the run ends with a verifying round",
        )
    )
    assert "by default and for a work item routed for one review" in ends
    assert "the three finding rounds at which" not in ends


def test_the_planning_bullet_gives_a_framer_to_an_open_choice_and_counts_nothing():
    """#1929 S1: a framer where a design choice is open, with a symptom that
    names no producer as the example, and no count of documents."""
    bullet = agentic_bullet(routing.PLANNING)
    assert "where the issue leaves a design choice open" in bullet
    assert "more than one approach meets the issue's words" in bullet
    assert (
        "a result a person or another program sees, or in the cases that fail" in bullet
    )
    assert "reports a symptom and names nothing that produces it" in bullet
    assert "by naming the place and what stands there after" in bullet
    assert "A count of the documents that state a rule is no ground" in bullet
    assert "more than one document" not in bullet


def test_the_implementation_bullet_reads_the_phases_and_no_count():
    """#1929 S2: the session builds unless the orchestrator judges the plan's
    phases more than it can hold beside the run, a plan of more than one
    phase being the signal it weighs; a count of lines or files is no ground
    for a crafter on its own, and *What the answer writes* cites the bullet
    and states no criterion."""
    bullet = agentic_bullet(routing.IMPLEMENTATION)
    assert "a plan of more than one phase" in bullet
    assert "each built and verified before the next" in bullet
    assert "A count of lines or files is no ground for `crafter` on its own" in bullet
    assert "where it judges the phases more than it can hold" in bullet
    assert "and there the row reads" not in bullet
    answer = flattened(section(read(*ORCH), "### What the answer writes"))
    assert "large enough to threaten" not in answer
    assert (
        "`crafter` answers by the **Implementation** bullet of "
        "`skills/implement/agentic-route.md` *Under agentic*" in answer
    )
    assert "is a step to send to `tracer`" in answer


def test_a_route_is_raised_to_a_crafter_or_the_full_default():
    """#1929 S5: the two raises the new criteria need, beside the raises and
    the sentence that no route is lowered."""
    raised = agentic_paragraph("**A route is raised when the work outgrows it")
    assert (
        "takes `crafter` where the frame, once drawn, holds a plan of more than one phase"
        in raised
    )
    assert "that the orchestrator judges more than it can hold" in raised
    assert "An item given one review takes the default of three" in raised
    assert "A route is not lowered" in raised


def test_a_route_of_fewer_rounds_is_read_against_the_removes_before_a_round():
    """#1969 S1 to S9, S11: the raise paragraph reads `## Removes` against a
    route of fewer than three rounds before the first round, and *The frame is
    read against the issue at the spawn* cites it. Shown red with the reading
    taken out of the paragraph, and again with the citation taken out."""
    raised = agentic_paragraph("An item whose *Why this way* gives it fewer rounds")
    assert "one review or `straight to the PR`" in raised
    assert "`frame/design.md` `## Removes` before its first round" in raised
    assert (
        "before its own first edit of the build where it drew the frame itself"
        in raised
    )
    assert "the reading is taken again before the next round" in raised
    assert (
        "a run that reaches a round with no reading takes it before that round"
        in raised
    )
    assert "removes, moves or narrows an existing test raises the route" in raised
    assert "The no-change block, and a table that holds" in raised
    assert "first cell reads `nothing`, raise nothing and write no row" in raised
    assert "A reading of a section that names a removal leaves one row" in raised
    assert "A frame with no `## Removes` section is a gap of the frame" in raised
    assert "answers raised to the default of three, or kept" in raised
    assert "says why those rows remove, move or narrow no existing test" in raised
    spawn = reading_section()
    assert (
        "reads the route against `## Removes` as the paragraph of "
        "`skills/implement/agentic-route.md` *Under agentic* "
        "opening **A route is raised when the work outgrows it** states" in spawn
    )


def test_a_small_change_gives_a_route_only_its_two_judged_clauses():
    """#1929 S6: *A small change* no longer has the orchestrator apply its
    three clauses to a route."""
    body = flattened(section(read(*ORCH), SMALL_CHANGE))
    assert "For a route, the orchestrator applies the three clauses" not in body
    assert (
        "reads the two judged clauses for a route, and never the counted clause" in body
    )


def test_under_agentic_names_what_no_route_drops():
    """#1929 S7: the inspection, the broad run and the records the checks
    read are named at the pull request, cited to the core, and their
    decision placed on #1922 with no time named;
    the sentence on a framer and nothing more is gone. Since #2032 the
    paragraph cites the core's section for what each invariant holds and
    states none of it again (its design's `## Removes`), and says what an
    item answered `stop before the pull request` owes."""
    kept = agentic_paragraph("**No route drops the inspection, the broad run")
    assert (
        "`skills/core/SKILL.md` *Judgment is not licence to skip a party* holds them"
        in kept
    )
    assert "Every work item keeps the records" not in kept
    assert "taken on its issue #1922" in kept
    assert "after the benchmark runs again" not in kept
    assert (
        "owes the broad run, or the check `Test runner` names, and the inspector's "
        "cleared inspection when its pull request opens" in kept
    )
    assert "Every work item takes" not in kept
    assert "no orchestrator decides it for an item" in kept
    assert "A framer and nothing more" not in section(read(*AGENTIC), UNDER_AGENTIC)


def test_direct_has_a_condition_and_weighs_no_signal():
    """#1704, A3, and Q2's answer: `direct` takes a change that touches no
    source and no text an agent or a check reads, beside work whose done is
    a person's eye, and the six signals go, with the ladder's sentence that
    called the rung one of them. Shown red with the paragraph as it stood
    before the change. Whether the paragraph's grounds read as D12 states
    is the proofer's to read."""
    direct = agentic_paragraph("**`direct` ")
    assert (
        "takes a change that touches no source and no text an agent or a check reads"
        in direct
    ), "the paragraph on `direct` does not state its condition"
    # The paragraph that keeps the second condition, cited by its lead.
    assert (
        "the paragraph opening **Work whose done is a person's eye is not "
        "routed through review rounds**" in direct
    ), direct
    assert "signal" not in direct, "the paragraph on `direct` still weighs signals"
    ladder = flattened(
        section(read(*ORCH), "## Orchestrator: when a work item is required")
    )
    assert "signal" not in ladder, "the ladder still calls the rung a signal"


CRAFTER = ("agents", "crafter.md")
SDD_SKILL = ("skills", "implement", "SKILL.md")
# The row of *Under agentic*'s table of combinations that do not stand which
# a crafter building with no frame fills, and the clause of the ladder and
# of the file set that cite it.
CRAFTER_ROW = "`crafter` building with no frame"
FRAME_OF_A_CRAFTER_ITEM = (
    "an item a crafter builds writes `frame/design.md` and `frame/plan.md` "
    "before implementing, whatever its rung"
)


def crafter_row():
    """The row of the table under **Three combinations do not stand** that
    names a crafter building with no frame, flattened."""
    rows = [
        flattened(ln)
        for ln in section(read(*AGENTIC), UNDER_AGENTIC).splitlines()
        if ln.startswith(f"| {CRAFTER_ROW} |")
    ]
    assert len(rows) == 1, f"*Under agentic* holds {len(rows)} rows of {CRAFTER_ROW!r}"
    return rows[0]


def test_a_crafter_never_builds_without_a_frame_and_the_session_draws_one():
    """#1864, *Scope* item 1, S1: the table's row gives the one answer, that an
    issue standing as the frame is no frame, with its reason, and says the
    orchestrator draws the frame itself before the spawn with `Planning`
    `the session` unless the **Planning** bullet calls for a framer. Shown red
    against the tree before the change, where the row held its reason alone. Whether the answer reads
    as the frame's `chosen` row states it is the proofer's to read."""
    row = crafter_row()
    for phrase in (
        "an issue that fixes the change stands as no frame",
        "the orchestrator draws the frame of `frame/design.md` and "
        "`frame/plan.md` itself before the spawn",
        f"`{routing.PLANNING}` `{routing.BY_SESSION}`",
        "unless the **Planning** bullet calls for a framer",
        "holds a `## Phases` table with at least one phase row",
    ):
        assert phrase in row, f"the row of {CRAFTER_ROW!r} does not say {phrase!r}"


def test_the_row_of_a_crafter_without_a_frame_cites_the_records_arm():
    """#2066, *Scope* item 9, S4: the row cites the records arm of the
    preflight, which refuses the combination, and no longer the inspector's
    step 4. Shown red against the row as #1864 wrote it, which cited the
    inspector's step."""
    row = crafter_row()
    assert (
        "the records arm of the preflight refuses a crafter's work item that holds "
        "no such frame (`skills/verify/scripts/gate_records.py`)"
    ) in row, row
    assert "`agents/inspector.md` step 4" not in row, row


def test_the_planning_bullet_writes_no_row_only_for_the_sessions_own_build():
    """#1864, *Scope* item 2, S3: the clause that no row is written where the
    item needs no frame is narrowed to the session's own build, and the
    bullet says an item a crafter builds takes `framer` or `the session` by
    its own criterion. Shown red against the tree before the change, where the clause stood whole."""
    bullet = agentic_bullet(routing.PLANNING)
    assert "no row where the item needs no frame" not in bullet, bullet
    assert "no row only where the session builds an item that needs no frame" in bullet
    assert (
        f"An item `{routing.IMPLEMENTATION}` `{routing.BY_CRAFTER}` builds takes "
        f"`{routing.BY_FRAMER}` or `{routing.BY_SESSION}`"
    ) in bullet, bullet
    assert CRAFTER_ROW in bullet, bullet


def test_the_ladder_frames_an_item_a_crafter_builds_whatever_its_rung():
    """#1864, *Scope* item 4, S4: the ladder says an item a crafter builds
    writes `frame/design.md` and `frame/plan.md` before implementing,
    whatever its rung, citing the row; so does the *When* cell of the
    `frame/plan.md` row of the file set. Shown red against the tree before the change, where the
    second rung gave a plan with no phases to any item."""
    ladder = flattened(
        section(read(*ORCH), "## Orchestrator: when a work item is required")
    )
    assert FRAME_OF_A_CRAFTER_ITEM in ladder, ladder
    assert CRAFTER_ROW in ladder, ladder
    cells = [
        flattened(ln)
        for ln in read(*SDD_SKILL).splitlines()
        if ln.startswith("| `frame/plan.md` |")
    ]
    assert len(cells) == 1, cells
    assert "a crafter's item holds both frame files before the build" in cells[0]
    assert CRAFTER_ROW in cells[0], cells[0]


def test_what_the_answer_writes_gives_a_crafter_item_a_planning_row_under_every_answer():
    """#1864, *Scope* item 3, S4: under `complete` and `manual`, where no
    rung calls for a frame and `Implementation` reads `crafter`, the
    `Planning` row is written as the **Planning** bullet of *Under agentic*
    gives it, citing the row. Shown red against the tree before the change, where the paragraph
    wrote no row where no frame was called for."""
    paragraph = [
        flattened(p)
        for p in section(read(*ORCH), "## Orchestrator: how the work is routed").split(
            "\n\n"
        )
        if p.startswith("It is a record, not a box")
    ]
    assert len(paragraph) == 1, paragraph
    assert CRAFTER_ROW in paragraph[0], paragraph[0]
    assert "No row is written where no frame is called for." not in paragraph[0]
    assert (
        "Under `complete` and `manual`, where no rung calls for a frame and "
        "`Implementation` reads `crafter`"
    ) in paragraph[0], paragraph[0]
    assert "no frame is called for or chosen and the session builds" in paragraph[0]


def test_a_crafter_stops_at_its_spawn_where_the_work_item_holds_no_frame():
    """#1864, *Scope* item 5, S5: step 4 of the crafter's order of work stops
    the build where the work item holds no frame, whatever `routing.md`'s
    `Planning` row reads, and says what stands in for the frame and what
    does not. Shown red against the tree before the change, where the stop held only where
    `routing.md` declared a framer."""
    steps = section(read(*CRAFTER), "## Order of work")
    step = flattened(steps[steps.index("4. ") : steps.index("5. ")])
    for phrase in (
        "stop before building and hand back that the work item holds no frame",
        "whatever `routing.md`'s `Planning` row reads",
        "`frame/design.md` stands and `frame/plan.md` stands with a `## Phases` "
        "table holding at least one phase row",
        "An issue, a spawn prompt or a phase record stands in for neither file",
    ):
        assert phrase in step, f"step 4 does not say {phrase!r}: {step}"
    assert "declares a framer" not in step, step
    assert "not evidence about the rung" not in step, step


FRAMER = ("agents", "framer.md")


def test_no_agent_definition_tells_an_agent_to_ask_a_person():
    """The class behind 🟡 4, pinned by the one name that was measured.

    An agent definition instructing an agent to call a tool it cannot reach is
    exactly what went undetected here: the build moved the routing batch to
    `agents/framer.md`, every case stayed green, and nothing in the tree could
    see that the instruction was unperformable.

    **This is one name, not a vocabulary.** A sweep over `agents/*.md` for
    every tool an agent cannot reach needs a list of what each agent has, kept
    in step with the harness — that is mechanism this case does not add, and
    it is handed over as a ticket instead. What this case holds
    is the measured instance and the glob: a fourth agent definition added
    tomorrow is checked on the day it lands.
    """
    import glob

    definitions = sorted(glob.glob(os.path.join(ROOT, "agents", "*.md")))
    assert len(definitions) >= 3, f"agents/*.md matched {len(definitions)} files"
    for path in definitions:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        name = os.path.relpath(path, ROOT)
        for line in text.splitlines():
            if "AskUserQuestion" not in line:
                continue
            # Naming the tool to say it is ABSENT is the whole repair, so the
            # sentence that does it has to be allowed. What is refused is an
            # instruction to use it: `agents/framer.md` *Never* and every
            # other definition's *Never* forbid an agent to ask a person, and
            # an agent told to call the tool would try a call it cannot make.
            # ONE spelling across every definition, deliberately. A marker
            # list that grows a phrase per file is a list that stops being a
            # check, so a definition saying the tool is absent says it this
            # way — and the case is what keeps the four sentences in step.
            assert "no `AskUserQuestion`" in line, (
                f"{name} names `AskUserQuestion` outside the sentence that "
                "says an agent does not have it. No agent this plugin spawns "
                "can reach that tool, so an instruction to use it is an "
                "instruction nothing can carry out"
            )


def test_the_framer_writes_rule_changes_from_the_index():
    """S15 of #953. The framer states each rule change in `## Rule changes`
    as the settle skill's section says, picks its file from the index, and
    reads the policy in force as the implement skill states it. The
    definition cites the grammar, the index and the model; whether it
    restates either is the proofer's to read."""
    framer = flattened(read(*FRAMER))
    # The citation `skills/settle/rule-changes.md` *Rule changes*, which the
    # framer resolves to the grammar `rule_changes.py#parse` reads; the
    # citation is the fact.
    assert "as `skills/settle/rule-changes.md` *Rule changes* states it" in framer
    # The path `<policy root>/README.md`, which the framer opens to pick each
    # `file:`.
    assert "picked from the index, `<policy root>/README.md`" in framer
    # The citation of the policy-in-force model, which the framer resolves.
    assert (
        "the policy in force as " + ("`skills/implement/SKILL.md` *Document layout*")
        in framer
    )


def test_a_mark_is_not_the_answer_to_a_blocked_step():
    """#1148, `frame/design.md` *Scope* item 6. The framer decides whether a
    work item adds a mark, so the owner's rule stands in its definition: a
    design adding a mechanism names what it takes out in `## Removes`, and a
    blocked step is answered at its cause. The definition cites the rule a
    mechanism is kept against; the rule's sentences are the proofer's to
    read."""
    raw = read(*FRAMER)
    lead = "**A mark is not the answer to a blocked step.**"
    assert lead in raw, "the rule was renamed; this case is blind"
    paragraph = flattened(raw[raw.index(lead) :].split("\n\n", 1)[0])
    # The citation of the core's section, which the framer resolves to the
    # rule a mechanism it adds is kept against.
    assert (
        "`skills/core/SKILL.md` *The rule a mechanism is kept against*" in paragraph
    ), "the rule no longer cites the core's section"


def test_both_halves_of_the_frame_reading_cite_the_alternatives_table():
    """#1148, `frame/design.md` *Scope* item 12. The orchestrator reads the
    frame against the issue before the first build spawn and the framer
    answers in one exchange. Both halves send a rejected proposal to the
    plan's *Alternatives considered*. The answers, the bound and the check
    line are the proofer's to read. The framer's half stands in
    `skills/implement/framing.md` since #1772, which a framer reads before
    the first build spawn."""
    raw = read("skills", "implement", "framing.md")
    lead = "**An orchestrator's reading of the frame is answered in one exchange.**"
    assert lead in flattened(raw), "`skills/implement/framing.md` lost the rule"
    paragraph = raw[raw.index(lead) :].split("\n\n", 1)[0]
    reading = reading_section()
    for half, text in (("framer", flattened(paragraph)), ("orchestration", reading)):
        # The heading *Alternatives considered*, which the framer resolves in
        # `frame/plan.md` to write a rejected proposal as a row.
        assert "*Alternatives considered*" in text, (
            f"the {half} half no longer sends a rejection to the plan's "
            "Alternatives table"
        )


def test_the_frame_reading_cites_what_the_framer_leaves_to_the_build():
    """#1702, design *Scope* item 5. The orchestrator's read of the frame
    against the issue is the first reader of a fact stated twice or a
    sentence of code detail, and it finds both by the framer's rule rather
    than by a copy of it. What the read sends and how the framer answers is
    the proofer's to read."""
    reading = reading_section()
    # The citation of the framer's rule, which the orchestrator resolves to
    # what a frame states and what it leaves to the build.
    assert (
        "`agents/framer.md` *A frame states the plan and leaves the code to the build*"
        in reading
    ), "the frame's read no longer cites the framer's rule"


def test_the_frame_reading_looks_for_a_gap():
    """#1712, design *Scope* item 13. A gap of the frame costs least where
    the orchestrator's read before the first build spawn finds it, and the
    read looked for a fact stated twice and for code detail alone. It also
    looks for a gap of the frame, by the builder's rule that defines one,
    and for a later phase that names no handover it stands on. What the
    read sends and how the framer answers is the proofer's to read."""
    reading = reading_section()
    missing = [
        fact
        for fact in (
            # A gap, and the builder's rule that says what one is (design
            # *Data & interfaces* H4).
            "for a gap of the frame, as "
            "`skills/implement/SKILL.md` *The frame is judged before it is built to*",
            # The column of the Phases table a later phase names its
            # handovers in (design *Data & interfaces* H1), and the word a
            # cell that names none reads.
            "`Stands on` cell is empty",
            "`nothing`",
        )
        if fact not in reading
    ]
    assert not missing, f"the frame's read no longer looks for {missing}"


def reading_section():
    """`skills/implement/frame-reading.md` *The frame is read against the
    issue at the spawn*, flattened, up to the next heading of its level or
    above."""
    return flattened(
        section(
            read(*FRAME_READING), "## The frame is read against the issue at the spawn"
        )
    )


def test_each_frame_reading_leaves_a_row_a_reading_with_no_proposal_among_them():
    """#1723, A8 and H4 of its work item's design. A reading at the spawn
    that proposed nothing took no row, so a frame the orchestrator read and
    found sound and one it never read left the same records. Each reading
    leaves one row of the plan's judgments, zero proposals among them, with
    four counts and the frame's commit. Seen red against the section
    before the rewrite. How the row's cells are worded is the proofer's to
    read."""
    reading = reading_section()
    missing = [
        fact
        for fact in (
            # The rule's lead, which the orchestrator acts on and which says
            # a reading with no proposal leaves a row.
            "**Each reading leaves one row of `frame/plan.md` *Judgments of the "
            "run*, a reading that proposed nothing among them.**",
            # A count of zero is written, so a row of nothing found reads as
            # a reading made.
            "each written also where it is 0",
            # The framer's three answers, one count each beside the
            # proposals.
            "agree, agree with a change and reject",
            # The coordinate the row names, the frame the reading read.
            "the commit of the frame the reading read",
        )
        if fact not in reading
    ]
    assert not missing, f"the reading's row no longer says {missing}"


def test_a_frame_departing_from_the_issue_found_after_the_spawn_takes_a_row():
    """#1723, H5 of its work item's design. No record said whether a
    defect a round or the inspector found had been in the frame before the
    build, so nothing counted what the reading at the spawn missed. Such a
    defect takes a row of the plan's judgments naming the finding or the
    inspection, the frame's coordinate and the issue's item, and a fold's
    row that holds it takes no second row. Seen red against the section
    before the rule was written. How the cells are worded is the proofer's
    to read."""
    reading = reading_section()
    lead = (
        "**A defect found after the spawn whose cause is a frame that departs "
        "from the issue takes a row of `frame/plan.md` *Judgments of the run* "
        "too.**"
    )
    assert lead in reading, "the section lost the departure's row"
    rule = reading[reading.index(lead) :].split(" **", 1)[0]
    missing = [
        fact
        for fact in (
            # The two parts of the issue a frame departs from.
            "decisions or its *Done when*",
            # How the row names a round's finding.
            "`round-<N>#<n>`",
            # How it names the inspection, by the line `lib/fields.py`
            # reads.
            "`target:` commit",
            # The two coordinates the row's grounds name.
            "the frame's coordinate",
            # A fold's row that holds the cause, which takes no second row.
            "no second row",
        )
        if fact not in rule
    ]
    assert not missing, f"the departure's row no longer says {missing}"


def test_the_framer_leaves_a_mark_in_the_tree():
    """S12. Measured at the frame: 0 of 84 work items carry any mark in
    `frame/design.md`, and the definition asked for none.

    `crafter` leaves a mark and `proofer` writes round records, so the framer was
    the only party in the chain whose work left no evidence that it happened —
    only a claim in a row somebody typed.

    Both ends are asserted: the definition that tells a framer to write it and
    the template a session copies. Either alone ships a mark nobody writes or
    a line nobody was told to fill in.
    """
    # The mark's shape, which `chain_check.py#MARK_RE` matches at the foot
    # of `frame/design.md`, in the template and in the framer's definition.
    line = "Framed <date> by <who>, before the build."
    template = read("templates", "records", "sdd-design.md")
    assert line in template, (
        "`templates/records/sdd-design.md` ships no mark, so every spec copied from it "
        "is a frame with no evidence it was framed"
    )
    assert template.rstrip().endswith(line), (
        "the mark is not at the foot of the file; the check reads the same "
        "shape `routing.md` and `plan.md` already end with"
    )
    framer = flattened(read(*FRAMER))
    assert line in framer, (
        "the framer is not told to write the mark, so the template's line "
        "survives into the committed spec as a placeholder"
    )


def test_the_planning_row_is_a_record_and_not_a_checkbox():
    """#88, cited rather than re-argued: the question grows only where a
    decision is genuinely a person's, and `agents/framer.md`'s `## Job` says
    the SDD ladder decides this one, or under `agentic` the orchestrator
    (#1459).

    Both halves are asserted, because either alone passes over the state that
    matters. The row has to be IN the orchestrator's routing section — an axis
    nobody documents is a template row a session meets with no account of it —
    and it must not appear among the boxes.

    **Renamed and rewritten from
    `test_the_fourth_axis_is_a_record_and_not_a_fourth_checkbox`, which named
    `Planning` by POSITION and counted the boxes.** Both spellings stopped
    being about `Planning` the moment a row was added: the declaration's
    fourth row is not `Planning` any more, and the question's box count is
    four because one of the new rows genuinely IS a person's decision — which
    is what #88's rule permits rather than what it forbids. The rule was
    always about this row and never about a number, so the assertions are
    over the row's NAME. A count here would have gone red at the next phase
    for a change the rule allows, and a reader would have read that red as
    the rule being broken.
    """
    skill = read(*ORCH)
    rows = [ln for ln in skill.splitlines() if ln.startswith(f"| {routing.PLANNING} |")]
    assert len(rows) == 1, (
        f"the routing section has {len(rows)} `{routing.PLANNING}` rows; the "
        "declaration has exactly one"
    )
    # The answers `lib/routing.py#PLANNING_ANSWERS` accepts, which the
    # orchestrator copies into `routing.md`'s row.
    assert or_joined(routing.PLANNING_ANSWERS) in rows[0], (
        "the row lost the vocabulary, so a session reads an axis with no answers"
    )

    # The box tables the orchestrator puts to the person carry no `Planning`
    # box, so the person is never asked an axis the SDD ladder, or under
    # `agentic` the orchestrator, decides. `skills/implement/orchestration.md`
    # *The declaration has one more row, and nobody is asked about it.*
    # forbids the box, and a box labelled so is one the orchestrator would
    # put to the person.
    tables = checkbox_tables(read(*QUESTION))
    assert tables, "the routing question's file holds no table of boxes to read"
    for boxes in tables:
        assert not any(
            routing.BY_FRAMER in b or routing.PLANNING in b for b in boxes
        ), (
            "the `Planning` axis reached a checkbox table, which is the one "
            "place #88 says it must not be"
        )


def test_no_committed_declaration_still_carries_a_template_placeholder():
    """Round 2: nothing reads the third axis, so nothing reports a work item
    that copied the template and never filled the row in.

    The `Branch` row is the contrast that shows this is a real gap rather
    than a tidy one: leaving ITS placeholder produces a branch name nothing
    matches, no declaration names the branch, and the pull request's check
    reads that branch as undeclared. The third axis has no such reader, so the placeholder
    would sit in the record forever, reading to a person as an answer."""
    import glob

    for path in sorted(
        glob.glob(os.path.join(ROOT, "agentory", "threads", "*", "routing.md"))
    ):
        with open(path, encoding="utf-8") as f:
            for line in f:
                if not line.startswith("|"):
                    continue
                label, _, value = line.strip().strip("|").partition("|")
                assert not value.strip().startswith("<"), (
                    f"{os.path.relpath(path, ROOT)} still carries the "
                    f"template placeholder for `{label.strip()}`"
                )


def test_the_policy_tables_the_review_answers_and_the_skill_cites_it():
    """Four combinations, because two of them are the ones that surprise
    people: a chain declaration that never opens a pull request is checked by
    nothing. Since #1148 the policy section the skill cites holds them: its
    table gives what each `Review` answer owes at the pull request, keyed by
    the answer. The paragraph on the two that open none is the proofer's to
    read."""
    skill = flattened(read(*ORCH))
    policy = in_force(*DECLARATION)
    # The `Review` answers `lib/routing.py#REVIEW_ANSWERS` accepts, as the
    # policy table's row keys a reader looks an answer up by.
    for answer in routing.REVIEW_ANSWERS:
        assert f"| {answer} |" in policy, f"the policy's table lost the row `{answer}`"
    # The citation `docs/running/the-review-and-parity-arms.md` *The declaration, and
    # where the check went*, which the orchestrator resolves to the table.
    assert cites(*DECLARATION) in skill, "the skill does not cite the combinations"


def test_the_skill_names_where_the_answer_is_written():
    skill = flattened(read(*ORCH))
    # The path the orchestrator writes the answer to, under the file name
    # `lib/routing.py#FILENAME` reads, and the template it copies, which it
    # opens.
    assert f"agentory/threads/<work-item-id>/{routing.FILENAME}" in skill
    assert "templates/records/sdd-routing.md" in skill


def test_the_routing_question_names_the_trailer_that_records_no_work_item():
    """#1027: nothing reads `[no-review]` any more, so the skill names the
    record that replaced it, the trailer (#1376). The trailer stands in the
    description of question 1's exit, in the routing question's file since
    #1477."""
    # The trailer `chain_check.py#TRAILER` names, which the orchestrator writes
    # under `direct`.
    assert NO_WORK_ITEM_TRAILER in flattened(read(*QUESTION))


def test_the_skill_cites_the_policy_on_a_standing_waiver():
    """The cheap way to stop the interruptions is to switch the gate off for a
    session, and it is the one way that costs the gate its reason to exist.
    The reasoning is the policy's since #1148, and the skill cites it; the
    rule's sentences are the proofer's to read."""
    skill = flattened(read(*ORCH))
    # The citation `docs/running/the-review-and-parity-arms.md` *There is no standing
    # waiver*, which the orchestrator resolves to the reasoning.
    assert cites(
        "docs/running/the-review-and-parity-arms.md", "There is no standing waiver"
    ) in (skill)


def test_the_skill_names_where_a_late_finding_goes():
    """Once the batch is answered the session runs to the pull request, and
    what surfaces after it is written down rather than raised. The skill
    names the three places it goes; the rule's sentences are the proofer's
    to read. The paragraph is in the orchestrator's half since #1312, and it
    sends a leftover finding to the home the policy root gives it."""
    skill = flattened(read(*ORCH))
    # The file a person's decision goes to, the paragraph of the policy root
    # that gives a leftover finding its home, and the closing memo's
    # `## Not done` section, which the orchestrator resolves to write a late
    # finding down.
    for destination in (
        "questions.md",
        "`docs/running/the-run.md` *The run* on a leftover finding",
        "Not done",
    ):
        assert destination in skill, (
            f"the skill lost `{destination}` as somewhere a late finding goes"
        )


KEYS = "## Orchestrator: the two language keys"


def test_the_batch_asks_for_the_language_rows_and_names_where_a_default_is_recorded():
    """#1453. A repository whose `config.json` lacks either language key is
    asked for both in the batch before the first edit, with the recent pull
    request titles beside the question, and a start with nobody to ask
    writes them as a default that `routing.md` records. The case reads the
    language keys' section of the routing question's file, where the
    paragraph stands since #1477, for the two rows, the command whose titles
    stand beside the question, and the record of the default; the rule's
    sentences are the proofer's to read."""
    keys = flattened(section(read(*QUESTION), KEYS))
    # The two keys of `config.json` the batch asks for, which
    # `lib/config.py#declared_value` reads.
    for row in ("Commit and pull request language", "Record language"):
        assert f"`{row}`" in keys, f"the batch does not ask for `{row}`"
    # The command whose titles the orchestrator shows beside the question.
    assert "gh pr list --state all --limit 10" in keys, (
        "the batch shows no history beside the language question"
    )
    # The record of a default taken with nobody to ask, which `pr.md` quotes.
    assert "`routing.md` *Why this way*" in keys, (
        "a start with nobody to ask names no record of the default it took"
    )


def test_the_orchestration_offers_the_vocabulary_the_parser_accepts():
    """Words the orchestrator writes into `routing.md` that the reader
    rejects produce a declaration that reads as none, which is what a branch
    that never declared looks like. The table of what the answer writes is
    where the orchestrator reads the words, and `AXES` takes them from the
    reader's own constants; the template ships two of them answered and the
    rest as placeholders, and the template cases above parse it."""
    orch = read(*ORCH)
    for answer in AXES:
        # Each answer the orchestrator copies into `routing.md`.
        assert f"`{answer}`" in orch, f"the orchestration lost `{answer}`"


AFTER_THE_BATCH = (
    "**After the batch, no question for the person holds an `agentic` run.**"
)


def test_no_question_holds_an_agentic_run_after_the_batch():
    """S13 of #1905: *Under agentic* states, in one paragraph, that after the
    batch no question for the person holds the run. The orchestrator answers
    by the row's default or its own judgment, writes the answer as the one
    row of `frame/questions.md` and no row of *Judgments of the run* (#2065),
    names each answer in its report, and lets what only a person can give
    stop the one work item it belongs to. Read in the file where the
    orchestrator reads it, and in the plan template that names no such row.
    Whether the
    sentences give the grounds of the issue is the proofer's to read."""
    paragraph = agentic_paragraph(AFTER_THE_BATCH)
    for part in (
        # The rule the paragraph stands on, the row the run writes, and the
        # table that holds no second row for the answer.
        "`docs/running/the-run.md` *The run*",
        "**After the batch asked before the first edit**",
        "`frame/questions.md`",
        "`frame/plan.md` *Judgments of the run*",
        "`agentic pr-body`",
        # The report that names each answer and how to reverse it.
        "report",
        "reverse",
        # What stops one work item and lets the others go on.
        "the one work item it belongs to",
        "other work items",
        "`skills/code-review/gate-to-pull-request.md`",
        "`skills/verify/orchestration.md`",
        # What refuses the call.
        "`hooks/ask-under-automation.py`",
    ):
        assert part in paragraph, f"the paragraph lost `{part}`"
    template = flattened(read("templates", "records", "sdd-plan.md"))
    assert AFTER_THE_BATCH.rstrip(".*") not in template, (
        "the plan template still names a row of the plan's table for an answer "
        "given after the batch"
    )


def test_a_route_that_ends_at_a_person_is_taken_on_its_default_under_agentic():
    """S14 of #1905: `skills/code-review/orchestration.md` states once that a
    route of that file which ends at a person, or at a row of
    `frame/questions.md` a person answers, is taken on the row's default
    under `agentic`, and cites *Under agentic* for the rest. The statement
    stands above the file's first `##` section, so a reader of one route
    meets it. The routes read without contradiction beside it, which is the
    proofer's to read."""
    text = flattened(
        opening(
            read("skills", "code-review", "orchestration.md"),
            "# code-review, the orchestrator's half",
        )
    )
    lead = "**Under `agentic`, a route of this file that ends at a person"
    assert text.count(lead) == 1, "the file does not state the default once"
    paragraph = text[text.index(lead) :]
    for part in (
        "`frame/questions.md`",
        "default",
        "`skills/implement/agentic-route.md` *Under agentic*",
    ):
        assert part in paragraph, f"the statement lost `{part}`"
