#!/usr/bin/env python3
"""agentic gate — the one broad run, taken once the build and any review rounds
have ended.

Contract rule 2 and `docs/running/the-broad-gate.md` say the full suite,
the repository-wide lint and the typecheck are one run, taken once the build
and any review rounds have ended, and contract rule 2 forbids that run to
every agent. This command is the run, as a thing the orchestrator types once,
with no other run of the suite and no build beside it, as it spawns the
inspector at the same commit. Each check's output goes to a file, so the
hundreds of lines a suite prints stay out of the orchestrator's context, the
one context a release cannot replace.

What it does, in order, from the repository root:

  1. the repository's own broad command — the `Broad gate` key of
     `agentory/config.json`, one shell command line the repository wrote for
     itself, run once under the recorder. A key that is absent, will not
     read or would not run as the command it reads as is exit 2 with
     nothing run (`gate_key.py`)
  2. `chain_check.py --baseline <base> --inspecting`   judged as at a ready
     pull request whatever the pull request's state, which the check does
     not read under the flag, with `trail/gate.md`, which this run is about
     to write, and `inspection.md`, which the inspector writes beside it, printed
     rather than judged
  3. `agentic.py mode --check`            the `Mode` key and the folder agree
  4. `gate_records.py --base <base>`      the records of each work item arm 2
     judges, read by the reader the plugin already acts on: a closing memo or
     a `## Phases` table that reader refuses, a phase whose record and
     `Status` cell disagree, and a `## Rule changes` operation the tree does
     not hold

`<base>` above is a resolved commit, never the ref as typed, and every
consumer takes that commit (`gate_base.py`).

Every exit code is read directly off the subprocess (contract rule 1),
and every check's output is kept in a file under `--keep-output` so the
report can quote a failing check's first lines and name where the rest is.
A check that fails does not stop the ones after it: the failure form names
every check that failed, which is what a reader acts on.

**On a failing test the command runs a second time at `HEAD`, and the files
both runs failed are compared against the base**, each given a word from a
record the command's own pytest wrote (`gate_record.py`, `gate_compare.py`).

**It judges nothing and draws nothing.** The verdict word `cleared`
is the inspector's, in `inspection.md`, and the stamp is drawn from that
verdict at its commit, never from this run. A run that passes prints one
form on every stream: `BROAD GATE PASSED   <branch> @ <tree> against <ref>
@ <base commit>`, the branch left out on a detached HEAD and the ref left
out where it is the commit itself; under it the panel's rows as
plain text (`report_lines`, `gate_report.py`); and last, where git
still sees `trail/gate.md` uncommitted, one line saying so: CI reads HEAD. The owner's marks are
written in ASCII on a console that is not UTF-8, or under `--shape`. A run
fails where a check exits non-zero, and where the suite's record at `HEAD`
counts a pytest session that did not pass, whatever the command's exit: a
stop that chooses the exit code, as `pytest.exit()` and
`os._exit()` do, can give 0 over tests that never ran, and an act after
pytest's run loop, a later hook or a part of the command after pytest, can give
0 over a test that failed. The suite passes all the same where the command's
second run at `HEAD` passes by its exit and its record, and holds passing
every file the first run failed: then the passing form's suite counts are
the second run's, and both forms name each such file under `ONCE_HEADING`,
one row each with `failing in one run of two` (`once_rows`). A run
that failed only in test files that fail at the base's code, over the files
`gate_on_base.py` reads, is recorded: it exits 0 and prints the passing form
with a row for each such file (`recorded_rows`), and the run block names them.
Any other run that fails prints `BROAD GATE FAILED` with the same names and the failing
checks with their first lines (`failed_form`). No run writes a values file
or a drawing.

`--record <item>` writes `<item>/trail/gate.md` after a run
(`gate_file.py`), and each file the change grew past the `File length`
key's guide is one line of every form (`gate_report.py`). Where the copy
that ran is not the gated tree's own and its manifest names a release, the
run block ends with that release as its `plugin:` line (`gate_copy.release`),
which the pull request's workflow reads to run its checks from the release
that composed the record.

**`--preflight` runs the chain, mode and records arms alone, and writes
nothing.** It is the
orchestrator's step before it spawns the inspector: the same base resolved the
same way, every refusal of the `Broad gate` key applied, and then every arm
above except the key's command, in the same order, with the same arguments,
each output kept the same way. The key is read and its command never run, so
a refusal on a record arm — a chain refusal, a mode the `Mode` key and the
folder disagree on, a record its own reader refuses — arrives in
seconds rather than after a whole suite. It writes no file, adds no
worktree, and prints no line beginning `BROAD GATE`: its stdout opens
`PREFLIGHT PASSED` or `PREFLIGHT FAILED`, the failing arms under the second
in the failure form's own words.
`--record` beside it is refused, because a preflight writes nothing, and so is
`--on-base-by-hand`, because a preflight runs no command. It is
not the broad gate and replaces no part of the orchestrator's broad run.

Usage:
  agentic gate --base <ref> [--root DIR] [--record <item>] [--shape]
            [--keep-output DIR] [--on-base-by-hand PATH]...
  agentic gate --preflight --base <ref> [--root DIR] [--keep-output DIR]

Exit codes: 0 passed, or recorded over files that fail at the base · 1 failed ·
2 refused — no key, no repository, a base that does not resolve, a copy of the plugin that lacks a module it
loads, a `trail/gate.md` that could not be written, or a git command that
did not start or did not finish within `lib/gitcmd.py#TIMEOUT`, whose one
line, `agentic gate: ` and the command, is the refusal; nothing ran on 2
except where the refusal names what ran, or where git stopped answering
after the checks ran.
Under `--preflight`: 0 every record arm passed · 1 an arm failed · 2
refused, with nothing run, `--record` and `--on-base-by-hand` given among the
refusals.
"""

