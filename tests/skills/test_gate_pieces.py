"""`skills/verify/scripts/gate_pieces.py`, one class per function. The module
holds what every part of the gate shares. None of its units had a case of its
own in `tests/skills/test_broad_gate.py`, where `main` and `gate` ran them,
so the cases here are the ones the mutation table of #1751's phase 2 asked
for where the gate's cases killed a break that these did not."""

import os
import pathlib

import conftest
import pytest
from conftest import census_case, git, load_module

TARGET = "skills/verify/scripts/gate_pieces.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_pieces_under_test")


class Test_module:
    def test_the_plugin_root_holds_the_files_the_paths_name(self):
        assert os.path.samefile(gate.PLUGIN, ROOT)
        for rel in (gate.STAMP, gate.OPTIN):
            assert os.path.isfile(os.path.join(gate.PLUGIN, *rel.split("/"))), rel


class Test_Refused:
    def test_accepts_a_refusal_as_an_exception_a_part_can_raise_and_main_can_catch(
        self,
    ):
        with pytest.raises(gate.Refused, match="nothing ran") as raised:
            raise gate.Refused("agentic gate: nothing ran")
        assert isinstance(raised.value, Exception)

    def test_refuses_to_pass_as_an_exit_or_an_interrupt(self):
        assert not issubclass(gate.Refused, (SystemExit, KeyboardInterrupt))


class Test_stamp_module:
    def test_accepts_stamp_py_loaded_once(self):
        loaded = gate.stamp_module()
        assert os.path.samefile(loaded.__file__, ROOT / gate.STAMP)
        assert gate.stamp_module() is loaded

    def test_refuses_an_absent_file_with_the_loaders_exit_2(self, monkeypatch, capsys):
        monkeypatch.setattr(gate, "STAMP", "skills/verify/scripts/absent_stamp.py")
        with pytest.raises(SystemExit) as raised:
            gate.stamp_module()
        assert raised.value.code == 2
        assert "absent_stamp.py" in capsys.readouterr().err


class Test_gitcmd_module:
    def test_accepts_lib_gitcmd_py(self):
        loaded = gate.gitcmd_module()
        assert os.path.samefile(loaded.__file__, ROOT / "lib" / "gitcmd.py")

    def test_refuses_to_load_a_second_copy(self):
        assert gate.gitcmd_module() is gate.gitcmd_module()


class Test_git:
    def test_accepts_the_stdout_of_a_call_that_exited_0(self, tmp_path):
        git(tmp_path, "init", "-q")
        assert gate.git(str(tmp_path), "rev-parse", "--is-inside-work-tree") == (
            "true\n"
        )

    def test_refuses_a_call_that_exited_non_zero_as_none(self, tmp_path):
        assert gate.git(str(tmp_path), "rev-parse", "--is-inside-work-tree") is None


test_census = census_case(TARGET)
