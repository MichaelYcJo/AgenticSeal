#!/usr/bin/env python3
"""The word `agentic gate` gives a failing test file: `words_of_two_runs`
reads the command's two runs at `HEAD`, `compare_at_base` runs the command
once at the base, and `base_word` reads what the base's record says of a file.

**On a failing test the second run and the comparison against the base are
reactive and mechanical** (`skills/verify/orchestration.md` *The broad
gate*). Only when the repository's command fails AND the record of its run
holds failing test files does the gate run the command a second time at
`HEAD`, unchanged, in the repository root, with the recorder loaded under a
key of its own, kept as `suite-again.txt`. A file either run failed that the
other's record holds passing, with nothing left out, reads `failing in one
run of two` (`words_of_two_runs`). Only for the files both runs failed, or
that the other run cannot show passing, does the gate then add a scratch
worktree at `<base>`, run the command there once, unchanged, with the
recorder loaded again, remove the worktree, and label each file `new`,
`failing on base too`, or `new?` with the reason no run measured it, from the
base's own record. A file reads `failing on base too` only where that record
holds failing each case, by the part of its node id after the file, that either
run at `HEAD` failed in the file (`base_word`); a case it does not hold reads the file as one the base
failed nothing of, and the report names the case (`compare_at_base`). It decides nothing about any of the words: they go in the
report and the reader acts.
"""

import os
import re
import shutil
import sys
import tempfile

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")
gate_check = sibling.load("skills/verify/scripts/gate_check.py")
gate_record = sibling.load("skills/verify/scripts/gate_record.py")


NEW, ON_BASE = "new", "failing on base too"
# The word of a file one of the command's two runs at `HEAD` failed and the
# other's record holds passing with nothing left out (`words_of_two_runs`).
ONE_OF_TWO = "failing in one run of two"

# pytest's short-summary line for a failed test, `FAILED path::name - why`,
# printed under `-q` too. Read only where the command's run at `HEAD` left no
# record (`failing_files`), to name the files that read `NO_RECORD_AT_HEAD`;
# the path may hold a space.
FAILED_RE = re.compile(r"^FAILED\s+(.+?)::", re.M)


def failing_files(text):
    """The test files pytest's `FAILED` lines name, in first-seen order —
    read only where the command's run at `HEAD` left no record carrying its key,
    and each of them then reads `NO_RECORD_AT_HEAD`."""
    return list(dict.fromkeys(FAILED_RE.findall(text)))


# How a failed line with no node id is named where the report names the cases
# the base's record does not hold failing (`compare_at_base`).
NO_NODE_ID = "(a failed line with no node id)"

# What a file reads where no run measured it. Each starts `new?`, so it
# is never read as `new`, and says the comparison was not measured.
NOT_MEASURED = f"{NEW}? not measured"
# How a command earns the measured word, said by both reasons that are about
# a command whose pytest did not load the recorder.
EARNS_THE_WORD = (
    "A command earns the measured word by letting every pytest it runs load the "
    "gate's recorder: it adds to the PYTHONPATH and PYTEST_ADDOPTS the gate "
    "hands it rather than replacing them, and runs pytest in that "
    "environment rather than one it builds, through any wrapper"
)
# What a missing record means, said by both reasons: every cause, never one
# of them as the only one. The records alone cannot tell the three apart,
# so the sentence names each and where it shows: a command that started no
# pytest -- a part before its runner failed, the module's case A5, or a
# command with no runner at all -- prints no pytest output; a pytest that
# loaded no recorder prints its own; and the recorder's warning is
# `agentic_pytest_record: no record written: <error>`.
NO_RECORD_CAUSES = (
    "the command started no pytest, because a part before its runner failed or "
    "it has none; none it started loaded the recorder; or the one that did "
    "could not write its record and warned 'agentic_pytest_record: no record "
    "written' in {kept}"
)
# Where the command's run at `HEAD` left no record carrying its key: the files
# come from the `FAILED` lines of `suite.txt`, and the base is not run.
NO_RECORD_AT_HEAD = (
    f"{NOT_MEASURED}: no pytest the command ran here left a record of the gate's "
    f"recorder ({NO_RECORD_CAUSES.format(kept='suite.txt')}), so this file is "
    "named only by a FAILED line of suite.txt and the base was not run. "
    f"{EARNS_THE_WORD}"
)
# Where the command's run at the base left no record carrying the base's key.
NO_RECORD = (
    f"{NOT_MEASURED}: the command ran once at the base, and no pytest it ran there "
    "left a record of the gate's recorder "
    f"({NO_RECORD_CAUSES.format(kept='suite-at-base.txt')}; records/ is beside "
    f"it). {EARNS_THE_WORD}"
)
# Formatted with the exit of the command's run at the base, where no session
# of that run collected the file and the run did not exit 0.
NOT_REACHED = (
    f"{NOT_MEASURED}: the command ran once at the base and exited {{code}}, and no "
    "pytest it ran there collected this file, so the run may have ended before "
    "reaching it and whether the base fails it was not measured (kept as "
    "suite-at-base.txt, with records/ beside it). A file the branch added "
    "reads this way wherever the base's own command already fails"
)


