"""`skills/verify/scripts/mutation_check.py`, one class per function.

Begun by #942's phase 5 with the batch mode, `--replace OLD NEW` given once
per mutant: the baseline runs once, then each mutant once against the file as
it was, restored after each. Every batch case runs a stand-in for the cases, a
script under the case's own directory that logs what it saw of the target.

Phase 6 placed here the single-pair cases of
`tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`,
#641's and #577's: one mutation of one unit, with the loop's housekeeping
derived from the file it mutated. The command derives the cache from the
file, for every interpreter tag; runs the cases with
`PYTHONDONTWRITEBYTECODE=1` under a bound; restores from bytes it held and
compares the hash; and prints one verdict whose exit code says which of three
things happened. Every fixture of those cases lives under `tmp_path`, and
every process a case starts is reaped or proven dead before the case returns.
The old file keeps the cases that read the builder's rule in
`skills/implement/SKILL.md` and the verify skill.
"""

import __future__

import hashlib
import importlib.util
import json
import os
import pathlib
import platform
import py_compile
import re
import shlex
import subprocess
import sys
import textwrap
import time
import warnings

import conftest
import pytest
from conftest import census_case, load_module

TARGET = "skills/verify/scripts/mutation_check.py"

ROOT = pathlib.Path(conftest.ROOT)
mc = load_module(ROOT / TARGET, "mutation_check_under_test")
WRAPPER = os.path.join(ROOT, "bin", "agentic")

# The stand-in for a test command. It logs the target's text and whether any
# cached bytecode of the target existed when it ran, then writes that
# bytecode itself, as a command building its own environment would. It fails
# where the target holds one of the red markers, and hangs where it holds the
# hang marker.
STAND_IN = """\
import glob, os, py_compile, sys, time
target, log, red, hang = sys.argv[1:5]
with open(target, encoding="utf-8") as f:
    text = f.read()
cache = os.path.join(os.path.dirname(target), "__pycache__")
stem = os.path.splitext(os.path.basename(target))[0]
cached = bool(glob.glob(os.path.join(cache, stem + ".*.pyc")))
with open(log, "a", encoding="utf-8") as f:
    f.write(repr((text, cached)) + "\\n")
py_compile.compile(target, doraise=True)
if hang and hang in text:
    time.sleep(30)
sys.exit(1 if any(m and m in text for m in red.split(",")) else 0)
"""

ORIGINAL = "A = 1\nB = 1\nC = 1\n"
PAIRS = [("A = 1", "A = 2"), ("B = 1", "B = 2"), ("C = 1", "C = 2")]


def world(tmp_path, red="A = 2,C = 2", hang=""):
    """The target, the log, and the command that runs the stand-in."""
    target = tmp_path / "target.py"
    target.write_text(ORIGINAL, encoding="utf-8")
    script = tmp_path / "stand_in.py"
    script.write_text(STAND_IN, encoding="utf-8")
    log = tmp_path / "seen.log"
    words = [sys.executable, script, target, log, red, hang]
    return target, log, [str(w) for w in words]


def seen(log):
    """One `(text, a cache existed)` per run the stand-in made."""
    if not log.exists():
        return []
    return [eval(line) for line in log.read_text(encoding="utf-8").splitlines()]


def mutant_of(old, new):
    return ORIGINAL.replace(old, new)


def bound_only(monkeypatch, under, hangs, ready):
    """Hand the bound to the one run a case needs timed out, and to no other.

    Replaces `under._wait` for the case. Each run that ends of itself is
    awaited on its end, so a slow interpreter start-up never reads as a run
    with no verdict. The run that `hangs()` names is awaited until `ready()`
    says it reached the state the case reads of it, or until it ends, and
    only then under the bound the module handed, through the module's own
    wait, so the bound is still the module's. Returns the list of bounds the
    module handed, one per run, for a case to hold that each run was handed
    the call's bound."""
    real = under._wait
    handed = []

    def wait(proc, timeout):
        handed.append(timeout)
        if not hangs():
            return real(proc, None)
        while proc.poll() is None and not ready():
            time.sleep(0.01)
        return real(proc, timeout)

    monkeypatch.setattr(under, "_wait", wait)
    return handed


class Test_batch_run:
    def test_accepts_each_pair_alone_after_one_baseline(self, tmp_path):
        target, log, command = world(tmp_path)
        # Bytecode an earlier run left behind, which the baseline must not meet.
        py_compile.compile(str(target), doraise=True)
        results = list(mc.batch_run(str(target), PAIRS, command, cwd=str(tmp_path)))
        assert [r[0] for r in results] == [mc.BASELINE, mc.RED, mc.SURVIVED, mc.RED]
        assert all(r[3] >= 0 for r in results), results
        runs = seen(log)
        assert [text for text, _ in runs] == [ORIGINAL] + [
            mutant_of(*pair) for pair in PAIRS
        ], "the baseline ran more than once, or a mutant carried another's change"
        assert not any(cached for _, cached in runs), (
            "a run met the bytecode the run before it wrote"
        )
        assert target.read_text(encoding="utf-8") == ORIGINAL
        assert not list((tmp_path / "__pycache__").glob("target.*.pyc"))

    def test_accepts_a_run_with_no_verdict_and_goes_on_to_the_next_pair(
        self, tmp_path, monkeypatch
    ):
        target, log, command = world(tmp_path, hang="B = 2")
        handed = bound_only(
            monkeypatch,
            mc,
            hangs=lambda: "B = 2" in target.read_text(encoding="utf-8"),
            ready=lambda: log.exists() and "B = 2" in log.read_text(encoding="utf-8"),
        )
        results = list(
            mc.batch_run(str(target), PAIRS, command, cwd=str(tmp_path), timeout=2)
        )
        assert [r[0] for r in results] == [mc.BASELINE, mc.RED, mc.TIMED_OUT, mc.RED]
        assert handed == [2] * 4, "a run was not handed the call's bound"
        assert seen(log)[-1][0] == mutant_of(*PAIRS[2])
        assert target.read_text(encoding="utf-8") == ORIGINAL

    @pytest.mark.parametrize(
        ("pairs", "number"),
        [
            ([("A = 1", "A = 2"), ("D = 1", "D = 2")], 2),
            ([("= 1", "= 2"), ("A = 1", "A = 2")], 1),
            ([("A = 1", "A = 2"), ("B = 1", "B = 1")], 2),
            ([("A = 1", "A = 2"), ("B = 1", "B = ")], 2),
        ],
        ids=[
            "lands-nowhere",
            "lands-three-times",
            "changes-nothing",
            "does-not-compile",
        ],
    )
    def test_refuses_every_pair_when_one_cannot_land_once(
        self, tmp_path, pairs, number
    ):
        target, log, command = world(tmp_path)
        with pytest.raises(mc.Refused, match=rf"^pair {number}: "):
            list(mc.batch_run(str(target), pairs, command, cwd=str(tmp_path)))
        assert seen(log) == [], "the cases ran before the refusal"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    def test_refuses_to_write_any_mutant_when_the_baseline_fails(self, tmp_path):
        target, log, command = world(tmp_path, red="A = 1")
        results = list(mc.batch_run(str(target), PAIRS, command, cwd=str(tmp_path)))
        assert [r[0] for r in results] == [mc.NO_BASELINE]
        assert "(exit 1)" in results[0][1]
        assert [text for text, _ in seen(log)] == [ORIGINAL]
        assert target.read_text(encoding="utf-8") == ORIGINAL


def replaces(pairs):
    """`--replace OLD NEW` once per pair."""
    return [word for old, new in pairs for word in ("--replace", old, new)]


def main_of(tmp_path, capsys, monkeypatch, pairs, **kind):
    """`mc.main` over the stand-in. The last of the five it returns is the list
    of bounds the module handed its runs, one per run."""
    target, log, command = world(tmp_path, **kind)
    hang = kind.get("hang")
    handed = bound_only(
        monkeypatch,
        mc,
        hangs=lambda: bool(hang) and hang in target.read_text(encoding="utf-8"),
        ready=lambda: log.exists() and hang in log.read_text(encoding="utf-8"),
    )
    argv = [str(target), *replaces(pairs), "--tests", shlex.join(command)]
    argv += ["--cwd", str(tmp_path), "--timeout", "2"]
    code = mc.main(argv)
    return code, capsys.readouterr().out, log, target, handed


SECONDS = r" \(\d+\.\ds\)$"


# --- the single-pair cases' helpers -------------------------------------------


def module():
    """The command, loaded afresh from its path, for a case that patches it."""
    return load_module(ROOT / TARGET, "agentic_mutation_check")


def run(argv, capsys, under=None):
    """`main(argv)` in-process: the exit code and everything it printed. A case
    that replaces the module's wait hands the module it replaced it on."""
    code = (under or module()).main([str(a) for a in argv])
    out = capsys.readouterr()
    return code, out.out + out.err


def probe(tmp_path, body, name="probe.py"):
    """A stand-in for the cases: a script that reports what it SAW."""
    path = tmp_path / name
    path.write_text(textwrap.dedent(body), encoding="utf-8")
    return path


def cases_command(*argv):
    return shlex.join([sys.executable, *[str(a) for a in argv]])


def snapshot(directory):
    """Every file under `directory`, with its bytes."""
    found = {}
    for here, _dirs, files in os.walk(directory):
        for name in files:
            path = os.path.join(here, name)
            with open(path, "rb") as f:
                found[os.path.relpath(path, directory)] = f.read()
    return found


PASSES = "import sys\nsys.exit(0)\n"
FAILS = "import sys\nsys.exit(1)\n"

# Fails only while the file it is handed carries the text it is handed, so
# the run against the file as it is passes and the run against the mutant is
# red -- the one shape a red means anything in (round 1, 🔴 1).
FAILS_ON_THE_MUTANT = """\
import sys
with open(sys.argv[1], encoding="utf-8") as f:
    sys.exit(1 if sys.argv[2] in f.read() else 0)
"""


def red_on(tmp_path, target, marker, name="red_on.py"):
    """The cases command that is red only against the mutant holding `marker`."""
    return cases_command(probe(tmp_path, FAILS_ON_THE_MUTANT, name), target, marker)


# Logs that it ran, then compiles and runs the module it is handed, the way
# cases that load a script by path do: a module that does not compile fails
# them whatever its units do (#898).
LOADS = """\
import sys
with open(sys.argv[2], "a", encoding="utf-8") as f:
    f.write("ran\\n")
with open(sys.argv[1], "rb") as f:
    exec(compile(f.read(), sys.argv[1], "exec"))
"""

# A line that compiles in a file with no future import under 3.12 and 3.13,
# and is refused once `from __future__ import annotations` is on.
ANNOTATED = "OTHER: (y := 1) = 2"


def _annotations_flag_refuses_more():
    """Whether this interpreter refuses `ANNOTATED` only under the flag, which
    is where `dont_inherit=True` changes what the command refuses."""

    def compiles(flags):
        try:
            compile(ANNOTATED + "\n", "t.py", "exec", flags, dont_inherit=True)
        except SyntaxError:
            return False
        return True

    return compiles(0) and not compiles(__future__.annotations.compiler_flag)


ANNOTATIONS_FLAG_REFUSES_MORE = _annotations_flag_refuses_more()


# Reports the bytes of the file it is handed, so a case can see what the
# cases saw at the moment they ran.
SEES_FILE = """\
import sys
with open(sys.argv[1], encoding="utf-8") as f:
    seen = f.read()
with open(sys.argv[2], "w", encoding="utf-8") as f:
    f.write(seen)
"""


def plant_import_cache(path):
    """A cache entry for `path`, the timestamp-checked kind an import writes.

    Written by `py_compile` rather than by importing, because an import
    honours `PYTHONDONTWRITEBYTECODE` -- and this module is itself run under
    `agentic mutate`, which sets it, whenever a unit of the command is
    mutated. Planted by import, the cache is never written there and the case
    goes red on its own precondition whatever the mutation was: measured
    while mutating this module's script, 2026-10-01."""
    py_compile.compile(
        str(path), cfile=importlib.util.cache_from_source(str(path)), doraise=True
    )
    cached = list((path.parent / "__pycache__").glob(f"{path.stem}.*.pyc"))
    assert cached, "this case needs a real .pyc to remove; the interpreter wrote none"
    return cached


# Reports what it SAW rather than passing or failing: whether any cached
# bytecode for the module existed at the moment the cases ran, and whether the
# run was told to write none.
SEES_CACHE = """\
import glob, os, sys
module, log = sys.argv[1], sys.argv[2]
stem = os.path.splitext(os.path.basename(module))[0]
cache = os.path.join(os.path.dirname(module), "__pycache__")
found = sorted(os.path.basename(p) for p in glob.glob(os.path.join(cache, stem + ".*.pyc")))
with open(log, "a", encoding="utf-8") as f:
    f.write(repr((found, os.environ.get("PYTHONDONTWRITEBYTECODE"))) + "\\n")
"""


