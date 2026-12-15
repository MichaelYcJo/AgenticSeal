#!/usr/bin/env python3
"""What `agentic gate` reports of a run: `panel` is the rows a passing run
prints under its head, `failure_lines` is what the failure form quotes for
one check, and `grew_lines` is the line for each file the change grew past
the `File length` key's guide.

The panel's rows are the tree and its branch, the base and the ref it came
from, the work item, the suite's counts, the chain's exit, and the round
count when `--record` names a work item, with the deferred findings' homes
beneath it (`rounds_rows`). The counts are `suite_counts` of the record the
recorder wrote, never what the command printed.

**Each file the change grew past the `File length` key's guide is one line
of every form**, the passing and the failing one and both of the
preflight's, with its count and the guide (`grew_lines`). The lines stand
after a blank line below the rest of a form, and in the passing form above
the line on an uncommitted `trail/gate.md`.
The gate reads `lib/file_length.py#read` itself, against the merge base of
HEAD and `<base>`, since the chain arm's notices stay in its kept output.
It refuses nothing for a grown file: a file past the key's limit fails the
chain arm.
"""

import json
import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")
gate_check = sibling.load("skills/verify/scripts/gate_check.py")
gate_compare = sibling.load("skills/verify/scripts/gate_compare.py")
gate_file = sibling.load("skills/verify/scripts/gate_file.py")

# `lib/file_length.py`, the one reader of the `File length` key, whose
# reading names the files the change grew past the key's guide.
FILE_LENGTH_READER = "lib/file_length.py"


# How a panel value is cut, continued and marked — `PANEL_VALUE_WIDTH`,
# `ELISION`, `fit`, `wrapped` and the owner's `SEP`, `ARROW` and `TICK` —
# is `stamp.py`'s, which composes the stamp's rows
# from a `cleared` inspection; this gate's report reads them through
# `stamp_module()`, so the two write a row by one set of rules.


# --- what the panel reads --------------------------------------------------


# The order pytest's summary line prints the categories in, from its
# `KNOWN_TYPES` with the two no report carries left out (`deselected`,
# `warnings`); a category outside it follows, in the order it was first
# written, as pytest prints one.
SUMMARY_ORDER = ("failed", "passed", "skipped", "xfailed", "xpassed", "error")
# The one category pytest's line pluralises among those a report carries.
PLURALS = {"error": "errors"}


def suite_counts(record):
    """The suite's counts as pytest's summary line prints them, without its
    clock — `1 failed, 767 passed, 1 error` — read off the `RunRecord` of
    the command's run, or None.

    Every number is a count of lines the command's own pytest wrote, under
    the category pytest's own line counts each report under (`read_record`),
    so nothing the command PRINTS can reach it. None where no session
    carries the key, where a keyed file holds a line that did not parse —
    a count that passed a line over is not one anybody can vouch for —
    where a report was counted under no category because it had no file of
    its own (`unplaced`, which pytest's own line counted), or where no
    report was counted at all."""
    if not record.sessions or record.unread or record.unplaced or not record.counts:
        return None
    known = [name for name in SUMMARY_ORDER if name in record.counts]
    other = [name for name in record.counts if name not in SUMMARY_ORDER]
    said = []
    for name in known + other:
        count = record.counts[name]
        word = PLURALS.get(name, name) if count != 1 else name
        said.append(f"{count} {word}")
    return ", ".join(said)


# --- the files the change grew past the guide ---------------------------------
#
# The chain arm's output is kept in a file, so a notice the check prints for a
# grown file would reach neither the orchestrator nor the pull request. The
# gate reads the same reading itself, `lib/file_length.py#read`, and names
# each grown file in every form it prints and in the run block it records,
# which `agentic pr-body` copies into the pull request body. It refuses
# nothing for a grown file: a file past the limit fails the run through the
# chain arm. The report's words are read by a person and by the orchestrator,
# and no script parses them.
GREW_LINE = (
    "grew past the `guide` of {guide} that `File length` sets: {path}, {count} lines"
)


def grown(root, home, base):
    """The reading of `lib/file_length.py#read` of HEAD's tree at ROOT, for
    the `File length` key of the root HOME, against the merge base of HEAD
    and the commit BASE, as the chain arm's check reads it. Where the two
    share no commit, the reading is handed no merge base and names no grown
    file. No root and no key are a reading that names nothing."""
    fork = (gate_pieces.git(root, "merge-base", base, "HEAD") or "").strip() or None
    return sibling.load(FILE_LENGTH_READER).read(root, home, fork)