import argparse
import os
import subprocess
import sys
import tempfile

# --- where the pieces are ------------------------------------------------
#
# Resolved relative to this file, never to the caller's cwd, so the command
# works from the plugin cache and from a clone alike. The modules loaded are
# named as `lib/sibling.py#load` names them.

HERE = os.path.dirname(os.path.abspath(__file__))

# `lib/sibling.py` loads every other module this command reads, and an
# absent one is its sentence and exit 2. Where it is absent itself, the
# refusal is the same sentence about it, spelt here because the file that
# holds the sentence is the one missing.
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
    raise SystemExit(2) from None

console = sibling.load("lib/console.py")

# The gate's parts, one subject each, stand beside this file and are loaded
# as every other module is. This file wires them and keeps the order of the
# run and the report's forms.
gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")
gate_copy = sibling.load("skills/verify/scripts/gate_copy.py")
gate_base = sibling.load("skills/verify/scripts/gate_base.py")
gate_key = sibling.load("skills/verify/scripts/gate_key.py")
gate_check = sibling.load("skills/verify/scripts/gate_check.py")
gate_record = sibling.load("skills/verify/scripts/gate_record.py")
gate_compare = sibling.load("skills/verify/scripts/gate_compare.py")
gate_on_base = sibling.load("skills/verify/scripts/gate_on_base.py")
gate_file = sibling.load("skills/verify/scripts/gate_file.py")
gate_report = sibling.load("skills/verify/scripts/gate_report.py")
# The records arm runs as a process, as the chain arm does; loaded here so a
# copy of the plugin without it is the loader's sentence before any arm runs.
# It loads its readers only when it runs.
gate_records = sibling.load("skills/verify/scripts/gate_records.py")

AGENTIC_SCRIPT = os.path.join(
    gate_pieces.PLUGIN, "skills", "implement", "scripts", "agentic.py"
)
# The chain arm runs the check as a process (`gate_pieces.CHAIN_CHECK`), and
# passes the check's own `INSPECTING`, read from the module `main` loads
# before any arm runs.
CHAIN = os.path.join(gate_pieces.PLUGIN, *gate_pieces.CHAIN_CHECK.split("/"))


