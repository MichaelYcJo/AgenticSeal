#!/usr/bin/env python3
"""The records arm of `agentic gate`: the records of each work item the chain
arm judges, refused where the reader the plugin already acts on refuses them,
or where they state a fact the tree does not hold.

  gate_records.py --base <commit> [--root DIR]

`skills/verify/scripts/broad_gate.py` runs it as an arm of the preflight and
of the broad run, with the base the gate resolved, so the orchestrator meets a
refusal before it spawns the inspector and the broad run asks again. The
orchestrator runs the preflight at the commit each spawn of the inspector
audits, so the inspector runs no arm itself. It writes nothing. The reads, each
through the reader named:

  memo          `gaps.md`'s `## Not verified`, through `lib/gaps.py#check_text`,
                the reader of `agentic unverified` and `agentic settle`: each
                sentence the reader refuses the memo with is a refusal at its
                line. A row whose first word looks like `closed` and is not
                it is an open row there, and nothing here
  answerer      the `Who must answer` cell of each open row the memo's reader
                gives, through `lib/answerer.py#read`, whatever else the
                reader refuses in the memo: a cell that holds none of the
                openings, and a cell spelt `before the preflight`, which
                closes before the preflight, are refusals at the row's line;
                so is a coordinate that does not resolve: `a later act, phase
                <N>` where `frame/plan.md` is absent, holds no `## Phases` section, holds a table the
                reader of `agentic path` refuses, or holds no phase `<N>`;
                and `the pull request checks, `<path>`` where no file stands
                at the path under the repository's top. A closed row is
                `closing`'s
  closing       the second cell of each closed row the memo's reader gives,
                through `lib/closed_row.py#read`, whatever else the reader
                refuses in the memo: a cell that holds neither opening is a
                refusal at the row's line, and so is a coordinate that does
                not resolve: `ran `<command>` at `<commit>`` where git, asked
                in the repository, reads `<commit>` as no commit, as more
                than one, or as a commit HEAD does not descend from, and
                where git gives no answer the commit is named as not read;
                `recorded in `<path>`` where the path leaves the work item's
                directory, is the memo's own, or holds a directory or
                nothing. Nothing after the opening's colon is read
  phases       `frame/plan.md`'s `## Phases` table, through
                `skills/code-review/scripts/run_path.py#_plan`, the reader of
                `agentic path`: a table it refuses, or a second such section,
                is a refusal naming its sentence
  status        a phase whose `trail/phases/phase-N.md` stands while its
                `Status` cell is empty
  record        where `routing.md`'s `Implementation` row reads `crafter`, a
                phase whose `Status` cell names a commit, as `agentic path`
                reads one (`run_path.py#COMMIT_CELL`), while no
                `trail/phases/phase-N.md` stands. A `Status` cell of any other
                shape, `deferred #N` among them, decides nothing
  frame         where `routing.md`'s `Implementation` row reads `crafter`, a
                work item where `frame/design.md` or `frame/plan.md` does not
                stand, the plan holds no `## Phases` section, or its table
                holds no phase row, as `run_path.py#_plan` reads the table:
                one line at `routing.md` naming the row and what is missing.
                Any other `Implementation` answer, or none, decides nothing,
                and a table that reader refuses is `phases`' refusal
  rule changes  each operation of `frame/design.md`'s `## Rule changes`,
                parsed by `skills/settle/scripts/rule_changes.py#parse`, read
                against its document in the working tree by
                `reading` below: an `add` or a `change` whose `to`
                is not in its section, a `remove` whose `from` text is still
                in its section, and a `remove` with no `from` whose section's
                heading still stands. Each operation is read against the tree
                alone, so an operation whose `to` a later operation of the
                same design rewrites is refused. A section that does not
                parse is the chain arm's, and gives nothing here

A work item with no `gaps.md`, no `frame/plan.md` or no `## Phases` section in
it, or no `frame/design.md` or no `## Rule changes` section in it, is not read
for that part, except that `frame` reads the absence of the frame under a
`crafter` route. The work items are the ones `chain_check.py` judges, found by
its own units: the one whose `routing.md` names the branch checked out, and
each whose `routing.md` the branch's own commits since `--base` add or change
and no other pull request's squash carried (`judged`). A declaration git does
not carry at HEAD, a settled one among them, is the chain arm's to name or
refuse, and is not read here. Each record is read from the working tree, as
`agentic unverified`, `agentic path` and `agentic settle` read it; the
orchestrator commits before it runs the gate, so the two trees agree there.

Each refusal is one line, `<path>:<line>: <sentence>`, or `<path>: <sentence>`
where the reader gives no line, the path from the repository's top. A passing
run prints one line for each work item read, or one line saying it judged
none and why.

Exit codes: 0 nothing refused · 1 a refusal, or something not read: a reader
that does not load, a record or a document that is no UTF-8 text, or a git
command that does not answer, each one line naming it. Never 0 over a record
it did not read.
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.normpath(os.path.join(HERE, "..", "..", "..", "lib"))
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.join(LIB, "sibling.py")
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(1) from None

console = sibling.load("lib/console.py")

# The readers, each as `lib/sibling.py#load` names it, loaded when the arm
# runs (`readers`), so the gate loads this file without them and a reader that
# does not load is this arm's failure, not the gate's refusal.
READERS = {
    "gitcmd": "lib/gitcmd.py",
    "optin": "lib/optin.py",
    "routing": "lib/routing.py",
    "gaps": "lib/gaps.py",
    "answerer": "lib/answerer.py",
    "closed": "lib/closed_row.py",
    "chain": "skills/code-review/scripts/chain_check.py",
    "path": "skills/code-review/scripts/run_path.py",
    "rules": "skills/settle/scripts/rule_changes.py",
}

NOT_LOADED = "{path} would not load ({why}), so no record was read"
NOT_TEXT = "cannot be read as UTF-8 text ({why})"
NO_DIFF = "git gave no diff against {base}, so no work item was judged"
JUDGED_NONE = "no work item is judged: {why}"
READ = "{item}: read, and nothing refused"
EMPTY_STATUS = (
    "phase {number}: `{record}` stands and the phase's `Status` cell is "
    "empty, where it names the commit that closed the phase"
)
NO_RECORD = (
    "phase {number}: the `Status` cell names {commit} and no `{record}` "
    "stands, which a phase a crafter built writes when it closes"
)
TO_ABSENT = "`{kind}`: its `to` is not in {place}{why}"
FROM_STANDS = "`remove`: the text its `from` quotes still stands in {place}"
SECTION_STANDS = "`remove`: the heading `{section}` still stands in {file}"
WOULD_WRITE = "; the build did not write it into the policy root"
BEFORE_PREFLIGHT = (
    "the row is spelt `{opening}`, so it closes before the preflight: its "
    "answerer takes the run and closes it with `agentic close-row`; where "
    "the phase's *Verified by* cell gives the run to a later act, it closes "
    "the row on `frame/plan.md` with `agentic close-row --record` and opens "
    "it again with `agentic open-row --answer later-act`; and where only a "
    "person can take the run, it closes the row on `frame/questions.md` with "
    "`agentic close-row --record`, as "
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
    "the real path* states"
)
UNRESOLVED = "{opening}: {why}, where the opening names {names}"
PHASE_NAMES = (
    "the phase of `{plan}` *Phases* whose *Verified by* cell gives the "
    "promise's run to a later act"
)
NO_PLAN = "the work item holds no `{plan}`"
NO_DESIGN = "the work item holds no `{design}`"
NO_PHASES = "`{plan}` holds no `## Phases` section"
NO_ROWS = "the `## Phases` table of `{plan}` holds no phase row"
NO_FRAME = (
    "the `Implementation` row reads `{answer}` and the work item holds no "
    "frame: {missing}"
)
PHASES_REFUSED = "the `## Phases` table of `{plan}` is not read: {why}"
NO_PHASE = "the `## Phases` table of `{plan}` holds no phase {number}"
CHECKS_NAMES = "the workflow file, from the repository's top, that runs the row's cases"
NOTHING_AT = "no file stands at `{path}`"
DIRECTORY_AT = "a directory, and no file, stands at `{path}`"
LEAVES = "`{path}` leaves the repository"
RAN_NAMES = "a commit of the work item's branch, which HEAD is or descends from"
NO_COMMIT = "git reads `{commit}` as no commit of this repository"
COMMITS = "git reads `{commit}` as more than one commit: {commits}"
OFF_BRANCH = "HEAD does not descend from `{commit}`, so the branch does not hold it"
COMMIT_UNREAD = "`{commit}` is not read, since git gave no answer: {line}"
RECORDED_NAMES = "a record of the work item, by its path from the work item's directory"
LEAVES_ITEM = "`{path}` leaves the work item's directory"
THE_MEMO = "`{path}` is the memo's own path, which records no closing of its rows"


class Unread(Exception):
    """Something the arm could not read, its one line the message."""


class Readers:
    """The loaded readers, one attribute for each key of `READERS`."""

    def __init__(self, modules):
        self.__dict__.update(modules)


def readers():
    """`Readers` for every module of `READERS`; `Unread` naming the first
    that does not load, an absent file among them, which `sibling.going_on`
    has `load` raise without its own sentence."""
    loaded = {}
    with sibling.going_on():
        for key, rel in READERS.items():
            try:
                loaded[key] = sibling.load(rel)
            except sibling.Absent as exc:
                raise Unread(
                    NOT_LOADED.format(path=rel, why=f"{exc.path} is absent")
                ) from None
            except (OSError, SyntaxError, ImportError, ValueError) as exc:
                raise Unread(NOT_LOADED.format(path=rel, why=exc)) from None
    return Readers(loaded)


def _text(path):
    """`(text, why)`: the UTF-8 text of the file at PATH with its line ends,
    `(None, None)` where no file stands there, and `(None, why)` where it
    cannot be read as UTF-8 text."""
    if not os.path.isfile(path):
        return None, None
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), None
    except (OSError, UnicodeDecodeError) as exc:
        return None, NOT_TEXT.format(why=" ".join(str(exc).split()))


def judged(r, root, base):
    """`(items, why)`: the `/`-joined directories of the work items the chain
    arm judges at ROOT against BASE whose `routing.md` git carries at HEAD, in
    order, and WHY the sentence `chain_check.py` gives where no declaration
    names the branch. Read by the chain check's own units, as its `_checked`
    reads them; `Unread` where git gives no diff."""
    chain = r.chain
    diff = chain.changed(root, base)
    if diff is None:
        raise Unread(NO_DIFF.format(base=base))
    paths, moved = diff
    work_items = f"{r.optin.HOME}/{r.optin.WORK_ITEMS}"
    own, why = chain.declared_for_this_branch(root, r.routing, work_items)
    declarations = set(own)
    for rel in chain.changed_routing(paths, moved, work_items):
        if rel in own or not chain.carried_by(root, base, rel):
            declarations.add(rel)
    items = [
        os.path.dirname(rel)
        for rel in sorted(declarations)
        if chain.read_record(root, rel) is not None
    ]
    return items, why


def memo(r, item, rel):
    """`[(path, line, sentence)]` for the closing memo of the work item at
    ITEM, `/`-joined REL from the repository's top: each sentence
    `lib/gaps.py#check_text` refuses it with, at its line or 0; [] where the
    item holds no memo."""
    path = f"{rel}/{r.optin.GAPS}"
    text, why = _text(os.path.join(item, r.optin.GAPS))
    if why:
        return [(path, 0, why)]
    if text is None:
        return []
    _open, _closed, errors = r.gaps.check_text(text)
    return [(path, line, said) for line, said in errors]


def answerers(r, root, item, rel):
    """`[(path, line, sentence)]` for the `Who must answer` cell of each open
    row of the closing memo of the work item at ITEM, `/`-joined REL, under
    ROOT, at the row's line: a cell `lib/answerer.py#read` reads no opening
    in, a cell spelt `before the preflight`, and a coordinate that does not
    resolve (`Coordinates`). Each open row the memo's reader gives is read,
    whatever else that reader refuses in the memo. [] where the item holds no
    memo or the memo no open row; a memo that is no UTF-8 text is `memo`'s
    refusal, and gives nothing here."""
    text, _why = _text(os.path.join(item, r.optin.GAPS))
    if text is None:
        return []
    rows, _closed, _errors = r.gaps.check_text(text)
    path = f"{rel}/{r.optin.GAPS}"
    resolve = Coordinates(r, root, item)
    out = []
    for line, _item, cell in rows:
        found = r.answerer.read(cell)
        if found is None:
            said = r.answerer.UNSPELT
        elif found.opening == r.answerer.BEFORE:
            said = BEFORE_PREFLIGHT.format(opening=found.opening)
        else:
            said = resolve(found)
        if said:
            out.append((path, line, said))
    return out


def _code(text):
    """TEXT as a code span, in double backticks where it holds one."""
    return f"`` {text} ``" if "`" in text else f"`{text}`"


class Coordinates:
    """The resolution of each coordinate of one work item's memo, at ITEM
    under ROOT, against `frame/plan.md` and the files of the tree. Called
    with an `Answerer`, it gives the sentence naming why its coordinate does
    not resolve, or None where it resolves or the opening carries none."""

    def __init__(self, r, root, item):
        self.r, self.root, self.item = r, root, item

    def __call__(self, found):
        a = self.r.answerer
        if found.opening == a.LATER_ACT:
            why, names = self.phase(found.coordinate), PHASE_NAMES
        elif found.opening == a.CHECKS:
            why, names = self.workflow(found.coordinate), CHECKS_NAMES
        else:
            return None
        if not why:
            return None
        return UNRESOLVED.format(
            opening=_code(a.spelt(found.opening, found.coordinate)),
            why=why,
            names=names.format(plan=self.r.optin.PLAN),
        )

    def _file(self, rel):
        """`(text, why)` of the work item's record REL, as `_text` reads it."""
        return _text(os.path.join(self.item, *rel.split("/")))

    def phase(self, number):
        """Why `a later act, phase NUMBER` does not resolve, or None."""
        path = self.r.path
        rel = self.r.optin.PLAN
        text, why = self._file(rel)
        if why:
            return f"`{rel}` {why}"
        if text is None:
            return NO_PLAN.format(plan=rel)
        notes = []
        found, _judgments = path._plan(self.item, notes)
        if found is None:
            said = notes[0] if notes else "not read"
            head = f"{rel}: "
            said = said[len(head) :] if said.startswith(head) else said
            return PHASES_REFUSED.format(plan=rel, why=said)
        if not path.READER.sections(path.READER.readable(text), path.PLAN_PHASES):
            return NO_PHASES.format(plan=rel)
        if int(number) not in found:
            return NO_PHASE.format(plan=rel, number=number)
        return None

    def workflow(self, rel):
        """Why `the pull request checks, `REL`` does not resolve, or None:
        where no file stands at REL under the repository's top."""
        gitcmd = self.r.gitcmd
        target = os.path.normpath(gitcmd.under_root(self.root, rel))
        rooted = rel.startswith(("/", "\\")) or os.path.splitdrive(rel)[0]
        leaves = rooted or not gitcmd.inside(
            os.path.realpath(target), os.path.realpath(self.root)
        )
        if leaves:
            return LEAVES.format(path=rel)
        if os.path.isdir(target):
            return DIRECTORY_AT.format(path=rel)
        if not os.path.isfile(target):
            return NOTHING_AT.format(path=rel)
        return None


