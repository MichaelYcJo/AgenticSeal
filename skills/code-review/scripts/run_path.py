#!/usr/bin/env python3
"""agentic path: the path a work item's run has taken, drawn from its records.

  agentic path [--mermaid] [<item>]

`<item>` is a work item's directory. Without it the command draws the one
work item whose `routing.md` names the branch checked out where it runs. It
writes nothing: no record, no file of the work item and no state of git. A
person who follows a run types it again for a fresh drawing, in place of
asking the session how far the run has got, which questions came up, what
was chosen and what each step did.

**The flowchart.** One node for each step the records name, in this order:
`routing`, `frame`, `phase <N>` for each number the plan's `## Phases` table
or a file `trail/phases/phase-<N>.md` gives, `round <N>` for each round
record, `fix <N>` for a round that holds a finding, `gate` and `inspection`,
one for each verdict block of `inspection.md`. A decision is a node of its
own: `findings?` after each round that was read, answered `yes` or `no`, and
`cleared?` after each inspection, with the answer the records give on the
edge it leaves, and only that edge is drawn. A `regression:`, `reopens:` or
`recurs:` line is one edge back from its round to the round it names,
labelled as the line spells it. A commit after the first that changed the
work item's `frame/design.md` is a step `frame changed`, placed after the
latest phase whose `Status` cell is a commit, or the unit of the latest
round whose `target:` commit, that commit's history holds, and after `frame`
where none does. A step whose record its reader refuses is drawn with the
keyword `not read`, and one line on stderr opening `agentic path:` names the
record and the reader's sentence. **The marked step**, whose label ends with
the keyword `now`, is the first step of that order with no record read: the
next phase, the fix of a round with a finding left open, the round after the
last round where the chain check owes a verifying round, the gate, or the
inspection after a `withheld`. Whether one is owed is the answer of
`chain_check.py`'s records arm, asked once each finding of the last round is
closed and `inspection.md` holds no verdict block, with the base the newest
round record's `target:` line naming one gives; where it cannot be asked, a
close that reads `fixed` or `rejected` draws the round and a line on stderr
says so. The plan's `## Phases` table is read where the first cell of its
header is `Phase`, with or without the `Stands on` column.

**What each step holds.** Under its keyword, each step holds lines copied
from the forms of its record as the record spells them, and reworded
nowhere: the `routing` step a line for each row of `routing.md` but
`Branch`, its axis, a colon and its answer; the `frame` step the text of
`frame/design.md`'s first line after `DESIGN_TITLE`, and nothing where that
line has another shape; a `frame changed` step the commit's subject as git
gives it; a phase its row's `Delivers` cell, and `NO_PHASE_RECORD` where no
phase record stands; a round a line for each finding, its number, its
`severity:` value and the text of its heading; a fix a line for each finding
of its round, its number, the word of its `verdict:` line, the home of a
`deferred` and its `answer:` value where the close holds one, or `open`
where no close block stands; the gate nothing; an inspection the text after
`reason:` of a `withheld` verdict, or after `question:` of an `undecided`
one, and nothing for `cleared`. **The command composes no commit's id**: no
keyword, no edge's label and no line is a commit the command put there, and
a commit inside copied text is copied with it.

The default form is text, each step on a line of its own with its lines
under it, then its decision and its edges back, because a terminal shows
Mermaid as source. `--mermaid` prints the same steps, lines, answers, back
edges and marked step as one fenced `mermaid` block, for whatever renders
Markdown: a step's lines stand in its node, each after a `<br>`, and each
copied line and each edge's label is written through
`lib/mermaid_label.py`, so a quote, a bracket, a pipe, a backtick, a tag or
a closing keyword in a record ends no label, no fence and no block. In
either form a line in the flow is cut to `lib/mermaid_label.py#WIDTH`
characters. Every fixed character of either form is ASCII.

**The list under the flowchart.** In either form, one list item for each
numbered step with its lines whole. Then the rows of `frame/questions.md`,
under `QUESTIONS_LINE`, each as its `#` and `Question` cells and its
`Status` cell under them, and the rows of `frame/plan.md` *Judgments of the
run*, under `JUDGMENTS_LINE`, each as its `Judgment` cell, each kind in its
table's order and tied to no step. A file or a section that is not there,
and a table that holds no row, adds no line; a table its reader refuses adds
none either, and one line on stderr names the file and the reader's
sentence.

**What it does not draw.** A decision that stands only in prose: which party
a `regression:` was routed to, whether the orchestrator ended the rounds or
went on, a stop at a finding chain's third finding, a fold that changes no
line of `frame/design.md`, and the grounds of a judgment, which stand in its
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
    LABEL = sibling.load("lib/mermaid_label.py")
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
# The questions' table: its header as `templates/records/sdd-questions.md`
# gives it, and the cells a header of another release is read by where its
# other cells are spelt otherwise.
QUESTIONS_HEADER = (
    "#",
    "Question",
    "Who can answer",
    "Options & what each implies",
    "Default until answered",
    "Status",
)
NUMBER_CELL = "#"
QUESTION_CELL = "Question"
# The fixed lines above the questions and the judgments the list closes
# with, which no step of the path holds.
QUESTIONS_LINE = (
    f"The questions of `{OPTIN.QUESTIONS}`, in its order, at no step of the path:"
)
JUDGMENTS_LINE = (
    f"The judgments of the run of `{OPTIN.PLAN}`, in its order, at no step of the path:"
)
NO_PHASE_RECORD = "no phase record stands"
GATE = "gate"
INSPECTION = "inspection"
NOT_READ = "not read"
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
GIT_NOT_READ = (
    "git was not read for the work item's `frame/design.md` ({why}), so no "
    "`frame changed` step is drawn"
)

# One step: its keyword label, whether its record stands and says it ended,
# whether its record's reader read it, the lines copied from its record,
# which the flowchart cuts and the list under it holds whole, the decision `(question, answer)` that follows it, and its edges
# back as `(label, round number)`. `round_number` names a round, and `target`
# the commit its `target:` line reviewed or a phase's `Status` cell names,
# which the edges back and the frame's changes read; `base` is the base that
# `target:` line names or None; `owed` is true of a fix whose closes hold a
# `fixed` or a `rejected`, which the chain check may owe a verifying round.
Step = collections.namedtuple(
    "Step",
    "label ended read content decision backs round_number target base owed",
)
# What `flow` reads of a work item: its numbered steps, the rows of its
# questions and the judgments of its run, which no step holds, and the notes
# for stderr.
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
    is true."""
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
    """`(step, review answer)`: the `routing` step with a line for each row of
    `routing.md`, and its `Review` row's answer, or None."""
    rel = "routing.md"
    text, why = _text_of(os.path.join(item, rel))
    if text is None and why is None:
        return None, None
    if text is None or ROUTING.parse(text) is None:
        notes.append(f"{rel}: {why or 'is no declaration its reader reads'}")
        return _step("routing", True, read=False), None
    rows = ROUTING.table_rows(text)[1:]
    content = [f"{label}: {value}" for label, value in rows if label != BRANCH_ROW]
    return _step("routing", True, content=content), ROUTING.parse(text)["review"]


