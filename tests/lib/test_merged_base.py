"""`lib/merged_base.py`, the base a reader in a checkout reads a cleared
inspection against, one class per function (#1856).

Each case runs `second_parent` over a repository git built in the case:
`main`, then `feature/x` cut from it, and the merges the case needs.
`tests/hooks/test_ask_under_automation.py` and
`tests/skills/test_run_path.py` run the same base through the hook and the
drawing.
"""

import pytest
from conftest import (
    census_case,
    commit_everything,
    git,
    git_out,
    git_repo,
    load_lib_module,
    write,
)

TARGET = "lib/merged_base.py"

base_of = load_lib_module("merged_base.py", "merged_base_under_test")


@pytest.fixture
def forked(tmp_path):
    """A repository whose `main` holds `f.txt` and whose `feature/x`,
    checked out, holds a commit of its own; its root."""
    d = git_repo(tmp_path / "r")
    git_out(d, "branch", "-m", "main")
    git_out(d, "switch", "-q", "-c", "feature/x")
    write(d, "own.txt", "the branch's\n")
    commit_everything(d, "the branch")
    return d


def base_moves(root, name="g.txt"):
    """`main` gains a commit that adds NAME, and `feature/x` is checked out
    again; the commit."""
    git_out(root, "switch", "-q", "main")
    write(root, name, "the base's own\n")
    moved = commit_everything(root, "the base moves")
    git_out(root, "switch", "-q", "feature/x")
    return moved


class Test_second_parent:
    def test_accepts_the_second_parent_of_the_newest_merge(self, forked):
        """S5, H2: a merge of a base that moved gives the commit the base
        stood at when it was merged in, which is not the base's tip once the
        base moves again. Seen red with the third id replaced by the
        second, which named the branch's own parent, and with `--merges`
        dropped, which named the commit after the merge."""
        first = base_moves(forked)
        git_out(forked, "merge", "-q", "--no-edit", "main")
        base_moves(forked, "h.txt")
        write(forked, "after.txt", "after the merge\n")
        commit_everything(forked, "a commit after the merge")
        assert base_of.second_parent(str(forked)) == first

    def test_accepts_the_newest_of_two_merges(self, forked):
        """H2: with two merges on the first-parent line, the base is the
        second parent of the newer one."""
        base_moves(forked)
        git_out(forked, "merge", "-q", "--no-edit", "main")
        second = base_moves(forked, "h.txt")
        git_out(forked, "merge", "-q", "--no-edit", "main")
        assert base_of.second_parent(str(forked)) == second

    def test_refuses_to_name_a_base_where_the_line_holds_no_merge(self, forked):
        """H2: a branch with no merge on its first-parent line gives none,
        so a reader falls back on the inspection's own base. Seen red with
        `--merges` dropped from the command, which named a commit of the
        line that is no merge."""
        assert base_of.second_parent(str(forked)) is None

    def test_refuses_to_name_a_base_where_git_exits_non_zero(self, tmp_path):
        """H2: a directory that is no checkout gives none and raises
        nothing, as a repository with no commit does."""
        plain = tmp_path / "plain"
        plain.mkdir()
        assert base_of.second_parent(str(plain)) is None
        empty = tmp_path / "empty"
        empty.mkdir()
        git(empty, "init", "-q")
        assert base_of.second_parent(str(empty)) is None


test_census = census_case(TARGET)
