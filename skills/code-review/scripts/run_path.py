#!/usr/bin/env python3
"""agentic path: the path a work item's run has taken, drawn from its records.

  agentic path [--mermaid] [<item>]

`<item>` is a work item's directory. Without it the command draws the one
work item whose `routing.md` names the branch checked out where it runs. It
writes nothing: no record, no file of the work item and no state of git. A
person who follows a run types it again for a fresh drawing, in place of
asking the session how far the run has got, which questions came up, what
was chosen and what each step did.

**The flowchart.** One node for each step the records name: `routing`,
`frame`, `phase <N>` for each number the plan's `## Phases` table or a file
`trail/phases/phase-<N>.md` gives, `round <N>` for each round record, `fix
<N>` for a round that holds a finding, `gate <n>` for the `n`th run block of
`trail/gate.md`, and `inspection <n>` for the `n`th verdict block of
`inspection.md`, with the steps the history places among them (below). A
node holds the step's label and nothing copied from its record's content:
its number of the drawing where it has one, then its keywords. A run of the
gate and an inspection carry their own number and no number of the
drawing, and a step of either kind with no record, or whose record was
refused, takes the number after the last block of its file. Every other
step is numbered from 1 in the drawing's order, so each step the body's
section holds carries the number this command gives it.
After `routing` and `frame`, each step whose record names a commit stands
at it: a phase at its `Status` cell's, a round at its `target:` line's, a
fix at the latest its closes' `fixed` verdicts name, a run of the gate at
its `run:` line's and an inspection at its `target:` line's. A step stands
after each step whose commit its own commit's history holds, a fix after its
round too, and otherwise in this order: the phases, each round followed by
its fix, the runs of the gate, the inspections. A step whose record names no
commit stays right after the step before it in that order, and a step with
no record, one to come, stands after every step that has one. A decision is
a node of its
own: `findings?` after each round that was read, answered `yes` or `no`, and
`cleared?` after each inspection, with the answer the records give on the
edge it leaves, and only that edge is drawn. A `regression:`, `reopens:` or
`recurs:` line is one edge back from its round to the round it names,
labelled as the line spells it.

**Where the history places a row.** Each row of `frame/questions.md` is a
step `question` with its `#` cell, which asks in its own node, and the edge
that leaves it carries no label; each row of `frame/plan.md` *Judgments of the run*
is a step `judgment`; and each commit after the first that changed the work
item's `frame/design.md` or `frame/grounding.md` is a step `frame changed`. Each stands at the
commit that dates it (`lib/record_history.py`): a question at the earliest
commit of HEAD's history whose `frame/questions.md` holds its row with a
`Status` cell other than `open`, or where its cell reads `open`, holds its
row; a judgment at the earliest whose plan holds its `Judgment` cell as it
reads; a change at its own commit. It is placed right after the last step
of the list whose commit that commit's history holds, and after `frame`
where none does. A round, a run of the gate and an inspection read the tree
at their own commit, so a row that commit first holds stands before them,
and a phase and a fix closed at theirs, so it stands after them. Steps
placed together stand in the order of their commits, and within one commit
a question before a judgment and a judgment before a change, each kind in
its table's order. A row no commit holds as it reads stands where a commit
made now would: after the last step that names a commit, after each row a
commit dates there. Where git does not read the work item, or HEAD's history
does not hold a commit that the record of a step names, as in a tree that
holds the work item's squash and not its branch, the history orders and
places nothing: the steps stand in the order of their kinds above, no
`frame changed` step is drawn, the questions and the judgments stand after
the list, and one line on stderr, `HISTORY_NOT_READ`, says so.
The questions' table and its rows are read by `lib/questions.py`, the
reader `agentic pr-body` reads the file's table lines through, in the file
on disk and in the file as each commit holds it. A file that holds no table
line, as that module reads one, holds no question, as a frame that leaves
none open is written.

A step whose record its reader refuses is drawn with the keyword `not
read`, and one line on stderr opening `agentic path:` names the record and
the reader's sentence. **The marked step**, whose label ends with
the keyword `now`, is the first step of that order with no record read: the
next phase, the fix of a round with a finding left open, the round after the
last round, a run of the gate, or the inspection. Where `inspection.md`
holds no verdict block the command reads, its newest reads `withheld`, or
its newest reads `cleared` and has lapsed (below), two arms of
`chain_check.py` say what is owed next. Each is asked against the base
`lib/merged_base.py` gives, the second parent of the newest merge on HEAD's
first-parent line, where the base stood when it was merged in, so a clean
merge of a base that moved after the records were written reads none of the
base's commits as the branch's. Where that gives none, the records arm takes
the base the newest round record's `target:` line naming one gives, and the
broad gate arm that base or, where no round record names one, the base the
newest run block's `run:` line names. Its records arm, asked
once each finding of the last round is closed, draws the round after the
last round where it owes a verifying round; where it cannot be asked, no
base is named, git does not read the records, git does not start or does not
finish while the base is read, or the base does not resolve,
a close that reads `fixed` or `rejected` draws the round and a line on
stderr says so. Its broad gate arm, asked where `trail/gate.md` holds a run
block, draws a run of the gate
numbered after the last run block where it says the newest run is behind
HEAD; where it cannot be asked, it draws no step and nothing is written.
Where `agentory/config.json` names a check in `Test runner`
(`lib/broad_gate_check.py`), no run of the gate is to come, and a run block
that stands is drawn as it is without the key: the check the key names runs
beside the pull request, and no record of it is written. A key that will not
read is named on stderr, and the drawing is the one with no key.
A run of the gate is also to come where `trail/gate.md` holds no run block,
and an inspection where `inspection.md` holds no verdict block, its newest
reads `withheld`, or its newest reads `cleared` and has lapsed, numbered after
the last verdict block. A newest verdict reading `cleared` has lapsed where
`chain_check.py`'s reading of the commits after an inspected commit, the one
its inspection arm asks, of the commit the block's `target:` line names, in a
checkout of the branch the `Branch` row of the work item's `routing.md` names,
finds
a commit after it that touches a path outside `trail/gate.md` and
`inspection.md`, or a merge after it that changed such a path in its
resolution or cannot be read. It is asked against the base
`lib/merged_base.py` gives, the second parent of the newest merge on HEAD's
first-parent line, where the base stood when it was merged in, so a clean
merge of a base that moved after the verdict lapses nothing; where that gives
none, against the base the block's `target:` line names. The block's own
decision keeps its answer, `yes`. Where whether it has lapsed cannot be read,
git does not read the work item, the checkout is of another branch than the
one `routing.md` names (the release branch after the work item merged, a
detached HEAD, or no `Branch` row read, among them), the base does not resolve,
git does not start or does not finish, the reading raises, or the commit the
block names is unseen or off HEAD's history, no step to come is drawn and one line on stderr opening `agentic path:` says so
and why. The steps to come stand in that order, the round, the gate, the
inspection. Where the history orders the steps, they stand
after every step that has a record. Where it orders nothing (above), every
step stands in the order of its kind: a round to come after the last round
and its fix, before every run of the gate and every inspection that has a
record, and a run of the gate to come after the last run block, before
every inspection that has one. Where the newest verdict reads `undecided`,
neither arm is asked, and where it reads `cleared` and has not lapsed, no step
to come is drawn. The plan's `## Phases` table is read
where the first cell of its header is `Phase`, with or without the `Stands
on` column.

**What each step holds.** In the list under the flowchart, each step holds
at most one line (#1873), taken from a short form the record's writer wrote
and never from text this command cut: the `routing` step each row of
`routing.md` but `Branch` as its axis, a colon and its answer, joined by
`; `; the `frame` step the text of `frame/design.md`'s first line after
`DESIGN_TITLE`, and nothing where that line has another shape, and `not
read` where the file is no UTF-8 text; a question its `Summary` cell, `: `
and the name of the option its `Status` cell names, in bold as the cell
spells it, or `open` where the question is open, and where the row lacks a
summary or names no option, the words `NO_SUMMARY` or `NO_OPTION` in their
place, which `agentic pr-body` refuses the row for
(`lib/questions.py#facts`); a judgment its `Judgment` cell; a `frame
changed` step, in place of the commit's subject, the line of each frame file
its commit changed as `lib/frame_parts.py` gives it, naming the level-2
headings under which it changed a line that is not blank, joined by `; `,
and `not read` with one line on stderr, `FRAME_NOT_READ`, where git does not
show them; a phase its row's `Delivers` cell, then `; ` and
`NO_PHASE_RECORD` where no phase record stands; a round, for each
`severity:` value, in the order of the first finding that carries it, the
count of its findings and the value as written, joined by `, `, or `no
finding`; a fix, for each word of a close's `verdict:` line, in the order of
the first finding that carries it, the word and the numbers of the findings
that carry it, joined by `, `, each `deferred` number followed by its home,
the groups joined by `; `, a finding with no close under `open`; the gate
nothing; an inspection the text after `reason:` of a `withheld` verdict, or
after `question:` of an `undecided` one, and nothing for `cleared`. **The
command composes no commit's id, and copies no line in which a record names
a step's commits**: no keyword, no edge's label and no line is a commit the
command put there, and no step copies a phase's `Status` cell, a round's
`target:` line, the commit of a `fixed` verdict or a close's `answer:`
line, where a fix pass names the commits of its fix. A line it copies is
prose whose form asks for no commit, and a commit its writer put into such
a line is copied with the line.

The default form is text, each step's label on a line of its own, then its
decision and its edges back, because a terminal shows Mermaid as source.
`--mermaid` prints the same steps, labels, answers, back edges and marked
step as one fenced `mermaid` block, for whatever renders Markdown: a
question's `#` cell and each edge's label are written through
`lib/mermaid_label.py#escaped`, so a quote, a bracket, a pipe, a backtick, a
tag or a closing keyword in a record ends no label, no fence and no block.
**The block draws the steps in lanes** (#1872): `flowchart LR`, then one
`subgraph` block for each of the three lanes below that holds a node,
declared in this order, and none for a lane that holds no node, such as the
lane of the parties that build for a work item the session built with no
frame and no phase. The lane of the
person and the orchestrator holds `routing`, each `question` and each
`judgment`; the lane of the parties that build holds `frame`, each `frame
changed`, each `phase` and each `fix`; the lane of the parties that check
holds each `round` with its `findings?` decision, each run of the gate and
each `inspection` with its `cleared?` decision. An `end` node stands in the
lane of the decision it follows. A step's lane is its kind, which the label
gives exactly, so no record is read for it. Each node keeps the id, label
and number it has in the text form, and each edge, answer and edge back is
drawn after the lanes. A decision answered `yes` to `findings?` or `no` to
`cleared?` is in one `classDef` class, `refusal`, one answered `no` to
`findings?` or `yes` to `cleared?` in another, `pass`, and an inspection
answered `undecided` in neither; the marked step keeps its own, `now`. The
body's section (`section`) draws the same form. Every fixed character of
either form is ASCII.

**The list under the flowchart.** In either form, one list item for each
step, in the flow's order, opening with `- ` and the step's label as the
flow holds it, and under it the step's one line as a nested item; a step
that holds no line has its label alone, and a step whose record was refused
holds the one line `not read`. Where the history places nothing, the rows of
`frame/questions.md` follow, under `QUESTIONS_LINE`, each as its `#` cell and
under it the line of a question above, and the rows of `frame/plan.md`
*Judgments of the run*, under `JUDGMENTS_LINE`, each as its `Judgment` cell,
each kind in its table's order and tied to no step. A file or a section that
is not there, a table that holds no row, and a `frame/questions.md` that
holds no table line add no line; a table its reader refuses adds none
either, and one line on stderr names the file and the reader's sentence.

**What it does not draw.** A decision that stands only in prose: which party
a `regression:` was routed to, whether the orchestrator ended the rounds or
went on, a stop at a finding chain's third finding, a fold that changes no
line of `frame/design.md` or `frame/grounding.md`, and the grounds of a judgment, which stand in its
row's `Grounds` cell. A fold that changes `frame/plan.md` or
`frame/questions.md` alone is no `frame changed` step either.

Exit codes: 0 the drawing is on stdout, whatever it could not read; 2 the
arguments are unusable, `<item>` is no directory, or no work item or more
than one names the branch, with nothing on stdout. There is no exit 1.

Standard library only, and Python 3.9 syntax: `pr_body.py`'s loader and the
scripts beside this one run on whatever `python3` starts them.
"""