def _frame(item, notes):
    """The `frame` step, holding the text of `frame/design.md`'s first line
    after `DESIGN_TITLE`, or None where the work item holds no design."""
    text, why = _text_of(os.path.join(item, OPTIN.DESIGN))
    if text is None and why is None:
        return None
    if text is None:
        notes.append(f"{OPTIN.DESIGN}: {why}")
        return _step("frame", True, read=False)
    first = text.split("\n", 1)[0].rstrip("\r")
    title = first[len(DESIGN_TITLE) :].strip() if first.startswith(DESIGN_TITLE) else ""
    return _step("frame", True, content=[title] if title else [])


def _plan(item, notes):
    """`(phases, judgments)` from `frame/plan.md`: phases as `{number:
    (status, delivers)}` or None where the table was not read, and judgments
    as `[judgment]`, empty where the plan holds no such section or the table
    was not read."""
    rel = OPTIN.PLAN
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return ({}, []) if why is None else (None, [])
    phases, judgments = {}, []
    header = _phase_header(text)
    rows, why = _section_table(text, PLAN_PHASES, header)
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
    rows, why = _section_table(text, PLAN_JUDGMENTS, PLAN_JUDGMENTS_HEADER, absent=True)
    if why:
        notes.append(f"{rel}: {why}")
    else:
        judgments = [cells[1] for _line, cells in rows]
    return phases, judgments