def grew_lines(reading):
    """One report line per file READING names as grown past the guide, with
    its count and the guide: the path in backticks, or, where the `grew:`
    line leaves it out, as JSON writes a string, with `LEFT_OUT`."""
    lines = []
    for path, count, _was in reading.grew:
        said = (
            json.dumps(path, ensure_ascii=False)
            if gate_file._left_out(path)
            else f"`{path}`"
        )
        line = GREW_LINE.format(guide=reading.guide, path=said, count=count)
        lines.append(line + (gate_file.LEFT_OUT if gate_file._left_out(path) else ""))
    return lines


def rounds_rows(item):
    """The `rounds` row and, where a finding was deferred, the row beneath it.

    `<R>` is the count of round records. The row beneath counts the findings
    of every record that `chain_check.record_findings` reads as `deferred`, and
    lists their distinct homes after `→` in the order met. A home reaches
    the panel as ASCII, anything outside it reading `?`, because the letter
    twin maps only the owner's characters. A record the check's reader
    refuses anything of adds nothing beneath."""
    records = sibling.load(gate_pieces.ROUTING).rounds(item)
    rows = [("rounds", str(len(records)))]
    # `main` loaded the check before any arm ran and the chain arm read its
    # `INSPECTING`, so this is the module the process already holds.
    chain = sibling.load(gate_pieces.CHAIN_CHECK)
    stamp = gate_pieces.stamp_module()
    count, homes = 0, []
    for path in records:
        try:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        except (OSError, UnicodeDecodeError):
            continue
        found, errors = chain.record_findings(text, path)
        for kind, home in [] if errors else [f.verdict for f in found]:
            if kind != chain.DEFERRED:
                continue
            home = home.encode("ascii", "replace").decode("ascii")
            if home not in homes:
                homes.append(home)
            count += 1
    if count and homes:
        pieces = [f"{count} deferred {stamp.ARROW}", f" {homes[0]}"]
        rows += stamp.wrapped("", pieces + [f", {home}" for home in homes[1:]])
    elif count:
        rows.append(("", f"{count} deferred"))
    return rows