import argparse
import collections
import os
import re
import sys

if __name__ == "__main__":
    # Before the readers load below: a record in another language must not
    # meet a console's code page.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

try:
    CHAIN = sibling.load("skills/code-review/scripts/chain_check.py")
    ROUTING = sibling.load("lib/routing.py")
    TABLES = sibling.load("lib/tables.py")
    GITCMD = sibling.load("lib/gitcmd.py")
    MERGED_BASE = sibling.load("lib/merged_base.py")
    LABEL = sibling.load("lib/mermaid_label.py")
    HISTORY = sibling.load("lib/record_history.py")
    PARTS = sibling.load("lib/frame_parts.py")
    QUESTIONS_READER = sibling.load("lib/questions.py")
except (OSError, SyntaxError, ImportError, ValueError) as _exc:
    if __name__ != "__main__":
        raise
    print(
        f"agentic path: a reader of the records would not load ({_exc})",
        file=sys.stderr,
    )
    raise SystemExit(2) from None
FIELDS = CHAIN.FIELDS
OPTIN = ROUTING.optin
READER = CHAIN.SHARED_READER

PREFIX = "agentic path:"
PLAN_PHASES = "## Phases"
PLAN_PHASES_HEADER = ("Phase", "Stands on", "Delivers", "Verified by", "Status")
PHASE_CELL = "Phase"
STATUS_CELL = "Status"
DELIVERS_CELL = "Delivers"
COMMIT_CELL = re.compile(r"[0-9a-f]{7,40}")
BASE_OF = re.compile(r" against (\S+)$")
DESIGN_TITLE = "# Design: "
BRANCH_ROW = "Branch"
PLAN_JUDGMENTS = "## Judgments of the run"
PLAN_JUDGMENTS_HEADER = ("Date", "Judgment", "Grounds", "Judged against")
# The one word of a question's `Status` cell the command reads: the
# spelling `templates/records/sdd-questions.md` gives a question not yet
# answered, which a question's line then ends with.
OPEN = "open"
QUESTION = "question"
JUDGMENT = "judgment"
FRAME_CHANGED = "frame changed"
# The fixed lines above the questions and the judgments the list closes
# with where the history places none of them in the flow.
QUESTIONS_LINE = (
    f"The questions of `{OPTIN.QUESTIONS}`, in its order, at no step of the path:"
)
JUDGMENTS_LINE = (
    f"The judgments of the run of `{OPTIN.PLAN}`, in its order, at no step of the path:"
)
NO_PHASE_RECORD = "no phase record stands"
# What a question's line holds where its row lacks a summary, and where its
# `Status` is not `open` and names no option; `agentic pr-body` refuses
# such a row.
NO_SUMMARY = "no summary"
NO_OPTION = "no option named"
NO_FINDING = "no finding"
GATE = "gate"
INSPECTION = "inspection"
NOT_READ = "not read"
YES = "yes"
CLEARED_QUESTION = "cleared?"
FINDINGS_QUESTION = "findings?"
# The lanes of the Mermaid form, in the order they are declared, each as its
# `subgraph` id and its title, and the lane each kind of step stands in: the
# first word of its label gives the kind.
PERSON_LANE = "lane_person"
BUILD_LANE = "lane_build"
CHECK_LANE = "lane_check"
LANES = (
    (PERSON_LANE, "The person and the orchestrator"),
    (BUILD_LANE, "The parties that build"),
    (CHECK_LANE, "The parties that check"),
)
LANE_OF = {
    "routing": PERSON_LANE,
    QUESTION: PERSON_LANE,
    JUDGMENT: PERSON_LANE,
    "frame": BUILD_LANE,
    "phase": BUILD_LANE,
    "phases": BUILD_LANE,
    "fix": BUILD_LANE,
    "round": CHECK_LANE,
    GATE: CHECK_LANE,
    INSPECTION: CHECK_LANE,
}
# The answers of a decision that refuse, a round with findings and an
# inspection that withheld, and those that pass, a round with none and an
# inspection that cleared. An inspection answered `undecided` waits on a
# person and is in neither class.
REFUSALS = {(FINDINGS_QUESTION, YES), (CLEARED_QUESTION, "no")}
PASSES = {(FINDINGS_QUESTION, "no"), (CLEARED_QUESTION, YES)}
REFUSED_CLASS = "refusal"
PASSED_CLASS = "pass"
REFUSED_STYLE = "fill:#fdd,stroke:#a33"
PASSED_STYLE = "fill:#dfd,stroke:#383"
NOW = "now"
END = "end"
NUMBER = re.compile(r"[1-9][0-9]*")
NO_BRANCH_ITEM = (
    "{count} work items name the branch checked out here, and the command "
    "draws one: {names}. Name the one as an argument"
)
NO_ITEM_FOR_BRANCH = (
    "no work item's `routing.md` names the branch checked out here. Name a "
    "work item's directory as an argument"
)
NOT_A_DIRECTORY = "`{item}` is no directory"
CHAIN_NOT_ASKED = (
    "the chain check was not asked whether a verifying round is owed ({why}), "
    "so a close that reads `fixed` or `rejected` draws the next round"
)
LAPSE_NOT_READ = (
    "whether the inspection has lapsed was not read ({why}), so no step to come "
    "is drawn and the drawing ends as the verdict reads"
)
HISTORY_NOT_READ = (
    "the history was not read for where the questions, the judgments and the "
    "changes of `frame/design.md` and `frame/grounding.md` stand ({why}), so no `frame changed` step "
    "is drawn and the questions and the judgments stand after the list"
)
FRAME_NOT_READ = "the change of the frame at {commit} is not read: {why}"
OUTSIDE = "outside a git checkout"
UNDER_GIT_DIRECTORY = "the records are kept under the git directory"
UNHELD = "HEAD's history does not hold the commit that {what} of {step} names"

