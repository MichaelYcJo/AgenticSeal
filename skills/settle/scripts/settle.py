#!/usr/bin/env python3
"""settle — show the sections the released work items changed, and remove what
a settle leaves.

  settle                        the dry run: each group of released work items
                                whose commits changed one section, the work
                                items that changed none, every
                                open row, the files named like a record and not
                                read, the judgments of each run, a count by
                                document of those of the plans the two newest
                                removing commits deleted, the commits after
                                the newest of them that add no work item, and
                                what `--apply` removes
  settle --apply                remove each released work item directory whose
                                record holds no open row and whose version's
                                published note, where one is read, carries
                                its entry
  settle --from DIR            the dry run, and every document of DIR, a
                                directory a person names, with the commits
                                that added and last changed each; repeatable
  settle --all-earlier          the dry run, counting the judgments of the
                                plans every earlier settle removed, not only
                                those of the two newest removing commits; it
                                prints no row of them by itself
  settle --earlier-rows [DOCUMENT]
                                the rows of the plans earlier settles removed
                                and no other section: those naming DOCUMENT,
                                or every row with no value; repeatable
  settle --released-at REF      what counts as released (default origin/main)
  settle --root DIR             a repository other than this one

**Released means shipped on the branch the release merges to**, which is why
`--released-at` names a ref rather than a date. Where the root is shared, a
work item is released when its directory is present at that ref. In local
mode the root is under the common git directory and no ref holds a work
item's directory, so a work item is released when the pull request from the
branch its `routing.md` names has merged and that pull request's merge commit
is reachable from the ref. `gh pr list --head <branch> --state merged` names
the merge commit whatever the merge method was; it is asked once per branch,
and only in local mode.

**The documents say what holds, the designs say what was decided and in what
order, and the code says what holds now. The settling session reads each
section against them and writes it where it does not state the latest decision
the code bears out. The script reads and removes; it writes no policy
document and judges nothing.** `skills/settle/SKILL.md` is the settling
session's procedure.

**The dry run is the timeline.** Each released work item's commits are read on
`--released-at` (`changed_sections.py#read`): where the root is shared, each
commit that is no merge and that adds a file inside the work item's directory
or carries a routing trailer naming it, and in local mode the pull request's
merge commit, read against its first parent. Each `.md` file of the policy root
or of one of its groups that such a commit changed is one place for each
heading that is the innermost one above a changed line, the heading of the
commit's own text for a line it added and of its parent's text for a line it
removed. A document a commit added or deleted, and a changed line above a
document's first heading, are a place with no section, and a `.ko.md` edition
is a document of its own. The places that can name one text, one holding the
other because a section's range holds its sub-sections, are one group
(`changed_sections.py#overlapping`), so a work item that changed two sections
is in both groups. Each group is listed with its places' lines in the working
tree, or the words saying the heading is not there, and its work items in merge
order: the order on `--released-at` of the first commit that adds each
`frame/design.md`, or for a work item with no design of the first commit that
adds any file of its directory (`changed_sections.py#order`), or in local mode
of the pull requests' merge commits (`changed_sections.py#merge_order`). Each
work item carries its design's path where its directory holds one. Two work
items in one group whose commits no ancestry orders are marked unordered for
the settling session to order by content. A work item whose commits changed no
section is listed to read whole, and a commit `git` could not read is named
with what git said and the others are read. A merge commit of the shared
reading is not read, since it shows no diff of its own, so a section only a
merge's own resolution changed is not in a group, which no guard covers.

Every open row of every released record's closing memo is listed with its id,
item and answerer, the backticked paths its item names and whether each is in
the working tree, and a memo that cannot be counted, one reading as `old
form`, `unread` or `no block` among them, is one line saying why. A fence in a
memo that opens like an `aicd` block and is not one is named as not read, at
its line. A file in a released work item's
directory named like a record this reads there, `gaps.md`, `frame/design.md`
or `frame/plan.md`, at any path but that record's own, is named as not read,
with the record it is named like: only the exact name is read, and no file's
content, so what it holds is the settling session's to judge. That section is
printed only where it names a file. Every row of every released
`frame/plan.md` *Judgments of the run* is listed, grouped by its `Judged
against` cell, with its work item's round count, and a plan with no such
section prints nothing. A heading whose letters, case folded, are the
section's and that is not it is named as not read at its line, and so is a
section whose table it cannot read. A `trail/rounds` that is a link, or a
directory the dry run cannot list, is named in place of the count.
After them come the counts of the rows of the `frame/plan.md` files commits on
`--released-at` deleted from work items with no directory in the tree,
under a records root of any name (`<name>/threads/<id>/frame/plan.md`,
`<name>` one directory at the repository's top of any name, read from the
history), the plans earlier settles removed. The names are the history's: no
list of them is kept, so a plan a records root held under an earlier name is
read. A plan of an older layout, `<name>/specs/<id>/plan.md` or
`specs/<id>/plan.md`, is neither read nor named, because the section is
younger than that layout. Each work item is read once, at the parent of the
newest commit that deleted its plan under any name. A removing commit is a
commit at which a plan is read that way, so a commit whose every deleted plan
was deleted again later, or belongs to a directory that stands, is none, and a
commit that only moves a plan from one root name to another is none. Each plan
is read by the reader *The judgments* uses: a near heading and a table not
under the exact header are named as not read, at the coordinate
`<short>^:<path>`, and so is a plan whose text git does not hold there, with
what git answered, and a plan whose path holds a newline, which
`git cat-file --batch` would read as two names and so is never asked for. One
line is printed for each document the plans' `Judged against` cells name, with
its count of rows in each release (`earlier_counts.py`, which states what a
cell names and the lines' order), and no row's text. The release is the lowest
`vX.Y.Z` tag that holds the oldest commit adding the plan under any name, and
a row says no tag holds that commit where none does. The plans of the two
newest removing commits are read (`EARLIER_WINDOW`), and a last line counts
the older removing commits left out, never their rows; `--all-earlier` reads
them all and prints no such line. The section is printed only where it holds a
count, a line not read or that last line. The texts and the adding commits are
each read in one batched call, and the tags in three (`versions`), so the git
calls do not grow with the plans read. A `git` that fails there is named with
what it said, and the dry run goes on. No row is matched to another: whether
two rows are one kind is the settling session's to judge, so a count on one
document is no recurrence, and two cells spelt apart are not two kinds. Two
limits no guard covers: a shallow clone lists no plan deleted past its
boundary, and a plan only a merge commit's own resolution deleted is not
listed, because a deletion is read from the diff of the commit that made it,
and a merge commit shows no diff of its own. Nothing is refused or held in the
dry run.

**`--earlier-rows` prints that section's rows and no other section.** Each row
is printed under its `Judged against` cell as written, with the release its
plan shipped in, the removing commit's `(#N)` and its coordinate in the
history. With one or more values, a row is printed where its cell names one of
them, spelt as the count line prints it and compared exactly; with no value,
alone or beside others, every row. A value no row names has one line that says
so. `--all-earlier` beside it widens which plans are read.

After them come the commits that add no work item
(`no_item_commits.py#listing`, `no_item_listing`): each non-merge commit
on `--released-at` after the newest removing commit that adds no file inside
a `<name>/threads/<id>/` directory and carries no `IADD-Routing`,
`AICD-Routing` or `Seal-Routing` trailer naming a work item, which is where
a `direct` change a squash merge took stands, since the merge keeps its diff
and drops its trailer. They are listed newest first, each with its short hash,
its commit date and its subject, and with the trailer where it reads
`no work item`. Where no commit removed a plan the range opens after the
oldest commit adding a file inside a work item's directory, and the section's
first line names it; a ref with neither says in one line that it found no
commit to start from. Where the repository merges without squashing, each
commit of a work item's branch that adds no file under its directory and
carries no trailer is listed too. A `git` that fails is named with what it
said, and none is listed. A merge commit shows no diff of its own, so a file
only a merge's own resolution added is not read. The section is printed where
it lists a commit or says why it lists none, with `--all-earlier` as without
it, and not in local mode, where no ref holds the root, or under `--apply`.
The script decides none of the listed commits to be a route: a settle's commit
and a commit that moves the version stand there too.

**`--from` reads a directory a person names, and writes nothing there.**
Each `--from DIR` is read from the directory this runs in, and names a
directory of the working tree outside the `agentory/` root. A document is every
file `git ls-files --cached --others --exclude-standard` lists under it, at
any depth and of any extension. Each directory is listed with its count of
documents, and under it one line per document, with the commit that added the
document and the commit that last changed it, each as a short hash and a date,
read from one `git log` per directory.
Renames are off, so a moved file counts as added where it lands, and `--cc`
is on, so a merge's own change is read: a merge whose result at a file
differs from every parent's changed it, and added it where no parent holds
it. A deletion adds and changes nothing (`history` states each status it
reads).
A document `git diff HEAD` names is printed as changed in the working tree.
A file no commit adds, untracked or staged and never committed, reads
`no commit adds it`. Documents are listed in the order of the commits that add
them, and those no commit adds come last, in path order; a file two named directories hold is
listed under the first. Which section a document bears on, and whether it is promoted, is
the settling session's to propose and the person's to mark: nothing here
reads what a document says. A root holding no work item lists them before
its settled line.

**`--apply` removes, and only that.** It removes every released work item
directory whose record holds no open row in the working tree, unless its
published note keeps it (below), whether or not
it wrote a `frame/design.md`, and prints the rows each removed record closed, with
what closed each. A directory whose record still holds an open row, or one
that cannot be counted, is kept and named with why. A file or a fence the dry
run names as not read is named again under its directory's line, and decides
nothing: it goes or stays with the directory. It writes no policy
document: the settling session has written them by then, and `agentic fold`'s
lines over the policy root are printed after the removals.

**Where the root is shared and the repository's notes are built from the
fragments, `--apply` keeps a released directory whose version's published
note does not carry its entry.** The published note is
the one copy of a fragment outside the history, and the removal leaves the
history as the only copy. A note is read for a directory the open-row check
would remove, where `--released-at` holds its `changelog.md` with text in
it, since an empty fragment gets no entry, the commit
that added it names a pull request (`adding_commit`), and a `vX.Y.Z` tag
holds that commit. The version is the lowest such tag by number, and its
note is its release in one `gh api --paginate` list of the repository's
releases, drafts left out. The note carries the entry where it links that
pull request, under any owner and name, or holds `<!-- specs/<id> -->`,
the line older notes carry. The workflow that builds a
note from the fragments is this repository's, and the plugin ships none, so
notes are read only where some published release holds a whole line
`BUILT_RE` reads, the line that opens an entry. A directory whose note does
not carry it is kept and named with the tag, the pull request and the
commit and path its fragment can be read at, and so is one whose version
has no published release, unless the list holds no published release at
all. A directory with no note to read goes, and a line under its `removed`
line says why. The list is asked once, before the first removal, and only
where some directory reaches a version tag; the dry run never asks it.

**In local mode the work items are read and removed under the git
directory.** Every `agentory/threads/<id>/` path is read under the directory that
holds the resolved root, the repository's top where the root is shared and
the common git directory in local mode, and is printed as `agentory/threads/<id>/`
under the root's own name, which `lib/optin.py#home_paths` gives (`threads`).
The policy root, the tracked files the citations are read from, and `tests/`
are read from the repository's top in both. The dry run's first line names a
local root, each released local work item is listed with its pull request's
number and its merge commit, and each unreleased one with why: no
`routing.md` that `lib/routing.py` reads as a declaration naming a branch,
no merged pull request from its branch, or no listed merge commit
`--released-at` reaches, a pull request listed with none among them. What
`--apply` removes there no commit holds, and the dry run names `agentic export` for a copy. A `gh` that cannot be asked
refuses the run, since every local work item would then read as unreleased.
A repository that opted out with the scratch marker, an empty FILE read the
way `lib/optin.py#home_at` reads it, is refused.

Exit codes: 0 the report was produced, `--apply` kept nothing, or the root
holds no work item, which is the state a complete settle reaches; 1 `--apply` kept a directory whose record holds
an open row or cannot be read, or whose published note does not carry its
entry; 2 the
arguments or the tree were unusable: a `--released-at` ref that does not
resolve, a root at neither place, a repository that opted out, a git
command that could not start or did not finish within
`lib/gitcmd.py#TIMEOUT`, or that exits non-zero on the history the merge
order is read from, said in one line, `settle: ` and the runner's line, in
local mode a `gh` that is not on PATH, does not finish within the same
bound or whose query fails, under `--apply` a release
list `gh` cannot give or a `git` that cannot read what a note is checked
by, each before anything is removed, a sibling script that is
not beside it, a `--from` that names no directory of the working tree, one
outside the repository, the `agentory/` root or a path under it, `--from`
beside `--apply`, which removes only under `agentory/threads/`,
`--all-earlier` beside `--apply`, which prints none of what it widens, and
`--earlier-rows` beside `--apply` or `--from`, whose sections it does not
print. An interpreter below
the floor never reaches this file through `agentic settle`: `lib/launch.py`
refuses `agentic` with 2 first.
"""

