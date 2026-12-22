"""`skills/verify/scripts/broad_gate.py`, one class per function. The cases of
the units the gate's other modules hold stand in the test files of those
modules (`tests/skills/test_gate_*.py`), and each of them imports a helper
from the file that owns it, never from this one.

Rebuilt from the code by #942's phase 5, and again by #1581's phase 7. The
units the root keeps, `failed_form`, `report_lines`, `uncommitted_line`,
`gate` and `main`, are driven with text where they take it, and the gate's
own runs run over a fixture repository built once (`_repo_template`, which
`tests/skills/test_gate_compare.py` owns) and copied for each case. The gate's
own runs are one per kind of answer it gives a run; where a case's fact is one
arm, the other arms are answered for it (`arms_answered`), and
`a_recorded_run`, `a_cleared_run`, the preflight and the runs of a copied
plugin keep every arm real. Each copy is the reset.

The cases of `main` that run the command run it over a repository with a
`feature` branch, built once (`_clearable_template`) and copied by the cases
that write into it, and the cases of `Test_module` copy the plugin whole or
with one part absent (`PARTS`).
"""

import argparse
import ast
import os
import pathlib
import re
import shutil
import subprocess
import sys

import conftest
import pytest
from conftest import (
    census_case,
    config_json,
    git,
    git_out,
    load_module,
    write,
)
from conftest import commit_everything_as_e as commit
from test_gate_base import history, short
from test_gate_compare import ITEM, OVERVIEW, _repo_template  # noqa: F401
from test_gate_key import OLD_KEY, ROW, SUITE_ROW, config_of
from test_gate_record import FAILING_TEST, a_stop
from test_gate_report import NOT_PASSED_AT_EXIT_0, ONCE_HEADING, a_round
from test_settle import past_the_bound, unanswered

TARGET = "skills/verify/scripts/broad_gate.py"

ROOT = pathlib.Path(conftest.ROOT)
CHAIN = ROOT / "skills" / "code-review" / "scripts" / "chain_check.py"
READER = ROOT / "lib" / "lines.py"
# The record's path as the gate prints it: `os.path.relpath`, so with the
# platform's separator.
RECORD_REL = os.path.join(*ITEM.split("/"), "trail", "gate.md")

gate = load_module(ROOT / TARGET, "broad_gate_under_test")
chain = load_module(CHAIN, "chain_check_beside_broad_gate")
stamp = gate.gate_pieces.stamp_module()
GATE = str(ROOT / TARGET)
STAMP = str(ROOT / "skills" / "verify" / "scripts" / "stamp.py")


def gate_module():
    """A fresh load of the gate, for the cases that load their own."""
    return load_module(GATE, "agentic_broad_gate_for_cmd")


# The live session's id. The conftest clears it before each case, and a
# fixture scoped to the module, such as `a_recorded_run`, starts the gate
# before that, so `clean_env` leaves it out of the gate's environment. No
# `GITHUB_` variable is listed: the conftest removes them all at import.
AMBIENT = ("CLAUDE_CODE_SESSION_ID",)


def clean_env():
    return {k: v for k, v in os.environ.items() if k not in AMBIENT}


# --- the module as a whole ------------------------------------------------------


# The gate's parts, each `skills/verify/scripts/gate_<part>.py`, which the root
# loads and a copy of the plugin has to hold whole.
PARTS = (
    "pieces",
    "copy",
    "base",
    "key",
    "check",
    "record",
    "compare",
    "on_base",
    "file",
    "report",
    "records",
)