def closings(r, root, item, rel):
    """`[(path, line, sentence)]` for the second cell of each closed row of
    the closing memo of the work item at ITEM, `/`-joined REL, under ROOT,
    at the row's line: a cell `lib/closed_row.py#read` reads no opening in,
    and a coordinate that does not resolve (`Closings`). Each closed row the
    memo's reader gives is read, whatever else that reader refuses in the
    memo. [] where the item holds no memo or the memo no closed row; a memo
    that is no UTF-8 text is `memo`'s refusal, and gives nothing here."""
    text, _why = _text(os.path.join(item, r.optin.GAPS))
    if text is None:
        return []
    _open, rows, _errors = r.gaps.check_text(text)
    path = f"{rel}/{r.optin.GAPS}"
    resolve = Closings(r, root, item)
    out = []
    for line, _item, cell in rows:
        found = r.closed.read(cell)
        said = r.closed.UNSPELT if found is None else resolve(found)
        if said:
            out.append((path, line, said))
    return out


class Closings:
    """The resolution of each coordinate of a closed row of one work item's
    memo, at ITEM under ROOT: a run's commit against git, and a record's
    path against the work item's directory. Called with a `Closing`, it
    gives the sentence naming why its coordinate does not resolve, or None
    where it resolves."""

    def __init__(self, r, root, item):
        self.r, self.root, self.item = r, root, item

    def __call__(self, found):
        c = self.r.closed
        if found.opening == c.RAN:
            why, names = self.commit(found.commit), RAN_NAMES
        else:
            why, names = self.record(found.path), RECORDED_NAMES
        if not why:
            return None
        return UNRESOLVED.format(opening=_code(c.spelt(found)), why=why, names=names)

    def commit(self, name):
        """Why the commit NAME does not resolve, or None: git reads it as one
        commit that HEAD is or descends from. A git command that gives no
        answer, or exits with a code that is no answer, names NAME as not
        read."""
        gitcmd = self.r.gitcmd
        try:
            done = gitcmd.git(
                self.root, "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}"
            )
            if done.returncode == 1:
                commits = self.commits(name)
                if len(commits) > 1:
                    listed = ", ".join(f"`{full}`" for full in commits)
                    return COMMITS.format(commit=name, commits=listed)
                return NO_COMMIT.format(commit=name)
            if done.returncode:
                raise gitcmd.Exited(["git", "rev-parse"], done.returncode, done.stderr)
            full = done.stdout.strip()
            done = gitcmd.git(self.root, "merge-base", "--is-ancestor", full, "HEAD")
            if done.returncode == 1:
                return OFF_BRANCH.format(commit=name)
            if done.returncode:
                raise gitcmd.Exited(["git", "merge-base"], done.returncode, done.stderr)
        except gitcmd.Failed as unanswered:
            return COMMIT_UNREAD.format(commit=name, line=unanswered.line)
        return None

    def commits(self, name):
        """The full names of the commits whose names open with NAME, in
        git's order: `rev-parse --disambiguate` lists every object NAME
        opens, and `cat-file --batch-check` reads the type of each."""
        gitcmd = self.r.gitcmd
        listed = gitcmd.git(
            self.root, "rev-parse", f"--disambiguate={name}", check=True
        ).stdout.split()
        if not listed:
            return []
        types = gitcmd.git(
            self.root,
            "cat-file",
            "--batch-check=%(objectname) %(objecttype)",
            given="".join(f"{full}\n" for full in listed),
            check=True,
        ).stdout.split("\n")
        return [line.split(" ")[0] for line in types if line.endswith(" commit")]

    def record(self, rel):
        """Why `recorded in `REL`` does not resolve, or None: where REL
        leaves the work item's directory, is the memo's own path, or holds a
        directory or nothing."""
        gitcmd = self.r.gitcmd
        target = os.path.normpath(gitcmd.under_root(self.item, rel))
        rooted = rel.startswith(("/", "\\")) or os.path.splitdrive(rel)[0]
        real = os.path.realpath(target)
        if rooted or not gitcmd.inside(real, os.path.realpath(self.item)):
            return LEAVES_ITEM.format(path=rel)
        memo = os.path.join(self.item, self.r.optin.GAPS)
        # `realpath` resolves `..` and links, and `normcase` folds case on
        # Windows alone; a file system that folds case on macOS opens the
        # memo by another case too, which only its own answer tells.
        if os.path.normcase(real) == os.path.normcase(os.path.realpath(memo)) or (
            os.path.isfile(target)
            and os.path.isfile(memo)
            and os.path.samefile(target, memo)
        ):
            return THE_MEMO.format(path=rel)
        if os.path.isdir(target):
            return DIRECTORY_AT.format(path=rel)
        if not os.path.isfile(target):
            return NOTHING_AT.format(path=rel)
        return None