# One step: its keyword label, whether its record stands and says it ended,
# whether its record's reader read it, the lines copied from its record,
# which the list under the flowchart holds as its one line, the decision
# `(question, answer)` that follows it, and its edges back as `(label, round
# number)`. A question's decision is `(None, None)`: the step itself asks, and
# its summary and chosen option stand in the list. `cell` is the copied text
# the keyword holds after the label, a question's `#` cell, or None.
# `round_number` names a round, and `target` the commit the step's record
# names for it: the one a round's `target:` line reviewed, a phase's `Status`
# cell, a run block's `run:` line or an inspection's `target:` line, which
# the edges back and the history's order and places read; `base` is the base
# a round's `target:` line or a run block's `run:` line names, or None;
# `owed` is true of a fix whose closes hold a `fixed` or a `rejected`, which
# the chain check may owe a verifying round; `fixed` is, for a fix, the
# commits its closes' `fixed` verdicts name, and None for every other step.
# `kind` is `GATE` for a run of the gate and `INSPECTION` for an
# inspection, which carry their own number in their label and no number of
# the drawing, and None for every other step. `record` is the path, from the
# work item's directory, of the record the step's lines are copied from,
# which `agentic pr-body` names where it refuses a line of the list.
Step = collections.namedtuple(
    "Step",
    "label ended read content decision backs round_number target base owed cell "
    "fixed kind record",
)
# What `flow` reads of a work item: its numbered steps, the rows of its
# questions and the judgments of its run that the history placed at no step,
# and the notes for stderr.
Flow = collections.namedtuple("Flow", "steps questions judgments notes")


def _step(
    label,
    ended,
    read=True,
    content=(),
    decision=None,
    backs=(),
    round_number=None,
    target=None,
    base=None,
    owed=False,
    cell=None,
    fixed=None,
    kind=None,
    record=None,
):
    return Step(
        label,
        ended,
        read,
        list(content),
        decision,
        list(backs),
        round_number,
        target,
        base,
        owed,
        cell,
        fixed,
        kind,
        record,
    )


def _text_of(path):
    """The UTF-8 text of the file at PATH, or None where there is none; the
    sentence of `OSError` or `UnicodeDecodeError` where it cannot be read."""
    if not os.path.isfile(path):
        return None, None
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read(), None
    except (OSError, UnicodeDecodeError) as exc:
        return None, f"cannot be read as UTF-8 text ({exc})"


def _said(why):
    """WHY on one line."""
    return " ".join(str(why).split())


def _section_table(text, heading, header, absent=False):
    """`(rows, why)` for the table with HEADER under the one HEADING section
    of TEXT: `lib/tables.py#gfm_table`'s rows, and WHY the sentence naming
    what stopped the read, or None. A text with two such sections is read as
    holding no table, and so is one with none, which WHY names unless ABSENT
    is true: a section allowed to be absent gives no rows and no WHY."""
    lines = READER.readable(text)
    starts = READER.sections(lines, heading)
    if not starts and absent:
        return [], None
    if len(starts) != 1:
        return [], f"holds {'no' if not starts else 'two'} `{heading}` section"
    end = CHAIN.section_end(lines, starts[0])
    raw = CHAIN.BLOCKS.gfm_lines(text)
    rows, refusals = TABLES.gfm_table("\n".join(raw[starts[0] + 1 : end]), header)
    return rows, (refusals[0] if refusals else None)


def _phase_header(text):
    """The header row of the plan's `## Phases` table: the first row of the
    section whose first cell is `Phase` and that holds a `Status` cell, as its
    cells, with or without the `Stands on` column plans of earlier releases
    lack; `PLAN_PHASES_HEADER` where the section holds none, so the table is
    refused in that header's name."""
    lines = READER.readable(text)
    starts = READER.sections(lines, PLAN_PHASES)
    if len(starts) == 1:
        raw = CHAIN.BLOCKS.gfm_lines(text)
        for line in raw[starts[0] + 1 : CHAIN.section_end(lines, starts[0])]:
            cells = TABLES.table_cells(line)
            if cells and cells[0] == PHASE_CELL and STATUS_CELL in cells:
                return cells
    return PLAN_PHASES_HEADER


def _routing(item, notes):
    """`(step, review answer)`: the `routing` step with the one line that
    joins each row of `routing.md` but `Branch`, and its `Review` row's
    answer, or None."""
    rel = "routing.md"
    text, why = _text_of(os.path.join(item, rel))
    if text is None and why is None:
        return None, None
    if text is None or ROUTING.parse(text) is None:
        notes.append(f"{rel}: {why or 'is no declaration its reader reads'}")
        return _step("routing", True, read=False, record=rel), None
    rows = ROUTING.table_rows(text)[1:]
    said = "; ".join(
        f"{label}: {value}" for label, value in rows if label != BRANCH_ROW
    )
    step = _step("routing", True, content=[said] if said else [], record=rel)
    return step, ROUTING.parse(text)["review"]


