"""`skills/implement/scripts/close_row.py`, `agentic close-row`, one class
per function.

A case builds a git repository under its `tmp_path` whose HEAD holds one
work item's closing memo, stands in it, and runs the command's `main` over a
command that appends a mark to a file outside the repository, so a case can
tell that the command ran and how often. A closed row is read back through
the memo's reader, `lib/gaps.py#check_text`, and through the records arm's
read of a closed row, `gate_records.py#closings`, so a row is judged by the
readers that read it (#2053, S8 to S13 of its design).
"""

import os
import pathlib
import shlex
import subprocess
import sys

import conftest
import pytest
from conftest import census_case, commit_everything, git_out, git_repo, load_module

TARGET = "skills/implement/scripts/close_row.py"

ROOT = pathlib.Path(conftest.ROOT)
CLOSE = load_module(ROOT / TARGET, "close_row_under_test")
GATE = load_module(ROOT / "skills/verify/scripts/gate_records.py", "close_row_gate")
R = GATE.readers()

ITEM = "agentory/threads/1-item"

MEMO = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n"
    "| Item | Who must answer |\n|---|---|\n"
    "| S1 on the real path | before the preflight |\n"
    "| S2 on the real path | before the preflight |\n"
    "| closed S3 | recorded in `routing.md` |\n\n"
    "## Not done\n\nnothing\n"
)
# The command each case runs: it appends `x` to the file the environment
# variable `MARK` names, so the file's text counts the runs.
MARKS = [sys.executable, "-c", "import os; open(os.environ['MARK'], 'a').write('x')"]


@pytest.fixture(autouse=True)
def no_home(monkeypatch):
    """No case's paths stand under this machine's home directory unless the
    case says so: the interpreter a case runs may, and the refusal of S12
    is held by its own case."""
    monkeypatch.setattr(CLOSE.MACHINE, "home", lambda expanded=None, path=None: [])


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A repository under TMP_PATH whose HEAD holds the work item's memo and
    its routing record, stood in, with `MARK` naming a file outside it."""
    top = git_repo(tmp_path / "repo")
    item = top / ITEM
    item.mkdir(parents=True)
    (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
    (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
    commit_everything(top, "the memo")
    monkeypatch.chdir(top)
    monkeypatch.setenv("MARK", str(tmp_path / "mark"))
    return top


def runs(tmp_path):
    """How many times the command ran: the marks in the file `MARK` names."""
    mark = tmp_path / "mark"
    return len(mark.read_text(encoding="utf-8")) if mark.exists() else 0


def run(top, capsys, *argv, row="S1 on the real path", command=None):
    """`(exit code, memo text after, stdout, stderr)` of the command over the
    work item of TOP, closing the row ROW on COMMAND, `MARKS` by default."""
    words = MARKS if command is None else command
    code = CLOSE.main([str(top / ITEM), "--row", row, *argv, "--", *words])
    out = capsys.readouterr()
    memo = (top / ITEM / "gaps.md").read_bytes().decode("utf-8")
    return code, memo, out.out, out.err


def head(top):
    return git_out(top, "rev-parse", "HEAD")


def clone_of(top, clone):
    """CLONE, a `git clone --no-local` of TOP with an identity to commit by."""
    git_out(top, "clone", "-q", "--no-local", str(top), str(clone))
    git_out(clone, "config", "user.email", "t@t.example")
    git_out(clone, "config", "user.name", "t")
    return clone


def closed(item, cell):
    """The memo's line of the row ITEM closed with the second cell CELL."""
    return f"| closed {item} | {cell} |"


def ran(words, commit, tail=""):
    """The second cell the command writes for WORDS at COMMIT."""
    return f"ran `{shlex.join(words)}` at `{commit}`: exit 0{tail}"


