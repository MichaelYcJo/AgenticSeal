#!/usr/bin/env python3
"""checks-release: which release of the plugin a pull request's checks run
from, and that release on the runner.

  checks_release.py --into <dir>

Run by the pull-request workflow (`templates/setup/hygiene.yml`) as a step
of its own, from the clone of the plugin the workflow pins, with the
checked-out repository as the working directory. The checks that follow
read the root it names, so a pull request's body is composed again by the
release that composed it.

**What it reads.** The branch, from `GITHUB_HEAD_REF` as the check does
(`chain_check.py#declared_for_this_branch`) and from the checked-out branch
where that is unset; the `Branch` row of each `routing.md` under the
records root at HEAD, through `lib/routing.py`; the work item that names
the branch, and its `trail/gate.md`; in that file the last fence whose
opener is the `aicd` block's, its first line, which opens with `run:`; and
in that block the one line `plugin: <version>` (`lib/fields.py#PLUGIN`).
A work item of a repository whose `agentory/config.json` declares `Broad gate
check` holds no `trail/gate.md`, since no run is recorded there
(`lib/broad_gate_check.py`), so the state below where no record names a
release applies to it and its checks run from the pin. The repository
writes the workflow again with `agentic pr-checks remove` and then
`agentic pr-checks install` after a plugin update where its check reads
what the records' release wrote (`templates/setup/config.md` *Broad gate
check*). It reads no other line of the block, so a key a later release adds to the
run block is no refusal here: the check of that release judges it. A
`plugin:` line of another shape, or a second one, is named as not read, at
its line, and decides nothing. What a later release keeps readable is
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request*.

**What it does.**

  the record names this clone's release   nothing is cloned; the root of
                                          this clone is the checks' root
  the record names another release        `git clone --depth 1 --branch
                                          v<version>` from the `origin` of
                                          this clone into `--into`, which is
                                          then the checks' root
  no record names a release               nothing is cloned; the root of
                                          this clone, the pin, is the
                                          checks' root

Each state where no record names a release is one line that says which
state it is: no branch to read, no records root at HEAD, no work item that
names the branch or more than one, no `trail/gate.md`, no `aicd` block or a
last block that opens with another key, no `plugin:` line, a `plugin:` line
not read, a fence of the record that never closes, or a tree git did not
read. All of them exit 0 and leave the checks to the pin, because a pull
request with no work item has no record to follow.

The one line `AGENTIC_CHECKS=<absolute path>` is appended to the file
`GITHUB_ENV` names, on exit 0 and on no other exit. Exit 1 is a refusal
the script judged: a named release that cannot be cloned, whose clone
holds no `lib/stop_commands.py`, or an `--into` with a line break, which
the file `GITHUB_ENV` names would read as two lines. Exit 2 is a run that
is no workflow step or no repository: `GITHUB_ENV` unset or not
appendable, or a working directory in no repository. A named release is
never replaced by the pin, since a check from a release the record does not
name is the mismatch this script removes.

It writes only under `--into` and to the file `GITHUB_ENV` names, and
reads no draft state, so a draft, a rerun and two runs at once share
nothing. Standard library and `git`.
"""

import argparse
import os
import sys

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

BLOCKS = sibling.load("lib/blocks.py")
console = sibling.load("lib/console.py")
CORE = sibling.load("lib/core.py")
FIELDS = sibling.load("lib/fields.py")
GITCMD = sibling.load("lib/gitcmd.py")
OPTIN = sibling.load("lib/optin.py")
ROUTING = sibling.load("lib/routing.py")

ENV_VAR = "GITHUB_ENV"
HEAD_REF = "GITHUB_HEAD_REF"
# The variable the checks' steps read: the root they run from.
CHECKS = "AGENTIC_CHECKS"
# The clone's one file the wrapper of a release is.
WRAPPER = "lib/stop_commands.py"
REMOTE = "origin"

