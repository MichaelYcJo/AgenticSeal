#!/usr/bin/env python3
"""The records arm of `agentic gate`: the records of each work item the chain
arm judges, refused where the reader the plugin already acts on refuses them,
or where they state a fact the tree does not hold.

  gate_records.py --base <commit> [--root DIR]

`skills/verify/scripts/broad_gate.py` runs it as an arm of the preflight and
of the broad run, with the base the gate resolved, so the orchestrator meets a
refusal before it spawns the inspector and the broad run asks again. The
inspector runs it too, at the commit it audits (`agents/inspector.md` *Order of
work*, step 4), since a repair of the records after the gate's run reaches the
inspector with no gate before it. It writes nothing. The reads, each through the reader named:

  memo          `gaps.md`'s `## Not verified`, through `lib/gaps.py#check_text`,
                the reader of `agentic unverified` and `agentic settle`: each
                sentence the reader refuses the memo with is a refusal at its
                line. A row whose first word looks like `closed` and is not
                it is an open row there, and nothing here
  phases        `frame/plan.md`'s `## Phases` table, through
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
  rule changes  each operation of `frame/design.md`'s `## Rule changes`,
                parsed by `skills/settle/scripts/rule_changes.py#parse`, read
                against its document in the working tree by
                `skills/settle/scripts/settle.py#reading`, the reading of
                `agentic settle`'s dry run: an `add` or a `change` whose `to`
                is not in its section, a `remove` whose `from` text is still
                in its section, and a `remove` with no `from` whose section's
                heading still stands. Each operation is read against the tree
                alone, so an operation whose `to` a later operation of the
                same design rewrites is refused. A section that does not
                parse is the chain arm's, and gives nothing here

A work item with no `gaps.md`, no `frame/plan.md` or no `## Phases` section in
it, or no `frame/design.md` or no `## Rule changes` section in it, is not read
for that part. The work items are the ones `chain_check.py` judges, found by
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
    "chain": "skills/code-review/scripts/chain_check.py",
    "path": "skills/code-review/scripts/run_path.py",
    "rules": "skills/settle/scripts/rule_changes.py",
    "settle": "skills/settle/scripts/settle.py",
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
WOULD_WRITE = "; `agentic settle`'s dry run would still write it"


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


def rule_changes(r, root, item, rel):
    """`[(path, line, sentence)]` for the `## Rule changes` operations of the
    work item at ITEM, `/`-joined REL, under ROOT, that `agentic settle`'s dry
    run would still write: each at its line in the design, naming its
    document and section and which fact holds. [] where the item holds no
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


def _unwritten(r, doc, op):
    """The sentence naming what of OP the document text DOC, None where it
    is not in the tree, does not hold, or None where it holds it."""
    place = f"`{op.file}` section `{op.section}`" if op.section else f"`{op.file}`"
    found = dict(r.settle.reading(doc, op, r.rules))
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
                found += phases(r, item, rel)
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
