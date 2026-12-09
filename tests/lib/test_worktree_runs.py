"""`lib/worktree_runs.py`: the work items of the other worktrees of a clone
whose run the orchestrator answered and that has not ended (#1905 S4 to S6,
S12). The hook's cases in `tests/hooks/test_ask_under_automation.py` run it on
the real path."""

import os

from conftest import (
    census_case,
    declare_automation,
    git,
    git_repo,
    load_lib_module,
)

TARGET = "lib/worktree_runs.py"

worktree_runs = load_lib_module("worktree_runs.py", "agentic_worktree_runs")

ITEM = "1780000000-a-work-item"
BRANCH = "feature/x"
LINE = "Answered 2026-12-09 by the orchestrator, before the first edit."


def run_in_other_worktree(tmp_path, answer="yes", line=LINE):
    """A repository on its default branch and a linked worktree on BRANCH
    that holds ITEM's `routing.md` with LINE under its table; the pair."""
    repo = git_repo(tmp_path / "repo")
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", "-b", BRANCH, str(linked))
    path = declare_automation(linked / "agentory", answer, BRANCH, ITEM)
    if line is not None:
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n" + line + "\n")
    return repo, linked


def never_ended(_item, _where):
    return False


def test_lists_the_run_of_the_other_worktree_and_not_its_own(tmp_path):
    """The worktree the call stands in is read by the worktree's reading, so
    the other worktree is the one listed, with its branch and path."""
    repo, linked = run_in_other_worktree(tmp_path)
    runs, unread = worktree_runs.other_runs(str(repo), never_ended)
    assert runs == [(ITEM, BRANCH, os.path.normpath(str(linked)))], runs
    assert unread == []
    assert worktree_runs.other_runs(str(linked), never_ended) == ([], [])


def test_a_work_item_of_another_branch_is_not_the_worktrees_run(tmp_path):
    """The directory of a released item stays in the tree: a worktree
    reads only the item whose `routing.md` names the branch it has checked
    out. Seen red with the branch comparison removed."""
    repo, linked = run_in_other_worktree(tmp_path)
    path = declare_automation(linked / "agentory", "yes", "feature/released", "1779-r")
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n" + LINE + "\n")
    runs, _unread = worktree_runs.other_runs(str(repo), never_ended)
    assert [name for name, *_ in runs] == [ITEM], runs


def test_a_run_that_has_ended_is_left_out(tmp_path):
    """`ended` answers true for the item's directory and worktree: S6."""
    repo, _linked = run_in_other_worktree(tmp_path)
    assert worktree_runs.other_runs(str(repo), lambda *_: True) == ([], [])


def test_a_row_that_reads_no_is_left_out(tmp_path):
    """S5: the person chose a run that may stop to ask."""
    repo, _linked = run_in_other_worktree(tmp_path, answer="no")
    assert worktree_runs.other_runs(str(repo), never_ended) == ([], [])


def test_an_absent_row_is_kept_as_a_yes_is(tmp_path):
    """The worktree's reading keeps an absent row, so this one does."""
    repo, _linked = run_in_other_worktree(tmp_path, answer=None)
    runs, _unread = worktree_runs.other_runs(str(repo), never_ended)
    assert [name for name, *_ in runs] == [ITEM]


def test_a_line_in_another_spelling_is_named_and_the_item_left_out(tmp_path):
    """S4: another `<who>`, the case changed or a stop left off holds the
    item out of `runs`; the line that names the orchestrator is in `unread`."""
    near = "Answered 2026-12-09 by the Orchestrator, before the first edit."
    repo, linked = run_in_other_worktree(tmp_path, line=near)
    runs, unread = worktree_runs.other_runs(str(repo), never_ended)
    assert runs == []
    assert unread == [(ITEM, os.path.normpath(str(linked)), near)], unread


def test_no_line_a_line_twice_or_another_answerer_is_no_answer(tmp_path):
    """S4: none, two of them, or `by the person` is read as not answered by
    the orchestrator, and the last two name nothing as unread unless the line
    names the orchestrator in another spelling."""
    for line in (None, LINE + "\n\n" + LINE, "Answered 2026-12-09 by the person, x."):
        repo, _linked = run_in_other_worktree(tmp_path / str(hash(line)), line=line)
        assert worktree_runs.other_runs(str(repo), never_ended)[0] == [], line


def test_a_worktree_whose_directory_is_gone_is_skipped(tmp_path):
    """S12: git still lists it, its directory is not there, so it is
    skipped and a worktree still standing is read."""
    repo, linked = run_in_other_worktree(tmp_path)
    second = tmp_path / "second"
    git(repo, "worktree", "add", "-q", "-b", "feature/y", str(second))
    declare_automation(second / "agentory", "yes", "feature/y", "1780000001-b")
    with open(
        second / "agentory/threads/1780000001-b/routing.md", "a", encoding="utf-8"
    ) as f:
        f.write("\n" + LINE + "\n")
    import shutil

    shutil.rmtree(linked)
    runs, _unread = worktree_runs.other_runs(str(repo), never_ended)
    assert [name for name, *_ in runs] == ["1780000001-b"], runs


def test_git_that_lists_nothing_gives_nothing(tmp_path):
    """S12: a directory outside any repository."""
    assert worktree_runs.other_runs(str(tmp_path), never_ended) == ([], [])
    assert worktree_runs.worktrees(str(tmp_path)) == []


test_census = census_case(TARGET)