def panel(
    tree,
    base,
    checks,
    item,
    copy=None,
    branch=None,
    run=None,
):
    """The report's rows, as `(label, value)`, with `""` as the label of a row
    that continues the one above it and `None` for the blank line
    between the identity rows and the result rows. Printed as text
    under the `BROAD GATE PASSED` line (`report_lines`); they are no
    stamp's, and carry no title row.

    `base` is a `Base`. `copy` is `gate_copy`'s value and None leaves the
    `gate` row out; `branch` is `lib/routing.py#current_branch`'s, None on
    a detached HEAD;
    `run` is the `RunRecord` of the command's run here, whose `suite_counts`
    the `suite` row prints — never the command's printed output, which
    a test can print into.

      tree      <tree>
                <branch>                   absent on a detached HEAD
      base      <commit>  <Base.ref>       the commit alone where the ref IS it
      item      <id>                       absent without --record
      gate      tree <version>             only where `gate_copy` says so
      (blank)                              `None`
      suite     ✓ <recorded counts>        joined by ` · `, wrapped onto `""`
                                           rows; `exit N` where there are none
      chain    ✓ exit <code>              read off the chain's own check
      rounds    <R>                        absent without --record
                <k> deferred → <homes>     only where k > 0 (`rounds_rows`)

    **The result rows carry a `✓`, and the blank before them is a row**, as
    the owner designed the panel (#832): a `✓` where the arm's count or exit
    was read, `chain ✓ exit <code>`.
    `exit N` stays where a row has no count to print, because then it is the
    only statement of what that arm did. The failure form keeps every arm's
    exit code (`failure_lines`). The text block does not know which label
    starts the result rows, so the blank before them is `None` here rather
    than a rule there.

    **The values are the owner's characters** — ` · ` (`SEP`), `→`
    (`ARROW`) and `✓ ` (`TICK`), `stamp`'s. A console that is not
    UTF-8 prints `·` and `→` as `?`, and that console is served where the
    report is printed:
    `report_lines` maps the three to ASCII there, and the values stay what
    the owner chose.

    **The panel keeps its width, and nothing on it is cut by the frame.**
    A value is given `PANEL_VALUE_WIDTH` columns, the widest that keeps a
    stamp inside 80, and the owner chose continuation rows over a wider
    stamp (#666). So the branch goes on the row under
    its label, where it has the whole width; a list — the suite's counts,
    the deferred homes — continues on further rows (`wrapped`); and every
    value passes through `fit` on the way out, which elides
    only a name: a branch keeps its HEAD, whose issue number is what a
    reader matches to a ticket, and a ref keeps its TAIL, because for the
    `origin/<base>` a runner reads the prefix is the part a reader can infer.
    The ref shares the `base` row with its commit, two spaces
    after it, so it is elided to the room the commit leaves. Where step 1
    lands on a second remote the prefix is NOT inferable, and the line the
    gate prints is what names that ref in full — it fires whenever the given
    and resolved commits differ; the `BROAD GATE PASSED` line names it in
    full as well.

    **Where the moved-base line does not fire, the ref on the `base` row is
    the only statement a reader gets.** `moved_line` stays silent where the
    two bases agree, so a fork whose base and `origin`'s name one commit
    renders a long `other/…` ref as its tail with the remote hidden — the
    stated cost of keeping the tail.

    **No row says `lint`.** The command is one shell command line and
    nothing in it says which part is a linter (`templates/setup/config.md`
    *Broad gate*), so `("lint", "clean")` over a command with no linter in
    it would be the gate's report asserting a check that never ran."""
    stamp = gate_pieces.stamp_module()
    fit = stamp.fit
    rows = [("tree", tree)]
    if branch:
        rows.append(("", fit(branch)))
    if stamp.ref_is_commit(base.ref, base.commit):
        rows.append(("base", base.commit))
    else:
        room = stamp.PANEL_VALUE_WIDTH - len(f"{base.commit}  ")
        ref = fit(base.ref, keep="tail", width=room)
        rows.append(("base", f"{base.commit}  {ref}"))
    if item is not None:
        rows.append(("item", stamp.item_value(item)))
    if copy:
        rows.append(("gate", copy))
    rows.append(None)
    counts = suite_counts(run) if run is not None else None
    tick, sep = stamp.TICK, stamp.SEP
    if counts:
        first, *more = counts.split(", ")
        rows += stamp.wrapped(
            gate_check.SUITE, [tick + first, *(sep + part for part in more)]
        )
    else:
        rows.append((gate_check.SUITE, f"exit {checks[gate_check.SUITE].code}"))
    rows.append(
        (gate_check.CHAIN_NAME, f"{tick}exit {checks[gate_check.CHAIN_NAME].code}")
    )
    if item is not None:
        rows += rounds_rows(item)
    return [None if row is None else (row[0], fit(row[1])) for row in rows]