import argparse
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")
# The modules this command reads, each as `lib/sibling.py#load` names it.
# `lib/gaps.py` reads a closing memo's row blocks, and `lib/blocks.py`
# splits a text into GFM lines.
READER = "lib/gaps.py"
BLOCKS = "lib/blocks.py"
CONFIG = "lib/config.py"
OPTIN = "lib/optin.py"
ROUTING = "lib/routing.py"
SECTIONS = "skills/settle/scripts/changed_sections.py"
FOLD_CHECK = "skills/settle/scripts/fold_check.py"
NO_ITEM = "skills/settle/scripts/no_item_commits.py"
TABLES = "lib/tables.py"
EARLIER = "skills/settle/scripts/earlier_counts.py"
GITCMD = "lib/gitcmd.py"

# `lib/sibling.py` loads every other module this command reads, and an
# absent one is its sentence and exit 2. Where it is absent itself,
# the refusal is the same sentence about it, spelt here because the file
# that holds the sentence is the one missing.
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

# A thread's places, `lib/optin.py`'s: the sub-directory of the root that
# holds the work items, a thread's design, its plan, its changelog fragment
# and its closing memo.
_optin = sibling.load(OPTIN)
# The runner every git and `gh` command this starts runs through.
# `lib/optin.py` loads it already, so this costs no file.
gitcmd = sibling.load(GITCMD)
console = sibling.load("lib/console.py")
WORK_ITEMS = _optin.WORK_ITEMS
DESIGN = _optin.DESIGN
PLAN = _optin.PLAN
CHANGELOG = _optin.CHANGELOG
GAPS = _optin.GAPS
# The section and table of the plan the orchestrator writes its judgments of
# the run to (`templates/records/sdd-plan.md`).
JUDGMENTS = "Judgments of the run"
JUDGMENTS_HEADER = ("Date", "Judgment", "Grounds", "Judged against")
# What the dry run says of a heading near the judgments section, at its line.
NEAR_JUDGMENTS = (
    "line {line}: `{written}` opens like `## {heading}` and is not it, so "
    "none of its rows were read"
)
TESTS = "tests/"


def policy_root(root):
    """The policy root of the repository at ROOT: `lib/config.py#policy_root`
    of the `agentory/` root `lib/optin.py#home_at` resolves there."""
    optin = sibling.load(OPTIN)
    return sibling.load(CONFIG).policy_root(
        optin.home_at(root, optin.git_common_dir(root))
    )


# --- what the tree says ----------------------------------------------------


def threads(home):
    """`<name>/threads`, `/`-joined: where the work items stand under the
    directory holding the `agentory/` root HOME, NAME being the root's own,
    `lib/optin.py#HOME`. Every work item path this command reads, removes or
    prints opens with it."""
    return f"{os.path.basename(home)}/{WORK_ITEMS}"


def work_items(records, specs):
    """Every work item id with a directory under SPECS (`threads`) in
    RECORDS, the directory holding the `agentory/` root, in id order."""
    top = gitcmd.under_root(records, specs)
    if not os.path.isdir(top):
        return []
    return sorted(
        name for name in os.listdir(top) if os.path.isdir(os.path.join(top, name))
    )


def released(root, ref, specs):
    """Work item ids whose directory under SPECS (`threads`) is present at
    `ref`, or None if it is not.

    None for a ref that does not resolve, and the caller refuses: a ref this
    cannot read would make every work item read as unreleased and the report
    say there is nothing to do, the quiet zero every checker here is written
    against. `-z` ends each path with a NUL and quotes none, whatever
    `core.quotePath` says, so an id that is not ASCII is read as it is."""
    r = gitcmd.git(root, "ls-tree", "-r", "-z", "--name-only", ref)
    if r.returncode != 0:
        return None
    prefix = specs + "/"
    found = set()
    for line in r.stdout.split("\0"):
        if line.startswith(prefix):
            rest = line[len(prefix) :]
            if "/" in rest:
                found.add(rest.split("/", 1)[0])
    return found


