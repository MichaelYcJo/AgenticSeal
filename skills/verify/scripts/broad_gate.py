#!/usr/bin/env python3
"""agentic gate — the one broad run, taken once after the rounds settle.

Contract rule 2 and `docs/running/the-broad-gate.md` say the full suite,
the repository-wide lint and the typecheck run once, after the review rounds
settle, and contract rule 2 forbids that run to every agent. This command is
the run, as a thing the orchestrator types once, with nothing else running,
before it spawns the inspector. Each check's output goes to a file, so the
hundreds of lines a suite prints stay out of the orchestrator's context, the
one context a release cannot replace.

What it does, in order, from the repository root:

  1. the repository's own broad command — the `Broad gate` key of
     `agentory/config.json`, one shell command line the repository wrote for
     itself. **The key is refused three ways, and all three are exit 2 with
     nothing run**: no key at all, because a run over a command nobody
     chose is the counterfeit `verify` names; a config that will not read,
     or a key written twice or holding no string, which is refused rather
     than read as absent; or a value this gate would not run as the
     command it reads as — the whole command wrapped in backticks or in
     `$(…)`, ending in a single `&`, or, where the shell is `cmd.exe`,
     naming a command that starts in a directory with `/`. No refusal
     names a command to write: the key is a person's, and the message says
     where they answer it
  2. `chain_check.py --baseline <base> --inspecting`   judged as at a ready
     pull request whatever the pull request's state, which the check does
     not read under the flag, with `trail/gate.md`, which this run is about
     to write, and `inspection.md`, which the inspector writes after it, printed
     rather than judged
  3. `agentic.py mode --check`            the `Mode` key and the folder agree

**`<base>` above is a resolved commit, never the ref as typed.** `--base` is
resolved once before anything runs, to the ref CI will read: the given ref's
upstream where the checkout declares one, else `refs/remotes/origin/<base>`,
else the ref as given. Every consumer takes that commit, including the
scratch worktree and the `Broad gate` cell. A branch name in a local checkout
is a LOCAL ref and a runner has no local branches, so a checkout one commit
behind its remote would pass green over a question nobody asked while CI
refuses the same commit on the same check. Where resolving MOVES the answer
one line says so and the run continues; where it does not, nothing extra
prints. Nothing is fetched.

Every exit code is read directly off the subprocess (contract rule 1),
and every check's output is kept in a file under `--keep-output` so the
report can quote a failing check's first lines and name where the rest is.
A check that fails does not stop the ones after it: the failure form names
every check that failed, which is what a reader acts on.

**On a failing test the second run and the comparison against the base are
reactive and mechanical** (`skills/verify/orchestration.md` *The broad
gate*). The command runs with a pytest recorder of the gate's own loaded
(`recording_env`), which writes down, inside each pytest process the command
starts, every test it ran and its outcome. Only when the repository's command
fails AND that record holds failing test files does the gate run the command
a second time at `HEAD`, unchanged, in the repository root, with the recorder
loaded under a key of its own, kept as `suite-again.txt`. A file either run
failed that the other's record holds passing, with nothing left out, reads
`failing in one run of two` (`words_of_two_runs`). Only for the files both
runs failed, or that the other run cannot show passing, does the gate then
add a scratch worktree at `<base>`, run the command there once, unchanged,
with the recorder loaded again, remove the worktree, and label each file
`new`, `failing on base too`, or `new?` with the reason no run measured it,
from the base's own record. No line pytest printed decides a word, and no
file is appended to any run. It decides nothing about any of the words: they
go in the report and the reader acts.

**It judges nothing and draws nothing.** The verdict word `cleared`
is the inspector's, in `inspection.md`, and the stamp is drawn from that
verdict at its commit, never from this run. A run that passes prints one
form on every stream: `BROAD GATE PASSED   <branch> @ <tree> against <ref>
@ <base commit>`, the branch left out on a detached HEAD and the ref left
out where it is the commit itself; under it the panel's rows as
plain text (`panel`, `report_lines`) — the tree and its branch, the base
and the ref it came from, the work item, the suite's counts, the chain's
exit, and the round count when `--record` names a work item, with the
deferred findings' homes beneath it (`rounds_rows`); and last, where git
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
that fails prints `BROAD GATE FAILED` with the same names and the failing
checks with their first lines (`failed_form`). No run writes a values file
or a drawing.

**Each file the change grew past the `File length` key's guide is one line
of every form**, the passing and the failing one and both of the
preflight's, with its count and the guide (`grew_lines`). The lines stand
after a blank line below the rest of a form, and in the passing form above
the line on an uncommitted `trail/gate.md`.
The gate reads `lib/file_length.py#read` itself, against the merge base of
HEAD and `<base>`, since the chain arm's notices stay in its kept output.
It refuses nothing for a grown file: a file past the key's limit fails the
chain arm.

`--record <item>` writes `<item>/trail/gate.md`, on either routing answer.
On success it appends one `iadd` block holding `run: <tree> against <base
commit>`, and after it, where the run read a file grown past the guide,
`grew: past <guide>: ` with each such file's path and count (`grew_value`),
below the blocks of earlier runs, assembled and read by
`lib/fields.py`, and appends nothing where the last block names the
same commit against the same base (`write_gate_file`). Where the run passed
on the command's second run at `HEAD`, one line follows the block for each
file the first run failed, its path in backticks and the word `failing in
one run of two` (`once_line`), outside every block, so no script reads it as
a field. It is the run's one record; `chain_check.py` reads its last block at
the pull request. A run that fails appends no run block. Where it read a
file `failing in one run of two`, from either run at `HEAD`, it appends at
the end of the file, which it makes under the same heading where none
stands, one line for each such file: `once_line`'s, then `, in a failed run
at <tree> against <base commit>` (`failed_line`, `write_failed_lines`),
outside every block, and the failure form's last line says the file is not
committed (`LINES_UNCOMMITTED`). The inspector reads those lines against the
diff, and the pull request check reads them as prose.

**`--preflight` runs arms 2 and 3 alone, and writes nothing.** It is the
orchestrator's step before it spawns the inspector: the same base resolved the
same way, every refusal of the `Broad gate` key applied, and then every arm
above except the key's command, in the same order, with the same arguments,
each output kept the same way. The key is read and its command never run, so
a refusal on a record arm — a chain refusal, a mode the `Mode` key and the
folder disagree on — arrives in
seconds rather than after a whole suite. It writes no file, adds no
worktree, and prints no line beginning `BROAD GATE`: its stdout opens
`PREFLIGHT PASSED` or `PREFLIGHT FAILED`, the failing arms under the second
in the failure form's own words.
`--record` beside it is refused, because a preflight writes nothing. It is
not the broad gate and replaces no part of the orchestrator's broad run.

Usage:
  agentic gate --base <ref> [--root DIR] [--record <item>] [--shape]
            [--keep-output DIR]
  agentic gate --preflight --base <ref> [--root DIR] [--keep-output DIR]

Exit codes: 0 passed · 1 failed · 2 refused — no key, no repository, a
base that does not resolve, a copy of the plugin that lacks a module it
loads, a `trail/gate.md` that could not be written, or a git command that
did not start or did not finish within `lib/gitcmd.py#TIMEOUT`, whose one
line, `agentic gate: ` and the command, is the refusal; nothing ran on 2
except where the refusal names what ran, or where git stopped answering
after the checks ran.
Under `--preflight`: 0 every record arm passed · 1 an arm failed · 2
refused, with nothing run, `--record` given among the refusals.
"""

import argparse
import json
import ntpath
import os
import re
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile

# --- where the pieces are ------------------------------------------------
#
# Resolved relative to this file, never to the caller's cwd, so the command
# works from the plugin cache and from a clone alike. `lib/config.py` is
# loaded through `lib/sibling.py` the way `chain_check.py` loads
# `lib/routing.py`: it is the one reader of `agentory/config.json`, and a second
# reader would answer a different question about the same file. The modules
# loaded are named as `lib/sibling.py#load` names them.
HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
STAMP = "skills/verify/scripts/stamp.py"
AGENTIC_SCRIPT = os.path.join(PLUGIN, "skills", "implement", "scripts", "agentic.py")
# The chain arm runs the check as a process, and passes the check's own
# `INSPECTING`, read from the module `main` loads before any arm runs.
CHAIN_CHECK = "skills/code-review/scripts/chain_check.py"
CHAIN = os.path.join(PLUGIN, *CHAIN_CHECK.split("/"))
CONFIG_READER = "lib/config.py"
# `lib/fields.py`, which assembles the run block `--record` appends and
# reads the blocks already there.
FIELDS_READER = "lib/fields.py"
OPTIN = "lib/optin.py"
# `lib/routing.py`, whose `rounds` lists a work item's round records and
# whose `current_branch` names the branch checked out.
ROUTING = "lib/routing.py"
# `lib/file_length.py`, the one reader of the `File length` key, whose
# reading names the files the change grew past the key's guide.
FILE_LENGTH_READER = "lib/file_length.py"

# `lib/sibling.py` loads every other module this command reads, and an
# absent one is its sentence and exit 2. Where it is absent itself, the
# refusal is the same sentence about it, spelt here because the file that
# holds the sentence is the one missing.
sys.path.insert(0, os.path.join(PLUGIN, "lib"))
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.join(PLUGIN, "lib", "sibling.py")
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

console = sibling.load("lib/console.py")

KEY = "Broad gate"

# The checks, by the name the report prints for each. The first is the
# repository's own command; the panel reads its `suite` and `lint` from that
# one run, because the command carries both.
#
# There is no count in this comment on purpose: every document that states a
# count has to be found again when an arm is added, and the module
# docstring's numbered list is where the arms are listed.
SUITE, CHAIN_NAME, MODE_NAME = ("suite", "chain", "mode")

# How many lines of a failing check's output the report quotes before naming
# the file that holds the rest.
QUOTED = 8

NEW, ON_BASE = "new", "failing on base too"
# The word of a file one of the command's two runs at `HEAD` failed and the
# other's record holds passing with nothing left out (`words_of_two_runs`).
ONE_OF_TWO = "failing in one run of two"

# How a panel value is cut, continued and marked — `PANEL_VALUE_WIDTH`,
# `ELISION`, `fit`, `wrapped` and the owner's `SEP`, `ARROW` and `TICK` —
# is `stamp.py`'s, which composes the stamp's rows
# from a `cleared` inspection; this gate's report reads them through
# `stamp_module()`, so the two write a row by one set of rules.


# pytest's short-summary line for a failed test, `FAILED path::name - why`,
# printed under `-q` too. Read only where the command's run at `HEAD` left no
# record (`failing_files`), to name the files that read `NO_RECORD_AT_HEAD`;
# the path may hold a space.
FAILED_RE = re.compile(r"^FAILED\s+(.+?)::", re.M)


class Refused(Exception):
    """A reason nothing ran (exit 2)."""


def stamp_module():
    """`stamp.py`, loaded once per process: `panel` asks it the one
    question both of them answer (`ref_is_commit`), and a case drives
    `panel` without a gate around it to have loaded it."""
    return sibling.load(STAMP)


def gitcmd_module():
    """`lib/gitcmd.py`, loaded once per process: absent, it is the loader's
    sentence and exit 2."""
    return sibling.load("lib/gitcmd.py")


def git(root, *args):
    """stdout of a git call in `root` through `lib/gitcmd.py#git`, or None
    on a non-zero exit. A git that did not answer raises
    `lib/gitcmd.py#Failed`, which `main` reads as the gate's refusal."""
    r = gitcmd_module().git(root, *args)
    return r.stdout if r.returncode == 0 else None


# --- which copy of the gate runs, and the stamp says which ------------------
#
# `agentic gate` on the Bash tool's PATH is the installed plugin's, and this
# script resolves every arm relative to itself (`PLUGIN`, above). So a branch
# that changes the gate would be measured by the copy that predates the
# change: an installed copy can run fewer arms than the tree holds, and refuse
# a state the branch has repaired. CI runs the checkout's
# scripts (`.github/workflows/hygiene.yml`), and the gate exists to say what CI
# will say (`docs/running/the-broad-gate.md`), so the checkout's copy is the one that
# asks the question the merge is judged by. Where the gated tree ships one,
# `main` runs it in place of this file, with the same argument vector, and
# says so; every run's stderr names which copy ran, `tree` or `plugin`, with
# its version, and the panel's `gate` row says `tree <version>` where that
# copy's bytes differ from the one the caller invoked, or where no invoked
# copy was handed over to compare — the tree's copy run directly, or
# redirected by an installed copy that sets no `INVOKED_AS_VAR`
# (`gate_copy`). A
# tree that breaks an arm passes itself — that is the stated cost, named
# in the report by `tree` and caught at the pull request by the same scripts.

GATE_REL = os.path.join("skills", "verify", "scripts", "broad_gate.py")
# `lib/core.py`, the one reader of a plugin's `.claude-plugin/plugin.json`.
CORE = "lib/core.py"


def shipped_gate(root):
    """The gate the tree at `root` ships, or None.

    None where the tree has no `skills/verify/scripts/broad_gate.py`, which is
    every repository that installs the plugin rather than developing it — for
    them nothing about the run changes. None too where that file IS this one
    by `os.path.realpath`, which is what keeps the tree's own copy from
    re-running itself: the redirected-to copy finds itself under the root and
    goes on to `gate()`.
    """
    candidate = os.path.join(root, GATE_REL)
    if not os.path.isfile(candidate):
        return None
    if os.path.realpath(candidate) == os.path.realpath(__file__):
        return None
    return candidate


def plugin_version(plugin):
    """`version` from `<plugin>/.claude-plugin/plugin.json`, or `?` where the
    file cannot be read or does not say -- a run never stops on the
    manifest. The manifest is read by `lib/core.py#manifest`, which loads
    as every other `lib/` module does: absent, it is the loader's sentence
    and exit 2."""
    version = sibling.load(CORE).manifest(plugin).get("version")
    return str(version) if version else "?"


def copy_origin(root, plugin=PLUGIN, running=None):
    """`tree <version>` where the running copy lies under the gated root,
    `plugin <version>` otherwise, the version read from the running copy's
    own `plugin.json` — which copy ran, as the stderr line says it on every
    run (`running_line`) and the panel's `gate` row says it where it differs.

    A path does not fit `PANEL_VALUE_WIDTH`; a version alone does not tell a
    branch cut from the tag apart from the tag. The pair says where the copy
    came from and which release it belongs to, and the line `main` writes to
    stderr carries the path in full, the way `moved_line` carries what the
    panel cannot. Elided at the frame (`fit`), so a long
    version is a shorter label and never a wider row. `running` is this
    file unless a case names another. The two paths are compared resolved.
    """
    running = __file__ if running is None else running
    tree = root is not None and gitcmd_module().inside(
        os.path.realpath(running), os.path.realpath(root)
    )
    origin = "tree" if tree else "plugin"
    return stamp_module().fit(f"{origin} {plugin_version(plugin)}")


def gate_copy(root, plugin=PLUGIN, running=None, installed=None):
    """The panel's `gate` row, or None where it would say nothing.

    In this repository every run is redirected to the tree's copy, so a row
    printed on every run would read `tree <version>` every time and tell
    nobody anything. It prints only where the copy that measured the tree is
    NOT the copy the caller invoked:

      - the running copy lies under the gated root, AND
      - its bytes differ from `installed`, the copy the caller invoked, whose
        path the redirect hands the child in `INVOKED_AS_VAR` and `main`
        passes here; or `installed` is None — the tree's copy invoked
        directly, or redirected by an installed copy that sets no
        `INVOKED_AS_VAR`, either way with no path handed over — which is the
        direction that says more when it cannot tell.

    A repository that ships no gate runs the invoked copy, which is not under
    its root, so it gets no row: there the row would carry no information.

    **Two bounds, named rather than claimed.** It compares one file, so a
    tree that changed a sibling arm (`chain_check.py`, say) and not
    `broad_gate.py` prints no row although the arms it runs are the tree's;
    and an installed copy that cannot be read counts as different, so the row
    prints. Versions are not compared: within a release cycle the tree's
    `plugin.json` equals the installed one until the release bumps it, so a
    branch that changed the gate would print nothing exactly when it matters.
    """
    running = __file__ if running is None else running
    if root is None or not gitcmd_module().inside(
        os.path.realpath(running), os.path.realpath(root)
    ):
        return None
    if installed:
        try:
            with open(running, "rb") as mine, open(installed, "rb") as theirs:
                if mine.read() == theirs.read():
                    return None
        except OSError:
            pass
    return copy_origin(root, plugin, running)