def _questions_header(text):
    """The header row of the questions' table: the first table line of TEXT
    whose first cell is `#` and that holds a `Question` and a `Status` cell,
    as its cells; `QUESTIONS_HEADER` where none does, so the table is
    refused in that header's name."""
    for line in CHAIN.BLOCKS.gfm_lines(text):
        cells = TABLES.table_cells(line)
        if (
            cells
            and cells[0] == NUMBER_CELL
            and QUESTION_CELL in cells
            and STATUS_CELL in cells
        ):
            return cells
    return QUESTIONS_HEADER


def _questions(item, notes):
    """`[(number, question, status)]` for each row of `frame/questions.md`,
    in its order: empty where the file is not there or its table holds no
    row, and where its reader refuses the table, which NOTES then names."""
    rel = OPTIN.QUESTIONS
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return []
    header = _questions_header(text)
    rows, refusals = TABLES.gfm_table(text, header)
    if refusals:
        notes.append(f"{rel}: {_said(refusals[0])}")
        return []
    question, status = header.index(QUESTION_CELL), header.index(STATUS_CELL)
    return [(cells[0], cells[question], cells[status]) for _line, cells in rows]


def _phases(item, phases, notes):
    """The `phase <N>` steps for the numbers the plan's rows and the files of
    `trail/phases/` give, lowest first, plus one `phases` step that was not
    read where the plan's table was refused."""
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
        content = [delivers] if delivers else []
        if not stands:
            content.append(NO_PHASE_RECORD)
        commit = status if status and COMMIT_CELL.fullmatch(status) else None
        steps.append(_step(f"phase {number}", stands, content=content, target=commit))
    if phases is None:
        steps.append(_step("phases", True, read=False))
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
        return _step(f"round {number}", False, read=False, round_number=number), None
    target = parsed.round.fields[FIELDS.TARGET]
    content, backs, closes = [], [], []
    for k, finding in enumerate(parsed.findings):
        blocks = parsed.inside[k]
        block = next(b for b in blocks if b.kind is FIELDS.FINDING_BLOCK)
        severity = block.fields[FIELDS.SEVERITY].value
        heading = finding.heading[len(f"### {finding.number}. ") :]
        content.append(f"{finding.number}. {severity}: {heading}")
        for key in (FIELDS.REGRESSION, FIELDS.REOPENS, FIELDS.RECURS):
            said = block.fields.get(key)
            if said is not None:
                backs.append((f"{key} {said.value}", CHAIN.reference(said.match)[0]))
        close = next((b for b in blocks if b.kind is FIELDS.CLOSE_BLOCK), None)
        closes.append(_close(finding, close))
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
    )
    if not parsed.findings:
        return step, None
    ended = all(f.verdict[0] != CHAIN.OPEN for f in parsed.findings)
    owed = any(f.verdict[0] in (CHAIN.FIXED, CHAIN.REJECTED) for f in parsed.findings)
    return step, _step(f"fix {number}", ended, content=closes, owed=owed)