class Test_module:
    @pytest.mark.parametrize("absent", PARTS)
    def test_refuses_a_copy_that_lacks_one_part_in_the_loaders_sentence(
        self, tmp_path, absent
    ):
        """A6. A copy of the plugin that holds the root and every part but
        one exits 2 with the loader's one sentence naming the absent part by
        its path, and nothing ran: no check was started and no output kept."""
        scripts = tmp_path / "plugin" / "skills" / "verify" / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy(ROOT / TARGET, scripts / "broad_gate.py")
        for part in PARTS:
            if part != absent:
                shutil.copy(
                    ROOT / TARGET.replace("broad_gate", f"gate_{part}"), scripts
                )
        (tmp_path / "plugin" / "lib").mkdir()
        for name in ("sibling.py", "console.py"):
            shutil.copy(ROOT / "lib" / name, tmp_path / "plugin" / "lib")
        keep = tmp_path / "out"
        out = subprocess.run(
            [
                sys.executable,
                str(scripts / "broad_gate.py"),
                "--base",
                "x",
                "--keep-output",
                str(keep),
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            cwd=tmp_path,
        )
        assert out.returncode == 2, (out.returncode, out.stderr)
        said = gate.sibling.MISSING.format(path=str(scripts / f"gate_{absent}.py"))
        assert out.stderr == said + "\n", out.stderr
        assert out.stdout == "" and not keep.exists()

    def test_a_script_copied_alone_exits_2_and_names_what_it_misses(self, tmp_path):
        """S4 of #1482. A copy of this script taken without its siblings
        exits 2, with the loader's one sentence naming the absent
        `lib/sibling.py` by its path: 2 means nothing was read, and a
        sibling that is not beside the command is that kind. It printed a
        line of its own before."""
        alone = tmp_path / "alone"
        alone.mkdir()
        copy = alone / TARGET.rsplit("/", 1)[1]
        with open(os.path.join(ROOT, *TARGET.split("/")), encoding="utf-8") as f:
            copy.write_text(f.read(), encoding="utf-8")
        repo = tmp_path / "repo"
        repo.mkdir()
        done = subprocess.run(
            [sys.executable, str(copy), "--base", "x"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(repo),
        )
        assert done.returncode == 2, (done.returncode, done.stderr)
        lib = os.path.join(str(alone), "..", "..", "..", "lib", "sibling.py")
        said = gate.sibling.MISSING.format(path=os.path.normpath(lib))
        assert done.stderr == said + "\n", done.stderr

    def test_the_gate_reads_the_given_base_exactly_once(self):
        """Every check asks the resolved commit; `args.base`, the spelling
        the caller typed, is read once, by the resolution, so a consumer
        written later cannot take the unresolved value unseen (#423)."""
        tree = ast.parse((ROOT / TARGET).read_text(encoding="utf-8"))
        reads = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr == "base"
            and isinstance(node.value, ast.Name)
            and node.value.id == "args"
        ]
        assert len(reads) == 1, [node.lineno for node in reads]


# A run block naming the run `write_gate_file(..., "aaa1111", "bbb2222")`
# writes, held as the last block of a gate record.


# The failure form's last line where a run that failed wrote its files of one
# run of two into `trail/gate.md`, which the orchestrator commits on (#1716,
# D10), at `RECORD_REL`.
LINES_UNCOMMITTED = (
    "agentic gate: this failed run's files of one run of two are written to "
    f"{RECORD_REL} and not committed; commit it before you spawn anything or "
    "run the gate again"
)


class Test_failed_form:
    def test_accepts_each_failure_under_one_head(self):
        form = gate.failed_form("ccc", "aaa", [("suite", ["x", "y"])], "feat", "base")
        assert form == [
            "BROAD GATE FAILED   feat @ ccc against base @ aaa",
            "",
            "  suite    x",
            "           y",
        ]

    def test_refuses_to_set_a_long_name_a_column_out(self):
        form = gate.failed_form("c", "a", [("longer-arm", ["u"]), ("suite", [])])
        assert form[2:] == ["  longer-arm u", "  suite      (no output)"]


class Test_report_lines:
    def test_accepts_the_rows_as_padded_text(self):
        lines = gate.report_lines([("tree", "c"), None, ("suite", "✓ 1 passed")])
        assert lines == ["tree    c", "", "suite   ✓ 1 passed"]

    def test_refuses_the_owners_marks_where_ascii_is_asked(self):
        lines = gate.report_lines([("suite", "✓ 1 · 2 → x")], ascii_marks=True)
        assert lines == ["suite   + 1 . 2 > x"]


# --- the run, over a fixture repository ---------------------------------------------


def failing_here(repo):
    """A failing `tests/test_two.py` in the working tree on `feature`, not
    committed: the row runs over the working tree, and the base's worktree
    is checked out at the base's commit, so no case about the run needs the
    file in a commit."""
    write(repo, "tests/test_two.py", FAILING_TEST)
    return repo


def fails_on_runs(repo, counter, **files):
    """In REPO's working tree, a `tests/conftest.py` that counts each pytest
    session into the file COUNTER, and for each of FILES a
    `tests/test_<name>.py` whose one test fails on the sessions its value
    lists, counted from 1: the gate's two runs here are sessions 1 and 2.
    Nothing is committed, so the base's worktree holds none of them."""
    write(
        repo,
        "tests/conftest.py",
        "import pathlib\n\n"
        f"COUNT = pathlib.Path({str(counter)!r})\n\n\n"
        "def pytest_sessionstart(session):\n"
        "    n = int(COUNT.read_text()) if COUNT.exists() else 0\n"
        "    COUNT.write_text(str(n + 1))\n",
    )
    for name, runs in files.items():
        write(
            repo,
            f"tests/test_{name}.py",
            "import pathlib\n\n\n"
            f"def test_{name}():\n"
            f"    n = int(pathlib.Path({str(counter)!r}).read_text())\n"
            f"    assert n not in {tuple(runs)!r}, n\n",
        )
    return repo


def arms_answered(monkeypatch, *names):
    """The arms NAMES answered as passed for the case, and every other run
    the gate starts real, the row again at the base among them. For a case
    whose fact is another arm: `a_recorded_run`, `a_cleared_run`, the
    preflight and the runs of a copied plugin keep every arm real."""
    real = gate.gate_check.run

    def run(name, command, root, keep, shell=False, env=None):
        if name in names:
            return gate.gate_check.Check(name, 0, "", os.path.join(keep, f"{name}.txt"))
        return real(name, command, root, keep, shell=shell, env=env)

    monkeypatch.setattr(gate.gate_check, "run", run)


def suite_alone(monkeypatch):
    """`arms_answered` for the chain and mode arms, for a case whose fact is
    the suite arm."""
    arms_answered(monkeypatch, gate.gate_check.CHAIN_NAME, gate.gate_check.MODE_NAME)


def args_for(repo, keep, *extra):
    return ["--base", "base", "--root", str(repo), "--keep-output", str(keep), *extra]


def namespace(repo, keep, base="base", record=None, preflight=False, by_hand=None):
    return argparse.Namespace(
        root=str(repo),
        base=base,
        record=record,
        preflight=preflight,
        on_base_by_hand=by_hand,
        keep_output=str(keep),
        shape=True,
    )


class Test_uncommitted_line:
    def test_accepts_a_written_file_git_sees_uncommitted(self, repo):
        path = gate.gate_file.write_gate_file(str(repo / ITEM), "ccc3333", "bbb2222")
        assert gate.uncommitted_line(str(repo), path) == gate.CELL_UNCOMMITTED.format(
            path=RECORD_REL
        )

    def test_refuses_a_committed_file_and_no_file(self, repo):
        path = gate.gate_file.write_gate_file(str(repo / ITEM), "ccc3333", "bbb2222")
        commit(repo, "the record")
        assert gate.uncommitted_line(str(repo), path) is None
        assert gate.uncommitted_line(str(repo), None) is None


# The row whose own composition turns a red session's exit into 0: the part
# after pytest, `||` and the interpreter, which `/bin/sh` and `cmd.exe` both
# read as "run this where the first part failed", so every leg runs it.
ROW_OR_INTERPRETER = f"{SUITE_ROW} || {sys.executable} -c pass"


@pytest.fixture(scope="module")
def a_recorded_run(tmp_path_factory, _repo_template):  # noqa: F811
    """One green run through `--record`, started as a person starts it, read
    by the cases that only read what it printed and kept. Under a directory
    whose name holds a space, so the paths it prints are read with one."""
    scratch = tmp_path_factory.mktemp("recorded")
    repo = scratch / "a checkout" / "repo"
    shutil.copytree(_repo_template, repo)
    keep = scratch / "out"
    out = subprocess.run(
        [
            sys.executable,
            str(ROOT / TARGET),
            *args_for(repo, keep, "--record", str(repo / ITEM)),
        ],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        env={**clean_env(), "PYTHONIOENCODING": "utf-8"},
    )
    return repo, keep, out


class Test_gate:
    def test_accepts_a_green_tree_and_runs_every_check_in_order(self, a_recorded_run):
        repo, keep, out = a_recorded_run
        assert out.returncode == 0, out.stdout + out.stderr
        tree, base = short(repo, "HEAD"), short(repo, "base")
        lines = out.stdout.splitlines()
        assert lines[0] == f"BROAD GATE PASSED   feature @ {tree} against base @ {base}"
        assert lines[1:4] == [
            f"tree    {tree}",
            "        feature",
            f"base    {base}  base",
        ]
        assert "suite   ✓ 1 passed" in lines
        assert lines[-1] == gate.CELL_UNCOMMITTED.format(path=RECORD_REL)
        for name in ("suite", "chain", "mode", "records"):
            assert (keep / f"{name}.txt").is_file(), name
        records_kept = (keep / "records.txt").read_text(encoding="utf-8")
        assert f"--base {base} --root" in records_kept.splitlines()[0]
        # The unverified record's arm left with #945, and no run asks it.
        assert not (keep / "unverified.txt").exists()
        assert "unverified" not in out.stdout
        chain_kept = (keep / "chain.txt").read_text(encoding="utf-8")
        assert f"--baseline {base} --root" in chain_kept.splitlines()[0]
        # The chain arm passes the check's own flag, which `main` loads the
        # check for (#1575).
        assert chain_kept.splitlines()[0].endswith(f" {chain.INSPECTING}")
        # The gate draws nothing and queues no stamp (#975).
        assert not (repo / ".git" / "agentic-stamp").exists()
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        # S1 of #1584: the copy that ran stands outside the gated checkout,
        # so the block ends with the release its manifest names.
        release = gate.gate_copy.plugin_version(gate.gate_pieces.PLUGIN)
        assert f"```aicd\nrun: {tree} against {base}\nplugin: {release}\n```\n" in (
            record
        )
        assert f"agentic gate: `{ROW}` says: {SUITE_ROW}" in out.stderr

    def test_refuses_a_failing_test_the_base_lacks_as_new(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S2 of #1716: a file that fails in both runs here, and that the
        base's record holds passing or never collected at exit 0, reads
        `new`, and the form names where the second run's output is kept."""
        suite_alone(monkeypatch)
        failing_here(repo)
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep)) == 1
        out = capsys.readouterr().out
        assert "  tests/test_two.py  new\n" in out
        assert "1 failed, 1 passed" in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        again = keep / f"{gate.gate_record.AGAIN_RUN}.txt"
        assert again.is_file()
        assert f"; full output: {again}\n" in out

    def test_names_the_branch_beside_a_tag_of_the_same_name(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1886, S4. With a tag that shares the branch's name, the line
        names `feature` and not `heads/feature`."""
        suite_alone(monkeypatch)
        failing_here(repo)
        git(repo, "tag", "feature")
        assert gate.gate(namespace(repo, tmp_path / "out")) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   feature @ "), out
        assert "heads/" not in out.splitlines()[0], out

    def test_accepts_a_file_that_fails_in_one_run_of_two(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1, H1 and H2 of #1716. A test fails in the first run here and
        passes in the second: the gate exits 0, runs nothing at the base,
        names the file with its word in the passing form, prints the second
        run's counts, and records the run block with the file's line below
        it, which the reader reads as one run and refuses no line of."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", once=(1,))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 0
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE PASSED   feature @ "), out
        assert (
            f"\n\n{ONCE_HEADING}\n  tests/test_once.py  {gate.gate_compare.ONE_OF_TWO}\n"
            in out
        )
        assert "suite   + 2 passed\n" in out
        assert (keep / f"{gate.gate_record.AGAIN_RUN}.txt").is_file()
        assert not (keep / "suite-at-base.txt").exists()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        release = gate.gate_copy.plugin_version(gate.gate_pieces.PLUGIN)
        assert record.endswith(
            f"```aicd\nrun: {tree} against {base}\nplugin: {release}\n```\n"
            "`tests/test_once.py` failing in one run of two\n"
        ), record
        found = chain.FIELDS.read(record, chain.FIELDS.GATE)
        assert (found.refusals, len(found.blocks)) == ([], 1)

    def test_refuses_two_runs_that_fail_different_files(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S4 of #1716: the first run fails one file and the second another,
        each run holding the other's file passing. Both read `failing in one
        run of two`, nothing runs at the base, and the gate fails because no
        run here passed. Under `--record` it appends no run block, and
        appends the failed run's line for each file (H2, D10), and the
        failure form ends by saying the file is not committed."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", first=(1,), second=(2,))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   "), out
        assert f"  tests/test_first.py  {gate.gate_compare.ONE_OF_TWO}\n" in out
        assert f"  tests/test_second.py  {gate.gate_compare.ONE_OF_TWO}\n" in out
        assert not (keep / "suite-at-base.txt").exists()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(
            "\n\n"
            f"`tests/test_first.py` failing in one run of two, in a failed run "
            f"at {tree} against {base}\n"
            f"`tests/test_second.py` failing in one run of two, in a failed run "
            f"at {tree} against {base}\n"
        ), record
        assert chain.FIELDS.read(record, chain.FIELDS.GATE).blocks == []
        assert out.splitlines()[-1] == LINES_UNCOMMITTED

    def test_accepts_a_passing_run_below_a_failed_runs_lines(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S14 of #1716: a run under `--record` fails with F read `failing
        in one run of two`, and the next run at the same `HEAD` passes. The
        record holds F's failed-run line above the passing run's block, the
        pull request check reads that block as the newest run, and the
        reader refuses no line."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", f=(1,), g=(2,))
        record = str(repo / ITEM)
        assert gate.gate(namespace(repo, tmp_path / "out", record=record)) == 1
        assert gate.gate(namespace(repo, tmp_path / "again", record=record)) == 0
        capsys.readouterr()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        text = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        release = gate.gate_copy.plugin_version(gate.gate_pieces.PLUGIN)
        assert text.endswith(
            f"`tests/test_g.py` failing in one run of two, in a failed run at "
            f"{tree} against {base}\n\n"
            f"```aicd\nrun: {tree} against {base}\nplugin: {release}\n```\n"
        ), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            f"{tree} against {base}"
        ]
        # The records commit alone, so the newest run's commit is followed
        # by the work item's records and nothing else.
        git(repo, "add", "--", f"{ITEM}/trail/gate.md")
        git(repo, "-c", "user.name=e", "-c", "user.email=e@e", "commit", "-qm", "r")
        problems = chain.broad_gate(str(repo), ITEM, git_out(repo, "rev-parse", "base"))
        assert problems == [], problems

    def test_refuses_to_name_a_release_for_the_trees_own_copy(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S2 of #1584, through the gate: where the copy that runs lies under
        the gated checkout, as in a repository that ships its own gate, the
        run block holds no `plugin:` line, since the tree's manifest names
        the last release and not the release its code will be. Seen red with
        the test of the copy's place taken out of `gate_copy.release`."""
        suite_alone(monkeypatch)
        monkeypatch.setattr(
            gate.gate_copy, "RUNNING", str(repo / gate.gate_copy.GATE_REL)
        )
        assert (
            gate.gate(namespace(repo, tmp_path / "out", record=str(repo / ITEM))) == 0
        )
        capsys.readouterr()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(f"```aicd\nrun: {tree} against {base}\n```\n"), record

    def test_refuses_a_file_both_runs_fail_beside_one_that_fails_once(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S13 of #1716: the first run fails F and N, the second N alone,
        and the base never had N. F reads `failing in one run of two`, N
        reads `new`, the base runs for N alone, and the gate fails. Under
        `--record` it appends no run block and the failed run's line for F
        alone (H2, D10)."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", f=(1,), n=(1, 2))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert f"  tests/test_f.py  {gate.gate_compare.ONE_OF_TWO}\n" in out
        assert "  tests/test_n.py  new\n" in out
        assert (keep / "suite-at-base.txt").is_file()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(
            "\n\n`tests/test_f.py` failing in one run of two, in a failed run at "
            f"{tree} against {base}\n"
        ), record
        assert "test_n.py" not in record

    def test_refuses_a_second_run_that_exits_0_and_cannot_show_the_file_passing(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S5 of #1716. The row's first part exits 0 once the counter file
        stands, so the second run here, and the base's, run no pytest and
        exit 0 with no record. The second run cannot show the file the first
        run failed passing, so the suite does not pass on it: the file goes
        to the base, which reads it `new?`, and the gate fails."""
        suite_alone(monkeypatch)
        counter = tmp_path / "count"
        fails_on_runs(repo, counter, once=(1,))
        probe = (
            f"{sys.executable} -c "
            f'"import os, sys; sys.exit(0 if os.path.exists({str(counter)!r}) else 1)"'
        )
        write(repo, "agentory/config.json", config_of(f"{probe} || {SUITE_ROW}"))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert f"  tests/test_once.py  {gate.gate_compare.NO_RECORD}\n" in out, out
        assert gate.gate_compare.ONE_OF_TWO + "\n" not in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_names_the_files_of_one_run_of_two_where_another_arm_fails(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """H1 of #1716: where the suite passed on its second run here and
        the chain arm failed, the failure form names no failing suite and
        names the file under `ONCE_HEADING` all the same. The run failed, so
        under `--record` the file's line is the failed run's (H2, D10)."""
        real = gate.gate_check.run

        def run(name, command, root, keep, shell=False, env=None):
            if name in (gate.gate_check.CHAIN_NAME, gate.gate_check.MODE_NAME):
                code = 1 if name == gate.gate_check.CHAIN_NAME else 0
                return gate.gate_check.Check(
                    name, code, "x\n", os.path.join(keep, f"{name}.txt")
                )
            return real(name, command, root, keep, shell=shell, env=env)

        monkeypatch.setattr(gate.gate_check, "run", run)
        fails_on_runs(repo, tmp_path / "count", once=(1,))
        record = str(repo / ITEM)
        assert gate.gate(namespace(repo, tmp_path / "out", record=record)) == 1
        out = capsys.readouterr().out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert not re.search(r"^  suite ", out, re.M), out
        assert (
            f"{gate.gate_report.ONCE_HEADING}\n  tests/test_once.py  {gate.gate_compare.ONE_OF_TWO}\n"
            in out
        )
        text = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert text.endswith(
            "\n\n`tests/test_once.py` failing in one run of two, in a failed run "
            f"at {short(repo, 'HEAD')} against {short(repo, 'base')}\n"
        ), text

    def test_refuses_a_suite_a_test_stopped_at_exit_0(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 of #883. The row exits 0 with a later test never run, and
        `pytest.exit()` writes an `end` line whose `stopped` names it. The
        suite fails, no `trail/gate.md` is written, and nothing runs at the
        base, because the record holds no failing file to compare. A test's
        `os._exit(0)`, which writes no `end` line, is
        `tests/skills/test_gate_record.py`'s
        `Test_read_record::test_refuses_a_session_a_test_ended_with_os_exit_0`."""
        suite_alone(monkeypatch)
        write(
            repo,
            "tests/test_stop.py",
            a_stop("pytest.exit('stopping here', returncode=0)"),
        )
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   feature @ ")
        assert re.search(r"^  suite +exit 0$", out, re.M), out
        assert f"  {NOT_PASSED_AT_EXIT_0}\n" in out
        assert f"  {gate.gate_report.UNENDED_HERE.format(count=1)}\n" in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        assert not (keep / "suite-at-base.txt").exists()

    def test_refuses_a_red_suite_an_act_after_the_run_loop_turned_to_exit_0(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 and S2 of #1301. A test fails, and a part of the row after
        pytest turns the row's exit into 0. The `end` line still reads exit 1,
        so the suite fails, its failing file is compared at the base, and no
        `trail/gate.md` is written. The base is `base`, which passes the
        file, so the line carries `new`, which fails the run (S3 of #1985; a
        base that fails the file too is recorded, which
        `test_accepts_a_red_session_behind_an_exit_of_0_where_the_base_fails_the_file_too`
        holds). The
        acts inside pytest that end a red session at 0, a late hook, an early
        one and `pytest_unconfigure`, are
        `tests/skills/test_gate_record.py`'s
        `Test_read_record::test_refuses_a_red_session_an_act_after_the_run_loop_turned_to_exit_0`."""
        suite_alone(monkeypatch)
        failing_here(repo)
        write(repo, "agentory/config.json", config_of(ROW_OR_INTERPRETER))
        keep = tmp_path / "out"
        ran = namespace(repo, keep, base="base", record=str(repo / ITEM))
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   feature @ "), out
        assert re.search(r"^  suite +exit 0$", out, re.M), out
        assert f"  {NOT_PASSED_AT_EXIT_0}\n" in out
        assert "  tests/test_two.py  new\n" in out
        assert "1 failed, 1 passed" in out
        assert gate.gate_report.UNENDED_HERE.format(count=1) not in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        assert (keep / "suite-at-base.txt").is_file()

    def recorded_block(self, repo):
        """The last run block of the work item's `trail/gate.md` and its
        reading, which refuses nothing."""
        text = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert found.refusals == [], text
        return text, found.blocks

    def test_accepts_a_red_session_behind_an_exit_of_0_where_the_base_fails_the_file_too(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 of #1985, over the case #1301 first held red: a test fails, a
        part of the row after pytest turns its exit into 0, and the base
        fails the file too. The run is recorded: exit 0, the passing form's
        head, a row for the file with the base's word, and an `on-base:` line.
        Seen red against the gate before #1985, which exited 1 and appended
        no block over the same run."""
        suite_alone(monkeypatch)
        failing_here(repo)
        write(repo, "agentory/config.json", config_of(ROW_OR_INTERPRETER))
        keep = tmp_path / "out"
        ran = namespace(repo, keep, base="red-base", record=str(repo / ITEM))
        assert gate.gate(ran) == 0
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE PASSED   feature @ "), out
        assert gate.gate_report.ON_BASE_HEADING in out
        assert "  tests/test_two.py  failing on base too\n" in out
        assert (keep / "suite-at-base.txt").is_file()
        text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE].value == "`tests/test_two.py`"
        assert chain.FIELDS.ON_BASE_BY_HAND not in run.fields
        assert "`tests/test_two.py` failing in one run of two" not in text

    def test_refuses_a_case_the_branch_added_to_a_file_the_base_fails(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S21 of #1985, round 1's finding 1. The base `red-base` fails
        `tests/test_two.py::test_two`, and the branch adds a failing case to
        the same file. The file reads `new`, the run exits 1 with no run
        block, and the report names the case. Seen red against the gate that
        compared files alone, which exited 0 and wrote ``on-base: `tests/test_two.py` ``."""
        suite_alone(monkeypatch)
        write(
            repo,
            "tests/test_two.py",
            FAILING_TEST + "\n\ndef test_branch_broke():\n    assert False\n",
        )
        ran = namespace(
            repo, tmp_path / "out", base="red-base", record=str(repo / ITEM)
        )
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   "), out
        assert "  tests/test_two.py  new\n" in out
        assert (
            gate.gate_report.NOT_AT_BASE.format(
                path="tests/test_two.py", case="tests/test_two.py::test_branch_broke"
            )
            in out
        ), out
        assert "tests/test_two.py::test_two\n" not in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    @pytest.mark.parametrize("layout", ["above", "added"], ids=str)
    def test_accepts_a_case_the_base_fails_where_pytests_rootdir_moves(
        self, repo, tmp_path, monkeypatch, capsys, layout
    ):
        """S21 of #1985, round 2's finding 1. The base `red-base` fails
        `tests/test_two.py::test_two`, and the branch keeps that case as it is.
        A `pytest.ini` above the worktree, or a `tests/pytest.ini` the branch
        adds, moves pytest's rootdir at `HEAD` and not in the gate's scratch
        worktree at the base, so a whole node id names the case two ways. The
        case is still the base's: the run is recorded with ``on-base:``. Seen
        red against the gate that compared whole node ids, which read the file
        `new` and exited 1."""
        suite_alone(monkeypatch)
        failing_here(repo)
        if layout == "above":
            write(repo.parent, "pytest.ini", "[pytest]\n")
        else:
            write(repo, "tests/pytest.ini", "[pytest]\n")
        ran = namespace(
            repo, tmp_path / "out", base="red-base", record=str(repo / ITEM)
        )
        assert gate.gate(ran) == 0, capsys.readouterr().out
        assert capsys.readouterr().out.startswith("BROAD GATE PASSED   ")
        _text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE].value == "`tests/test_two.py`"

    def test_refuses_a_case_only_the_first_run_failed_in_a_file_the_base_fails(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S21 of #1985: each run at `HEAD` counts. A case that fails in one
        run alone, inside a file the base fails, is compared with the
        base's record and found not held there, so the run fails where the
        same case in a file of its own would read `failing in one run of two`."""
        suite_alone(monkeypatch)
        counter = tmp_path / "count"
        fails_on_runs(repo, counter)
        write(
            repo,
            "tests/test_two.py",
            FAILING_TEST + "\n\nimport pathlib\n\n\ndef test_flaky():\n"
            f"    n = int(pathlib.Path({str(counter)!r}).read_text())\n"
            "    assert n != 1\n"
            "\n\ndef test_late():\n"
            f"    n = int(pathlib.Path({str(counter)!r}).read_text())\n"
            "    assert n != 2\n",
        )
        ran = namespace(
            repo, tmp_path / "out", base="red-base", record=str(repo / ITEM)
        )
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        assert "  tests/test_two.py  new\n" in out, out
        assert "tests/test_two.py::test_flaky" in out, out
        assert "tests/test_two.py::test_late" in out, out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_accepts_a_file_the_base_fails_beside_one_of_one_run_of_two(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S2 of #1985: the first run also failed a file the second run's
        record holds passing. The run is recorded as in S1, and the file's
        line stands below the block."""
        suite_alone(monkeypatch)
        failing_here(repo)
        fails_on_runs(repo, tmp_path / "count", once=(1,))
        keep = tmp_path / "out"
        ran = namespace(repo, keep, base="red-base", record=str(repo / ITEM))
        assert gate.gate(ran) == 0
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE PASSED   "), out
        assert f"  tests/test_once.py  {gate.gate_compare.ONE_OF_TWO}\n" in out
        # The suite row counts the second run, whose one file failed.
        assert "suite   + 1 failed . 2 passed\n" in out, out
        text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE].value == "`tests/test_two.py`"
        assert text.endswith("`tests/test_once.py` failing in one run of two\n"), text

    def test_refuses_a_file_the_branch_broke_whatever_is_named_by_hand(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S3 of #1985: the base passes the file, so it reads `new`; naming
        it changes nothing, and no block is appended."""
        suite_alone(monkeypatch)
        failing_here(repo)
        by_hand = ["tests/test_two.py"]
        ran = namespace(
            repo, tmp_path / "out", record=str(repo / ITEM), by_hand=by_hand
        )
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   "), out
        assert "  tests/test_two.py  new\n" in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_refuses_a_file_nothing_measured_until_it_is_named_by_hand(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S4 and S5 of #1985: the base fails another file and never collects
        this one, so it reads `new?`. Unnamed, the run fails and appends no
        block. Named, the run is recorded with an `on-base-by-hand:` line and
        no `on-base:` line."""
        suite_alone(monkeypatch)
        failing_here(repo)
        record = str(repo / ITEM)
        keep = tmp_path / "out"
        assert (
            gate.gate(namespace(repo, keep, base="red-elsewhere", record=record)) == 1
        )
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   "), out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        ran = namespace(
            repo,
            tmp_path / "out2",
            base="red-elsewhere",
            record=record,
            by_hand=["tests/test_two.py"],
        )
        assert gate.gate(ran) == 0
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE PASSED   "), out
        assert gate.gate_report.BY_HAND_HEADING in out
        assert "  tests/test_two.py  named by hand\n" in out
        _text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE_BY_HAND].value == "`tests/test_two.py`"
        assert chain.FIELDS.ON_BASE not in run.fields

    def test_accepts_both_lines_where_the_base_fails_one_file_and_one_is_named(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S5 of #1985: one file the base's record holds failing and one named
        by hand, each on its own line, in the one block."""
        suite_alone(monkeypatch)
        failing_here(repo)
        write(
            repo, "tests/test_three.py", FAILING_TEST.replace("test_two", "test_three")
        )
        ran = namespace(
            repo,
            tmp_path / "out",
            base="red-base",
            record=str(repo / ITEM),
            by_hand=["tests/test_three.py", "tests/test_one.py"],
        )
        assert gate.gate(ran) == 0
        _text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE].value == "`tests/test_two.py`"
        # S7: `test_one.py` passes here, so naming it adds nothing.
        assert run.fields[chain.FIELDS.ON_BASE_BY_HAND].value == "`tests/test_three.py`"

    def test_accepts_a_command_that_starts_no_pytest_only_over_the_files_named(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S6 of #1985: the command fails, leaves no record and prints a
        `FAILED` line, so no file is measured and no base is run. Unnamed the
        run exits 1; with the file named by hand it exits 0 and the block holds
        an `on-base-by-hand:` line alone."""
        suite_alone(monkeypatch)
        probe = (
            f'{sys.executable} -c "import sys; '
            "print('FAILED tests/x.py::t - boom'); sys.exit(1)\""
        )
        write(repo, "agentory/config.json", config_of(probe))
        record = str(repo / ITEM)
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=record)) == 1
        capsys.readouterr()
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        ran = namespace(repo, tmp_path / "out2", record=record, by_hand=["tests/x.py"])
        assert gate.gate(ran) == 0
        assert capsys.readouterr().out.startswith("BROAD GATE PASSED   ")
        assert not (tmp_path / "out2" / "suite-at-base.txt").exists()
        _text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert run.fields[chain.FIELDS.ON_BASE_BY_HAND].value == "`tests/x.py`"
        assert chain.FIELDS.ON_BASE not in run.fields

    def test_refuses_a_failure_the_command_did_not_name_a_file_for(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S6 of #1985: a `FAILED` line names a file the hand did not, so the
        run is not recorded though another file is named."""
        suite_alone(monkeypatch)
        probe = (
            f'{sys.executable} -c "import sys; '
            "print('FAILED tests/x.py::t - boom'); sys.exit(1)\""
        )
        write(repo, "agentory/config.json", config_of(probe))
        ran = namespace(
            repo, tmp_path / "out", record=str(repo / ITEM), by_hand=["tests/y.py"]
        )
        assert gate.gate(ran) == 1
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_leaves_a_run_that_passed_with_neither_line_whatever_is_named(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S7 of #1985: a passing command's block holds neither line."""
        suite_alone(monkeypatch)
        ran = namespace(
            repo, tmp_path / "out", record=str(repo / ITEM), by_hand=["tests/x.py"]
        )
        assert gate.gate(ran) == 0
        _text, blocks = self.recorded_block(repo)
        (run,) = blocks
        assert chain.FIELDS.ON_BASE not in run.fields
        assert chain.FIELDS.ON_BASE_BY_HAND not in run.fields

    def test_refuses_a_run_where_another_arm_fails_though_the_base_fails_the_file(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S8 of #1985: the chain arm fails beside a file the base fails too.
        The run fails and appends no block."""
        real = gate.gate_check.run

        def run(name, command, root, keep, shell=False, env=None):
            if name == gate.gate_check.CHAIN_NAME:
                return gate.gate_check.Check(
                    name, 1, "x\n", os.path.join(keep, f"{name}.txt")
                )
            return real(name, command, root, keep, shell=shell, env=env)

        monkeypatch.setattr(gate.gate_check, "run", run)
        failing_here(repo)
        ran = namespace(
            repo, tmp_path / "out", base="red-base", record=str(repo / ITEM)
        )
        assert gate.gate(ran) == 1
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_refuses_a_preflight_beside_a_file_named_by_hand(
        self, repo, tmp_path, capsys
    ):
        """S10 of #1985: a preflight runs no command, so no file can fail in
        it. The gate refuses with exit 2 in `main`, nothing run."""
        argv = [
            *args_for(repo, tmp_path / "out", "--preflight"),
            "--on-base-by-hand",
            "a.py",
        ]
        assert gate.main(argv) == 2
        captured = capsys.readouterr()
        assert gate.PREFLIGHT_BY_HAND in captured.err
        assert captured.out == ""
        assert not (tmp_path / "out").exists()

    def test_accepts_a_preflight_that_runs_no_row_and_writes_nothing(
        self, repo, tmp_path, capsys
    ):
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 0
        captured = capsys.readouterr()
        assert captured.out.startswith("PREFLIGHT PASSED   ")
        assert gate.PREFLIGHT_TAIL in captured.out
        assert gate.ROW_NOT_RUN in captured.err
        assert not (keep / "suite.txt").exists()
        assert (keep / "chain.txt").is_file()

    def test_refuses_a_preflight_where_a_verifying_round_is_owed(
        self, repo, tmp_path, capsys
    ):
        """#1620, S1 and S2: with no pull request, a branch whose last round
        record closes a finding `fixed` that no later record names fails the
        preflight, and the chain arm's quoted lines name the record and the
        verifying round owed. The broad run builds the same arms and skips
        only the command, so this case holds its chain arm too. Seen red
        against `chain_check.py` before #1620, whose `--inspecting` run judged
        no pull request and exited 0, so the preflight passed. The fix
        changes two files after the record's `target:`, so the commits after
        it are not small by count and the round is owed (#1725)."""
        write(
            repo,
            f"{ITEM}/routing.md",
            "| Axis | Answer |\n|---|---|\n"
            "| Review | through the review chain |\n"
            "| Destination | open the pull request |\n"
            "| Planning | the session |\n"
            "| Branch | feature |\n",
        )
        target = commit(repo, "routing")
        write(repo, "a", "the fix\n")
        write(repo, "b", "the fix's other half\n")
        fix = commit(repo, "the fix")
        write(
            repo,
            f"{ITEM}/trail/rounds/round-1.md",
            a_round(f"fixed {fix[:8]}").replace("abc1234", target),
        )
        commit(repo, "the round that read the fix")
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 1
        out = capsys.readouterr().out
        assert out.startswith("PREFLIGHT FAILED   "), out
        owed = [
            ln
            for ln in out.splitlines()
            if f"{ITEM}/trail/rounds/round-1.md:" in ln
            and "### 1." in ln
            and chain.VERIFYING_ROUND in ln
        ]
        assert len(owed) == 1, out

    def test_refuses_a_record_its_reader_refuses_in_the_preflight_and_the_broad_run(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S10 and S8 of #2042: a work item naming `feature` whose `gaps.md`
        the reader of `agentic unverified` refuses fails the preflight and the
        broad run alike, each form naming the records arm beside the record's
        line, and the preflight writes nothing. The suite, chain and mode arms
        are answered, so the records arm is the case's fact."""
        write(
            repo,
            f"{ITEM}/routing.md",
            "| Axis | Answer |\n|---|---|\n"
            "| Review | straight to the PR |\n"
            "| Destination | open the pull request |\n"
            "| Branch | feature |\n",
        )
        write(
            repo,
            f"{ITEM}/gaps.md",
            "# overview\n\n## Not verified\n\n"
            "```aicd\nunverified: 1\nitem: a\nanswerer: b\nstate: Open\n```\n",
        )
        commit(repo, "a memo its reader refuses")
        check = gate.gate_check
        arms_answered(monkeypatch, check.SUITE, check.CHAIN_NAME, check.MODE_NAME)
        ((line, why),) = (
            conftest.load_lib_module("gaps.py", "gaps_for_the_gate")
            .check_file(str(repo / ITEM / "gaps.md"))
            .errors
        )
        refused = f"{ITEM}/gaps.md:{line}: {why}"
        for preflight, head in ((True, "PREFLIGHT FAILED   "), (False, "BROAD GATE ")):
            keep = tmp_path / f"out-{preflight}"
            assert gate.gate(namespace(repo, keep, preflight=preflight)) == 1
            out = capsys.readouterr().out
            assert out.startswith(head), out
            lines = out.splitlines()
            at = [n for n, ln in enumerate(lines) if ln.strip() == refused]
            assert len(at) == 1, out
            # The arm's name heads its block, on the line above its first line.
            assert lines[at[0] - 1].split()[0] == check.RECORDS_NAME, out
        assert "BROAD GATE FAILED   " in out
        assert not (repo / ITEM / "trail").exists()

    def test_quotes_the_trailer_refusal_beside_more_notices_than_it_quotes(
        self, repo, tmp_path, capsys
    ):
        """#1739: a branch that declares no work item, with more commits
        reading `IADD-Routing: no work item` than the gate quotes lines, each
        a notice of the chain check, and one commit whose trailer names no
        declared work item, fails the preflight, and the chain arm's quoted
        lines hold that trailer's refusal. Seen red against `chain_check.py`
        before #1739, which printed every notice before the refusal, so the
        quote held notices alone."""
        identity = ["-c", "user.email=e@example.com", "-c", "user.name=e"]
        for n in range(gate.gate_check.QUOTED + 1):
            git(
                repo,
                *identity,
                "commit",
                "-q",
                "--allow-empty",
                "-m",
                f"chore: {n}",
                "-m",
                "IADD-Routing: no work item",
            )
        git(
            repo,
            *identity,
            "commit",
            "-q",
            "--allow-empty",
            "-m",
            "chore: the one",
            "-m",
            "IADD-Routing: no-such-item",
        )
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 1
        out = capsys.readouterr().out
        assert out.startswith("PREFLIGHT FAILED   "), out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert "no-such-item" in out, out

    @pytest.mark.parametrize("preflight", [True, False], ids=["preflight", "broad"])
    def test_refuses_a_file_past_the_file_length_limit_through_the_chain_arm(
        self, repo, tmp_path, monkeypatch, capsys, preflight
    ):
        """A3 of #1727: a tree holding a counted file past the `File length`
        key's limit that no exception names fails the preflight and the
        broad run, its failing form names the chain arm with the check's
        refusal of the file among the lines it quotes, no other arm fails,
        and no `trail/gate.md` is written. The broad run's suite is
        answered, since the fact is the chain arm's. Seen red with the
        check's call of `lib/file_length.py` taken out of its chain arm."""
        value = {"limit": 2, "paths": ["src/**"]}
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/long.py", "a\nb\nc\n")
        commit(repo, "a file past the limit")
        if not preflight:
            arms_answered(monkeypatch, gate.gate_check.SUITE)
        keep = tmp_path / "out"
        ran = namespace(repo, keep, record=None if preflight else str(repo / ITEM))
        ran.preflight = preflight
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        head = "PREFLIGHT FAILED   " if preflight else "BROAD GATE FAILED   "
        assert out.startswith(head), out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert not re.search(r"^  mode ", out, re.M), out
        refused = (
            "src/long.py:0  3 lines, past the `limit` of 2 that `File length` sets"
        )
        assert any(refused in line for line in out.splitlines()), out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    @pytest.mark.parametrize(
        ("preflight", "limit", "head", "code"),
        [
            (True, None, "PREFLIGHT PASSED   ", 0),
            (True, 3, "PREFLIGHT FAILED   ", 1),
            (False, None, "BROAD GATE PASSED   ", 0),
            (False, 3, "BROAD GATE FAILED   ", 1),
        ],
        ids=["preflight passed", "preflight failed", "broad passed", "broad failed"],
    )
    def test_names_each_file_the_change_grew_past_the_guide_in_every_form(
        self, repo, tmp_path, monkeypatch, capsys, preflight, limit, head, code
    ):
        """A5 of #1727: a file the branch grew past the `File length` key's
        guide is one line, with its count and the guide, in the preflight's
        passing and failing output and in the broad run's passing and
        failing report, the failing runs failing on the limit through the
        chain arm. The broad run that passes and records writes the `grew:`
        line into the run block it appends, and a run that fails writes no
        record. The broad run's suite is answered, since the fact is the
        reading's. Seen red against the gate before #1727, which printed no
        line for a grown file and took no `grew:` line."""
        value = {"guide": 2, "paths": ["src/**"]}
        if limit:
            value["limit"] = limit
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/long.py", "a\nb\nc\nd\n")
        commit(repo, "a file the branch grew past the guide")
        if not preflight:
            arms_answered(monkeypatch, gate.gate_check.SUITE)
        record = None if preflight else str(repo / ITEM)
        ran = namespace(repo, tmp_path / "out", record=record, preflight=preflight)
        assert gate.gate(ran) == code
        out = capsys.readouterr().out
        assert out.startswith(head), out
        said = gate.gate_report.GREW_LINE.format(guide=2, path="`src/long.py`", count=4)
        assert said in out.splitlines(), out
        written = repo / ITEM / "trail" / "gate.md"
        if head.startswith("BROAD GATE PASSED"):
            tree, base = short(repo, "HEAD"), short(repo, "base")
            run = f"run: {tree} against {base}\ngrew: past 2: `src/long.py` 4\n"
            assert run in written.read_text(encoding="utf-8")
        else:
            assert not written.exists()

    def test_names_no_file_where_none_grew_past_the_guide(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """A5 of #1727: where the reading names no file grown past the
        guide, the report holds no line for one and the run block no
        `grew:` line. Seen red with the reading's test of the guide turned
        to take every count, where the file under the guide was named."""
        value = {"guide": 10, "paths": ["src/**"]}
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/short.py", "a\nb\nc\n")
        commit(repo, "a file under the guide")
        arms_answered(monkeypatch, gate.gate_check.SUITE)
        ran = namespace(repo, tmp_path / "out", record=str(repo / ITEM))
        assert gate.gate(ran) == 0
        out = capsys.readouterr().out
        assert "src/short.py" not in out, out
        written = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert "grew:" not in written, written

    def test_refuses_a_preflight_with_a_record(self, repo, tmp_path):
        with pytest.raises(gate.gate_pieces.Refused) as said:
            gate.gate(
                namespace(repo, tmp_path, record=str(repo / ITEM), preflight=True)
            )
        assert str(said.value) == gate.PREFLIGHT_RECORD

    @pytest.mark.parametrize(
        ("config", "said", "cmd_exe"),
        [
            (config_of(None), "has no `Broad gate` key", False),
            (
                config_of(f"`{SUITE_ROW}`"),
                "is the whole command wrapped in backticks",
                False,
            ),
            (
                config_of(OLD_KEY),
                "starts a command name in a directory with `/`: `bin/test`",
                True,
            ),
        ],
        ids=["no-row", "wrapped-row", "cmd-exe-row"],
    )
    def test_refuses_a_row_it_cannot_run_and_runs_nothing(
        self, repo, tmp_path, monkeypatch, config, said, cmd_exe
    ):
        """The `cmd-exe-row` row is #1577's: the gate asks `cmd_exe_reads`
        with this machine's platform, patched here to answer `cmd.exe`, and
        asks about `bin/` in the repository it gates, from a working
        directory that holds no `bin/`."""
        if cmd_exe:
            monkeypatch.setattr(gate.gate_key, "cmd_exe_reads", lambda *_: True)
            (repo / "bin").mkdir(exist_ok=True)
            monkeypatch.chdir(tmp_path)
        write(repo, "agentory/config.json", config)
        keep = tmp_path / "out"
        with pytest.raises(gate.gate_pieces.Refused, match=said):
            gate.gate(namespace(repo, keep))
        assert not keep.exists()

    def test_refuses_a_base_that_does_not_resolve(self, repo, tmp_path):
        with pytest.raises(
            gate.gate_pieces.Refused, match="--base nowhere does not resolve"
        ):
            gate.gate(namespace(repo, tmp_path / "out", base="nowhere"))

    def test_refuses_to_read_a_git_that_did_not_answer_as_no_repository(
        self, repo, tmp_path, monkeypatch
    ):
        """#1573: a git past `lib/gitcmd.py#TIMEOUT` for the repository's top
        raises the runner's `Unrun`, which `main` writes as the refusal, and
        is not `Refused` as a root outside any repository. Seen red with
        `lib/optin.py#repo_root` asked in place of `toplevel`."""
        asked = unanswered(monkeypatch, "rev-parse", "--show-toplevel")
        with pytest.raises(gate.gate_pieces.gitcmd_module().Unrun) as raised:
            gate.gate(namespace(repo, tmp_path / "out"))
        assert raised.value.line == past_the_bound(asked[0])

    def test_refuses_a_root_that_is_no_repository_or_not_opted_in(self, tmp_path):
        with pytest.raises(
            gate.gate_pieces.Refused, match="is not in a git repository"
        ):
            gate.gate(namespace(tmp_path, tmp_path / "out"))
        git(tmp_path, "init", "-q")

        # The refusal names the two places `optin.home_paths` gives under the
        # repository git resolves, the shared one and then the local one.
        top = os.path.realpath(str(tmp_path))
        said = re.escape(
            "has no agentory/ root at either place a root lives "
            f"(`{os.path.join(top, 'agentory')}`, "
            f"`{os.path.join(top, '.git', 'agentory')}`, its "
            "README.md opening with the marker)"
        )
        with pytest.raises(gate.gate_pieces.Refused, match=said):
            gate.gate(namespace(tmp_path, tmp_path / "out"))
        # An `agentory/` with no marker is the project's own and no root, and the
        # refusal names the same two places (#1651).
        write(tmp_path, "agentory/config.json", config_of("bin/test -q"))
        with pytest.raises(gate.gate_pieces.Refused, match=said):
            gate.gate(namespace(tmp_path, tmp_path / "out"))


CONFIG = config_json(("Mode", "shared"), ("Broad gate", f"{sys.executable} -c pass"))


@pytest.fixture(scope="module")
def _clearable_template(tmp_path_factory):
    """A repository on `feature`, one commit ahead of `base`, on which every
    arm passes; built once. A run of the gate with no `--record` writes
    nothing into it, so a case that only runs the gate reads it as it
    stands, and `clearable` copies it for a case that writes."""
    repo = tmp_path_factory.mktemp("clearable") / "repo"
    history(
        repo,
        (
            "base",
            None,
            {
                "src/service.py": "def handler(x):\n    return x + 1\n",
                "agentory/config.json": CONFIG,
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{ITEM}/gaps.md": OVERVIEW,
            },
        ),
        ("feature", "base", {"src/service.py": "def handler(x):\n    return x + 2\n"}),
        head="feature",
    )
    return repo


@pytest.fixture
def clearable(tmp_path, _clearable_template):
    """A copy of `_clearable_template` for the case to write into."""
    repo = tmp_path / "repo"
    shutil.copytree(_clearable_template, repo)
    return repo


def run_gate(repo, keep, base="base", script=GATE):
    return subprocess.run(
        [
            sys.executable,
            str(script),
            "--base",
            base,
            "--root",
            str(repo),
            "--shape",
            "--keep-output",
            str(keep),
        ],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        env=clean_env(),
    )


@pytest.fixture(scope="module")
def a_cleared_run(tmp_path_factory, _clearable_template):
    """One run of the shipped gate over `_clearable_template`, started as a
    person starts it, read by the cases that only read what it printed."""
    return run_gate(_clearable_template, tmp_path_factory.mktemp("cleared") / "out")


def gated(repo, keep, capsys):
    """`main` run in this process over REPO against `base`, as `run_gate`
    runs the script; its exit code, stdout and stderr."""
    code = gate.main(args_for(repo, keep, "--shape"))
    said = capsys.readouterr()
    return code, said.out, said.err


FIXTURE_WORKFLOW = """\
name: hygiene

on:
  pull_request:

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: a declared review chain has the round record it claimed
        run: true
      - name: the milestone this release claims is the work it carries, and a patch carries no feat
        run: |
          if [ "${{ github.base_ref }}" != "main" ]; then
            echo "not a release"; exit 0
          fi
      - name: both READMEs move together
        run: true
"""


def with_workflow(repo):
    """The fixture, given a hygiene workflow whose `release` job runs three
    named steps, one of them only on a pull request into `main`, in its
    working tree, where the gate would read it if it read one."""
    write(repo, ".github/workflows/hygiene.yml", FIXTURE_WORKFLOW)
    return repo


# The panel of a run, as it has stood release to release.
# `gate` joined it in 0.15.1 (#475), and since #666 it prints only where the
# copy that ran is not the one invoked, so a run handed no `copy` has none.
# #666 also moved the ref from `from` to the row under `base` (`""`), and the
# row's exit code from `row` to the row under `suite` — which this fixture's
# empty output, carrying no pytest counts, does not have. No row here is
# about a workflow: #1483 took the `CI also` row off with the gate's copy of
# the plugin's `release` steps, and the gate reads no workflow. #717 took
# `chain` off, because a drawn panel is green by construction and its title
# already said its exit was 0. #832's S5a, the owner's design of 2026-10-07,
# put it back with a `✓`, and the base's ref beside its commit on one row.
# #944 took the `ledger` row off with the ledger, and #975 the title row, when
# the rows became the gate's printed report and no stamp's.
HISTORICAL_ROWS = (
    "tree",
    "base",
    "suite",
    "chain",
)


class Test_main:
    def test_accepts_the_trees_own_copy_with_the_same_arguments(self, repo, tmp_path):
        stub = "import sys\nprint('STUB GATE RAN', sys.argv[1:])\nsys.exit(3)\n"
        write(repo, gate.gate_copy.GATE_REL, stub)
        out = subprocess.run(
            [sys.executable, str(ROOT / TARGET), *args_for(repo, tmp_path, "--x")],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            env=clean_env(),
        )
        assert out.returncode == 3
        assert "STUB GATE RAN" in out.stdout and "'--x'" in out.stdout
        assert f"agentic gate: {repo} ships its own gate; running" in out.stderr

    def test_refuses_to_leave_the_invoked_path_for_a_check_to_read(
        self, tmp_path, monkeypatch, capsys
    ):
        git(tmp_path, "init", "-q")
        monkeypatch.setenv(gate.INVOKED_AS_VAR, "/somewhere/broad_gate.py")
        assert gate.main(["--base", "base", "--root", str(tmp_path)]) == 2
        assert gate.INVOKED_AS_VAR not in os.environ
        err = capsys.readouterr().err
        assert f"agentic gate: gate {os.path.realpath(ROOT / TARGET)} (plugin " in err

    @pytest.mark.parametrize(
        "words",
        [
            ("rev-parse", "--show-toplevel"),
            ("rev-parse", "--short", "HEAD"),
            ("check-ref-format", "--branch"),
        ],
        ids=["toplevel", "head", "base"],
    )
    def test_refuses_a_git_that_did_not_answer_in_one_line(
        self, repo, tmp_path, monkeypatch, capsys, words
    ):
        """#1573: a git command past `lib/gitcmd.py#TIMEOUT`, asked for the
        repository's top, for HEAD or while the base resolves, is the gate's
        refusal at 2 in the runner's one line, and a git that hung is not
        read as no repository. Seen red against `broad_gate.py` before
        #1573, which raised `subprocess.TimeoutExpired` out of `main`."""
        asked = unanswered(monkeypatch, *words)
        assert gate.main(args_for(repo, tmp_path / "out")) == 2
        err = capsys.readouterr().err
        assert err.endswith(f"agentic gate: {past_the_bound(asked[0])}\n"), err
        assert len(asked) == 1 and "not in a git repository" not in err

    def test_refuses_a_copy_without_the_git_helper_in_a_sentence(self, tmp_path):
        """#1283, round 1's finding 1. The gate builds every git command with
        `lib/gitcmd.py#argv`, and `main` asks git for the root before
        anything runs. A copy whose `stamp.py` loads and whose plugin
        holds no helper exits 2 with the loader's sentence, not 1 in a
        traceback, which reads as a gate that ran and failed. The copy holds
        `lib/console.py`, which the gate loads at import since #1575, and
        whose load needs no helper."""
        scripts = tmp_path / "plugin" / "skills" / "verify" / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy(ROOT / TARGET, scripts / "broad_gate.py")
        for part in PARTS:
            shutil.copy(ROOT / TARGET.replace("broad_gate", f"gate_{part}"), scripts)
        (tmp_path / "plugin" / "lib").mkdir()
        for name in ("sibling.py", "console.py"):
            shutil.copy(ROOT / "lib" / name, tmp_path / "plugin" / "lib")
        write(scripts, "stamp.py", "def is_utf8(stream):\n    return True\n")
        keep = tmp_path / "out"
        out = subprocess.run(
            [
                sys.executable,
                str(scripts / "broad_gate.py"),
                "--base",
                "x",
                "--keep-output",
                str(keep),
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            cwd=tmp_path,
        )
        assert out.returncode == 2, out.stderr
        helper = tmp_path / "plugin" / "lib" / "gitcmd.py"
        assert gate.sibling.MISSING.format(path=str(helper)) in out.stderr
        assert "Traceback" not in out.stderr and not keep.exists()

    def test_refuses_a_copy_without_its_chain_check_before_any_arm(
        self, tmp_path, _clearable_template
    ):
        """#1575 S6. The chain arm passes `chain_check.py#INSPECTING`, and the
        gate loads the check for it before the first arm runs. A copy of the
        plugin without the check, run over the fixture branch every arm
        passes, exits 2 with the loader's sentence naming it, and runs no
        arm, so no arm's output is kept. Seen red against the gate before
        #1575, which ran the suite and failed the chain arm at exit 1."""
        plugin = tmp_path / "plugin"
        for part in ("lib", "skills", ".claude-plugin"):
            shutil.copytree(
                ROOT / part,
                plugin / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        check = plugin / "skills" / "code-review" / "scripts" / "chain_check.py"
        check.unlink()
        keep = tmp_path / "out"
        out = run_gate(_clearable_template, keep, script=plugin / TARGET)
        assert out.returncode == 2, out.stdout + out.stderr
        assert gate.sibling.MISSING.format(path=str(check)) in out.stderr
        assert "Traceback" not in out.stderr and not keep.exists()

    def test_accepts_the_command_a_person_types(self):
        wrapper = ROOT / "bin" / "agentic"
        command = (
            [
                os.environ.get("COMSPEC", "cmd.exe"),
                "/c",
                f"{wrapper}.cmd",
                "gate",
                "--help",
            ]
            if os.name == "nt"
            else [str(wrapper), "gate", "--help"]
        )
        out = subprocess.run(
            command,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        assert out.returncode == 0, out.stderr
        assert out.stdout.startswith("usage: agentic gate")

    def test_the_description_names_no_round_as_the_moment_alone(self):
        """#1710: `agentic gate --help` opened with a run "after the rounds
        settle", so a person whose work item has no round read no moment
        there. It names the build and any rounds (contract rule 14)."""
        out = subprocess.run(
            [sys.executable, str(ROOT / TARGET), "--help"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        assert out.returncode == 0, out.stderr
        shown = " ".join(out.stdout.split())
        assert (
            "The one broad run, once the build and any review rounds have ended"
            in shown
        )

    def test_the_fixture_branch_passes(self, a_cleared_run):
        """The other cases' starting point: every arm passes on the fixture, so a
        refusal below is the one thing each case changed."""
        result = a_cleared_run
        assert result.returncode == 0, result.stdout + result.stderr
        assert result.stdout.startswith("BROAD GATE PASSED   "), result.stdout

    def test_a_malformed_sprite_leaves_the_verdict_and_the_report_as_they_were(
        self, tmp_path, _clearable_template, a_cleared_run
    ):
        """#1582 S1. The gate draws nothing, so the disc's mark sprite is no
        input of its verdict: a copy of the plugin whose `stamp-mark.txt` is
        cut to one line passes the fixture branch and prints the report the
        shipped gate prints over it in `a_cleared_run`. It exited 2 before,
        because loading `stamp.py` read the sprite and refused it."""
        plugin = tmp_path / "plugin"
        for part in ("lib", "skills", ".claude-plugin"):
            shutil.copytree(
                ROOT / part,
                plugin / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        copy = plugin / TARGET
        sprite = copy.parent / "stamp-mark.txt"
        first = sprite.read_text(encoding="utf-8").split("\n")[0]
        sprite.write_text(first + "\n", encoding="utf-8")
        cut = run_gate(_clearable_template, tmp_path / "cut", script=copy)
        shipped = a_cleared_run
        assert shipped.returncode == 0, shipped.stdout + shipped.stderr
        assert cut.returncode == 0, cut.stdout + cut.stderr
        assert cut.stdout == shipped.stdout

    def test_a_mode_row_that_disagrees_with_the_folder_fails_the_gate(
        self, clearable, tmp_path, monkeypatch, capsys
    ):
        """A3's behavioural half for the other arm #468 added. `agentory/config.json`
        says the root lives under the git directory and the root is committed in
        the tree, which is the one direction of that disagreement CI can ever
        reach — and the gate said nothing about it until this arm existed. The
        key is written in the working tree, which the mode arm reads, and the
        chain arm is answered for the case.

        Red against the gate as it stood: this fixture passed green."""
        arms_answered(monkeypatch, gate.gate_check.CHAIN_NAME)
        write(
            clearable,
            "agentory/config.json",
            CONFIG.replace('"Mode": "shared"', '"Mode": "local"'),
        )
        code, out, err = gated(clearable, tmp_path / "out", capsys)
        assert code == 1, out + err
        assert out.startswith("BROAD GATE FAILED   "), out
        assert gate.gate_check.MODE_NAME in out, (
            f"the failure form does not name the `{gate.gate_check.MODE_NAME}` arm:\n{out}"
        )

    def test_a_workflow_with_a_release_job_leaves_the_run_as_it_was(
        self, clearable, tmp_path, monkeypatch, capsys
    ):
        """#1483's S3, the issue's third *Done when*. The gate reads no
        workflow, so a repository whose `hygiene.yml` holds a `release` job is
        gated as one with none: its report carries `HISTORICAL_ROWS` and its
        stderr names neither the workflow, nor the job, nor a step of it.

        Seen red against the gate that kept a copy of the plugin's `release`
        steps, which printed a `CI also` row and a line counting the steps for
        this fixture. The searched names are the job as that line spelled it,
        the workflow's path and the fixture's step names, never a bare
        `release`, which a checkout under a `release/` directory carries
        (#499). The chain and mode arms are answered for the case: what an
        arm prints goes to its kept file, so stderr and the report are the
        gate's own, and the copy #1483 removed was the gate's."""
        arms_answered(
            monkeypatch, gate.gate_check.CHAIN_NAME, gate.gate_check.MODE_NAME
        )
        code, out, err = gated(with_workflow(clearable), tmp_path / "out", capsys)
        assert code == 0, out + err
        steps = re.findall(r"^\s*- name: (.+)$", FIXTURE_WORKFLOW, re.M)
        assert steps, "the fixture names no step"
        for names_the_workflow in (
            os.path.join(".github", "workflows", "hygiene.yml"),
            "`release`",
            *steps,
        ):
            assert names_the_workflow not in err, (
                f"the gate names {names_the_workflow!r} for a repository whose "
                f"workflow it does not read:\n{err}"
            )
        # The report's rows as the run printed them under its head line: each
        # label padded to the stamp's width, a branch's row and a blank one
        # carrying none.
        _head, *rows = out.splitlines()
        labels = tuple(
            label
            for label in (row[: stamp.LABEL_WIDTH].strip() for row in rows)
            if label
        )
        assert labels == HISTORICAL_ROWS, (
            f"the report of a run over a workflow is not the report it was: {labels}"
        )


test_census = census_case(TARGET)