# Formatted with the base record's `unplaced_red` count, where a file would
# read `new` from a base record one of whose sessions ended non-zero and left
# tests or collections out of every list: one of them may be this file's
# failure, so `new` is not measured: an xdist worker that dies in a test's
# setup before any report of it reaches the controller leaves such a test
# out. A session that exited 0 failed nothing, so what it left out cannot
# be. A red session whose left-out reports all passed
# still turns `new` into this: the limit that `templates/setup/config.md`
# *What the gate reads when a test fails* names.
UNPLACED_AT_BASE = (
    f"{NOT_MEASURED}: the command ran once at the base, and its sessions that "
    "ended non-zero left {count} of the tests and collections their pytest "
    "reported in no list, "
    "such as a test whose xdist worker died before any report of it arrived, "
    "so one of them may be this file's failure and whether the base fails it "
    "was not measured (kept as suite-at-base.txt, with records/ beside it)"
)


# Formatted with how many of the base's sessions stopped part-way, where a
# file would read `new`, so what such a session held passing may not have
# finished. It wrote no `end` line: its process died, as plain pytest does on
# a test that calls `os._exit` or segfaults, or its recorder stopped
# writing. Or its `end` line says pytest stopped the session, or shows an
# exit `RAN_TO_ITS_END` does not hold: pytest ended the session itself. Checked
# after `UNPLACED_AT_BASE`, whose count is the one a red session can give.
UNENDED_AT_BASE = (
    f"{NOT_MEASURED}: the command ran once at the base, and {{count}} of its pytest "
    "sessions stopped part-way, because the process died or the recorder "
    "stopped writing before the session's end line, or pytest stopped the "
    "session (an interrupt, pytest.exit(), -x or --maxfail, a plugin's stop) "
    "or ended it on an error of its own, so this file's tests there may not "
    "have finished and whether the base fails it was not measured (kept as "
    "suite-at-base.txt, with records/ beside it)"
)


# Formatted with how many lines of the base's keyed records did not parse as
# the recorder's, where a file would read `new`. The recorder writes
# one JSON object per line, so such a line was written by something else or
# cut short, and it may have held this file's failing test. Checked after
# `UNENDED_AT_BASE`: a session that died part-way can leave a cut last line,
# and its reason is the one that names the cause. A file the record holds
# failing still reads `failing on base too`: what the record does hold is
# kept.
UNREAD_AT_BASE = (
    f"{NOT_MEASURED}: the command ran once at the base, and {{count}} of the lines "
    "in the records its pytest wrote there did not parse as the recorder's and "
    "each was passed over, so one may have held this file's failure and "
    "whether the base fails it was not measured (kept as suite-at-base.txt, "
    "with records/ beside it)"
)


# Where the scratch worktree at the base could not be added.
NOT_CHECKED_OUT = f"{NEW}? the base could not be checked out for comparison"


def base_word(record, code, path, cases=None):
    """The word `path` reads from the base's `RunRecord` and the exit of the
    run that wrote it — the five rows of `compare_at_base`'s table, and
    `new` given only where the record left nothing out.

    CASES is the set of case names (`RunRecord.failing_cases`) a run at `HEAD`
    failed in `path`, or None to
    compare the file alone. Given it, the file reads `failing on base too`
    only where the base's record holds failing each of them, a case with no
    node id among those it does not hold. The names are compared inside the
    file `path` places, never as whole node ids, which hold the file as each
    run's rootdir names it. Otherwise the base fails other
    cases of the file and not these, so the file reads as one the base's
    record holds with nothing of it failed: `new`, or the word that names a
    count where that record left something out."""
    if not record.sessions:
        return NO_RECORD
    if path in record.failing and (
        cases is None
        or (None not in cases and cases <= record.failing_cases.get(path, set()))
    ):
        return ON_BASE
    if path in record.collected or code == 0:
        if record.unplaced_red:
            return UNPLACED_AT_BASE.format(count=record.unplaced_red)
        if record.unended:
            return UNENDED_AT_BASE.format(count=record.unended)
        if record.unread:
            return UNREAD_AT_BASE.format(count=record.unread)
        return NEW
    return NOT_REACHED.format(code=code)


def words_of_two_runs(first, first_code, second, second_code):
    """{file: `ONE_OF_TWO` | None} over every file either run at `HEAD`
    failed, the first run's in its record's order and then the second's,
    read off the two runs' `RunRecord`s and exits.

    A file one run fails reads `ONE_OF_TWO` where the other run's record
    holds it passing with nothing left out, which is the table `base_word`
    reads `new` by: a session of that run collected the file and nothing of
    it failed, or no session collected it and the run exited 0; and no
    session of it stopped part-way, left a report out of every list at a
    non-zero exit, or wrote a line that did not parse. A file both runs
    fail, or that the other run cannot show passing, is None: the base
    reads it (`compare_at_base`)."""
    words = {}
    for path in [*first.failing, *second.failing]:
        if path in words:
            continue
        if path in first.failing and path in second.failing:
            words[path] = None
            continue
        other, code = (
            (second, second_code) if path in first.failing else (first, first_code)
        )
        words[path] = ONE_OF_TWO if base_word(other, code, path) == NEW else None
    return words