def _frame(item, notes):
    """The `frame` step, holding the text of `frame/design.md`'s first line
    after `DESIGN_TITLE`, or None where the work item holds no design."""
    text, why = _text_of(os.path.join(item, OPTIN.DESIGN))
    if text is None and why is None:
        return None
    if text is None:
        notes.append(f"{OPTIN.DESIGN}: {why}")
        return _step("frame", True, read=False, record=OPTIN.DESIGN)
    first = text.split("\n", 1)[0].rstrip("\r")
    title = first[len(DESIGN_TITLE) :].strip() if first.startswith(DESIGN_TITLE) else ""
    return _step("frame", True, content=[title] if title else [], record=OPTIN.DESIGN)


def _plan(item, notes):
    """`(phases, judgments)` from `frame/plan.md`: phases as `{number:
    (status, delivers)}`, empty where the plan holds no `## Phases` section,
    as a second-rung work item's plan holds none, or where the file is not
    there, and None where the file or the section's table was not read or the
    section stands twice; and judgments as `[judgment]`, empty where the plan holds
    no such section or the table was not read."""
    rel = OPTIN.PLAN
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return ({}, []) if why is None else (None, [])
    phases, judgments = {}, []
    header = _phase_header(text)
    rows, why = _section_table(text, PLAN_PHASES, header, absent=True)
    if why:
        notes.append(f"{rel}: {why}")
        phases = None
    else:
        at = header.index(STATUS_CELL)
        delivers = header.index(DELIVERS_CELL) if DELIVERS_CELL in header else None
        for _line, cells in rows:
            if NUMBER.fullmatch(cells[0]):
                said = cells[delivers] if delivers is not None else ""
                phases[int(cells[0])] = (cells[at], said)
    judgments, why = _judgment_cells(text)
    if why:
        notes.append(f"{rel}: {why}")
    return phases, judgments


def _judgment_cells(text):
    """`(judgments, why)`: the `Judgment` cell of each row of the plan
    TEXT's *Judgments of the run*, empty where it holds no such section,
    and WHY the sentence naming a table its reader refuses, or None."""
    rows, why = _section_table(text, PLAN_JUDGMENTS, PLAN_JUDGMENTS_HEADER, absent=True)
    return ([], why) if why else ([cells[1] for _line, cells in rows], None)


def _questions(item, notes):
    """`[Fact]` for each row of `frame/questions.md`, in its order, as
    `lib/questions.py#facts` reads them: empty where the file is not there,
    holds no table line or its table holds no row, and where that reader
    refuses the table, which NOTES then names."""
    rel = OPTIN.QUESTIONS
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return []
    found, why = QUESTIONS_READER.facts(text)
    if why:
        notes.append(f"{rel}: {_said(why)}")
    return found


def _question_line(fact):
    """The one line of a question, FACT's: its summary, `: ` and its option's
    name in bold, or `open`; `NO_SUMMARY` where it has no summary and
    `NO_OPTION` where its `Status` is not `open` and names no option."""
    if fact.option is not None:
        said = f"**{fact.option}**"
    elif fact.status.strip() == OPEN:
        said = OPEN
    else:
        said = NO_OPTION
    return f"{fact.summary or NO_SUMMARY}: {said}"


def _phases(item, phases, notes):
    """The `phase <N>` steps for the numbers the plan's rows and the files of
    `trail/phases/` give, lowest first, plus one `phases` step that was not
    read where the plan's table was refused or its section stands twice, and
    none where the plan holds no such section."""
    found = set(phases or ())
    directory = os.path.join(item, *OPTIN.PHASES.split("/"))
    try:
        names = os.listdir(directory)
    except OSError:
        names = []
    for name in names:
        number = re.fullmatch(r"phase-([1-9][0-9]*)\.md", name)
        if number and os.path.isfile(os.path.join(directory, name)):
            found.add(int(number.group(1)))
    steps = []
    for number in sorted(found):
        stands = os.path.isfile(os.path.join(directory, f"phase-{number}.md"))
        status, delivers = (phases or {}).get(number, (None, ""))
        said = [delivers] if delivers else []
        if not stands:
            said.append(NO_PHASE_RECORD)
        content = ["; ".join(said)] if said else []
        commit = status if status and COMMIT_CELL.fullmatch(status) else None
        steps.append(
            _step(
                f"phase {number}",
                stands,
                content=content,
                target=commit,
                record=OPTIN.PLAN,
            )
        )
    if phases is None:
        steps.append(_step("phases", True, read=False, record=OPTIN.PLAN))
    return steps


def _round(path, notes):
    """`(round step, fix step or None)` for the round record at PATH."""
    number = ROUTING.round_number(path)
    rel = f"{OPTIN.ROUNDS}/{os.path.basename(path)}"
    text, why = _text_of(path)
    parsed = CHAIN.round_read(text, rel) if text is not None else None
    if text is None or parsed.errors:
        said = why or "; ".join(
            f"line {line}: {_said(sentence)}" for _rel, line, sentence in parsed.errors
        )
        notes.append(f"{rel}: {said}")
        step = _step(
            f"round {number}", False, read=False, round_number=number, record=rel
        )
        return step, None
    target = parsed.round.fields[FIELDS.TARGET]
    counts, backs = {}, []
    for k in range(len(parsed.findings)):
        blocks = parsed.inside[k]
        block = next(b for b in blocks if b.kind is FIELDS.FINDING_BLOCK)
        severity = block.fields[FIELDS.SEVERITY].value
        counts[severity] = counts.get(severity, 0) + 1
        for key in (FIELDS.REGRESSION, FIELDS.REOPENS, FIELDS.RECURS):
            said = block.fields.get(key)
            if said is not None:
                backs.append((f"{key} {said.value}", CHAIN.reference(said.match)[0]))
    content = [", ".join(f"{n} {word}" for word, n in counts.items()) or NO_FINDING]
    decision = ("findings?", "yes" if parsed.findings else "no")
    step = _step(
        f"round {number}",
        True,
        content=content,
        decision=decision,
        backs=backs,
        round_number=number,
        target=target.match["commit"],
        base=(BASE_OF.search(target.value) or [None, None])[1],
        record=rel,
    )
    if not parsed.findings:
        return step, None
    ended = all(f.verdict[0] != CHAIN.OPEN for f in parsed.findings)
    owed = any(f.verdict[0] in (CHAIN.FIXED, CHAIN.REJECTED) for f in parsed.findings)
    fixed = tuple(
        held
        for word, held in (f.verdict for f in parsed.findings)
        if word == CHAIN.FIXED and held
    )
    fix = _step(
        f"fix {number}",
        ended,
        content=[_closes(parsed.findings)],
        owed=owed,
        fixed=fixed,
        record=rel,
    )
    return step, fix


def _closes(findings):
    """The fix's line for FINDINGS: for each word of a close's `verdict:`
    line, in the order of the first finding that carries it, the word and the
    numbers of the findings that carry it joined by `, `, each `deferred`
    number followed by its home, the groups joined by `; `. A finding with no
    close is under `open`. A `fixed` close's commit and its `answer:` line,
    where a fix pass names the commits of its fix, are left out."""
    groups = {}
    for finding in findings:
        word, held = finding.verdict
        said = (
            f"{finding.number} {held}"
            if word == CHAIN.DEFERRED and held
            else finding.number
        )
        groups.setdefault(word, []).append(str(said))
    return "; ".join(f"{word} {', '.join(each)}" for word, each in groups.items())


