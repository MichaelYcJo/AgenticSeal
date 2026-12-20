"""Shared reader: which way did this work item say it was going?

The routing answer -- review chain or straight to the PR -- is given before the
first edit, and this module reads it back. Without a declaration, the route
could only be guessed from the absence of a review mark, and a mark only
exists after a review passes.

A declaration lives at `agentory/threads/<work-item-id>/routing.md` and is committed.
Committed is the load-bearing part: the check moves to the pull request, and CI
sees only what is in the tree; nothing under the git directory travels there.

Beside the work item rather than at the root's top level, because a work item
begins and ends in one directory and routing is its first fact. It also gives
the work below the SDD ladder somewhere to exist: those items write no
`frame/design.md`, so without it they would leave no trace anywhere, and they
are most of what the pull request's check sees.

Loaded by the pull request's check and by every script that reads a
declaration, rather than copied into each -- the same reason `optin.py`
gives for being a module: divergent copies is how half of them keep the old
answer.

Everything here fails toward "no declaration". A file that cannot be read is
not an answer somebody gave, so the pull request's check reads its branch as
undeclared. Silence would make a corrupt file into the standing waiver
`docs/running/the-review-and-parity-arms.md` refuses to build.

The optional rows are exceptions and none of them is a loophole. Nothing decides
a commit on `Implementation`, `Planning`, `Automation` or `Merge` -- see
`parse()` for why an absent or unreadable answer in any of them reads as
unanswered instead of taking the whole declaration down with it.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd
import optin

try:
    import blocks
except ImportError as missing:
    # `lib/config.py` raises the same sentence for the same reason: this is
    # a module gates and scripts import, and a script that loads it through
    # `lib/sibling.py` (`chain_check.py`) catches the error.
    raise ImportError(
        "cannot read "
        + os.path.join(os.path.dirname(os.path.abspath(__file__)), "blocks.py")
        + ", and it is the walk this reader reads routing.md through, which "
        "tells a live row from one quoted in a fence or parked in a comment. "
        "This file ships beside it under `lib/`; a copy of one taken on its "
        "own is not a plugin"
    ) from missing

try:
    import tables
except ImportError as missing:
    # The same sentence as the walk's above, for the file that splits a row
    # into its cells as cmark-gfm does.
    raise ImportError(
        "cannot read "
        + os.path.join(os.path.dirname(os.path.abspath(__file__)), "tables.py")
        + ", and it is the row splitter this reader reads routing.md's cells "
        "through, which reads an escaped pipe as one literal pipe. "
        "This file ships beside it under `lib/`; a copy of one taken on its "
        "own is not a plugin"
    ) from missing

REVIEW = "Review"
DESTINATION = "Destination"
BRANCH = "Branch"
IMPLEMENTATION = "Implementation"
PLANNING = "Planning"

CHAIN = "through the review chain"
DIRECT = "straight to the PR"
REVIEW_ANSWERS = (CHAIN, DIRECT)

OPEN_PR = "open the pull request"
STOP_BEFORE_PR = "stop before the pull request"
DESTINATION_ANSWERS = (OPEN_PR, STOP_BEFORE_PR)

BY_CRAFTER = "crafter"
BY_SESSION = "the session"
IMPLEMENTATION_ANSWERS = (BY_CRAFTER, BY_SESSION)

# The fourth axis. `BY_SESSION` is reused rather than aliased under a second
# name: one string, one vocabulary, and a second spelling of it is the shape
# that lets the two drift a release later.
BY_FRAMER = "framer"
PLANNING_ANSWERS = (BY_FRAMER, BY_SESSION)

# The fifth row, and the first that is not a party. The other four each name
# somebody who does or does not run; this one names a property of the RUN --
# whether it may come back and ask. A reader six months later asks that about a
# work item, and this row is where the answer stands.
#
# `no` is not "a person did it by hand". It is "this run may stop to ask", which
# is the half a label cannot say and the half a reader gets wrong.
#
# The pull request's check decides nothing on it: it is a record the
# orchestrator reads (`docs/running/the-run.md` *The run*). The plugin's
# `PreToolUse` hook, `hooks/ask-under-automation.py`, reads the row through
# `own_declarations`, and refuses an `AskUserQuestion` call while the row of
# the work item checked out where the call is made does not read `no`, an
# absent or unreadable row among them, except where that work item's
# `inspection.md` is cleared at HEAD, since its run has ended. For a session
# marked by `hooks/spawn-marks-orchestrator.py` it reads the other worktrees
# of the clone too (`lib/worktree_runs.py`), keeping a work item whose
# `routing.md` holds the orchestrator's answer line once
# (`orchestrator_lines`).
AUTOMATION = "Automation"
AUTOMATION_YES = "yes"
AUTOMATION_NO = "no"
AUTOMATION_ANSWERS = (AUTOMATION_YES, AUTOMATION_NO)

# The sixth row, and the second that is not a party who runs: it records
# whether the person delegated, at the outset, the merge of this work item's
# pull request into the release branch. `the orchestrator` is that
# delegation, and `the person` keeps the merge the person's, as an absent or
# unreadable row does: a permission is not granted on a default.
#
# The pull request's check decides nothing on it: the row is read at the
# merge, by `agentic pr-merge` (`skills/code-review/scripts/pr_merge.py`),
# which takes the work item checked out where it runs from
# `own_declarations` and reads its `routing.md` as git carries it at HEAD.
# It merges only where that row reads `the orchestrator`, and never into
# the repository's default branch, whatever the row reads. Where no
# declaration names the branch checked out, it reads the `routing.md` files
# the release brought, those git carries at HEAD and not at the merge base
# with the default branch, and the pull request that moves the version alone
# merges only where each reads `the orchestrator`.
MERGE = "Merge"
MERGE_ORCHESTRATOR = "the orchestrator"
MERGE_PERSON = "the person"
MERGE_ANSWERS = (MERGE_ORCHESTRATOR, MERGE_PERSON)

FILENAME = "routing.md"

# The line the orchestrator writes under `agentic`, in the one spelling
# `templates/records/sdd-routing.md` gives it with `the orchestrator` for
# `<who>`: `<date>` is one run of characters that holds no white space.
# `orchestrator_lines` counts it, and a declaration that holds it once is
# one the orchestrator answered.
ANSWERED = re.compile(r"Answered (\S+) by the orchestrator, before the first edit\.")


def orchestrator_lines(text):
    """`(exact, near)` for the declaration TEXT: how many of the lines
    `shown` reads are `ANSWERED` whole, and the lines that open with
    `Answered`, hold `orchestrator` in any case and are not that line.

    A declaration was answered by the orchestrator where `exact` is 1. It
    was not where `exact` is 0 or more than 1, which is the rule
    `config_value` gives a label written twice. A line in `near` is one a
    reader of this module does not read as the answer, whatever it meant;
    whether it meant the orchestrator's answer is the judgment of the party
    that reads it named, so nothing here decides on it. `shown` hides what
    a renderer hides, so a line quoted in a fence or parked in a comment is
    neither."""
    exact, near = 0, []
    for _index, line in shown(blocks.gfm_lines(text)):
        if ANSWERED.fullmatch(line):
            exact += 1
        elif line.startswith("Answered") and "orchestrator" in line.lower():
            near.append(line)
    return exact, near


def orchestrator_answer(path):
    """`orchestrator_lines` of the `routing.md` at PATH, or `(0, [])` where
    it cannot be read or decoded: a file nobody can read answers nothing.
    `lib/worktree_runs.py` reads each other worktree's declaration through
    it."""
    try:
        with open(path, encoding="utf-8") as f:
            return orchestrator_lines(f.read())
    except (OSError, UnicodeDecodeError):
        return 0, []


def shown(lines):
    """[(index, line)] for each of LINES `table_rows` reads, ending removed.

    The walk's hidden lines are left out, and only those: where it is not
    sure, this reader's base reading stands, and that reading hides
    nothing. So on every line the answer is either the base reading or a
    renderer's, which `tests/lib/test_routing.py`'s `Test_module`
    holds over a generated corpus.

    LINES are the file's lines as GFM ends them, which `table_rows` takes
    from `blocks.gfm_lines`: a `<!--` after a U+2028 or a form feed, which
    `str.splitlines` breaks at, stays mid-line and hides nothing a renderer
    shows (`lib/tables.py#hidden_lines` says more).
    """
    hidden = blocks.walk(lines).hidden()
    return [
        (index, raw.rstrip("\r\n"))
        for index, raw in enumerate(lines)
        if index not in hidden
    ]


def table_rows(text):
    """Every markdown table row of two cells or more, as (label, value), its
    first two cells.

    **A row is split as cmark-gfm splits it** (`lib/tables.py#table_cells`):
    an escaped pipe is one literal pipe in its cell, a row whose closing pipe
    is left off is a row, and a line four spaces in is code. The delimiter
    row (`tables.DELIMITER_ROW`) is no row.

    Unknown labels are left in rather than filtered: a reader that drops what
    it does not recognise cannot gain a third axis later without the older
    readers silently ignoring it. The caller decides what it needs.

    **A row a renderer does not show is not a row.** Otherwise an example
    quoted in a fenced block below the table, or an answer somebody parked
    in an HTML comment, would be a second row of its label, and a label
    written twice has no value at all.
    `shown` below is what this walks, and it hides exactly the lines
    `lib/blocks.py` is sure a renderer hides: inside a fenced
    block or a comment block that begins its line, where either closes.
    Every other line is read by the base reading, so a fence or a `<!--`
    nobody closed hides nothing, and a declaration below one reads.
    A file whose only table is hidden is not a declaration, the direction
    this module fails in.
    """
    rows = []
    for _index, line in shown(blocks.gfm_lines(text)):
        if tables.DELIMITER_ROW.match(line):
            continue
        cells = tables.table_cells(line)
        if cells is None or len(cells) < 2:
            continue
        rows.append((cells[0], cells[1]))
    return rows


def parse(text):
    """One declaration, or None when the text is not one.

    Strict on the two answer vocabularies and on the branch being named. A
    tolerant read here would turn prose that merely mentions the review chain
    into a waiver -- the same failure `has_marker` avoids by refusing to read a
    marker out of a commit message.

    `Implementation` and `Planning` are the third and fourth axes and they are
    read on DIFFERENT terms: both are optional, and an answer outside either
    vocabulary reads as unanswered rather than as "this file is not a
    declaration". Both halves of that are forced by what already exists. Every
    declaration written before an axis was added has no such row, and a
    required row would turn each of them into no declaration -- the pull
    request's check would read a branch whose answer is committed in the tree
    as undeclared. The strict spelling below is deliberate for the first two,
    because a wrong answer there decides whether a reviewer sees the work.
    `Planning`'s one reader is `chain_check.py`, which reads a `framer` answer
    against the frame's mark, and `Implementation`'s one script reader is
    `agentic gate`'s records arm, which refuses a phase a declared `crafter`
    closed with a commit and no record
    (`skills/verify/scripts/gate_records.py`), and the inspector reads it at
    `agents/inspector.md` step 4. So a wrong answer here is read
    against a record the run left, where a wrong answer above decides what the
    pull request owes. That is why
    the rows are optional rather than lenient, and it is also the asymmetry to
    know about: a backticked or capitalised answer is rejected loudly in the
    first two, because the file reads as no declaration, and silently here.
    `templates/records/sdd-routing.md` is the only spelling a
    session should copy, and a test parses that file so it cannot drift.

    The two optional rows are read independently of each other. One answered
    and one absent is a common state -- a declaration written before the
    `Planning` row existed has `Implementation` alone -- so neither may stand
    in for the other.

    `Automation` is the fifth row and it is read on the same looser terms, for
    the same reason one step further along: the pull request's check decides
    nothing on it, and the plugin's `PreToolUse` hook lets the session's
    question through only where the row reads `no` or the work item's
    `inspection.md` is cleared at HEAD, so an absent or unreadable row reads
    as never asked and that hook refuses on it as on a `yes`. A required row
    would turn every declaration committed without it into "not a declaration",
    and the pull request's check would read every branch that already
    answered as undeclared.

    `Merge` is the sixth row and it is read on `Automation`'s terms: the
    pull request's check decides nothing on it, and its one reader,
    `agentic pr-merge`, merges only where it reads `the orchestrator`, so an
    absent or unreadable row reads as never asked and that command refuses
    on it as on `the person`. Every declaration committed before the row
    existed holds none, and reads as the merge left to the person.

    **What it reads is `table_rows`', which skips a row a renderer does not
    show**: a table wholly inside a fenced block, or inside a comment
    block that closes, is no declaration, as any `routing.md` that does not
    parse is. A fence or a `<!--` nobody closed
    above the table is not a block at all, so that declaration still reads.

    **A label written twice has no value**, the rule
    `lib/config.py#config_value` gives every `agentory/config.json` key: taking
    the last row would let a second `Review` row below the first answer for
    it, with nothing saying there were two. A strict label doubled --
    `Review`, `Destination`, `Branch` -- makes the file no declaration, as
    any file that will not parse is; an optional label doubled is
    unanswered, on the terms above.
    """
    rows = table_rows(text)
    counts = {}
    for label, _value in rows:
        counts[label] = counts.get(label, 0) + 1
    found = {label: value for label, value in rows if counts[label] == 1}
    review = found.get(REVIEW)
    destination = found.get(DESTINATION)
    branch = found.get(BRANCH)
    implementation = found.get(IMPLEMENTATION)
    planning = found.get(PLANNING)
    automation = found.get(AUTOMATION)
    merge = found.get(MERGE)
    if review not in REVIEW_ANSWERS:
        return None
    if destination not in DESTINATION_ANSWERS:
        return None
    if not branch:
        return None
    return {
        "review": review,
        "destination": destination,
        "branch": branch,
        # One value for "no row" and for "a row nobody can read". They must not
        # diverge: a reader that told them apart would have to decide what to
        # do about an unreadable one, and the only honest answer is the same
        # nothing it does for an absent one.
        "implementation": (
            implementation if implementation in IMPLEMENTATION_ANSWERS else None
        ),
        "planning": planning if planning in PLANNING_ANSWERS else None,
        # Absent and unreadable collapse here too, and for `Automation` the
        # collapse carries a meaning the other rows do not have: a question
        # that IS asked always writes one of the two values, so `None` means
        # the question was never put to anybody. A chosen `no` and a question
        # nobody read are not the same fact, which is the whole reason the
        # unchecked half is a VALUE rather than an absence.
        "automation": automation if automation in AUTOMATION_ANSWERS else None,
        # Absent and unreadable collapse here as well, and both read as the
        # merge left to the person, which is what a merge nobody delegated
        # is. `agentic pr-merge` names the value of an unreadable row from
        # `table_rows` when it refuses on it.
        "merge": merge if merge in MERGE_ANSWERS else None,
    }


# The prefix of the full ref `current_branch` and `own_declarations` read as
# a branch; a detached `HEAD` prints `HEAD`, which names none.
BRANCH_REF = "refs/heads/"


def current_branch(cwd):
    """The checked-out branch, or "" when detached, unreadable or where git
    did not answer.

    The branch is read as `own_declarations` reads it: the full ref of
    `HEAD`, kept only under `BRANCH_REF`, with that prefix stripped.
    `--abbrev-ref` is not asked, because it prints `heads/<name>` where a
    tag shares the branch's name. A detached HEAD matches no declaration:
    `--symbolic-full-name` prints `HEAD` there, which is under no
    `BRANCH_REF`. That is the correct direction: nothing on a detached HEAD
    is the work item a branch was declared for.
    """
    try:
        out = gitcmd.git(cwd or ".", "rev-parse", "--symbolic-full-name", "HEAD")
    except gitcmd.Failed:
        return ""
    ref = out.stdout.strip() if out.returncode == 0 else ""
    return ref[len(BRANCH_REF) :] if ref.startswith(BRANCH_REF) else ""


def read_declaration(path):
    """`parse` of the `routing.md` at PATH, or None where the file cannot be
    read or decoded. `declarations` reads each work item's file through it,
    and `settle.py` reads one in a records directory `--from` names."""
    try:
        with open(path, encoding="utf-8") as f:
            return parse(f.read())
    except (OSError, UnicodeDecodeError):
        # `UnicodeDecodeError` is a `ValueError`, not an `OSError`, and it
        # is named rather than its parent: `parse()` is pure string work
        # today, so a `ValueError` reaching here later would be a defect in
        # it, and swallowing that as "no declaration" is how a gate goes
        # quiet for a reason nobody wrote down. A
        # declaration that is not valid UTF-8 would raise out of
        # `declarations()` into the check that read it, which then decides
        # nothing on the branch. The module docstring says everything
        # here fails toward "no declaration"; a file nobody can decode is
        # not an answer somebody gave, so it reads as none and its branch
        # reads as undeclared. `chain_check.py` catches both when it reads
        # the event payload, for the same reason.
        return None


def declarations(root):
    """Every readable declaration under `root`, as (path, parsed) pairs.

    One per work-item directory. Nothing here reads the directory name: the id
    orders the directories and names the work, but which declaration APPLIES is
    settled by the branch it names, not by its position in a sort.

    `root` is the repository root; the work items are under whichever `agentory/`
    `optin.home_at` finds for it, and a repository with none has no
    declarations — the same silence as an `agentory/threads/` that is not there.
    """
    home = optin.home_at(root)
    if not home:
        return []
    where = os.path.join(home, optin.WORK_ITEMS)
    try:
        names = sorted(os.listdir(where))
    except OSError:
        return []
    out = []
    for name in names:
        path = os.path.join(where, name, FILENAME)
        parsed = read_declaration(path)
        if parsed:
            out.append((path, parsed))
    return out


def item_dir(root, branch):
    """The work-item directory the declaration for `branch` lives in, or "".

    This is what makes a review round writable before a pull request exists.
    The round records live two levels down, in `trail/rounds/`, so whatever resolves
    the declaration resolves them too, and the branch is the only key
    available at the moment a round closes.

    Two declarations naming one branch resolve to nothing here: that is not
    an answer. Declarations accumulate over a repository's life, and a
    branch-less match would let the first work item ever declared answer for
    every branch after it.
    """
    if not root or not branch:
        return ""
    matching = [path for path, d in declarations(root) if d["branch"] == branch]
    return os.path.dirname(matching[0]) if len(matching) == 1 else ""


def own_declarations(cwd):
    """The declarations of the run the worktree CWD stands in makes, as
    `declarations` gives them: (path, parsed) pairs.

    **A declaration is read where the branch it names is the one checked
    out in that worktree**, and no other worktree's; `lib/worktree_runs.py`
    reads the other worktrees of the clone the same way, for a session
    that has spawned one of the plugin's agents. The orchestrator makes
    the work item's branch with `git switch`
    (`skills/implement/orchestration.md` *Orchestrator: the order inside a
    ticket* step 1), so that branch names the run of the session working
    there, and a parallel session in another worktree of the repository
    makes a run of its own. A work item's directory outlives its run until
    the settle after its release, so the directory's presence says nothing
    about whether its run goes on: a released item's `Automation` row still
    reads what its run answered, and it is read only from a worktree that
    still has its branch checked out. The hook drops a work item whose
    `inspection.md` is cleared at HEAD, since its run has ended. A worktree
    left on the branch of a run that ended without such an inspection keeps
    reading it until another branch is checked out there, which the hook's
    refusal says, and that is the cost of reading git rather than a guess.

    One `git rev-parse --show-toplevel --symbolic-full-name HEAD` in CWD
    gives the worktree's top directory, whose root `declarations` reads, and
    the full ref checked out there. `[]` where CWD is empty, where git does
    not start or does not finish (`gitcmd.Failed`, a `SystemExit` a bare
    `except Exception` does not catch), exits non-zero or prints fewer than
    two lines, and where `HEAD` names no branch.
    `hooks/ask-under-automation.py` reads it.
    """
    if not cwd:
        return []
    try:
        done = gitcmd.git(
            cwd, "rev-parse", "--show-toplevel", "--symbolic-full-name", "HEAD"
        )
    except gitcmd.Failed:
        return []
    if done.returncode:
        return []
    lines = done.stdout.split("\n")
    if len(lines) < 2 or not lines[1].startswith(BRANCH_REF):
        return []
    branch = lines[1][len(BRANCH_REF) :]
    # `normpath` on git's answer, as `optin.home_paths` does: git prints the
    # top directory with `/` on Windows, and `declarations` joins the
    # records' path onto it with `\`, which would spell one path two ways.
    top = os.path.normpath(lines[0])
    return [
        (path, parsed)
        for path, parsed in declarations(top)
        if parsed["branch"] == branch
    ]


ROUND_RE = re.compile(r"round-(\d+)\.md")

# The subdirectory the records live in, under the work item, `/`-joined.
ROUNDS_DIR = optin.ROUNDS


def round_number(name):
    """The N in `round-N.md`, or None when the name is not one.

    The one place the ordering rule lives: `skills/code-review/scripts/chain_check.py`
    calls this rather than writing the pattern again, so records sort by
    number and `round-10.md` comes after `round-9.md`.
    """
    m = ROUND_RE.fullmatch(os.path.basename(name))
    return int(m.group(1)) if m else None


def _ordered(where):
    """`round-N.md` under `where`, lowest round first, or [] when unreadable.

    Filtered BEFORE the sort, not after. Both callers below hand this a
    directory that holds other things -- the work item's own directory holds
    `routing.md` and the rest of the SDD set, and `trail/rounds/` holds whatever a
    repository chooses to put beside its records -- and `sorted` comparing
    None against an int raises rather than ordering. Nothing here may assume
    a directory of records only.
    """
    try:
        names = os.listdir(where)
    except OSError:
        return []
    found = [(round_number(n), n) for n in names]
    return [
        os.path.join(where, n) for _, n in sorted(p for p in found if p[0] is not None)
    ]


def rounds(item):
    """Every round record in a work item's `trail/rounds/`, lowest round first.

    Numerically, not by name, for the reason `round_number` gives.

    `trail/rounds/` rather than the work-item directory itself, because `round-N`
    is the one member of the SDD set that is plural and unbounded, and the
    structure should say which member grows. A `trail/rounds` that is not
    there, or is a file, holds no record; `rounds_unreadable` names the
    states that hold records nothing can list.

    What stays different between the two readers is deliberate, and it is not
    the order: this one reads the working tree, because its callers, `agentic
    settle` and the release scripts, read the checkout they run in. The
    pull-request check reads what git carries, because CI sees nothing
    else -- an untracked file there is evidence nobody can open.
    """
    if not item:
        return []
    return _ordered(os.path.join(item, *ROUNDS_DIR.split("/")))


def rounds_unreadable(item):
    """True when `rounds` beside the work item is a link of any kind, or a
    directory nothing can list.

    Told apart from "no records" because the two need opposite answers: one
    is every work item that ran no review and must stay quiet, the other
    is a review whose whole text git is still carrying while every reader
    reports that none happened.
    """
    if not item:
        return False
    where = os.path.join(item, *ROUNDS_DIR.split("/"))
    if os.path.islink(where):
        # ANY link, including one that resolves to a directory holding
        # records. `os.path.exists` follows links, so it is False for a broken
        # one, and `os.path.isdir` follows a live one into the directory and
        # stays quiet while the pull-request check — which sees git's `120000`
        # and calls it not-a-tree — fails and tells the reader to `mkdir` a
        # path that already exists. The two readers answer for what GIT
        # carries, and git carries a link.
        return True
    if os.path.isdir(where):
        try:
            os.listdir(where)
        except OSError:
            # A directory nothing can list. `_ordered` returns [] for it, so
            # without this it reads as a work item that never ran a review.
            return True
    return False