# --- the command -------------------------------------------------------------
#
# The first line of a run's stdout. The verdict word `cleared` is the
# inspector's, in `inspection.md`, and this run starts beside the inspector's
# spawn and judges nothing, so its heads say what it did: the broad gate passed or
# failed. `{names}` is `stamp.cleared_names`'s `<branch> @ <tree> against
# <ref> @ <base commit>`. Beside the preflight's heads below, so the two
# kinds of run are told apart by their first word.
GATE_PASSED = "BROAD GATE PASSED   {names}"
GATE_FAILED = "BROAD GATE FAILED   {names}"


def failed_form(tree, base, failures, branch=None, ref=None):
    """The failure form, as lines: `GATE_FAILED` over `<branch> @ <tree>
    against <ref> @ <base>`, then each failing check's name with its first
    lines under it.

    `failures` is a list of `(name, lines)` — the check that failed and the
    first lines of what it printed, as the gate kept them. `branch` and `ref`
    None leave their half out, which is the line a caller that names neither
    gets."""
    names = gate_pieces.stamp_module().cleared_names(tree, base, branch, ref)
    out = [GATE_FAILED.format(names=names), ""]
    # The widest name present, not a literal 8, so a name longer than the
    # pad does not set that one check's first line a column out from every
    # other check's.
    pad = max([len(name) for name, _ in failures] + [8])
    for name, lines in failures:
        lines = list(lines) or ["(no output)"]
        out.append(f"  {name:<{pad}} {lines[0]}")
        out.extend(f"  {'':<{pad}} {line}" for line in lines[1:])
    return out


def report_lines(rows, ascii_marks=False):
    """`panel`'s rows as the plain text a passing run prints under its head:
    each label padded as the stamp's text block pads it, the value
    after it, a blank line for a `None` row; no disc, no colour, and the
    same bytes on a terminal as on a pipe. `ascii_marks` writes the owner's
    `·`, `✓`, `─` and `→` as the letter twin does, for a console that is not
    UTF-8 or for `--shape`."""
    stamp = gate_pieces.stamp_module()
    out = []
    for cells in stamp.text_lines(rows):
        line = "".join(char or " " for char, _fg, _bg, _style in cells)
        if ascii_marks:
            line = "".join(stamp.TWIN_ASCII.get(char, char) for char in line)
        out.append(line.rstrip())
    return out


# --- the preflight ------------------------------------------------------------
#
# The record arms, typed by the orchestrator before it spawns the inspector.
# Its heads say `PREFLIGHT`, not `BROAD GATE`: a preflight runs no command,
# and a reader who took it for the broad run would take a suite nobody ran for
# a suite that passed.
PREFLIGHT_PASSED = "PREFLIGHT PASSED   {tree} against {base}"
PREFLIGHT_FAILED = "PREFLIGHT FAILED   {tree} against {base}"
PREFLIGHT_TAIL = (
    " · the record arms: the `Broad gate` command was not run and nothing is written"
)
# Appended to the stderr line that quotes the command, so a reader sees the
# key was read — every refusal about it still applies — and not handed to a
# shell.
ROW_NOT_RUN = " — read, and not run: this is a preflight"
PREFLIGHT_BY_HAND = (
    "agentic gate: --preflight and --on-base-by-hand were both given, and a "
    "preflight runs no command, so no file can fail in it — nothing ran. Drop "
    "`--on-base-by-hand`"
)
PREFLIGHT_RECORD = (
    "agentic gate: --preflight and --record were both given, and a preflight "
    "writes nothing — nothing ran. `trail/gate.md` is written by a full run: "
    "`agentic gate --base <base> --record <item>`. Drop `--record`"
)


def preflight_line(head, tree, base):
    """The first line of a preflight's stdout: which verdict, the tree, the
    resolved base, and what the run did not do."""
    return head.format(tree=tree, base=base) + PREFLIGHT_TAIL