def _rounds(item, notes):
    """`[(round step, fix step or None)]` for each round record, lowest first."""
    if ROUTING.rounds_unreadable(item):
        notes.append(f"{OPTIN.ROUNDS}: the directory cannot be listed")
    return [_round(path, notes) for path in ROUTING.rounds(item)]


def _closing(kind, number, ended, **fields):
    """A step of KIND, `GATE` or `INSPECTION`, labelled with its keyword
    and NUMBER, its own number, and with no number of the drawing."""
    record = OPTIN.GATE if kind == GATE else OPTIN.INSPECTION
    return _step(f"{kind} {number}", ended, kind=kind, record=record, **fields)


def _declared_check(item, notes):
    """The check `Test runner` names in the root ITEM stands in, the
    work item's directory two levels under the root, None where it declares
    nothing or will not read, which NOTES then names, so the drawing is the
    one with no key."""
    home = os.path.dirname(os.path.dirname(os.path.abspath(item)))
    check, refusal = CHAIN.BROAD_CHECK.declared(home)
    if refusal is not None:
        prefix = os.path.join(home, "config.json") + " "
        said = refusal[len(prefix) :] if refusal.startswith(prefix) else refusal
        notes.append(f"{OPTIN.HOME}/config.json: {_said(said)}")
    return check


def _gates(item, notes, owed=True):
    """The `gate <n>` steps, one for each run block of `trail/gate.md`, the
    `n`th block's at the commit its `run:` line names; one to come where the
    file holds none unless OWED is false, and one not read where its reader
    refuses it, each numbered after the last block the file holds."""
    rel = OPTIN.GATE
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return [_closing(GATE, 1, False, read=why is None)] if owed or why else []
    found = FIELDS.read(text, FIELDS.GATE)
    if found.refusals:
        line, sentence = found.refusals[0]
        notes.append(f"{rel}, line {line}: {_said(sentence)}")
        return [_closing(GATE, len(found.blocks) + 1, False, read=False)]
    runs = [block.fields[FIELDS.RUN].match for block in found.blocks]
    steps = [
        _closing(GATE, n, True, target=run["commit"], base=run["base"])
        for n, run in enumerate(runs, 1)
    ]
    return steps or ([_closing(GATE, 1, False)] if owed else [])


def _inspections(item, notes):
    """The `inspection <n>` steps, one for each verdict block of
    `inspection.md`, the `n`th block's at the commit its `target:` line
    names, and one to come where the file holds none or its last block
    withheld, or not read where its reader refuses it, numbered after the
    last block the file holds."""
    rel = OPTIN.INSPECTION
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return [_closing(INSPECTION, 1, False, read=why is None)]
    found = FIELDS.read(text, FIELDS.INSPECTION)
    if found.refusals:
        line, sentence = found.refusals[0]
        notes.append(f"{rel}, line {line}: {_said(sentence)}")
        return [_closing(INSPECTION, len(found.blocks) + 1, False, read=False)]
    steps = []
    for number, block in enumerate(found.blocks, 1):
        word = FIELDS.verdict_word(block)
        answer = {FIELDS.CLEARED: YES, FIELDS.WITHHELD: "no"}.get(word, word)
        # What follows `reason:` or `question:`, the one word and the key
        # `lib/fields.py`'s verdict shape puts before it.
        why = block.fields[FIELDS.INSPECTOR_VERDICT].value.split(": ", 1)[1:]
        steps.append(
            _closing(
                INSPECTION,
                number,
                True,
                content=why,
                decision=(CLEARED_QUESTION, answer),
                target=block.fields[FIELDS.TARGET].match["commit"],
                base=block.fields[FIELDS.TARGET].match["base"],
            )
        )
    last = found.blocks[-1] if found.blocks else None
    if last is None or FIELDS.verdict_word(last) == FIELDS.WITHHELD:
        steps.append(_closing(INSPECTION, len(found.blocks) + 1, False))
    return steps


def _checkout(item):
    """`(top, rel, why)`: the top of the checkout holding the work item ITEM,
    ITEM's path from it as git spells paths, and WHY git is not read there,
    or None."""
    here = os.path.realpath(item)
    try:
        common = OPTIN.git_common_dir(here)
        if common and GITCMD.inside(here, os.path.realpath(common)):
            return None, None, UNDER_GIT_DIRECTORY
        top = GITCMD.git(here, "rev-parse", "--show-toplevel")
        if top.returncode:
            return None, None, OUTSIDE
        top = os.path.realpath(top.stdout.strip())
        return top, GITCMD.git_path(os.path.relpath(here, top)), None
    except GITCMD.Failed as failed:
        return None, None, _said(failed.line)


def _named(step):
    """`[(commit, what)]`: each commit the record of STEP names for it, with
    the words that say where the record names it."""
    if step.fixed is not None:
        return [(commit, "a `fixed` verdict") for commit in step.fixed]
    if not step.target:
        return []
    if step.kind == GATE:
        return [(step.target, "the `run:` line")]
    if step.kind == INSPECTION or step.round_number:
        return [(step.target, "the `target:` line")]
    return [(step.target, "the `Status` cell")]


def _reads(step):
    """Whether STEP read the tree at the commit its record names: a round
    at its `target:` commit, a run of the gate at its `run:` commit and an
    inspection at its `target:` commit, each recorded after it."""
    if step.fixed is not None:
        return False
    return step.kind in (GATE, INSPECTION) or step.round_number is not None


def _to_come(step):
    """Whether STEP is a step to come: no record of it stands yet, so it
    names no commit and stands after each step that has one."""
    return not step.ended and step.read and step.fixed is None and not step.target


def _history(item, frame, steps):
    """`(top, paths, versions, changes, why)` from git in the checkout
    holding ITEM: PATHS, git's paths from TOP of the work item's
    `frame/questions.md`, `frame/plan.md` and `frame/design.md`; VERSIONS,
    the commits of HEAD's history that changed one of them, with the three
    at each (`lib/record_history.py#versions`); and CHANGES, `(commit,
    (lines, why))` for each commit after the first that changed
    `frame/design.md` or `frame/grounding.md`, with what `lib/frame_parts.py#changed` gives of it,
    none where FRAME is false. WHY says why the history
    orders no step and places nothing, or is None: git does not read the
    records, or HEAD's history does not hold a commit that the record of
    one of STEPS names (`_named`)."""
    top, rel, why = _checkout(item)
    if why:
        return None, [], [], [], why
    paths = [f"{rel}/{name}" for name in (OPTIN.QUESTIONS, OPTIN.PLAN, OPTIN.DESIGN)]
    named = [(commit, what, step) for step in steps for commit, what in _named(step)]
    try:
        missing = HISTORY.unheld(top, [commit for commit, _what, _step in named])
        if missing is not None:
            _commit, what, step = named[missing]
            return None, [], [], [], UNHELD.format(what=what, step=step.label)
        versions, why = HISTORY.versions(top, paths)
        changes = []
        if not why and frame:
            changes, why = HISTORY.changes(top, paths[2], f"{rel}/{OPTIN.GROUNDING}")
            changes = changes[1:]
    except GITCMD.Failed as failed:
        return None, [], [], [], _said(failed.line)
    if why:
        return None, [], [], [], why
    parts = PARTS.changed(top, rel, changes)
    return top, paths, versions, list(zip(changes, parts)), None