def phases(r, item, rel):
    """`[(path, line, sentence)]` for the `## Phases` table of the work item
    at ITEM, `/`-joined REL: the sentence `run_path.py#_plan` refuses the
    table with, or, where it reads, each phase whose record stands while its
    `Status` cell is empty, and under an `Implementation` row reading
    `crafter`, each whose cell names a commit while no record stands. []
    where the item holds no plan or the plan no such section."""
    plan = f"{rel}/{r.optin.PLAN}"
    notes = []
    found, _judgments = r.path._plan(item, notes)
    if found is None:
        said = notes[0] if notes else "not read"
        head = f"{r.optin.PLAN}: "
        return [(plan, 0, said[len(head) :] if said.startswith(head) else said)]
    text, why = _text(os.path.join(item, r.routing.FILENAME))
    if why:
        return [(f"{rel}/{r.routing.FILENAME}", 0, why)]
    declared = r.routing.parse(text) if text is not None else None
    crafter = bool(declared) and declared["implementation"] == r.routing.BY_CRAFTER
    out = []
    for number in sorted(found):
        status = found[number][0].strip()
        record = f"{r.optin.PHASES}/phase-{number}.md"
        stands = os.path.isfile(os.path.join(item, *record.split("/")))
        if stands and not status:
            out.append((plan, 0, EMPTY_STATUS.format(number=number, record=record)))
        elif crafter and not stands and r.path.COMMIT_CELL.fullmatch(status):
            said = NO_RECORD.format(number=number, commit=status, record=record)
            out.append((plan, 0, said))
    return out