class Test_main:
    def test_accepts_a_run_that_exits_0_and_closes_its_row_as_h3_gives_it(
        self, repo, tmp_path, capsys
    ):
        """S8: the command ran once; the row's Item cell is `closed ` and the
        item as it stood, its second cell the opening `ran` with the command
        and the commit HEAD names, then `: exit 0`; every other line of the
        memo is as it was; the arm passes the row."""
        commit = head(repo)
        code, memo, out, err = run(repo, capsys)
        assert (code, err, runs(tmp_path)) == (0, "", 1)
        line = closed("S1 on the real path", ran(MARKS, commit))
        assert memo == MEMO.replace(
            "| S1 on the real path | before the preflight |", line
        )
        assert out == (
            f"agentic close-row: closed the row at line 7 of {repo / ITEM / 'gaps.md'}\n"
        )
        found = GATE.closings(R, str(repo), str(repo / ITEM), ITEM)
        assert found == []

    def test_accepts_a_change_inside_the_work_items_directory(
        self, repo, tmp_path, capsys
    ):
        """A14 of the plan: the records of the work item are let stand
        changed, so rows close one after another with no commit between."""
        assert run(repo, capsys)[0] == 0
        (repo / ITEM / "trail.md").write_text("new\n", encoding="utf-8")
        code, memo, _out, err = run(repo, capsys, row="S2")
        assert (code, err, runs(tmp_path)) == (0, "", 2)
        assert "| closed S2 on the real path | ran `" in memo

    @pytest.mark.parametrize(
        "row, said",
        [
            ("S9", "no open row of `"),
            ("on the real path", "the open rows of `"),
            ("S3", "no open row of `"),
        ],
        ids=["no row", "two rows", "a closed row"],
    )
    def test_refuses_a_text_no_open_row_or_more_than_one_holds(
        self, repo, tmp_path, capsys, row, said
    ):
        """S9: the command is not run, the memo is unchanged, one line names
        the cause, and the exit code is 1. A closed row holds no text the
        command reads."""
        code, memo, _out, err = run(repo, capsys, row=row)
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert err.startswith("agentic close-row: " + said), err
        if row == "on the real path":
            assert "at lines 7, 8 each hold" in err

    def test_refuses_a_memo_its_reader_refuses(self, repo, tmp_path, capsys):
        """S9: a memo whose table holds a row of three cells."""
        bad = MEMO.replace("| S2 on the real path |", "| S2 | on the real path |")
        (repo / ITEM / "gaps.md").write_text(bad, encoding="utf-8", newline="")
        code, memo, _out, err = run(repo, capsys)
        assert (code, memo, runs(tmp_path)) == (1, bad, 0)
        assert "gaps.md`:8: 3 cells, expected 2" in err

    @pytest.mark.parametrize(
        "change, named",
        [
            (
                lambda top: (top / "f.txt").write_text("two\n", encoding="utf-8"),
                "`f.txt`",
            ),
            (
                lambda top: (top / "new.txt").write_text("x\n", encoding="utf-8"),
                "`new.txt`",
            ),
            (
                lambda top: git_out(top, "mv", "f.txt", f"{ITEM}/f.txt"),
                "`f.txt`",
            ),
        ],
        ids=["a changed file", "an untracked file", "a rename into the item"],
    )
    def test_refuses_a_tree_changed_outside_the_work_items_directory(
        self, repo, tmp_path, capsys, change, named
    ):
        """S9, A14: a path `git status --porcelain` names outside the work
        item's directory, the source of a rename among them."""
        change(repo)
        code, memo, _out, err = run(repo, capsys)
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "outside the work item's directory `agentory/threads/1-item`" in err
        assert named in err

    @pytest.mark.parametrize(
        "words",
        [["echo", "`date`"], ["echo", "a\nb"], ["echo", "a\rb"]],
        ids=["a backtick", "a line break", "a carriage return"],
    )
    def test_refuses_a_command_a_cell_cannot_hold(self, repo, tmp_path, capsys, words):
        """S9: the command's text holds a backtick or a line break."""
        code, memo, _out, err = run(repo, capsys, command=[*MARKS, *words])
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "a cell cannot hold the command" in err
        assert err.endswith(", so the row was not closed\n")

    def test_accepts_a_pipe_written_escaped_in_the_row(self, repo, tmp_path, capsys):
        """Phase 1's constraint: a `|` would split the row, so it is written
        `\\|`, and the reader gives the command back with the pipe."""
        words = [*MARKS, "a|b"]
        code, memo, _out, err = run(repo, capsys, command=words)
        assert (code, err, runs(tmp_path)) == (0, "", 1)
        cell = ran(words, head(repo))
        assert closed("S1 on the real path", cell.replace("|", "\\|")) in memo
        _open, rows, _errors = R.gaps.check_text(memo)
        assert (7, "S1 on the real path", cell) in rows
        assert R.closed.read(cell).command == shlex.join(words)

    def test_refuses_a_command_whose_row_does_not_read_back(
        self, repo, tmp_path, capsys
    ):
        """S9: a `\\|` in the command lands as `\\\\|`, which the table's
        reader reads as no row, so the new row does not read back."""
        code, memo, _out, err = run(repo, capsys, command=[*MARKS, "a\\|b"])
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "does not return the closed row as written" in err
        assert "the reader says at line 7: a line inside the table" in err

    def test_closes_a_row_whose_first_word_looks_like_closed_with_the_word_kept(
        self, repo, tmp_path, capsys
    ):
        """The `left to the build` row of the plan: an open row whose first
        word is `Closed:` keeps it in its item, and reads closed after."""
        text = MEMO.replace("| S1 on the real path |", "| Closed: S1 |")
        (repo / ITEM / "gaps.md").write_text(text, encoding="utf-8", newline="")
        commit_everything(repo, "near")
        code, memo, _out, err = run(repo, capsys, row="Closed: S1")
        assert (code, err) == (0, "")
        assert closed("Closed: S1", ran(MARKS, head(repo))) in memo
        _open, rows, _errors = R.gaps.check_text(memo)
        assert rows[0][:2] == (7, "Closed: S1")

    def test_refuses_a_working_directory_outside_the_repository_and_scratch(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """S9: the working directory stands outside both."""
        elsewhere = tmp_path / "elsewhere"
        elsewhere.mkdir()
        monkeypatch.chdir(elsewhere)
        code, memo, _out, err = run(repo, capsys)
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "stands outside both the repository and the directory" in err

    def test_writes_the_repository_and_the_scratch_directory_as_their_marks(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """S12: in the command's text and in the working directory, the
        repository's top is `<root>` and the scratch directory `<scratch>`,
        and a working directory other than the top follows `, in `."""
        scratch = tmp_path / "scratch"
        (scratch / "clone").mkdir(parents=True)
        monkeypatch.chdir(scratch / "clone")
        words = [*MARKS, f"{repo.as_posix()}/f.txt", f"{scratch.as_posix()}/out.txt"]
        code, memo, _out, err = run(
            repo, capsys, "--scratch", str(scratch), command=words
        )
        assert (code, err) == (0, "")
        cell = (
            f"ran `{shlex.join(MARKS)} <root>/f.txt <scratch>/out.txt` at "
            f"`{head(repo)}`: exit 0, in `<scratch>/clone`"
        )
        assert closed("S1 on the real path", cell) in memo
        assert str(tmp_path) not in memo

    @pytest.mark.parametrize("stale", ["behind", "changed", "ahead", "merged"])
    def test_refuses_a_run_from_a_clone_whose_head_or_tree_is_not_the_checkouts(
        self, repo, tmp_path, capsys, monkeypatch, stale
    ):
        """Rounds 1 and 2, the finding of each on a clone under `--scratch`:
        one commit behind the checkout, at its HEAD with a file it does not
        hold, with a commit of its own, or holding a merge of its own, it is
        a tree the cell's commit does not name. The command is not run, the
        memo is unchanged, and the line names both commits or the change."""
        scratch = tmp_path / "scratch"
        clone = clone_of(repo, scratch / "clone")
        if stale == "behind":
            (repo / "g.txt").write_text("g\n", encoding="utf-8")
            commit_everything(repo, "ahead")
        elif stale == "changed":
            (clone / "probe.txt").write_text("p\n", encoding="utf-8")
        elif stale == "ahead":
            (clone / "probe.txt").write_text("p\n", encoding="utf-8")
            commit_everything(clone, "a commit of the clone's own")
        else:
            git_out(clone, "checkout", "-q", "-b", "side")
            (clone / "side.txt").write_text("s\n", encoding="utf-8")
            commit_everything(clone, "a side branch")
            git_out(clone, "checkout", "-q", "-")
            git_out(clone, "merge", "-q", "--no-ff", "-m", "merged", "side")
        monkeypatch.chdir(clone)
        code, memo, _out, err = run(repo, capsys, "--scratch", str(scratch))
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "closes through `agentic close-row --taken-at" in err
        if stale == "changed":
            assert (
                "the work tree the working directory stands in holds changes: `probe.txt`"
                in err
            )
        else:
            assert head(clone) != head(repo)
            assert (
                f"whose HEAD names `{head(clone)}` while the work item's HEAD names "
                f"`{head(repo)}`" in err
            )

    def test_accepts_a_run_from_a_clone_at_the_checkouts_head(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """A clean clone at the checkout's HEAD read the tree the cell's
        commit names."""
        scratch = tmp_path / "scratch"
        clone = clone_of(repo, scratch / "clone")
        monkeypatch.chdir(clone)
        code, memo, _out, err = run(repo, capsys, "--scratch", str(scratch))
        assert (code, err, runs(tmp_path)) == (0, "", 1)
        cell = ran(MARKS, head(repo), ", in `<scratch>/clone`")
        assert closed("S1 on the real path", cell) in memo

    def test_refuses_a_run_from_a_work_tree_of_another_repository(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """Round 2's correction of H3: the command asks no tree which
        repository it belongs to, so another repository's tree, whose HEAD
        is not the checkout's, is refused, and its run closes through `--taken-at`."""
        scratch = tmp_path / "scratch"
        other = git_repo(scratch / "other")
        # `git_repo` makes one commit from fixed content, which two calls in
        # one second name alike; another commit keeps the two apart.
        (other / "o.txt").write_text("o\n", encoding="utf-8")
        commit_everything(other, "another repository")
        monkeypatch.chdir(other)
        code, memo, _out, err = run(repo, capsys, "--scratch", str(scratch))
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert (
            f"whose HEAD names `{head(other)}` while the work item's HEAD names "
            f"`{head(repo)}`" in err
        )
        assert "closes through `agentic close-row --taken-at" in err

    def test_refuses_a_run_from_a_work_tree_whose_head_names_no_commit(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """Round 2's correction of H3: a work tree whose HEAD names no
        commit is refused, as any HEAD that is not the checkout's is."""
        scratch = tmp_path / "scratch"
        unborn = scratch / "unborn"
        unborn.mkdir(parents=True)
        git_out(unborn, "init", "-q")
        monkeypatch.chdir(unborn)
        code, memo, _out, err = run(repo, capsys, "--scratch", str(scratch))
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert (
            "the work tree the working directory stands in names no commit at HEAD"
            in err
        )
        assert "closes through `agentic close-row --taken-at" in err

    def test_refuses_a_run_from_a_work_tree_git_gives_no_status_of(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """A clone at the checkout's HEAD whose index git cannot read gives
        no status, so whether its tree holds a change is not read, and the
        run is refused."""
        scratch = tmp_path / "scratch"
        clone = clone_of(repo, scratch / "clone")
        (clone / ".git" / "index").write_bytes(b"not an index")
        monkeypatch.chdir(clone)
        code, memo, _out, err = run(repo, capsys, "--scratch", str(scratch))
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "git gave no status of the tree (" in err

    def test_refuses_a_checkout_git_gives_no_status_of(self, repo, tmp_path, capsys):
        """S9: where git cannot read the checkout's index, whether its tree
        holds a change outside the work item's directory is not read, and
        the run is refused."""
        (repo / ".git" / "index").write_bytes(b"not an index")
        code, memo, _out, err = run(repo, capsys)
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "git gave no status of the tree (" in err

    def test_refuses_a_run_that_moves_the_head_of_the_work_tree_it_starts_in(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """Round 2, finding 1: a run from a clone at the checkout's HEAD
        that commits in the clone read no one commit; the memo is unchanged,
        and the line names the clone's two commits."""
        scratch = tmp_path / "scratch"
        clone = clone_of(repo, scratch / "clone")
        before = head(clone)
        monkeypatch.chdir(clone)
        words = ["git", "commit", "--allow-empty", "-qm", "moved by the run"]
        code, memo, _out, err = run(
            repo, capsys, "--scratch", str(scratch), command=words
        )
        assert (code, memo, head(repo)) == (1, MEMO, before)
        assert (
            f"the work tree the run started in named `{before}` at HEAD before the "
            f"run and `{head(clone)}` after it" in err
        )

    def test_refuses_a_run_after_which_the_work_tree_it_starts_in_names_no_commit(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """A run that takes away the branch the clone's HEAD names leaves no
        commit of that tree to compare, and the row stays open."""
        scratch = tmp_path / "scratch"
        clone = clone_of(repo, scratch / "clone")
        monkeypatch.chdir(clone)
        words = ["git", "update-ref", "-d", "HEAD"]
        code, memo, _out, err = run(
            repo, capsys, "--scratch", str(scratch), command=words
        )
        assert (code, memo) == (1, MEMO)
        assert (
            "git named no commit at HEAD of the work tree the run started in "
            "after the run" in err
        )

    def test_writes_a_directory_below_the_top_after_in(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """S12: a working directory inside the repository is `<root>/...`."""
        monkeypatch.chdir(repo / ITEM)
        code, memo, _out, err = run(repo, capsys)
        assert (code, err) == (0, "")
        cell = ran(MARKS, head(repo), f", in `<root>/{ITEM}`")
        assert closed("S1 on the real path", cell) in memo

    def test_refuses_a_row_that_would_name_a_worktree_of_the_repository(
        self, repo, tmp_path, capsys
    ):
        """S12: a path of another worktree of the repository, which `agentic
        pr-body` refuses in a record, is refused before the run."""
        git_out(repo, "branch", "other")
        other = tmp_path / "linked"
        git_out(repo, "worktree", "add", "-q", str(other), "other")
        code, memo, _out, err = run(repo, capsys, command=[*MARKS, str(other / "x")])
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "would name the path of a worktree of this repository" in err

    def test_refuses_a_row_that_would_name_the_home_directory(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """S12: a path under this machine's home directory."""
        home = str(tmp_path / "home")
        monkeypatch.setattr(
            CLOSE.MACHINE, "home", lambda expanded=None, path=None: [home]
        )
        code, memo, _out, err = run(repo, capsys, command=[*MARKS, home + "/x"])
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert "would name this machine's home directory" in err

    def test_refuses_a_command_that_exits_non_zero(self, repo, tmp_path, capsys):
        """S10: the memo is unchanged, and a line names the exit code."""
        words = [sys.executable, "-c", "raise SystemExit(3)"]
        code, memo, _out, err = run(repo, capsys, command=words)
        assert (code, memo) == (1, MEMO)
        assert err == "agentic close-row: the command exited 3, so the row stays open\n"

    def test_refuses_a_command_that_does_not_start(self, repo, tmp_path, capsys):
        code, memo, _out, err = run(repo, capsys, command=[str(tmp_path / "none")])
        assert (code, memo) == (1, MEMO)
        assert err.startswith("agentic close-row: the command did not start (")

    def test_refuses_a_run_that_moves_head(self, repo, tmp_path, capsys):
        """S10: HEAD names another commit after the run than before it, and
        the line names both."""
        before = head(repo)
        words = ["git", "commit", "--allow-empty", "-qm", "moved"]
        code, memo, _out, err = run(repo, capsys, command=words)
        assert (code, memo) == (1, MEMO)
        assert f"HEAD named `{before}` before the run and `{head(repo)}` after" in err

    def test_refuses_a_write_that_fails_with_exit_2(
        self, repo, tmp_path, capsys, monkeypatch
    ):
        """S11: the memo is replaced whole through a file beside it, so a
        replace that fails leaves the old text and no file beside it."""

        def broken(src, dst):
            raise OSError("disk full")

        monkeypatch.setattr(os, "replace", broken)
        code, memo, _out, err = run(repo, capsys)
        assert (code, memo) == (2, MEMO)
        assert "could not be written (disk full)" in err
        assert sorted(os.listdir(repo / ITEM)) == ["gaps.md", "routing.md"]

    def test_refuses_what_it_cannot_read_with_exit_2(self, repo, tmp_path, capsys):
        """H3: a directory that is not one and a memo that cannot be read."""
        assert CLOSE.main([str(tmp_path / "none"), "--row", "S1", "--", "x"]) == 2
        assert "is not a directory" in capsys.readouterr().err
        argv = [str(repo / ITEM), "--row", "S1", "--scratch", str(tmp_path / "no")]
        assert CLOSE.main([*argv, "--", "x"]) == 2
        (repo / ITEM / "gaps.md").unlink()
        assert CLOSE.main([str(repo / ITEM), "--row", "S1", "--", "x"]) == 2
        assert "could not be read" in capsys.readouterr().err
        assert runs(tmp_path) == 0

    @pytest.mark.parametrize(
        "argv",
        [["--row", "S1"], ["--row", "S1", "--"], ["--", *MARKS]],
        ids=["no --", "no command", "no --row"],
    )
    def test_refuses_arguments_with_exit_2(self, repo, tmp_path, argv):
        with pytest.raises(SystemExit) as stopped:
            CLOSE.main([str(repo / ITEM), *argv])
        assert stopped.value.code == 2
        assert runs(tmp_path) == 0

    def test_hands_every_word_after_the_first_separator_to_the_command(
        self, repo, tmp_path, capsys
    ):
        """A later `--` and an option of the command are the command's."""
        words = [*MARKS, "--", "--row"]
        code, memo, _out, err = run(repo, capsys, command=words)
        assert (code, err, runs(tmp_path)) == (0, "", 1)
        assert closed("S1 on the real path", ran(words, head(repo))) in memo

    def test_refuses_a_work_item_in_no_repository(self, tmp_path, capsys, monkeypatch):
        """S9: git names no repository, so no commit."""
        item = tmp_path / "plain" / ITEM
        item.mkdir(parents=True)
        (item / "gaps.md").write_text(MEMO, encoding="utf-8")
        monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
        monkeypatch.chdir(item)
        code = CLOSE.main([str(item), "--row", "S1", "--", *MARKS])
        assert code == 1
        assert (
            "git names no repository holding the work item" in capsys.readouterr().err
        )

    def test_accepts_a_work_item_under_the_common_git_directory_in_local_mode(
        self, tmp_path, capsys, monkeypatch
    ):
        """A records root in local mode stands under the common git
        directory: the repository is the one the caller stands in, and the
        cell names its HEAD."""
        top = git_repo(tmp_path / "local")
        item = top / ".git" / ITEM
        item.mkdir(parents=True)
        (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
        monkeypatch.chdir(top)
        monkeypatch.setenv("MARK", str(tmp_path / "mark"))
        code = CLOSE.main([str(item), "--row", "S1", "--", *MARKS])
        assert (code, runs(tmp_path)) == (0, 1)
        memo = (item / "gaps.md").read_text(encoding="utf-8")
        assert closed("S1 on the real path", ran(MARKS, head(top))) in memo

    def test_refuses_any_change_of_the_tree_in_local_mode(
        self, tmp_path, capsys, monkeypatch
    ):
        """In local mode the work item's directory holds no path of the
        tree, so every path `git status` names refuses the run; and a work
        item under neither the tree nor the common git directory is refused."""
        top = git_repo(tmp_path / "local")
        item = top / ".git" / ITEM
        item.mkdir(parents=True)
        (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
        (top / "new.txt").write_text("x\n", encoding="utf-8")
        monkeypatch.chdir(top)
        monkeypatch.setenv("MARK", str(tmp_path / "mark"))
        assert CLOSE.main([str(item), "--row", "S1", "--", *MARKS]) == 1
        assert "holds changes outside the work item's directory" in (
            capsys.readouterr().err
        )
        other = git_repo(tmp_path / "other")
        monkeypatch.chdir(other)
        assert CLOSE.main([str(item), "--row", "S1", "--", *MARKS]) == 1
        assert "under neither the tree nor the common git directory" in (
            capsys.readouterr().err
        )
        assert runs(tmp_path) == 0

    def test_refuses_a_repository_whose_head_names_no_commit(
        self, tmp_path, capsys, monkeypatch
    ):
        """S9: the cell names the commit HEAD names, so a HEAD that names
        none refuses before the run."""
        top = tmp_path / "unborn"
        top.mkdir()
        git_out(top, "init", "-q")
        (top / ITEM).mkdir(parents=True)
        (top / ITEM / "gaps.md").write_text(MEMO, encoding="utf-8")
        monkeypatch.chdir(top)
        monkeypatch.setenv("MARK", str(tmp_path / "mark"))
        code = CLOSE.main([str(top / ITEM), "--row", "S1", "--", *MARKS])
        assert (code, runs(tmp_path)) == (1, 0)
        assert "git names no commit at HEAD" in capsys.readouterr().err

    def test_refuses_a_repository_whose_head_names_no_commit_from_another_tree_once(
        self, tmp_path, capsys, monkeypatch
    ):
        """S9 from another work tree: the line that the checkout's HEAD
        names no commit stands alone, and no line compares the other tree's
        HEAD with a commit the checkout does not name."""
        top = tmp_path / "unborn"
        top.mkdir()
        git_out(top, "init", "-q")
        (top / ITEM).mkdir(parents=True)
        (top / ITEM / "gaps.md").write_text(MEMO, encoding="utf-8")
        scratch = tmp_path / "scratch"
        other = git_repo(scratch / "other")
        monkeypatch.chdir(other)
        monkeypatch.setenv("MARK", str(tmp_path / "mark"))
        argv = [str(top / ITEM), "--row", "S1", "--scratch", str(scratch)]
        code = CLOSE.main([*argv, "--", *MARKS])
        err = capsys.readouterr().err
        assert (code, runs(tmp_path)) == (1, 0)
        assert len(err.splitlines()) == 1, err
        assert "git names no commit at HEAD" in err

    def test_refuses_a_run_after_which_head_names_no_commit(
        self, repo, tmp_path, capsys
    ):
        """S10: a run that takes away the branch HEAD names leaves no commit
        to compare, and the row stays open."""
        words = ["git", "update-ref", "-d", "HEAD"]
        code, memo, _out, err = run(repo, capsys, command=words)
        assert (code, memo) == (1, MEMO)
        assert "git named no commit at HEAD after the run" in err


class Test_reads_back:
    ROW = (7, "S1 on the real path", "before the preflight")
    CELL = "ran `x` at `abc1234`: exit 0"

    def after(self, cell=CELL, other="| S2 on the real path |"):
        line = CLOSE.row_line("S1 on the real path", cell)
        text = MEMO.replace("| S1 on the real path | before the preflight |", line)
        return text.replace("| S2 on the real path |", other)

    def test_accepts_the_row_closed_with_its_cell_and_every_other_row_as_it_was(
        self,
    ):
        assert CLOSE.reads_back(MEMO, self.after(), self.ROW, self.CELL) is None

    def test_refuses_a_cell_another_row_or_a_reader_refusal(self):
        cell = self.CELL
        assert (
            CLOSE.reads_back(MEMO, self.after(cell + " "), self.ROW, cell + " ") == ""
        )
        other = self.after(other="| S2 changed |")
        assert CLOSE.reads_back(MEMO, other, self.ROW, cell) == ""
        refused = self.after(other="| S2 | x |")
        said = CLOSE.reads_back(MEMO, refused, self.ROW, cell)
        assert said == "; the reader says at line 8: 3 cells, expected 2"


class Test_outside:
    def test_accepts_the_paths_of_the_work_item_and_names_every_other(self, tmp_path):
        top = git_repo(tmp_path / "repo")
        (top / ITEM).mkdir(parents=True)
        (top / ITEM / "a.md").write_text("a\n", encoding="utf-8")
        (top / "agentory/threads/1-item-2").mkdir()
        (top / "agentory/threads/1-item-2/b.md").write_text("b\n", encoding="utf-8")
        paths, why = CLOSE.outside(str(top), ITEM)
        assert (paths, why) == (["agentory/threads/1-item-2/b.md"], "")

    def test_refuses_a_git_that_does_not_answer(self, tmp_path, monkeypatch):
        def unrun(*_args, **_kw):
            raise CLOSE.gitcmd.Unrun(["git", "status"], "`git status` did not start")

        monkeypatch.setattr(CLOSE.gitcmd, "git", unrun)
        assert CLOSE.outside(str(tmp_path), ITEM) == (
            None,
            "`git status` did not start",
        )


class Test_placed:
    def test_accepts_a_path_at_its_bounds_and_the_longer_path_first(self, tmp_path):
        top = str(tmp_path / "s" / "repo")
        scratch = str(tmp_path / "s")
        text = f"{top}/a {scratch}/c {top}"
        shown = CLOSE.placed(text, [(top, "<root>"), (scratch, "<scratch>")])
        assert shown == "<root>/a <scratch>/c <root>"

    def test_accepts_a_path_written_with_forward_slashes(self):
        shown = CLOSE.placed("C:/r/x", [("C:\\r", "<root>")])
        assert shown == "<root>/x"

    def test_refuses_a_path_that_continues_a_name_or_ends_a_longer_one(self, tmp_path):
        """A spelling is a path only at its bounds, as
        `lib/machine_paths.py#names` reads one."""
        top = str(tmp_path / "repo")
        text = f"{top}-2/b x{top}/d {top}_old"
        assert CLOSE.placed(text, [(top, "<root>")]) == text


class Test_where:
    def test_accepts_a_directory_the_deeper_of_the_two_holds(self, tmp_path):
        scratch = tmp_path / "s"
        top = scratch / "clone"
        (top / "sub").mkdir(parents=True)
        assert CLOSE.where(str(top), str(top), str(scratch)) is None
        assert CLOSE.where(str(top / "sub"), str(top), str(scratch)) == "<root>/sub"
        assert CLOSE.where(str(scratch), str(top), str(scratch)) == "<scratch>"

    def test_refuses_a_directory_neither_holds(self, tmp_path):
        scratch = tmp_path / "s"
        top = scratch / "clone"
        top.mkdir(parents=True)
        assert CLOSE.where(str(tmp_path), str(top), str(scratch)) is False
        assert CLOSE.where(str(scratch), str(top), None) is False


class Test_row_line:
    def test_accepts_an_item_and_a_cell_with_no_pipe_as_they_stand(self):
        assert CLOSE.row_line("S1", "ran `x` at `abc1234`") == (
            "| closed S1 | ran `x` at `abc1234` |"
        )

    def test_refuses_to_leave_a_pipe_unescaped(self):
        assert CLOSE.row_line("a|b", "c|d") == "| closed a\\|b | c\\|d |"


class Test_cell:
    def test_accepts_the_commit_in_its_first_40_digits(self):
        """The `left to the build` row of the plan: the commit is written in
        the most digits `lib/closed_row.py` reads, so no later object makes
        the name stand for two, and a longer name is cut to them."""
        commit = "a" * 64
        assert CLOSE.cell("x", commit, None) == f"ran `x` at `{'a' * 40}`: exit 0"
        assert CLOSE.cell("x", commit, "<root>/a") == (
            f"ran `x` at `{'a' * 40}`: exit 0, in `<root>/a`"
        )

    def test_refuses_what_lib_closed_row_refuses(self):
        with pytest.raises(ValueError, match="a cell cannot hold the command"):
            CLOSE.cell("a`b", "abc1234", None)


class Test_run:
    def test_accepts_the_words_as_they_are_with_no_shell(self, monkeypatch):
        """H3: the words are handed to the process as they are."""
        seen = []

        def held(words, check):
            seen.append(words)
            return subprocess.CompletedProcess(words, 0)

        monkeypatch.setattr(CLOSE.subprocess, "run", held)
        assert CLOSE.run(["a b", "$HOME"]) == (0, "")
        assert seen == [["a b", "$HOME"]]

    def test_refuses_a_command_that_does_not_start(self, tmp_path):
        code, why = CLOSE.run([str(tmp_path / "none")])
        assert code is None and why


def run_nothing(top, capsys, *argv, row="S1 on the real path"):
    """`(exit code, memo text after, stdout, stderr)` of the command over the
    work item of TOP with ARGV, a form that runs nothing."""
    code = CLOSE.main([str(top / ITEM), "--row", row, *argv])
    out = capsys.readouterr()
    memo = (top / ITEM / "gaps.md").read_bytes().decode("utf-8")
    return code, memo, out.out, out.err


class Test_unrun:
    """H4 of #2065: `--record` closes a row on a record of the work item and
    `--taken-at` on a run taken before, and neither runs anything."""

    # The cases of `--record`.

    def test_accepts_a_record_of_the_work_item_and_runs_nothing(
        self, repo, tmp_path, capsys
    ):
        """S12: the row's Item cell is `closed ` and the item, its second
        cell `` recorded in `routing.md` ``, with the words after a colon
        where `--words` gives them; every other line is as it was; the arm
        passes the row."""
        code, memo, out, err = run_nothing(repo, capsys, "--record", "routing.md")
        assert (code, err, runs(tmp_path)) == (0, "", 0)
        line = closed("S1 on the real path", "recorded in `routing.md`")
        assert memo == MEMO.replace(
            "| S1 on the real path | before the preflight |", line
        )
        assert out.startswith("agentic close-row: closed the row at line 7 of ")
        assert GATE.closings(R, str(repo), str(repo / ITEM), ITEM) == []

    def test_accepts_words_after_the_colon(self, repo, capsys):
        words = "the round read it | and held"
        code, memo, _out, err = run_nothing(
            repo, capsys, "--record", "routing.md", "--words", words
        )
        assert (code, err) == (0, "")
        cell = "recorded in `routing.md`: the round read it \\| and held"
        assert closed("S1 on the real path", cell) in memo
        assert GATE.closings(R, str(repo), str(repo / ITEM), ITEM) == []

    @pytest.mark.parametrize(
        "path, said",
        [
            ("../1-item-2/x.md", "leaves the work item's directory"),
            ("gaps.md", "is the memo's own path"),
            ("none.md", "no file stands at `none.md`"),
            ("a`b", "a cell cannot hold the path"),
            ("", "a cell cannot hold the path"),
        ],
        ids=["leaves", "the memo", "no file", "a backtick", "empty"],
    )
    def test_refuses_a_path_the_records_arm_would_refuse(
        self, repo, tmp_path, capsys, path, said
    ):
        """S12: exit 1, the memo as it stood."""
        code, memo, _out, err = run_nothing(repo, capsys, "--record", path)
        assert (code, memo, runs(tmp_path)) == (1, MEMO, 0)
        assert said in err, err

    def test_refuses_a_directory_in_place_of_a_file(self, repo, capsys):
        (repo / ITEM / "trail").mkdir()
        code, memo, _out, err = run_nothing(repo, capsys, "--record", "trail")
        assert (code, memo) == (1, MEMO)
        assert "a directory, and no file, stands at `trail`" in err

    @pytest.mark.parametrize(
        "row, said",
        [("S9", "no open row of `"), ("on the real path", "the open rows of `")],
    )
    def test_refuses_a_text_no_open_row_or_more_than_one_holds(
        self, repo, capsys, row, said
    ):
        code, memo, _out, err = run_nothing(
            repo, capsys, "--record", "routing.md", row=row
        )
        assert (code, memo) == (1, MEMO)
        assert said in err, err

    @pytest.mark.parametrize(
        "words", ["a\nb", "  ", ""], ids=["break", "blank", "empty"]
    )
    def test_refuses_words_holding_a_line_break_or_nothing(self, repo, capsys, words):
        code, memo, _out, err = run_nothing(
            repo, capsys, "--record", "routing.md", "--words", words
        )
        assert (code, memo) == (1, MEMO)
        assert "the words holds a line break or is blank" in err

    def test_refuses_words_naming_a_path_of_this_machine(
        self, repo, capsys, monkeypatch, tmp_path
    ):
        home = str(tmp_path / "home" / "m")
        monkeypatch.setattr(
            CLOSE.MACHINE, "home", lambda expanded=None, path=None: [home]
        )
        code, memo, _out, err = run_nothing(
            repo, capsys, "--record", "routing.md", "--words", f"read {home}/x"
        )
        assert (code, memo) == (1, MEMO)
        assert "would name this machine's home directory" in err

    def test_refuses_a_work_item_no_repository_holds(self, tmp_path, capsys):
        item = tmp_path / "loose"
        item.mkdir()
        (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
        (item / "routing.md").write_text("# R\n", encoding="utf-8")
        outside = tmp_path / "elsewhere"
        outside.mkdir()
        cwd = os.getcwd()
        os.chdir(outside)
        try:
            code = CLOSE.main([str(item), "--row", "S1", "--record", "routing.md"])
        finally:
            os.chdir(cwd)
        assert code == 1
        assert (
            "git names no repository holding the work item" in capsys.readouterr().err
        )

    @pytest.mark.parametrize(
        "argv",
        [
            ["--record", "routing.md", "--", "x"],
            ["--record", "routing.md", "--taken-at", "abc1234"],
            ["--record", "routing.md", "--scratch", "."],
            ["--words", "x", "--", "x"],
            ["--taken-at", "abc1234"],
        ],
        ids=[
            "a command",
            "two forms",
            "a scratch",
            "words of the run form",
            "no command",
        ],
    )
    def test_refuses_arguments_with_exit_2(self, repo, argv):
        with pytest.raises(SystemExit) as stopped:
            CLOSE.main([str(repo / ITEM), "--row", "S1", *argv])
        assert stopped.value.code == 2

    # The cases of `--taken-at`.

    def test_accepts_a_commit_the_branch_holds_and_runs_nothing(
        self, repo, tmp_path, capsys
    ):
        """S12: the second cell is `ran` with the command as the run form
        joins it and the commit as given; the command did not run; the arm
        passes the row."""
        commit = head(repo)
        argv = ("--taken-at", commit, "--", *MARKS)
        code, memo, out, err = run_nothing(repo, capsys, *argv)
        assert (code, err, runs(tmp_path)) == (0, "", 0)
        cell = f"ran `{shlex.join(MARKS)}` at `{commit}`"
        assert memo == MEMO.replace(
            "| S1 on the real path | before the preflight |",
            closed("S1 on the real path", cell),
        )
        assert out.startswith("agentic close-row: closed the row at line 7 of ")
        assert GATE.closings(R, str(repo), str(repo / ITEM), ITEM) == []

    def test_accepts_words_and_a_commit_that_is_an_ancestor(self, repo, capsys):
        first = head(repo)
        git_out(repo, "commit", "--allow-empty", "-qm", "later")
        code, memo, _out, err = run_nothing(
            repo,
            capsys,
            "--taken-at",
            first[:12],
            "--words",
            "ran in another repository's tree",
            "--",
            "echo",
            "a b",
        )
        assert (code, err) == (0, "")
        cell = f"ran `echo 'a b'` at `{first[:12]}`: ran in another repository's tree"
        assert closed("S1 on the real path", cell) in memo
        assert GATE.closings(R, str(repo), str(repo / ITEM), ITEM) == []

    def test_places_the_repositorys_top_as_the_run_form_does(self, repo, capsys):
        code, memo, _out, _err = run_nothing(
            repo,
            capsys,
            "--taken-at",
            head(repo),
            "--",
            "ls",
            f"{repo.as_posix()}/f.txt",
        )
        assert code == 0
        assert "ran `ls <root>/f.txt` at" in memo

    def test_refuses_a_commit_the_branch_does_not_hold(self, repo, capsys):
        """S12: a commit HEAD does not descend from."""
        base = head(repo)
        git_out(repo, "checkout", "-q", "-b", "other")
        git_out(repo, "commit", "--allow-empty", "-qm", "elsewhere")
        stray = head(repo)
        git_out(repo, "checkout", "-q", base)
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", stray, "--", "x"
        )
        assert (code, memo) == (1, MEMO)
        assert f"HEAD does not descend from `{stray}`" in err

    @pytest.mark.parametrize(
        "commit, said",
        [
            ("deadbeef" * 5, "reads `" + "deadbeef" * 5 + "` as no commit"),
            ("HEAD", "a cell cannot hold the commit 'HEAD'"),
            ("ABC1234", "a cell cannot hold the commit 'ABC1234'"),
        ],
        ids=["no such commit", "a name that is no hash", "upper case"],
    )
    def test_refuses_a_commit_git_reads_as_none_or_a_cell_cannot_hold(
        self, repo, capsys, commit, said
    ):
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", commit, "--", "x"
        )
        assert (code, memo) == (1, MEMO)
        assert said in err, err

    def test_refuses_a_command_text_a_cell_cannot_hold(self, repo, capsys):
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", head(repo), "--", "a`b"
        )
        assert (code, memo) == (1, MEMO)
        assert "a cell cannot hold the command" in err

    def test_refuses_the_causes_the_run_form_refuses_before_its_run(
        self, repo, capsys, monkeypatch, tmp_path
    ):
        commit = head(repo)
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", commit, "--", "x", row="S9"
        )
        assert (code, memo) == (1, MEMO)
        assert "no open row of `" in err
        home = str(tmp_path / "home" / "m")
        monkeypatch.setattr(
            CLOSE.MACHINE, "home", lambda expanded=None, path=None: [home]
        )
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", commit, "--", "cat", f"{home}/x"
        )
        assert (code, memo) == (1, MEMO)
        assert "would name this machine's home directory" in err

    def test_refuses_a_write_that_fails_with_exit_2(self, repo, capsys, monkeypatch):
        def broken(src, dst):
            raise OSError("disk full")

        monkeypatch.setattr(os, "replace", broken)
        code, memo, _out, err = run_nothing(
            repo, capsys, "--taken-at", head(repo), "--", "x"
        )
        assert (code, memo) == (2, MEMO)
        assert "could not be written (disk full)" in err
        assert sorted(os.listdir(repo / ITEM)) == ["gaps.md", "routing.md"]


test_census = census_case(TARGET)