def gate(args, ascii_marks=False):
    """The run. `ascii_marks` is whether the report writes the owner's marks
    in ASCII: `is_utf8` asked of stdout as the process found it, negated,
    which is what `__main__` passes. The report is the same text on a
    terminal and a pipe, and nothing is drawn on either."""
    # `toplevel` raises where git did not answer, so a git that hung is not
    # read as no repository.
    root = sibling.load(gate_pieces.OPTIN).toplevel(
        os.path.abspath(args.root or os.getcwd())
    )
    if not root:
        raise gate_pieces.Refused(
            f"agentic gate: {args.root or os.getcwd()} is not in a git repository — "
            "nothing ran"
        )
    home = gate_key.agentory_home(root)
    if home is None:
        # The two places as `optin.home_paths` gives them, as `agentic mode`
        # prints them.
        shared, local = sibling.load(gate_pieces.OPTIN).home_paths(root)
        raise gate_pieces.Refused(
            f"agentic gate: {root} has no agentory/ root at either place a root lives "
            f"(`{shared}`, `{local}`, its README.md opening with the marker) — "
            "this repository is not opted in, and there is no config to read a "
            "command from. Nothing ran"
        )
    command = gate_key.broad_command(home)
    if command is None:
        raise gate_pieces.Refused(gate_key.missing_row(home))
    # The one place the value is looked at before a shell is handed it, and
    # the only one there needs to be: the other runs of the command (its
    # second run at `HEAD`, and `compare_at_base`, which runs it once,
    # unchanged, at the base) are reached only after the run below, so this
    # refusal closes them by reachability rather than by a second guard in a
    # second place. Each runs the very command this refusal passed.
    unrunnable = gate_key.not_as_written(home, command, root)
    if unrunnable:
        raise gate_pieces.Refused(unrunnable)
    head = gate_pieces.git(root, "rev-parse", "--short", "HEAD")
    if head is None:
        raise gate_pieces.Refused(
            f"agentic gate: {root} has no HEAD to run over — nothing ran"
        )
    # The one read of `args.base` in this file, and the count is held by a
    # case: a seventh consumer written later cannot take the unresolved value
    # without that case going red. Every check below asks `base.commit`,
    # which is the commit CI will compare against. The readers of
    # `base.given`, the caller's spelling, are none of them a check:
    # `moved_line`, which exists to say how that spelling differs from what
    # it resolved to, and the refusal below, which names the spelling that
    # resolved to nothing.
    base = gate_base.resolve_base(root, args.base)
    if base.commit is None:
        raise gate_pieces.Refused(
            f"agentic gate: --base {base.given} does not resolve in {root} — nothing "
            "ran. A base that cannot be checked out is a base nothing can be "
            "compared against"
        )
    tree = head.strip()
    # What the `BROAD GATE PASSED` and `BROAD GATE FAILED` lines name beside
    # the tree: a hash tells a reader which commit a line is about and never
    # which branch, and the branch is what matches a line to its work. None
    # on a detached HEAD, and where git did not answer for the branch, reads
    # as *leave the branch out*.
    branch = sibling.load(gate_pieces.ROUTING).current_branch(root) or None
    named = list(getattr(args, "on_base_by_hand", None) or [])
    if named and args.preflight:
        raise gate_pieces.Refused(PREFLIGHT_BY_HAND)
    item = None
    if args.record:
        if args.preflight:
            raise gate_pieces.Refused(PREFLIGHT_RECORD)
        item = os.path.abspath(args.record)
        if not os.path.isdir(item):
            raise gate_pieces.Refused(
                f"agentic gate: --record {args.record} is not a directory"
            )
    keep = args.keep_output or tempfile.mkdtemp(prefix="agentic-gate-")
    os.makedirs(keep, exist_ok=True)
    py = sys.executable
    checks = {}
    # The first of `verify`'s four conditions is to name the command before
    # running it, and the command is the only part of this run the gate did
    # not choose. `skills/code-review/gate-to-pull-request.md` asks the
    # orchestrator to quote the gate's lines and let the reader judge them,
    # so the command is written here, on stderr: `run` writes it only to the
    # kept output file, which the report does not quote.
    said = gate_base.moved_line(root, base)
    if said:
        sys.stderr.write(said + "\n")
    sys.stderr.write(
        f"agentic gate: `{gate_key.KEY}` says: {command}"
        + (ROW_NOT_RUN if args.preflight else "")
        + "\n"
    )
    # A preflight skips the command by CONDITION and keeps this assignment
    # where it stands: a second list of arms for the preflight would be a
    # second list to keep in step with this one. Every arm below runs either
    # way.
    # The command's run records what each pytest it starts ran, under a key
    # made for this run alone. The record is read once, here, for every
    # outcome: the failure loop below takes from it whether a session
    # did not pass, its failing files and its counts, and the
    # panel its counts.
    head_key = gate_record.record_key("head")
    head = None
    # The command's second run at `HEAD`, its record and the words of the
    # files either run failed, where the first run's record holds a failing
    # file; and whether the suite passed on that run.
    again, words, passed_again = None, {}, False
    if not args.preflight:
        checks[gate_check.SUITE] = gate_check.run(
            gate_check.SUITE,
            command,
            root,
            keep,
            shell=True,
            env=gate_record.recording_env(keep, head_key),
        )
        head = gate_record.read_record(gate_record.records_dir(keep), head_key, root)
        # A file the first run failed is run again here before anything is
        # compared with the base: the whole command, unchanged, under a key
        # of its own, so the second run meets the order, the shared state
        # and the load of a run of the command as the first did. A file
        # either run failed that the other holds passing reads
        # `ONE_OF_TWO` and goes no further. The suite passes where the
        # second run passes by its exit and its record and holds passing
        # every file the first run failed: the gate cannot tell which part
        # of the command gave an exit, so only a whole run that passed
        # shows that nothing else failed.
        if head.failing and (checks[gate_check.SUITE].failed or head.unpassed):
            again_key = gate_record.record_key("head")
            ran = gate_check.run(
                gate_record.AGAIN_RUN,
                command,
                root,
                keep,
                shell=True,
                env=gate_record.recording_env(keep, again_key),
            )
            again = (
                ran,
                gate_record.read_record(gate_record.records_dir(keep), again_key, root),
            )
            words = gate_compare.words_of_two_runs(
                head, checks[gate_check.SUITE].code, again[1], ran.code
            )
            passed_again = (
                not ran.failed
                and not again[1].unpassed
                and all(words[path] == gate_compare.ONE_OF_TWO for path in head.failing)
            )
    # `--inspecting`: this run writes its run block to `trail/gate.md`
    # after it passes, so the check prints that one arm and does not fail
    # on it. Under the flag
    # the check judges as at a ready pull request and reads no pull
    # request's state, so nothing is written into the environment for it.
    inspecting = sibling.load(gate_pieces.CHAIN_CHECK).INSPECTING
    checks[gate_check.CHAIN_NAME] = gate_check.run(
        gate_check.CHAIN_NAME,
        [py, CHAIN, "--baseline", base.commit, "--root", root, inspecting],
        root,
        keep,
    )
    # No `--root`: `agentic.py mode` resolves the repository from the working
    # directory, which `run` already sets to the tree being gated.
    checks[gate_check.MODE_NAME] = gate_check.run(
        gate_check.MODE_NAME, [py, AGENTIC_SCRIPT, "mode", "--check"], root, keep
    )
    # The records of each work item the chain arm judges, by the readers the
    # plugin already acts on (`gate_records.py`).
    checks[gate_check.RECORDS_NAME] = gate_check.run(
        gate_check.RECORDS_NAME,
        [py, gate_records.__file__, "--base", base.commit, "--root", root],
        root,
        keep,
    )
    # The files the change grew past the `File length` key's guide, read
    # once for every form below and for the record: the chain arm printed
    # them into its kept output, which no form quotes on a passing arm.
    reading = gate_report.grown(root, home, base.commit)
    grew = gate_report.grew_lines(reading)

    failures = []
    suite_verdicts = None
    unheld = {}
    for name, check in checks.items():
        # A check fails on its exit, and the suite fails as well where its
        # record here counts a session that did not pass, whatever the
        # command's exit: `pytest.exit()` with a return code of
        # 0, or `os._exit(0)`, leaves the command at 0 over tests that never
        # ran, and a later hook or a part of the command after pytest leaves
        # it at 0 over a
        # session whose `end` line reads exit 1. The other arms have no
        # record, so their exit is all there is to read. A suite whose second
        # run here passed is no failure, whatever its first run gave.
        if not check.failed and not (name == gate_check.SUITE and head.unpassed):
            continue
        if name == gate_check.SUITE and passed_again:
            continue
        verdicts, record = None, None
        if name == gate_check.SUITE:
            # The failing files come from the records the command's pytest
            # wrote here. Where no pytest left a record there is nothing to
            # compare, so the `FAILED` lines only name the files, and neither
            # the command's second run here nor the base is run. A session
            # that stopped part-way here is counted under the list, and so is
            # a line of the record that did not parse. A suite failed at exit
            # 0 for a stopped session holds a failing file only where a test
            # failed before the stop, and only then is the command run again.
            # One failed at exit 0 for a red session holds the file that
            # failed, and is run again as any failing suite is. The base is
            # run for the files the two runs send there, and only for them.
            record = head
            if head.sessions:
                if again is not None:
                    sent = [path for path, word in words.items() if word is None]
                    # Each case either run at `HEAD` failed in a file, which
                    # the base's record is asked to hold failing too.
                    cases = {
                        path: head.failing_cases.get(path, set())
                        | again[1].failing_cases.get(path, set())
                        for path in sent
                    }
                    at_base = (
                        gate_compare.compare_at_base(
                            root, base.commit, command, sent, keep, cases, unheld
                        )
                        if sent
                        else {}
                    )
                    verdicts = {
                        path: at_base[path] if word is None else word
                        for path, word in words.items()
                    }
            else:
                verdicts = {
                    f: gate_compare.NO_RECORD_AT_HEAD
                    for f in gate_compare.failing_files(check.text)
                }
        if name == gate_check.SUITE:
            suite_verdicts = verdicts
        failures.append(
            (
                name,
                gate_report.failure_lines(
                    check,
                    verdicts,
                    record,
                    again if name == gate_check.SUITE else None,
                    unheld if name == gate_check.SUITE else None,
                ),
            )
        )
    # The files a suite that passed on its second run names in either form.
    once = list(head.failing) if passed_again else []
    # A run that failed only in files that fail at the base's code is
    # recorded as one that passed, with its files on the lines of its block
    # (`gate_on_base.py`).
    recorded = None
    if failures and head is not None:
        recorded = gate_on_base.judge(
            [name for name, _ in failures],
            gate_check.SUITE,
            head,
            again,
            suite_verdicts,
            named,
        )
        if recorded is not None:
            once = recorded.once
    sys.stderr.write(f"agentic gate: outputs kept under {keep}\n")
    if failures and recorded is None:
        # A run that failed and `gate_on_base.judge` did not record appends no
        # run block, and records each file it read `ONE_OF_TWO`, from either
        # run here, for the inspector to read against the diff. A preflight never gets here with `item`.
        written = None
        if item is not None:
            written = gate_file.write_failed_lines(
                item,
                tree,
                base.commit,
                [
                    path
                    for path, word in words.items()
                    if word == gate_compare.ONE_OF_TWO
                ],
            )
        form = failed_form(tree, base.commit, failures, branch, base.ref)
        if args.preflight:
            # The same per-check lines under a first line that names the
            # preflight. The form is kept in one place, and only its head is
            # the preflight's.
            form[0] = preflight_line(PREFLIGHT_FAILED, tree, base.commit)
        form += gate_report.once_rows(once)
        form += ["", *grew] if grew else []
        uncommitted = uncommitted_line(root, written, LINES_UNCOMMITTED)
        if uncommitted:
            form.append(uncommitted)
        sys.stdout.write("\n".join(form) + "\n")
        return 1
    if args.preflight:
        form = [preflight_line(PREFLIGHT_PASSED, tree, base.commit)]
        form += ["", *grew] if grew else []
        sys.stdout.write("\n".join(form) + "\n")
        return 0

    written = None
    if item is not None:
        written = gate_file.write_gate_file(
            item,
            tree,
            base.commit,
            gate_file.grew_value(reading),
            once=once,
            plugin=gate_copy.release(root),
            on_base=recorded.on_base if recorded else (),
            by_hand=recorded.by_hand if recorded else (),
        )
    # The suite's counts are the run that passed: the second, where the
    # first failed.
    rows = gate_report.panel(
        tree,
        base,
        checks,
        item,
        gate_copy.gate_copy(root, installed=getattr(args, "invoked_as", None)),
        branch=branch,
        run=again[1] if again is not None and (passed_again or recorded) else head,
    )
    # One form on every stream: the head, the panel's rows as text,
    # and — the file being in the working tree while CI reads HEAD —
    # the line saying so, only where git still sees it uncommitted. Nothing
    # is drawn and no values file is written: the stamp is the inspector's,
    # queued at the write of an `inspection.md` reading `cleared`.
    names = gate_pieces.stamp_module().cleared_names(
        tree, base.commit, branch, base.ref
    )
    lines = [GATE_PASSED.format(names=names)]
    lines += report_lines(rows, ascii_marks=args.shape or ascii_marks)
    if recorded:
        lines += gate_report.recorded_rows(recorded.on_base, recorded.by_hand)
    lines += gate_report.once_rows(once)
    lines += ["", *grew] if grew else []
    uncommitted = uncommitted_line(root, written)
    if uncommitted:
        lines.append(uncommitted)
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