def frames(r, item, rel):
    """`[(path, 0, sentence)]` for the work item at ITEM, `/`-joined REL,
    whose `routing.md`'s `Implementation` row reads `crafter` as
    `lib/routing.py#parse` reads it and which holds no frame: one line, at the
    work item's `routing.md`, naming the row and each thing that is missing:
    `frame/design.md`, `frame/plan.md`, the plan's `## Phases` section, or a
    phase row in its table, as `run_path.py#_plan` reads the table. [] for
    any other answer, or none, for a `routing.md` or a plan that is no UTF-8
    text, and for a table that reader refuses: `phases` names each of those."""
    text, why = _text(os.path.join(item, r.routing.FILENAME))
    declared = r.routing.parse(text) if text is not None and not why else None
    if not declared or declared["implementation"] != r.routing.BY_CRAFTER:
        return []
    missing = []
    design = r.optin.DESIGN
    if not os.path.isfile(os.path.join(item, *design.split("/"))):
        missing.append(NO_DESIGN.format(design=design))
    plan = r.optin.PLAN
    plan_text, why = _text(os.path.join(item, *plan.split("/")))
    if why:
        return []
    if plan_text is None:
        missing.append(NO_PLAN.format(plan=plan))
    else:
        found, _judgments = r.path._plan(item, [])
        if found is None:
            return []
        path = r.path
        if not path.READER.sections(path.READER.readable(plan_text), path.PLAN_PHASES):
            missing.append(NO_PHASES.format(plan=plan))
        elif not found:
            missing.append(NO_ROWS.format(plan=plan))
    if not missing:
        return []
    said = NO_FRAME.format(answer=r.routing.BY_CRAFTER, missing="; ".join(missing))
    return [(f"{rel}/{r.routing.FILENAME}", 0, said)]


