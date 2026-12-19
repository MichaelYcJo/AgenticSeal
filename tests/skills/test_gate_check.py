"""`skills/verify/scripts/gate_check.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 2 moved the
units with them. Two cases of `Test_run` read `gate_key.py` before they read
`run`: each asserts what `run` returned and what it kept, so each stands
here."""

import os
import pathlib
import shlex
import stat
import sys

import conftest
import pytest
from conftest import (
    census_case,
    load_module,
)
from test_gate_key import HOME

TARGET = "skills/verify/scripts/gate_check.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_check_under_test")

gate_key = load_module(
    ROOT / "skills/verify/scripts/gate_key.py", "gate_key_beside_gate_check"
)


class Test_module:
    def test_the_report_names_each_check_by_one_word(self):
        names = (gate.SUITE, gate.CHAIN_NAME, gate.MODE_NAME, gate.RECORDS_NAME)
        assert names == ("suite", "chain", "mode", "records")


class Test_Check:
    def test_accepts_a_zero_exit_as_passed_and_quotes_its_lines(self):
        check = gate.Check("x", 0, "a\n\n  \nb  \n", "/k/x.txt")
        assert not check.failed
        assert check.first_lines() == ["a", "b"]

    def test_refuses_a_nonzero_exit_as_passed(self):
        assert gate.Check("x", 3, "", "/k").failed


class Test_run:
    def test_accepts_the_command_as_the_first_line_of_the_kept_file(self, tmp_path):
        command = [sys.executable, "-c", "print('x')"]
        check = gate.run("x", command, str(tmp_path), str(tmp_path))
        kept = pathlib.Path(check.path).read_text(encoding="utf-8").splitlines()
        assert kept[0] == "$ " + shlex.join(command)

    def test_accepts_a_command_and_keeps_both_streams_and_the_exit(self, tmp_path):
        code = "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)"
        check = gate.run(
            "x", [sys.executable, "-c", code], str(tmp_path), str(tmp_path)
        )
        assert (check.code, check.text.split()) == (3, ["out", "err"])
        kept = pathlib.Path(check.path).read_text(encoding="utf-8").splitlines()
        assert kept[1:3] == ["exit 3", ""]

    def test_refuses_the_row_only_under_cmd_exe_and_runs_it_on_the_real_platform(
        self, tmp_path
    ):
        """A fixture with the pair `bin/probe` (sh) and `bin/probe.cmd`, run
        through the real shell of whatever machine this is. Where the shell is
        `cmd.exe`, `bin/probe` is refused naming `bin\\probe`, and `bin\\probe`
        runs under `cmd` and resolves to `bin\\probe.cmd`; only CI's
        `windows-latest` leg runs that half. Elsewhere `bin/probe` is not
        refused and runs under `sh`."""
        repo = tmp_path / "repo"
        (repo / "bin").mkdir(parents=True)
        probe = repo / "bin" / "probe"
        probe.write_text("#!/bin/sh\necho probe ran under sh\n", encoding="utf-8")
        probe.chmod(probe.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        (repo / "bin" / "probe.cmd").write_text(
            "@echo probe ran under cmd\r\n", encoding="utf-8"
        )
        keep = tmp_path / "keep"
        keep.mkdir()
        said = gate_key.not_as_written(HOME, "bin/probe", str(repo))
        if gate_key.cmd_exe_reads():
            assert said is not None and "cmd.exe runs `bin\\probe`" in said, said
            row, under = "bin\\probe", "cmd"
        else:
            assert said is None, said
            row, under = "bin/probe", "sh"
        check = gate.run("suite", row, str(repo), str(keep), shell=True)
        kept = (keep / "suite.txt").read_text(encoding="utf-8")
        assert check.code == 0, kept
        assert f"probe ran under {under}" in check.text, kept
        assert f"probe ran under {under}" in kept, kept

    def test_a_switch_against_a_program_runs_on_the_real_platform(self, tmp_path):
        """#596. `where/q cmd`, a program that ships with Windows with a switch
        written straight against it, from a root with no `where` directory, is
        not refused, and run through `run(..., shell=True)` it exits 0: `/q`
        prints nothing and `where` finds `cmd`. Only CI's `windows-latest` leg
        executes it; elsewhere the shell is not `cmd.exe` and the row means
        nothing there."""
        repo = tmp_path / "repo"
        (repo / "bin").mkdir(parents=True)
        if not gate_key.cmd_exe_reads():
            # On Windows this case exists to run, and a skip there would let the
            # leg's green say nothing: so it fails instead, and a pass on
            # `windows-latest` means it ran.
            assert os.name != "nt", (
                "this is Windows and the shell the gate hands the row to is not "
                "cmd.exe, so the case cannot run the row under cmd.exe"
            )
            pytest.skip("the shell here is not cmd.exe")
        keep = tmp_path / "keep"
        keep.mkdir()
        row = "where/q cmd"
        assert gate_key.not_as_written(HOME, row, str(repo)) is None
        check = gate.run("suite", row, str(repo), str(keep), shell=True)
        kept = (keep / "suite.txt").read_text(encoding="utf-8")
        assert check.code == 0, kept


test_census = census_case(TARGET)
