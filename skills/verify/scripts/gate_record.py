#!/usr/bin/env python3
"""The pytest recorder `agentic gate` loads into every run it measures, and the
record that run leaves: `recording_env` is the environment a measured run is
handed, `read_record` reads what the recorder wrote for the sessions that
carry one key, and `RunRecord` is what comes back.

The command runs with a pytest recorder of the gate's own loaded, which
writes down, inside each pytest process the command starts, every test it ran
and its outcome. A pytest the command starts in turn records nothing, so each
session is counted once, by the process that ran its tests.
"""

import json
import os
import secrets
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")


# --- the reactive base comparison ------------------------------------------
#
# Which pytest process printed a line is not inferred, from the command's
# text or from what pytest printed: each such inference fixed one case and
# moved the guess one level up. The gate loads a recorder of its own into
# every run it measures, and the pytest process that collected a test is
# the process that writes that test's outcome down. No line pytest printed
# is read for a word, and no file is appended to any run.

# The recorder's directory, which holds the recorder and nothing else, so the
# command's interpreter is shown nothing else of this plugin's through
# `PYTHONPATH`. Beside the gate's modules, so a tree that ships its own gate
# ships its own recorder with it (`gate_copy`).
RECORDER_DIR = os.path.join(gate_pieces.HERE, "pytest_record")
RECORDER = "agentic_pytest_record"
# The four variables a measured run is handed, and the directory under the
# kept output the records go in. The two the recorder reads are its own
# module's names, written again here rather than imported, because the
# recorder runs in the command's interpreter and this file is never loaded there.
RECORD_KEY_VARIABLE = "AGENTIC_RECORD_KEY"
RECORD_DIR_VARIABLE = "AGENTIC_RECORD_DIR"
RECORDS = "records"
# The kept name of the command's one run at the base.
BASE_RUN = "suite-at-base"
# The kept name of the command's second run at `HEAD`, taken where the
# record of its first run there holds a failing file.
AGAIN_RUN = "suite-again"


def record_key(kind):
    """A key made fresh for one run: `head-<16 hex>` or `base-<16 hex>`.

    Fresh per run is what makes a record left in the directory by anything
    else — an earlier gate run into the same `--keep-output`, a test that
    writes there — carry another key, so the reader passes over it."""
    return f"{kind}-{secrets.token_hex(8)}"


def records_dir(keep):
    """The absolute directory every record of this gate run goes in. Absolute,
    because the command may `cd` before it starts pytest."""
    return os.path.join(os.path.abspath(keep), RECORDS)


def recording_env(keep, key):
    """The environment a run the gate measures is handed: this
    process's own, with the recorder's directory first on `PYTHONPATH`,
    ` -p agentic_pytest_record` appended to whatever `PYTEST_ADDOPTS` holds,
    and the recorder's two variables set — the records directory, made here,
    and `key`.

    Every pytest the command starts inherits all four. The first session in a
    process that finds the key claims it and takes it out of that process's
    environment, so a pytest it starts in turn — one a test spawns, an xdist
    worker — records nothing. A command that replaces either variable rather than
    adding to it takes the recorder away from its runs; `templates/setup/config.md`
    *What the gate reads when a test fails* says what that costs."""
    env = dict(os.environ)
    directory = records_dir(keep)
    os.makedirs(directory, exist_ok=True)
    env["PYTHONPATH"] = os.pathsep.join(
        part for part in (RECORDER_DIR, env.get("PYTHONPATH")) if part
    )
    env["PYTEST_ADDOPTS"] = f"{env.get('PYTEST_ADDOPTS', '')} -p {RECORDER}".lstrip()
    env[RECORD_DIR_VARIABLE] = directory
    env[RECORD_KEY_VARIABLE] = key
    return env


class RunRecord:
    """What the records carrying one key say about the run they came from.

    `sessions` is how many pytest sessions claimed the key. `failing` holds
    every file with a failing test, in any phase, or a failed collection, in
    the order the records first name it; `failing_cases` maps each such
    file to the set of case names of its failed lines, in any phase of the
    test and for a failed collection: the part of the line's node id after its
    first `::`, `""` for a collection of the file itself, and `None` for a
    failed line with no node id. The part before it is the file as pytest names
    it from its rootdir, which differs between the worktree at `HEAD` and the
    base's scratch worktree where a configuration file stands above one of
    them or the branch adds one, so the file is placed by its `path` and the
    case by what follows. `collected` every file any line names. A file is its
    path made relative to the run's worktree and
    spelled with `/`, or its absolute path where it lies outside the
    worktree. `unread` counts the lines of the keyed files that did not
    parse as an object, which the recorder never writes; another
    run's file is not counted. `counts` is how many reports pytest's own
    summary line counts under each category, over the keyed sessions, in
    the order each category was first written: a `test` line under its
    `category`, a failed collection under `error` and a skipped one under
    `skipped`, as pytest's terminal reporter counts them. `unplaced` sums the
    `end` lines' counts of the tests and collections the recorder wrote as
    no line, for want of a file of their own;
    `unplaced_red` sums only those of sessions whose `end` line shows a
    non-zero exit, because a session that exited 0 failed nothing, counted
    or not. `unended` counts the sessions that stopped
    part-way: those whose record holds no `end` line, because the process
    died or the recorder stopped writing; those whose `end` line says
    pytest stopped the session -- an interrupt, `pytest.exit()`, `-x` or
    `--maxfail`, a plugin's stop; and those whose `end` line shows an
    exit `RAN_TO_ITS_END` does not hold, the net for a stop no hook showed.
    `unpassed` counts the sessions that did not pass:
    every session `unended` counts, and every one whose `end` line shows an
    exit `PASSED_EXITS` does not hold, a red session that stopped nothing
    among them.

    Named apart from `Record`, which is a round record's home."""

    __slots__ = (
        "collected",
        "counts",
        "failing",
        "failing_cases",
        "sessions",
        "unended",
        "unpassed",
        "unplaced",
        "unplaced_red",
        "unread",
    )

    def __init__(self):
        self.sessions, self.unread, self.unplaced = 0, 0, 0
        self.unplaced_red, self.unended, self.unpassed = 0, 0, 0
        self.failing, self.collected, self.counts = {}, set(), {}
        self.failing_cases = {}