def compare_at_base(root, base, command, files, keep, cases=None, unheld=None):
    """{file: `new` | `failing on base too` | `new? …`}, read off a record
    the base's own pytest wrote — never inferred.

    `files` are the failing files of the command's runs at `HEAD` that
    `words_of_two_runs` sends to the base, as `read_record` names them
    against `root`. CASES is `{file: set of case names}` of the cases either run
    at `HEAD` failed in each file, which `base_word` compares inside the file
    with the cases the base's record holds failing; given UNHELD, a dict, the
    call fills it with `{file: sorted names}` of the cases of a file the base
    fails that its record does not hold failing, each as `<file>::<case>`, or the
    file alone for a collection of it. A scratch worktree is added at
    `base`, the command runs there **once, unchanged** — nothing appended, no
    prefix cut — handed `recording_env` with a key of its own, its output
    kept as `suite-at-base.txt` and its record under `records/`, and the
    worktree is removed whatever happened. Each file is named against the
    scratch worktree the way it was named against `root`, and reads one row
    of this table:

      - no session carries the base's key: `NO_RECORD`;
      - a failing test or a failed collection of the file, and, given CASES,
        each case a run at `HEAD` failed in it held failing there: `failing on
        base too`; the base fails other cases of the file and not one of these,
        or one with no node id: the next two rows read it as a file that
        failed nothing at the base;
      - the file collected, and nothing of it failed: `new`;
      - the file in no session, and the command exited 0: `new` — the
        command ran to its end at the base and never collected the file, so
        the base cannot fail a test it did not run;
      - the file in no session, and the command exited non-zero:
        `NOT_REACHED` with the exit — a part that failed before a later
        runner, `-x`, an interrupt, a crash, or simply a file the branch
        added on a base whose command is already red.

    Either `new` reads `UNPLACED_AT_BASE` with the count instead where a
    session of the base that ended non-zero left any test or collection out
    of every list: one of them may be the file's failure — an xdist worker
    that died in a test's setup, before any report of it reached the
    controller, is one — so the record cannot say the file passed. A session
    that exited 0 failed nothing, so what it left out cannot be. Where no
    such count is given, either `new` reads `UNENDED_AT_BASE` instead where a
    session of the base stopped part-way: it wrote no `end` line, as plain
    pytest a test kills with `os._exit` writes none, or its `end`
    line shows an exit `RAN_TO_ITS_END` does not hold, as a
    `KeyboardInterrupt` in a test and xdist under `-x` give.
    `failing on base too` is not affected, whatever such a session left out,
    where the base's record holds failing each case given for the file.

    The process that collected a test is the process that wrote its line,
    so there is no `whose` to decide: a test that runs pytest itself starts
    a pytest with no key, which records nothing, and a second runner in the
    command writes its own session with its own paths. Each line names its file
    by the path pytest holds for the test or the collector, carried on the
    report from the process that held it, and never by a name pytest made
    from that path, so no rootdir and no argument enters it. What
    `templates/setup/config.md` *What the gate reads when a test fails* names
    as left open is a test written against this gate's key or its file.

    The `run` call stays in this function's own body, one call for the one
    run: the shell sites are `gate`, which runs the command once at `HEAD`
    and a second time where the first run's record holds a failing file,
    and this function.
    """
    scratch = tempfile.mkdtemp(prefix="agentic-gate-base-")
    added = gate_pieces.git(root, "worktree", "add", "--detach", scratch, base)
    if added is None:
        # The worktree that was not added still leaves the directory
        # `mkdtemp` made, and nothing below runs to remove it.
        shutil.rmtree(scratch, ignore_errors=True)
        return {f: NOT_CHECKED_OUT for f in files}
    try:
        key = gate_record.record_key("base")
        ran = gate_check.run(
            gate_record.BASE_RUN,
            command,
            scratch,
            keep,
            shell=True,
            env=gate_record.recording_env(keep, key),
        )
        record = gate_record.read_record(gate_record.records_dir(keep), key, scratch)
        words = {}
        for f in files:
            held = cases.get(f) if cases else None
            words[f] = base_word(record, ran.code, f, held)
            if unheld is not None and held and f in record.failing:
                if words[f] != ON_BASE:
                    base_holds = record.failing_cases.get(f, set())
                    unheld[f] = sorted(
                        NO_NODE_ID
                        if case is None
                        else (f"{f}::{case}" if case else f)
                        for case in held
                        if case is None or case not in base_holds
                    )
        return words
    finally:
        # A removal git did not answer names the worktree left behind and
        # does not replace the words the run above gave.
        try:
            gate_pieces.git(root, "worktree", "remove", "--force", scratch)
        except gate_pieces.gitcmd_module().Failed as unanswered:
            sys.stderr.write(
                f"agentic gate: the scratch worktree {scratch} was not removed: "
                f"{unanswered.line}\n"
            )