def running_line(root):
    """The one stderr line every run carries once the root has resolved:
    the running copy's absolute path and which copy it is."""
    return f"agentic gate: gate {os.path.realpath(__file__)} ({copy_origin(root)})"


def redirect_line(root, shipped):
    """What `main` writes before handing the run to the tree's own copy."""
    return (
        f"agentic gate: {root} ships its own gate; running {shipped} "
        f"(tree {plugin_version(root)}) in place of "
        f"{os.path.realpath(__file__)} (plugin {plugin_version(PLUGIN)})"
    )


# --- which base, and it is the one CI will read ----------------------------
#
# `.github/workflows/hygiene.yml` spells every base it takes
# `origin/${{ github.base_ref }}`, at its four base-taking steps. That is not
# a choice the workflow made: a runner's checkout has no local branch, so the
# remote-tracking ref is the only thing that resolves there. A gate that took
# the ref AS TYPED would resolve the LOCAL one, and the two part as soon as
# the local ref falls behind: the gate passes a branch green that CI refuses
# at the same commit.
#
# `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py` holds this spelling
# against the workflow's, so the two readers cannot drift apart in silence.
REMOTE_BASE = "refs/remotes/origin/{ref}"
REMOTE_LABEL = "origin/{ref}"
UPSTREAM_BASE = "{ref}@{{upstream}}"


class Base:
    """Which commit the gate compares against, and where that spelling came
    from: the caller's `--base`, the ref the resolution landed on, and both
    refs' commits.

    `commit` is what every check is handed, because anything recorded as
    evidence names a commit rather than a ref: a ref re-resolves and a commit
    does not. `ref` is what a
    person reads, in the panel and in the line below.

    `commit` is None for a base that resolves nowhere. That is not this
    unit's refusal to raise: `gate()` owns the message, and the message has
    to quote the spelling the caller typed rather than a resolution of it.
    """

    __slots__ = ("commit", "given", "given_commit", "ref")

    def __init__(self, given, given_commit, ref, commit):
        self.given, self.given_commit = given, given_commit
        self.ref, self.commit = ref, commit

    @property
    def moved(self):
        """True where resolving changed the answer — including the case where
        the given spelling names no commit in this checkout at all, which is
        an ordinary clone that never made a local branch for its base."""
        return self.commit != self.given_commit


def moved_line(root, base):
    """The one line printed where resolving the base MOVED the answer, or
    None where the given spelling and the resolved one are the same commit.

    Printed and then the run continues, rather than refused: a refusal's only
    repair is a `git fetch` and a second nine-minute gate, performed by a
    person the run has no way to ask, and it would fire on the ordinary
    release case where a sibling merges while this branch is open.

    **Nothing prints where the two agree.** A line on every run is a line
    people learn to skip.

    Two fillings, because a given spelling can name no commit at all. A clone
    that never made a local branch for its base is an ordinary checkout, and
    resolving it in silence would be the very defect this repairs — so
    `Base.moved` compares commits, and `None` is not a hash.

    **It never says CI reads a ref CI does not read.** Step 1 of the rule is
    `<base>@{upstream}`, which a clone tracking a second remote — a fork with
    an upstream — answers with something that is not `origin/<base>`, and the
    workflow spells `origin/<base>` literally. Where the two part, the line
    says what THIS checkout declares and names the ref a runner would read
    beside it. `skills/code-review/gate-to-pull-request.md` has the
    orchestrator quote this line, so a sentence that can be wrong here is
    wrong in what a person reads.

    **And it names a runner's ref only where a runner could hold one.** One
    spelling would over-claim the clause above: `--base @{-1}` passes
    `names_a_branch`, because `check-ref-format --branch` expands `@{-N}`
    before it checks, and the runner label built out of it is `origin/@{-1}`
    — a name no ref can have. `a_runner_could_hold` asks git about the
    constructed label, and where git refuses it the line says the runner has
    no counterpart for that spelling instead of naming one.

    **The counts name what they are measured against.** `1 ahead, 0 behind`
    has no subject and both refs are in the sentence, so the reading that
    makes it true is the nearer noun rather than anything stated."""
    if not base.moved:
        return None
    runner = REMOTE_LABEL.format(ref=base.given)
    if base.ref == runner:
        reads = f"CI reads {base.ref}, which is {base.commit}"
    elif a_runner_could_hold(root, runner):
        reads = (
            f"this checkout says {base.given} tracks {base.ref}, which is "
            f"{base.commit} — not the {runner} a runner reads"
        )
    else:
        reads = (
            f"this checkout says {base.given} tracks {base.ref}, which is "
            f"{base.commit}; a runner's checkout has no counterpart for "
            f"{base.given}"
        )
    if base.given_commit is None:
        return (
            f"agentic gate: --base {base.given} names no commit in this "
            f"checkout; {reads}. Every check below was asked about {base.ref}."
        )
    # `--left-right` counts each side of the symmetric difference: what the
    # given spelling holds that the resolved one does not, then the reverse.
    counts = git(
        root, "rev-list", "--count", "--left-right", f"{base.given}...{base.ref}"
    )
    apart = ""
    if counts and len(counts.split()) == 2:
        behind, ahead = counts.split()
        apart = f" — {base.ref} is {ahead} ahead and {behind} behind {base.given}"
    return (
        f"agentic gate: --base {base.given} is {base.given_commit} in this "
        f"checkout; {reads}{apart}. Every check below was asked about "
        f"{base.ref}."
    )


def short_commit(root, rev):
    """`rev`'s short commit hash, or None where it names no commit."""
    out = git(root, "rev-parse", "--short", f"{rev}^{{commit}}")
    return out.strip() if out and out.strip() else None


def names_a_branch(root, given):
    """True where `given` is a spelling a branch could have.

    Asked of git rather than of a pattern written here, because the rule this
    guards — which remote-tracking ref a BRANCH corresponds to — is meaningful
    only for a branch name, and git already owns what one is.

    **`--branch` EXPANDS `@{-N}` and then checks what it expanded to.** That
    is the property, and it is not the same as refusing everything carrying
    `@{…}`. On git 2.54.0, `@{-1}` is accepted and the command prints
    the branch it expanded to (`base`); `HEAD`, `HEAD~1`, `base@{u}` and
    `topic@{1}` are each refused with *is not a valid branch name*. `base`,
    `release/vX.Y.Z` and a short SHA are accepted. The SHA being accepted is
    right: it is a legal branch name, and no ref exists for it, so it reaches
    the fallback either way.

    `@{-1}` being accepted is right too — it does name a branch, so taking
    that branch's upstream is coherent. What it is NOT is a spelling a
    runner's checkout can build a remote-tracking ref out of, and that is a
    different question, asked of git separately in `a_runner_could_hold`.
    """
    return git(root, "check-ref-format", "--branch", given) is not None


def a_runner_could_hold(root, ref):
    """True where `ref` is a name a ref in a runner's checkout could have.

    A different question from `names_a_branch`, and it has to be, because
    `--branch` expands `@{-N}` before it checks: `@{-1}` passes that call and
    the `origin/@{-1}` built out of it is not a name any ref can have. Git
    refuses the whole name here, so `origin/@{-1}` comes back False while
    `origin/base` comes back True.

    Asked of git rather than of a pattern written here, because a
    hand-written guard closes the spelling in front of it and moves the
    defect one step down instead of closing the class, as a guard on `HEAD`
    alone moves it to `origin/HEAD` (`resolve_base`).
    """
    return git(root, "check-ref-format", ref) is not None