def _order(top, steps):
    """`(order, commits)`: the indexes of STEPS, given in #1805's order, in
    the order of the commits they name, and the commit each stands at, in
    that order, None for a step that names none. A fix stands at the latest
    of the commits its closes' `fixed` verdicts name, and after its round. A
    step that names no commit and has a record stays right after the step
    before it in #1805's order, as a fix with no `fixed` close stays after
    its round; the steps to come stand last, in #1805's order."""
    commits = []
    for step in steps:
        if step.fixed is not None:
            commits.append(HISTORY.latest(top, list(step.fixed)))
        else:
            commits.append(step.target or None)
    units, unit_of = [], {}
    for i, step in enumerate(steps):
        if _to_come(step):
            continue
        if commits[i] or not units:
            units.append([i])
        else:
            units[-1].append(i)
        unit_of[i] = len(units) - 1
    after = {}
    for u, unit in enumerate(units):
        head = unit[0]
        if steps[head].fixed is not None and head - 1 in unit_of:
            after[u] = [unit_of[head - 1]]
    heads = [commits[unit[0]] for unit in units]
    order = [i for u in HISTORY.ordered(top, heads, after) for i in units[u]]
    order += [i for i, step in enumerate(steps) if _to_come(step)]
    return order, [commits[i] for i in order]


def _placed(item, frame, questions, judgments, steps, notes):
    """`(order, questions, judgments)`. ORDER is STEPS, given in #1805's
    order, in the order of the commits they name (`_order`), with a step for
    each of QUESTIONS, each of JUDGMENTS and each change of
    `frame/design.md` or `frame/grounding.md` after the first right after the step of ORDER that
    anchors it, or before every step where none does. The anchor of a row's
    commit is the latest step whose commit that commit's history holds, a
    round, a run of the gate or an inspection whose own commit it is aside,
    since that step read the tree at it. The QUESTIONS and JUDGMENTS
    returned are the rows placed at no step: every one where the history
    orders nothing, with STEPS in #1805's order and NOTES saying why, else
    none."""
    top, paths, versions, changes, why = _history(item, frame is not None, steps)
    if why:
        if frame is not None or questions or judgments:
            notes.append(HISTORY_NOT_READ.format(why=why))
        return list(steps), questions, judgments
    order, targets = _order(top, steps)
    ordered = [steps[i] for i in order]
    rel_questions, rel_plan, _rel_design = paths
    dated = []
    for at, fact in enumerate(questions):

        def asked(text, number=fact.number, status=fact.status):
            rows, _why = QUESTIONS_READER.rows(text)
            return any(
                row[0] == number and (status == OPEN or row[2] != OPEN) for row in rows
            )

        step = _step(
            QUESTION,
            True,
            content=[_question_line(fact)],
            decision=(None, None),
            cell=fact.number,
            record=OPTIN.QUESTIONS,
        )
        dated.append((HISTORY.earliest(versions, rel_questions, asked), 0, at, step))
    for at, judgment in enumerate(judgments):

        def judged(text, judgment=judgment):
            return judgment in _judgment_cells(text)[0]

        step = _step(JUDGMENT, True, content=[judgment], record=OPTIN.PLAN)
        dated.append((HISTORY.earliest(versions, rel_plan, judged), 1, at, step))
    for at, (commit, (lines, why)) in enumerate(changes):
        if why:
            notes.append(FRAME_NOT_READ.format(commit=commit[:12], why=why))
        step = _step(
            FRAME_CHANGED,
            True,
            read=why is None,
            content=["; ".join(lines)] if lines else [],
            record=OPTIN.DESIGN,
        )
        dated.append((commit, 2, at, step))
    by_commit = {version.commit: at for at, version in enumerate(versions)}
    read = {k for k, step in enumerate(ordered) if _reads(step)}
    # A row no commit holds is placed as a commit made now would be: HEAD's
    # history holds every step's commit, so it follows the last of them.
    now = max((k for k, target in enumerate(targets) if target), default=None)
    placed = []
    for commit, kind, at, step in dated:
        if commit is None:
            key, follows = (len(versions), kind, at), now
        else:
            key = (by_commit.get(commit, len(versions)), kind, at)
            follows = HISTORY.follows(top, commit, targets, read)
        placed.append((key, follows, step))
    placed.sort(key=lambda each: each[0])
    out = [step for _key, follows, step in placed if follows is None]
    for k, step in enumerate(ordered):
        out.append(step)
        out += [row for _key, follows, row in placed if follows == k]
    return out, [], []


def _asked(item, base):
    """`(top, rel, base, why)`: the checkout holding ITEM as `_checkout`
    gives it, the base an arm of `chain_check.py` is asked with there, and
    WHY it cannot be asked, or None. The base is the one
    `lib/merged_base.py` gives, the second parent of the newest merge on
    HEAD's first-parent line, where the base stood when it was merged in, so
    a clean merge of a base that moved after the records were written does
    not read the base's commits as the branch's; where that gives none, BASE,
    the one a record names. It cannot be asked where git does not read the
    records, does not start or does not finish while the base is read, no
    base is named, or git does not resolve the base."""
    top, rel, why = _checkout(item)
    if not why:
        try:
            base = MERGED_BASE.second_parent(top) or base
        except GITCMD.Failed as failed:
            why = _said(failed.line)
    if not why and not base:
        why = "no round record's `target:` line names a base"
    if not why:
        try:
            found = GITCMD.git(
                top, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"
            )
        except GITCMD.Failed as failed:
            found, why = None, _said(failed.line)
        if found is not None and found.returncode:
            why = f"the base `{base}` does not resolve"
    return top, rel, base, why


def _round_owed(item, rounds, base, last_fix, notes):
    """Whether the next round is drawn after the last of ROUNDS, whose
    findings are each closed, a round with no finding among them; LAST_FIX is
    its fix step or None. The answer is that of `chain_check.py`'s records
    arm, asked with the base `_asked` gives, BASE where `lib/merged_base.py`
    gives none: true where it names the last record in the words of
    `VERIFYING_ROUND`. Where the arm cannot be asked (`_asked`), the closes'
    words answer: true where one reads `fixed` or `rejected`, and then NOTES
    says the chain check was not asked, else false."""
    top, rel, base, why = _asked(item, base)
    if not why:
        before, CHAIN.WORKTREE = CHAIN.WORKTREE, True
        try:
            problems = CHAIN.records(
                ROUTING, top, rel, f"{rel}/routing.md", base, [], []
            )
        except Exception as exc:  # the arm is asked and may be unable to answer
            problems, why = [], f"it raised {type(exc).__name__}"
        finally:
            CHAIN.WORKTREE = before
        if not why:
            return any(CHAIN.VERIFYING_ROUND in said for _p, _l, said in problems)
    fallback = last_fix is not None and last_fix.owed
    if fallback:
        notes.append(CHAIN_NOT_ASKED.format(why=why))
    return fallback


def _on_own_branch(item, top):
    """WHY the checkout at TOP is not the work item ITEM's own, or None: a
    lapse is a commit of the work item's branch, and a checkout of another
    branch, as the release branch after the work item merged, holds none that
    is the work item's. `routing.md`'s `Branch` row names no branch that is
    read, HEAD names no branch, git does not answer, or the branch checked out
    is another one."""
    text, _why = _text_of(os.path.join(item, "routing.md"))
    parsed = ROUTING.parse(text) if text is not None else None
    named = parsed["branch"] if parsed else None
    if not named:
        return f"no `{BRANCH_ROW}` row of `routing.md` is read"
    # The branch as `lib/routing.py#own_declarations` reads it for the hook:
    # the full ref with `refs/heads/` taken off. `--abbrev-ref` prints
    # `heads/<name>` where a tag shares the branch's name.
    try:
        ref = GITCMD.git(top, "rev-parse", "--symbolic-full-name", "HEAD")
    except GITCMD.Failed as failed:
        return _said(failed.line)
    full = ref.stdout.strip() if ref.returncode == 0 else ""
    here = (
        full[len(ROUTING.BRANCH_REF) :] if full.startswith(ROUTING.BRANCH_REF) else ""
    )
    if not here:
        return "HEAD names no branch"
    if here != named:
        return f"the branch checked out is `{here}`, not `{named}`, which `routing.md` names"
    return None