# The one variable the gate reads, and it sets it itself: `main`
# hands the tree's copy, on the redirect, the realpath of the copy the caller
# invoked, and nobody else sets or reads it. `gate_copy` compares the two
# copies' gate files, the root and each `gate_*.py` part beside it, to decide
# whether the panel's `gate` row says anything.
# Absent, the running copy was invoked directly, or redirected by an installed
# copy that sets no such variable.
INVOKED_AS_VAR = "AGENTIC_GATE_INVOKED_AS"

# The last line of a recorded run that passed: the gate writes
# `trail/gate.md` into the working tree and commits nothing, and CI reads HEAD.
CELL_UNCOMMITTED = (
    "agentic gate: the run is written to {path} and not committed. CI reads "
    "HEAD, so commit it before you push"
)
# The last line of a recorded run that failed and wrote a line for each file
# it read `ONE_OF_TWO`: the orchestrator commits the file before anything
# else, so no later party's commit carries it.
LINES_UNCOMMITTED = (
    "agentic gate: this failed run's files of one run of two are written to "
    "{path} and not committed; commit it before you spawn anything or run the "
    "gate again"
)


def uncommitted_line(root, path, said=CELL_UNCOMMITTED):
    """SAID, `CELL_UNCOMMITTED` or `LINES_UNCOMMITTED`, for the file the run
    was written to, or None.

    None without a file, and None where git says the file does not differ
    from HEAD: a re-run at the commit and base the newest entry already
    records writes the same bytes."""
    if path is None:
        return None
    # Both by realpath: `--record` arrives as typed, and the root as git
    # resolved it, so on a checkout under a symlinked directory the two
    # spellings of one file relate by `../..` and git reads the path as
    # outside the repository.
    rel = os.path.relpath(os.path.realpath(path), os.path.realpath(root))
    status = gate_pieces.git(root, "status", "--porcelain", "--", rel)
    if not (status and status.strip()):
        return None
    return said.format(path=rel)