def rule_changes(r, root, item, rel):
    """`[(path, line, sentence)]` for the `## Rule changes` operations of the
    work item at ITEM, `/`-joined REL, under ROOT, that the document does not
    hold as the operation states it: each at its line in the design, naming
    its document and section and which fact holds. [] where the item holds no
    design, or its section is absent, the no-change block, or refused by the
    parser."""
    design = f"{rel}/{r.optin.DESIGN}"
    text, why = _text(os.path.join(item, *r.optin.DESIGN.split("/")))
    if why:
        return [(design, 0, why)]
    if text is None:
        return []
    parsed = r.rules.parse(text, r.chain.policy_root(root))
    # None for no section; [] for the no-change block and for a section the
    # parser refuses, with its errors, which are the chain arm's.
    if not parsed.ops:
        return []
    out = []
    for op in parsed.ops:
        doc, why = _text(r.gitcmd.under_root(root, op.file))
        if why:
            out.append((design, op.line, f"`{op.file}` {why}"))
            continue
        said = _unwritten(r, doc, op)
        if said:
            out.append((design, op.line, said + WOULD_WRITE))
    return out


def reading(text, op, rules):
    """`[(field, found)]`: whether OP's `from` and its `to` are in the lines
    its place spans in TEXT, the document it names as the caller holds it,
    None where it is not there. Where the place is not there, neither is.
    `rules` is `rule_changes.py`, which finds the lines and the pattern."""
    span, _ = rules.section_lines(text, op.section)
    region = ""
    if span:
        lines = rules.blocks().gfm_lines(text)
        region = "\n".join(lines[span[0] - 1 : span[1]])
    return [
        (field, bool(span) and bool(rules.pattern(value).search(region)))
        for field, value in (("from", op.old), ("to", op.new))
        if value
    ]