# What a line of the stdout says, one line a run.
PIN = "checks-release: the checks run from the pin, release {own}: {why}"
OWN = (
    "checks-release: `{record}` names release {version}, the one this clone "
    "is; the checks run from it"
)
CLONED = (
    "checks-release: `{record}` names release {version}; `{tag}` is cloned "
    "into {into} and the checks run from it"
)

# Why no record names a release, after the pin's line's colon.
NO_BRANCH = f"the branch cannot be read, {HEAD_REF} is unset and HEAD is detached"
NO_ROOT = f"the tree at HEAD holds no `{OPTIN.HOME}/` root, so no record is read"
NO_DECLARATION = (
    "no routing declaration at HEAD names `{branch}`, so the pull request "
    "has no work item"
)
MANY = "{count} routing declarations at HEAD name `{branch}`, which is not one answer"
NO_GATE = "`{item}` holds no `{gate}` at HEAD"
NO_BLOCK = "`{record}` holds no `aicd` block"
NOT_RUN = "the last `aicd` block of `{record}` does not open with `{run}`"
NO_LINE = "the last run block of `{record}` holds no `{plugin}` line"
NOT_READ = (
    "`{record}` line {number} is not read: it is a `{plugin}` line that is "
    "not `{plugin} ` and three whole numbers joined by `.`, or a second one "
    "in the block"
)
UNCLOSED = "`{record}` holds a fence that never closes at line {number}"
UNREAD = "git did not read the tree at HEAD ({said})"

# What a refusal says, on stderr.
NO_ENV = (
    f"checks-release: {ENV_VAR} is not set. This script is a step of a "
    "workflow, which names the file the checks' root is appended to"
)
ENV_CLOSED = (
    f"checks-release: {ENV_VAR} names {{path}}, which cannot be appended to ({{why}})"
)
NO_REPOSITORY = "checks-release: {cwd} is in no git repository"
LINE_BREAK = (
    f"checks-release: {{path}} holds a line break, which a file {ENV_VAR} "
    "names reads as two lines"
)
NO_ORIGIN = (
    "checks-release: `{record}` names release {version}, and this clone of "
    f"the plugin has no `{REMOTE}` to clone `{{tag}}` from ({{why}})"
)
CLONE_FAILED = (
    "checks-release: `{record}` names release {version}; cloning `{tag}` "
    "from {url} into {into} failed ({said})"
)
NO_WRAPPER = (
    "checks-release: `{record}` names release {version}, and the clone of "
    f"`{{tag}}` holds no `{WRAPPER}`. No gate of a release without it writes "
    f"the `{FIELDS.PLUGIN}` line, so the line was written by hand"
)


class Reading:
    """What the record says: `version` the release it names, or None, with
    `record` the path of the gate record read where one was, and `why` the
    sentence that says no release is named."""

    def __init__(self, version=None, record="", why=""):
        self.version = version
        self.record = record
        self.why = why


def _said(done):
    """The first line git printed to stderr, or its exit code where it
    printed none."""
    first = (done.stderr or "").strip().split("\n", 1)[0].strip()
    return first or f"exit {done.returncode}"


def _blob_texts(root, listed):
    """[text or None] for each `(path, blob id)` of LISTED, read by one `git
    cat-file --batch`; None for a blob git did not answer with its text."""
    if not listed:
        return []
    done = GITCMD.git(
        root,
        "cat-file",
        "--batch",
        given="".join(f"{blob}\n" for _path, blob in listed).encode(),
        binary=True,
    )
    if done.returncode != 0:
        return [None] * len(listed)
    names = [blob for _path, blob in listed]
    return [text for text, _answer in GITCMD.batch_texts(done.stdout, names)]