def failure_lines(check, verdicts=None, record=None, again=None, unheld=None):
    """What the failure form quotes for one check: its first lines, the
    failing files with their word where there are any, the exit code,
    and the file holding the rest. `record` is the `RunRecord` of the
    command's first run at `HEAD`, for the suite; None for every other
    check. `again` is the `(Check, RunRecord)` of the command's second run
    at `HEAD` where the gate took one, and the form ends with `AGAIN_LINE`:
    that run's exit, its counts where `suite_counts` gives them, and the
    file holding its output. UNHELD is `{file: [case]}` from
    `gate_compare.compare_at_base`: each case a run at `HEAD` failed in a file
    the base fails, which the base's record does not hold failing, as a line
    under the files' rows (`NOT_AT_BASE`).

    **Where the record at `HEAD` left tests or collections out, it says how
    many.** `record.unplaced` is the count of
    them — a test with no file of its own, a report a plugin built without
    its path — and each is in no list above, so a person reading the list
    alone would not know they ran.

    **Where a session at `HEAD` stopped part-way, it says how many did.**
    `record.unended` is the count of them. The test a
    session stopped in may have written no failing line — one that kills
    plain pytest writes only its passing setup, and a `KeyboardInterrupt`
    writes no call — and the tests it never reached wrote none, so its file
    can be in no list above.

    **A session at `HEAD` that did not pass fails the suite, whatever the
    command's exit, unless the command's second run there passes.**
    `record.unpassed` is the count of them: every
    session that stopped part-way, and every red one. So a failing `suite`
    whose exit is 0 says first, under its own lines and above any file list,
    why it failed (`NOT_PASSED_AT_EXIT_0`): a stop that chooses the exit code
    can give 0 over tests that never ran, and over a test that failed before
    it, and an act after pytest's run loop, a later hook or a part of the
    command, can give 0 over a test that failed.

    **Where a line of the record at `HEAD` did not parse, it says how
    many.** `record.unread` is the count of them; the gate passed each over,
    so a failing test it named is in no list above.

    **A failing `suite` ends with the counts its pytest recorded**,
    `suite_counts` of `record`, in pytest's own words and never read off
    what the command printed. **Where no pytest the command ran left a
    record, it says so**: the exit code alone reads as tests failing,
    and it is equally what a shell prints when the command never reached the
    suite —
    `cmd.exe` exits 1 with a "not recognized" line in the machine's own
    language — so the line names every cause of a missing record and says
    the exit is not a count. Where a record holds lines that did not parse,
    `UNREAD_HERE` has already said why no count follows."""
    lines = [f"exit {check.code}", *check.first_lines()]
    # Only the suite is handed a record, and it reaches here at exit 0 only
    # where the record counts a session that did not pass.
    if check.code == 0 and record is not None and record.unpassed:
        lines.append(NOT_PASSED_AT_EXIT_0)
    if verdicts:
        # Where no pytest at `HEAD` left a record the base is not run, and
        # every row says so; nor is it where the base could not be checked
        # out. The heading does not claim otherwise.
        words = set(verdicts.values())
        if words == {gate_compare.NO_RECORD_AT_HEAD}:
            lines.append(NAMED_BY_FAILED_LINES)
        elif words == {gate_compare.NOT_CHECKED_OUT}:
            lines.append(BASE_NOT_CHECKED_OUT)
        else:
            lines.append(COMPARED_AT_BASE)
        lines.extend(f"  {f}  {word}" for f, word in verdicts.items())
        for path, cases in (unheld or {}).items():
            lines.extend(NOT_AT_BASE.format(path=path, case=case) for case in cases)
    if record is not None and record.unplaced:
        lines.append(UNPLACED.format(count=record.unplaced))
    if record is not None and record.unended:
        lines.append(UNENDED_HERE.format(count=record.unended))
    if record is not None and record.unread:
        lines.append(UNREAD_HERE.format(count=record.unread))
    if check.name == gate_check.SUITE:
        counts = suite_counts(record) if record is not None else None
        if counts:
            lines.append(counts)
        elif record is None or not record.sessions:
            lines.append(NO_RECORD_HERE)
    lines.append(f"full output: {check.path}")
    if again is not None:
        ran, ran_record = again
        counts = suite_counts(ran_record)
        lines.append(
            AGAIN_LINE.format(
                code=ran.code, counts=f", {counts}" if counts else "", path=ran.path
            )
        )
    return lines


# The heading over a failing suite's files: run a second time at `HEAD` and
# compared at the base, named by `FAILED` lines alone where no pytest at
# `HEAD` left a record, or not compared because the base could not be
# checked out.
COMPARED_AT_BASE = (
    "failing test files, run a second time here, then compared at the base "
    f"unless they read `{gate_compare.ONE_OF_TWO}`:"
)
NAMED_BY_FAILED_LINES = (
    "failing test files, named by FAILED lines; the base was not run:"
)
BASE_NOT_CHECKED_OUT = (
    "failing test files, not compared: the base could not be checked out:"
)
# One line for each case a run at `HEAD` failed in a file the base fails, which
# the base's record does not hold failing (`gate_compare.compare_at_base`),
# formatted with the file and the case.
NOT_AT_BASE = "  {path}: the base's record does not hold this case failing: {case}"

# The last line of a failing suite where the gate ran the command a second
# time at `HEAD`, formatted with that run's exit, `, <counts>` or nothing,
# and the file its output is kept in.
AGAIN_LINE = "the command's second run here: exit {code}{counts}; full output: {path}"
# The heading over the files a run that passed on its second run at `HEAD`
# names, one row each in the failure form's row shape, in the passing form
# and in the failure form where another arm failed.
ONCE_HEADING = (
    "failing test files of the command's first run here, which its second run "
    "here passed:"
)