def resolves(root, ref):
    """Whether REF names a commit in the repository at ROOT."""
    r = gitcmd.git(root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    return r.returncode == 0


# The `(#N)` GitHub appends to a pull request's title when it squashes, at
# the end of the commit's subject.
PULL_REQUEST_RE = re.compile(r"\(#(\d+)\)$")
# The header a `--format=%x01%H %h %s` log prints for each commit: U+0001,
# the full hash, the short hash and the subject. Read whole, so that a path
# of the repository that opens with U+0001 is not read as a commit.
COMMIT_FIELD_RE = re.compile(r"\x01([0-9a-f]{40,64}) ([0-9a-f]+) (.*)")


def pull_request_number(subject):
    """The digits of the `(#N)` that ends the stripped SUBJECT, or None.
    Where a title ends with its issue, as `... (#7) (#42)` does, the last is
    the pull request's, because GitHub appends it after the title. This is
    the one reader of that number, so the release note's link, which this
    plugin's own publish workflow writes, and any other reader of it cannot
    name different pull requests."""
    found = PULL_REQUEST_RE.search(subject.strip())
    return int(found.group(1)) if found else None


def listed_paths(listed):
    """`(commit, path)` for each path the `git log -z --name-only
    --format=%x01%H %h %s` output LISTED names, in the order git printed
    them, `commit` being `[hash, short hash, subject]`. `-z` ends each path
    with a NUL and quotes none, whatever `core.quotePath` says; a commit's
    field is the header of `COMMIT_FIELD_RE`, and the path that follows it
    opens with a newline."""
    commit = None
    for field in listed.split("\0"):
        field = field.lstrip("\n")
        header = COMMIT_FIELD_RE.match(field)
        if header:
            commit = list(header.groups())
        elif field and commit is not None:
            yield commit, field


def adding_commits(root, revisions, pathspec):
    """`{path: (commit, short hash, pull request number or None)}` for each
    path under PATHSPEC that a commit of REVISIONS, a range or a ref in the
    repository at ROOT, adds, from the oldest commit there that adds it.
    One `git log`, whatever the number of paths.

    The number is `pull_request_number` of the commit's subject.

    `--full-history` walks every parent, because a release's tag is a merge
    into `main` whose first parent never held the path. A merge
    shows no diff here, so a path only a merge's own resolution added has
    no adding commit. `--no-renames` reads a path a rename under PATHSPEC
    would pair with another as the add it is, and `-z` quotes no path.
    Raises `RuntimeError`, saying what `git` said, where it fails.
    """
    listed = git_out(
        root,
        "log",
        "-z",
        "--no-renames",
        "--full-history",
        "--diff-filter=A",
        "--name-only",
        "--format=%x01%H %h %s",
        revisions,
        "--",
        pathspec,
    )
    # The log lists the newest commit first, so the oldest add of a path is
    # the one written last.
    added = {path: commit for commit, path in listed_paths(listed)}
    return {
        path: (full, short, pull_request_number(subject))
        for path, (full, short, subject) in added.items()
    }


def adding_commit(root, revisions, path):
    """`(commit, pull request number or None)` for the oldest commit of
    REVISIONS that adds PATH, or `(None, None)` where no commit there adds
    it: `adding_commits` asked of the one path. Raises `RuntimeError`,
    saying what `git` said, where it fails."""
    full, _short, number = adding_commits(root, revisions, path).get(
        path, (None, None, None)
    )
    return full, number


class Unasked(Exception):
    """`gh` could not be asked; the message says what it said."""


def ask_gh(root, args, asked):
    """What `gh ARGS` printed, asked from the repository's top ROOT. ASKED
    is the command as a person reads it. Raises `Unasked` where `gh` is not
    on PATH, does not run, or does not finish (`lib/gitcmd.py#Unrun`, whose
    line it says), or exits non-zero."""
    try:
        r = gitcmd.gh(*args, root=root)
    except gitcmd.Unrun as unrun:
        raise Unasked(unrun.line) from None
    if r.returncode != 0:
        said = (r.stderr or r.stdout or "").strip().partition("\n")[0].strip()
        raise Unasked(f"{asked} exited {r.returncode}" + (f": {said}" if said else ""))
    return r.stdout


def merged_pull_requests(root, branch):
    """`[(number, merge commit or None)]` for the pull requests from BRANCH
    that have merged, as `gh` lists them, asked from the repository's top.
    Raises `Unasked` where `gh` cannot be asked (`ask_gh`) or answers
    anything but a list of objects."""
    asked = f"`gh pr list --head {branch}`"
    query = ["--head", branch, "--state", "merged", "--json", "number,mergeCommit"]
    printed = ask_gh(root, ["pr", "list", *query], asked)
    try:
        answer = json.loads(printed)
    except ValueError:
        answer = None
    if not isinstance(answer, list) or not all(isinstance(pr, dict) for pr in answer):
        raise Unasked(f"{asked} did not answer a list of pull requests")
    out = []
    for pr in answer:
        merge = pr.get("mergeCommit")
        commit = merge.get("oid") if isinstance(merge, dict) else None
        out.append(
            (pr.get("number"), commit if isinstance(commit, str) and commit else None)
        )
    return out


# --- the published note `--apply` reads where the root is shared -----------

# A version tag, `vX.Y.Z`. The publish workflow publishes a release's note
# at such a tag, and `.github/scripts/publish_release_note.py` reads tags
# through this pattern too, so the note and the settle name one version.
VERSION_RE = re.compile(r"^v(\d+\.\d+\.\d+)$")

# The line that opens an entry of a release note built from the fragments:
# this plugin's own publish workflow writes it from this, and `BUILT_RE`
# reads it. An older note's entry opens with `MARKER` instead.
PULL_LINK = "[#{number}](https://github.com/{repo}/pull/{number})"
MARKER = "<!-- specs/{work_item_id} -->"


def _line_of(form, **fields):
    """A pattern matching one whole line written from FORM, each field
    `{name}` read as the pattern FIELDS gives it, a field repeated in FORM
    read as the same text each time."""
    pattern, seen = re.escape(form), set()
    for name, field in fields.items():
        spelt = re.escape("{" + name + "}")
        pattern = pattern.replace(spelt, f"(?P<{name}>{field})", 1)
        pattern = pattern.replace(spelt, f"(?P={name})")
        seen.add(name)
    return f"^{pattern}$"


# A line a note built from the fragments holds above an entry: its link to
# the pull request, under any owner and name, or the old marker. A note
# holding neither, in a repository none of whose published notes holds one,
# was written by hand or by another tool, and says nothing of a fragment.
BUILT_RE = re.compile(
    _line_of(PULL_LINK, number=r"\d+", repo=r"[^/\s]+/[^/\s]+")
    + "|"
    + _line_of(MARKER, work_item_id=r"\S+"),
    re.M,
)

# The release list, asked once by `--apply`; gh fills in the owner and the
# name from the checkout's remote.
RELEASES = "repos/{owner}/{repo}/releases?per_page=100"


class Unread(Exception):
    """`git` could not read what a released work item's note is checked
    by; the message says what it said."""


def git_run(root, *args, given=None):
    """The standard output of `git ARGS` at ROOT as bytes, every pathspec
    literal, with GIVEN, bytes, on its standard input where it is not None.
    `git_out` and the batched readers start their `git` here. Raises
    `RuntimeError`, saying what `git` said, where it fails."""
    r = gitcmd.git(root, "--literal-pathspecs", *args, given=given, binary=True)
    if r.returncode != 0:
        said = gitcmd.decoded(r.stderr).strip()
        raise RuntimeError(f"`git {' '.join(args)}` exited {r.returncode}: {said}")
    return r.stdout


def git_out(root, *args):
    """The standard output of `git ARGS` at ROOT as text (`git_run`,
    `lib/gitcmd.py#decoded`). Raises `RuntimeError`, saying what `git`
    said, where it fails."""
    return gitcmd.decoded(git_run(root, *args))


def versions(root):
    """`{commit: tag}` for each commit some `vX.Y.Z` tag of the repository
    at ROOT holds, the tag being the lowest that holds it, its three parts
    compared as numbers and not as text. A tag of any other shape is no
    version, and neither is one that does not peel to a commit.

    Three calls, whatever the number of commits asked about: one
    `git for-each-ref` lists the tags, one `git cat-file --batch-check`
    peels each with `^{}` to the object it names, and one
    `git rev-list --parents --stdin` of the commits among those gives their
    history. `^{}` peels a tag of a tag whole on every git, as
    `git tag --contains` counts it, where `%(*objectname)` of
    `for-each-ref` peels one level only before git 2.44. The tags are then
    walked lowest first, and each commit is labelled by the first tag that
    reaches it; a walk stops at a commit already labelled, whose history a
    lower tag has labelled whole. Raises `RuntimeError`, saying what `git`
    said, where it fails."""
    listed = git_out(
        root, "for-each-ref", "--format=%(refname:lstrip=2)", "refs/tags/v*"
    )
    named = []
    # exempt from splitlines: git output
    for name in listed.splitlines():
        if matched := VERSION_RE.match(name):
            named.append((tuple(int(n) for n in matched.group(1).split(".")), name))
    if not named:
        return {}
    peeled = gitcmd.decoded(
        git_run(
            root,
            "cat-file",
            "--batch-check=%(objecttype) %(objectname)",
            given="".join(f"refs/tags/{name}^{{}}\n" for _n, name in named).encode(),
        )
    )
    tips = []
    # exempt from splitlines: git output
    for (number, name), line in zip(named, peeled.splitlines(), strict=True):
        kind, _, tip = line.partition(" ")
        if kind == "commit":
            tips.append((number, name, tip))
    if not tips:
        return {}
    given = "".join(f"{tip}\n" for _n, _name, tip in tips).encode()
    walked = gitcmd.decoded(
        git_run(root, "rev-list", "--parents", "--stdin", given=given)
    )
    parents = {}
    # exempt from splitlines: git output
    for line in walked.splitlines():
        commit, *above = line.split()
        parents[commit] = above
    labels = {}
    for _number, name, tip in sorted(tips):
        stack = [tip]
        while stack:
            commit = stack.pop()
            if commit in labels:
                continue
            labels[commit] = name
            stack.extend(parents.get(commit, ()))
    return labels


def blobs(root, names):
    """`[(text, None) or (None, answer)]`, one for each of NAMES, each a
    `<revision>:<path>` git reads, in their order: the file's text as
    `git_out` decodes it, or what `git cat-file --batch` answered where it
    holds no file there, such as `missing`, or the kind of object it holds
    instead. One call, whatever the number of names; a name holds no
    newline, which git would read as two names (`earlier_judgments` asks
    for none that does), and the output is read by
    `lib/gitcmd.py#batch_texts`. Raises `RuntimeError`, saying what `git`
    said, where it fails."""
    out = git_run(
        root, "cat-file", "--batch", given="".join(f"{n}\n" for n in names).encode()
    )
    return gitcmd.batch_texts(out, names)


def published_releases(root):
    """`{tag: [body]}` for every release that is not a draft, from one
    `gh api --paginate` of the repository's releases asked from ROOT. Raises
    `Unasked` where `gh` cannot be asked (`ask_gh`), or answers anything but
    pages that are each a list of objects: `--paginate` prints one JSON
    array per page, one after another."""
    asked = f"`gh api --paginate {RELEASES}`"
    printed = ask_gh(root, ["api", "--paginate", RELEASES], asked)
    decoder, at, pages = json.JSONDecoder(), 0, []
    while True:
        while at < len(printed) and printed[at].isspace():
            at += 1
        if at == len(printed):
            break
        try:
            page, at = decoder.raw_decode(printed, at)
        except ValueError:
            page = None
        if not isinstance(page, list) or not all(isinstance(r, dict) for r in page):
            raise Unasked(f"{asked} did not answer a list of releases")
        pages.append(page)
    if not pages:
        raise Unasked(f"{asked} did not answer a list of releases")
    notes = {}
    for page in pages:
        for listed in page:
            tag, body = listed.get("tag_name"), listed.get("body")
            if listed.get("draft") is False and isinstance(tag, str):
                notes.setdefault(tag, []).append(body if isinstance(body, str) else "")
    return notes


def carries(body, number, work_item_id):
    """Whether a note's BODY carries a work item's entry: a link to pull
    request NUMBER under any owner and name, since a renamed repository's
    old links redirect, or the marker (`MARKER`) older notes carry."""
    link = rf"https://github\.com/[^/\s]+/[^/\s]+/pull/{number}(?!\d)"
    marker = MARKER.format(work_item_id=work_item_id)
    return bool(re.search(link, body)) or marker in body


# What `--apply` prints for a directory its note decides. Each is pinned by
# `tests/skills/test_settle.py`.
NO_FRAGMENT = "no note read: {ref} holds no `changelog.md` in its directory"
NO_TEXT = (
    "no note read: its `changelog.md` at {ref} holds no text, and the release "
    "note gives an empty fragment no entry"
)
NO_NUMBER = (
    "no note read: {commit}, the commit that added its `changelog.md`, names no "
    "pull request"
)
NO_TAG = (
    "no note read: no `vX.Y.Z` tag holds {commit}, the commit that added its "
    "`changelog.md`"
)
NO_RELEASES = (
    "no note read: this repository has published no GitHub Release, so {tag} "
    "has no note"
)
NOT_BUILT = (
    "no note read: no published release of this repository opens an entry "
    "with a `[#N](https://github.com/<owner>/<name>/pull/N)` line or the old "
    "marker, so its notes are not built from the fragments"
)
NOT_CARRIED = (
    "kept {directory}/: the published note of {tag} does not carry its entry, a "
    "link to pull request #{number}; repair the note from `git show {at}:{path}` "
    "and run `agentic settle --apply` again"
)
NO_RELEASE = (
    "kept {directory}/: {tag} has no published GitHub Release, so no note carries "
    "its entry, a link to pull request #{number}; publish one from "
    "`git show {at}:{path}` and run `agentic settle --apply` again"
)


def notes(root, ref, ids, specs):
    """`{id: (kept, line)}` for each released work item of IDS, under SPECS
    (`threads`), whose record holds no open row, where the root is shared.
    KEPT says whether its
    published note keeps its directory, and LINE is what `--apply` prints
    for it, or None for a note that carries its entry.

    A note is read where REF holds the work item's `changelog.md` with text
    in it, since the release note skips an empty fragment
    (`publish_release_note.py#fragments`), the commit adding it names a
    pull request (`adding_commit`), and a version tag holds that commit.
    The note is the version's release in one list of the repository's
    releases, asked only where some work item gets that far. Notes are read
    only where some published release holds a line `BUILT_RE` reads, so
    the repository builds its notes from the fragments; where none does,
    or the list holds no published release, every directory goes, named.
    A version with no release in the list keeps its directory. Raises
    `Unasked` where the list cannot be read, and `Unread` where `git`
    cannot read what a note is checked by, so the caller removes nothing.

    The fragment's text is read at REF, and the release note read it at
    the newest commit of its range that holds it: a fragment emptied or
    filled after the tag reads differently here, a limit no guard covers."""
    out, pending, labels = {}, {}, None
    try:
        at = git_out(root, "rev-parse", "--verify", f"{ref}^{{commit}}").strip()
        for work_item_id in ids:
            path = f"{specs}/{work_item_id}/{CHANGELOG}"
            held = git_out(root, "ls-tree", "--name-only", at, "--", path).strip()
            text = git_out(root, "show", f"{at}:{path}").strip() if held else ""
            commit, number = adding_commit(root, at, path) if held else (None, None)
            if commit is None:
                out[work_item_id] = (False, NO_FRAGMENT.format(ref=ref))
            elif not text:
                out[work_item_id] = (False, NO_TEXT.format(ref=ref))
            elif number is None:
                out[work_item_id] = (False, NO_NUMBER.format(commit=commit))
            else:
                if labels is None:
                    labels = versions(root)
                if (tag := labels.get(commit)) is None:
                    out[work_item_id] = (False, NO_TAG.format(commit=commit))
                else:
                    pending[work_item_id] = (tag, number, path)
    except RuntimeError as refused:
        raise Unread(str(refused)) from refused
    if not pending:
        return out
    published = published_releases(root)
    built = any(BUILT_RE.search(b) for bodies in published.values() for b in bodies)
    for work_item_id, (tag, number, path) in pending.items():
        said = {
            "directory": f"{specs}/{work_item_id}",
            "tag": tag,
            "number": number,
            "at": at,
            "path": path,
        }
        if not published:
            out[work_item_id] = (False, NO_RELEASES.format(tag=tag))
        elif not built:
            out[work_item_id] = (False, NOT_BUILT)
        elif tag not in published:
            out[work_item_id] = (True, NO_RELEASE.format(**said))
        elif not any(carries(b, number, work_item_id) for b in published[tag]):
            out[work_item_id] = (True, NOT_CARRIED.format(**said))
        else:
            out[work_item_id] = (False, None)
    return out


# Why a local work item is unreleased, each pinned by `tests/skills/test_settle.py`.
# A `routing.md` that `lib/routing.py#parse` does not read, such as one whose
# `Review` answer is outside the vocabulary, names no branch whatever rows it
# holds, so the reason names the reader rather than the row.
NO_BRANCH = (
    "no `routing.md` that `lib/routing.py` reads as a declaration names a "
    "branch, so `gh` was not asked"
)
NO_PULL_REQUEST = "no pull request from `{branch}` has merged"
NOT_REACHED = (
    "{ref} reaches no merge commit of the pull requests from `{branch}` that "
    "merged: {listed}"
)


def released_local(root, records, ref, ids, specs):
    """`(merged, why)` for the local work items IDS under SPECS
    (`threads`): `merged` is `{id:
    (number, merge commit)}` for each one released, `why` is `{id: reason}`
    for each one that is not.

    A work item is released when a pull request from the branch its
    `routing.md` names has merged and REF reaches its merge commit; `gh` is
    asked once per branch, and not for a work item that names none. Raises
    `Unasked` where `gh` cannot be asked: every work item would then read as
    unreleased, and the run would say there is nothing to settle."""
    routing = sibling.load(ROUTING)
    asked, merged, why = {}, {}, {}
    for work_item_id in ids:
        # The `Branch` row of the work item's `routing.md`, or None where
        # there is no file, no row, or a file `parse` does not read.
        declared = routing.read_declaration(
            gitcmd.under_root(records, f"{specs}/{work_item_id}/{routing.FILENAME}")
        )
        branch = (declared or {}).get("branch") or None
        if branch is None:
            why[work_item_id] = NO_BRANCH
            continue
        if branch not in asked:
            asked[branch] = merged_pull_requests(root, branch)
        prs = asked[branch]
        if not prs:
            why[work_item_id] = NO_PULL_REQUEST.format(branch=branch)
            continue
        reached = next(
            (
                (n, c)
                for n, c in prs
                if c is not None and gitcmd.is_ancestor(root, c, ref)
            ),
            None,
        )
        if reached is None:
            listed = ", ".join(
                f"#{n} at {c}" if c else f"#{n} with no merge commit" for n, c in prs
            )
            why[work_item_id] = NOT_REACHED.format(
                ref=ref, branch=branch, listed=listed
            )
        else:
            merged[work_item_id] = reached
    return merged, why


def has_spec(records, work_item_id, specs):
    """Whether the work item's directory under SPECS (`threads`) holds a
    `frame/design.md` on disk."""
    return os.path.isfile(
        gitcmd.under_root(records, f"{specs}/{work_item_id}/{DESIGN}")
    )


def read_text(root, rel):
    """A file's text as it stands, line ends kept, or None where it is absent."""
    try:
        with open(gitcmd.under_root(root, rel), encoding="utf-8", newline="") as f:
            return f.read()
    except OSError:
        return None


# What a settled root prints, for the dry run and `--apply` alike.
SETTLED = (
    "settle: {specs}/ in {root} holds no work item — nothing to show and "
    "nothing to remove. A complete settle ends here, and git keeps no empty "
    "directory, so a fresh checkout of this state has no {specs}/ at all.\n"
)
# A checkout carries no local root, so the fresh checkout goes unsaid there.
SETTLED_LOCAL = (
    "settle: {home} is the agentory/ root, in local mode, and its threads/ holds no "
    "work item — nothing to show and nothing to remove. A complete settle "
    "ends here.\n"
)
# The refusal where `gh` cannot be asked, in local mode alone.
UNASKED = (
    "settle: `gh` cannot be asked which pull requests merged: {why}. Nothing "
    "was read and nothing was removed. In local mode a work item is released "
    "when the pull request from the branch its `routing.md` names has merged, "
    "and `gh` is what names that pull request's merge commit, so a repository "
    "on a host `gh` cannot ask cannot settle in local mode.\n"
)
# The refusals of `--apply` where a published note cannot be checked, in
# shared mode alone.
RELEASES_UNASKED = (
    "settle: `gh` cannot be asked for this repository's releases: {why}. "
    "Nothing was removed. `--apply` keeps a released directory whose version's "
    "published note does not carry its entry, and `gh` is what lists the "
    "notes, so a repository whose released fragments a `vX.Y.Z` tag holds "
    "settles only where `gh` can list its releases.\n"
)
NOTE_UNREAD = (
    "settle: {why}, so the pull request a released `changelog.md` names "
    "cannot be read. Nothing was removed.\n"
)

# The dry run's local lines, each pinned by `tests/skills/test_settle.py`.
LOCAL_LINE = "local mode: the agentory/ root is {home}, under the git directory\n"
MERGED_HEADING = (
    "released in local mode, each with the pull request that merged it and "
    "its\nmerge commit, for the settle's pull request body to cite:"
)
UNMERGED_HEADING = "unreleased in local mode and untouched, each with why:"

# The dry run's headings, each pinned by `tests/skills/test_settle.py`.
GROUPS_HEADING = (
    "groups: the sections of the policy root that the released work items' "
    "commits changed, in\nmerge order. The settling session reads each section "
    "against its group's designs'\n`## Rule changes` and the code, and writes "
    "it where it does not state the group's\nlatest decision "
    "(`skills/settle/SKILL.md`):"
)
UNORDERED = (
    "unordered: {a} and {b}: no ancestry orders the commits that date them "
    "(each adds the work item's frame/design.md, or its first file where it has no "
    "design),\n        so order them by content"
)
UNORDERED_LOCAL = (
    "unordered: {a} and {b}: no ancestry orders their pull requests' merge "
    "commits,\n        so order them by content"
)
PLAIN_HEADING = (
    "to read whole: released work items whose commits changed no section of the "
    "policy root. The\nsettling session opens each design's `## Rule changes` "
    "and writes by hand a rule it states\nthat the policy root does not hold "
    "(`skills/settle/SKILL.md`):"
)
NO_DESIGN = "no frame/design.md"
UNREAD_HEADING = (
    "not read: commits whose places git could not read, so the sections they "
    "changed are not\nin the groups above:"
)
ROWS_HEADING = (
    "open rows: every open row of every released record's closing memo, for "
    "the\nsettling session to decide as moot, answered, a measurement no record "
    "asks for,\nor a measurement to re-home, and close with `state: closed` and "
    "a `closure:` line,\nand every memo that cannot be read as rows, to repair as "
    "its line says before its rows are decided:"
)
FENCES_HEADING = (
    "not read: each fence in a closing memo that opens like an `aicd` block and "
    "is not one.\nThe settling session opens each one and decides each item in "
    "it that reads as an\nopen row; `--apply` decides nothing on it:"
)
FENCE = "{path}:{line}: {why}"
MISPLACED_HEADING = (
    "not read: each file named like a record the settle reads, away from that "
    "record's place.\nThe settling session opens each one and decides each item "
    "in it that reads as an\nopen row; `--apply` decides nothing on it and "
    "removes it with its directory:"
)
# A misplaced record file, under the dry run's heading and after `not read: `
# under `--apply`'s `removed` or `kept` line.
MISPLACED = "{path}, named like `{place}` and away from its place"
JUDGMENTS_HEADING = (
    "the judgments: the orchestrators' rows of each released plan's *Judgments "
    "of the run*,\ngrouped by the document each stands on, with each work "
    "item's round count. The\nsettling session reads them before `--apply` "
    "removes them, and rewrites a section\nwhere one kind of judgment recurs or "
    "kept costing rounds (`skills/settle/SKILL.md`):"
)
# Its neighbour, the rows of the plans earlier settles removed, read from the
# history of `--released-at` and bounded to the two newest removing commits
# unless `--all-earlier` is given: counted by document in the dry run, and
# printed under `--earlier-rows`. Each heading says who decides the kind.
EARLIER_HEADING = (
    "the judgments earlier settles removed: the rows of each `frame/plan.md` "
    "deleted by\none of the two newest commits on `--released-at` that deleted "
    "a plan, or by any such\ncommit under `--all-earlier`, read at that "
    "commit's parent and counted by release for\neach document its `Judged "
    "against` cell names; a row naming two documents is counted\non both "
    "lines. A count is no recurrence: the script matches no row to another, "
    "and\nthe settling session judges the kind. "
    "`agentic settle --earlier-rows <document>` prints\nthe rows "
    "(`skills/settle/SKILL.md`):"
)
EARLIER_ROWS_HEADING = (
    "the judgments earlier settles removed: the rows of each `frame/plan.md` "
    "deleted by\none of the two newest commits on `--released-at` that deleted "
    "a plan, or by any such\ncommit under `--all-earlier`, read at that "
    "commit's parent and grouped by the\ndocument each stands on, with the "
    "release each shipped in. The script matches no\nrow to another: whether "
    "two rows are one kind is the settling session's to judge,\nand it "
    "rewrites a section where a kind recurs across releases\n"
    "(`skills/settle/SKILL.md`):"
)
# What `--earlier-rows` says of a value no row names, and of a history that
# gave it no row.
NO_ROW_NAMES = "no row read names `{value}`"
NO_ROW_READ = "no row was read"
# How many removing commits the default dry run reads, newest first. Two,
# because over five settle pull requests every kind named as recurring across
# releases rests on rows of the current release and of the two newest
# removing commits before that settle, and one of them rests on the second.
EARLIER_WINDOW = 2
# The section's last line where the window left removing commits out: a count
# of commits, never of rows.
EARLIER_OLDER = (
    "{commits} removed plans this section did not read; "
    "the same command with `--all-earlier` reads them"
)
# The section after it, the commits no work item holds: where a squash merge
# kept no trailer, a commit that adds no file inside a work item's directory
# is the one fact that stays. The heading says who judges which of them is a
# route.
NO_ITEM_HEADING = (
    "the commits that add no work item: each commit on `--released-at` after "
    "the newest commit that\nremoved a plan, or after the oldest commit that "
    "adds a file inside a work item's directory\nwhere none did, that is no "
    "merge, adds no file inside a `<name>/threads/<id>/` directory and\n"
    "carries no `IADD-Routing`, `AICD-Routing` or `Seal-Routing` trailer\n"
    "naming a work item, newest first. A squash merge drops the trailer a "
    "branch commit carried\nand keeps its diff, so a `direct` route stands "
    "here. A settle's commit and a commit that\nmoves the version stand here "
    "and are no route; the settling session reads each line\n"
    "(`skills/settle/SKILL.md`):"
)
# A listed commit's line ends with this where it carries a trailer that reads
# `no work item`.
NO_ITEM_TRAILER = "  (carries `{trailer}`)"
# The range opened after the oldest commit adding a work item's file, because
# no commit of the ref removed a plan.
NO_ITEM_START = (
    "no commit on {ref} removed a plan, so the range opens after {short}, the "
    "oldest commit that adds a file inside a work item's directory"
)
# No commit to open the range after: the ref holds none of either kind.
NO_ITEM_NO_START = (
    "no commit on {ref} removed a plan or adds a file inside a work item's "
    "directory, so no commit was listed"
)
NO_ITEM_UNLISTED = "not listed: {why}"
NO_RELEASE_TAG = "no `vX.Y.Z` tag holds {commit}, the commit that added its plan"
NO_ADDING_COMMIT = "no commit on {ref} adds its plan"
# A removed plan whose `<short>^:<path>` git holds no file's text for.
NO_PLAN_TEXT = (
    "`git cat-file --batch` answered `{answer}`, so none of its rows were read"
)
# A removed plan whose path holds a newline, which `blobs` cannot ask for.
NO_ONE_LINE = (
    "its path holds a newline, which `git cat-file --batch` reads as two "
    "names, so none of its rows were read"
)
REMOVES_HEADING = (
    "what `agentic settle --apply` removes: each released directory whose record "
    "holds no open row,\nunless `--apply`, which alone reads the published "
    "notes, finds its entry missing\nfrom a note built from the fragments:"
)
REMOVES_HEADING_LOCAL = (
    "what `agentic settle --apply` removes: each released directory whose record "
    "holds no open row.\nIn local mode no commit holds these directories; "
    "`agentic export` takes a copy for\nwhoever wants one:"
)
READERS_HEADING = (
    "checks that read `agentory/threads` — each owes an answer "
    "(`skills/settle/SKILL.md`\n*Answer every check that reads the corpus*) "
    "before the directories go:"
)
# The named directories' listing, printed only with `--from`.
DOCUMENTS_HEADING = (
    "named directories: every document of each directory named with `--from`, "
    "with the\ncommit that added it and the commit that last changed it. The "
    "settling session\nproposes each one as promote or skip, and the person "
    "marks it\n(`skills/settle/SKILL.md`):"
)
NO_COMMIT = "no commit adds it"
CHANGED = "changed in the working tree"

# What `--from` refuses, each with exit 2 before anything is read. A path is
# read from the directory this runs in, which need not be the repository's
# top, so each sentence names the path as it was read.
FROM_WITH_APPLY = (
    "settle: --from and --apply cannot be given together: --apply removes only "
    "under agentory/threads/ and reads no named directory, so nothing was read and "
    "nothing was removed.\n"
)
FROM_NOT_A_DIRECTORY = (
    "settle: --from {given} names no directory: it reads as {path} from the "
    "directory this runs in, so nothing was read.\n"
)
FROM_OUTSIDE = (
    "settle: --from {given} is outside the repository at {root}: it reads as "
    "{path} from the directory this runs in, so nothing was read.\n"
)
FROM_UNDER_ROOT = (
    "settle: --from {given} is the agentory/ root or under it, at {home}, whose "
    "records the settle already reads: it reads as {path} from the directory "
    "this runs in, so nothing was read.\n"
)

# What `--all-earlier` refuses, each with exit 2 before anything is read:
# it widens only what the dry run prints.
EARLIER_WITH_APPLY = (
    "settle: --all-earlier and --apply cannot be given together: --apply "
    "prints none of the judgments earlier settles removed, so nothing was read "
    "and nothing was removed.\n"
)
# What `--earlier-rows` refuses, likewise before anything is read.
EARLIER_ROWS_WITH_APPLY = (
    "settle: --earlier-rows and --apply cannot be given together: --apply "
    "prints none of the judgments earlier settles removed, so nothing was read "
    "and nothing was removed.\n"
)
EARLIER_ROWS_WITH_FROM = (
    "settle: --earlier-rows and --from cannot be given together: "
    "--earlier-rows prints the rows of the plans earlier settles removed and "
    "lists no named directory, so nothing was read.\n"
)


# A backticked span that names a repository path: a `/` in it, or a file
# name with one of the extensions this repository's files carry. What
# follows `#` or `::`, and a `:<line>` range, point inside the file and are
# not part of its path.
SPAN_RE = re.compile(r"`([^`\s]+)`")
FILE_NAME_RE = re.compile(r"[\w.-]+\.(?:py|md|cmd|sh|ps1|yml|yaml|json|toml|txt)")


def named_paths(item):
    """The repository paths an open row's ITEM names in backticks, in order."""
    out = []
    for span in SPAN_RE.findall(item):
        path = re.split(r"#|::", span, maxsplit=1)[0]
        path = re.sub(r":\d+(-\d+)?$", "", path).removeprefix("./")
        if not path or path.startswith(("/", "~", "-")) or "<" in path:
            continue
        if ("/" in path or FILE_NAME_RE.fullmatch(path)) and path not in out:
            out.append(path)
    return out


def tracked_names(root):
    """The base names of every tracked file, so a row naming `design.md` or
    `broad_gate.py` alone is looked for by name."""
    return {rel.rsplit("/", 1)[-1] for rel in git_fields(root, "ls-files", "-z") if rel}


def in_tree(root, records, work_item_id, path, names, specs):
    """Whether PATH, as an open row of WORK_ITEM_ID names it, is in the
    working tree: under the repository's top ROOT, under the work item's own
    directory under SPECS (`threads`) in RECORDS, or, for a bare file name,
    as the name of a tracked file."""
    rel = path.rstrip("/")
    if os.path.exists(gitcmd.under_root(root, rel)):
        return True
    if os.path.exists(gitcmd.under_root(records, f"{specs}/{work_item_id}/{rel}")):
        return True
    return "/" not in rel and rel in names


def open_rows(root, records, ids, reader, specs):
    """`[(id, [(file, item, [(path, in the tree)])])]` for each of IDS whose
    record under SPECS (`threads`) in RECORDS holds an open row, or cannot be
    counted, in the working tree (`lib/gaps.py#open_record_rows`): ITEM is
    what the row is printed as, and the paths are those its own item names."""
    out, names = [], None
    for work_item_id in ids:
        rows = reader.open_record_rows(records, f"{specs}/{work_item_id}")
        if not rows:
            continue
        names = tracked_names(root) if names is None else names
        out.append(
            (
                work_item_id,
                [
                    (
                        name,
                        said,
                        [
                            (p, in_tree(root, records, work_item_id, p, names, specs))
                            for p in named_paths(item)
                        ],
                    )
                    for name, said, item in rows
                ],
            )
        )
    return out


def fences(records, ids, reader, specs):
    """`[(id, [(file, line, why)])]` for each of IDS whose closing memo under
    SPECS in RECORDS holds a fence like an `aicd` block
    (`lib/gaps.py#open_record_notices`)."""
    return [
        (i, held)
        for i in ids
        if (held := reader.open_record_notices(records, f"{specs}/{i}"))
    ]


def fence_line(specs, work_item_id, name, line, why):
    return FENCE.format(path=f"{specs}/{work_item_id}/{name}", line=line, why=why)


def misplaced(records, work_item_id, specs):
    """`[(path, place)]` for each misplaced record file in the work item's
    directory under SPECS (`threads`) in RECORDS, sorted: a regular file, or
    a link to one, whose
    name is the last part of a record this reads in the directory, the
    closing memo (`GAPS`), `DESIGN` or `PLAN`, and
    whose path from the directory is not that record's. PATH is that path,
    and PLACE is the record's.

    Only the exact name is read, and no file's content: whether such a file
    holds what its record would is the settling session's to judge. A linked
    directory is not followed."""
    places = {p.rsplit("/", 1)[-1]: p for p in (GAPS, DESIGN, PLAN)}
    top = gitcmd.under_root(records, f"{specs}/{work_item_id}")
    out = []
    for here, _dirs, names in os.walk(top):
        for name in names:
            place = places.get(name)
            path = os.path.join(here, name)
            if place is None or not os.path.isfile(path):
                continue
            rel = gitcmd.git_path(os.path.relpath(path, top))
            if rel != place:
                out.append((rel, place))
    return sorted(out)


def judgments(records, ids, specs):
    """`(groups, unread)` for the plans of IDS under SPECS (`threads`) in
    RECORDS, as they stand in the working tree, where the open rows are read
    too.

      groups  `[(judged against, [(id, rounds, [(line, date, judgment,
              grounds)])])]`: every row of each plan's *Judgments of the run*,
              grouped by its `Judged against` cell exactly as written, each
              group and each work item in the order IDS lists them first.
              `rounds` is how many `round-N.md` the work item's
              `trail/rounds/` holds (`lib/routing.py#rounds`), or None
              where it holds records this cannot count
              (`lib/routing.py#rounds_unreadable`): a link or a
              directory nothing can list, which holds a review git carries
      unread  `[(id, why)]` for each line `plan_rows` names as not read

    Each plan is read by `plan_rows`, the reader the plans earlier settles
    removed are read by (`earlier_judgments`). A plan with no such section
    and no near heading holds no judgment and is in neither."""
    routing = sibling.load(ROUTING)
    groups, unread = {}, []
    for work_item_id in ids:
        text = read_text(records, f"{specs}/{work_item_id}/{PLAN}")
        if text is None:
            continue
        rows, whys = plan_rows(text)
        unread += [(work_item_id, why) for why in whys]
        if not rows:
            continue
        where = gitcmd.under_root(records, f"{specs}/{work_item_id}")
        # `routing.rounds` returns [] both for no record and for a
        # `trail/rounds` it cannot list; `rounds_unreadable` says which.
        rounds = (
            None if routing.rounds_unreadable(where) else len(routing.rounds(where))
        )
        for line, date, judgment, grounds, against in rows:
            members = groups.setdefault(against, {})
            members.setdefault(work_item_id, (rounds, []))[1].append(
                (line, date, judgment, grounds)
            )
    return (
        [
            (against, [(i, r, held) for i, (r, held) in members.items()])
            for against, members in groups.items()
        ],
        unread,
    )


def plan_rows(text):
    """`(rows, unread)` for one plan's TEXT, the one reader of *Judgments of
    the run* for the released plans and the removed ones alike.

      rows    `[(line, date, judgment, grounds, judged against)]`, each row
              of the section's table but the template's blank one, with its
              line in TEXT
      unread  `[why]`: each heading whose letters, case folded, are the
              section's and that is not it, at its line; a section holding
              no table under the exact header; a table that stops at a row
              it cannot read

    A heading inside a fence or an HTML comment is no heading
    (`lib/lines.py#live_lines`). The table is read through
    `lib/tables.py#gfm_table` over the section's lines alone, and
    nothing here grades a cell."""
    sections = sibling.load(SECTIONS)
    tables = sibling.load(TABLES)
    lines = sibling.load(BLOCKS).gfm_lines(text)
    marks = sections.headings(lines)
    unread = [
        NEAR_JUDGMENTS.format(line=n + 1, written=lines[n].strip(), heading=JUDGMENTS)
        for n, _lv, t in marks
        if t != JUDGMENTS and sections.letters(t) == sections.letters(JUDGMENTS)
    ]
    if not any(t == JUDGMENTS for _n, _lv, t in marks):
        return [], unread
    span, why = sections.section_lines(text, JUDGMENTS)
    if span is None:
        return [], [*unread, why]
    first, last = span
    rows, refusals = tables.gfm_table(
        "\n".join(lines[first - 1 : last]), JUDGMENTS_HEADER
    )
    return (
        [(first - 1 + line, *cells) for line, cells in rows if any(cells)],
        unread + refusals[:1],
    )


def removed_plan_re():
    """A path the history lists that is a work item's plan under any records
    root, `<name>/<threads>/<id>/frame/plan.md` with `<name>` one directory
    at the repository's top of any name, and nothing else, the id captured.
    `<threads>` is `WORK_ITEMS`, and `<id>` is a work item's id,
    `<unix-epoch-seconds>-<slug>` (`skills/implement/SKILL.md`). The names an earlier root took are the
    history's, so none is kept here."""
    return re.compile(
        rf"[^/]+/{re.escape(WORK_ITEMS)}/([0-9]+-[^/]+)/{re.escape(PLAN)}"
    )


def deleted_plans(root, ref, present):
    """`[(commit, id, path)]` for the plans commits on REF deleted under a
    records root of any name (`removed_plan_re`) whose work items have no
    directory among PRESENT, newest commit first, `commit` being `[hash,
    short hash, subject]`. Each work item is listed once, at the newest
    commit that deleted its plan under any name, so a commit that only moves
    a plan from one root's name to another's lists none of it. One `git log
    -z --no-renames --full-history --diff-filter=D` of REF lists the
    deletions, over the whole history because the names are not known
    beforehand: `-z` so that no path is quoted, and `--no-renames` so that a
    deletion beside a similar added path, such as another work item's plan,
    is not paired with it as a rename. A merge shows no diff in it, so a
    deletion is listed at the commit that made it, and a plan only a
    merge's own resolution deleted is not listed. Raises `RuntimeError`,
    saying what `git` said, where it fails."""
    listed = git_out(
        root,
        "log",
        "-z",
        "--no-renames",
        "--full-history",
        "--diff-filter=D",
        "--name-only",
        "--format=%x01%H %h %s",
        ref,
    )
    deleted, seen = [], set()
    removed_plan = removed_plan_re()
    for commit, path in listed_paths(listed):
        matched = removed_plan.fullmatch(path)
        if not matched or matched.group(1) in seen:
            continue
        seen.add(matched.group(1))
        if matched.group(1) not in present:
            deleted.append((commit, matched.group(1), path))
    return deleted


def removed_by(deleted):
    """The full hash of each commit that deleted a plan of DELETED
    (`deleted_plans`), newest first, each once."""
    return list(dict.fromkeys(full for (full, _s, _t), _i, _p in deleted))


def removing_commits(root, ref, present):
    """The full hash of each removing commit on REF, newest first, before the
    window of the default dry run applies: a commit at which a plan is read
    by `earlier_judgments`, so one whose every deleted plan is read at a newer
    deletion, or belongs to a directory among PRESENT, is none. `[]` where no
    commit removed a plan. Raises `RuntimeError`, saying what `git` said,
    where it fails."""
    return removed_by(deleted_plans(root, ref, present))


def adding_plans(root, ref):
    """`{id: (commit, short hash, pull request number or None)}` for the
    work items whose `frame/plan.md` a commit on REF adds under a records
    root of any name (`removed_plan_re`), from the oldest commit that adds
    the plan of the work item under any name. One `git log` over the whole
    history, with `--no-renames` and `-z` as `adding_commits` has them.
    Raises `RuntimeError`, saying what `git` said, where it fails."""
    listed = git_out(
        root,
        "log",
        "-z",
        "--no-renames",
        "--full-history",
        "--diff-filter=A",
        "--name-only",
        "--format=%x01%H %h %s",
        ref,
    )
    plan = removed_plan_re()
    added = {}
    # The log lists the newest commit first, so the oldest add of a work
    # item's plan is the one written last.
    for (full, short, subject), path in listed_paths(listed):
        if matched := plan.fullmatch(path):
            added[matched.group(1)] = (full, short, pull_request_number(subject))
    return added


def earlier_judgments(root, ref, present, every=False):
    """`(groups, unread, older)` for the `frame/plan.md` files commits on REF
    deleted under a records root of any name (`removed_plan_re`) whose work
    items have no directory among PRESENT, the ids `work_items(records,
    specs)` lists: the plans earlier settles removed. A removing commit is
    one at which a plan is read here (`removing_commits`), so a commit whose
    every deleted plan is read at a newer deletion, or belongs to a
    directory that stands, is none. The plans of the `EARLIER_WINDOW` newest
    removing commits are read, and under EVERY those of all of them.

      groups  `[(judged against, [(id, released, tag, removed,
              [(coordinate, date, judgment, grounds)])])]`, grouped by the `Judged
              against` cell exactly as written, in the order first met:
              the removing commits newest first, and within one commit the
              plans in the order git lists them. `released` is the lowest
              `vX.Y.Z` tag that holds the commit adding the plan under any
              name (`adding_plans`, `versions`), or the sentence saying none
              does, and `tag` that tag alone, or None. `removed` is `(short
              hash, pull request number or
              None)`, the number read by `pull_request_number`. A coordinate
              is `<short>^:<name>/threads/<id>/frame/plan.md:<line>`, the
              path at the commit's parent
      unread  `[(where, why)]`: what `plan_rows` names for a plan, a plan
              git holds no text for, with what `git cat-file` answered, and
              a plan whose path holds a newline, which the batch cannot
              ask for, each at its `<short>^:` path; and a `git` that fails, with
              what it said, where `where` is empty and no row is read
      older   how many removing commits past the window were not read: 0
              under EVERY, and where the deletions' `git log` fails. A
              batched read that fails leaves it standing, since the
              deletions it counts were listed

    Each plan is read once, at the parent of the newest commit that deleted
    it (`deleted_plans`). The plans' texts (`blobs`) and their adding
    commits (`adding_plans`) are each read in one batched call, and the
    tags that hold those in the three of `versions`, so the calls made do
    not grow with the number of plans. Nothing here matches, counts or
    filters a row by its cells: whether two rows are one kind is the
    settling session's to judge."""
    try:
        deleted = deleted_plans(root, ref, present)
    except RuntimeError as failed:
        return [], [("", str(failed))], 0
    # The log lists commits newest first, so the removing commits are met in
    # that order, and the window is the deletions of the first ones met.
    removing = removed_by(deleted)
    older = 0
    if not every and len(removing) > EARLIER_WINDOW:
        kept = set(removing[:EARLIER_WINDOW])
        older = len(removing) - EARLIER_WINDOW
        deleted = [d for d in deleted if d[0][0] in kept]
    # `git cat-file --batch` reads one name per line (`blobs`), so a path
    # holding a newline is named here and never asked for: asked, it would
    # read as two names and shift the answer of every plan after it.
    split = [
        (f"{work_item_id}  {short}^:{path}", NO_ONE_LINE)
        for (_full, short, _subject), work_item_id, path in deleted
        if "\n" in path
    ]
    deleted = [d for d in deleted if "\n" not in d[2]]
    if not deleted:
        return [], split, older
    try:
        texts = blobs(root, [f"{full}^:{path}" for (full, _s, _t), _i, path in deleted])
        added = adding_plans(root, ref)
        labels = versions(root)
    except RuntimeError as failed:
        return [], [("", str(failed))], older
    groups, unread = {}, split
    for ((_full, short, subject), work_item_id, path), (text, answer) in zip(
        deleted, texts, strict=True
    ):
        where = f"{short}^:{path}"
        if text is None:
            unread.append(
                (f"{work_item_id}  {where}", NO_PLAN_TEXT.format(answer=answer))
            )
            continue
        adding, added_short, _number = added.get(work_item_id, (None, None, None))
        tag = None
        if adding is None:
            released = NO_ADDING_COMMIT.format(ref=ref)
        elif (tag := labels.get(adding)) is None:
            released = NO_RELEASE_TAG.format(commit=added_short)
        else:
            released = f"released in {tag}"
        rows, whys = plan_rows(text)
        unread += [(f"{work_item_id}  {where}", why) for why in whys]
        removed = (short, pull_request_number(subject))
        for line, date, judgment, grounds, against in rows:
            members = groups.setdefault(against, {})
            members.setdefault(work_item_id, (released, tag, removed, []))[3].append(
                (f"{where}:{line}", date, judgment, grounds)
            )
    return (
        [
            (against, [(i, *member) for i, member in members.items()])
            for against, members in groups.items()
        ],
        unread,
        older,
    )


def no_item_listing(root, ref, present):
    """`(note, listed)` for the commits of REF that add no work item: the
    reading `no_item_commits.py#listing` makes of the range that opens after
    the newest removing commit (`removing_commits`), or, where none removed a
    plan, after the oldest commit adding a file inside a work item's
    directory. `listed` is its `[(short hash, date, subject, trailer)]`.
    `note` is the one sentence the section opens with, and is "" where the
    section needs none: `NO_ITEM_START` where the range opened after a work
    item's first commit and commits are listed, `NO_ITEM_NO_START` where the
    ref holds no commit to open it after, and `NO_ITEM_UNLISTED` with what git
    said where a `git` fails, in which case none is listed. This script
    matches no commit to a route: whether a listed commit is one is the
    settling session's to judge."""
    try:
        removing = removing_commits(root, ref, present)
        start, listed = sibling.load(NO_ITEM).listing(
            root, ref, removing[0] if removing else None, git_out
        )
    except RuntimeError as failed:
        return NO_ITEM_UNLISTED.format(why=failed), []
    if removing:
        return "", listed
    if start is None:
        return NO_ITEM_NO_START.format(ref=ref), []
    return (NO_ITEM_START.format(ref=ref, short=start[1]) if listed else ""), listed


def timeline(root, ref, ids, records, specs, merged=None):
    """The released work items IDS, under SPECS (`threads`), as the dry run
    lists their sections: what `changed_sections.py#read` names as the places
    their commits changed, grouped by place and ordered by merge order.

    Where the root is shared, the merge order is the commits that add the
    designs, or a design-less work item's first file
    (`changed_sections.py#order`). In local mode no ref holds a
    design, a work item's commit is its pull request's merge commit, MERGED
    names it, `{id: (number, merge commit)}`, and the merge order is theirs
    (`changed_sections.py#merge_order`). Each group carries its work items and
    the pairs of them no ancestry orders. A work item whose commits changed no
    section is in `plain`, and a commit `git` could not read is in `unread`.
    `designs` is the set of the work items whose directory holds a
    `frame/design.md`."""
    sections = sibling.load(SECTIONS)
    reading = sections.read(root, ref, ids, specs, policy_root(root), git_out, merged)
    held = [i for i in ids if i in reading.places]
    ordered = []
    if held and merged is None:
        ordered = sections.order(root, ref, held, specs)
    elif held:
        ordered = sections.merge_order(root, ref, [(i, merged[i][1]) for i in held])
    commits = dict(ordered)
    same = sections.overlapping(lambda rel: read_text(root, rel))
    groups = []
    for places, members in sections.group(
        [(i, reading.places[i]) for i, _ in ordered], same
    ):
        groups.append(
            {
                "places": [
                    (p, *sections.section_lines(read_text(root, p[0]), p[1]))
                    for p in places
                ],
                "items": members,
                "unordered": sections.unordered(
                    root, [(i, commits[i]) for i in members]
                ),
            }
        )
    return {
        "groups": groups,
        "plain": [i for i in ids if i not in reading.places],
        "unread": reading.unread,
        "designs": {i for i in ids if has_spec(records, i, specs)},
    }


def place_line(p, span, why):
    """A group's place as a person reads it, with its lines or why none."""
    file, section = p
    named = f"{file} section `{section}`" if section else f"{file}, no section"
    if span:
        return f"place: {named}, at {file}:{span[0]}-{span[1]}"
    return f"place: {named}: {why} in the working tree"


def design_line(work_item_id, specs, designs):
    """A work item as a group or the plain list names it: its id and its
    design's path under SPECS (`threads`), or the words that it has none."""
    where = f"{specs}/{work_item_id}/{DESIGN}" if work_item_id in designs else NO_DESIGN
    return f"{work_item_id}  {where}"


# --- the dry run -----------------------------------------------------------


def records_of(root, home):
    """`(local, records)` for the repository at ROOT whose resolved `agentory/`
    root is HOME: whether it is in local mode, and the directory every
    `agentory/threads/<id>/` path is read and removed under. That is ROOT where the
    root is shared, directly under it by either of its names, and the common
    git directory that holds it in local mode; every other read stays on
    ROOT."""
    local = os.path.realpath(os.path.dirname(home)) != os.path.realpath(root)
    return local, (os.path.dirname(home) if local else root)


def survey(root, ref, home=None, every=False):
    """What the dry run prints, and where `--apply` gets *released*.

    HOME is the resolved `agentory/` root, `<root>/agentory` when it is None, the
    name `lib/optin.py#HOME` gives. Where it is anywhere but directly under
    ROOT the root is in local mode: the work items are read under the
    directory holding it, and released is asked of `gh` and git
    (`released_local`) rather than read from REF's tree. Every work item
    path opens with `threads(home)`. EVERY is `--all-earlier`, which
    `earlier_judgments` reads every removing commit's plans under.

    **`--apply` does not take its candidates from here.** It reads the
    directories and the records from the tree again, because a
    classification made for a printed list is not a guard on a destructive
    act. What it takes from here is `released`, which only git answers, and
    in local mode `gh` with git, and `records`, the directory the root is in.

    None where `ref` does not resolve. Raises `Unasked` where local mode
    needs `gh` and it cannot be asked."""
    home = home or gitcmd.under_root(root, sibling.load(OPTIN).HOME)
    local, records = records_of(root, home)
    specs = threads(home)
    present = work_items(records, specs)
    merged, why = None, {}
    if local:
        if not resolves(root, ref):
            return None
        merged, why = released_local(root, records, ref, present, specs)
        on_base = set(merged)
    else:
        on_base = released(root, ref, specs)
        if on_base is None:
            return None
    reader = sibling.load(READER)
    ids = [i for i in present if i in on_base]
    found = {
        "ref": ref,
        "local": home if local else None,
        "records": records,
        "threads": specs,
        "released": ids,
        "unreleased": [i for i in present if i not in on_base],
        "merged": merged or {},
        "why": why,
        "timeline": timeline(root, ref, ids, records, specs, merged),
        "rows": open_rows(root, records, ids, reader, specs),
        "fences": fences(records, ids, reader, specs),
        "misplaced": [(i, held) for i in ids if (held := misplaced(records, i, specs))],
        "judgments": judgments(records, ids, specs),
        "earlier": earlier_judgments(root, ref, present, every),
        "no_item": ("", []) if local else no_item_listing(root, ref, present),
    }
    found["citations"], found["readers"] = citations(root, ids, specs)
    return found


# --- the directories a person names ----------------------------------------


def named_directory(root, home, given):
    """`(rel, None)` for a `--from` GIVEN naming a directory of the working
    tree at ROOT outside the `agentory/` root HOME, REL its path from ROOT
    written with `/`, or `(None, refusal)`. GIVEN is read from the directory
    this runs in, and every path is compared resolved; a refusal names it as
    it was read, before links are resolved."""
    read = os.path.abspath(given)
    path = os.path.realpath(read)
    top = os.path.realpath(root)
    if not os.path.isdir(path):
        return None, FROM_NOT_A_DIRECTORY.format(given=given, path=read)
    if not gitcmd.inside(path, top):
        return None, FROM_OUTSIDE.format(given=given, root=root, path=read)
    if gitcmd.inside(path, os.path.realpath(home)):
        return None, FROM_UNDER_ROOT.format(given=given, home=home, path=read)
    return gitcmd.git_path(os.path.relpath(path, top)), None


def git_fields(root, *args):
    """The NUL-separated fields of `git ARGS` run at ROOT with every
    pathspec literal, or [] where git exits non-zero."""
    r = gitcmd.git(root, "--literal-pathspecs", *args, binary=True)
    if r.returncode != 0:
        return []
    return r.stdout.decode("utf-8", "replace").split("\0")


def history(root, rel):
    """`(added, last)` for the files under REL as HEAD's history holds them,
    from one `git log --no-renames --name-status --cc`, oldest first:
    `added` is `{path: (place, commit)}` for the last commit adding each
    path, PLACE its position in the log, and `last` is `{path: commit}` for
    the last commit changing it. A commit is its short hash and date. A
    HEAD with no commit gives neither.

    The log names a path at a commit with a status of one letter per
    parent, the path compared with that parent; a commit with one parent,
    or none, has one letter. With renames off a letter is `A` (the parent
    does not hold the path, and this commit does), `M` (both hold it, with
    other content), `T` (both hold it, as another type of file) or `D` (the
    parent holds it, and this commit does not). A merge is named at a path
    where its result there differs from every parent's, however it came to
    differ, and nowhere else: a merge whose result at the path is one
    parent's names nothing. `--name-status` names such a merge even where
    `--cc -p` would print no hunk of it, as for a merge with no conflict
    that took one parent's edit at each hunk. The letters of one status
    are either all `D` or all from `A`, `M` and `T`.

    One rule reads every shape. **A status with no `D` changes the path,
    and a status whose letters are all `A` also adds it**: `A` on an
    ordinary commit, and `AA` or `AAA` on a merge that wrote a file no
    parent holds, add it; `M`, `T`, `MM`, `AM` or `MA` change content some
    earlier commit added. **A status of `D` letters adds and changes
    nothing**: the commit took the path out of its own tree, and a
    deletion on one line of history says nothing of the content HEAD holds
    from another. A path HEAD holds again only untracked keeps the dates of
    its history before the deletion; this reads no tree, and the listing
    prints what the walk read."""
    fields = git_fields(
        root, "log", "-z", "--full-history", "--topo-order", "--reverse",
        "--no-renames", "--name-status", "--cc", "--format=%x01%h %cs", "HEAD", "--", rel,
    )  # fmt: skip
    added, last, commit, status = {}, {}, None, None
    for place, field in enumerate(fields):
        if status is not None:
            if "D" not in status:
                last[field] = commit
                if set(status) == {"A"}:
                    added[field] = (place, commit)
            status = None
            continue
        field = field.lstrip("\n")
        if field.startswith("\x01"):
            commit = field[1:]
        elif field:
            status = field
    return added, last


def changed(root, rel):
    """The tracked paths under REL whose working tree, staged or not,
    differs from HEAD, read with renames off so each field is one path."""
    diff = ("diff", "HEAD", "--name-only", "-z", "--no-renames", "--", rel)
    return {p for p in git_fields(root, *diff) if p}


# What a named directory's documents are: every file git lists under it,
# tracked or untracked, and none it ignores.
LISTED = ("ls-files", "-z", "--cached", "--others", "--exclude-standard")


def documents(root, named):
    """`[(rel, [(path, added, last, changed)])]` for each directory NAMED,
    `/`-joined from ROOT, in the order named. A document is every file `git
    ls-files --cached --others --exclude-standard` lists under it, once: a
    path listed already, by this directory or an earlier one, is not listed
    again. ADDED and LAST are the commits `history` reads, each None for a
    file no commit adds; CHANGED is whether `changed` names it. Documents
    are in the order of their adding commits, then those no commit adds in
    path order."""
    seen, out = set(), []
    for rel in named:
        held = []
        for p in git_fields(root, *LISTED, "--", rel):
            if p and p not in seen:
                seen.add(p)
                held.append(p)
        added, last = history(root, rel)
        touched = changed(root, rel)
        dated = sorted((p for p in held if p in added), key=lambda p: added[p][0])
        undated = sorted(p for p in held if p not in added)
        out.append(
            (
                rel,
                [(p, added[p][1], last[p], p in touched) for p in dated]
                + [(p, None, None, False) for p in undated],
            )
        )
    return out


def write_documents(listed, out):
    """The listing `documents` read, under its heading."""
    out.write(f"{DOCUMENTS_HEADING}\n")
    for rel, held in listed:
        out.write(f"\nfrom {rel}/: {console.plural(len(held), 'document')}\n")
        for path, added, last, touched in held:
            if added is None:
                out.write(f"    {path}  {NO_COMMIT}\n")
                continue
            said = f"  {CHANGED}" if touched else ""
            out.write(f"    {path}  added {added}  last changed {last}{said}\n")


# A path into a work item directory, however it is spelled before
# `WORK_ITEMS` and its `/`. The name may be cut short with an ellipsis, which
# is how this repository's prose abbreviates a long id; a marker and a bare id
# carry no `/` after the name, so neither is read as a citation.
CITATION_RE = re.compile(re.escape(WORK_ITEMS) + r"/(\d{6,}[^\s/`'\"()\[\]|<>*]*)/")
ELLIPSES = ("…", "...")


def names(name, work_item_id):
    """Whether a cited directory name, possibly abbreviated, is this id."""
    for dots in ELLIPSES:
        if name.endswith(dots):
            stem = name[: -len(dots)]
            return bool(stem) and work_item_id.startswith(stem)
    return name == work_item_id


def tracked_text(root, specs):
    """`(repo-relative path, text)` for every tracked text file outside
    SPECS (`threads`). A file holding a NUL byte is binary and skipped."""
    for rel in git_fields(root, "ls-files", "-z"):
        if not rel or rel.startswith(specs + "/"):
            continue
        try:
            with open(gitcmd.under_root(root, rel), "rb") as f:
                data = f.read()
        except OSError:
            continue
        if b"\0" in data:
            continue
        yield rel, data.decode("utf-8", "replace")


def citations(root, work_item_ids, specs):
    """`({id: ["path:line", ...]}, [tests/ files naming agentory/threads])`.

    A path outside `agentory/threads/`, SPECS (`WORK_ITEMS`), that cites into a
    directory `--apply` removes stops resolving when it goes, and every
    `tests/` file that reads SPECS is a check the skill says has to be
    answered first. One scan of the tracked tree answers both."""
    cited = {i: [] for i in work_item_ids}
    readers = []
    if not work_item_ids:
        return cited, readers
    for rel, text in tracked_text(root, specs):
        if rel.startswith(TESTS) and specs in text:
            readers.append(rel)
        if f"{WORK_ITEMS}/" not in text:
            continue
        for number, line in enumerate(text.split("\n"), start=1):
            for m in CITATION_RE.finditer(line):
                for work_item_id in work_item_ids:
                    if names(m.group(1), work_item_id):
                        where = f"{rel}:{number}"
                        if where not in cited[work_item_id]:
                            cited[work_item_id].append(where)
    return cited, sorted(readers)


def write_not_read(unread, write):
    """The lines of what `earlier_judgments` could not read, UNREAD."""
    for where, why in unread:
        write(f"    {where + '  ' if where else ''}not read: {why}\n")


def write_older(older, write):
    """The line counting the OLDER removing commits left unread, if any."""
    if older:
        commits = console.plural(older, "older commit")
        write(f"\n{EARLIER_OLDER.format(commits=commits)}\n")


def report_earlier_rows(found, wanted, out):
    """`--earlier-rows`: the section of the judgments earlier settles removed,
    alone, with the rows of the documents WANTED names, None among them being
    the flag with no value (`earlier_counts.py#named`). It refuses nothing, so
    it exits 0."""
    write = out.write
    groups, unread, older = found["earlier"]
    kept, missed = sibling.load(EARLIER).named(groups, wanted)
    write(f"{EARLIER_ROWS_HEADING}\n")
    write_not_read(unread, write)
    for against, members in kept:
        write(f"\njudged against: {against or 'an empty cell'}\n")
        for work_item_id, released, _tag, (short, number), held in members:
            by = f"{short} (#{number})" if number is not None else short
            write(f"    {work_item_id}  {released}; removed by {by}\n")
            for where, date, judgment, grounds in held:
                write(f"        {where}  {date}  {judgment}\n")
                write(f"            grounds: {grounds}\n")
    if missed:
        write("\n")
        for value in missed:
            write(f"    {NO_ROW_NAMES.format(value=value)}\n")
    elif None in wanted and not groups:
        write(f"    {NO_ROW_READ}\n")
    write_older(older, write)
    return 0


def report(found, ref, out):
    """The dry run: the groups, the designs to read whole, the open rows, the
    files named like a record and not read, the judgments, the counts by
    document of the judgments earlier settles removed, the commits that add no work item, the documents of
    the named directories where `main` put them in FOUND, and what `--apply`
    removes. It refuses nothing, so it exits 0. In local mode
    it names the root first, lists each released work item with the pull
    request that merged it and each unreleased one with why, and says no
    commit holds what `--apply` removes."""
    write = out.write
    t = found["timeline"]
    local = found["local"]
    specs = found["threads"]
    rows = dict(found["rows"])
    count = sum(len(r) for r in rows.values())
    total = len(found["released"])
    if local:
        write(LOCAL_LINE.format(home=local))
    write(
        f"released at {ref}: {console.plural(total, 'work item')}; "
        f"{len(found['unreleased'])} unreleased and untouched\n"
        f"    {console.plural(len(t['groups']), 'group')}, {len(t['plain'])} to "
        f"read whole; {console.plural(count, 'open row')} in "
        f"{console.plural(len(rows), 'record')}\n"
    )
    if local and found["released"]:
        write(f"\n{MERGED_HEADING}\n")
        for work_item_id in found["released"]:
            number, commit = found["merged"][work_item_id]
            write(
                f"    {work_item_id}  pull request #{number}  merge commit {commit}\n"
            )
    if local and found["unreleased"]:
        write(f"\n{UNMERGED_HEADING}\n")
        for work_item_id in found["unreleased"]:
            write(f"    {work_item_id}  {found['why'][work_item_id]}\n")
    unordered = UNORDERED_LOCAL if local else UNORDERED
    if t["groups"]:
        write(f"\n{GROUPS_HEADING}\n")
        for n, g in enumerate(t["groups"], 1):
            write(f"\ngroup {n}\n")
            for p, span, why in g["places"]:
                write(f"    {place_line(p, span, why)}\n")
            for k, work_item_id in enumerate(g["items"], 1):
                write(f"    {k}. {design_line(work_item_id, specs, t['designs'])}\n")
            for a, b in g["unordered"]:
                write(f"    {unordered.format(a=a, b=b)}\n")
    if t["unread"]:
        write(f"\n{UNREAD_HEADING}\n")
        for work_item_id, why in t["unread"]:
            write(f"    {work_item_id + '  ' if work_item_id else ''}{why}\n")
    if t["plain"]:
        write(f"\n{PLAIN_HEADING}\n")
        for work_item_id in t["plain"]:
            write(f"    {design_line(work_item_id, specs, t['designs'])}\n")
    if rows:
        write(f"\n{ROWS_HEADING}\n")
        for work_item_id, held in found["rows"]:
            write(f"    {work_item_id}\n")
            for name, item, paths in held:
                write(f"        open in {name}: {item}\n")
                for path, present in paths:
                    there = "in the tree" if present else "not in the tree"
                    write(f"            `{path}` {there}\n")
    if found["fences"]:
        write(f"\n{FENCES_HEADING}\n")
        for work_item_id, held in found["fences"]:
            for name, line, why in held:
                write(f"    {fence_line(specs, work_item_id, name, line, why)}\n")
    if found["misplaced"]:
        write(f"\n{MISPLACED_HEADING}\n")
        for work_item_id, held in found["misplaced"]:
            for rel, place in held:
                path = f"{specs}/{work_item_id}/{rel}"
                write(f"    {MISPLACED.format(path=path, place=place)}\n")
    groups, unread = found["judgments"]
    if groups or unread:
        write(f"\n{JUDGMENTS_HEADING}\n")
        for work_item_id, why in unread:
            write(
                f"    {work_item_id}  {specs}/{work_item_id}/{PLAN}  not read: {why}\n"
            )
        for against, members in groups:
            write(f"\njudged against: {against or 'an empty cell'}\n")
            for work_item_id, rounds, held in members:
                counted = (
                    console.plural(rounds, "round")
                    if rounds is not None
                    else "its trail/rounds is not a directory this can list, "
                    "so no round was counted"
                )
                write(f"    {work_item_id}  {counted}\n")
                for line, date, judgment, grounds in held:
                    write(f"        {PLAN}:{line}  {date}  {judgment}\n")
                    write(f"            grounds: {grounds}\n")
    groups, unread, older = found["earlier"]
    if groups or unread or older:
        write(f"\n{EARLIER_HEADING}\n")
        write_not_read(unread, write)
        counted = [
            (against, tag, len(held))
            for against, members in groups
            for _id, _released, tag, _removed, held in members
        ]
        for line in sibling.load(EARLIER).count_lines(counted):
            write(f"    {line}\n")
        write_older(older, write)
    note, listed = found["no_item"]
    if note or listed:
        write(f"\n{NO_ITEM_HEADING}\n")
        if note:
            write(f"    {note}\n")
        for short, date, subject, trailer in listed:
            said = NO_ITEM_TRAILER.format(trailer=trailer) if trailer else ""
            write(f"    {short}  {date}  {subject}{said}\n")
    if "documents" in found:
        write("\n")
        write_documents(found["documents"], out)
    if found["released"]:
        write(f"\n{REMOVES_HEADING_LOCAL if local else REMOVES_HEADING}\n")
        for work_item_id in found["released"]:
            held = len(rows.get(work_item_id, []))
            when = (
                f"once its {console.plural(held, 'open row')} close" if held else "now"
            )
            write(f"    {specs}/{work_item_id}/  {when}\n")
            for where in found["citations"].get(work_item_id, []):
                write(f"        cited from {where}\n")
        write(f"\n{READERS_HEADING}\n")
        for rel in found["readers"] or ["none under tests/"]:
            write(f"    {rel}\n")
    write(
        "\nNothing was written and nothing was removed. The settling session "
        "writes the\nsections and closes the rows; `agentic settle --apply` removes.\n"
    )
    return 0


# --- the apply -------------------------------------------------------------

AFTER_HEADING = (
    "after the removals — the index and the one read, as `agentic fold` reads "
    "them; neither\nrefuses anything here:"
)


def write_after(root, policy, out):
    """The index rows owed and the documents past `Document token ceiling`,
    read by `fold_check.py` over the policy root the settling session wrote.
    A row it cannot read is said in its own sentence, never as a traceback
    after the removals."""
    fold = sibling.load(FOLD_CHECK)
    try:
        ceiling = fold.declared(fold.agentory_home(root))[0]
        lines = list(fold.index_problems(root, policy) or [])
        if ceiling is not None:
            lines += fold.past_ceiling_lines(
                fold.past_ceiling(root, policy, ceiling), ceiling
            )
    except fold.Unusable as refused:
        lines = [f"not read: {refused}"]
    if lines:
        out.write(f"\n{AFTER_HEADING}\n" + "".join(f"    {i}\n" for i in lines))


def closed_rows(records, directory, reader):
    """`[(item, what closed it)]` for each closed row of DIRECTORY's record
    under RECORDS in the working tree, read by
    `lib/gaps.py#check_text`."""
    text = read_text(records, f"{directory}/{GAPS}")
    if text is None:
        return []
    return [
        (row.item, row.closure)
        for row in reader.check_text(text).rows
        if not reader.is_open(row)
    ]


def kept_why(rows):
    """Why `--apply` keeps a directory ROWS holds, the entries
    `lib/gaps.py#open_record_rows` gives: a memo the reader cannot count is
    repaired as its entry's line says, and is never told to close rows the
    reader did not count; open rows are closed."""
    again = "and run `agentic settle --apply` again"
    if any(not item for _name, _said, item in rows):
        return (
            "its closing memo cannot be read as rows; repair it as the line "
            f"below says, then decide its rows, {again}"
        )
    return (
        f"its record holds {console.plural(len(rows), 'open row')}; close each "
        f"(`state: closed` with a `closure:` line) {again}"
    )


def apply(found, root, out):
    """Remove each released directory whose record holds no open row in the
    working tree and, where the root is shared, whose published note, where
    one is read, carries its entry (`notes`), printing the rows its record
    closed. Keep
    and name each one that still holds a row, and each one its note keeps.
    Under each directory's line, why no note was read, where none was, and
    each of its misplaced record files (`misplaced`), named as not read and
    deciding nothing. The directories are under `found["records"]`: the
    repository's top ROOT, or in local mode the common git directory, where
    no fragment is committed and no note is read.

    **The candidates are read from the tree again, not taken from `survey`**:
    a classification made for a printed list is not a guard on a destructive
    act; the misplaced record files are read again the same way. `found`
    gives *released*, which only git answers, and in local mode `gh` with
    git. Every directory is classified before the first removal, so the
    `Unasked` and `Unread` that `notes` raises leave every one in place."""
    reader = sibling.load(READER)
    records, specs = found["records"], found["threads"]
    ids = sorted(set(work_items(records, specs)) & set(found["released"]))
    held = {i: reader.open_record_rows(records, f"{specs}/{i}") for i in ids}
    noted = {}
    if not found["local"]:
        noted = notes(root, found["ref"], [i for i in ids if not held[i]], specs)
    removed, kept, kept_for_note = 0, 0, 0
    for work_item_id in ids:
        directory = f"{specs}/{work_item_id}"
        rows = held[work_item_id]
        unread = [
            f"    not read: {MISPLACED.format(path=f'{directory}/{rel}', place=place)}\n"
            for rel, place in misplaced(records, work_item_id, specs)
        ]
        unread += [
            f"    {fence_line(specs, work_item_id, name, line, why)}\n"
            for name, line, why in reader.open_record_notices(records, directory)
        ]
        if rows:
            kept += 1
            out.write(f"kept {directory}/: {kept_why(rows)}\n")
            for name, said, _item in rows:
                out.write(f"    open in {name}: {said}\n")
            out.write("".join(unread))
            continue
        keeps, line = noted.get(work_item_id, (False, None))
        if keeps:
            kept_for_note += 1
            out.write(f"{line}\n")
            out.write("".join(unread))
            continue
        closed = closed_rows(records, directory, reader)
        shutil.rmtree(gitcmd.under_root(records, directory))
        removed += 1
        out.write(f"removed {directory}/\n")
        if line:
            out.write(f"    {line}\n")
        out.write("".join(unread))
        for item, who in closed:
            out.write(f"    closed in {GAPS}: {item}\n")
            out.write(f"        what closed it: {who}\n")
    policy = policy_root(root)
    if os.path.isdir(gitcmd.under_root(root, policy)):
        write_after(root, policy, out)
    out.write(
        f"\nremoved {console.plural(removed, 'directory', 'directories')}; kept {kept} "
        f"with a row to close or a memo to repair and {kept_for_note} whose note "
        "lacks its entry\n"
    )
    return 1 if kept or kept_for_note else 0


def main(argv=None):
    """The dry run or the apply; the exit code is the verdict."""
    ap = argparse.ArgumentParser(
        prog="agentic settle",
        description="Show the sections the released work items' commits changed, and "
        "remove released work item directories.",
    )
    ap.add_argument(
        "--root", default=None, help="repository root (default: the one this is run in)"
    )
    ap.add_argument(
        "--released-at",
        default="origin/main",
        metavar="REF",
        help="the branch a release merges to. A work item is released when "
        "its directory is present there, or in local mode when this ref "
        "reaches the merge commit of the pull request from the work item's "
        "branch (default: origin/main)",
    )
    ap.add_argument(
        "--apply",
        action="store_true",
        help="remove each released work item directory whose record holds no "
        "open row in the working tree and, where the root is shared, whose "
        "version's published note, where one built from the fragments is read, "
        "carries its entry, and name each one kept",
    )
    ap.add_argument(
        "--from",
        dest="named",
        action="append",
        default=[],
        metavar="DIR",
        help="a directory outside agentory/ that a person names as holding decisions "
        "to fold, read from the directory this runs in: the dry run lists every "
        "document git lists under it, with the commit that added it and the "
        "commit that last changed it, and writes nothing there. Repeatable, and "
        "refused beside --apply",
    )
    ap.add_argument(
        "--all-earlier",
        action="store_true",
        help="count the judgments of the plans every commit on --released-at "
        "removed, where those of the two newest such commits are read without "
        "it. It prints no row of them by itself; --earlier-rows does. Refused "
        "beside --apply",
    )
    ap.add_argument(
        "--earlier-rows",
        action="append",
        nargs="?",
        metavar="DOCUMENT",
        help="print only the rows of the plans earlier settles removed: those "
        "whose cell names DOCUMENT, spelt as the dry run's count line prints "
        "it, or every row with no value. Repeatable, and refused beside "
        "--apply and --from",
    )
    args = ap.parse_args(argv)
    # `args.earlier_rows` is None without the flag, and holds None for each
    # time it was given with no value.
    if args.earlier_rows and args.apply:
        sys.stderr.write(EARLIER_ROWS_WITH_APPLY)
        return 2
    if args.earlier_rows and args.named:
        sys.stderr.write(EARLIER_ROWS_WITH_FROM)
        return 2
    if args.named and args.apply:
        sys.stderr.write(FROM_WITH_APPLY)
        return 2
    if args.all_earlier and args.apply:
        sys.stderr.write(EARLIER_WITH_APPLY)
        return 2
    # A git or `gh` command that did not answer is no answer to any of the
    # reads below, so the run stops with the runner's one line at the code
    # of an unusable tree, whichever read it was.
    try:
        # Its writes change nothing git answers it: the only read after them
        # asks where the common git directory is. So git answers each read
        # once in it (`lib/gitcmd.py#one_run`).
        with gitcmd.one_run():
            return _settled(args)
    except gitcmd.Failed as unanswered:
        sys.stderr.write(f"settle: {unanswered.line}\n")
        return 2


def _settled(args):
    """The run `main` parsed ARGS for, past the refusals of its flags: the
    dry run, `--apply`, `--from` or `--earlier-rows`, and its exit code."""
    root = os.path.abspath(args.root or os.getcwd())
    # The root is resolved through the one resolver, `lib/optin.py#home_at`,
    # handed the common git directory this also needs for the opt-out sentence.
    optin = sibling.load(OPTIN)
    # The repository's top, as `fold_check.py` resolves it: the policy root,
    # the tracked files and `tests/` are read from it, and a subdirectory
    # holds none of them. `repo_root` answers "" outside a repository, where
    # ROOT stays as given and the no-root refusal below answers.
    root = optin.repo_root(root) or root
    common = optin.git_common_dir(root)
    home = optin.home_at(root, common)
    if not home:
        if optin.opted_out(common):
            sys.stderr.write(
                f"settle: {root} has opted out — `{optin.SCRATCH}` is under "
                "its git directory, so every gate in this plugin reads it as "
                "a repository that never opted in and this command will "
                "remove nothing. Delete that file to turn them back on.\n"
            )
            return 2
        sys.stderr.write(
            f"settle: {root} has no agentory/threads/ at either place — nothing was "
            "read. This command settles work items, and a repository with "
            "none has nothing to settle.\n"
        )
        return 2
    named = []
    for given in args.named:
        rel, refused = named_directory(root, home, given)
        if refused:
            sys.stderr.write(refused)
            return 2
        named.append(rel)
    listed = documents(root, named) if named else None
    local, records = records_of(root, home)
    # A settled root is not an unusable one: an empty `agentory/threads/`, or
    # none in a fresh checkout of that commit, is where a complete settle ends.
    if not work_items(records, threads(home)):
        if listed is not None:
            write_documents(listed, sys.stdout)
            sys.stdout.write("\n")
        if local:
            sys.stdout.write(SETTLED_LOCAL.format(home=home))
        else:
            sys.stdout.write(SETTLED.format(root=root, specs=threads(home)))
        return 0

    try:
        found = survey(root, args.released_at, home, args.all_earlier)
    except Unasked as refused:
        sys.stderr.write(UNASKED.format(why=refused))
        return 2
    if found is None:
        sys.stderr.write(
            f"settle: --released-at {args.released_at} does not resolve in {root} — nothing was "
            "read. Without it every work item reads as unreleased and this "
            "would report nothing to settle, which is the one answer it must "
            "not give by accident.\n"
        )
        return 2
    if args.apply:
        try:
            return apply(found, root, out=sys.stdout)
        except Unasked as refused:
            sys.stderr.write(RELEASES_UNASKED.format(why=refused))
            return 2
        except Unread as refused:
            sys.stderr.write(NOTE_UNREAD.format(why=refused))
            return 2
    if args.earlier_rows:
        return report_earlier_rows(found, args.earlier_rows, out=sys.stdout)
    if listed is not None:
        found["documents"] = listed
    return report(found, args.released_at, out=sys.stdout)


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
