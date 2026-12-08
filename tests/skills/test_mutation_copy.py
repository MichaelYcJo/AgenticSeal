"""`skills/verify/scripts/mutation_copy.py`, one class per function: the copy
of a mutation run's original and the start's decision of the copies ended
runs left (#1863). The run's own use of it, the signals and the real kill,
stand in `tests/skills/test_mutation_check.py`."""

import json
import os
import pathlib
import subprocess

import conftest
import pytest
from conftest import census_case, git_repo, load_module

TARGET = "skills/verify/scripts/mutation_copy.py"

ROOT = pathlib.Path(conftest.ROOT)
mod = load_module(ROOT / TARGET, "mutation_copy_under_test")

ORIGINAL = b"VALUE = 1\nOTHER = 1\n"
MUTANT = b"VALUE = 2\nOTHER = 1\n"


def a_target(directory, name="target.py", data=ORIGINAL):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / name
    path.write_bytes(data)
    return path


def left_by_an_ended_run(target, original=ORIGINAL, mutants=(MUTANT,), holds=MUTANT):
    """What a killed run leaves: the copy, its lock released by the process's
    end, and the target holding `holds`. Returns the copy's path."""
    copy = mod.Copy.create(str(target), original, [mod.sha256(m) for m in mutants])
    target.write_bytes(holds)
    copy.kept = True
    copy.end()
    return copy.path


def git_dir(where):
    done = subprocess.run(
        ["git", "-C", str(where), "rev-parse", "--absolute-git-dir"],
        check=True,
        capture_output=True,
        encoding="utf-8",
    )
    return done.stdout.strip()