def resolve_base(root, given):
    """`--base` as CI will read it, as a `Base`.

    Three steps, in order:

      1. `<given>@{upstream}` — what THIS checkout says the base tracks. It
         comes first because in a clone whose base branch tracks a second
         remote (a fork with an upstream), reaching for `origin/` would
         compare against the fork's stale copy.
      2. `refs/remotes/origin/<given>` — the spelling the workflow uses
         literally, and what a runner always has.
      3. the ref as given. A base with no remote-tracking counterpart — never
         pushed, a bare SHA, a repository with no remote at all — resolves to
         itself, and every gate fixture in the suite is that repository.
         **What does NOT stay the same there is what the consumers are
         handed.** The resolution turns the ref into its commit for them too,
         so that repository's `Broad gate` cell, its `BROAD GATE FAILED` line and the
         baselines the child checks quote back all name a hash where the
         caller typed a branch.

    Nothing is fetched. A remote-tracking ref is only as fresh as the last
    fetch, and a check does not move refs to make itself pass: an
    unattended run may have no credentials. What this buys
    is that the gate asks the question the merge is judged by; what it cannot
    buy is that the answer is current, which is why the ref is named in what
    a person reads.
    """
    given_commit = short_commit(root, given)
    # Both steps are asked only of a spelling a BRANCH could have.
    # `@{upstream}` is a suffix on any revision expression, so
    # `HEAD@{upstream}` answers for the branch the checkout is sitting on
    # rather than for the one `--base` named; and a clone creates
    # `refs/remotes/origin/HEAD`, so guarding step 1 alone would move the same
    # defect one step down and resolve `--base HEAD` to `origin/HEAD`. A short
    # SHA is a legal branch name and needs no guard: neither ref exists for
    # it, so it reaches the fallback.
    if names_a_branch(root, given):
        tracked = git(
            root, "rev-parse", "--abbrev-ref", UPSTREAM_BASE.format(ref=given)
        )
        if tracked and tracked.strip():
            name = tracked.strip()
            commit = short_commit(root, name)
            if commit is not None:
                return Base(given, given_commit, name, commit)
        commit = short_commit(root, REMOTE_BASE.format(ref=given))
        if commit is not None:
            return Base(given, given_commit, REMOTE_LABEL.format(ref=given), commit)
    return Base(given, given_commit, given, given_commit)


def agentory_home(root):
    """The shared place `optin.home_paths` gives where it is the root, else
    `<git-common-dir>/agentory/`, else None — the places every `agentory/…` path in
    this plugin resolves to (contract rule 11), read in that order. Each is
    the root only where `lib/optin.py#marked` finds the marker, so an `agentory/`
    the project keeps for itself is never read for a command. The answer is
    `lib/optin.py#marked_home`'s; the scratch opt-out is not read here,
    because a throwaway repository still runs its broad command when
    somebody asks for it."""
    return sibling.load(OPTIN).marked_home(root) or None


def broad_command(home):
    """The `Broad gate` key's value, or None for every way of not having
    one: no file, no key, and an empty value.

    **What will not read is refused, not read as no key**: a config
    `lib/config.py#config_pairs` refuses, one that will not read or
    parse, and a `Broad gate` key written twice or holding no string. Each
    raises `Refused` naming the path, so the broad gate exits 2 with
    nothing run. Read as no key, an unreadable file would be reported
    as a missing one, which sends a person to add a key the file already
    holds, and a doubled key would run one of its commands."""
    config = sibling.load(CONFIG_READER)
    pairs, refused = config.config_pairs(home)
    if refused is not None:
        raise Refused(f"agentic gate: {refused}. Nothing ran")
    value, refused = config.config_value(pairs, KEY)
    if refused is not None:
        raise Refused(
            f"agentic gate: {config.config_path(home)}: {refused}. Nothing ran"
        )
    return value or None


def missing_row(home):
    """The refusal for a `Broad gate` key the config does not hold.

    It names no command to write and prints no key to type. The only reader
    standing here is a session, so a message asking for the command asks
    for the one thing the key may not be: a session's own choice. A session
    that met such a message after its review rounds had settled ran four
    candidate commands, chose one, wrote the key, and told the owner
    afterwards. The message says whose the key is and where they answer
    it."""
    return (
        f"agentic gate: {sibling.load(CONFIG_READER).config_path(home)} has no "
        f"`{KEY}` key, so "
        "there is no command to run — and choosing one is not this "
        "session's to do. There is no default because the key is a thing a "
        "person wrote, and what the broad run covers is exactly that "
        "(`skills/verify/SKILL.md` *The Inspection Test*): a session that picks a "
        "command here checks its own choice.\n"
        "Take it to whoever owns the repository. `/agentic:config` is where "
        "they answer it — it shows every key and adds this one — and "
        "`templates/setup/config.md` *The criterion for choosing "
        "a value* is what they choose against. Nothing ran."
    )


# --- looking at the value before a shell gets it -------------------------


def wholly_substituted(value):
    """The opening delimiter of a command substitution wrapping the WHOLE
    value — `` ` `` or `$(` — or None where nothing wraps it.

    A pair that closes early wraps a part rather than the whole, and a part
    is the repository's own composition: `pytest -n $(nproc)` still runs as
    the command it reads as. So `$(a) && b` reads as None here, and so does
    `` `a` && `b` `` — a value nothing in this module claims to catch. Both
    fall out of one reading, which is the point: what is refused is a form,
    not the characters in it.
    """
    if len(value) > 1 and value[0] == "`" == value[-1]:
        return "`" if "`" not in value[1:-1] else None
    if not value.startswith("$(") or not value.endswith(")"):
        return None
    depth = 0
    for i, char in enumerate(value[1:], 1):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return "$(" if i == len(value) - 1 else None
    return None


# --- what `cmd.exe` reads as a command name ----------------------------------
#
# `subprocess.run(..., shell=True)` on Windows runs `%COMSPEC% /c "<string>"`,
# and `COMSPEC` is `cmd.exe` unless somebody changed it. `cmd.exe` reads a `/`
# in a command NAME as the start of a switch, so `bin/test -q` runs a command
# called `bin` with the argument `/test`, prints "not recognized" in the
# machine's own language, and exits 1, which the failure form then reports as
# the suite failing (#448). `not_as_written` refuses that name, and nothing
# is rewritten.

CMD_EXE = "cmd.exe"
# Each can move where `cmd.exe` ends a command: a `"` hides a separator, a `^`
# escapes one, and a `%VAR%` can expand to one. The reading stops at the first.
CMD_CUT = '"^%'
# The words after which `cmd.exe` reads the next word as a command name.
CMD_SEPARATORS = ("&&", "||", "&", "|")
CMD_WORD = re.compile(r"[^ \t]+")


def cmd_exe_reads(windows=None, comspec=None):
    """Whether `subprocess.run(..., shell=True)` hands its string to
    `cmd.exe`: Windows, where `COMSPEC` names `cmd.exe` or is unset, which
    Python answers with `cmd.exe` too.

    `not_as_written` reads a command name for `cmd.exe` only, and this is
    where it asks. Keyed on the shell and not on `os.name` alone, because a
    Windows machine can name a POSIX shell in `COMSPEC`
    (`tests/conftest.py#posix_row_shell_or_skip` exists for that machine),
    and a POSIX shell runs `bin/test` as written. `windows` and `comspec`
    default to this machine's, and are arguments so that both branches can
    be driven from either platform; `stamp.py#quote`'s docstring says
    what reading `os.name` in the body costs.
    """
    if windows is None:
        windows = os.name == "nt"
    if not windows:
        return False
    if comspec is None:
        comspec = os.environ.get("COMSPEC")
    # `ntpath` whatever this machine is: `C:\Windows\System32\cmd.exe` has no
    # `/` in it for `posixpath.basename` to split at.
    return not comspec or ntpath.basename(comspec.strip().strip('"')).lower() == CMD_EXE


def cmd_cut(value):
    """Where the reading of VALUE stops: its first `"`, `^` or `%`, or its
    length where it holds none."""
    found = [at for at in map(value.find, CMD_CUT) if at >= 0]
    return min(found, default=len(value))