def _lapsed(item, newest):
    """`(lapsed, why)` for NEWEST, the inspection step of a newest verdict
    reading `cleared`: whether a commit or a merge after the commit its
    `target:` line names has lapsed it, as `chain_check.py`'s reading of the
    commits after an inspected commit says (`follows_inspection`), the one
    its inspection arm asks. The base it reads against is the one
    `lib/merged_base.py` gives, and where that gives none the base the
    `target:` line names, once git resolves it. WHY says what stopped the
    reading, or is None: git does not read the work item, the checkout is not
    of the branch `routing.md`'s `Branch` row names (`_on_own_branch`), the base does not
    resolve, git does not answer, the reading raises, the commit the
    verdict names is unseen or off HEAD's history, or a git command of the
    reading exits non-zero (`chain_check.py#FAILED`, whose sentence names git's
    line); the answer is not lapsed there."""
    top, rel, why = _checkout(item)
    if why:
        return False, why
    why = _on_own_branch(item, top)
    if why:
        return False, why
    try:
        base = MERGED_BASE.second_parent(top) or newest.base
        found = GITCMD.git(
            top, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"
        )
        if found.returncode:
            return False, f"the base `{base}` does not resolve"
        behind = CHAIN.follows_inspection(top, newest.target, base, rel)
    except GITCMD.Failed as failed:
        return False, _said(failed.line)
    except Exception as exc:  # the reading is asked and may be unable to answer
        return False, f"it raised {type(exc).__name__}"
    if behind is None:
        return False, None
    if behind[0] in CHAIN.LATER:
        return True, None
    return False, CHAIN.follows_reason(behind, "the inspection")


def _gate_owed(item, base):
    """Whether a run of the gate is drawn after the last run block of
    `trail/gate.md`. The answer is that of `chain_check.py`'s broad gate
    arm, asked with the base `_asked` gives, BASE where `lib/merged_base.py`
    gives none: true where it says the newest run is behind HEAD.
    Where the arm cannot be asked (`_asked`), false, and nothing is
    written."""
    top, rel, base, why = _asked(item, base)
    if why:
        return False
    before, CHAIN.WORKTREE = CHAIN.WORKTREE, True
    try:
        problems = CHAIN.broad_gate(top, rel, base)
    except Exception:  # the arm is asked and may be unable to answer
        return False
    finally:
        CHAIN.WORKTREE = before
    behind = f"{CHAIN.NEWEST_RUN} {CHAIN.BEHIND}:"
    return any(said.startswith(behind) for _p, _l, said in problems)


def flow(item, closing=True):
    """`Flow` for the work item at ITEM: the steps of its path in order,
    the first with no record read marked, each as `(number, step, now)`,
    NUMBER None for a run of the gate and an inspection, which carry their
    own number in their label, and the other steps numbered from 1, so each
    step the body's section holds carries the number this gives it, in the
    order of the commits they name with a question, a judgment and a change
    of the frame each at the step the history places it (`_placed`); the
    rows of `frame/questions.md` as `[Fact]`, `lib/questions.py#facts`' rows,
    and the `Judgment` cells of the plan's judgments of the run that the
    history placed at no step; and the sentences on what could not be read,
    each for a line on stderr. Where CLOSING is false, `trail/gate.md` and
    `inspection.md` are not read, and no arm of the chain check is asked: the
    body's section."""
    notes = []
    routing, review = _routing(item, notes)
    frame = _frame(item, notes)
    phases, judgments = _plan(item, notes)
    questions = _questions(item, notes)
    built = _phases(item, phases, notes)
    rounds = _rounds(item, notes)
    # The steps in #1805's order: the phases, each round with its fix, the
    # round to come, the runs of the gate and the inspections.
    steps = list(built)
    for round_step, fix in rounds:
        steps += [round_step] if fix is None else [round_step, fix]
    if not rounds and review == ROUTING.CHAIN and built and all(p.ended for p in built):
        steps.append(_step("round 1", False, round_number=1))
    if closing:
        declared = _declared_check(item, notes) is not None
        gates = _gates(item, notes, owed=not declared)
        inspections = _inspections(item, notes)
        # The last inspection is one to come or one not read where
        # `inspection.md` holds no verdict block read or its newest reads
        # `withheld`, and there what is owed next is asked. A newest verdict
        # that reads `cleared` has lapsed where a commit or a merge follows
        # it that `_lapsed` reads, and is asked the same way, with an
        # inspection to come after the steps owed. One that reads
        # `undecided` ends the rounds and the runs.
        newest = inspections[-1]
        if newest.ended and newest.decision == (CLEARED_QUESTION, YES):
            lapsed, why = _lapsed(item, newest)
            if why:
                notes.append(LAPSE_NOT_READ.format(why=why))
            if lapsed:
                inspections.append(_closing(INSPECTION, len(inspections) + 1, False))
        if not inspections[-1].ended:
            base = next((r.base for r, _f in reversed(rounds) if r.base), None)
            if rounds:
                last_round, last_fix = rounds[-1]
                closed = last_round.ended and (last_fix is None or last_fix.ended)
                if closed and _round_owed(item, rounds, base, last_fix, notes):
                    number = last_round.round_number + 1
                    steps.append(_step(f"round {number}", False, round_number=number))
            ran = [step for step in gates if step.ended]
            if ran and _gate_owed(item, base or ran[-1].base):
                gates.append(_closing(GATE, len(ran) + 1, False))
        steps += gates + inspections
    placed, questions, judgments = _placed(
        item, frame, questions, judgments, steps, notes
    )
    order = [s for s in (routing, frame) if s] + placed
    marked = next((i for i, s in enumerate(order) if not s.ended), None)
    numbered, count = [], 0
    for i, step in enumerate(order):
        if step.kind is None:
            count += 1
        numbered.append((count if step.kind is None else None, step, i == marked))
    return Flow(numbered, questions, judgments, notes)


def _name(step, now, written=str):
    """The node's keywords: its label, the copied text it holds as WRITTEN
    gives it, `not read` where its record was refused, and `now` where it is
    the marked step."""
    parts = [step.label]
    if step.cell is not None:
        parts.append(written(step.cell))
    if not step.read:
        parts.append(NOT_READ)
    if now:
        parts.append(NOW)
    return " ".join(parts)


def _label(number, step, now, written=str):
    """The step's label: its number of the drawing where it has one, then
    its keywords."""
    name = _name(step, now, written)
    return name if number is None else f"{number} {name}"


def _key(number, step):
    """The id of the step's node in the Mermaid form: its number of the
    drawing, or its label with no space, as `gate1`, where it has none."""
    return str(number) if number is not None else step.label.replace(" ", "")


def _edges_back(numbered):
    """`[(from number, to number, label)]`: each edge back a step holds, with
    the numbers the steps were given. A reference to a round the drawing
    holds no step for is left out."""
    by_round = {}
    for number, step, _now in numbered:
        if step.label.startswith("round ") and step.round_number is not None:
            by_round[step.round_number] = number
    edges = []
    for number, step, _now in numbered:
        for label, to in step.backs:
            if to in by_round:
                edges.append((number, by_round[to], label))
    return edges