def _close(finding, block):
    """The fix's line for FINDING, whose close block is BLOCK or None: its
    number, the word of its `verdict:` line, the home of a `deferred`, and
    its `answer:` value where the close holds one; `open` where it has no
    close. A `fixed` close's commit is left out."""
    word, held = finding.verdict
    said = f"{finding.number}. {word}"
    if word == CHAIN.DEFERRED and held:
        said += f" {held}"
    answer = block.fields.get(FIELDS.ANSWER) if block is not None else None
    if answer is not None and answer.value.strip():
        said += f": {answer.value.strip()}"
    return said


def _rounds(item, notes):
    """`[(round step, fix step or None)]` for each round record, lowest first."""
    if ROUTING.rounds_unreadable(item):
        notes.append(f"{OPTIN.ROUNDS}: the directory cannot be listed")
    return [_round(path, notes) for path in ROUTING.rounds(item)]


def _gate(item, notes):
    """The `gate` step: ended where `trail/gate.md` holds a run block."""
    rel = OPTIN.GATE
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return _step(GATE, False, read=why is None)
    found = FIELDS.read(text, FIELDS.GATE)
    if found.refusals:
        line, sentence = found.refusals[0]
        notes.append(f"{rel}, line {line}: {_said(sentence)}")
        return _step(GATE, False, read=False)
    return _step(GATE, bool(found.blocks))


def _inspections(item, notes):
    """The `inspection` steps, one for each verdict block of `inspection.md`,
    and one to come where the file holds none or its last block withheld."""
    rel = OPTIN.INSPECTION
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return [_step(INSPECTION, False, read=why is None)]
    found = FIELDS.read(text, FIELDS.INSPECTION)
    if found.refusals:
        line, sentence = found.refusals[0]
        notes.append(f"{rel}, line {line}: {_said(sentence)}")
        return [_step(INSPECTION, False, read=False)]
    steps = []
    for block in found.blocks:
        word = FIELDS.verdict_word(block)
        answer = {FIELDS.CLEARED: "yes", FIELDS.WITHHELD: "no"}.get(word, word)
        # What follows `reason:` or `question:`, the one word and the key
        # `lib/fields.py`'s verdict shape puts before it.
        why = block.fields[FIELDS.INSPECTOR_VERDICT].value.split(": ", 1)[1:]
        steps.append(
            _step(
                INSPECTION,
                True,
                content=why,
                decision=("cleared?", answer),
            )
        )
    last = found.blocks[-1] if found.blocks else None
    if last is None or FIELDS.verdict_word(last) == FIELDS.WITHHELD:
        steps.append(_step(INSPECTION, False))
    return steps


def _checkout(item):
    """`(top, rel, why)`: the top of the checkout holding the work item ITEM,
    ITEM's path from it as git spells paths, and WHY git is not read there,
    or None."""
    here = os.path.realpath(item)
    try:
        top = GITCMD.git(here, "rev-parse", "--show-toplevel")
        if top.returncode:
            return None, None, "outside a git checkout"
        top = os.path.realpath(top.stdout.strip())
        common = OPTIN.git_common_dir(top)
        if common and GITCMD.inside(here, os.path.realpath(common)):
            return None, None, "the records are kept under the git directory"
        return top, GITCMD.git_path(os.path.relpath(here, top)), None
    except GITCMD.Failed as failed:
        return None, None, _said(failed.line)


def _frame_changes(item):
    """`(top, changes, why)`: the top of the checkout holding ITEM and
    `[(commit, subject)]` for each commit after the first that changed the
    work item's `frame/design.md`, oldest first, from git there; WHY is the
    sentence for git not read, or None."""
    top, rel, why = _checkout(item)
    if why:
        return None, [], why
    try:
        done = GITCMD.git(
            top,
            "--literal-pathspecs",
            "log",
            "--reverse",
            "--format=%H %s",
            "HEAD",
            "--",
            f"{rel}/{OPTIN.DESIGN}",
        )
    except GITCMD.Failed as failed:
        return None, [], _said(failed.line)
    if done.returncode:
        return None, [], "git did not list the history"
    changes = []
    for line in done.stdout.split("\n"):
        commit, _space, subject = line.partition(" ")
        if commit:
            changes.append((commit, subject))
    return top, changes[1:], None