def command_names(text):
    """Each word of TEXT read as a command name, with its offset, in the
    order they stand: TEXT split at blanks and tabs, and a word is a command
    name where it is the first, or where the word before it is exactly one
    of `CMD_SEPARATORS`."""
    before = None
    for match in CMD_WORD.finditer(text):
        if before is None or before in CMD_SEPARATORS:
            yield match.start(), match.group()
        before = match.group()


def names_in_a_directory(command, is_directory):
    """`(refused, not_read)`: the command names of COMMAND that start in a
    directory with `/`, split in two at `cmd_cut`. A name that ends before
    the cut is refused. A name that reaches the cut, holding its character,
    or stands past it is named as not read and never refused, so no refusal
    speaks of a spelling past the cut. Two lists of words in the order they
    stand, as the blank split of COMMAND gives them.

    A name starts in a directory where it holds a `/` and `is_directory`
    answers true for the part before its first `/`. The scan does no I/O of
    its own: `not_as_written` asks the root the command runs in (`in_root`).
    """
    cut = cmd_cut(command)
    refused, not_read = [], []
    for at, word in command_names(command):
        if "/" in word and is_directory(word.split("/", 1)[0]):
            (refused if at + len(word) <= cut else not_read).append(word)
    return refused, not_read


def listed(words):
    """WORDS in backticks, the last joined with `and`."""
    *rest, last = [f"`{word}`" for word in words]
    return f"{', '.join(rest)} and {last}" if rest else last


def backslashed(value, refused):
    """VALUE with `/` written `\\` in each word read as a command name that
    REFUSED holds and that ends before `cmd_cut`, and every other character
    where it was. A word spelt the same as an argument keeps its `/`, and so
    does the same name where it stands again past the cut."""
    out = list(value)
    cut = cmd_cut(value)
    for at, word in command_names(value):
        if at + len(word) <= cut and word in refused:
            out[at : at + len(word)] = word.replace("/", "\\")
    return "".join(out)


def in_root(root):
    """The directory question `names_in_a_directory` asks, put to ROOT: an
    empty part, `.` and `..` each name a directory there, and on Windows so
    does a drive such as `C:`, which `os.path.join` there answers with a
    directory on that drive."""
    return lambda part: os.path.isdir(os.path.join(root, part))


def not_read_line(config, value, not_read):
    """The one line naming the words the reading stopped before, or ""."""
    if not not_read:
        return ""
    return (
        f"agentic gate: the gate stopped reading the `{KEY}` key in {config} at its "
        f"first `{value[cmd_cut(value)]}`, which can move where cmd.exe ends a "
        f"command, so it did not read {listed(dict.fromkeys(not_read))}. Read as "
        "a command name, each starts in a directory, and cmd.exe would read its "
        "`/` as the start of a switch."
    )


def not_as_written(home, command, root, windows=None, comspec=None):
    """The refusal for a `Broad gate` value the gate would not run as the
    command it reads as — or None for every value it would.

    **The criterion has two halves: the value must run as the command it
    reads as, and the exit code the gate reads must be that command's.**
    `templates/setup/config.md` *Broad gate* owns it, owns the list of refused
    forms and owns the list of what stays allowed, each with its reason.
    This function is the half that acts; a form belongs here only by failing
    one of those halves there.

    Four forms fail one. The whole value wrapped in backticks, or in the
    `$(…)` spelling of the same thing, runs the checks first, DISCARDS their
    exit status, and executes their output as a command: the same content
    exits 1 bare and 0 wrapped, with the failure still on the screen. A
    trailing `&` backgrounds the line, so the shell answers 0 before any
    check has finished. And where the shell is `cmd.exe` (`cmd_exe_reads`
    with `windows` and `comspec`, this machine's by default), a command name
    that starts in a directory with `/` runs the part before the `/` as the
    command (`names_in_a_directory`).

    **What `cmd.exe` reads is read only as far as it is read exactly.** The
    value is read up to its first `"`, `^` or `%`, split at blanks and tabs,
    and a word is a command name where it is the first or follows a word
    that is exactly `&&`, `||`, `&` or `|`: within that part no quote hides
    a separator and no caret escapes one. A name is refused where the part
    before its first `/` is a directory under ROOT, the root the command
    runs in, or on Windows a drive (`in_root`). A word that reaches the cut,
    holding its character, or stands past it is never refused: where the
    same reading would refuse it, it is named on one stderr line before the
    run, or inside the refusal, and decides nothing. A name `cmd.exe` reads where
    this reading takes no command name, such as after a separator glued to
    a word in `a&& bin/x`, is neither refused nor named:
    `templates/setup/config.md` *Broad gate* states the rule the reading
    decides by and what a key that leaves it does.

    The key as meant removes the form its refusal names and nothing else, so
    a key that holds a second refused form is refused for it on the next
    run, by name.

    Everything else stays legal, a pipe included, because the value is an
    arbitrary shell command line by design and telling a status-discarding
    `;` from one inside a quoted argument needs a shell parser — whose own
    failure modes would make legitimate values unwritable.

    Nothing is stripped or rewritten. A value silently repaired here leaves
    the file still wrong and teaches the next person that it was right.
    """
    config = sibling.load(CONFIG_READER).config_path(home)
    value = command.strip()
    opener = wholly_substituted(value)
    unread = ""
    if opener == "`":
        form = "is the whole command wrapped in backticks"
        does = (
            "so a shell reads it as command substitution: the checks run "
            "first, their exit status is DISCARDED, and their output is then "
            "executed as a command. What this gate would read is that "
            "command's exit code and not the checks'"
        )
        meant = value[1:-1].strip()
    elif opener == "$(":
        form = "is the whole command wrapped in `$(…)`"
        does = (
            "which is command substitution in its other spelling and does "
            "the same thing: the checks' exit status is DISCARDED and their "
            "output is executed as a command in its place"
        )
        meant = value[2:-1].strip()
    elif value.endswith("&") and not value.endswith("&&"):
        form = "ends in a single `&`"
        does = (
            "so `/bin/sh` backgrounds the whole line and answers 0 before any "
            "check has finished. A pass read from that 0 covers nothing that "
            "ran. Under `cmd.exe` the same character separates two commands "
            "instead, which is a different wrong answer refused for the same "
            "reason: the exit code read is not the checks'"
        )
        meant = value[:-1].strip()
    else:
        if not cmd_exe_reads(windows, comspec):
            return None
        refused, not_read = names_in_a_directory(value, in_root(root))
        unread = not_read_line(config, value, not_read)
        if not refused:
            if unread:
                sys.stderr.write(unread + "\n")
            return None
        names = list(dict.fromkeys(refused))
        meant = backslashed(value, names)
        turned = [name.replace("/", "\\") for name in names]
        form = f"starts a command name in a directory with `/`: {listed(names)}"
        does = (
            "and the shell here is cmd.exe, which reads a `/` in a command "
            "name as the start of a switch, so it runs the part before the `/` "
            "as the command, which fails before any check has run, and the "
            f"report reads as the suite failing. cmd.exe runs {listed(turned)}, "
            "and `/bin/sh` reads that spelling as another name, so a key run "
            "under both shells names its commands with no directory in front, "
            "and hands a script's path to an interpreter as an argument"
        )
    return (
        f"agentic gate: the `{KEY}` key in {config} {form}, {does}.\n"
        f"    as written: {json.dumps({KEY: value}, ensure_ascii=False)[1:-1]}\n"
        f"    as meant:   {json.dumps({KEY: meant}, ensure_ascii=False)[1:-1]}\n"
        "Nothing ran, and nothing was repaired: the key is a person's to "
        "write, and a value quietly fixed here would leave the file still "
        "wrong. `templates/setup/config.md` *Broad gate* lists what is refused "
        "and what stays allowed, with the reason for each, and "
        "`/agentic:config` is the door to the key."
    ) + (f"\n{unread}" if unread else "")


# --- running one check ---------------------------------------------------


