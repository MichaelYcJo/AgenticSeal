"""The suite's shared helpers and fixtures, and the environment every case runs in.

The module body sets that environment for every case and every child: git's
template and maintenance, `gh`'s login and `PATH`.
"""

import ast
import atexit
import functools
import importlib.util
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tarfile
import tempfile

import pytest

# pytest's default `prepend` import mode puts a test file's own directory on
# `sys.path` as it imports that file. A test file that imports a helper from
# a test file in another directory under `tests/` would then find it only
# where pytest happened to import that directory first, and never in a run
# that names the importing file alone. So each directory under `tests/` that
# holds a test file goes on the path here, before pytest imports a test file.
_TESTS = os.path.dirname(os.path.abspath(__file__))
for _directory, _subdirectories, _names in os.walk(_TESTS):
    _subdirectories[:] = sorted(d for d in _subdirectories if d != "__pycache__")
    if (
        _directory != _TESTS
        and _directory not in sys.path
        and any(n.startswith("test_") and n.endswith(".py") for n in _names)
    ):
        sys.path.append(_directory)


# --- a `run:` script's code lines ------------------------------------------
#
# A case reads a workflow through `tests/workflows.py#load`, and the parser
# drops YAML's comments. A `run:` script it returns still holds the shell's
# own comments, which do not run, so a case that reads a script for a flag or
# a command reads its code lines here: a flag in a comment is no flag (#462).
# `code_line` is driven over lines in `tests/test_conftest.py`. The two
# helpers are a test helper and refuse nothing.


def code_line(line):
    """`line` of a `run:` script with its shell comment taken off, or `None`
    where all of it is one.

    This is the one reading a parser does not give: what a workflow's YAML
    holds is read through `tests/workflows.py#load`, and only a script's
    lines come here. A line whose first non-blank character is `#` is a
    comment. So is the rest of a line from a `#` that follows a blank and
    stands outside `"…"` and `'…'`, where the shell stops reading. Inside
    `"…"` a backslash escapes the next character, so `\"` does not close
    the string; `'…'` has no escape. A quote is tracked from wherever it
    stands, so a stray apostrophe keeps a later ` #` as text, which reads a
    comment as code.

    **Not tracked, and named rather than claimed:** quotes are read one line
    at a time, so a double-quoted string that spans lines of a script is not
    seen, and a line inside it whose first non-blank character is `#` is
    dropped as a comment. That one drops code. No workflow line in this
    repository had the shape when round 1 of work item 1790297086 looked for
    it.
    """
    if line.lstrip().startswith("#"):
        return None
    quote, escaped = None, False
    for i, c in enumerate(line):
        if escaped:
            escaped = False
        elif quote:
            if quote == '"' and c == "\\":
                escaped = True
            elif c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c == "#" and i > 0 and line[i - 1] in " \t":
            return line[:i].rstrip()
    return line


def code_lines(text):
    """`text` with every comment removed, one line per line that is code."""
    return [kept for kept in map(code_line, text.splitlines()) if kept is not None]