def record_path(path, worktree):
    """`path` as the comparison names a file: its `realpath` made relative to
    the `realpath` of `worktree`, with `/`, or its `realpath` where it is not
    under the worktree.

    `realpath` on both sides is not optional: pytest reports its rootdir
    resolved, and on macOS a `mkdtemp` directory and that rootdir spell one
    place `/var/…` and `/private/var/…`.
    """
    real = os.path.realpath(path)
    try:
        rel = os.path.relpath(real, os.path.realpath(worktree))
    except ValueError:
        # Another drive on Windows: not under the worktree.
        return real
    if rel.split(os.sep)[0] == os.pardir:
        return real
    return rel.replace(os.sep, "/")


# The `end` exits of a pytest session that ran to its end. A
# stop is read off the `end` line's `stopped` first: what pytest
# handed `pytest_keyboard_interrupt` and the session's `shouldfail` and
# `shouldstop`, which the recorder writes. The exit is the net for a stop no
# hook shows. pytest defines six, and its `wrap_session` gives each one this
# way:
#
#   0 OK, 1 TESTS_FAILED, 5 NO_TESTS_COLLECTED -- the run loop ran every test
#     it collected, or there were none. Held here. A stopped session gives
#     them too, and `stopped` is what tells it apart: `pytest.exit` with a
#     `returncode` of 0, 1 or 5 chooses one (an `exit` entry), and a run
#     without xdist that `-x` or `--maxfail` stops exits 1 (a `failures`
#     entry). A failed collection under `-x` exits 1 where another collector
#     starts after it, and 2 where it was the last one collected.
#   2 INTERRUPTED -- a `KeyboardInterrupt`, `pytest.exit()` with no code, the
#     run loop's `Interrupted`: a failed collection without `-x` or
#     `--continue-on-collection-errors` (no test runs), xdist under `-x` or
#     `--maxfail`, and `--stepwise` or another plugin that sets `shouldstop`.
#     Each also puts an entry in `stopped`.
#   3 INTERNAL_ERROR -- the run loop raised, a hook among the causes; and a
#     `pytest.exit()` in an xdist worker, which reaches the controller as an
#     internal error with no hook called.
#   4 USAGE_ERROR -- pytest refused an argument after the session started,
#     a `-k` expression it cannot parse among them; no test runs.
#
# Any other value is a return code `pytest.exit` or a plugin chose, and is no
# exit of a session that ran to its end. Every exit above was measured with
# the recorder loaded on pytest 6.1, 7.0 and 9.1, and so was every stop
# `stopped` carries, on the same three builds and on 9.1 with pytest-xdist
# 3.8 under `-n 2`. One kind of stop shows in neither. A stop raised
# before the recorder writes its `session` line, such as a `pytest.exit()`
# in a conftest's `pytest_configure`, leaves no record of that session, and
# the gate reads the run as though that session never started: on the
# command's exit and the other sessions' records. A `pytest.exit()` raised
# by a `pytest_sessionfinish` hook that runs after the recorder's is no
# stop: it comes after the run loop, which ran every test, and it can only
# choose the command's exit. A red session under it still fails the run it
# is in on its `end` line's exit (`PASSED_EXITS`). One over-strictness is named
# rather than closed: pytest sets `shouldfail` after the test that reaches
# `-x` or `--maxfail`, last test or not, so a session whose limit fell on
# its last test ran every test and still reads unended.
RAN_TO_ITS_END = (0, 1, 5)

# The `end` exits of a pytest session that passed: one that ran to its
# end and failed nothing, or collected nothing. The exit is the one pytest's
# run loop gave, because `wrap_session` hands the same value to every
# `pytest_sessionfinish` hook, the recorder's among them. What runs after the
# loop can change the command's exit and not this one: a hook that sets
# `session.exitstatus`, before the recorder's or after it, a later one that
# raises `pytest.exit()`, a `pytest_unconfigure` that ends the process, or a
# part of the command after pytest, such as `; true` or a pipe. So a session
# whose `end` line reads 1 failed a test, whatever the command exited, and the gate
# fails the run it is in on it; the suite passes only where the command's
# second run at `HEAD` passes (`gate`).
PASSED_EXITS = (0, 5)