class Check:
    """One check's name, exit code, output text and where the output is."""

    def __init__(self, name, code, text, path):
        self.name, self.code, self.text, self.path = name, code, text, path

    @property
    def failed(self):
        return self.code != 0

    def first_lines(self, n=QUOTED):
        # exempt from splitlines: a tool's output
        lines = [ln.rstrip() for ln in self.text.splitlines() if ln.strip()]
        return lines[:n]


def run(name, command, root, keep, shell=False, env=None):
    """Run one check from the repository root, keep its output under
    `keep/<name>.txt`, and return it with the exit code read directly.

    A shell string is handed over as the key wrote it, on every platform:
    `gate`'s `SUITE` and `AGAIN_RUN` and `compare_at_base`'s `suite-at-base`
    each arrive here, and `gate` has refused, before any of them runs, a
    value the gate would not run as the command it reads as
    (`not_as_written`).
    """
    r = subprocess.run(
        command,
        cwd=root,
        shell=shell,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    text = r.stdout + ("\n" if r.stdout and r.stderr else "") + r.stderr
    path = os.path.join(keep, f"{name}.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(f"$ {command if shell else shlex.join(command)}\n")
        handle.write(f"exit {r.returncode}\n\n")
        handle.write(text)
    return Check(name, r.returncode, text, path)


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
# `PYTHONPATH`. Beside this file, so a tree that ships its own gate ships its
# own recorder with it (`gate_copy`).
RECORDER_DIR = os.path.join(HERE, "pytest_record")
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
    rule 3 says what that costs."""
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
    the order the records first name it; `collected` every file any line
    names. A file is its path made relative to the run's worktree and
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


def failing_files(text):
    """The test files pytest's `FAILED` lines name, in first-seen order —
    read only where the command's run at `HEAD` left no record carrying its key,
    and each of them then reads `NO_RECORD_AT_HEAD`."""
    return list(dict.fromkeys(FAILED_RE.findall(text)))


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
# still turns `new` into this: the limit rule 3 names.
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


def base_word(record, code, path):
    """The word `path` reads from the base's `RunRecord` and the exit of the
    run that wrote it — the five rows of `compare_at_base`'s table, and
    `new` given only where the record left nothing out."""
    if not record.sessions:
        return NO_RECORD
    if path in record.failing:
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


def compare_at_base(root, base, command, files, keep):
    """{file: `new` | `failing on base too` | `new? …`}, read off a record
    the base's own pytest wrote — never inferred.

    `files` are the failing files of the command's runs at `HEAD` that
    `words_of_two_runs` sends to the base, as `read_record` names them
    against `root`. A scratch worktree is added at
    `base`, the command runs there **once, unchanged** — nothing appended, no
    prefix cut — handed `recording_env` with a key of its own, its output
    kept as `suite-at-base.txt` and its record under `records/`, and the
    worktree is removed whatever happened. Each file is named against the
    scratch worktree the way it was named against `root`, and reads one row
    of this table:

      - no session carries the base's key: `NO_RECORD`;
      - a failing test or a failed collection of the file: `failing on base
        too`;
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
    `failing on base too` is not affected.

    The process that collected a test is the process that wrote its line,
    so there is no `whose` to decide: a test that runs pytest itself starts
    a pytest with no key, which records nothing, and a second runner in the
    command writes its own session with its own paths. Each line names its file
    by the path pytest holds for the test or the collector, carried on the
    report from the process that held it, and never by a name pytest made
    from that path, so no rootdir and no argument enters it. What
    `templates/setup/config.md` rule 3 names as left open is a test written
    against this gate's key or its file.

    The `run` call stays in this function's own body, one call for the one
    run: the shell sites are `gate`, which runs the command once at `HEAD`
    and a second time where the first run's record holds a failing file,
    and this function.
    """
    scratch = tempfile.mkdtemp(prefix="agentic-gate-base-")
    added = git(root, "worktree", "add", "--detach", scratch, base)
    if added is None:
        # The worktree that was not added still leaves the directory
        # `mkdtemp` made, and nothing below runs to remove it.
        shutil.rmtree(scratch, ignore_errors=True)
        return {f: NOT_CHECKED_OUT for f in files}
    try:
        key = record_key("base")
        ran = run(
            BASE_RUN,
            command,
            scratch,
            keep,
            shell=True,
            env=recording_env(keep, key),
        )
        record = read_record(records_dir(keep), key, scratch)
        return {f: base_word(record, ran.code, f) for f in files}
    finally:
        # A removal git did not answer names the worktree left behind and
        # does not replace the words the run above gave.
        try:
            git(root, "worktree", "remove", "--force", scratch)
        except gitcmd_module().Failed as unanswered:
            sys.stderr.write(
                f"agentic gate: the scratch worktree {scratch} was not removed: "
                f"{unanswered.line}\n"
            )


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


def once_line(path):
    """The line `trail/gate.md` holds below a run block for PATH, a file the
    run's first run at `HEAD` failed and its second passed: the path in
    backticks, or, where it holds a backtick or a line break
    (`_left_out`), as JSON writes a string, so the line stays one line;
    then `ONE_OF_TWO`."""
    said = json.dumps(path, ensure_ascii=False) if _left_out(path) else f"`{path}`"
    return f"{said} {ONE_OF_TWO}"


def failed_line(path, tree, base):
    """The line `trail/gate.md` holds for PATH, a file a run that failed
    read `ONE_OF_TWO`: `once_line`'s, then `, in a failed run at <tree>
    against <base>`, the run as a run block's `run:` line spells it, since
    the line stands under no block that names it."""
    return f"{once_line(path)}, in a failed run at {tree} against {base}"


def _held_record(item):
    """(path, text) of `<item>/trail/gate.md`: the text it holds, or a work
    item's heading where no file stands. Raises `Refused` where the file
    cannot be read."""
    # `lib/optin.py#GATE` is `/`-joined; split on `/`, the disk path takes
    # the platform's separator throughout.
    path = os.path.join(item, *sibling.load(OPTIN).GATE.split("/"))
    try:
        with open(path, encoding="utf-8") as handle:
            return path, handle.read()
    except FileNotFoundError:
        name = os.path.basename(os.path.normpath(item))
        return path, f"# {name} {chr(0x2014)} broad gate\n"
    except (OSError, UnicodeDecodeError) as exc:
        raise Refused(f"agentic gate: {path} could not be read ({exc})") from exc


def _write_record(item, path, text):
    """Write TEXT to PATH, `<item>/trail/gate.md`. Raises `Refused` where it
    cannot be written."""
    try:
        # `trail/` is made in a thread that has none yet, and never a
        # thread: an `--record` naming no directory is refused at the open.
        if os.path.isdir(item):
            os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        raise Refused(f"agentic gate: {path} could not be written ({exc})") from exc


def write_failed_lines(item, tree, base, files):
    """Append to `<item>/trail/gate.md`, below the text already there and a
    work item's heading opening a file that was not, one `failed_line` for
    each path of FILES, the files a run that failed read `ONE_OF_TWO`, and
    return its path; None, with nothing written, where FILES is empty. No
    run block is appended: the pull request check takes the last block for
    the newest run that passed. The lines stand outside every block, so no
    reader takes them for a field. Raises `Refused`, and writes nothing,
    where the file cannot be read or written, or where the file as it will
    stand is one the reader refuses at a line or reads other run blocks in
    than the held file."""
    if not files:
        return None
    path, held = _held_record(item)
    lines = "".join(failed_line(name, tree, base) + "\n" for name in files)
    text = held.rstrip("\n") + "\n\n" + lines
    fields = sibling.load(FIELDS_READER)
    before = fields.read(held, fields.GATE).blocks
    after = fields.read(text, fields.GATE)
    if after.refusals:
        line, why = after.refusals[0]
        raise Refused(f"agentic gate: {path} was not written: line {line}: {why}")
    runs = [block.fields[fields.RUN].value for block in after.blocks]
    if runs != [block.fields[fields.RUN].value for block in before]:
        raise Refused(
            f"agentic gate: {path} was not written: the reader reads its run "
            "blocks otherwise with the lines below them, since a fence above "
            "the lines is not closed"
        )
    _write_record(item, path, text)
    return path


def write_gate_file(item, tree, base, grew=None, once=()):
    """Append to `<item>/trail/gate.md` one run block, `run: <tree> against
    <base>`, with `grew: <GREW>` after it where GREW, `grew_value`'s, names
    a file, below the text already there, a work item's heading opening a
    file that was not, and return its path. Directly below the block, one
    `once_line` for each path of ONCE, the files the run's first run at
    `HEAD` failed where its second passed; the lines stand outside every
    block, so no reader takes them for a field. Nothing is appended where the
    last block the file holds names the same run, so one run holds one
    `grew:` line. Raises `Refused`, and
    writes nothing, where the file cannot be read or written, the run is not
    one the reader reads, or the file as it will stand, the held file where
    nothing is appended, is one the reader refuses at a line or reads with
    another run last."""
    path, held = _held_record(item)
    fields = sibling.load(FIELDS_READER)
    value = f"{tree} against {base}"
    pairs = [(fields.RUN, value)] + ([(fields.GREW, grew)] if grew else [])
    try:
        block = fields.assemble(pairs, fields.GATE)
    except ValueError as exc:
        raise Refused(f"agentic gate: {path} was not written: {exc}") from exc
    runs = fields.read(held, fields.GATE).blocks
    same = bool(runs) and runs[-1].fields[fields.RUN].value == value
    lines = "".join(once_line(path) + "\n" for path in once)
    text = held if same else held.rstrip("\n") + "\n\n" + block + lines
    # The file as it will stand is read back, the held file itself where its
    # last block already names this run: below a fence nobody closed the
    # block's closer closes that fence and no run reads, and a line the reader
    # refuses is refused at the pull request. Either is refused here, where a
    # person can fix the file.
    after = fields.read(text, fields.GATE)
    if after.refusals:
        line, why = after.refusals[0]
        raise Refused(f"agentic gate: {path} was not written: line {line}: {why}")
    if not after.blocks or after.blocks[-1].fields[fields.RUN].value != value:
        raise Refused(
            f"agentic gate: {path} was not written: the reader reads no run block "
            "at its end, since a fence above the block hides it"
        )
    if same:
        return path
    _write_record(item, path, text)
    return path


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
# Appended to the line of a file whose path holds a backtick or a line break,
# which the `grew:` line cannot hold; the path is then written as JSON writes
# a string, so the line stays one line.
LEFT_OUT = (
    "; its path holds a backtick or a line break, so a recorded run leaves it "
    "out of the `grew:` line"
)


def grown(root, home, base):
    """The reading of `lib/file_length.py#read` of HEAD's tree at ROOT, for
    the `File length` key of the root HOME, against the merge base of HEAD
    and the commit BASE, as the chain arm's check reads it. Where the two
    share no commit, the reading is handed no merge base and names no grown
    file. No root and no key are a reading that names nothing."""
    fork = (git(root, "merge-base", base, "HEAD") or "").strip() or None
    return sibling.load(FILE_LENGTH_READER).read(root, home, fork)


def _left_out(path):
    """Whether PATH holds what the `grew:` line cannot: a backtick, which
    ends an entry, or a line break, which ends the line."""
    return any(char in path for char in "`\r\n")


def grew_value(reading):
    """The value of the `grew:` line for READING's grown files, `past
    <guide>: ` then each file's backticked path and count joined by `, `,
    in the reading's order, which is git's; None where no file grew, and
    where every grown file's path is left out (`_left_out`)."""
    entries = [
        f"`{path}` {count}" for path, count, _was in reading.grew if not _left_out(path)
    ]
    if not entries:
        return None
    return f"past {reading.guide}: " + ", ".join(entries)


def grew_lines(reading):
    """One report line per file READING names as grown past the guide, with
    its count and the guide: the path in backticks, or, where the `grew:`
    line leaves it out, as JSON writes a string, with `LEFT_OUT`."""
    lines = []
    for path, count, _was in reading.grew:
        said = json.dumps(path, ensure_ascii=False) if _left_out(path) else f"`{path}`"
        line = GREW_LINE.format(guide=reading.guide, path=said, count=count)
        lines.append(line + (LEFT_OUT if _left_out(path) else ""))
    return lines


def rounds_rows(item):
    """The `rounds` row and, where a finding was deferred, the row beneath it.

    `<R>` is the count of round records. The row beneath counts the findings
    of every record that `chain_check.record_findings` reads as `deferred`, and
    lists their distinct homes after `→` in the order met. A home reaches
    the panel as ASCII, anything outside it reading `?`, because the letter
    twin maps only the owner's characters. A record the check's reader
    refuses anything of adds nothing beneath."""
    records = sibling.load(ROUTING).rounds(item)
    rows = [("rounds", str(len(records)))]
    # `main` loaded the check before any arm ran and the chain arm read its
    # `INSPECTING`, so this is the module the process already holds.
    chain = sibling.load(CHAIN_CHECK)
    stamp = stamp_module()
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
    stamp = stamp_module()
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
        rows += stamp.wrapped(SUITE, [tick + first, *(sep + part for part in more)])
    else:
        rows.append((SUITE, f"exit {checks[SUITE].code}"))
    rows.append((CHAIN_NAME, f"{tick}exit {checks[CHAIN_NAME].code}"))
    if item is not None:
        rows += rounds_rows(item)
    return [None if row is None else (row[0], fit(row[1])) for row in rows]


def failure_lines(check, verdicts=None, record=None, again=None):
    """What the failure form quotes for one check: its first lines, the
    failing files with their word where there are any, the exit code,
    and the file holding the rest. `record` is the `RunRecord` of the
    command's first run at `HEAD`, for the suite; None for every other
    check. `again` is the `(Check, RunRecord)` of the command's second run
    at `HEAD` where the gate took one, and the form ends with `AGAIN_LINE`:
    that run's exit, its counts where `suite_counts` gives them, and the
    file holding its output.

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
        if words == {NO_RECORD_AT_HEAD}:
            lines.append(NAMED_BY_FAILED_LINES)
        elif words == {NOT_CHECKED_OUT}:
            lines.append(BASE_NOT_CHECKED_OUT)
        else:
            lines.append(COMPARED_AT_BASE)
        lines.extend(f"  {f}  {word}" for f, word in verdicts.items())
    if record is not None and record.unplaced:
        lines.append(UNPLACED.format(count=record.unplaced))
    if record is not None and record.unended:
        lines.append(UNENDED_HERE.format(count=record.unended))
    if record is not None and record.unread:
        lines.append(UNREAD_HERE.format(count=record.unread))
    if check.name == SUITE:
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
    f"unless they read `{ONE_OF_TWO}`:"
)
NAMED_BY_FAILED_LINES = (
    "failing test files, named by FAILED lines; the base was not run:"
)
BASE_NOT_CHECKED_OUT = (
    "failing test files, not compared: the base could not be checked out:"
)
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
    return ["", ONCE_HEADING, *(f"  {path}  {ONE_OF_TWO}" for path in files)]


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
    f"({NO_RECORD_CAUSES.format(kept='suite.txt')}), so this exit code is not "
    "a count of failing tests"
)


# --- the command -------------------------------------------------------------
#
# The first line of a run's stdout. The verdict word `cleared` is the
# inspector's, in `inspection.md`, and this run comes before the inspector is spawned
# and judges nothing, so its heads say what it did: the broad gate passed or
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
    names = stamp_module().cleared_names(tree, base, branch, ref)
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
    stamp = stamp_module()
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
    root = sibling.load(OPTIN).toplevel(os.path.abspath(args.root or os.getcwd()))
    if not root:
        raise Refused(
            f"agentic gate: {args.root or os.getcwd()} is not in a git repository — "
            "nothing ran"
        )
    home = agentory_home(root)
    if home is None:
        # The two places as `optin.home_paths` gives them, as `agentic mode`
        # prints them.
        shared, local = sibling.load(OPTIN).home_paths(root)
        raise Refused(
            f"agentic gate: {root} has no agentory/ root at either place a root lives "
            f"(`{shared}`, `{local}`, its README.md opening with the marker) — "
            "this repository is not opted in, and there is no config to read a "
            "command from. Nothing ran"
        )
    command = broad_command(home)
    if command is None:
        raise Refused(missing_row(home))
    # The one place the value is looked at before a shell is handed it, and
    # the only one there needs to be: the other runs of the command (its
    # second run at `HEAD`, and `compare_at_base`, which runs it once,
    # unchanged, at the base) are reached only after the run below, so this
    # refusal closes them by reachability rather than by a second guard in a
    # second place. Each runs the very command this refusal passed.
    unrunnable = not_as_written(home, command, root)
    if unrunnable:
        raise Refused(unrunnable)
    head = git(root, "rev-parse", "--short", "HEAD")
    if head is None:
        raise Refused(f"agentic gate: {root} has no HEAD to run over — nothing ran")
    # The one read of `args.base` in this file, and the count is held by a
    # case: a seventh consumer written later cannot take the unresolved value
    # without that case going red. Every check below asks `base.commit`,
    # which is the commit CI will compare against. The readers of
    # `base.given`, the caller's spelling, are none of them a check:
    # `moved_line`, which exists to say how that spelling differs from what
    # it resolved to, and the refusal below, which names the spelling that
    # resolved to nothing.
    base = resolve_base(root, args.base)
    if base.commit is None:
        raise Refused(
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
    branch = sibling.load(ROUTING).current_branch(root) or None
    item = None
    if args.record:
        if args.preflight:
            raise Refused(PREFLIGHT_RECORD)
        item = os.path.abspath(args.record)
        if not os.path.isdir(item):
            raise Refused(f"agentic gate: --record {args.record} is not a directory")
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
    said = moved_line(root, base)
    if said:
        sys.stderr.write(said + "\n")
    sys.stderr.write(
        f"agentic gate: `{KEY}` says: {command}"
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
    head_key = record_key("head")
    head = None
    # The command's second run at `HEAD`, its record and the words of the
    # files either run failed, where the first run's record holds a failing
    # file; and whether the suite passed on that run.
    again, words, passed_again = None, {}, False
    if not args.preflight:
        checks[SUITE] = run(
            SUITE, command, root, keep, shell=True, env=recording_env(keep, head_key)
        )
        head = read_record(records_dir(keep), head_key, root)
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
        if head.failing and (checks[SUITE].failed or head.unpassed):
            again_key = record_key("head")
            ran = run(
                AGAIN_RUN,
                command,
                root,
                keep,
                shell=True,
                env=recording_env(keep, again_key),
            )
            again = (ran, read_record(records_dir(keep), again_key, root))
            words = words_of_two_runs(head, checks[SUITE].code, again[1], ran.code)
            passed_again = (
                not ran.failed
                and not again[1].unpassed
                and all(words[path] == ONE_OF_TWO for path in head.failing)
            )
    # `--inspecting`: this run writes its run block to `trail/gate.md`
    # after it passes, so the check prints that one arm and does not fail
    # on it. Under the flag
    # the check judges as at a ready pull request and reads no pull
    # request's state, so nothing is written into the environment for it.
    inspecting = sibling.load(CHAIN_CHECK).INSPECTING
    checks[CHAIN_NAME] = run(
        CHAIN_NAME,
        [py, CHAIN, "--baseline", base.commit, "--root", root, inspecting],
        root,
        keep,
    )
    # No `--root`: `agentic.py mode` resolves the repository from the working
    # directory, which `run` already sets to the tree being gated.
    checks[MODE_NAME] = run(
        MODE_NAME, [py, AGENTIC_SCRIPT, "mode", "--check"], root, keep
    )
    # The files the change grew past the `File length` key's guide, read
    # once for every form below and for the record: the chain arm printed
    # them into its kept output, which no form quotes on a passing arm.
    reading = grown(root, home, base.commit)
    grew = grew_lines(reading)

    failures = []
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
        if not check.failed and not (name == SUITE and head.unpassed):
            continue
        if name == SUITE and passed_again:
            continue
        verdicts, record = None, None
        if name == SUITE:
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
                    at_base = (
                        compare_at_base(root, base.commit, command, sent, keep)
                        if sent
                        else {}
                    )
                    verdicts = {
                        path: at_base[path] if word is None else word
                        for path, word in words.items()
                    }
            else:
                verdicts = {f: NO_RECORD_AT_HEAD for f in failing_files(check.text)}
        failures.append(
            (
                name,
                failure_lines(
                    check, verdicts, record, again if name == SUITE else None
                ),
            )
        )
    # The files a suite that passed on its second run names in either form.
    once = list(head.failing) if passed_again else []
    sys.stderr.write(f"agentic gate: outputs kept under {keep}\n")
    if failures:
        # A run that failed appends no run block, and records each file it
        # read `ONE_OF_TWO`, from either run here, for the inspector to read
        # against the diff. A preflight never gets here with `item`.
        written = None
        if item is not None:
            written = write_failed_lines(
                item,
                tree,
                base.commit,
                [path for path, word in words.items() if word == ONE_OF_TWO],
            )
        form = failed_form(tree, base.commit, failures, branch, base.ref)
        if args.preflight:
            # The same per-check lines under a first line that names the
            # preflight. The form is kept in one place, and only its head is
            # the preflight's.
            form[0] = preflight_line(PREFLIGHT_FAILED, tree, base.commit)
        form += once_rows(once)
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
        written = write_gate_file(
            item, tree, base.commit, grew_value(reading), once=once
        )
    # The suite's counts are the run that passed: the second, where the
    # first failed.
    rows = panel(
        tree,
        base,
        checks,
        item,
        gate_copy(root, installed=getattr(args, "invoked_as", None)),
        branch=branch,
        run=again[1] if passed_again else head,
    )
    # One form on every stream: the head, the panel's rows as text,
    # and — the file being in the working tree while CI reads HEAD —
    # the line saying so, only where git still sees it uncommitted. Nothing
    # is drawn and no values file is written: the stamp is the inspector's,
    # queued at the write of an `inspection.md` reading `cleared`.
    names = stamp_module().cleared_names(tree, base.commit, branch, base.ref)
    lines = [GATE_PASSED.format(names=names)]
    lines += report_lines(rows, ascii_marks=args.shape or ascii_marks)
    lines += once_rows(once)
    lines += ["", *grew] if grew else []
    uncommitted = uncommitted_line(root, written)
    if uncommitted:
        lines.append(uncommitted)
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


# The one variable the gate reads, and it sets it itself: `main`
# hands the tree's copy, on the redirect, the realpath of the copy the caller
# invoked, and nobody else sets or reads it. `gate_copy` compares the two
# files' bytes to decide whether the panel's `gate` row says anything.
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
    status = git(root, "status", "--porcelain", "--", rel)
    if not (status and status.strip()):
        return None
    return said.format(path=rel)


def main(argv=None, console_wants_ascii=False):
    """`console_wants_ascii` is `is_utf8` asked of stdout as the process
    found it, negated — `__main__` asks before it reconfigures the
    streams. A caller in process names it, or gets the owner's marks."""
    parser = argparse.ArgumentParser(
        prog="agentic gate",
        description="The one broad run, after the rounds settle: the "
        "repository's command and the plugin's checks, then a report that "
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
    failed = gitcmd_module().Failed
    try:
        root = sibling.load(OPTIN).toplevel(os.path.abspath(known.root or os.getcwd()))
        if root:
            shipped = shipped_gate(root)
            if shipped is not None:
                sys.stderr.write(redirect_line(root, shipped) + "\n")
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
            sys.stderr.write(running_line(root) + "\n")
        # The check whose `INSPECTING` the chain arm passes, loaded before any
        # arm runs: a copy of the plugin without it is the loader's sentence
        # and exit 2, with no arm run, where the suite would otherwise run
        # first and the chain arm then fail.
        sibling.load(CHAIN_CHECK)
        return gate(args, console_wants_ascii)
    except Refused as exc:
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
    _ascii = not sibling.load(STAMP).is_utf8(sys.stdout)
    console.to_utf8()
    sys.exit(main(console_wants_ascii=_ascii))
