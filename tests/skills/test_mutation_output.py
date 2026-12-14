"""`skills/verify/scripts/mutation_output.py`, one class per function: the
directory `agentic mutate --out` keeps each mutant's output in (#1968). The
call's own use of it, what it prints and what it leaves after an end that
cuts a batch, stands in `tests/skills/test_mutation_check.py`."""

import os
import pathlib

import conftest
import pytest
from conftest import census_case, load_module

TARGET = "skills/verify/scripts/mutation_output.py"

ROOT = pathlib.Path(conftest.ROOT)
mod = load_module(ROOT / TARGET, "mutation_output_under_test")


class Test_prepare:
    def test_accepts_an_absent_directory_and_makes_it_with_its_parents(self, tmp_path):
        directory = tmp_path / "a" / "b" / "out"
        mod.prepare(str(directory))
        assert directory.is_dir()
        assert list(directory.iterdir()) == []

    def test_accepts_a_directory_that_holds_other_files(self, tmp_path):
        (tmp_path / "notes.txt").write_text("kept", encoding="utf-8")
        (tmp_path / "mutant-01.txt").write_text("kept", encoding="utf-8")
        (tmp_path / "mutant-1.log").write_text("kept", encoding="utf-8")
        mod.prepare(str(tmp_path))
        assert sorted(p.name for p in tmp_path.iterdir()) == [
            "mutant-01.txt",
            "mutant-1.log",
            "notes.txt",
        ]

    def test_refuses_a_path_that_stands_as_a_file(self, tmp_path):
        path = tmp_path / "out"
        path.write_text("a file", encoding="utf-8")
        with pytest.raises(mod.Unusable, match="other than a directory"):
            mod.prepare(str(path))
        assert path.read_text(encoding="utf-8") == "a file"

    def test_refuses_a_directory_that_cannot_be_made(self, tmp_path):
        blocker = tmp_path / "blocker"
        blocker.write_text("a file", encoding="utf-8")
        with pytest.raises(mod.Unusable, match="cannot be made"):
            mod.prepare(str(blocker / "out"))

    @pytest.mark.skipif(
        os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0),
        reason="a mode bit binds a user that is not root, on POSIX",
    )
    def test_refuses_a_directory_that_cannot_be_written(self, tmp_path):
        directory = tmp_path / "out"
        directory.mkdir()
        directory.chmod(0o500)
        try:
            with pytest.raises(mod.Unusable, match="cannot be written"):
                mod.prepare(str(directory))
        finally:
            directory.chmod(0o700)
        assert list(directory.iterdir()) == []

    @pytest.mark.parametrize("name", ["mutant-1.txt", "mutant-12.txt"])
    def test_refuses_a_directory_that_holds_a_file_of_the_form(self, tmp_path, name):
        """A call of fewer mutants would leave the earlier call's file of a
        higher number standing, and it would read as this call's."""
        (tmp_path / name).write_text("an earlier call's", encoding="utf-8")
        with pytest.raises(mod.Unusable, match=name):
            mod.prepare(str(tmp_path))
        assert (tmp_path / name).read_text(encoding="utf-8") == "an earlier call's"

    def test_leaves_no_probe_behind_in_a_directory_it_accepts(self, tmp_path):
        mod.prepare(str(tmp_path))
        assert list(tmp_path.iterdir()) == []

    def test_reads_a_relative_path_from_the_directory_the_call_starts_in(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.chdir(tmp_path)
        mod.prepare("here")
        assert (tmp_path / "here").is_dir()


class Test_write:
    def test_accepts_the_line_then_the_whole_output_in_a_file_named_for_the_number(
        self, tmp_path
    ):
        path = mod.write(str(tmp_path), 3, "mutant 3: red (exit 1, 0.1s)", "FAILED x\n")
        assert path == str(tmp_path / "mutant-3.txt")
        assert (tmp_path / "mutant-3.txt").read_bytes() == (
            b"mutant 3: red (exit 1, 0.1s)\nFAILED x\n"
        )

    def test_accepts_an_empty_output_and_a_number_of_two_digits(self, tmp_path):
        mod.write(str(tmp_path), 10, "mutant 10: SURVIVED (0.1s)", "")
        assert (tmp_path / "mutant-10.txt").read_bytes() == (
            b"mutant 10: SURVIVED (0.1s)\n"
        )

    def test_accepts_text_a_console_could_not_encode_as_utf8_unchanged(self, tmp_path):
        mod.write(str(tmp_path), 1, "line", "✓ café\r\nnext\n")
        assert (tmp_path / "mutant-1.txt").read_bytes() == (
            "line\n✓ café\r\nnext\n".encode()
        )

    def test_raises_the_error_of_a_file_it_cannot_write(self, tmp_path):
        with pytest.raises(OSError):
            mod.write(str(tmp_path / "absent"), 1, "line", "out")


test_census = census_case(TARGET)