def main(argv=None, console_wants_ascii=False):
    """`console_wants_ascii` is `is_utf8` asked of stdout as the process
    found it, negated — `__main__` asks before it reconfigures the
    streams. A caller in process names it, or gets the owner's marks."""
    parser = argparse.ArgumentParser(
        prog="agentic gate",
        description="The one broad run, once the build and any review rounds "
        "have ended: the repository's command and the plugin's checks, then a report that "
        "says whether they passed. It judges nothing and draws nothing.",
    )
    parser.add_argument("--base", required=True, help="the branch this merges into")
    parser.add_argument("--root", default=None, help="the repository (default: cwd)")
    parser.add_argument(
        "--record",
        default=None,
        metavar="ITEM",
        help="the work item whose trail/gate.md records this run",
    )
    parser.add_argument(
        "--shape",
        action="store_true",
        help="the report's marks in ASCII, whatever the console",
    )
    parser.add_argument(
        "--keep-output",
        default=None,
        metavar="DIR",
        help="where each check's output is kept (default: a temp dir)",
    )
    parser.add_argument(
        "--on-base-by-hand",
        action="append",
        default=None,
        metavar="PATH",
        help="a test file the caller ran at the base's code and saw fail "
        "there, spelt from the repository's top with `/`; given once for each "
        "file, and recorded on the run block's `on-base-by-hand:` line where "
        "the run failed only in files that fail at the base",
    )
    parser.add_argument(
        "--preflight",
        action="store_true",
        help="the record arms, before the inspector is spawned: the key is read "
        "and its command not run, and nothing is written (#638)",
    )
    # The redirect is decided from `parse_known_args`, before this copy's
    # parser can refuse an argument only the tree's copy knows: a flag added
    # to the gate is a change to the gate, and the copy that predates it must
    # not be the one that answers. `--base` is required here too, so a call
    # with no base is refused by this parser before anything is handed over.
    # The gated tree's own copy runs in place of this one with the
    # same argument vector, under the same interpreter, with inherited
    # streams; its exit code is this run's. Before `gate()` and before
    # anything runs, so `gate` is not entered by the copy that hands over.
    # `args.base` is not read here: the one read stays in `gate`, and the
    # child resolves it for itself. A root that is not a repository takes
    # `gate`'s own refusal below, unchanged.
    known, _unknown = parser.parse_known_args(argv)
    # Loaded before `lib/optin.py`, which imports it, so a copy of the
    # plugin without it is the loader's sentence about this file. A git
    # command that did not answer, at any step, is the gate's refusal.
    failed = gate_pieces.gitcmd_module().Failed
    try:
        root = sibling.load(gate_pieces.OPTIN).toplevel(
            os.path.abspath(known.root or os.getcwd())
        )
        if root:
            shipped = gate_copy.shipped_gate(root)
            if shipped is not None:
                sys.stderr.write(gate_copy.redirect_line(root, shipped) + "\n")
                handed = sys.argv[1:] if argv is None else list(argv)
                env = {**os.environ, INVOKED_AS_VAR: os.path.realpath(__file__)}
                return subprocess.run(
                    [sys.executable, shipped, *handed], env=env
                ).returncode
        args = parser.parse_args(argv)
        # Taken OUT of the environment rather than read from it: every check
        # below inherits this process's environment, and a suite that loads
        # this module in process would otherwise answer `gate_copy` for a
        # redirect it never made.
        args.invoked_as = os.environ.pop(INVOKED_AS_VAR, None) or None
        if root:
            sys.stderr.write(gate_copy.running_line(root) + "\n")
        # The check whose `INSPECTING` the chain arm passes, loaded before any
        # arm runs: a copy of the plugin without it is the loader's sentence
        # and exit 2, with no arm run, where the suite would otherwise run
        # first and the chain arm then fail.
        sibling.load(gate_pieces.CHAIN_CHECK)
        return gate(args, console_wants_ascii)
    except gate_pieces.Refused as exc:
        sys.stderr.write(str(exc) + "\n")
        return 2
    except failed as unanswered:
        sys.stderr.write(f"agentic gate: {unanswered.line}\n")
        return 2


if __name__ == "__main__":
    # Whether the report's marks go out in ASCII, asked of stdout as the
    # process found it — before `console.to_utf8()` moves every stream to
    # UTF-8 (`skills/verify/scripts/stamp.py#pick_shape` says why).
    # exempt from entry_point: stdout is asked how the process found it before console.to_utf8() moves it to UTF-8
    _ascii = not sibling.load(gate_pieces.STAMP).is_utf8(sys.stdout)
    console.to_utf8()
    sys.exit(main(console_wants_ascii=_ascii))