def seen_runs(log):
    """One `(caches found, the variable)` per run the command made."""
    return [eval(line) for line in log.read_text(encoding="utf-8").splitlines()]


# Imports the mutated module with bytecode writing switched back ON, the way
# a `--tests` command that builds its own environment would.
WRITES_CACHE = """\
import importlib.util, sys
sys.dont_write_bytecode = False
spec = importlib.util.spec_from_file_location("mutant", sys.argv[1])
spec.loader.exec_module(importlib.util.module_from_spec(spec))
"""


# Logs whether the planted file exists when the cases run, then leaves it there
# again, the way a command that builds its own environment would write it. So
# every run asks of the removal before it, and the caller asks of the last.
SEES_THE_MIRROR = """\
import os, sys
planted, log = sys.argv[1], sys.argv[2]
with open(log, "a", encoding="utf-8") as f:
    f.write(("cache" if os.path.exists(planted) else "clean") + "\\n")
os.makedirs(os.path.dirname(planted), exist_ok=True)
with open(planted, "wb") as f:
    f.write(b"stale")
"""


# Passes while the module it loads still says 15.
ASSERTS_FIFTEEN = """\
import importlib.util, sys
spec = importlib.util.spec_from_file_location("under_test", sys.argv[1])
loaded = importlib.util.module_from_spec(spec)
spec.loader.exec_module(loaded)
sys.exit(0 if loaded.VALUE == 15 else 1)
"""


REWRITES = """\
import sys
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("something the cases wrote\\n")
"""


# Writes the file it is handed, then logs that it did, then ends the way its
# third argument names: `fail` exits 1, `hang` outlasts any bound a case
# gives, and anything else exits 0. A run that ended before the write leaves
# no log line, so a case can tell a restore it reached from one it never did.
WRITES_THEN_ENDS = """\
import sys, time
target, log, end = sys.argv[1:4]
with open(target, "w", encoding="utf-8") as f:
    f.write("VALUE = 99\\n")
with open(log, "a", encoding="utf-8") as f:
    f.write("wrote\\n")
if end == "fail":
    sys.exit(1)
if end == "hang":
    time.sleep(30)
"""

# How a run ends at the bound or at Ctrl-C is held on POSIX alone, by the
# cases that assert the process group ended. The restore after it has no
# platform branch.
POSIX_ENDING = pytest.mark.skipif(
    os.name == "nt", reason="how the bound and Ctrl-C end a run is held on POSIX"
)


# Makes the file it is handed read-only once it holds the mutant, so the
# restore's own write raises rather than its hash differing.
LOCKS_THE_MUTANT = """\
import os, stat, sys
with open(sys.argv[1], encoding="utf-8") as f:
    mutant = sys.argv[2] in f.read()
if mutant:
    os.chmod(sys.argv[1], stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
sys.exit(1 if mutant else 0)
"""


# Starts a child that keeps the cases' output open, then exits at once:
# red against the mutant, green against the file as it is.
LEAVES_A_CHILD_ON_THE_OUTPUT = """\
import subprocess, sys
with open(sys.argv[1], encoding="utf-8") as f:
    mutant = sys.argv[2] in f.read()
if mutant:
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    with open(sys.argv[3], "w", encoding="utf-8") as f:
        f.write(str(child.pid))
sys.exit(1 if mutant else 0)
"""


# Prints bytes that are not UTF-8, then fails only on the mutant.
PRINTS_NOT_UTF8 = """\
import sys
sys.stdout.buffer.write(b"\\xff\\xfe\\n")
sys.stdout.flush()
with open(sys.argv[1], encoding="utf-8") as f:
    sys.exit(1 if sys.argv[2] in f.read() else 0)
"""


# A wrapper in `bin/test`'s position: against the mutant it starts the process
# that does the work as a child of its own and waits for it, and against the
# file as it is it passes at once, so the run the bound ends is the mutated
# one. The child's pid is written down first, so a case can ask afterwards
# whether it is still alive. Arguments: the file, the mutant's text, the pid
# file.
STARTS_A_CHILD = """\
import subprocess, sys
with open(sys.argv[1], encoding="utf-8") as f:
    if sys.argv[2] not in f.read():
        sys.exit(0)
child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
with open(sys.argv[3], "w", encoding="utf-8") as f:
    f.write(str(child.pid))
child.wait()
"""


def starts_a_child(tmp_path, target, pid_file, body=STARTS_A_CHILD):
    return cases_command(probe(tmp_path, body), target, "VALUE = 2", pid_file)


def alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def gone_within(pid, seconds):
    """Polled, because the orphan is reaped by the system, not by us."""
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if not alive(pid):
            return True
        time.sleep(0.05)
    return not alive(pid)


def end_if_alive(pid):
    """So a red case leaves nothing running either (C5)."""
    if pid is not None and alive(pid):
        try:
            os.kill(pid, 9)
        except ProcessLookupError:
            pass


def read_pid(path):
    try:
        return int(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


# A child that leaves the wrapper's process group and keeps the cases'
# output open, so no group kill reaches it.
STARTS_AN_ESCAPED_CHILD = STARTS_A_CHILD.replace(
    '"import time; time.sleep(30)"])',
    '"import time; time.sleep(30)"], start_new_session=True)',
)


# --- the copy of the run's original (#1863) ----------------------------------

COPY = ROOT / "skills" / "verify" / "scripts" / "mutation_copy.py"

# A repository's copies, and what a run of the command makes of the target. The
# cases read the copy from another process while a mutant's cases run, which
# Windows' lock on the copy's first byte refuses to every reader but the run.
POSIX_READ = pytest.mark.skipif(
    os.name == "nt", reason="msvcrt locks the copy's first byte against other readers"
)

# Logs the target and every copy standing under the git directory it is
# handed, each with its first line, its bytes after it and their sha256, then
# fails against the mutant.
RECORDS_THE_COPY = """\
import glob, hashlib, json, os, sys
target, log, git_dir = sys.argv[1:4]
rows = []
for name in sorted(glob.glob(os.path.join(git_dir, "agentic-mutate", "*.copy"))):
    with open(name, "rb") as f:
        first, _, rest = f.read().partition(b"\\n")
    rows.append([name, json.loads(first), hashlib.sha256(rest).hexdigest(), rest.decode()])
with open(target, encoding="utf-8") as f:
    text = f.read()
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps([text, rows]) + "\\n")
sys.exit(1 if "= 2" in text else 0)
"""

# Writes its pid and a marker, then waits where the target holds what `when`
# names: `mutant` for the mutated run, `baseline` for the run before it.
WAITS_IN = """\
import os, sys, time
target, marker, when = sys.argv[1:4]
with open(target, encoding="utf-8") as f:
    mutant = "= 2" in f.read()
if mutant == (when == "mutant"):
    with open(marker, "w", encoding="utf-8") as f:
        f.write(str(os.getpid()))
    time.sleep(30)
"""


def git_dir_of(repo):
    done = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--absolute-git-dir"],
        check=True,
        capture_output=True,
        encoding="utf-8",
    )
    return done.stdout.strip()


def copies_of(repo):
    directory = os.path.join(git_dir_of(repo), "agentic-mutate")
    if not os.path.isdir(directory):
        return []
    return sorted(os.path.join(directory, n) for n in os.listdir(directory))


def repo_with(tmp_path, text="VALUE = 1\n", name="target.py"):
    from conftest import git_repo

    repo = git_repo(tmp_path / "repo")
    target = repo / name
    # Bytes, not text: `write_text` writes each `\n` as `\r\n` on Windows, and the
    # cases compare the target with the bytes it held before the run.
    target.write_bytes(text.encode("utf-8"))
    return repo, target


def sha(data):
    return hashlib.sha256(data).hexdigest()


def wait_for(path, seconds=20):
    deadline = time.monotonic() + seconds
    while not path.exists() and time.monotonic() < deadline:
        time.sleep(0.05)
    return path.exists()