def _unwritten(r, doc, op):
    """The sentence naming what of OP the document text DOC, None where it
    is not in the tree, does not hold, or None where it holds it."""
    place = f"`{op.file}` section `{op.section}`" if op.section else f"`{op.file}`"
    found = dict(reading(doc, op, r.rules))
    if op.kind in ("add", "change"):
        if found.get("to"):
            return None
        span, why = r.rules.section_lines(doc, op.section)
        return TO_ABSENT.format(
            kind=op.kind, place=place, why="" if span else f": {why}"
        )
    if op.old is not None:
        return FROM_STANDS.format(place=place) if found.get("from") else None
    if doc is None:
        return None
    marks = r.rules.headings(r.rules.blocks().gfm_lines(doc))
    if any(heading == op.section for _n, _level, heading in marks):
        return SECTION_STANDS.format(section=op.section, file=op.file)
    return None


def _line(path, line, said):
    return f"{path}:{line}: {said}" if line else f"{path}: {said}"


def main(argv=None):
    """The arm. Returns the exit code."""
    ap = argparse.ArgumentParser(
        prog="gate_records.py",
        description="The records arm of `agentic gate`: refuses a record of a "
        "judged work item that its own reader refuses, and a rule change the "
        "tree does not hold.",
    )
    ap.add_argument("--base", required=True, help="the resolved base commit")
    ap.add_argument("--root", default=".", help="the repository (default: cwd)")
    args = ap.parse_args(argv)
    try:
        r = readers()
    except Unread as exc:
        print(str(exc))
        return 1
    try:
        root = r.optin.toplevel(os.path.abspath(args.root))
        if not root:
            raise Unread(f"{args.root} is not in a git repository")
        with r.gitcmd.one_run():
            items, why = judged(r, root, args.base)
            refused = []
            for rel in items:
                item = r.gitcmd.under_root(root, rel)
                found = memo(r, item, rel)
                found += answerers(r, root, item, rel)
                found += closings(r, root, item, rel)
                found += phases(r, item, rel)
                found += frames(r, item, rel)
                found += rule_changes(r, root, item, rel)
                refused += found
                if not found:
                    print(READ.format(item=rel))
    except Unread as exc:
        print(str(exc))
        return 1
    except r.gitcmd.Failed as unanswered:
        print(unanswered.line)
        return 1
    if not items:
        print(JUDGED_NONE.format(why=why))
    for path, line, said in refused:
        print(_line(path, line, said))
    return 1 if refused else 0


if __name__ == "__main__":
    # A record in another language must not meet a console's code page.
    console.to_utf8()
    sys.exit(main())