def once_rows(files):
    """The heading and one row per file of FILES, `  <path>  ONE_OF_TWO`,
    after a blank line; nothing where FILES is empty."""
    if not files:
        return []
    return [
        "",
        ONCE_HEADING,
        *(f"  {path}  {gate_compare.ONE_OF_TWO}" for path in files),
    ]


# The headings over the files a run recorded with an `on-base:` or an
# `on-base-by-hand:` line names (`gate_on_base.py`), one row each in the
# failure form's row shape.
ON_BASE_HEADING = (
    "failing test files the base fails too, by the record of the gate's own "
    "run at the base:"
)
BY_HAND_HEADING = (
    "failing test files named by hand, which no run of the gate measured at the base:"
)


def recorded_rows(on_base, by_hand):
    """The two headings and one row per file of each of ON_BASE and BY_HAND,
    each list after a blank line; nothing for an empty list. A row is
    `  <path>  ON_BASE`, or `  <path>  named by hand` for BY_HAND."""
    out = []
    if on_base:
        out += [
            "",
            ON_BASE_HEADING,
            *(f"  {path}  {gate_compare.ON_BASE}" for path in on_base),
        ]
    if by_hand:
        out += ["", BY_HAND_HEADING, *(f"  {path}  named by hand" for path in by_hand)]
    return out


# The line under the listing where the record at `HEAD` counted tests or
# collections it wrote as no line, formatted with the count.
UNPLACED = (
    "{count} of the tests and collections the command's pytest reported had no "
    "file of their own and are in no list: a test a conftest or a plugin "
    "parents to the session or to a directory, a failed collection of the "
    "whole session, or a report a plugin built without its path (counted as "
    "unplaced on the end line of each record under records/)"
)

# The line under the listing where a session of the command's pytest at
# `HEAD` stopped part-way, formatted with how many did: the test it stopped in
# may have written no failing line, and the tests it never reached wrote none,
# so their file can be in no list above.
UNENDED_HERE = (
    "{count} of the command's pytest sessions here stopped part-way, because the "
    "process died or the recorder stopped writing before the session's end "
    "line, or pytest stopped the session (an interrupt, pytest.exit(), -x or "
    "--maxfail, a plugin's stop) or ended it on an error of its own, so a test "
    "it stopped in may be in no list and the tests it never reached are in "
    "none (each session's record is under records/)"
)

# The line under a failing suite's own lines where the command exited 0 and
# the gate failed it on a session at `HEAD` that did not pass. A test that
# calls `pytest.exit()` with a return code of 0, or ends its process
# with `os._exit(0)`, stops the session there with the command still at exit
# 0, and that exit holds whether or not a test failed before the stop. A
# session whose `end` line reads exit 1 failed a test, and a later hook or a
# part of the command after pytest chose the command's exit of 0
# (`PASSED_EXITS`).
NOT_PASSED_AT_EXIT_0 = (
    "the command exited 0, and the gate fails the suite all the same because a "
    "pytest session it ran did not pass by its own record: either it stopped "
    "part-way, and a stop such as pytest.exit() or os._exit() chooses the exit "
    "code itself, or it ended with exit 1, and a later hook or a part of the "
    "command after pytest chose the command's exit; so an exit of 0 says neither that "
    "the session ran every test it collected nor that nothing it ran failed"
)

# The line under the listing where a line of the records the command's
# pytest wrote at `HEAD` did not parse as the recorder's, formatted with how
# many: the gate passed each over, so a failing test it named may be in
# no list, and no count of the suite is printed.
UNREAD_HERE = (
    "{count} of the lines in the records the command's pytest wrote here did not "
    "parse as the recorder's and each was passed over, so a failing test may "
    "be in no list and the suite's counts are not given (each session's "
    "record is under records/)"
)

# The line a failing `suite` gets where no pytest the command ran left a
# record, in place of the counts. Every cause of a missing
# record, never one of them as the only one (`NO_RECORD_CAUSES`); a pytest
# that died part-way is not among them, because it left a record and
# `UNENDED_HERE` counts it.
NO_RECORD_HERE = (
    "no pytest the command ran here left a record of the gate's recorder "
    f"({gate_compare.NO_RECORD_CAUSES.format(kept='suite.txt')}), so this exit code is not "
    "a count of failing tests"
)
