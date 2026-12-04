#!/usr/bin/env python3
"""agentic path: the path a work item's run has taken, drawn from its records.

  agentic path [--mermaid] [<item>]

`<item>` is a work item's directory. Without it the command draws the one
work item whose `routing.md` names the branch checked out where it runs. It
writes nothing: no record, no file of the work item and no state of git. A
person who follows a run types it again for a fresh drawing, in place of
asking the session how far the run has got and which step is in progress.

**The flowchart.** One node for each step the records name, in this order:
`routing`, `frame`, `phase <N>` for each number the plan's `## Phases` table
or a file `trail/phases/phase-<N>.md` gives, `round <N>` for each round
record, `fix <N>` for a round that holds a finding, `gate` and `inspection`,
one for each verdict block of `inspection.md`. A decision is a node of its
own: `findings?` after each round that was read, `cleared?` after each
inspection, with the answer the records give on the edge it leaves, and only
that edge is drawn. A `regression:`, `reopens:` or `recurs:` line is one edge
back from its round to the round it names. A commit after the first that
changed the work item's `frame/design.md` is a step `frame changed <commit>`,
placed after the unit of the latest round whose `target:` commit that
commit's history holds, and after `frame` where no round does, with an edge
back to `frame`. A step whose record its reader refuses is drawn with the
keyword `not read`, and one line on stderr opening `agentic path:` names the
record and the reader's sentence. **The marked step**, whose label ends with
the keyword `now`, is the first step of that order with no record read: the
next phase, the fix of a round with a finding left open, the round after a
round whose closes hold a `fixed`, the gate, or the inspection after a
`withheld`.

Every label holds only keywords, digits, hexadecimal commits and references,
so no prose of a record reaches it. The default form is text, each step on a
line of its own with the decision under it, because a terminal shows Mermaid
as source. `--mermaid` prints the same steps, answers, back edges and marked
step as one fenced `mermaid` block, for whatever renders Markdown. Every
fixed character of either form is ASCII.

**The content under the flowchart.** In either form, one list item for each
numbered step with what its record's forms hold, copied as the record spells
it: the rows of `routing.md`, a phase's `Status` cell, a round's `target:`
line and each finding's heading, `severity:` value and reference lines, each
finding's `verdict:` value under its fix, each `run:` line of the gate, the
verdict of an inspection, and the subject of a change of the frame. Then,
under a fixed line, the date and `Judgment` cell of each row of
`frame/plan.md` *Judgments of the run*, in the plan's order and tied to no
step.

**What it does not draw.** A decision that stands only in prose: which party
a `regression:` was routed to, whether the orchestrator ended the rounds or
went on, a stop at a finding chain's third finding, a fold that changes no
line of `frame/design.md`, and every other row of *Judgments of the run*
(`docs/running/the-run.md` *The run* records why no script reads those rows).
A fold that changes `frame/plan.md` or `frame/questions.md` alone is no
`frame changed` step either. A person reads those in the copy under the
flowchart.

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
PLAN_JUDGMENTS = "## Judgments of the run"
PLAN_JUDGMENTS_HEADER = ("Date", "Judgment", "Grounds", "Judged against")
JUDGMENTS_LINE = (
    "Judgments of the run, in the plan's order; no record ties one to a step:"
)
NO_JUDGMENTS = "No row of the plan's judgments of the run was read."
NO_PHASE_RECORD = "no phase record stands"
GATE = "gate"
INSPECTION = "inspection"
NOT_READ = "not read"
NOW = "now"
END = "end"
SHORT = 9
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
GIT_NOT_READ = (
    "git was not read for the work item's `frame/design.md` ({why}), so no "
    "`frame changed` step is drawn"
)

# One step: its keyword label, whether its record stands and says it ended,
# whether its record's reader read it, the lines of content under the
# flowchart, the decision `(question, answer)` that follows it, and its edges
# back as `(label, round number)`. `round_number` and `target` name a round
# and the commit its `target:` line reviewed, which the edges back and the
# frame's changes read; `fixed` is true of a fix whose closes hold a `fixed`.
Step = collections.namedtuple(
    "Step", "label ended read content decision backs round_number target fixed"
)


def _step(
    label,
    ended,
    read=True,
    content=(),
    decision=None,
    backs=(),
    round_number=None,
    target=None,
    fixed=False,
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
        fixed,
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


def _section_table(text, heading, header):
    """`(rows, why)` for the table with HEADER under the one HEADING section
    of TEXT: `lib/tables.py#gfm_table`'s rows, and WHY the sentence naming
    what stopped the read, or None. A text with no such section, or with two,
    is read as holding no table."""
    lines = READER.readable(text)
    starts = READER.sections(lines, heading)
    if len(starts) != 1:
        return [], f"holds {'no' if not starts else 'two'} `{heading}` section"
    end = CHAIN.section_end(lines, starts[0])
    raw = CHAIN.BLOCKS.gfm_lines(text)
    rows, refusals = TABLES.gfm_table("\n".join(raw[starts[0] + 1 : end]), header)
    return rows, (refusals[0] if refusals else None)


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
    content = [f"{label}: {value}" for label, value in rows]
    return _step("routing", True, content=content), ROUTING.parse(text)["review"]


def _plan(item, notes):
    """`(phases, judgments)` from `frame/plan.md`: phases as `{number:
    status}` or None where the table was not read, and judgments as
    `[(date, judgment)]` or None where the table was not read."""
    rel = f"{OPTIN.FRAME}/plan.md"
    text, why = _text_of(os.path.join(item, rel))
    if text is None:
        if why:
            notes.append(f"{rel}: {why}")
        return ({}, None) if why is None else (None, None)
    phases, judgments = {}, None
    rows, why = _section_table(text, PLAN_PHASES, PLAN_PHASES_HEADER)
    if why:
        notes.append(f"{rel}: {why}")
        phases = None
    else:
        for _line, cells in rows:
            if NUMBER.fullmatch(cells[0]):
                phases[int(cells[0])] = cells[4]
    rows, why = _section_table(text, PLAN_JUDGMENTS, PLAN_JUDGMENTS_HEADER)
    if why:
        notes.append(f"{rel}: {why}")
    else:
        judgments = [(cells[0], cells[1]) for _line, cells in rows]
    return phases, judgments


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
        status = (phases or {}).get(number)
        content = []
        if status:
            content.append(f"Status: {status}")
        if not stands:
            content.append(NO_PHASE_RECORD)
        steps.append(_step(f"phase {number}", stands, content=content))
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
    content = [f"target: {target.value}"]
    backs, severities = [], collections.Counter()
    for k, finding in enumerate(parsed.findings):
        block = next(b for b in parsed.inside[k] if b.kind is FIELDS.FINDING_BLOCK)
        severity = block.fields[FIELDS.SEVERITY].value
        parts = [finding.heading, f"severity: {severity}"]
        severities[severity.split(" ", 1)[0]] += 1
        for key in (FIELDS.REGRESSION, FIELDS.REOPENS, FIELDS.RECURS):
            said = block.fields.get(key)
            if said is None:
                continue
            parts.append(f"{key} {said.value}")
            backs.append((f"{key} {said.value}", CHAIN.reference(said.match)[0]))
        content.append("; ".join(parts))
    if parsed.findings:
        counts = " ".join(f"{count} {word}" for word, count in severities.items())
        decision = ("findings?", f"yes: {counts}")
    else:
        decision = ("findings?", "no")
    step = _step(
        f"round {number}",
        True,
        content=content,
        decision=decision,
        backs=backs,
        round_number=number,
        target=target.match["commit"],
    )
    if not parsed.findings:
        return step, None
    held = [f"{f.number} {_verdict(f)}" for f in parsed.findings]
    ended = all(f.verdict[0] != CHAIN.OPEN for f in parsed.findings)
    fixed = any(f.verdict[0] == CHAIN.FIXED for f in parsed.findings)
    return step, _step(f"fix {number}", ended, content=held, fixed=fixed)


def _verdict(finding):
    """The `verdict:` value of FINDING as its close block spells it, or `open`."""
    word, held = finding.verdict
    return f"{word} {held}" if held else word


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
    content = [f"{FIELDS.RUN} {b.fields[FIELDS.RUN].value}" for b in found.blocks]
    return _step(GATE, bool(found.blocks), content=content)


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
        steps.append(
            _step(
                INSPECTION,
                True,
                content=[f"{FIELDS.INSPECTOR_VERDICT} {word}"],
                decision=("cleared?", answer),
            )
        )
    last = found.blocks[-1] if found.blocks else None
    if last is None or FIELDS.verdict_word(last) == FIELDS.WITHHELD:
        steps.append(_step(INSPECTION, False))
    return steps


def _frame_changes(item):
    """`(top, changes, why)`: the top of the checkout holding ITEM and
    `[(commit, subject)]` for each commit after the first that changed the
    work item's `frame/design.md`, oldest first, from git there; WHY is the
    sentence for git not read, or None."""
    here = os.path.realpath(item)
    try:
        top = GITCMD.git(here, "rev-parse", "--show-toplevel")
        if top.returncode:
            return None, [], "outside a git checkout"
        top = os.path.realpath(top.stdout.strip())
        common = OPTIN.git_common_dir(top)
        if common and GITCMD.inside(here, os.path.realpath(common)):
            return None, [], "the records are kept under the git directory"
        rel = GITCMD.git_path(os.path.relpath(here, top))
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


def _frame_steps(item, design, rounds, notes):
    """`[(place, step)]`: one `frame changed` step for each change of
    `frame/design.md` after the first, with the index of the round whose unit
    it follows in ROUNDS, or None where it follows `frame`."""
    if not design:
        return []
    top, changes, why = _frame_changes(item)
    if why:
        notes.append(GIT_NOT_READ.format(why=why))
        return []
    placed = []
    for commit, subject in changes:
        follows = None
        for index, (round_step, _fix) in enumerate(rounds):
            if round_step.target and _held(top, round_step.target, commit):
                follows = index
        step = _step(
            f"frame changed {commit[:SHORT]}",
            True,
            content=[f"{commit[:SHORT]} {subject}"],
        )
        placed.append((follows, step))
    return placed


def _held(top, target, commit):
    """Whether the history of COMMIT holds TARGET, asked of git in TOP."""
    try:
        return GITCMD.is_ancestor(top, target, commit)
    except GITCMD.Failed:
        return False


def flow(item):
    """`(steps, judgments, notes)` for the work item at ITEM: the steps of its
    path in order, numbered from 1 and the first with no record read marked,
    each as `numbered`'s `(number, step, now)`; the rows of the plan's
    judgments as `[(date, judgment)]` or None where none were read; and the
    sentences on what could not be read, each for a line on stderr."""
    notes = []
    routing, review = _routing(item, notes)
    design = os.path.isfile(os.path.join(item, OPTIN.DESIGN))
    phases, judgments = _plan(item, notes)
    built = _phases(item, phases, notes)
    rounds = _rounds(item, notes)
    changes = _frame_steps(item, design, rounds, notes)
    order = [s for s in (routing, _step("frame", True) if design else None) if s]
    order += [step for follows, step in changes if follows is None]
    order += built
    if not rounds and review == ROUTING.CHAIN and built and all(p.ended for p in built):
        rounds_after = [(_step("round 1", False, round_number=1), None)]
    else:
        rounds_after = []
    for index, (round_step, fix) in enumerate(rounds + rounds_after):
        order.append(round_step)
        if fix is not None:
            order.append(fix)
        order += [step for follows, step in changes if follows == index]
    if rounds:
        last_round, last_fix = rounds[-1]
        if last_fix is not None and last_fix.fixed and last_fix.ended:
            number = last_round.round_number + 1
            order.append(_step(f"round {number}", False, round_number=number))
    order.append(_gate(item, notes))
    order += _inspections(item, notes)
    marked = next((i for i, s in enumerate(order) if not s.ended), None)
    numbered = [(i + 1, step, i == marked) for i, step in enumerate(order)]
    return numbered, judgments, notes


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
    """`[(from number, to number, label)]`: each edge back a step holds and
    each `frame changed` step's edge to `frame`, with the numbers the steps
    were given. A reference to a round the drawing holds no step for is
    left out."""
    by_round = {}
    for number, step, _now in numbered:
        if step.label.startswith("round ") and step.round_number is not None:
            by_round[step.round_number] = number
    frame = next((n for n, s, _ in numbered if s.label == "frame"), None)
    edges = []
    for number, step, _now in numbered:
        for label, to in step.backs:
            if to in by_round:
                edges.append((number, by_round[to], label))
        if step.label.startswith("frame changed") and frame:
            edges.append((number, frame, "frame"))
    return edges


def _text_form(numbered):
    """The lines of the text form: each step on a line of its own, its
    decision and answer and each edge back under it, an arrow of ASCII
    characters between one step and the next."""
    edges = _edges_back(numbered)
    out = []
    for position, (number, step, now) in enumerate(numbered):
        out.append(f"{number:>3} {_name(step, now)}")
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


def _mermaid_form(numbered):
    """The lines of the Mermaid form: one fenced `flowchart` block."""
    nodes, edges = [], []
    marked = None
    for position, (number, step, now) in enumerate(numbered):
        nodes.append(f'    n{number}["{_label(number, step, now)}"]')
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
        edges.append(f'    n{source} -.->|"{label}"| n{to}')
    lines = ["```mermaid", "flowchart TD", *nodes, *edges]
    if marked:
        lines += ["    classDef now fill:#ffd,stroke:#333", f"    class n{marked} now"]
    return [*lines, "```"]


def section(item):
    """`[line]` for the pull request body's section of the work item at ITEM:
    the Mermaid form of the steps `flow` gives that have ended, in their order
    and with their numbers, but `gate` and each `inspection`, with no step
    marked. A decision whose answer leads to a step the section does not hold
    ends in `end`. The lines are empty where the work item holds no round
    record. `agentic pr-body` composes them
    (`skills/code-review/scripts/pr_body.py`), so the body holds a drawing
    that a later record of the closing steps leaves as it was."""
    if not ROUTING.rounds(item):
        return []
    numbered, _judgments, _notes = flow(item)
    kept = [
        (number, step, False)
        for number, step, _now in numbered
        if step.ended and step.label not in (GATE, INSPECTION)
    ]
    return _mermaid_form(kept)


def _content_form(numbered, judgments):
    """The list under the flowchart: each numbered step with what its record
    holds, then the plan's judgments under one fixed line."""
    out = []
    for number, step, now in numbered:
        out.append(f"- {_label(number, step, now)}")
        for line in [NOT_READ] if not step.read else step.content:
            out.append(f"  - {line}")
    out += ["", JUDGMENTS_LINE if judgments else NO_JUDGMENTS]
    out += [f"- {date}: {judgment}" for date, judgment in judgments or []]
    return out


def draw(item, mermaid=False):
    """`(lines, notes)` for the work item at ITEM: the lines of the drawing in
    the text form, or in the Mermaid form where MERMAID is true, then a blank
    line and the content of its steps; NOTES are the sentences `flow` gives
    on what was not read."""
    numbered, judgments, notes = flow(item)
    form = _mermaid_form(numbered) if mermaid else _text_form(numbered)
    return [*form, "", *_content_form(numbered, judgments)], notes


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