def _text_form(numbered):
    """The lines of the text form: each step's label on a line of its own,
    its number right-aligned where it has one, then the decision of a round
    or an inspection and its answer and each edge back, an arrow of ASCII
    characters between one step and the next. No line of a record's content
    stands in it: the list under it holds each."""
    edges = _edges_back(numbered)
    out = []
    for position, (number, step, now) in enumerate(numbered):
        out.append(f"{'' if number is None else number:>3} {_name(step, now)}")
        if step.decision and step.decision[0] is not None:
            out.append(f"      {step.decision[0]} {step.decision[1]}")
        for source, to, label in edges:
            if source == number:
                out.append(f"      back to {to}: {label}")
        if position + 1 < len(numbered):
            out += ["      |", "      v"]
        elif step.decision:
            out += ["      |", "      v", f"    {END}"]
    return out


def _lane_of(step):
    """The lane STEP stands in: the one `LANE_OF` gives its kind, the first
    word of its label."""
    return LANE_OF[step.label.split(" ", 1)[0]]


def _mermaid_form(numbered):
    """The lines of the Mermaid form: one fenced `flowchart LR` block of
    the lanes that hold a node, each a `subgraph` holding the nodes of the
    steps of its kind, the decision after a step and the `end` a decision
    leads to in the lane of that step; then each edge and each edge back; then the classes of
    the decisions and of the marked step. Each step's node holds its label
    alone, a question's `#` cell written through
    `lib/mermaid_label.py#escaped`."""
    nodes = {lane: [] for lane, _title in LANES}
    edges, refused, passed = [], [], []
    marked = None
    for position, (number, step, now) in enumerate(numbered):
        key = _key(number, step)
        lane = nodes[_lane_of(step)]
        lane.append(f'        n{key}["{_label(number, step, now, LABEL.escaped)}"]')
        if now:
            marked = key
        after = (
            _key(*numbered[position + 1][:2]) if position + 1 < len(numbered) else None
        )
        target = f"n{after}" if after else f"e{key}"
        if step.decision:
            question, answer = step.decision
            if question is None:
                # A question asks in its own node, and its answer stands in
                # the list.
                edges.append(f"    n{key} --> {target}")
            else:
                lane.append(f'        d{key}{{"{question}"}}')
                edges.append(f"    n{key} --> d{key}")
                edges.append(f'    d{key} -->|"{answer}"| {target}')
                if (question, answer) in REFUSALS:
                    refused.append(f"d{key}")
                elif (question, answer) in PASSES:
                    passed.append(f"d{key}")
            if not after:
                lane.append(f'        e{key}(["{END}"])')
        elif after:
            edges.append(f"    n{key} --> n{after}")
    for source, to, label in _edges_back(numbered):
        edges.append(f'    n{source} -.->|"{LABEL.escaped(label)}"| n{to}')
    lanes = []
    for lane, title in LANES:
        if nodes[lane]:
            lanes += [f'    subgraph {lane}["{title}"]', *nodes[lane], "    end"]
    lines = ["```mermaid", "flowchart LR", *lanes, *edges]
    for name, style, held in (
        (REFUSED_CLASS, REFUSED_STYLE, refused),
        (PASSED_CLASS, PASSED_STYLE, passed),
    ):
        lines.append(f"    classDef {name} {style}")
        if held:
            lines.append(f"    class {','.join(held)} {name}")
    if marked:
        lines += ["    classDef now fill:#ffd,stroke:#333", f"    class n{marked} now"]
    return [*lines, "```"]


def _listed(numbered):
    """`[(line, record)]`: the list under the flowchart for the steps of
    NUMBERED, each an item opening with the step's label as the flow holds
    it, then its one line of content as a nested item, or `not read` alone
    where its record was refused. RECORD is the step's `record`, the path the
    text of its lines is copied from."""
    out = []
    for number, step, now in numbered:
        out.append((f"- {_label(number, step, now)}", step.record))
        for line in [NOT_READ] if not step.read else step.content:
            out.append((f"  - {line}", step.record))
    return out


def section(item):
    """`[(line, record)]` for the pull request body's section of the work
    item at ITEM: the Mermaid form of the steps that have ended of the flow
    `flow` gives where it reads neither `trail/gate.md` nor `inspection.md`,
    in their order and with their numbers, each question, judgment and
    change of the frame the history placed among them, an open question
    too, with no step marked and none of the rows the history placed at no
    step, then a blank line and the list of the same steps (`_listed`). A
    decision whose answer leads to a step the section does not hold ends in
    `end`. RECORD is None for a line of the flowchart and the blank line,
    and for a line of the list the path, from the work item's directory, of
    the record its text is copied from, which `agentic pr-body` names where
    it refuses the line. The lines are empty where the work item holds no
    round record. `agentic pr-body` composes them
    (`skills/code-review/scripts/pr_body.py`), so the body holds a drawing
    that a later record of the closing steps, whatever commit it names,
    leaves as it was."""
    if not ROUTING.rounds(item):
        return []
    kept = [
        (number, step, False)
        for number, step, _now in flow(item, closing=False).steps
        if step.ended
    ]
    drawn = [(line, None) for line in [*_mermaid_form(kept), ""]]
    return drawn + _listed(kept)


def _content_form(found):
    """The list under the flowchart, from FOUND, a `Flow`: each step as
    `_listed` gives it, then the questions and then the judgments the
    history placed at no step, each kind under its fixed line where it
    holds a row."""
    out = [line for line, _record in _listed(found.steps)]
    if found.questions:
        out += ["", QUESTIONS_LINE]
        for fact in found.questions:
            out += [f"- {fact.number}", f"  - {_question_line(fact)}"]
    if found.judgments:
        out += ["", JUDGMENTS_LINE]
        out += [f"- {judgment}" for judgment in found.judgments]
    return out


def draw(item, mermaid=False):
    """`(lines, notes)` for the work item at ITEM: the lines of the drawing in
    the text form, or in the Mermaid form where MERMAID is true, then a blank
    line and the list under it; NOTES are the sentences `flow` gives on what
    was not read."""
    found = flow(item)
    form = _mermaid_form(found.steps) if mermaid else _text_form(found.steps)
    return [*form, "", *_content_form(found)], found.notes


def item_of(cwd, argument=None):
    """`(item, why)`: the directory the command draws. ARGUMENT where it names
    a directory; otherwise the one work item whose `routing.md` names the
    branch checked out in the worktree CWD stands in. ITEM is None where
    there is none, and WHY says what was found."""
    if argument:
        if os.path.isdir(argument):
            return argument, None
        return None, NOT_A_DIRECTORY.format(item=argument)
    found = [os.path.dirname(path) for path, _parsed in ROUTING.own_declarations(cwd)]
    if len(found) == 1:
        return found[0], None
    if not found:
        return None, NO_ITEM_FOR_BRANCH
    names = ", ".join(os.path.basename(name) for name in found)
    return None, NO_BRANCH_ITEM.format(count=len(found), names=names)


def main(argv=None, cwd=None):
    parser = argparse.ArgumentParser(
        prog="agentic path",
        description="Draw the path a work item's run has taken, from its records.",
    )
    parser.add_argument(
        "--mermaid",
        action="store_true",
        help="print the flowchart as one fenced Mermaid block",
    )
    parser.add_argument(
        "item",
        nargs="?",
        help="a work item's directory; by default the one the checked-out "
        "branch's routing.md names",
    )
    args = parser.parse_args(argv)
    item, why = item_of(cwd or os.getcwd(), args.item)
    if item is None:
        print(f"{PREFIX} {why}", file=sys.stderr)
        return 2
    lines, notes = draw(item, args.mermaid)
    for note in notes:
        print(f"{PREFIX} {note}", file=sys.stderr)
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