def _work_items(root):
    """`([(item directory, parsed declaration)], said)` of the `routing.md`
    files the tree at HEAD holds under the records root's work items, in
    path order; said is git's line where it did not answer, and "" where it
    did."""
    where = f"{OPTIN.HOME}/{OPTIN.WORK_ITEMS}/"
    done = GITCMD.git(root, "ls-tree", "-r", "-z", "HEAD", "--", where)
    if done.returncode != 0:
        return [], _said(done)
    listed = []
    for entry in (done.stdout or "").split("\0"):
        meta, _, path = entry.partition("\t")
        parts = meta.split()
        if len(parts) < 3:
            continue
        if path.rsplit("/", 1)[-1] == ROUTING.FILENAME:
            listed.append((path, parts[2]))
    found = []
    for (path, _blob), text in zip(listed, _blob_texts(root, listed), strict=True):
        parsed = ROUTING.parse(text or "")
        if parsed:
            found.append((path.rsplit("/", 1)[0], parsed))
    return found, ""


def _last_run_block(lines, walked):
    """`(first, body)` of the last fence of LINES, walked as WALKED, whose
    opener is the `aicd` block's, `first` its opener's 0-based index and
    `body` the indexes of its lines below it and above its closer;
    `(None, [])` where none is there."""
    openers = [i for i in sorted(walked.opens) if lines[i] in FIELDS.OPENERS]
    if not openers:
        return None, []
    first = openers[-1]
    last = first + 1
    while (
        last + 1 < len(lines)
        and walked.kinds[last + 1] == BLOCKS.FENCED
        and last + 1 not in walked.opens
    ):
        last += 1
    return first, list(range(first + 1, last))


def _plugin_line(record, text):
    """A `Reading` of TEXT, the gate record at the path RECORD, by the one
    line `lib/fields.py#PLUGIN` holds in the last `aicd` block."""
    lines = BLOCKS.gfm_lines(text)
    walked = BLOCKS.walk(lines)
    if walked.unclosed:
        number = walked.unclosed[0] + 1
        return Reading(
            record=record,
            why=UNCLOSED.format(record=record, number=number),
        )
    first, body = _last_run_block(lines, walked)
    if first is None:
        return Reading(record=record, why=NO_BLOCK.format(record=record))
    if not body or not lines[body[0]].startswith(FIELDS.RUN):
        return Reading(
            record=record,
            why=NOT_RUN.format(record=record, run=FIELDS.RUN),
        )
    shape = FIELDS.RUN_BLOCK.keys[FIELDS.PLUGIN].shape
    held = [i for i in body if lines[i].startswith(FIELDS.PLUGIN)]
    if not held:
        return Reading(
            record=record,
            why=NO_LINE.format(record=record, plugin=FIELDS.PLUGIN),
        )
    value = lines[held[0]][len(FIELDS.PLUGIN) + 1 :]
    ok = lines[held[0]].startswith(FIELDS.PLUGIN + " ") and shape.fullmatch(value)
    if len(held) > 1 or not ok:
        # The first line that is not one, otherwise the second of two.
        at = held[0] if not ok else held[1]
        return Reading(
            record=record,
            why=NOT_READ.format(record=record, number=at + 1, plugin=FIELDS.PLUGIN),
        )
    return Reading(version=value, record=record)


def named_release(root):
    """The `Reading` of the branch's work item at ROOT: the release its
    record names, or the sentence that says none is named."""
    branch = os.environ.get(HEAD_REF) or ROUTING.current_branch(root)
    if not branch:
        return Reading(why=NO_BRANCH)
    tree = GITCMD.git(root, "ls-tree", "HEAD", "--", OPTIN.HOME)
    if tree.returncode != 0:
        return Reading(why=UNREAD.format(said=_said(tree)))
    if not (tree.stdout or "").strip():
        return Reading(why=NO_ROOT)
    declared, said = _work_items(root)
    if said:
        return Reading(why=UNREAD.format(said=said))
    matching = [item for item, d in declared if d["branch"] == branch]
    if not matching:
        return Reading(why=NO_DECLARATION.format(branch=branch))
    if len(matching) > 1:
        return Reading(why=MANY.format(count=len(matching), branch=branch))
    item = matching[0]
    record = f"{item}/{OPTIN.GATE}"
    got = GITCMD.git(root, "cat-file", "blob", f"HEAD:{record}")
    if got.returncode != 0:
        return Reading(why=NO_GATE.format(item=item, gate=OPTIN.GATE), record=record)
    return _plugin_line(record, got.stdout or "")