def _frame_steps(item, design, anchors, notes):
    """`[(place, step)]`: one `frame changed` step for each change of
    `frame/design.md` after the first, with the index in ANCHORS, the phase
    steps and then the round steps in drawing order, of the latest whose
    commit the change's history holds, or None where it follows `frame`."""
    if not design:
        return []
    top, changes, why = _frame_changes(item)
    if why:
        notes.append(GIT_NOT_READ.format(why=why))
        return []
    placed = []
    for commit, subject in changes:
        follows = None
        for index, anchor in enumerate(anchors):
            if anchor.target and _held(top, anchor.target, commit):
                follows = index
        placed.append((follows, _step("frame changed", True, content=[subject])))
    return placed


def _round_owed(item, rounds, last_fix, notes):
    """Whether the next round is drawn after the last of ROUNDS, whose
    findings are each closed, a round with no finding among them; LAST_FIX is
    its fix step or None. The answer is that of `chain_check.py`'s records
    arm, asked with the base of the newest round record's `target:` line that
    names one: true where it names the last record in the words of
    `VERIFYING_ROUND`. Where the arm cannot be
    asked, no base is named, git is not read or the base does not resolve,
    the closes' words answer: true where one reads `fixed` or `rejected`, and
    then NOTES says the chain check was not asked, else false."""
    top, rel, why = _checkout(item)
    base = next((r.base for r, _f in reversed(rounds) if r.base), None)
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


def _held(top, target, commit):
    """Whether the history of COMMIT holds TARGET, asked of git in TOP."""
    try:
        return GITCMD.is_ancestor(top, target, commit)
    except GITCMD.Failed:
        return False


def flow(item):
    """`Flow` for the work item at ITEM: the steps of its path in order,
    numbered from 1 and the first with no record read marked, each as
    `(number, step, now)`; the rows of `frame/questions.md` as `[(number,
    question, status)]`; the `Judgment` cells of the plan's judgments of the
    run; and the sentences on what could not be read, each for a line on
    stderr."""
    notes = []
    routing, review = _routing(item, notes)
    frame = _frame(item, notes)
    phases, judgments = _plan(item, notes)
    questions = _questions(item, notes)
    built = _phases(item, phases, notes)
    rounds = _rounds(item, notes)
    anchors = [*built, *(round_step for round_step, _fix in rounds)]
    changes = _frame_steps(item, frame is not None, anchors, notes)
    order = [s for s in (routing, frame) if s]
    order += [step for follows, step in changes if follows is None]
    for index, phase in enumerate(built):
        order.append(phase)
        order += [step for follows, step in changes if follows == index]
    if not rounds and review == ROUTING.CHAIN and built and all(p.ended for p in built):
        rounds_after = [(_step("round 1", False, round_number=1), None)]
    else:
        rounds_after = []
    for index, (round_step, fix) in enumerate(rounds + rounds_after, len(built)):
        order.append(round_step)
        if fix is not None:
            order.append(fix)
        order += [step for follows, step in changes if follows == index]
    gate = _gate(item, notes)
    inspections = _inspections(item, notes)
    # The inspector is spawned once the rounds have ended, so no round is owed
    # once a verdict block stands.
    inspected = any(step.ended for step in inspections)
    if rounds and not inspected:
        last_round, last_fix = rounds[-1]
        closed = last_round.ended and (last_fix is None or last_fix.ended)
        if closed and _round_owed(item, rounds, last_fix, notes):
            number = last_round.round_number + 1
            order.append(_step(f"round {number}", False, round_number=number))
    order.append(gate)
    order += inspections
    marked = next((i for i, s in enumerate(order) if not s.ended), None)
    numbered = [(i + 1, step, i == marked) for i, step in enumerate(order)]
    return Flow(numbered, questions, judgments, notes)