class Test_main:
    def test_accepts_a_batch_whose_every_mutant_is_red(
        self, tmp_path, capsys, monkeypatch
    ):
        pairs = [PAIRS[0], PAIRS[2]]
        code, out, log, target, handed = main_of(tmp_path, capsys, monkeypatch, pairs)
        lines = out.splitlines()
        assert code == 0, out
        assert re.match(
            r"baseline: the cases pass against the file as it is" + SECONDS, lines[0]
        ), out
        # The cases' exit code, which says a collection error (pytest's 2)
        # apart from a failing case; the command decides nothing from it.
        assert re.match(r"mutant 1: red \(exit 1, \d+\.\ds\)$", lines[1]), out
        assert re.match(r"mutant 2: red \(exit 1, \d+\.\ds\)$", lines[2]), out
        assert re.match(
            r"agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict"
            + SECONDS,
            lines[3],
        ), out
        assert len(lines) == 4, out
        assert len(seen(log)) == 3
        assert handed == [2.0] * 3, "a run was not handed the call's bound"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    @pytest.mark.parametrize(
        ("kind", "verdicts", "exit_code"),
        [
            ({}, ["red", "SURVIVED", "red"], 1),
            ({"hang": "C = 2"}, ["red", "SURVIVED", "timed out"], 1),
            ({"red": "A = 2,B = 2", "hang": "C = 2"}, ["red", "red", "timed out"], 2),
        ],
        ids=["a-survivor", "a-survivor-and-no-verdict", "no-verdict-alone"],
    )
    def test_refuses_a_batch_with_a_survivor_or_a_run_with_no_verdict(
        self, tmp_path, capsys, monkeypatch, kind, verdicts, exit_code
    ):
        code, out, log, target, handed = main_of(
            tmp_path, capsys, monkeypatch, PAIRS, **kind
        )
        printed = re.findall(r"^mutant (\d+): (red|SURVIVED|timed out)", out, re.M)
        assert printed == [(str(n), v) for n, v in enumerate(verdicts, 1)], out
        assert code == exit_code, out
        counts = [verdicts.count(v) for v in ("red", "SURVIVED", "timed out")]
        assert (
            "3 mutants, {} red, {} SURVIVED, {} with no verdict".format(*counts) in out
        ), out
        assert len(seen(log)) == 4, "the baseline or a mutant did not run once"
        assert handed == [2.0] * 4, "a run was not handed the call's bound"
        assert target.read_text(encoding="utf-8") == ORIGINAL
        # Only a red line carries the cases' exit code (#898).
        for line in re.findall(r"^mutant \d+: SURVIVED.*$", out, re.M):
            assert re.match(r"mutant \d+: SURVIVED" + SECONDS, line), out

    @pytest.mark.parametrize(
        "pairs", [[PAIRS[0]], [PAIRS[0], PAIRS[2]]], ids=["one-pair", "a-batch"]
    )
    def test_accepts_a_bound_of_zero_as_no_bound(self, tmp_path, capsys, pairs):
        """`--timeout 0` removes the bound, as its help says, for one pair and
        for a batch. Read as zero seconds, it would end every run before the
        cases could answer."""
        target, log, command = world(tmp_path)
        argv = [str(target), *replaces(pairs), "--tests", shlex.join(command)]
        code = mc.main([*argv, "--cwd", str(tmp_path), "--timeout", "0"])
        out = capsys.readouterr().out
        assert code == 0, out
        assert "timed out" not in out, out
        assert len(seen(log)) == len(pairs) + 1, out
        assert target.read_text(encoding="utf-8") == ORIGINAL

    def test_refuses_a_pair_that_cannot_land_and_runs_nothing(
        self, tmp_path, capsys, monkeypatch
    ):
        pairs = [PAIRS[0], ("D = 1", "D = 2")]
        code, out, log, target, handed = main_of(tmp_path, capsys, monkeypatch, pairs)
        assert code == 2, out
        assert out.startswith("refused: pair 2: OLD occurs 0 times"), out
        assert seen(log) == []
        assert handed == [], "a run was awaited before the refusal"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    def test_refuses_a_batch_whose_baseline_fails(self, tmp_path, capsys, monkeypatch):
        code, out, log, target, handed = main_of(
            tmp_path, capsys, monkeypatch, PAIRS, red="A = 1"
        )
        assert code == 2, out
        assert out.startswith("no baseline: the cases fail against the file"), out
        assert "mutant 1" not in out, out
        assert len(seen(log)) == 1
        assert handed == [2.0], "the baseline was not handed the call's bound"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    # --- S1 · the mutated file's bytecode is gone for every tag -------------

    def test_no_bytecode_for_the_mutated_file_exists_while_the_cases_run(
        self, tmp_path, capsys, monkeypatch
    ):
        """The mechanism, watched by what the subprocess can see.

        Two tags are planted, because two coexist beside one source on the
        machine this was built on: `python3` is 3.14 and `bin/test`'s virtualenv
        is 3.13. `importlib.util.cache_from_source` names the CALLING
        interpreter's file only, so a removal spelled that way leaves the other
        tag for the cases' interpreter to read. The foreign tag here is written by
        hand, since no second interpreter is guaranteed on a CI runner.

        Reproducing a stale read by timing is not attempted -- whether two writes
        land in one mtime second is the machine's, not the case's. S2 below makes
        the stale read deterministic instead.

        The variable is taken out of this process's environment first, so the
        flag the cases report is the one the command set and not one inherited
        from whatever ran this suite."""
        monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)
        target = tmp_path / "under_test.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        plant_import_cache(target)
        foreign = tmp_path / "__pycache__" / "under_test.cpython-399.pyc"
        foreign.write_bytes(b"not bytecode any interpreter here reads")
        log = tmp_path / "seen.txt"

        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                cases_command(probe(tmp_path, SEES_CACHE), target, log),
            ],
            capsys,
        )
        # Every run the command made: the baseline against the file as it is, and
        # the run against the mutant.
        for found, flag in seen_runs(log):
            assert found == [], (
                f"{found} -- cached bytecode for the mutated file existed while the "
                f"cases ran, so the interpreter can run a previous mutation instead of "
                f"this one. A tag left behind is the one `cache_from_source` does not name"
            )
            assert flag == "1", "the cases were not told to write no bytecode"
        assert not list((tmp_path / "__pycache__").glob("under_test.*.pyc"))
        assert code == 1, out

    def test_bytecode_the_baseline_wrote_is_gone_before_the_mutated_run(
        self, tmp_path, capsys
    ):
        """The baseline runs the cases against the original, and a command that
        builds its own environment writes the original's `.pyc` while it does. A
        same-length break written inside the same second matches that cache, so
        the mutated run would read the original. So the removal happens again
        between the write and the mutated run, and the mutated run sees none."""
        target = tmp_path / "under_test.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        log = tmp_path / "seen.txt"
        run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                # Look first, then write: so each line says what the run before
                # this one left behind.
                cases_command(probe(tmp_path, SEES_CACHE + WRITES_CACHE), target, log),
            ],
            capsys,
        )
        runs = seen_runs(log)
        assert len(runs) == 2, f"the command ran the cases {len(runs)} times, not twice"
        assert runs[1][0] == [], (
            f"{runs[1][0]} -- the baseline's bytecode for the original was still "
            f"there when the mutated run started"
        )

    def test_bytecode_the_cases_wrote_for_the_mutant_is_not_left_behind(
        self, tmp_path, capsys
    ):
        """The second removal, after the restore. The environment variable stops
        a run that honours it; a command that builds its own environment does
        not, and the mutant's `.pyc` it leaves is the same size as the next
        same-length mutation's source."""
        target = tmp_path / "under_test.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")

        run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                cases_command(probe(tmp_path, WRITES_CACHE), target),
            ],
            capsys,
        )
        left = list((tmp_path / "__pycache__").glob("under_test.*.pyc"))
        assert left == [], f"{left} -- the run left the mutant's bytecode behind"

    def test_a_relative_pycache_prefix_is_cleared_where_the_cases_run(
        self, tmp_path, capsys, monkeypatch
    ):
        """#703's S11, and this item's round 1 ⬜ 7. CPython joins
        `PYTHONPYCACHEPREFIX` as given, so a relative prefix names a mirror under
        the directory of the process that imports, which is the cases' `--cwd`.
        `clear_bytecode_cache` reads it against the `cwd` it is handed,
        and this command used to hand it none, so with a `--cwd` other than the
        shell's the stale `.pyc` stayed exactly where the cases read it.

        The planted path is `cache_from_source`'s own, with the prefix as a
        process in `other/` resolves it, so the case asks CPython where the file
        is rather than repeating the clear's join.

        Red how: with `mutation_run`'s three calls passing no `cwd`, every run
        saw the planted file and it outlived the run. Executed."""
        target = tmp_path / "under_test.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        other = tmp_path / "other"
        other.mkdir()
        prefix = "agentic-prefix-703"
        monkeypatch.setattr(sys, "pycache_prefix", os.path.join(str(other), prefix))
        planted = importlib.util.cache_from_source(str(target))
        # The prefix the clear reads is the environment's, as a session's would be.
        monkeypatch.setattr(sys, "pycache_prefix", None)
        monkeypatch.setenv("PYTHONPYCACHEPREFIX", prefix)
        os.makedirs(os.path.dirname(planted))
        with open(planted, "wb") as f:
            f.write(b"stale")
        log = tmp_path / "seen.txt"

        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                cases_command(probe(tmp_path, SEES_THE_MIRROR), planted, log),
                "--cwd",
                other,
            ],
            capsys,
        )
        seen = log.read_text(encoding="utf-8").split()
        assert seen == ["clean", "clean"], (
            f"{seen} -- a run read the module's bytecode from the prefix mirror its "
            f"cwd resolves to, so the mutated run can read a previous mutation"
        )
        assert not os.path.exists(planted), "the last run's cache outlived the run"
        assert code == 1, out

    # --- S2 · the same-length mutation reads red ----------------------------

    def test_a_same_length_mutation_reads_red_over_a_trusted_cache(
        self, tmp_path, capsys
    ):
        """#641's *what must not break*, and the crafter's loop in miniature:
        `WINDOW = 15` to `25` read green once, because the interpreter ran the
        cached original.

        The cache planted here is an unchecked-hash `.pyc`, which CPython trusts
        without consulting the source at all. That makes the stale read the
        timestamp cache produces only inside one mtime second happen on every
        run, so this case is red whenever the removal is missing rather than
        whenever the machine is fast."""
        target = tmp_path / "under_test.py"
        target.write_text("VALUE = 15\n", encoding="utf-8")
        py_compile.compile(
            str(target),
            cfile=importlib.util.cache_from_source(str(target)),
            invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH,
            doraise=True,
        )

        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 15",
                "VALUE = 25",
                "--tests",
                cases_command(probe(tmp_path, ASSERTS_FIFTEEN), target),
            ],
            capsys,
        )
        assert code == 0 and out.startswith("red"), (
            f"the cases ran the cached original rather than the mutation: {out}"
        )

    # --- S3 · a replacement lands exactly once, or nothing is written -------

    @pytest.mark.parametrize(
        ("source", "count"),
        [("VALUE = 1\n", 0), ("OLD = 1\nOLD = 2\n", 2)],
        ids=["absent", "twice"],
    )
    def test_a_replacement_that_cannot_land_once_is_refused_before_any_write(
        self, tmp_path, capsys, source, count
    ):
        """Contract rule 9: an edit must be able to fail. A pattern that misses writes
        nothing and exits zero when the shell does it, so the loop records a
        verdict for a mutation that never happened. One that lands twice breaks
        two units at once, and the verdict cannot say which one a case caught."""
        target = tmp_path / "target.py"
        target.write_text(source, encoding="utf-8")
        log = tmp_path / "ran.txt"
        before = snapshot(tmp_path)

        code, out = run(
            [
                target,
                "--replace",
                "OLD",
                "NEW",
                "--tests",
                cases_command(probe(tmp_path, SEES_FILE), target, log),
            ],
            capsys,
        )
        # The probe was written after the snapshot; take it out before comparing.
        after = snapshot(tmp_path)
        after.pop("probe.py")

        assert code == 2, out
        assert out.startswith("refused"), out
        assert f"{count} times" in out, f"the refusal does not name the count: {out}"
        assert after == before, "a refused replacement wrote something"
        assert not log.exists(), "a refused replacement still ran the cases"

    @pytest.mark.parametrize(
        ("new", "line"),
        [("OTHER = ", "line 2"), ("return 2", "line 2"), ("OTHER = \x00", None)],
        ids=["syntax-error", "compile-only-error", "null-byte"],
    )
    def test_a_python_mutant_that_does_not_compile_is_refused_before_any_write(
        self, tmp_path, capsys, new, line
    ):
        """#898: cases that load the module fail on a mutant that does not
        compile whatever the unit does, so their red is the syntax error's and
        not a case noticing the break. `return 2` at module level passes
        `ast.parse` and only the compiler refuses it. A null byte's error
        carries no line, and the sentence names none."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\nOTHER = 2\n", encoding="utf-8")
        log = tmp_path / "ran.txt"
        loads = probe(tmp_path, LOADS)
        before = snapshot(tmp_path)

        code, out = run(
            [
                target,
                "--replace",
                "OTHER = 2",
                new,
                "--tests",
                cases_command(loads, target, log),
            ],
            capsys,
        )
        assert code == 2, out
        # One pair names no place: `pair 1:` would speak of a list never given.
        assert out.startswith("refused: the mutant does not compile"), out
        if line:
            assert f"{line}:" in out, f"the refusal does not name the line: {out}"
        assert "line None" not in out, out
        assert snapshot(tmp_path) == before, "a refused mutant wrote something"
        assert not log.exists(), "the cases ran before the refusal"

    @pytest.mark.skipif(
        not ANNOTATIONS_FLAG_REFUSES_MORE,
        reason="this interpreter compiles a named expression in an annotation "
        "the same with and without `from __future__ import annotations`",
    )
    def test_a_mutant_is_compiled_without_the_scripts_own_future_flags(
        self, tmp_path, capsys
    ):
        """`dont_inherit=True`. The script's own `from __future__ import
        annotations` would otherwise reach the compile, and under 3.12 and
        3.13 that flag refuses a named expression in an annotation, which a
        target holding no such import compiles and its cases can run (round 2,
        finding 1)."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\nOTHER = 2\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                "OTHER = 2",
                ANNOTATED,
                "--tests",
                red_on(tmp_path, target, "(y := 1)"),
            ],
            capsys,
        )
        assert code == 0, out
        assert out.startswith("red: "), out

    @pytest.mark.parametrize(
        ("source", "pairs", "marker", "exits", "first_word", "uncompiled"),
        [
            (
                b"VALUE = 1\nprint(\n",
                [("VALUE = 1", "VALUE = 2")],
                "VALUE = 2",
                0,
                "red",
                True,
            ),
            (
                b"VALUE = 1\nprint(\n",
                [("VALUE = 1", "VALUE = 2")],
                "NOT IN THE FILE",
                1,
                "SURVIVED",
                True,
            ),
            (
                b"VALUE = 1\nprint(\n",
                [("VALUE = 1", "VALUE = 2"), ("VALUE = 1", "VALUE = 2 ")],
                "VALUE = 2",
                0,
                "baseline",
                True,
            ),
            (
                b"\xef\xbb\xbfVALUE = 1\n",
                [("VALUE = 1", "VALUE = 2")],
                "VALUE = 2",
                0,
                "red",
                False,
            ),
        ],
        ids=[
            "does-not-compile",
            "a-survivor-of-a-file-that-does-not-compile",
            "does-not-compile-in-a-batch",
            "byte-order-mark",
        ],
    )
    def test_a_python_file_is_compiled_as_it_is_before_its_mutants(
        self, tmp_path, capsys, source, pairs, marker, exits, first_word, uncompiled
    ):
        """A file that does not compile as it is under the running interpreter
        may still run under the cases' own, so its mutants are decided by the
        cases' exit code alone, and the first line says they were not
        compiled. A byte-order mark compiles from the bytes on disk, which is
        what the compile reads, so that file is compiled and says nothing."""
        target = tmp_path / "target.py"
        target.write_bytes(source)
        code, out = run(
            [
                target,
                *replaces(pairs),
                "--tests",
                red_on(tmp_path, target, marker),
            ],
            capsys,
        )
        first = out.splitlines()[0]
        assert code == exits, out
        assert first.startswith(f"{first_word}: "), out
        if uncompiled:
            assert "no mutant was compiled" in first, out
            assert f"Python {platform.python_version()}" in first, out
            assert "line 2:" in first, out
        else:
            assert "no mutant was compiled" not in out, out
        assert target.read_bytes() == source

    def test_a_run_that_measured_nothing_carries_no_clause(
        self, tmp_path, monkeypatch, capsys
    ):
        """The not-compiled clause rides a verdict, so a mutated run that
        timed out keeps its own first line."""
        mod = module()
        runs = iter(
            [
                (mod.SURVIVED, "the cases passed", ""),
                (mod.TIMED_OUT, "after 2s: no verdict", ""),
            ]
        )
        monkeypatch.setattr(mod, "run_cases", lambda *a, **k: next(runs))
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\nprint(\n", encoding="utf-8")
        code = mod.main(
            [str(target), "--replace", "VALUE = 1", "VALUE = 2", "--tests", "x"]
        )
        out = capsys.readouterr().out
        assert code == 2 and out.startswith("timed out after 2s"), out
        assert "no mutant was compiled" not in out, out

    def test_a_warning_raised_while_compiling_is_not_printed(self, tmp_path, capsys):
        """An invalid escape is a `SyntaxWarning` the compiler emits, and
        printed it would come before the verdict, which is the first line."""
        target = tmp_path / "target.py"
        target.write_text('VALUE = "\\d"\n', encoding="utf-8")
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            code, out = run(
                [
                    target,
                    "--replace",
                    "VALUE",
                    "OTHER",
                    "--tests",
                    red_on(tmp_path, target, "OTHER"),
                ],
                capsys,
            )
        assert code == 0 and out.startswith("red: "), out
        assert not [w for w in caught if issubclass(w.category, SyntaxWarning)], [
            str(w.message) for w in caught
        ]

    def test_a_replacement_that_lands_once_is_what_the_cases_see(
        self, tmp_path, capsys
    ):
        target = tmp_path / "target.py"
        target.write_text("VALUE = 15\n", encoding="utf-8")
        log = tmp_path / "seen.txt"

        run(
            [
                target,
                "--replace",
                "VALUE = 15",
                "VALUE = 25",
                "--tests",
                cases_command(probe(tmp_path, SEES_FILE), target, log),
            ],
            capsys,
        )
        assert log.read_text(encoding="utf-8") == "VALUE = 25\n"
        assert target.read_text(encoding="utf-8") == "VALUE = 15\n"

    @pytest.mark.parametrize(
        ("old", "new", "says"),
        [("", "x", "empty"), ("VALUE", "VALUE", "identical")],
        ids=["empty-old", "no-change"],
    )
    def test_a_replacement_that_mutates_nothing_is_refused(
        self, tmp_path, capsys, old, new, says
    ):
        """A mutation that changes no byte would read SURVIVED every time -- a
        verdict about the unmutated file, reported as a verdict about a unit."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                old,
                new,
                "--tests",
                cases_command(probe(tmp_path, PASSES)),
            ],
            capsys,
        )
        assert code == 2, out
        assert out.startswith("refused") and says in out, out

    def test_a_file_that_is_not_utf8_text_is_refused_untouched(self, tmp_path, capsys):
        """The replacement is literal text, so a file that does not decode has no
        text to find it in. Re-encoded leniently it would come back different
        from the bytes it was read as, and the restore would be the mutation."""
        target = tmp_path / "blob.bin"
        original = b"OLD \xff\xfe not text\n"
        target.write_bytes(original)
        code, out = run(
            [
                target,
                "--replace",
                "OLD",
                "NEW",
                "--tests",
                cases_command(probe(tmp_path, FAILS)),
            ],
            capsys,
        )
        assert code == 2, out
        assert out.startswith("refused") and "UTF-8" in out, out
        assert target.read_bytes() == original

    def test_a_tests_command_that_names_nothing_is_refused(self, tmp_path, capsys):
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        with pytest.raises(SystemExit) as raised:
            module().main([str(target), "--replace", "1", "2", "--tests", "  "])
        assert raised.value.code == 2
        assert "names no command" in capsys.readouterr().err
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    @pytest.mark.parametrize(
        ("line", "named"), [("true && false", "`&&`"), ("true\nfalse", "`\\n`")]
    )
    def test_refuses_a_tests_command_a_shell_would_read_as_two(
        self, line, named, tmp_path, capsys
    ):
        """S1 of #1677. `--tests` runs with no shell, so `a && b` ran `a` with
        `&&` and `b` as its arguments; where `a` ignored them, the cases that
        watch the unit never ran and each mutant read `SURVIVED`. The call is
        refused before anything is written or run, naming the operator and the
        `sh -c` form a person can pass on purpose."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code = module().main([str(target), "--replace", "1", "2", "--tests", line])
        assert code == 2
        out = capsys.readouterr().out
        # The verdict is the first line, as every run that measured nothing
        # prints it (`skills/verify/agentic-mutate.md`), and the refusal is
        # that one line: a newline it names is written `\\n`.
        assert out.startswith("refused: "), out
        assert out.count("\n") == 1, out
        # The operator the shell would have read, and the form that runs it.
        assert named in out, out
        assert "sh -c '" in out, out
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    # --- S4 · restored from the original, and the restore is proved -----------

    @pytest.mark.parametrize(
        "cases",
        [
            REWRITES,
            # Removes the mutant. The restore compares the file with the kept
            # bytes before it writes (round 2, 🟡 9), and a file that cannot be
            # read has to count as differing, or this one is never written back.
            "import os, sys\n"
            "with open(sys.argv[1], encoding='utf-8') as f:\n"
            "    mutant = sys.argv[2] in f.read()\n"
            "if mutant:\n"
            "    os.remove(sys.argv[1])\n",
        ],
        ids=["rewritten", "removed"],
    )
    def test_the_file_is_restored_from_the_bytes_held_before_the_write(
        self, tmp_path, capsys, cases
    ):
        """Not from `HEAD`: `git checkout -- <file>` takes every uncommitted fix in
        the file with it, which is the round's work `agents/crafter.md`'s
        Boundaries says was wiped once. The cases here rewrite the file, or remove
        it, so the restore has something to undo besides the mutation."""
        target = tmp_path / "target.py"
        original = b"VALUE = 15\r\n# a CRLF and a byte the codec must keep: \xc3\xa9\n"
        target.write_bytes(original)

        run(
            [
                target,
                "--replace",
                "VALUE = 15",
                "VALUE = 25",
                "--tests",
                cases_command(probe(tmp_path, cases), target, "VALUE = 25"),
            ],
            capsys,
        )
        assert target.read_bytes() == original

    def test_a_restore_that_did_not_land_stops_the_run_and_says_so(
        self, tmp_path, capsys, monkeypatch
    ):
        """Every verdict taken against a file still holding its mutation is a
        verdict about the mutant. The command says so instead of printing one."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 15\n", encoding="utf-8")
        mc = module()

        def refuses(path, original, original_sha):
            raise RuntimeError(f"{path} was not restored: deadbeef != {original_sha}")

        monkeypatch.setattr(mc, "restore", refuses)
        code = mc.main(
            [
                str(target),
                "--replace",
                "VALUE = 15",
                "VALUE = 25",
                "--tests",
                red_on(tmp_path, target, "VALUE = 25"),
            ]
        )
        out = capsys.readouterr()
        text = out.out + out.err
        assert code == 2, text
        assert "was not restored" in text, text
        # The verdict word itself, not only the phrase the fake's message carries:
        # this is the line that tells a person the file holds a mutant (round 1,
        # 🟡 5).
        assert text.startswith("not restored:"), (
            f"the line that says the file still holds a mutation lost its verdict word: {text}"
        )

    @pytest.mark.skipif(
        os.name != "nt" and os.geteuid() == 0, reason="root writes a read-only file"
    )
    def test_a_restore_whose_write_raises_is_not_restored_and_exits_two(
        self, tmp_path, capsys
    ):
        """Round 1, 🟡 2. A restore can fail by raising as well as by landing the
        wrong bytes: the cases made the file read-only, or removed its directory,
        or a second Ctrl-C arrived inside the write. Here the cases lock the
        mutant, so the restore's write raises with the mutant on disk."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        try:
            code, out = run(
                [
                    target,
                    "--replace",
                    "VALUE = 1",
                    "VALUE = 2",
                    "--tests",
                    cases_command(
                        probe(tmp_path, LOCKS_THE_MUTANT), target, "VALUE = 2"
                    ),
                ],
                capsys,
            )
        finally:
            os.chmod(target, 0o644)
        assert code == 2, out
        assert out.startswith("not restored:"), out
        assert "PermissionError" in out, f"the cause is not named: {out}"

    # --- S7 · the verdict and the exit code say which of three things happened

    def test_cases_that_fail_against_the_mutant_read_red_and_exit_zero(
        self, tmp_path, capsys
    ):
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                "1",
                "2",
                "--tests",
                cases_command(
                    probe(tmp_path, "print('the case output')\n" + FAILS_ON_THE_MUTANT),
                    target,
                    "VALUE = 2",
                ),
            ],
            capsys,
        )
        assert code == 0, out
        assert out.startswith("red"), out
        assert "the case output" in out, "the command's own output is not shown"
        first = out.splitlines()[0]
        assert re.search(r"\(\d+\.\ds\)$", first), (
            f"the verdict line no longer says how long the run took: {first}"
        )

    @pytest.mark.parametrize(
        ("exit_code", "why"),
        [
            (1, "a case already failing"),
            (5, "a -k that selects nothing"),
            (4, "a mistyped module"),
        ],
        ids=["failing", "nothing-selected", "usage-error"],
    )
    def test_cases_that_fail_without_the_mutation_measure_nothing(
        self, tmp_path, capsys, exit_code, why
    ):
        """Round 1, 🔴 1: a non-zero exit is red only when the cases passed
        against the file as it was. Otherwise a mistyped `-k` -- pytest's exit 5
        -- reads *a case watches this unit* for a file no case ran against, and
        the crafter hands over on it. So the cases run once against the file as it
        is, and a failure there is `no baseline`, exit 2, with the break never
        written."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        log = tmp_path / "seen.txt"
        body = (
            SEES_FILE.replace('"w", encoding', '"a", encoding')
            + f"sys.exit({exit_code})\n"
        )
        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                cases_command(probe(tmp_path, body), target, log),
            ],
            capsys,
        )
        assert code == 2, f"{why}: {out}"
        assert out.startswith("no baseline"), f"{why}: {out}"
        # The baseline's own exit, which is what tells a mistyped `-k` (5) from a
        # case already failing (1), and the sentence saying the break was never
        # written (round 2, ⬜ 12). Narrower than *nothing was written* since round
        # 3: the restore now covers the baseline, and puts back what its cases
        # changed.
        assert f"(exit {exit_code})" in out.splitlines()[0], f"{why}: {out}"
        assert "The break was never written" in out, f"{why}: {out}"
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"
        assert log.read_text(encoding="utf-8") == "VALUE = 1\n", (
            f"{why}: the cases saw a mutant after failing without one"
        )

    @pytest.mark.parametrize("kind", ["missing", "directory", "read-only"])
    def test_a_path_that_cannot_be_read_measures_nothing_and_exits_two(
        self, tmp_path, capsys, kind
    ):
        """Round 1, 🟡 3. Left to Python an uncaught exception exits 1, which is
        SURVIVED's code, so a mistyped path read as *nothing watches this unit*.

        Round 2, 🟡 9: a target read-only before the command starts never takes
        the break and still holds its original bytes, so `not restored` there
        would tell a person to restore a file nothing changed. It is a run that
        could not happen, and the file is left as it was."""
        if kind == "read-only" and os.name != "nt" and os.geteuid() == 0:
            pytest.skip("root writes a read-only file")
        names = {"missing": "no-such-file.py", "directory": "a-directory"}
        target = tmp_path / names.get(kind, "target.py")
        if kind == "directory":
            target.mkdir()
        if kind == "read-only":
            target.write_text("VALUE = 1\n", encoding="utf-8")
            os.chmod(target, 0o444)
        try:
            code, out = run(
                [
                    target,
                    "--replace",
                    "1",
                    "2",
                    "--tests",
                    cases_command(probe(tmp_path, PASSES)),
                ],
                capsys,
            )
        finally:
            if kind == "read-only":
                os.chmod(target, 0o644)
        assert code == 2, out
        assert out.startswith("could not run:"), out
        if kind == "read-only":
            assert "PermissionError" in out, f"the cause is not named: {out}"
            assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    @pytest.mark.skipif(os.name == "nt", reason="the process-group bound is POSIX's")
    def test_cases_that_exit_but_leave_a_child_on_the_output_read_red_at_once(
        self, tmp_path, capsys
    ):
        """Round 1, 🟡 4. A wait on the output pipe returns only when every
        holder has closed it, so a run that exited red at once read `timed out`
        after the whole bound -- 300 s per mutation at the default. The wait is on
        the process; and what the cases left behind is ended with them."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        pid_file = tmp_path / "child.pid"
        started = time.monotonic()
        try:
            code, out = run(
                [
                    target,
                    "--replace",
                    "VALUE = 1",
                    "VALUE = 2",
                    "--tests",
                    cases_command(
                        probe(tmp_path, LEAVES_A_CHILD_ON_THE_OUTPUT),
                        target,
                        "VALUE = 2",
                        pid_file,
                    ),
                    "--timeout",
                    "20",
                ],
                capsys,
            )
            elapsed = time.monotonic() - started
            pid = read_pid(pid_file)
            assert pid is not None, "the cases never started their child"
            assert gone_within(pid, 5), "the run left the child the cases started"
        finally:
            end_if_alive(read_pid(pid_file))
        assert code == 0 and out.startswith("red"), out
        assert elapsed < 10, f"a run that exited at once took {elapsed:.1f}s to read"

    def test_output_that_is_not_utf8_does_not_cost_the_verdict(self, tmp_path, capsys):
        """Round 1, 🟡 5: the cases' output is shown, not trusted to decode."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--tests",
                cases_command(probe(tmp_path, PRINTS_NOT_UTF8), target, "VALUE = 2"),
            ],
            capsys,
        )
        assert code == 0 and out.startswith("red"), out

    def test_cases_that_pass_against_the_mutant_read_survived_and_exit_one(
        self, tmp_path, capsys
    ):
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                "1",
                "2",
                "--tests",
                cases_command(probe(tmp_path, PASSES)),
            ],
            capsys,
        )
        assert code == 1, out
        assert out.startswith("SURVIVED"), out

    @pytest.mark.parametrize(
        "error",
        ["this platform's", "one that names no file"],
        ids=["native", "no-filename"],
    )
    def test_a_command_that_cannot_start_measures_nothing_and_exits_two(
        self, tmp_path, capsys, monkeypatch, error
    ):
        """Not SURVIVED: nothing ran, so nothing was watched or not watched.

        The line names the program that could not start. On Windows the
        `FileNotFoundError` `Popen` raises carries no filename, so its text alone
        says *the system cannot find the file specified* and not which file: PR
        #698's `windows-latest` leg failed here. The second parameter raises that
        error on any platform."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        missing = tmp_path / "no-such-runner"
        mc = module()
        if error == "one that names no file":

            def refuses(*_args, **_kwargs):
                raise FileNotFoundError(2, "The system cannot find the file specified")

            monkeypatch.setattr(mc.subprocess, "Popen", refuses)
        code = mc.main(
            [
                str(target),
                "--replace",
                "1",
                "2",
                "--tests",
                shlex.join([str(missing), "-q"]),
            ]
        )
        captured = capsys.readouterr()
        out = captured.out + captured.err
        assert code == 2, out
        assert out.startswith("could not start"), out
        assert str(missing) in out, f"the error is not named: {out}"
        # It failed in the baseline, so the break was never written, and the
        # verdict says which run it was -- in a sentence of its own, not as the
        # detail's last clause (round 3, ⬜ 16).
        assert (
            ". This was the run against the file as it is, before the mutation was written"
            in out
        ), out
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    def test_a_negative_bound_is_refused_rather_than_timing_every_run_out(
        self, tmp_path, capsys
    ):
        """A bound below zero ends every run before it starts, and a verdict
        nobody measured follows."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        with pytest.raises(SystemExit) as raised:
            module().main(
                [
                    str(target),
                    "--replace",
                    "1",
                    "2",
                    "--tests",
                    cases_command(probe(tmp_path, FAILS)),
                    "--timeout",
                    "-1",
                ]
            )
        assert raised.value.code == 2
        assert "non-negative" in capsys.readouterr().err
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    # --- S8 · a file that is not Python is mutated the same way -------------

    def test_a_markdown_file_is_mutated_and_restored_the_same_way(
        self, tmp_path, capsys
    ):
        """The crafter's unit is often a sentence: `agents/*.md` and `skills/*.md`
        are what a session reads and acts on, and contract rule 14 pins them by case."""
        target = tmp_path / "notes.md"
        text = "# Notes\n\nThe sentence a case pins. Another one stays.\n"
        target.write_text(text, encoding="utf-8")
        log = tmp_path / "seen.txt"

        code, out = run(
            [
                target,
                "--replace",
                "The sentence a case pins. ",
                "",
                "--tests",
                cases_command(probe(tmp_path, SEES_FILE), target, log),
            ],
            capsys,
        )
        assert log.read_text(encoding="utf-8") == "# Notes\n\nAnother one stays.\n"
        assert target.read_text(encoding="utf-8") == text
        assert code == 1 and out.startswith("SURVIVED"), out
        assert not (tmp_path / "__pycache__").exists()

    @pytest.mark.parametrize(
        "name",
        ["notes.md", "script", "target.PY"],
        ids=["markdown", "no-suffix", "upper-case"],
    )
    def test_a_file_whose_name_does_not_end_in_py_is_not_compiled(
        self, tmp_path, capsys, name
    ):
        """Only a `.py` target is compiled. A sentence or a workflow a case
        reads is not a program, and a mutant of it that would not compile as
        Python runs as it always did."""
        target = tmp_path / name
        target.write_text("VALUE = 1\n", encoding="utf-8")
        code, out = run(
            [
                target,
                "--replace",
                "VALUE = 1",
                "VALUE = (",
                "--tests",
                red_on(tmp_path, target, "VALUE = ("),
            ],
            capsys,
        )
        assert code == 0 and out.startswith("red: "), out
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    # --- S5 · a run that never returns ends at the bound, and so does its child

    @pytest.mark.skipif(os.name == "nt", reason="the process-group bound is POSIX's")
    @pytest.mark.parametrize(
        "hangs",
        ["the mutated run", "the baseline"],
        ids=["mutated", "baseline"],
    )
    def test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started(
        self, tmp_path, capsys, monkeypatch, hangs
    ):
        """#577: a mutated run hung for 32 minutes. #313 measured why a bound in
        the loop is not enough by itself: `subprocess.run`'s timeout ends the
        direct child, and `bin/test` puts pytest one process further down, so the
        suite outlives the verdict and runs on, unbounded and unreported.

        Not red, not SURVIVED: neither was measured.

        Round 2, 🟡 10: a hang that does not depend on the break -- the common
        kind -- now happens in the baseline, before anything is written, so that
        run's bound is the one most hangs meet and is held here too. Its fixture
        is the same wrapper with the gate turned round: it hangs against the file
        as it is."""
        body = STARTS_A_CHILD
        if hangs == "the baseline":
            body = STARTS_A_CHILD.replace(
                "if sys.argv[2] not in f.read():", "if sys.argv[2] in f.read():"
            )
            assert body != STARTS_A_CHILD, "the fixture did not change"
        target = tmp_path / "under_test.py"
        original = b"VALUE = 1\n"
        target.write_bytes(original)
        pid_file = tmp_path / "child.pid"
        under = module()
        handed = bound_only(
            monkeypatch,
            under,
            hangs=lambda: (
                ("VALUE = 2" in target.read_text(encoding="utf-8"))
                == (hangs == "the mutated run")
            ),
            ready=lambda: read_pid(pid_file) is not None,
        )
        started = time.monotonic()
        try:
            code, out = run(
                [
                    target,
                    "--replace",
                    "VALUE = 1",
                    "VALUE = 2",
                    "--tests",
                    starts_a_child(tmp_path, target, pid_file, body),
                    "--timeout",
                    "1",
                ],
                capsys,
                under,
            )
            elapsed = time.monotonic() - started
            pid = read_pid(pid_file)
            assert pid is not None, "the wrapper never started its child"
            assert gone_within(pid, 5), (
                "the bound ended the wrapper and left the process it started "
                "running -- a wrapper's pytest outliving the verdict, #313"
            )
        finally:
            end_if_alive(read_pid(pid_file))
        assert code == 2, out
        assert out.startswith("timed out after 1s"), out
        assert handed == [1.0] * (1 if hangs == "the baseline" else 2), (
            "a run was not handed the call's bound"
        )
        assert elapsed < 15, f"the bound of 1s took {elapsed:.1f}s to end {hangs}"
        assert target.read_bytes() == original
        assert not list(tmp_path.glob("__pycache__/under_test.*.pyc"))
        if hangs == "the baseline":
            assert (
                ". This was the run against the file as it is, before the mutation "
                "was written" in out
            ), out

    @pytest.mark.skipif(os.name == "nt", reason="the process-group bound is POSIX's")
    def test_a_process_outside_the_group_does_not_hold_the_verdict_back(
        self, tmp_path, capsys, monkeypatch
    ):
        """A process that started a session of its own is outside the group, so
        the kill does not reach it, and it holds the cases' output for as long as
        it runs. Nothing after the kill may wait on that output, or the hang is
        back one step later; the verdict names the escape as the bound's limit."""
        assert STARTS_AN_ESCAPED_CHILD != STARTS_A_CHILD, "the fixture did not change"
        mc = module()
        target = tmp_path / "under_test.py"
        target.write_bytes(b"VALUE = 1\n")
        pid_file = tmp_path / "child.pid"
        handed = bound_only(
            monkeypatch,
            mc,
            hangs=lambda: "VALUE = 2" in target.read_text(encoding="utf-8"),
            ready=lambda: read_pid(pid_file) is not None,
        )
        started = time.monotonic()
        try:
            code = mc.main(
                [
                    str(target),
                    "--replace",
                    "VALUE = 1",
                    "VALUE = 2",
                    "--tests",
                    starts_a_child(tmp_path, target, pid_file, STARTS_AN_ESCAPED_CHILD),
                    "--timeout",
                    "1",
                ]
            )
            elapsed = time.monotonic() - started
        finally:
            end_if_alive(read_pid(pid_file))
        out = capsys.readouterr().out
        assert elapsed < 15, (
            f"collecting the output waited {elapsed:.1f}s on the escaped child"
        )
        assert code == 2 and out.startswith("timed out after 1s"), out
        assert handed == [1.0] * 2, "a run was not handed the call's bound"
        # The verdict `agentic mutate` prints, which names the escape as the
        # bound's limit for the crafter reading it.
        assert "session of its own" in out, out
        assert target.read_bytes() == b"VALUE = 1\n"

    # --- Ctrl-C ends what the run started, then restores --------------------

    @pytest.mark.skipif(os.name == "nt", reason="the process-group bound is POSIX's")
    @pytest.mark.parametrize(
        "lands",
        ["the mutated run", "the baseline"],
        ids=["mutated", "baseline"],
    )
    def test_an_interrupt_ends_the_run_it_started_and_restores_the_file(
        self, tmp_path, capsys, monkeypatch, lands
    ):
        """The run is in a session of its own, so the terminal's Ctrl-C reaches
        this process and not the cases (#313 names that consequence). So the
        interrupt has to end the group here, or the suite runs on after the
        command has gone. Delivered as the `KeyboardInterrupt` Python raises for
        it, once the child is known to be running.

        Round 3, 🟡 15: the line then says the file holds the bytes it held
        before the command started, and that has to be true wherever the
        interrupt lands. The cases can write the file during the baseline, before
        any break exists, so the restore covers the baseline too."""
        target = tmp_path / "under_test.py"
        original = b"VALUE = 1\n"
        target.write_bytes(original)
        pid_file = tmp_path / "child.pid"
        mc = module()
        real_wait = mc._wait

        def interrupted(proc, timeout):
            if lands == "the baseline":
                # The cases finish what they write, then the Ctrl-C lands: the
                # first wait is the baseline's.
                proc.wait()
                raise KeyboardInterrupt
            # Against the file as it is the cases pass at once; the interrupt
            # lands in the mutated run, while the mutant is on disk.
            if "VALUE = 2" not in target.read_text(encoding="utf-8"):
                return real_wait(proc, timeout)
            deadline = time.monotonic() + 10
            while read_pid(pid_file) is None and time.monotonic() < deadline:
                time.sleep(0.05)
            raise KeyboardInterrupt

        cases = starts_a_child(tmp_path, target, pid_file)
        if lands == "the baseline":
            cases = cases_command(
                probe(
                    tmp_path,
                    "import sys\n"
                    "with open(sys.argv[1], 'w', encoding='utf-8') as f:\n"
                    "    f.write('VALUE = 99\\n')\n",
                    "rewrites.py",
                ),
                target,
            )
        monkeypatch.setattr(mc, "_wait", interrupted)
        try:
            code = mc.main(
                [
                    str(target),
                    "--replace",
                    "VALUE = 1",
                    "VALUE = 2",
                    "--tests",
                    cases,
                ]
            )
            out = capsys.readouterr().out
            if lands == "the mutated run":
                pid = read_pid(pid_file)
                assert pid is not None, "the wrapper never started its child"
                assert gone_within(pid, 5), (
                    "the interrupt left the process the run started"
                )
        finally:
            end_if_alive(read_pid(pid_file))
            monkeypatch.setattr(mc, "_wait", real_wait)
        assert code == 2, out
        assert out.startswith("interrupted"), out
        # What holds whether the interrupt landed in the baseline or after the
        # write, rather than a restore that may never have happened (round 2, ⬜ 12).
        assert "holds the bytes it held before the command started" in out, out
        assert target.read_bytes() == original

    # --- the restore after a baseline that measured nothing ------------------

    @pytest.mark.parametrize(
        ("pairs", "end", "verdict"),
        [
            pytest.param(1, "fail", "no baseline", id="one-pair-no-baseline"),
            pytest.param(
                1,
                "hang",
                "timed out after 1s",
                id="one-pair-timed-out",
                marks=POSIX_ENDING,
            ),
            pytest.param(2, "fail", "no baseline", id="batch-no-baseline"),
            pytest.param(
                2,
                "hang",
                "timed out after 1s",
                id="batch-timed-out",
                marks=POSIX_ENDING,
            ),
            pytest.param(
                2, "interrupt", "interrupted", id="batch-interrupt", marks=POSIX_ENDING
            ),
        ],
    )
    def test_what_the_cases_wrote_in_a_baseline_with_no_verdict_is_put_back(
        self, tmp_path, capsys, monkeypatch, pairs, end, verdict
    ):
        """#706. The restore's reach starts at the baseline, because the cases
        can write the file they test. A baseline that measured nothing ends the
        run before any break is written: the cases failed, the bound was
        reached, or Ctrl-C landed. On each of those exits, for one pair and for
        a batch, the file holds the bytes it held before the command started.
        The one-pair interrupt is held by
        `test_an_interrupt_ends_the_run_it_started_and_restores_the_file[baseline]`."""
        target = tmp_path / "under_test.py"
        original = b"VALUE = 1\nOTHER = 1\n"
        target.write_bytes(original)
        log = tmp_path / "wrote.log"
        mc = module()
        if end == "interrupt":

            def interrupted(proc, timeout):
                # The cases finish their write, then the Ctrl-C lands in the
                # baseline's wait, the first wait the run makes.
                proc.wait()
                raise KeyboardInterrupt

            monkeypatch.setattr(mc, "_wait", interrupted)
        handed = None
        if end == "hang":
            handed = bound_only(
                monkeypatch,
                mc,
                hangs=lambda: True,
                ready=lambda: log.exists() and "wrote" in log.read_text("utf-8"),
            )
        both = [("VALUE = 1", "VALUE = 2"), ("OTHER = 1", "OTHER = 2")]
        argv = [
            str(target),
            *replaces(both[:pairs]),
            "--tests",
            cases_command(probe(tmp_path, WRITES_THEN_ENDS), target, log, end),
        ]
        if end == "hang":
            argv += ["--timeout", "1"]
        code = mc.main(argv)
        out = capsys.readouterr().out
        assert log.exists() and log.read_text(encoding="utf-8") == "wrote\n", (
            f"the cases ended before they wrote the file, so no restore was "
            f"asked of the run: {out}"
        )
        assert code == 2, out
        assert out.startswith(verdict), out
        if handed is not None:
            assert handed == [1.0], "the baseline was not handed the call's bound"
        if pairs > 1:
            assert "mutant " not in out, out
        if end == "interrupt":
            assert "holds the bytes it held before the command started" in out, out
        assert target.read_bytes() == original, (
            f"after `{verdict}` the file holds what the cases wrote: "
            f"{target.read_bytes()!r}"
        )

    def mutate_argv(self, target, *rest, command):
        return [
            str(target),
            "--replace",
            "VALUE = 1",
            "VALUE = 2",
            *rest,
            "--tests",
            command,
        ]

    # --- S1 · the copy stands before the first mutant

    @POSIX_READ
    def test_the_copy_stands_locked_with_the_originals_bytes_through_every_run(
        self, tmp_path, capsys
    ):
        original = b"VALUE = 1\nOTHER = 1\n"
        repo, target = repo_with(tmp_path)
        target.write_bytes(original)
        log = tmp_path / "seen.log"
        argv = [
            str(target),
            "--replace",
            "VALUE = 1",
            "VALUE = 2",
            "--replace",
            "OTHER = 1",
            "OTHER = 2",
            "--tests",
            cases_command(
                probe(tmp_path, RECORDS_THE_COPY), target, log, git_dir_of(repo)
            ),
        ]
        module().main(argv)
        runs = [
            json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()
        ]
        assert len(runs) == 3, "the baseline and each mutant ran"
        real = os.path.realpath(target)
        mutants = [
            sha(b"VALUE = 2\nOTHER = 1\n"),
            sha(b"VALUE = 1\nOTHER = 2\n"),
        ]
        for _text, rows in runs:
            assert len(rows) == 1, f"the copy did not stand during a run: {rows}"
            path, meta, rest_sha, rest = rows[0]
            assert path.endswith(".copy")
            assert path.startswith(os.path.join(git_dir_of(repo), "agentic-mutate"))
            assert meta == {
                "format": 1,
                "target": real,
                "original": sha(original),
                "mutants": mutants,
            }
            assert rest.encode() == original and rest_sha == sha(original)
        assert copies_of(repo) == []

    # --- S2 · an ordinary end leaves no copy

    @pytest.mark.parametrize(
        ("kind", "verdict", "code"),
        [
            pytest.param("red", "red", 0, id="red"),
            pytest.param("survives", "SURVIVED", 1, id="survived"),
            pytest.param("fails", "no baseline", 2, id="no-baseline"),
            pytest.param("hangs", "timed out", 2, id="timed-out", marks=POSIX_ENDING),
            pytest.param("missing", "could not start", 2, id="could-not-start"),
        ],
    )
    def test_every_verdict_removes_the_copy_and_leaves_the_original(
        self, tmp_path, capsys, monkeypatch, kind, verdict, code
    ):
        original = b"VALUE = 1\n"
        repo, target = repo_with(tmp_path)
        body = {
            "red": FAILS_ON_THE_MUTANT,
            "survives": PASSES,
            "fails": FAILS,
            "hangs": (
                "import sys, time\n"
                "if 'VALUE = 2' in open(sys.argv[1]).read():\n"
                "    open(sys.argv[2], 'w').close()\n"
                "    time.sleep(30)\n"
            ),
            "missing": PASSES,
        }[kind]
        if kind == "missing":
            command = shlex.join([str(tmp_path / "no-such-program"), "x"])
        elif kind == "red":
            command = red_on(tmp_path, target, "VALUE = 2")
        else:
            command = cases_command(probe(tmp_path, body), target)
        extra, under, handed = [], None, None
        if kind == "hangs":
            reached = tmp_path / "reached"
            command = cases_command(probe(tmp_path, body), target, reached)
            extra = ["--timeout", "1"]
            under = module()
            handed = bound_only(
                monkeypatch,
                under,
                hangs=lambda: "VALUE = 2" in target.read_text(encoding="utf-8"),
                ready=reached.exists,
            )
        code_got, out = run(
            self.mutate_argv(target, *extra, command=command), capsys, under
        )
        assert code_got == code and out.startswith(verdict), out
        if handed is not None:
            assert handed == [1.0] * 2, "a run was not handed the call's bound"
        assert target.read_bytes() == original
        assert copies_of(repo) == [], f"a copy stands after `{verdict}`"

    @POSIX_READ
    def test_a_copy_the_run_wrote_wrong_ends_at_not_restored_with_the_copy_kept(
        self, tmp_path, capsys
    ):
        """The restore writes the copy's bytes and compares them with
        `original`, so a copy changed while the mutant's cases run is found by
        the first ordinary run, not by a start after a kill."""
        repo, target = repo_with(tmp_path)
        gd = git_dir_of(repo)
        body = (
            "import glob, os, sys\n"
            "if 'VALUE = 2' in open(sys.argv[1]).read():\n"
            "    name = glob.glob(os.path.join(sys.argv[2], 'agentic-mutate', '*.copy'))[0]\n"
            "    with open(name, 'ab') as f:\n"
            "        f.write(b'tampered')\n"
        )
        code, out = run(
            self.mutate_argv(
                target, command=cases_command(probe(tmp_path, body), target, gd)
            ),
            capsys,
        )
        assert code == 2 and out.startswith("not restored:"), out
        kept = copies_of(repo)
        assert len(kept) == 1 and kept[0] in out, (kept, out)

    # --- S3 · a refusal writes no copy

    @pytest.mark.parametrize(
        ("name", "text", "pair", "tests"),
        [
            pytest.param("target.py", "VALUE = 1\n", ("2", "3"), None, id="old-misses"),
            pytest.param(
                "target.py",
                "VALUE = 1\n",
                ("VALUE = 1", "VALUE = ("),
                None,
                id="not-compiled",
            ),
            pytest.param(
                "target.py",
                "VALUE = 1\n",
                ("VALUE = 1", "VALUE = 2"),
                "true && true",
                id="operator",
            ),
        ],
    )
    def test_a_refusal_writes_no_copy_and_leaves_the_target(
        self, tmp_path, capsys, name, text, pair, tests
    ):
        repo, target = repo_with(tmp_path, text, name)
        argv = [
            str(target),
            "--replace",
            *pair,
            "--tests",
            tests or red_on(tmp_path, target, "VALUE = 2"),
        ]
        code, out = run(argv, capsys)
        assert code == 2 and out.startswith("refused"), out
        assert copies_of(repo) == []
        assert target.read_text(encoding="utf-8") == text

    def test_a_target_that_is_not_utf8_writes_no_copy(self, tmp_path, capsys):
        repo, target = repo_with(tmp_path)
        target.write_bytes(b"\xff\xfe VALUE = 1\n")
        code, out = run(
            self.mutate_argv(target, command=red_on(tmp_path, target, "VALUE = 2")),
            capsys,
        )
        assert code == 2 and out.startswith("refused"), out
        assert copies_of(repo) == []
        assert target.read_bytes() == b"\xff\xfe VALUE = 1\n"

    # --- S4 · Ctrl-C, S5 · SIGTERM and SIGHUP

    @POSIX_ENDING
    def test_ctrl_c_in_a_mutants_cases_restores_from_the_copy_and_removes_it(
        self, tmp_path, capsys, monkeypatch
    ):
        repo, target = repo_with(tmp_path)
        mc = module()
        real_wait = mc._wait
        seen = []

        def interrupted(proc, timeout):
            if "VALUE = 2" not in target.read_text(encoding="utf-8"):
                return real_wait(proc, timeout)
            # The cases finish, so the run's group is reaped before Ctrl-C lands.
            proc.wait()
            seen.extend(copies_of(repo))
            raise KeyboardInterrupt

        monkeypatch.setattr(mc, "_wait", interrupted)
        code = mc.main(
            self.mutate_argv(target, command=red_on(tmp_path, target, "VALUE = 2"))
        )
        out = capsys.readouterr().out
        assert code == 2 and out.startswith("interrupted"), out
        assert len(seen) == 1, "no copy stood when Ctrl-C landed"
        assert target.read_bytes() == b"VALUE = 1\n"
        assert copies_of(repo) == []

    @pytest.mark.skipif(
        os.name == "nt", reason="Windows has no SIGHUP and raises SIGTERM only itself"
    )
    @pytest.mark.parametrize("signame", ["SIGTERM", "SIGHUP"])
    @pytest.mark.parametrize("when", ["mutant", "baseline"])
    def test_a_signal_ends_the_run_restores_the_file_and_leaves_no_copy(
        self, tmp_path, signame, when
    ):
        """The host's own ends of a session. The command runs as a process,
        since a handler is a process's; `WAITS_IN` holds its cases where the
        file holds the mutant or the original, and the signal lands there."""
        repo, target = repo_with(tmp_path)
        marker = tmp_path / "marker.pid"
        command = cases_command(probe(tmp_path, WAITS_IN), target, marker, when)
        proc = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / TARGET),
                *self.mutate_argv(target, command=command),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        try:
            assert wait_for(marker), "the cases never reached the wait"
            os.kill(proc.pid, getattr(__import__("signal"), signame))
            out, _ = proc.communicate(timeout=30)
        finally:
            end_if_alive(read_pid(marker))
            if proc.poll() is None:
                proc.kill()
                proc.wait()
        assert proc.returncode == 2, out
        assert out.startswith("interrupted"), out
        assert signame in out, out
        assert target.read_bytes() == b"VALUE = 1\n"
        assert copies_of(repo) == []
        assert gone_within(read_pid(marker), 5), "the signal left the cases running"

    # --- S6 · a restore that did not land keeps the copy

    def test_a_restore_that_did_not_land_keeps_the_copy_and_names_its_path(
        self, tmp_path, capsys, monkeypatch
    ):
        repo, target = repo_with(tmp_path)
        mc = module()

        def refuses(path, original, original_sha):
            raise RuntimeError(f"{path} was not restored: deadbeef != {original_sha}")

        monkeypatch.setattr(mc, "restore", refuses)
        code = mc.main(
            self.mutate_argv(target, command=red_on(tmp_path, target, "VALUE = 2"))
        )
        out = capsys.readouterr().out
        assert code == 2 and out.startswith("not restored:"), out
        (kept,) = copies_of(repo)
        assert kept in out, f"the line does not name the copy: {out}"
        assert "your own commit" not in out, out
        with open(kept, "rb") as f:
            assert f.read().split(b"\n", 1)[1] == b"VALUE = 1\n"

    # --- S7 · the next start restores a mutant an ended run left

    @POSIX_ENDING
    def test_a_killed_run_leaves_a_mutant_the_next_start_restores_before_its_own_run(
        self, tmp_path, capsys
    ):
        """SIGKILL, which no handler sees. The next start, on another file of
        the repository, restores the first before it reads its own."""
        repo, target = repo_with(tmp_path)
        other = repo / "other.py"
        other.write_bytes(b"VALUE = 1\n")
        marker = tmp_path / "marker.pid"
        command = cases_command(probe(tmp_path, WAITS_IN), target, marker, "mutant")
        proc = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / TARGET),
                *self.mutate_argv(target, command=command),
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            assert wait_for(marker), "the cases never reached the wait"
            proc.kill()
            proc.wait()
            assert target.read_bytes() == b"VALUE = 2\n", (
                "the kill did not leave the mutant"
            )
            assert len(copies_of(repo)) == 1, "the kill left no copy"
            code, out = run(
                self.mutate_argv(other, command=red_on(tmp_path, other, "VALUE = 2")),
                capsys,
            )
        finally:
            end_if_alive(read_pid(marker))
        lines = out.splitlines()
        assert lines[0].startswith("restored:"), out
        assert str(os.path.realpath(target)) in lines[0], out
        assert lines[1].startswith("red"), out
        assert code == 0
        assert target.read_bytes() == b"VALUE = 1\n"
        assert other.read_bytes() == b"VALUE = 1\n"
        assert copies_of(repo) == []

    # --- S11 · two runs on one target, S12 · two targets of one work tree

    HOLDS_A_COPY = (
        "import importlib.util, sys\n"
        "spec = importlib.util.spec_from_file_location('mutation_copy', sys.argv[1])\n"
        "mod = importlib.util.module_from_spec(spec)\n"
        "spec.loader.exec_module(mod)\n"
        "held = mod.Copy.create(sys.argv[2], b'VALUE = 1\\n', [])\n"
        "print('ready', flush=True)\n"
        "sys.stdin.read()\n"
    )

    def holder(self, target):
        proc = subprocess.Popen(
            [sys.executable, "-c", self.HOLDS_A_COPY, str(COPY), str(target)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            encoding="utf-8",
        )
        assert proc.stdout.readline().strip() == "ready"
        return proc

    def test_a_second_run_on_the_target_refuses_and_writes_nothing(
        self, tmp_path, capsys
    ):
        repo, target = repo_with(tmp_path)
        proc = self.holder(target)
        try:
            before = copies_of(repo)
            code, out = run(
                self.mutate_argv(target, command=red_on(tmp_path, target, "VALUE = 2")),
                capsys,
            )
            assert copies_of(repo) == before and len(before) == 1
        finally:
            proc.stdin.close()
            proc.wait(timeout=30)
        assert code == 2 and out.startswith("refused"), out
        assert "in progress" in out, out
        assert target.read_bytes() == b"VALUE = 1\n"

    def test_a_run_on_another_target_goes_on_beside_a_run_in_progress(
        self, tmp_path, capsys
    ):
        repo, target = repo_with(tmp_path)
        other = repo / "other.py"
        other.write_bytes(b"VALUE = 1\n")
        proc = self.holder(target)
        try:
            before = copies_of(repo)
            code, out = run(
                self.mutate_argv(other, command=red_on(tmp_path, other, "VALUE = 2")),
                capsys,
            )
            assert copies_of(repo) == before, "the other run read or removed the copy"
        finally:
            proc.stdin.close()
            proc.wait(timeout=30)
        assert code == 0 and out.startswith("red"), out
        assert target.read_bytes() == b"VALUE = 1\n"

    # --- S16 · a copy that cannot be written

    @pytest.mark.skipif(
        os.name == "nt" or (os.name != "nt" and os.geteuid() == 0),
        reason="root writes a read-only directory",
    )
    def test_a_copies_directory_that_cannot_be_written_refuses_and_names_it(
        self, tmp_path, capsys
    ):
        repo, target = repo_with(tmp_path)
        directory = os.path.join(git_dir_of(repo), "agentic-mutate")
        os.makedirs(directory)
        os.chmod(directory, 0o555)
        try:
            code, out = run(
                self.mutate_argv(target, command=red_on(tmp_path, target, "VALUE = 2")),
                capsys,
            )
        finally:
            os.chmod(directory, 0o755)
        assert code == 2 and out.startswith("refused"), out
        assert directory in out, f"the line does not name the place: {out}"
        assert target.read_bytes() == b"VALUE = 1\n"

    # --- S6 again, S10 · the other ways a restore fails, and a start that refuses

    @pytest.mark.skipif(
        os.name != "nt" and os.geteuid() == 0, reason="root writes a read-only file"
    )
    def test_a_restore_whose_write_raises_keeps_the_copy(self, tmp_path, capsys):
        repo, target = repo_with(tmp_path)
        try:
            code, out = run(
                self.mutate_argv(
                    target,
                    command=cases_command(
                        probe(tmp_path, LOCKS_THE_MUTANT), target, "VALUE = 2"
                    ),
                ),
                capsys,
            )
        finally:
            os.chmod(target, 0o644)
        assert code == 2 and out.startswith("not restored:"), out
        (kept,) = copies_of(repo)
        assert kept in out, out

    def test_a_start_that_refuses_ends_the_command_before_its_cases_run(
        self, tmp_path, capsys
    ):
        repo, target = repo_with(tmp_path)
        left = repo / "left.py"
        left.write_bytes(b"VALUE = 1\n")
        copy = module().mutation_copy.Copy.create(str(left), b"VALUE = 1\n", [])
        copy.kept = True
        copy.end()
        left.write_bytes(b"VALUE = 7\n")
        ran = tmp_path / "ran.log"
        code, out = run(
            self.mutate_argv(
                target,
                command=cases_command(
                    probe(
                        tmp_path,
                        f"open({str(ran)!r}, 'w').write('ran')\n",
                    )
                ),
            ),
            capsys,
        )
        assert code == 2 and out.startswith("refused"), out
        assert not ran.exists(), "the cases ran after a refused start"
        assert left.read_bytes() == b"VALUE = 7\n"
        assert target.read_bytes() == b"VALUE = 1\n"
        assert len(copies_of(repo)) == 1

    # --- S18 · an exception the run does not expect

    def test_an_exception_in_a_mutants_run_restores_from_the_copy_and_removes_it(
        self, tmp_path, capsys, monkeypatch
    ):
        repo, target = repo_with(tmp_path)
        mc = module()
        real = mc.run_cases
        calls, seen = [], []

        def raises_in_the_mutants_run(*args, **kwargs):
            calls.append(1)
            if len(calls) == 1:
                return real(*args, **kwargs)
            seen.extend(copies_of(repo))
            seen.append(target.read_bytes())
            raise OSError("the disk went away")

        monkeypatch.setattr(mc, "run_cases", raises_in_the_mutants_run)
        code = mc.main(
            self.mutate_argv(target, command=cases_command(probe(tmp_path, PASSES)))
        )
        out = capsys.readouterr().out
        assert code == 2 and out.startswith("could not run"), out
        assert len(seen) == 2 and seen[1] == b"VALUE = 2\n", seen
        assert target.read_bytes() == b"VALUE = 1\n"
        assert copies_of(repo) == []

    def test_an_exception_while_the_batch_prints_removes_the_copy(
        self, tmp_path, capsys, monkeypatch
    ):
        repo, target = repo_with(tmp_path, "VALUE = 1\nOTHER = 1\n")
        mc = module()
        seen = []

        def raises_while_printing(*args, **kwargs):
            seen.extend(copies_of(repo))
            raise OSError("the pipe closed")

        monkeypatch.setattr(mc, "_line", raises_while_printing)
        standing_at_the_line = []

        def prints(*args, **kwargs):
            standing_at_the_line.append((args, copies_of(repo)))

        monkeypatch.setattr(mc, "print", prints, raising=False)
        code = mc.main(
            [
                str(target),
                "--replace",
                "VALUE = 1",
                "VALUE = 2",
                "--replace",
                "OTHER = 1",
                "OTHER = 2",
                "--tests",
                cases_command(probe(tmp_path, PASSES)),
            ]
        )
        assert code == 2
        assert len(seen) == 1, "no copy stood while the batch was between two runs"
        ((args, standing),) = standing_at_the_line
        assert args[0].startswith("could not run"), args
        assert standing == [], "the copy stood when the line printed"
        assert copies_of(repo) == []
        assert target.read_bytes() == b"VALUE = 1\nOTHER = 1\n"

    # --- `--out <directory>` keeps each mutant's output (#1968, H1)

    def test_accepts_a_batch_and_writes_the_line_then_the_output_of_each_mutant(
        self, tmp_path, capsys
    ):
        out = tmp_path / "kept"
        target, argv = loud_argv(
            tmp_path, PAIRS, "--out", str(out), "--timeout", "10", hang="hang"
        )
        code = mc.main(argv)
        printed = capsys.readouterr().out
        assert code == 2, printed
        assert sorted(p.name for p in out.iterdir()) == [
            "mutant-1.txt",
            "mutant-2.txt",
            "mutant-3.txt",
        ], "the baseline has no file, and each mutant whose run ended has one"
        lines = printed.splitlines()
        for number, text in enumerate([mutant_of(*pair) for pair in PAIRS], 1):
            first, _, rest = (
                (out / f"mutant-{number}.txt")
                .read_text(encoding="utf-8")
                .partition("\n")
            )
            (line,) = [row for row in lines if row.startswith(f"mutant {number}: ")]
            assert first == line, (first, printed)
            assert rest == "saw " + text.replace("\n", "|") + "\n", rest
        assert "mutant 2: timed out after 10s" in printed, printed
        assert target.read_text(encoding="utf-8") == ORIGINAL

    def test_accepts_the_same_printed_lines_as_a_call_without_the_option(
        self, tmp_path, capsys
    ):
        _target, argv = loud_argv(tmp_path, PAIRS)
        assert mc.main(argv) == 1
        plain = capsys.readouterr().out
        _target, argv = loud_argv(tmp_path, PAIRS, "--out", str(tmp_path / "kept"))
        assert mc.main(argv) == 1
        kept = capsys.readouterr().out
        assert without_seconds(kept) == without_seconds(plain)
        assert "saw " not in kept, "a red or surviving mutant's output was printed"

    def test_writes_no_file_without_the_option(self, tmp_path, capsys):
        _target, argv = loud_argv(tmp_path, PAIRS)
        mc.main(argv)
        capsys.readouterr()
        assert not [p for p in tmp_path.rglob("*") if p.name.startswith("mutant-")]

    def test_accepts_one_pair_and_writes_mutant_1_with_the_line_a_single_run_prints(
        self, tmp_path, capsys
    ):
        out = tmp_path / "kept"
        _target, argv = loud_argv(tmp_path, [PAIRS[0]], "--out", str(out))
        code = mc.main(argv)
        printed = capsys.readouterr().out
        assert code == 0, printed
        assert [p.name for p in out.iterdir()] == ["mutant-1.txt"]
        first, _, rest = (
            (out / "mutant-1.txt").read_text(encoding="utf-8").partition("\n")
        )
        assert first == printed.splitlines()[0], (first, printed)
        assert first.startswith("red: "), first
        assert rest == "saw " + mutant_of(*PAIRS[0]).replace("\n", "|") + "\n", rest

    @pytest.mark.parametrize("pairs", [[PAIRS[0]], PAIRS], ids=["one-pair", "a-batch"])
    def test_refuses_a_path_that_is_a_file_before_the_baseline_runs(
        self, tmp_path, capsys, pairs
    ):
        blocker = tmp_path / "kept"
        blocker.write_text("a file", encoding="utf-8")
        target, argv = loud_argv(tmp_path, pairs, "--out", str(blocker))
        code = mc.main(argv)
        printed = capsys.readouterr().out
        assert code == 2, printed
        assert printed.startswith("refused: --out "), printed
        assert "Nothing was written to" in printed, printed
        assert "mutant" not in printed.replace("mutant-", ""), printed
        assert blocker.read_text(encoding="utf-8") == "a file"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    @pytest.mark.parametrize("pairs", [[PAIRS[0]], PAIRS], ids=["one-pair", "a-batch"])
    def test_refuses_a_directory_that_holds_an_earlier_calls_file_before_the_baseline_runs(
        self, tmp_path, capsys, pairs
    ):
        out = tmp_path / "kept"
        out.mkdir()
        (out / "mutant-3.txt").write_text("earlier", encoding="utf-8")
        target, argv = loud_argv(tmp_path, pairs, "--out", str(out))
        code = mc.main(argv)
        printed = capsys.readouterr().out
        assert code == 2, printed
        assert printed.startswith("refused: --out "), printed
        assert "mutant-3.txt" in printed, printed
        assert [p.name for p in out.iterdir()] == ["mutant-3.txt"]
        assert (out / "mutant-3.txt").read_text(encoding="utf-8") == "earlier"
        assert target.read_text(encoding="utf-8") == ORIGINAL

    def test_reads_a_relative_directory_from_where_the_call_starts_and_not_from_cwd(
        self, tmp_path, capsys, monkeypatch
    ):
        start = tmp_path / "start"
        start.mkdir()
        cases = tmp_path / "cases"
        cases.mkdir()
        monkeypatch.chdir(start)
        _target, argv = loud_argv(
            tmp_path, [PAIRS[0]], "--out", "kept", "--cwd", str(cases)
        )
        assert mc.main(argv) == 0, capsys.readouterr().out
        assert (start / "kept" / "mutant-1.txt").is_file()
        assert not (cases / "kept").exists()

    @pytest.mark.parametrize("count", [1, 2], ids=["one-pair", "a-batch"])
    def test_leaves_the_directory_empty_where_the_baseline_fails(
        self, tmp_path, capsys, count
    ):
        out = tmp_path / "kept"
        both = [("A = 2", "A = 3"), ("B = 1", "B = 2")][:count]
        target, argv = loud_argv(tmp_path, both, "--out", str(out))
        target.write_text("A = 2\nB = 1\nC = 1\n", encoding="utf-8")
        code = mc.main(argv)
        printed = capsys.readouterr().out
        assert code == 2 and printed.startswith("no baseline"), printed
        assert list(out.iterdir()) == []

    def test_leaves_the_files_of_the_runs_that_ended_where_an_interrupt_ends_the_batch(
        self, tmp_path, capsys, monkeypatch
    ):
        out = tmp_path / "kept"
        target, argv = loud_argv(tmp_path, PAIRS, "--out", str(out))
        mc2 = module()
        waits = []
        real = mc2._wait

        def interrupts_the_second_mutant(proc, timeout):
            waits.append(proc)
            if len(waits) == 3:
                proc.wait()
                raise KeyboardInterrupt
            return real(proc, timeout)

        monkeypatch.setattr(mc2, "_wait", interrupts_the_second_mutant)
        code = mc2.main(argv)
        printed = capsys.readouterr().out
        assert code == 2 and "interrupted" in printed, printed
        assert [p.name for p in out.iterdir()] == ["mutant-1.txt"]
        assert target.read_text(encoding="utf-8") == ORIGINAL

    @pytest.mark.parametrize("pairs", [[PAIRS[0]], PAIRS], ids=["one-pair", "a-batch"])
    def test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written(
        self, tmp_path, capsys, monkeypatch, pairs
    ):
        out = tmp_path / "kept"
        target, argv = loud_argv(tmp_path, pairs, "--out", str(out))
        mc2 = module()

        def cannot(directory, number, line, output):
            raise OSError("disk full")

        monkeypatch.setattr(mc2.mutation_output, "write", cannot)
        code = mc2.main(argv)
        printed = capsys.readouterr().out
        assert code == 2, printed
        assert "could not run: OSError: disk full" in printed, printed
        assert target.read_text(encoding="utf-8") == ORIGINAL


# The stand-in for cases that print what they saw, so a mutant's output has
# text to keep. It flushes before it hangs, so a timed-out run's output stands
# in the file the run's output is read from.
LOUD = """\
import sys, time
with open(sys.argv[1], encoding="utf-8") as f:
    text = f.read()
print("saw " + text.replace("\\n", "|"), flush=True)
if "B = 2" in text and sys.argv[2] == "hang":
    time.sleep(120)
sys.exit(1 if "A = 2" in text or "C = 2" in text else 0)
"""


def loud_argv(tmp_path, pairs, *rest, hang="no"):
    """The argv of a call whose cases print what they saw of the target."""
    target = tmp_path / "target.py"
    target.write_text(ORIGINAL, encoding="utf-8")
    command = cases_command(probe(tmp_path, LOUD, "loud.py"), target, hang)
    return target, [str(target), *replaces(pairs), "--tests", command, *rest]


def without_seconds(text):
    return re.sub(r"\d+\.\ds", "Ns", text)


class Test_module:
    @pytest.mark.skipif(
        os.name == "nt", reason="the POSIX wrapper; its .cmd twin is read, not run"
    )
    def test_the_command_a_session_types_reaches_the_script(self, tmp_path):
        """`bin/agentic mutate`, run the way the Bash tool runs it, through the
        shell: the verdict and the exit code arrive unchanged."""
        target = tmp_path / "target.py"
        target.write_text("VALUE = 1\n", encoding="utf-8")
        done = subprocess.run(
            [
                WRAPPER,
                "mutate",
                str(target),
                "--replace",
                "1",
                "2",
                "--tests",
                red_on(tmp_path, target, "VALUE = 2"),
            ],
            capture_output=True,
            encoding="utf-8",
            timeout=60,
        )
        assert done.returncode == 0, done.stdout + done.stderr
        assert done.stdout.startswith("red"), done.stdout + done.stderr
        assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    @pytest.mark.skipif(os.name == "nt", reason="the process-group bound is POSIX's")
    def test_a_group_that_ended_on_its_own_at_the_bound_is_not_an_error(self):
        """The command can finish between the bound expiring and the kill. The
        group is gone by then, and the run is still a `timed out` rather than a
        traceback that skips the verdict."""
        mc = module()
        proc = subprocess.Popen(
            [sys.executable, "-c", "pass"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            start_new_session=True,
        )
        proc.communicate(timeout=30)
        mc._end(proc, mc.GROUP)
        assert proc.returncode == 0

    # --- S6 · the Windows half ends the direct child and says what it did not

    def test_the_bound_is_chosen_by_the_platform_and_windows_says_what_it_left(self):
        """Contract rule 13: a defence resting on a platform's guarantee is asked without it.
        The chooser takes the platform as an argument, so the Windows half is
        pinned from a machine that is not Windows."""
        mc = module()
        assert mc.strategy("posix") == mc.GROUP
        assert mc.strategy("nt") == mc.CHILD
        windows = mc.timed_out_detail(5.0, mc.CHILD)
        assert "after 5s" in windows
        assert "not ended" in windows, (
            f"the Windows verdict does not say that what the command started may "
            f"still be running: {windows}"
        )
        posix = mc.timed_out_detail(5.0, mc.GROUP)
        assert "not ended" not in posix and "process group" in posix, posix

    # --- the restore, the bytecode clear and the command line's words -------

    def test_a_restore_whose_bytes_do_not_hash_to_the_original_raises(self, tmp_path):
        """The check that catches a mutation recorded as caught and never
        applied, where the pattern missed by two spaces of indentation.
        `Test_main`'s restore cases hand `main` a fake `restore`; this one
        drives the real one. Handed bytes that are not what the file ends up
        holding, it raises rather than letting a verdict be measured against
        a file that does not hold the bytes it held before the command.

        `main` prints the message inside the `not restored` line, after a
        baseline as well as after a break. A file the baseline's cases wrote
        holds no mutated module, so the reason the message gives names none."""
        mc = module()
        path = tmp_path / "m.py"
        original = b"x = 1\n"
        path.write_bytes(original)
        wrong_sha = hashlib.sha256(b"something else\n").hexdigest()
        with pytest.raises(RuntimeError, match="was not restored") as raised:
            mc.restore(str(path), original, wrong_sha)
        message = str(raised.value)
        assert f"{hashlib.sha256(original).hexdigest()} != {wrong_sha}" in message
        assert (
            "measured against a file that does not hold the bytes it held "
            "before the command started" in message
        ), message
        assert "mutated module" not in message, message
        # The bytes it was given are on disk regardless -- it raises about the
        # comparison, it does not leave the file mutated.
        assert path.read_bytes() == original

    def test_a_cache_under_a_pycache_prefix_is_cleared_where_the_cases_read_it(
        self, tmp_path, monkeypatch
    ):
        """#703. Under `PYTHONPYCACHEPREFIX` the cache is a mirror of the
        source tree under the prefix. An absolute prefix is read the same from
        anywhere, so the clear finds it with the `cwd` every call in the
        command hands it, and with no `cwd` at all, and says what it removed.
        A relative prefix, read against the cases' `--cwd`, is held by
        `Test_main`'s `test_a_relative_pycache_prefix_is_cleared_where_the_cases_run`.

        The path the cases read is taken from `cache_from_source` itself, so
        this case asks CPython where the file is rather than repeating the
        clear's own join."""
        mc = module()
        module_path = tmp_path / "under_test.py"
        module_path.write_text("VALUE = 1\n", encoding="utf-8")
        other = tmp_path / "other"
        other.mkdir()
        prefix = str(tmp_path / "absolute-prefix")
        monkeypatch.setattr(sys, "pycache_prefix", prefix)
        planted = importlib.util.cache_from_source(str(module_path))
        # The prefix the clear reads is the environment's, as a session's would be.
        monkeypatch.setattr(sys, "pycache_prefix", None)
        monkeypatch.setenv("PYTHONPYCACHEPREFIX", prefix)

        def plant():
            os.makedirs(os.path.dirname(planted), exist_ok=True)
            with open(planted, "wb") as f:
                f.write(b"stale")

        plant()
        removed = mc.clear_bytecode_cache(str(module_path), cwd=str(other))
        assert not os.path.exists(planted)
        assert [os.path.normcase(os.path.abspath(p)) for p in removed] == [
            os.path.normcase(os.path.abspath(planted))
        ]
        plant()
        assert mc.clear_bytecode_cache(str(module_path)) and not os.path.exists(planted)

    def test_a_windows_command_line_keeps_the_backslashes_of_its_paths(self):
        """`agentic mutate`'s `--tests` command line is split by the platform's
        rule for a backslash. On Windows it is the path separator and stays,
        so an interpreter's path reaches the process whole; PR #939's
        `windows-latest` leg started `C:hostedtoolcache…python.exe` and found
        nothing. On POSIX it escapes, as `shlex.split` reads it."""
        mc = module()
        line = r'C:\py\python.exe -c "raise SystemExit(1)" a\ b #c'
        assert mc.command_words(line, windows=True) == [
            r"C:\py\python.exe",
            "-c",
            "raise SystemExit(1)",
            "a\\",
            "b",
            "#c",
        ]
        assert mc.command_words(line, windows=False) == [
            "C:pypython.exe",
            "-c",
            "raise SystemExit(1)",
            "a b",
            "#c",
        ]
        assert mc.command_words(line) == mc.command_words(line, windows=os.name == "nt")

    @pytest.mark.parametrize(
        ("line", "windows", "operators"),
        [
            ("pnpm a && pnpm b", False, ["&&"]),
            ("pnpm a&&pnpm b", False, ["&&"]),
            ("x || y; z | w", False, ["||", ";", "|"]),
            ("bin/test -q > out 2>&1", False, [">", ">&"]),
            ("x & y", False, ["&"]),
            # Inside quotes a shell reads none of them.
            ('bin/test -q -k "a or b; c"', False, []),
            ("sh -c 'a && b'", False, []),
            ("x \"a | b\" 'c & d'", False, []),
            # A backslash escapes the next character on POSIX, and is a path's
            # separator on Windows, as `command_words` reads it.
            (r"find . -exec x {} \;", False, []),
            (r"find . -exec x {} \;", True, [";"]),
            # Inside single quotes a backslash escapes nothing, and inside
            # double quotes it escapes the quote, so neither string closes
            # where a reader that skipped the rule would close it.
            (r"x 'a\' ; y", False, [";"]),
            (r'x "a\" ; b"', False, []),
            # A double quote closes, and an operator after it is read.
            ('x "a" ; y', False, [";"]),
            # A newline ends a command as `;` does.
            ("true\nfalse", False, ["\n"]),
            # Blank space at either end separates nothing: `command_words`
            # drops it, and a YAML block leaves a line ending in a newline.
            (" \t\ntrue -q\n\r ", False, []),
            ('x "a\nb"', False, []),
        ],
    )
    def test_shell_operators_reads_what_a_shell_would_read_outside_quotes(
        self, line, windows, operators
    ):
        """S2 and S3 of #1677. The operators a POSIX shell would read in a
        `--tests` line: outside quotes and, on POSIX, not after a backslash."""
        assert module().shell_operators(line, windows=windows) == operators


test_census = census_case(TARGET)