def _build_repo(d):
    """`git init` a repo at `d`, with one committed file and a feature branch."""
    git = lambda *a: subprocess.run(
        ["git", "-C", str(d), *a],
        check=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    git("init", "-q")
    git("config", "user.email", "t@t")
    git("config", "user.name", "t")
    (d / "f.txt").write_text("one\ntwo\nthree\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "-qm", "base")
    git("branch", "feature/x")


def build_tracked_tree(d, files, deleted=()):
    """A repository at `d` holding `files`, with `deleted` removed from disk.

    `files` is `{relative path: text}`; every one of them is committed, and
    each entry of `deleted` is then unlinked WITHOUT staging the removal, so
    it stays in the index and leaves the working tree. That is the state
    `agentic settle --apply` leaves, since it deletes each directory and stages
    nothing (`docs/releasing/release-checklist.md` *Settle what earlier
    releases left behind*), and the state `on_disk` below is about.

    A real `git init` rather than a directory of files, for the reason
    `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py#test_the_templates_check_reads_prose_only_and_descends`
    already records: a fixture git never sees would report nothing and the
    case would pass having exercised nothing. `GIT_TEMPLATE_DIR` is emptied
    above, so the `git init` costs almost nothing.
    """
    d = pathlib.Path(d)
    d.mkdir(parents=True, exist_ok=True)
    git = lambda *a: subprocess.run(
        ["git", "-C", str(d), *a],
        check=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    git("init", "-q")
    git("config", "user.email", "t@t")
    git("config", "user.name", "t")
    for rel, text in files.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    git("add", "-A")
    git("commit", "-qm", "base")
    for rel in deleted:
        (d / rel).unlink()
    return d


def git_listing(root, *args, check=False):
    """The paths `git <args>` names under `root`, whitespace-split.

    One spelling of a block six helpers had copied (round 1 ⬜ 8). `-C <root>`
    rather than `cwd=`, so the path the command acts on is written out.

    **The listing WORDS stay at the call site on purpose.**
    `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py` finds a scope that
    derives a path list by the string constants the call itself names, so
    moving `ls-files` in here would take every one of those scopes out of the
    class it enumerates — the check going quiet on the very refactor that was
    meant to tidy it.
    """
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=check,
    ).stdout.split()


def archived(root):
    """Every path the archive git builds from the index of the repository at
    ROOT writes, with the working tree's attributes, a directory's among
    them. The index's tree is written from a copy of the index, so a git
    process holding the index's lock, a case running beside this one among
    them, is left to finish."""
    index = subprocess.run(
        ["git", "-C", root, "rev-parse", "--git-path", "index"],
        capture_output=True,
        check=True,
        encoding="utf-8",
    ).stdout.strip()
    with tempfile.TemporaryDirectory() as scratch:
        copy = os.path.join(scratch, "index")
        shutil.copyfile(os.path.join(root, index), copy)
        tree = subprocess.run(
            ["git", "-C", root, "write-tree"],
            capture_output=True,
            check=True,
            encoding="utf-8",
            env={**os.environ, "GIT_INDEX_FILE": copy},
        ).stdout.strip()
    tar = subprocess.run(
        ["git", "-C", root, "archive", "--worktree-attributes", "--format=tar", tree],
        capture_output=True,
        check=True,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as members:
        return members.getnames()


def on_disk(root, listed):
    """Split a git path listing into what is on disk and what is not.

    `git ls-files` lists the INDEX, so a tracked file the working tree has
    deleted is on the list with nothing behind it. A walk that opens every
    listed path ends there with a `FileNotFoundError`, no file after it is
    read, and the rule the walk holds reports nothing at all (#432, #282).

    **The missing half is returned rather than dropped.** A sweep that judges
    what it finds is strictly better off for the skip -- on this tree it used
    to report nothing about any file. A case that reads the corpus to prove an
    entry is still ALIVE is not: to it a skipped file and a deleted entry are
    the same evidence, so a silent skip buys it a false alarm. Those callers
    hand the missing list to `decline_if_shrunken`; a positive sweep judges
    what remains and ignores it.
    """
    present, missing = [], []
    for rel in listed:
        (present if os.path.isfile(os.path.join(root, rel)) else missing).append(rel)
    return present, missing


def shrunken_corpus(missing, what):
    """The reason a case gives when its verdict needs the whole corpus.

    Every path by name rather than a count. A claim removed from a corpus
    without a word is the direction a checker of claims must not fail in,
    and a bare number is that silence with a digit in front of it -- the
    reader cannot tell which entry went unjudged, which is the one thing
    they need in order to judge it by hand.
    """
    return (
        f"{len(missing)} tracked path(s) are listed by git and not on disk, so "
        f"{what} cannot tell a file this run skipped from an entry that is "
        "really gone, and is not judging. Missing: " + ", ".join(sorted(missing))
    )


def decline_if_shrunken(missing, what):
    """`pytest.skip` with `shrunken_corpus`'s reason when anything is missing."""
    if missing:
        pytest.skip(shrunken_corpus(missing, what))


LIB = os.path.join(os.path.dirname(__file__), "..", "lib")

# One run of this suite calls `git init` 403 times, and each call copies the
# default template into the new repository: 18 files where 2 are enough, 14 of
# them sample hooks that nothing in this suite runs or reads. That is roughly
# 6,400 files created and never opened again -- free on a filesystem that
# creates files cheaply, and not free on windows, where the virus scanner
# opens each one as it appears.
#
# Set here rather than at the fifteen `git init` call sites, because `git`
# reads the template location from the environment and the tests should not
# each have to remember. An empty template still leaves a complete repository:
# `config`, `HEAD`, `objects/` and `refs/` are `git init`'s own work, not the
# template's.
_EMPTY_GIT_TEMPLATE = tempfile.mkdtemp(prefix="agentic-empty-git-template-")
os.environ["GIT_TEMPLATE_DIR"] = _EMPTY_GIT_TEMPLATE
atexit.register(shutil.rmtree, _EMPTY_GIT_TEMPLATE, True)

# `git commit` forks a detached `git maintenance run --auto` when
# maintenance.auto is on (the default), which keeps touching
# `.git/objects/` -- creating and removing `maintenance.lock` -- after the
# `commit` call has already returned. Several fixtures in this suite build
# one repository and `shutil.copytree` it into many tests, so that detached
# process racing a copy is no longer a one-in-many-runs coincidence: it read
# `.git/objects/maintenance.lock`'s directory entry, then found the file gone
# by the time it opened it, and failed the copy (observed on ubuntu CI).
# Disabled through the environment, not a global git config write, so a
# developer's own `maintenance.auto` setting is untouched.
os.environ["GIT_CONFIG_COUNT"] = "1"
os.environ["GIT_CONFIG_KEY_0"] = "maintenance.auto"
os.environ["GIT_CONFIG_VALUE_0"] = "false"

# The suite runs with `gh` logged out, on every machine (#510). CI's pytest job
# has no token, so a case that falls through its stubs onto a live `gh` fails
# there -- and passed on every developer's machine and under the broad gate,
# because `gh` is logged in on both. Nothing local could see that class; CI
# found it after the branch was cleared.
#
# `gh` looks for its login in three places, in this order: a token variable,
# `hosts.yml` under its config directory, and the OS keyring. It reads the
# keyring even where no `hosts.yml` exists: `ActiveToken` falls back to the
# host's active-account slot, which `gh auth login` fills by default. Emptying
# the config directory hides only the second place. So the two variables `gh`
# reads first are SET, to a value no server accepts, and `gh` never reaches
# the keyring; the other two are removed. This happens at import, so every
# entry point (`bin/test`, bare `pytest`, the `uvx` fallback, each xdist
# worker) and every child that inherits `os.environ` sees it -- CI included,
# where a stray call now fails the same way it fails here: with a 401 from the
# server, instead of "gh auth login". A case that needs `gh` stubs it.
GH_CREDENTIALS = (
    "GH_TOKEN",
    "GITHUB_TOKEN",
    "GH_ENTERPRISE_TOKEN",
    "GITHUB_ENTERPRISE_TOKEN",
)
# Not a credential: what `gh` finds in place of one.
NOT_A_GH_TOKEN = "agentic-suite-runs-with-gh-logged-out"
_EMPTY_GH_CONFIG = tempfile.mkdtemp(prefix="agentic-empty-gh-config-")
os.environ["GH_CONFIG_DIR"] = _EMPTY_GH_CONFIG
atexit.register(shutil.rmtree, _EMPTY_GH_CONFIG, True)
for _name in GH_CREDENTIALS:
    os.environ.pop(_name, None)
os.environ["GH_TOKEN"] = NOT_A_GH_TOKEN
os.environ["GH_ENTERPRISE_TOKEN"] = NOT_A_GH_TOKEN

# The suite runs with `CLAUDE_CONFIG_DIR` unset (#1367). Claude Code keeps its
# transcripts, the user's `CLAUDE.md` and user skills under the directory that
# variable names. `skills/verify/scripts/session_cost.py#projects_dir` reads
# transcripts there, and `skills/verify/scripts/payload_meter.py#main` passes
# the variable to the meter, which reads the user's `CLAUDE.md` and skill
# shadows there. A case written for the unset variable would otherwise read
# the developer's own directory on a machine that sets it, in process and in
# every child. Removed at import for the reason `GH_CONFIG_DIR` is moved
# above; a case that needs the variable sets it.
os.environ.pop("CLAUDE_CONFIG_DIR", None)

# The suite runs with no workflow variable, under every event (#1058). Every
# workflow run sets `GITHUB_ACTIONS`, `GITHUB_EVENT_PATH` and the rest, and
# only a `pull_request` run sets `GITHUB_HEAD_REF`; a local run and the broad
# gate set none. Three cases that judged the checked-out branch passed on a
# local run, the broad gate and a `workflow_dispatch` run, and failed on pull
# request #1057's run (`gh run view 40446828473 --log-failed`), because the
# script they drove reads `GITHUB_HEAD_REF` first. So every name that starts
# with `GITHUB_` is removed here, at import, for the reason the block above
# is: every entry point, every fixture of every scope and every child that
# inherits `os.environ` sees the same environment.
# The names are read from the environment itself, so a variable a script
# starts reading later is covered without an edit here. A case that needs one
# sets it with `monkeypatch.setenv`. The limit: code that runs in this process
# and needs the runner's real value, such as a pytest hook writing the step
# summary, has to read it before this file is imported.
for _name in [n for n in os.environ if n.startswith("GITHUB_")]:
    del os.environ[_name]

# A step wrapped by `lib/stop_commands.py` sets `AGENTIC_WORKFLOW_COMMANDS` in
# its command's environment, and a writer of a workflow command appends to the
# file it names instead of printing (#1770). The `pytest` steps run under the
# wrapper, so the suite starts with the variable set there; a case that runs a
# writer and reads what it printed would find the line in the step's queue.
# Removed at import, for the reason the `GITHUB_` names above are.
os.environ.pop("AGENTIC_WORKFLOW_COMMANDS", None)

# `chain_check.py` asks `gh pr view --json isDraft` where no event payload
# exists (#866), except under `--inspecting`, the broad gate's run, which asks
# no state (#1620). A stub named `gh`, first on PATH from import,
# answers that one question and passes every other call to the `gh` that was
# on PATH, so `gh auth token` and the `PR` cell's question reach it as they
# did. Its default is the answer a branch with no pull request gets — exit 1,
# which the check reads as UNKNOWN and does not judge as a ready pull request
# (round 1's 🟡 2 of #866). A case that means a draft or a ready pull request
# says so (`gh_answers`).
# A child that imports this file again -- an xdist worker, a probe that runs
# it -- inherits a PATH that already holds a parent's stubs, so the real `gh`
# is looked for past every one of them.
GH_STUB_PREFIX = "agentic-gh-stubs-"
REAL_GH = shutil.which(
    "gh",
    path=os.pathsep.join(
        p
        for p in os.environ.get("PATH", "").split(os.pathsep)
        if GH_STUB_PREFIX not in p
    ),
)
GH_DRAFT_ARGS = ["pr", "view", "--json", "isDraft"]
GH_STATES = {
    "draft": '{"isDraft":true}',
    "ready": '{"isDraft":false}',
    # What `gh` printed with no pull request for the branch, measured
    # 2026-10-08 (`questions.md` M1 of 1791384155).
    "unknown": None,
}
_GH_STUBS = tempfile.mkdtemp(prefix=GH_STUB_PREFIX)
atexit.register(shutil.rmtree, _GH_STUBS, True)
GH_STUB_SCRIPT = """import subprocess, sys
ANSWER, REAL, ASKED = {answer!r}, {real!r}, {asked!r}
if sys.argv[1:] == ASKED:
    if ANSWER is None:
        sys.stderr.write('no pull requests found for branch "x"\\n')
        sys.exit(1)
    sys.stdout.write(ANSWER + "\\n")
    sys.exit(0)
if REAL is None:
    sys.stderr.write("gh: not on PATH under this suite\\n")
    sys.exit(1)
sys.exit(subprocess.call([REAL, *sys.argv[1:]]))
"""


def _write_gh_stub(state):
    """The directory holding a `gh` that answers STATE, written once."""
    home = os.path.join(_GH_STUBS, state)
    os.makedirs(home, exist_ok=True)
    script = os.path.join(home, "gh_stub.py")
    with open(script, "w", encoding="utf-8") as handle:
        handle.write(
            GH_STUB_SCRIPT.format(
                answer=GH_STATES[state], real=REAL_GH, asked=GH_DRAFT_ARGS
            )
        )
    if os.name == "nt":
        with open(os.path.join(home, "gh.cmd"), "w", encoding="utf-8") as handle:
            handle.write(f'@"{sys.executable}" "{script}" %*\r\n')
    else:
        stub = os.path.join(home, "gh")
        with open(stub, "w", encoding="utf-8") as handle:
            handle.write(f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n')
        os.chmod(stub, 0o755)
    return home


GH_STUB_DIRS = {state: _write_gh_stub(state) for state in GH_STATES}


def gh_answers(env, state):
    """ENV with the `gh` that answers STATE first on its PATH, and no other
    of the suite's stubs anywhere on it."""
    parts = [
        p
        for p in env.get("PATH", "").split(os.pathsep)
        if p and GH_STUB_PREFIX not in p
    ]
    return {**env, "PATH": os.pathsep.join([GH_STUB_DIRS[state], *parts])}


os.environ["PATH"] = gh_answers(dict(os.environ), "unknown")["PATH"]


# What a Claude Code session exports to every Bash child, and so to every git
# hook a fixture repository's stub runs (#692, `trail/phases/phase-1.md` M4). A
# suite run from inside a session inherits them and CI does not, so a stub
# would judge a fixture's commit on one and stay silent on the other (P2).
# Every case starts with none of them; a case about a session sets its own.
SESSION_VARIABLES = (
    "CLAUDECODE",
    "CLAUDE_CODE_SESSION_ID",
    "CLAUDE_PID",
    "CLAUDE_CODE_CHILD_SESSION",
    "CLAUDE_CODE_SESSION_ATTENDED",
    "CLAUDE_CODE_ENTRYPOINT",
)


@pytest.fixture(autouse=True)
def _no_session_in_the_environment(monkeypatch):
    for name in SESSION_VARIABLES:
        monkeypatch.delenv(name, raising=False)


def load_lib_module(filename, name):
    """The module FILENAME under `lib/`, run as a module named NAME."""
    spec = importlib.util.spec_from_file_location(name, os.path.join(LIB, filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# `lib/optin.py#MARKER`: an `agentory/` is the plugin's root only where its
# `README.md` opens with this line, so every helper below that builds a root
# writes it.
ROOT_MARKER = load_lib_module("optin.py", "agentic_optin_for_fixtures").MARKER

# `lib/config.py#check_key` raises for a key of `config.json` that the module
# does not name, and acts only where this variable is set. It is set here, at
# import, so every case and every child that inherits `os.environ` meets the
# check, and nothing outside the suite does: a user's session, a hook and a
# check script read each key as they did before the check.
os.environ[
    load_lib_module("config.py", "agentic_config_for_conftest").CHECK_KEYS_VARIABLE
] = "1"


def mark_root(home):
    """HOME made a directory whose `README.md` opens with the marker, the way
    first setup leaves a root, and returned. A README already there is left
    as it is."""
    home = pathlib.Path(home)
    home.mkdir(parents=True, exist_ok=True)
    readme = home / "README.md"
    if not readme.exists():
        readme.write_text(ROOT_MARKER + "\n", encoding="utf-8")
    return home


# Told apart by `shell_probe` below, and the caller is expected to act on the
# difference: one is a name that was never a shell, the other is a shell whose
# environment ate the answer.
NOT_A_SHELL = "not a shell here"
ATE_THE_PROBE = "its environment ate the probe"


def shell_probe(name):
    """Why `name` on PATH is not usable as a shell here, or None if it is.

    `shutil.which` was the whole question once, and on a `windows-latest`
    runner it resolves `bash` to `C:/Windows/System32/bash.exe` -- the WSL
    launcher, with no distribution installed. That is not a shell: it exits
    non-zero and prints an install notice in UTF-16, which arrives here as a
    string full of NUL bytes.

    The two ways to fail are not the same failure, and a caller that cannot
    tell them apart either fails on a name that was never a shell or stays
    quiet when a real one drops out:

      - a non-zero exit is a name that is not a shell at all, and the runner's
        `bash` is exactly that;
      - a zero exit with the wrong answer is a working shell whose environment
        wrote to stdout first. `zsh` sources `.zshenv` even non-interactively,
        so one `echo` in a developer's own removes it from the run.
    """
    try:
        r = subprocess.run(
            [name, "-c", "printf ok"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as e:
        return f"did not run ({type(e).__name__}) -- {NOT_A_SHELL}"
    if r.returncode != 0:
        return f"exited {r.returncode} -- {NOT_A_SHELL}"
    if r.stdout.strip() != "ok":
        return f"answered {r.stdout.strip()!r}, not 'ok' -- {ATE_THE_PROBE}"
    return None


def symlink_or_skip(target, link, directory=False):
    """`os.symlink(target, link)`, or skip the test where it is not permitted.
    DIRECTORY makes it a directory link, which Windows needs for a target
    that is a directory and POSIX ignores.

    Windows needs SeCreateSymbolicLinkPrivilege -- Developer Mode, or an
    elevated shell. A GitHub `windows-latest` runner has it and an ordinary
    developer machine does not, so `skipif(os.name == "nt")` and a bare
    `os.symlink` are both wrong in one direction each: the first drops the
    coverage where the privilege IS held, the second turns a missing
    privilege into a red suite for code nobody touched.

    Asked by attempting the call, because that is the only thing that answers
    it. Nothing is inferred from the platform.
    """
    # A missing parent is a fixture bug, and every one of its errors is an
    # `OSError` too -- so without this the skip would swallow it and the case
    # would read as "no privilege here" on a machine that has one.
    parent = os.path.dirname(os.path.abspath(str(link)))
    assert os.path.isdir(parent), f"the link's parent does not exist: {parent}"
    try:
        os.symlink(target, link, target_is_directory=directory)
    except OSError as exc:
        pytest.skip(f"symbolic links are not available here ({exc})")


def fifo_or_skip(path):
    """`os.mkfifo(path)`, or skip the test where it is not available.

    Asked by attempting the call, for the reason `symlink_or_skip` gives:
    `os.mkfifo` does not exist on Windows at all, and on a POSIX filesystem
    that has no named pipes it raises. Nothing is inferred from the platform.
    """
    parent = os.path.dirname(os.path.abspath(str(path)))
    assert os.path.isdir(parent), f"the fifo's parent does not exist: {parent}"
    maker = getattr(os, "mkfifo", None)
    if maker is None:
        pytest.skip("named pipes are not available here (no os.mkfifo)")
    try:
        maker(path)
    except OSError as exc:
        pytest.skip(f"named pipes are not available here ({exc})")


# What a POSIX shell answers, and what `cmd.exe` prints back verbatim.
POSIX_ROW_PROBE = "echo one; echo $(echo two)"

# The absolute path of a shell that runs `<program> -c <command>`: set and not
# empty, it is the shell the cases that need a POSIX shell run each row
# through, on any operating system (#1880).
POSIX_SHELL_VARIABLE = "AGENTIC_TEST_POSIX_SHELL"


def posix_row_shell_or_skip():
    """Return `run(command, **kwargs)`, which runs COMMAND through a POSIX
    shell as `subprocess.run` does, or skip where there is none.

    Which shell is asked in two ways.

    **`AGENTIC_TEST_POSIX_SHELL` set and not empty** names the shell: its
    own `-c` runs the command, and the probe asks that program. A program
    that does not start, or that does not answer the probe with `one` and
    `two`, FAILS the case and does not skip it, and the message names the
    variable and what the program answered. A leg that names a shell means
    to run the cases, and a skip there is the silent pass #1880 reports. The
    Windows legs of `.github/workflows/test.yml` set it to Git Bash. A
    `COMSPEC` that names bash would not do: Python starts
    `<COMSPEC> /c "<command>"`, and bash reads `/c` as a script path.
    `bash` on `PATH` would not do either, since on a `windows-latest` runner
    it is `C:/Windows/System32/bash.exe`, the WSL launcher with no
    distribution installed.

    **Unset or empty**, the probe asks `shell=True`, which is `/bin/sh` on
    POSIX and `%COMSPEC%` — normally `cmd.exe` — on Windows. `cmd.exe` has
    neither a `;` separator nor `$(…)` substitution: `echo a; echo b` is
    one `echo` that succeeds, and `$(echo x)` is a literal argument. So a
    fixture row written to fail, or to substitute, does neither there, and a
    case built on one is not failing to reproduce a defect, it has no defect
    to reproduce. The case skips there, with the reason below.

    **This is `symlink_or_skip`'s rule followed, not excepted.** That rule is
    *ask by attempting*, and the thing to attempt here is exactly which shell
    will run the row — asked through the same call the case makes, so the
    answer is the shell's own rather than a guess from `os.name`.
    `skipif(os.name == "nt")` would be wrong in both of the directions that
    rule names: it drops the coverage on a Windows machine whose `COMSPEC` is
    a POSIX shell, and it keeps asserting on a POSIX machine whose `/bin/sh`
    is something nobody expected.

    A case that only reads a REFUSAL needs none of this. `not_as_written`
    reaches no shell: it reads the value, the platform and the root, and a
    case passes the platform it means — `templates/setup/config.md` names
    what each shell does with the forms it lists.
    """
    named = os.environ.get(POSIX_SHELL_VARIABLE, "")
    if named:

        def run(command, **kwargs):
            # exempt from encoding: the caller's kwargs name it, as for subprocess.run
            return subprocess.run([named, "-c", command], **kwargs)

    else:

        def run(command, **kwargs):
            # exempt from encoding: the caller's kwargs name it, as for subprocess.run
            return subprocess.run(command, shell=True, **kwargs)

    try:
        r = run(
            POSIX_ROW_PROBE,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        if named:
            pytest.fail(
                f"{POSIX_SHELL_VARIABLE}={named!r} could not be run as "
                f"`<program> -c <command>` ({exc})"
            )
        pytest.skip(f"the shell behind `shell=True` could not be probed ({exc})")
    if r.returncode != 0 or r.stdout.split() != ["one", "two"]:
        if named:
            pytest.fail(
                f"{POSIX_SHELL_VARIABLE}={named!r} is not a POSIX shell: "
                f"{POSIX_ROW_PROBE!r} answered {r.stdout.strip()!r} "
                f"(exit {r.returncode}, stderr {r.stderr.strip()!r})"
            )
        pytest.skip(
            f"`shell=True` here is not a POSIX shell: {POSIX_ROW_PROBE!r} "
            f"answered {r.stdout.strip()!r} (exit {r.returncode}). A `;` "
            "separator and `$(…)` substitution are what this case's row is "
            "made of, and this shell has neither"
        )
    return run


def local_home(repo):
    """Create `<git-common-dir>/agentory/` for `repo` and return its path.

    The local-mode root (#80). Asked of git rather than spelled `.git/agentory`,
    because in a linked worktree `.git` is a FILE and the root belongs to
    the main tree's common directory, which is what the scripts read.
    """
    common = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--git-common-dir"],
        check=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    ).stdout.strip()
    home = pathlib.Path(os.path.normpath(os.path.join(str(repo), common))) / "agentory"
    return mark_root(home)


@pytest.fixture
def local(repo):
    """The `repo` fixture in local mode: `agentory/` under `.git/` and nowhere
    else."""
    home = local_home(repo)
    assert not (repo / "agentory").exists()
    return repo, home


def declare_routing(
    repo, item="1787708604-a-work-item", review="through the review chain", home=None
):
    """Write a routing declaration for the repo's current branch, and return
    the work-item directory the round records now live in.

    Everything that used to key on a pull request number keys on this: the
    declaration names its branch, and the checked-out branch looks it up.

    `home` is the root to write under when it is not `<repo>/agentory/` -- the
    path `local_home` returned, for a local-mode fixture.
    """
    branch = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--abbrev-ref", "HEAD"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    ).stdout.strip()
    d = mark_root(home if home else repo / "agentory") / "threads" / item
    d.mkdir(parents=True, exist_ok=True)
    (d / "routing.md").write_text(
        f"# {item} -- routing\n\n"
        "| Axis | Answer |\n|---|---|\n"
        f"| Review | {review} |\n"
        "| Destination | open the pull request |\n"
        f"| Branch | {branch} |\n",
        encoding="utf-8",
    )
    return d


def rounds_dir(item):
    """`<item>/trail/rounds/`, created. Where the round records live.

    A helper rather than `item / "trail" / "rounds"` at each call site: the
    tests that write a record are the ones that would keep an old path alive,
    and one spelling is what makes moving it again a single edit.
    """
    d = item / "trail" / "rounds"
    d.mkdir(parents=True, exist_ok=True)
    return d


@pytest.fixture(scope="session")
def _repo_template(tmp_path_factory):
    """One built repo, shared for the session; `repo` copies it per test."""
    d = tmp_path_factory.mktemp("repo-template")
    _build_repo(d)
    return d


@pytest.fixture
def repo(tmp_path, _repo_template):
    """A git repo with one committed file and a feature branch to switch to."""
    d = tmp_path / "repo"
    shutil.copytree(_repo_template, d)
    return d


# --- a slow case is named (#841, #942) ----------------------------------------
#
# A wall-clock total hides the case that pushed it, so the run names each
# case whose call ran past this many seconds, in its terminal summary, and
# fails nothing for it (`CONTRIBUTING.md` *Running the checks* says why).
# Work item 1791270165 set the value at 1.5 times the slowest call on the
# Windows leg, rounded up to 30 s.
SLOW_CASE_S = 90


def slow_lines(reports):
    """One line for each call in REPORTS that ran past `SLOW_CASE_S`, naming
    the case and its seconds, slowest first. A setup or a teardown is not
    read: fixture building is a module's cost, not a case's."""
    slow = [r for r in reports if r.when == "call" and r.duration > SLOW_CASE_S]
    slow.sort(key=lambda r: -r.duration)
    return [
        f"slow case: {r.nodeid} ran {r.duration:.1f} s, past SLOW_CASE_S of {SLOW_CASE_S} s"
        for r in slow
    ]


def pytest_terminal_summary(terminalreporter):
    """Write `slow_lines` over every report of the run. Under xdist the
    controller holds the workers' reports, so one summary names them all."""
    reports = [r for kind in terminalreporter.stats.values() for r in kind]
    reports = [r for r in reports if hasattr(r, "when") and hasattr(r, "duration")]
    for line in slow_lines(reports):
        terminalreporter.write_line(line)


# --- a module's file runs the censuses over its module (#942) ------------------


def census_case(target):
    """The case a module file ends with, `test_census = census_case(TARGET)`:
    every census in `tests/censuses.py` over TARGET, so the run a
    contributor makes of one module judges that module under every census."""

    def test_census():
        import censuses

        problems = censuses.judge(target)
        assert not problems, "\n".join(problems)

    test_census.__doc__ = f"Every census in tests/censuses.py over {target}."
    return test_census


# --- the marker a check line names --------------------------------------------


def pytest_configure(config):
    """Register `rule`, the marker a gate test carries for the `check:` line
    that names it (`skills/settle/scripts/rules.py#markers`), so pytest reads
    it without an unknown-mark warning."""
    config.addinivalue_line(
        "markers", "rule(name): the rule a `check:` line names by this marker"
    )


def rule_carriers(marker):
    """The qualified names of the tests that carry MARKER, as
    `skills/settle/scripts/rules.py#markers` reads them over this repository,
    so a case pinning a rule's check line reads its tests the one way."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(root, "skills", "settle", "scripts", "rules.py")
    spec = importlib.util.spec_from_file_location("agentic_rules_carriers", path)
    rules = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rules)
    return {name for _path, name, _doc in rules.markers(root).get(marker, [])}


# Every character `str.splitlines` ends a line at and GFM does not.
SPLITLINES_ONLY = [chr(c) for c in (0x0B, 0x0C, 0x1C, 0x1D, 0x1E, 0x85, 0x2028, 0x2029)]
# Two of them by name, built from the code point, for the readers' cases that
# put one mid-line: an escape typed into an editing tool can come back as the
# character itself.
LS = chr(0x2028)
FF = chr(0x0C)


def texts():
    """Every shape the copies could part on: each line end GFM has, each of
    the eight mid-line and at a line end, no trailing newline, and nothing."""
    out = ["", "a", "a\n", "a\n\n", "\n", "a\nb", "a\r\nb\r\n", "a\rb\r", "a\r\n\r\n"]
    for char in SPLITLINES_ONLY:
        out += [f"a{char}b\n", f"a{char}\nb", f"{char}", f"a\n{char}\n\nc{char}"]
    return out


# --- the whole collection, recorded (#874) ------------------------------------
#
# `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py#
# test_no_collected_id_carries_the_interpreters_path` reads every id the suite
# collected, and on a shard the items a case can see are only the shard's
# own: `pytest-split` replaces the list with the group.
COLLECTED_NODE_IDS = "agentic_collected_node_ids"


def pytest_collection_modifyitems(session, items):
    """Record every collected node id on the session, under
    `COLLECTED_NODE_IDS`, and change nothing.

    It must run before `pytest-split`'s hook, which is `trylast` and replaces
    `items[:]` with the shard's group, and it does: a hook with no ordering
    mark in a `conftest.py` is called before a `trylast` one. `-k` and
    `--deselect` trim the list after it as well, so the record is the whole
    collection on a shard as on ubuntu, and a case selected alone by `-k`
    still reads the suite. Under xdist each worker collects the whole suite
    and runs this hook itself.
    """
    setattr(session, COLLECTED_NODE_IDS, [item.nodeid for item in items])


def posix_id(value, sep=os.sep):
    """A parametrized path's id written with `/`, or None for a value that is
    not a string, which leaves pytest its own id.

    `os.path.join` writes `\\` on Windows, so a path written as it stands
    reads differently on each system. Pass it as `ids=` where a
    parametrization's values are paths, so a case has one id on every
    system; `repo_relative` writes a path with it for the same reason. `sep`
    is the platform's separator unless a case hands it Windows' to read this
    on POSIX.
    """
    if not isinstance(value, str):
        return None
    return value.replace(sep, "/")


def names_path(path, text):
    """Whether `text` names `path`, as written or as an `OSError` spells it.

    `str(OSError)` quotes the filename with `repr`, which doubles every
    backslash, so on Windows the path a refusal quotes from one is not the
    path as written. `chain_check.py` quotes one; the three loaders #590
    fixed write the path themselves."""
    return path in text or repr(path)[1:-1] in text


# --- helpers more than one test module uses (#942) ----------------------------
#
# A module imports the one it needs. A helper that reads a module the case loaded
# itself, such as the chain check, takes that module as
# its first argument, and the case's module binds it with `functools.partial`.

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*parts):
    """The text of the file at PARTS, joined under the repository root; an
    absolute path is read where it stands."""
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
        return handle.read()


def read_lossy(path):
    """The text of the file at PATH, each byte that is not UTF-8 read as the
    replacement character."""
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def flat(*parts):
    """`read`'s text as one line, so a pinned phrase survives re-wrapping."""
    return flattened(read(*parts))


def flattened(text):
    """TEXT as one line, each run of whitespace one space."""
    return " ".join(text.split())


# `lib/lines.py`, the one spelling of a markdown heading, which `section`
# places headings by.
_LINES = load_lib_module("lines.py", "agentic_lines_for_section")


def _place(text, heading):
    """The readable lines of TEXT and the index of the one line that is the
    heading HEADING, which both `section` and `opening` start from."""
    shown = _LINES.readable(text)
    found = _LINES.sections(shown, heading.strip())
    assert len(found) == 1, f"the text holds {len(found)} headings {heading!r}"
    return shown, found[0]


def section(text, heading):
    """The body of the one section of the markdown TEXT whose heading line is
    HEADING, written whole as the file spells it, such as `## Running the
    checks`: the lines after it, up to the next heading of its level or above,
    or to the end, joined with a newline.

    The headings are placed as a renderer shows them, by `lib/lines.py`'s
    `readable`, `headings` and `sections`, so a heading line inside a fenced
    block neither opens nor ends a section, and a longer heading that begins
    with the same words is another heading. The lines returned are the
    text's, a fence among them as written. The heading line is left out, so
    a phrase pinned in the body is never found in the heading. A text that
    holds HEADING nowhere, or more than once, fails the case naming it."""
    shown, start = _place(text, heading)
    level = _LINES.heading_level(heading)
    end = next(
        (
            i
            for i, line in _LINES.headings(shown)
            if i > start and _LINES.heading_level(line) <= level
        ),
        len(shown),
    )
    return "\n".join(_LINES.gfm_lines(text)[start + 1 : end])


def opening(text, heading):
    """The lines of the markdown TEXT after the one heading line HEADING,
    written whole as the file spells it, at any level, up to the next heading
    of any level or to the end, joined with a newline: what a section holds
    above its first subheading, or what a document holds under its title.

    It places headings as `section` does, so a heading line inside a fenced
    block neither opens nor ends it, and a longer heading that begins with
    the same words is another heading. The heading line is left out. A text
    that holds HEADING nowhere, or more than once, fails the case naming it."""
    shown, start = _place(text, heading)
    end = next((i for i, _ in _LINES.headings(shown) if i > start), len(shown))
    return "\n".join(_LINES.gfm_lines(text)[start + 1 : end])


def repo_relative(path):
    """PATH relative to the repository root, written with `/`."""
    return posix_id(os.path.relpath(path, ROOT))


def load_module(path, name):
    """The Python file at PATH, run as a module named NAME, the arguments in
    `load_lib_module`'s order."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load(relative, name):
    path = os.path.join(ROOT, *relative.split("/"))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def git_repo(where):
    where.mkdir(parents=True, exist_ok=True)
    for args in (
        ["init", "-q"],
        ["config", "user.email", "t@t.example"],
        ["config", "user.name", "t"],
    ):
        subprocess.run(
            ["git", "-C", str(where), *args], check=True, capture_output=True
        )
    (where / "f.txt").write_text("one\n", encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(where), "add", "-A"], check=True, capture_output=True
    )
    subprocess.run(
        ["git", "-C", str(where), "commit", "-qm", "base"],
        check=True,
        capture_output=True,
    )
    return where


# An earlier release's `config.md` text with its `Item | Value` table, which
# the table walker's two-cell cases in `tests/lib/test_tables.py` read;
# `{rows}` takes the rows.
TABLE = "# Repository config\n\n| Item | Value |\n|---|---|\n{rows}"


@pytest.fixture
def config():
    return load_lib_module("config.py", "agentic_config_for_tests")


# Earlier releases' `config.md` texts, which the table walker's two-cell
# cases in `tests/lib/test_tables.py` read. A row that parses comes first in
# the piped table, because the walker stops at the first line it refuses
# (#415, #871).
PIPED_TABLE = (
    "# Repository config\n\n"
    "| Item | Value |\n|---|---|\n"
    "| Record language | English |\n"
    "| Broad gate | bin/test -q \\| tee out.txt |\n"
    "| Mode | shared |\n"
    "| Commit and pull request language | English |\n"
)

# #429: a fenced example above the live table. Two cases build on these
# bytes: the writer's drives the write over them, and the unclosed-fence case
# uses them as a canary, so a refusal wide enough to swallow a file whose
# fence IS closed turns it red.
FENCED_ABOVE = (
    "# Repository config\n\n"
    "An example of the format, copied out of `templates/setup/config.md`:\n\n"
    "```markdown\n"
    "| Item | Value |\n"
    "|---|---|\n"
    "| Mode | local |\n"
    "| Broad gate | EXAMPLE |\n"
    "```\n\n"
    "| Item | Value |\n"
    "|---|---|\n"
    "| Mode | shared |\n"
    "| Broad gate | bin/test -q |\n"
)

# The same shape with nothing parsed above the fence: the live table's only
# line will not parse, and before the fence rule the example below supplied
# the rows.
FENCED_BELOW_A_TABLE_THAT_NEVER_BEGAN = (
    "| Item | Value |\n"
    "|---|---|\n"
    "| Broad gate | bin/test -q | tee out.txt |\n"
    "```markdown\n"
    "| Mode | local |\n"
    "| Broad gate | EXAMPLE |\n"
    "```\n"
)

# A fenced line that will not parse, standing ABOVE the first live row; the
# walker refuses the live row below the fence and never quotes the fenced one
# (#871).
FENCED_REFUSAL = (
    "| Item | Value |\n"
    "|---|---|\n"
    "```markdown\n"
    "| Broad gate | bin/test -q | tee out.txt |\n"
    "```\n"
    "| Mode | shared |\n"
)

# The walker's sentence for a live row written under a comment that sits
# inside the table: GFM ends the table at the comment, so the row below it is
# not one of the table's rows (#871).
UNDER_THE_COMMENT = "ends above `| Mode | shared |`, a row the walk never reaches"


def crlf(text):
    return text.replace("\n", "\r\n")


def shape_text(name):
    """`tests/block_shapes.py`'s shape NAME as one text, each line ended."""
    from block_shapes import SHAPES

    return "\n".join(SHAPES[name]) + "\n"


def opt_in_shared(repo):
    return mark_root(repo / "agentory")


def write_config(home, text):
    """TEXT written as `<home>/config.json`, HOME made where it is missing."""
    os.makedirs(str(home), exist_ok=True)
    with open(os.path.join(str(home), "config.json"), "w", encoding="utf-8") as f:
        f.write(text)


def write_unreadable(home, shape):
    """`<home>/config.json` in one of the two unreadable shapes that hold on
    macOS, Linux and Windows alike: a directory of that name, and bytes that
    do not decode as UTF-8. A permission bit is left out on purpose: Windows
    and a root user both read through it."""
    path = os.path.join(str(home), "config.json")
    if shape == "directory":
        os.mkdir(path)
    else:
        with open(path, "wb") as f:
            f.write(b'{\n  "Mode": "\xff\xfe shared"\n}\n')
    return path


def git(repo, *args, check=True):
    """git driven from Python in REPO; the completed process."""
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=check,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )


def git_out(repo, *args):
    """`git`'s standard output in REPO, stripped."""
    return git(repo, *args).stdout.strip()


def run_git(root, *args):
    """The runner a script of `skills/settle/scripts/` is handed: git's
    standard output as text, every pathspec literal, and a `RuntimeError`
    saying what git said where it fails, as `settle.py#git_out` does."""
    done = subprocess.run(
        ["git", "-C", str(root), "--literal-pathspecs", *args],
        capture_output=True,
        encoding="utf-8",
    )
    if done.returncode != 0:
        raise RuntimeError(f"`git {' '.join(args)}` exited: {done.stderr.strip()}")
    return done.stdout


# `lib/gitcmd.py#FLAGS`, which `as_called` reads.
_FLAGS = load_lib_module("gitcmd.py", "agentic_gitcmd_for_fixtures").FLAGS


def as_called(held):
    """HELD, the argv of a process run, without the options
    `lib/gitcmd.py#argv` put after its subcommand from `FLAGS`: the
    command's words as the script wrote them, which the runner's line
    names."""
    held = list(held)
    for at, word in enumerate(held):
        flags = list(_FLAGS.get(word, ()))
        if flags and held[at + 1 : at + 1 + len(flags)] == flags:
            return held[: at + 1] + held[at + 1 + len(flags) :]
    return held


def commit_everything(repo, message):
    """Every change in REPO committed under MESSAGE; the new HEAD."""
    git_out(repo, "add", "-A")
    git_out(repo, "commit", "-qm", message)
    return git_out(repo, "rev-parse", "HEAD")


def commit_everything_as_e(repo, message):
    """`commit_everything`, by the author `e <e@example.com>`."""
    git_out(repo, "add", "-A")
    identity = ["-c", "user.email=e@example.com", "-c", "user.name=e"]
    git_out(repo, *identity, "commit", "-qm", message)
    return git_out(repo, "rev-parse", "HEAD")


def linked_worktree(repo, tmp_path):
    """A worktree of REPO at TMP_PATH/linked, on `feature/x`."""
    other = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", str(other), "feature/x")
    assert os.path.isfile(other / ".git"), "a linked worktree carries a .git FILE"
    return other


def staged(repo):
    """The paths staged in REPO, one per line."""
    return git(repo, "diff", "--cached", "--name-only").stdout


def stage(repo, name, body="x\n"):
    (repo / name).write_text(body, encoding="utf-8")
    git(repo, "add", name)


def write(root, rel, text):
    """TEXT written at REL under ROOT, its directories made."""
    path = pathlib.Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def staged_repo(path, declared=False, review="straight to the PR"):
    """An opted-in repository with one commit and a staged change.

    `declared` writes a routing declaration answering `review`, `straight to
    the PR` unless told otherwise."""
    path.mkdir(parents=True)
    run = lambda *a: subprocess.run(
        ["git", "-C", str(path), *a], check=True, capture_output=True
    )
    run("init", "-q")
    (path / "f").write_text("1\n", encoding="utf-8")
    run("add", "f")
    run("-c", "user.email=e@example.com", "-c", "user.name=e", "commit", "-qm", "b")
    (path / "f").write_text("2\n", encoding="utf-8")
    run("add", "f")
    mark_root(path / "agentory")
    if declared:
        declare_routing(path, review=review)
    return path


def imported_roots(path):
    """The top-level names the module at PATH imports, `.` for a relative
    import."""
    with open(path, encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            roots.add((node.module or "").split(".")[0] if not node.level else ".")
    return roots


def config_json(*pairs):
    """An `agentory/config.json` holding one member per `(key, value)` in PAIRS,
    in order, written as `agentic mode` writes one; a key given twice is
    written twice, which a dict could not hold."""
    members = ",\n".join(
        f"  {json.dumps(key, ensure_ascii=False)}: "
        f"{json.dumps(value, ensure_ascii=False)}"
        for key, value in pairs
    )
    return "{\n" + members + ("\n" if pairs else "") + "}\n"


# A full commit id for a migration config's `Baseline commit` key.
BASELINE = "0123456789abcdef0123456789abcdef01234567"


def parity_file(sha):
    """`templates/setup/parity.json` with its `Baseline commit` placeholder
    replaced by SHA, written as a JSON string, or left standing where SHA is
    None."""
    text = pathlib.Path(ROOT, "templates", "setup", "parity.json").read_text(
        encoding="utf-8"
    )
    assert text.count('"<SHA>"') == 1
    return text if sha is None else text.replace('"<SHA>"', json.dumps(sha))


# --- a repository whose own `agentory/` is a package (#1059) ---------------------
#
# The cases of a repository whose own `agentory/` is a package, whose root is
# then the local one (#1651), share this world.

ITEM = "1794200000-a-work-item"
REMOTE = "git@example.com:org/thing.git"
# The project's own package, which no command of the plugin may write into.
PACKAGE = {
    "agentory/__init__.py": "VERSION = 1\n",
    "agentory/README.md": "# agentory\n\nThis package's own notes.\n",
}
ROOT_RECORDS = {
    "follow-up.md": "# follow-up\n",
    f"threads/{ITEM}/routing.md": "# routing\n",
}


def records_at(home):
    """HOME made a root holding ROOT_RECORDS."""
    mark_root(home)
    for rel, text in ROOT_RECORDS.items():
        write(home, rel, text)
    return home


@pytest.fixture
def package(tmp_path):
    """A repository on `main` whose committed `agentory/` is the package, with
    REMOTE as `origin` and no root at either place."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "remote", "add", "origin", REMOTE)
    for rel, text in PACKAGE.items():
        write(repo, rel, text)
    commit_everything_as_e(repo, "the package")
    return repo


# --- the pact's world ---------------------------------------------------------
#
# `skills/verify/scripts/pact_check.py`'s cases in `tests/skills/test_pact_check.py`
# and the cases of `tests/lib/test_config.py` that run it over a signer's config
# share one world: the pact's repository, whose `agentory/config.json` lists the
# signer in its `Pact signers` key and whose `agentory/pact.md` carries one clause
# committed as v1 and then v2 on `main` and v3 on a side branch HEAD does not
# hold, and the signer beside it, which names the pact in its
# `agentory/config.json`.


@functools.cache
def pact_check_modules():
    """`(pact_check, its evidence reader)`, loaded once, so the world's
    `check` and the cases that patch the module reach one module."""
    pc = load_module(
        os.path.join(ROOT, "skills", "verify", "scripts", "pact_check.py"),
        "pact_check_under_test",
    )
    return pc, pc.sibling.load(pc.CHECKER)


PACT_URL = "git@example.com:org/orders-api.git"
SIGNER_URL = "https://example.com/org/orders-web"
MOBILE_URL = "https://example.com/org/orders-mobile"
CLAUSE_PATH = "## Order response shape / ### Fields"
PACT = "agentory/pact.md"
SPEC = "agentory/threads/1790000000-x/frame/design.md"
V1, V2, V3 = "id, total", "id, total, currency", "id, total, currency, tax"
# The pact a signer's `Pact` key names in the reader's cases, and what
# `lib/config.py#pact_declaration` answers for it.
URL = PACT_URL
ORDERS = [(URL, "example.com/org/orders-api")]
# The line of a frame `World.cite` writes its one anchor row on.
ANCHOR_LINE = 3


def pact(fields):
    """The pact's text, its one clause holding FIELDS."""
    return f"# Pact\n\n## Order response shape\n\n### Fields\n\n{fields}\n\n## Errors\n\nx\n"


def pact_config(*signers):
    """The pact's repository's `agentory/config.json`: `Mode`, then a `Pact
    signers` key listing SIGNERS separated by `;`."""
    return config_json(("Mode", "shared"), ("Pact signers", "; ".join(signers)))


def clause(fields):
    pc, checker = pact_check_modules()
    digest, why = pc.clause_hash(checker, pact(fields), CLAUSE_PATH)
    assert why is None
    return digest


def signer_config(*pairs):
    """A signer's `agentory/config.json`: `Mode` and then each of PAIRS."""
    return config_json(("Mode", "shared"), *pairs)


def anchor_table(*rows):
    """A signer frame's anchor table, one `| Pact | Clause | Hash |` row per
    ROW, each a tuple of the three cells as written."""
    return "| Pact | Clause | Hash |\n|---|---|---|\n" + "".join(
        f"| {pact_cell} | {clause_cell} | {hash_cell} |\n"
        for pact_cell, clause_cell, hash_cell in rows
    )


def init(d, url):
    d.mkdir(parents=True)
    git_out(d, "init", "-q", "-b", "main")
    git_out(d, "remote", "add", "origin", url)


# The name `_template` commits by, as `tests/skills/test_pact_check.py` imports it.
commit = commit_everything_as_e


@pytest.fixture(scope="module")
def _template(tmp_path_factory):
    """The pact's repository and the signer as siblings under `work/`, and
    an empty HOME, built once for the module."""
    base = tmp_path_factory.mktemp("pact-world")
    (base / "home").mkdir()
    api = base / "work" / "orders-api"
    init(api, PACT_URL)
    write(api, PACT, pact(V1))
    write(api, "agentory/config.json", pact_config(SIGNER_URL))
    mark_root(api / "agentory")
    commit(api, "pact v1")
    write(api, PACT, pact(V2))
    commit(api, "pact v2")
    git(api, "switch", "-qc", "side")
    write(api, PACT, pact(V3))
    commit(api, "pact v3")
    git(api, "switch", "-q", "main")
    web = base / "work" / "orders-web"
    init(web, SIGNER_URL)
    write(web, "agentory/config.json", signer_config(("Pact", PACT_URL)))
    mark_root(web / "agentory")
    commit(web, "signer")
    return base


class World:
    """A copy of the module's world under one case's directory."""

    def __init__(self, template, tmp_path):
        self.tmp = tmp_path
        shutil.copytree(template, tmp_path / "w", symlinks=True)
        base = tmp_path / "w"
        self.home = base / "home"
        self.api = base / "work" / "orders-api"
        self.web = base / "work" / "orders-web"

    def cite(self, digest, clause_path=CLAUSE_PATH, where=SPEC):
        """Write the signer's frame at WHERE holding one anchor row, naming
        the pact by its URL, on line `ANCHOR_LINE`."""
        write(self.web, where, anchor_table((PACT_URL, clause_path, digest)))

    def run(self, root=None):
        """(exit, the printed lines run together) for `check` at ROOT, the
        pact's repository by default."""
        pc, _checker = pact_check_modules()
        out = io.StringIO()
        code = pc.check(str(root or self.api), out=out, home_dir=str(self.home))
        return code, " ".join(out.getvalue().split())

    def sign(self, *signers):
        """Write the pact's repository's config listing SIGNERS."""
        write(self.api, "agentory/config.json", pact_config(*signers))

    def map(self, *entries):
        """Write the machine-local map, one member per `(remote, path)`."""
        write(
            self.home,
            ".claude/agentic/pact-paths.json",
            config_json(*((remote, str(path)) for remote, path in entries)),
        )


@pytest.fixture
def world(_template, tmp_path):
    return World(_template, tmp_path)


def chain_check_run(chain, root, capsys, *extra):
    """CHAIN, the loaded chain check, run on ROOT against `main`; its exit
    code and what it printed."""
    code = chain.main(["--baseline", "main", "--root", str(root), *extra])
    return code, capsys.readouterr().out


# --- a routing declaration as text ----------------------------------------------


def two_axis_text(branch="feature/x"):
    """A declaration in the shape every one written before the third axis had."""
    return (
        "| Axis | Answer |\n|---|---|\n"
        "| Review | through the review chain |\n"
        "| Destination | open the pull request |\n"
        f"| Branch | {branch} |\n"
    )


def with_row(label, answer):
    """`two_axis_text()` with one more row in front of `Branch`."""
    return two_axis_text().replace("| Branch |", f"| {label} | {answer} |\n| Branch |")


def declare_automation(home, answer, branch, item="1780000000-a-work-item"):
    """A `routing.md` under HOME, a records root marked here, for ITEM on
    BRANCH, whose `Automation` row reads ANSWER, or that holds no
    `Automation` row where ANSWER is None; its path.
    `tests/lib/test_routing.py` and `tests/hooks/test_ask_under_automation.py`
    write the declarations their checked-out work items read with it."""
    d = mark_root(home) / "threads" / item
    d.mkdir(parents=True, exist_ok=True)
    text = two_axis_text(branch)
    if answer is not None:
        text = text.replace("| Branch |", f"| Automation | {answer} |\n| Branch |")
    (d / "routing.md").write_text(text, encoding="utf-8")
    return d / "routing.md"


# --- an `iadd` block, as `lib/fields.py` reads one ---------------------------


def iadd_block(*lines, opener="`" * 3 + "iadd"):
    """An `iadd` block holding LINES, closed, with a newline after it.
    `tests/lib/test_fields.py` and `tests/skills/test_chain_check.py`
    write records with it."""
    return "\n".join([opener, *lines, "`" * 3]) + "\n"


# --- the opt-in's two places, the old name and the throwaway marker -------------


def home(repo):
    mark_root(repo / "agentory")


def legacy(repo):
    (repo / ".specseal").mkdir(exist_ok=True)
    (repo / ".specseal" / "map.md").write_text("# map\n", encoding="utf-8")


def scratch(repo):
    (repo / ".git" / "agentic-scratch").write_text("", encoding="utf-8")


# --- a console the gates cannot encode to --------------------------------------

# Korean, which cp949 encodes and ASCII does not; it is in the payload on
# purpose, because the payload carries the user's own command text, which is
# where the non-ASCII in production actually is.
KOREAN = "한글"

# Consoles that cannot carry what the gates say. `ascii` is the sharpest and is
# not hypothetical: it is what a bare `LC_ALL=C` gives a POSIX runner.
HOSTILE = ["cp949", "ascii", "latin-1"]


_CONSOLE_REPO_TEMPLATE = None


def _console_repo_template():
    """A repo with one committed file, built once per process -- `opted_in_repo`
    is called once per case of the hostile-console cases, always onto this
    shape."""
    global _CONSOLE_REPO_TEMPLATE
    if _CONSOLE_REPO_TEMPLATE is None:
        d = pathlib.Path(tempfile.mkdtemp(prefix="agentic-console-repo-template-"))
        d = d / "repo"
        d.mkdir(parents=True)
        git = lambda *a: subprocess.run(
            ["git", "-C", str(d), *a], check=True, capture_output=True
        )
        git("init", "-q")
        git("config", "user.email", "t@t.example")
        git("config", "user.name", "t")
        (d / "f.txt").write_text("one\n", encoding="utf-8")
        git("add", "-A")
        git("commit", "-qm", "base")
        atexit.register(shutil.rmtree, d, True)
        _CONSOLE_REPO_TEMPLATE = d
    return _CONSOLE_REPO_TEMPLATE


def opted_in_repo(where):
    """An opted-in repository, at a path holding non-ASCII."""
    shutil.copytree(_console_repo_template(), where)
    mark_root(where / "agentory")
    return where


@pytest.fixture
def korean_repo(tmp_path):
    return opted_in_repo(tmp_path / KOREAN / "repo")


# A spec's `## Rule changes` and the history `settle` reads, shared by
# `tests/skills/test_changed_sections.py`, `tests/skills/test_settle.py` and the
# cases the two old settle files keep.


def spec(changes):
    """A spec whose `## Rule changes` section holds CHANGES, with a section
    on either side so the reader has to find where it ends."""
    return (
        "# a work item\n\n## Scope\n\nIn.\n\n## Rule changes\n\n"
        f"{changes}\n\n## Open questions\n\nNone.\n"
    )


def line_of(text, needle):
    return text.split("\n").index(needle) + 1


DOC = """\
# A policy

## S

Before. old sentence. After.

### S child

Child text.

## T

x.

T's text.

## U

Last.
"""


def op(kind, section=None, old=None, new=None, file="docs/a.md"):
    lines = [f"- {kind}", f"  file: {file}"]
    for name, value in (("section", section), ("from", old), ("to", new)):
        if value is not None:
            lines.append(f"  {name}: {value}")
    return "\n".join(lines)


@pytest.fixture
def tree(tmp_path):
    """Four work items: three released, one that arrives after the commit.

    `delta` is this branch's own unreleased work.
    """
    repo = tmp_path / "repo"
    (repo / "docs").mkdir(parents=True)
    (repo / "docs" / "one-root.md").write_text("# a policy\n\nA rule.\n", "utf-8")
    mark_root(repo / "agentory")
    for name in ("1700000001-alpha", "1700000002-beta", "1700000003-gamma"):
        item = repo / "agentory" / "threads" / name
        (item / "frame").mkdir(parents=True)
        (item / "frame" / "design.md").write_text(
            f"# {name}\n\nWhat it decided.\n", "utf-8"
        )
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "x@example.com")
    git(repo, "config", "user.name", "x")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "released")
    later = repo / "agentory" / "threads" / "1700000004-delta"
    (later / "frame").mkdir(parents=True)
    (later / "frame" / "design.md").write_text(
        "# delta\n\nIn flight.\n", encoding="utf-8"
    )
    return repo