def own_version():
    """The version this clone's manifest names, or None."""
    version = CORE.manifest(sibling.ROOT).get("version")
    return version if isinstance(version, str) else None


def clone_address():
    """`(url, "")` of this clone's `origin`, or `("", the refusal's why)`
    where this directory is no clone of its own or has no such remote."""
    root = sibling.ROOT
    top = GITCMD.git(root, "rev-parse", "--show-toplevel")
    held = (top.stdout or "").strip() if top.returncode == 0 else ""
    if not held or os.path.realpath(held) != os.path.realpath(root):
        return "", f"{root} is no clone of its own"
    url = GITCMD.git(root, "remote", "get-url", REMOTE)
    if url.returncode != 0 or not (url.stdout or "").strip():
        return "", _said(url)
    return url.stdout.strip(), ""


def clone_release(reading, into):
    """The clone of the release READING names, in INTO, as `(root, "")`, or
    `("", the refusal's line)`."""
    version, record = reading.version, reading.record
    tag = f"v{version}"
    url, why = clone_address()
    if not url:
        return "", NO_ORIGIN.format(record=record, version=version, tag=tag, why=why)
    done = GITCMD.git(
        os.getcwd(),
        "clone",
        "--quiet",
        "--depth",
        "1",
        "--branch",
        tag,
        "--",
        url,
        into,
    )
    if done.returncode != 0:
        return "", CLONE_FAILED.format(
            record=record,
            version=version,
            tag=tag,
            url=url,
            into=into,
            said=_said(done),
        )
    if not os.path.isfile(os.path.join(into, *WRAPPER.split("/"))):
        return "", NO_WRAPPER.format(record=record, version=version, tag=tag)
    return into, ""


def settle(root, into):
    """`(checks root, line, refusal)` for the repository at ROOT: the root
    the checks run from and the line that says why, or "" and the refusal
    where a named release is not on the runner."""
    reading = named_release(root)
    own = own_version()
    if reading.version is None:
        return sibling.ROOT, PIN.format(own=own or "unread", why=reading.why), ""
    if reading.version == own:
        said = OWN.format(record=reading.record, version=own)
        return sibling.ROOT, said, ""
    if "\n" in into or "\r" in into:
        return "", "", LINE_BREAK.format(path=into)
    checks, refused = clone_release(reading, into)
    if refused:
        return "", "", refused
    said = CLONED.format(
        record=reading.record,
        version=reading.version,
        tag=f"v{reading.version}",
        into=into,
    )
    return checks, said, ""


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="checks_release.py",
        description="Name the release the pull request's checks run from.",
    )
    parser.add_argument(
        "--into",
        required=True,
        help="where the release a record names is cloned",
    )
    args = parser.parse_args(argv)
    path = os.environ.get(ENV_VAR)
    if not path:
        print(NO_ENV, file=sys.stderr)
        return 2
    try:
        # Opened for append and closed, so a file that cannot take the line
        # is found before a clone is made.
        with open(path, "a", encoding="utf-8"):
            pass
    except OSError as exc:
        print(ENV_CLOSED.format(path=path, why=exc.strerror or exc), file=sys.stderr)
        return 2
    root = OPTIN.toplevel(os.getcwd())
    if not root:
        print(NO_REPOSITORY.format(cwd=os.getcwd()), file=sys.stderr)
        return 2
    checks, said, refused = settle(root, os.path.abspath(args.into))
    if refused:
        print(refused, file=sys.stderr)
        return 1
    try:
        with open(path, "a", encoding="utf-8") as out:
            out.write(f"{CHECKS}={checks}\n")
    except OSError as exc:
        print(ENV_CLOSED.format(path=path, why=exc.strerror or exc), file=sys.stderr)
        return 2
    print(said)
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