class Test_copy_path:
    def test_accepts_a_target_in_a_work_tree_and_names_a_copy_under_its_git_directory(
        self, tmp_path
    ):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        expected = os.path.join(
            git_dir(repo),
            "agentic-mutate",
            mod.sha256(os.path.realpath(target).encode("utf-8")) + ".copy",
        )
        assert mod.copy_path(str(target)) == expected

    def test_accepts_a_symlink_and_names_the_copy_of_the_real_path(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        link = repo / "link.py"
        try:
            link.symlink_to(target)
        except OSError:
            pytest.skip("the platform refuses a symlink")
        assert mod.copy_path(str(link)) == mod.copy_path(str(target))

    def test_accepts_a_target_no_work_tree_holds_and_names_a_copy_beside_it(
        self, tmp_path
    ):
        target = a_target(tmp_path / "plain")
        assert mod.git_directory(str(tmp_path / "plain")) is None
        assert (
            mod.copy_path(str(target)) == os.path.realpath(target) + ".agentic-mutate"
        )

    def test_refuses_to_name_one_place_for_two_worktrees_of_one_clone(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        subprocess.run(
            ["git", "-C", str(repo), "worktree", "add", "-q", str(tmp_path / "wt")],
            check=True,
            capture_output=True,
        )
        first = a_target(repo)
        second = a_target(tmp_path / "wt")
        assert os.path.dirname(mod.copy_path(str(first))) != os.path.dirname(
            mod.copy_path(str(second))
        )


class Test_Copy:
    def test_accepts_a_target_and_writes_one_json_line_then_the_originals_bytes(
        self, tmp_path
    ):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = mod.Copy.create(str(target), ORIGINAL, [mod.sha256(MUTANT)])
        try:
            with open(copy.path, "rb") as f:
                first, newline, rest = f.read().partition(b"\n")
            assert newline == b"\n" and rest == ORIGINAL
            assert json.loads(first) == {
                "format": 1,
                "target": os.path.realpath(target),
                "original": mod.sha256(ORIGINAL),
                "mutants": [mod.sha256(MUTANT)],
            }
            assert copy.original_bytes() == ORIGINAL
        finally:
            copy.end()

    def test_accepts_a_target_and_holds_a_lock_a_second_handle_cannot_take_until_it_ends(
        self, tmp_path
    ):
        target = a_target(tmp_path)
        copy = mod.Copy.create(str(target), ORIGINAL, [])
        with open(copy.path, "r+b") as other:
            assert mod._lock(other) is False
        copy.kept = True
        copy.end()
        with open(copy.path, "r+b") as other:
            assert mod._lock(other) is True, "a kept copy still holds its lock"

    def test_refuses_a_second_create_on_the_same_target(self, tmp_path):
        target = a_target(tmp_path)
        copy = mod.Copy.create(str(target), ORIGINAL, [])
        try:
            with pytest.raises(mod.Unwritable) as raised:
                mod.Copy.create(str(target), ORIGINAL, [])
            assert copy.path in str(raised.value)
        finally:
            copy.end()

    def test_accepts_an_end_that_removes_the_copy_and_keeps_a_kept_one(self, tmp_path):
        target = a_target(tmp_path)
        copy = mod.Copy.create(str(target), ORIGINAL, [])
        copy.end()
        assert not os.path.exists(copy.path)
        kept = mod.Copy.create(str(target), ORIGINAL, [])
        kept.kept = True
        kept.end()
        assert os.path.exists(kept.path)
        kept.end()


class Test_start:
    def test_accepts_a_target_holding_a_mutant_the_copy_names_and_restores_it(
        self, tmp_path
    ):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        lines, refused = mod.start(str(a_target(repo, "other.py")))
        assert refused is False
        assert target.read_bytes() == ORIGINAL
        assert not os.path.exists(copy)
        (line,) = lines
        assert line.startswith("restored:"), line
        assert os.path.realpath(target) in line and copy in line, line

    def test_accepts_a_target_holding_the_original_and_writes_nothing(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target, holds=ORIGINAL)
        os.utime(target, ns=(1_000_000_000, 1_000_000_000))
        lines, refused = mod.start(str(target))
        assert (lines, refused) == ([], False)
        assert not os.path.exists(copy)
        assert os.stat(target).st_mtime_ns == 1_000_000_000, (
            "the start wrote the target"
        )

    @pytest.mark.parametrize("holds", [b"VALUE = 3\n", None], ids=["edited", "gone"])
    def test_refuses_a_target_holding_neither_and_leaves_every_target_alone(
        self, tmp_path, holds
    ):
        repo = git_repo(tmp_path / "repo")
        odd = a_target(repo, "odd.py")
        copy = left_by_an_ended_run(odd, holds=holds or MUTANT)
        if holds is None:
            odd.unlink()
        fine = a_target(repo, "fine.py")
        fine_copy = left_by_an_ended_run(fine)
        lines, refused = mod.start(str(fine))
        assert refused is True
        assert os.path.exists(copy) and os.path.exists(fine_copy)
        assert fine.read_bytes() == MUTANT, "a target was written beside a refusal"
        text = "\n".join(lines)
        assert copy in text and os.path.realpath(odd) in text, text
        assert "follow" in text and "first line" in text, text

    def test_refuses_a_copy_whose_first_line_is_cut(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        with open(copy, "wb") as f:
            f.write(b'{"format":1,"target"')
        lines, refused = mod.start(str(target))
        assert refused is True and os.path.exists(copy)
        assert copy in "\n".join(lines)
        assert target.read_bytes() == MUTANT

    def test_refuses_a_format_it_does_not_know(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        with open(copy, "rb") as f:
            first, _, rest = f.read().partition(b"\n")
        newer = json.loads(first)
        newer["format"] = 2
        with open(copy, "wb") as f:
            f.write(json.dumps(newer).encode("utf-8") + b"\n" + rest)
        lines, refused = mod.start(str(target))
        assert refused is True and os.path.exists(copy)
        assert "format" in "\n".join(lines)
        assert target.read_bytes() == MUTANT

    def test_refuses_a_first_line_that_is_json_and_no_object(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        with open(copy, "wb") as f:
            f.write(b"[1, 2]\n" + ORIGINAL)
        lines, refused = mod.start(str(target))
        assert refused is True and os.path.exists(copy)
        assert copy in "\n".join(lines)
        assert target.read_bytes() == MUTANT

    def test_refuses_a_restore_whose_bytes_do_not_match_what_the_copy_names(
        self, tmp_path
    ):
        target = a_target(tmp_path)
        meta = {"target": str(target), "original": "0" * 64}
        line = mod._restore("a.copy", None, meta, ORIGINAL)
        assert "was not restored" in line and "a.copy" in line, line
        meta["original"] = mod.sha256(ORIGINAL)
        assert mod._restore("a.copy", None, meta, ORIGINAL) == ""

    def test_refuses_a_copy_whose_bytes_are_not_the_original_it_names(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        with open(copy, "ab") as f:
            f.write(b"tampered")
        _lines, refused = mod.start(str(target))
        assert refused is True and os.path.exists(copy)
        assert target.read_bytes() == MUTANT, (
            "a tampered copy was written over the target"
        )

    def test_a_copy_a_live_run_holds_is_refused_for_its_target_and_skipped_for_others(
        self, tmp_path
    ):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        other = a_target(repo, "other.py")
        live = mod.Copy.create(str(target), ORIGINAL, [])
        try:
            lines, refused = mod.start(str(target))
            assert refused is True and "in progress" in "\n".join(lines)
            assert mod.start(str(other)) == ([], False)
            assert os.path.exists(live.path)
        finally:
            live.end()

    def test_a_start_in_another_worktree_does_not_see_the_copy(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        subprocess.run(
            ["git", "-C", str(repo), "worktree", "add", "-q", str(tmp_path / "wt")],
            check=True,
            capture_output=True,
        )
        target = a_target(repo)
        copy = left_by_an_ended_run(target)
        elsewhere = a_target(tmp_path / "wt")
        assert mod.start(str(elsewhere)) == ([], False)
        assert os.path.exists(copy) and target.read_bytes() == MUTANT
        mod.start(str(target))
        assert target.read_bytes() == ORIGINAL

    def test_a_copy_beside_a_target_in_no_work_tree_is_decided_by_a_start_on_that_target(
        self, tmp_path
    ):
        plain = tmp_path / "plain"
        target = a_target(plain)
        other = a_target(plain, "other.py")
        copy = left_by_an_ended_run(target)
        assert copy == os.path.realpath(target) + ".agentic-mutate"
        assert mod.start(str(other)) == ([], False)
        assert os.path.exists(copy) and target.read_bytes() == MUTANT
        lines, refused = mod.start(str(target))
        assert refused is False and lines and lines[0].startswith("restored:")
        assert target.read_bytes() == ORIGINAL and not os.path.exists(copy)


test_census = census_case(TARGET)