# The category pytest's terminal reporter counts a collect report under
# (`TerminalReporter.pytest_collectreport`): a failed collection is an
# `error` on its summary line and a skipped one a `skipped`.
COLLECT_CATEGORY = {"failed": "error", "skipped": "skipped"}


def read_record(directory, key, worktree):
    """The `RunRecord` of every `*.jsonl` under `directory` whose first line
    — the recorder's `session` line — carries `key`, with paths named against
    `worktree`.

    Pure, apart from reading the files. A file whose first line does not
    carry this key is another run's and is passed over whole, whatever its
    name says, and none of its lines is counted; a line of a keyed file that
    does not parse as an object is counted in `unread` and passed over, and
    a blank line is passed over uncounted. Every line naming a path is a
    test or a failed or skipped collection, and its `outcome` says whether
    it failed. A file's lines are read as a set for the lists — xdist's
    controller is handed one failed collection once per worker — so a
    collection is counted once
    per session however often its line was written, and a `test` line once
    per line, as pytest counts each report. A `test` line whose `category`
    is not a word, or is `""`, counts under none. Files are
    read in the order they were last written, so where a command runs pytest
    twice the first runner's files come first. A directory that cannot be
    listed, or a file that cannot be read, holds no record. An `end` line's
    `unplaced`, where it is an integer, is added to the record's, and to its
    `unplaced_red` too where that line's `exitstatus` is not 0. A keyed file
    with no `end` line, with an `end` line whose `stopped` is not an empty
    list — a stop pytest showed, or a value the recorder never writes — or
    with an `end` line whose `exitstatus` is not in `RAN_TO_ITS_END`, adds
    one to `unended`, and one to `unpassed` too. A keyed file whose `end`
    line's `stopped` is an empty list and whose `exitstatus` is in
    `RAN_TO_ITS_END` but not in `PASSED_EXITS`, a red session, adds one to
    `unpassed` alone."""
    record = RunRecord()
    try:
        names = os.listdir(directory)
    except OSError:
        return record
    found = []
    for name in names:
        if not name.endswith(".jsonl"):
            continue
        path = os.path.join(directory, name)
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                found.append((os.stat(path).st_mtime_ns, name, handle.read()))
        except OSError:
            continue
    for _, _, text in sorted(found):
        parsed, unread = [], 0
        # exempt from splitlines: the recorder's JSON lines, which escape every separator
        for line in text.splitlines():
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except ValueError:
                unread += 1
                continue
            if isinstance(value, dict):
                parsed.append(value)
            else:
                unread += 1
        if not parsed or parsed[0].get("key") != key:
            continue
        record.sessions += 1
        record.unread += unread
        # A session stopped part-way where it wrote no `end` line -- its
        # process died, or its recorder stopped writing -- where its `end`
        # line says pytest stopped it, or where that line shows an exit no
        # session that ran to its end gives.
        ends = [value for value in parsed[1:] if value.get("kind") == "end"]
        stopped = not ends or any(
            end.get("stopped") != [] or end.get("exitstatus") not in RAN_TO_ITS_END
            for end in ends
        )
        if stopped:
            record.unended += 1
        # A session that ran to its end passed where its exit says it failed
        # nothing, whatever the command exited after the run loop.
        if stopped or any(end.get("exitstatus") not in PASSED_EXITS for end in ends):
            record.unpassed += 1
        collections = set()
        for value in parsed[1:]:
            unplaced = value.get("unplaced")
            if value.get("kind") == "end" and type(unplaced) is int:
                record.unplaced += unplaced
                # A session that exited 0 failed nothing, counted or not.
                if value.get("exitstatus") != 0:
                    record.unplaced_red += unplaced
            path_of = value.get("path")
            if not isinstance(path_of, str):
                continue
            named = record_path(path_of, worktree)
            record.collected.add(named)
            if value.get("outcome") == "failed":
                record.failing.setdefault(named, None)
                # The case's name inside its file: the node id's part after its
                # first `::`, or "" for a failed collection of the file itself.
                # The part before it is the file as pytest names it from its
                # rootdir, which differs between two worktrees where a
                # configuration file stands above one or the branch adds one.
                # None where the line has no node id: a case the comparison
                # with the base cannot place.
                nodeid = value.get("nodeid")
                record.failing_cases.setdefault(named, set()).add(
                    nodeid.partition("::")[2]
                    if isinstance(nodeid, str) and nodeid
                    else None
                )
            category = None
            if value.get("kind") == "test":
                category = value.get("category")
            elif value.get("kind") == "collect":
                seen = (value.get("nodeid"), value.get("outcome"))
                if seen not in collections:
                    collections.add(seen)
                    category = COLLECT_CATEGORY.get(value.get("outcome"))
            if isinstance(category, str) and category:
                record.counts[category] = record.counts.get(category, 0) + 1
    return record