def _name(step, now):
    """The node's keywords: its label, `not read` where its record was
    refused, and `now` where it is the marked step."""
    parts = [step.label]
    if not step.read:
        parts.append(NOT_READ)
    if now:
        parts.append(NOW)
    return " ".join(parts)


def _label(number, step, now):
    """The node's label: its number, then its keywords."""
    return f"{number} {_name(step, now)}"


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
    """The lines of the text form: each step on a line of its own, each of
    its lines cut under it, then its decision and answer and each edge back,
    an arrow of ASCII characters between one step and the next."""
    edges = _edges_back(numbered)
    out = []
    for position, (number, step, now) in enumerate(numbered):
        out.append(f"{number:>3} {_name(step, now)}")
        out += [f"        {LABEL.cut(line)}" for line in step.content]
        if step.decision:
            out.append(f"      {step.decision[0]} {step.decision[1]}")
        for source, to, label in edges:
            if source == number:
                out.append(f"      back to {to}: {label}")
        if position + 1 < len(numbered):
            out += ["      |", "      v"]
        elif step.decision:
            out += ["      |", "      v", f"    {END}"]
    return out


def _node(number, step, now):
    """The text inside a step's node: its number and keywords, then each of
    its lines after a `<br>`, cut and escaped by `lib/mermaid_label.py`."""
    lines = [LABEL.label(line) for line in step.content]
    return "<br>".join([_label(number, step, now), *lines])


def _mermaid_form(numbered):
    """The lines of the Mermaid form: one fenced `flowchart` block."""
    nodes, edges = [], []
    marked = None
    for position, (number, step, now) in enumerate(numbered):
        nodes.append(f'    n{number}["{_node(number, step, now)}"]')
        if now:
            marked = number
        after = numbered[position + 1][0] if position + 1 < len(numbered) else None
        target = f"n{after}" if after else f"e{number}"
        if step.decision:
            question, answer = step.decision
            nodes.append(f'    d{number}{{"{question}"}}')
            edges.append(f"    n{number} --> d{number}")
            edges.append(f'    d{number} -->|"{answer}"| {target}')
            if not after:
                nodes.append(f'    e{number}(["{END}"])')
        elif after:
            edges.append(f"    n{number} --> n{after}")
    for source, to, label in _edges_back(numbered):
        edges.append(f'    n{source} -.->|"{LABEL.escaped(label)}"| n{to}')
    lines = ["```mermaid", "flowchart TD", *nodes, *edges]
    if marked:
        lines += ["    classDef now fill:#ffd,stroke:#333", f"    class n{marked} now"]
    return [*lines, "```"]


def section(item):
    """`[line]` for the pull request body's section of the work item at ITEM:
    the Mermaid form of the steps `flow` gives that have ended, with their
    lines, in their order and with their numbers, but `gate` and each
    `inspection`, with no step marked and no question or judgment. A
    decision whose answer leads to a step the section does not hold ends in
    `end`. The lines are empty where the work item holds no round record.
    `agentic pr-body` composes them (`skills/code-review/scripts/pr_body.py`),
    so the body holds a drawing that a later record of the closing steps
    leaves as it was."""
    if not ROUTING.rounds(item):
        return []
    kept = [
        (number, step, False)
        for number, step, _now in flow(item).steps
        if step.ended and step.label not in (GATE, INSPECTION)
    ]
    return _mermaid_form(kept)


def _content_form(found):
    """The list under the flowchart, from FOUND, a `Flow`: each numbered
    step with its lines whole, then the questions and then the judgments,
    each kind under its fixed line where it holds a row."""
    out = []
    for number, step, now in found.steps:
        out.append(f"- {_label(number, step, now)}")
        for line in [NOT_READ] if not step.read else step.content:
            out.append(f"  - {line}")
    if found.questions:
        out += ["", QUESTIONS_LINE]
        for number, question, status in found.questions:
            out += [f"- {number} {question}", f"  - {status}"]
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
