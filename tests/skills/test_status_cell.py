"""`skills/implement/scripts/status_cell.py`, `agentic status-cell`, one class
per function.

A case builds a git repository under its `tmp_path` whose HEAD holds one work
item's plan, stands in it, and runs the command's `main`. A written cell is read
back through the reader of `agentic path`, which the preflight reads it through
(#2101, A1 to A9 of its design).
"""

import os
import pathlib

import conftest
import pytest
from conftest import census_case, commit_everything, git_out, git_repo, load_module

TARGET = "skills/implement/scripts/status_cell.py"

ROOT = pathlib.Path(conftest.ROOT)
CELL = load_module(ROOT / TARGET, "status_cell_under_test")

ITEM = "agentory/threads/1-item"
HEADER = "| Phase | Stands on | Delivers | Verified by | Status |\n"
DELIMITER = "|---|---|---|---|---|\n"
ROW_1 = "| 1 | nothing | a \\| b | c | |\n"
ROW_2 = "| 2 | 1 | d | e | |\n"
PLAN = (
    "# Plan\n\n## Phases\n\n"
    + HEADER
    + DELIMITER
    + ROW_1
    + ROW_2
    + "\n## Other\n\n| 1 | x | y | z | w |\n"
)


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="")


def read(path):
    return path.read_bytes().decode("utf-8")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A repository under TMP_PATH whose HEAD holds the work item's plan,
    stood in."""
    top = git_repo(tmp_path / "repo")
    (top / ITEM / "frame").mkdir(parents=True)
    write(top / ITEM / "frame" / "plan.md", PLAN)
    commit_everything(top, "the frame")
    monkeypatch.chdir(top)
    return top


def plan_of(top):
    return top / ITEM / "frame" / "plan.md"


def run(top, capsys, *argv):
    """`(exit code, plan text after, stdout, stderr)` of the command over the
    work item of TOP with ARGV."""
    code = CELL.main([str(top / ITEM), *argv])
    out = capsys.readouterr()
    plan = plan_of(top)
    text = read(plan) if plan.is_file() else None
    return code, text, out.out, out.err


def short_head(top):
    return git_out(top, "rev-parse", "--short=9", "HEAD")


def statuses(top):
    """The Status cell of each phase as `agentic path` reads the plan of TOP,
    which leaves no note on it."""
    notes = []
    phases, _judgments = CELL.RUN_PATH._plan(str(top / ITEM), notes)
    assert notes == []
    return {number: status for number, (status, _delivers) in phases.items()}


class Test_main:
    def test_accepts_a_commit_and_writes_only_the_cell(self, repo, capsys):
        """A1: exit 0, the cell holds HEAD's commit, every other byte as it
        stood, the escaped pipe of the row among them, and the reader of
        `agentic path` reads it."""
        code, text, out, err = run(repo, capsys, "--phase", "1", "--commit", "HEAD")
        head = short_head(repo)
        assert (code, err) == (0, "")
        assert text == PLAN.replace(ROW_1, f"| 1 | nothing | a \\| b | c | {head} |\n")
        assert out == f"agentic status-cell: phase 1's Status cell reads {head}\n"
        assert statuses(repo) == {1: head, 2: ""}

    def test_accepts_an_earlier_commit_head_descends_from(self, repo, capsys):
        first = git_out(repo, "rev-parse", "--short=9", "HEAD")
        write(repo / "f.txt", "two\n")
        commit_everything(repo, "two")
        code, _text, _out, err = run(repo, capsys, "--phase", "2", "--commit", first)
        assert (code, err) == (0, "")
        assert statuses(repo)[2] == first

    def test_accepts_a_deferral(self, repo, capsys):
        """A2."""
        code, text, out, err = run(repo, capsys, "--phase", "2", "--deferred", "77")
        assert (code, err) == (0, "")
        assert text == PLAN.replace(ROW_2, "| 2 | 1 | d | e | deferred #77 |\n")
        assert "deferred #77" in out

    def test_refuses_a_table_an_earlier_row_lost_its_shape_in(self, repo, capsys):
        """A3: a row of six cells refuses every phase's write, in the reader's
        sentence, which names that row."""
        broken = PLAN.replace(ROW_1, "| 1 | nothing | a | b | c | |\n")
        write(plan_of(repo), broken)
        code, text, out, err = run(repo, capsys, "--phase", "2", "--commit", "HEAD")
        assert (code, out, text) == (1, "", broken)
        _rows, why = CELL.RUN_PATH._section_table(
            broken, "## Phases", CELL.RUN_PATH._phase_header(broken)
        )
        assert err == f"agentic status-cell: frame/plan.md: {why}\n"
        assert "| 1 | nothing | a | b | c | |" in err

    @pytest.mark.parametrize(
        "rev", ["nothing-such", "HEAD..HEAD", "HEAD:f.txt", ""], ids=repr
    )
    def test_refuses_a_value_that_is_no_commit(self, repo, capsys, rev):
        """A4."""
        code, text, _out, err = run(repo, capsys, "--phase", "1", "--commit", rev)
        assert (code, text) == (1, PLAN)
        assert f"git reads `{rev}` as no one commit" in err

    @pytest.mark.parametrize("apart", [True, False], ids=["two", "one"])
    def test_refuses_a_name_two_refs_hold(self, repo, capsys, apart):
        """A4: git warns that a name a branch and a tag share is ambiguous,
        whether they name two commits or one."""
        git_out(repo, "tag", "x")
        if apart:
            write(repo / "f.txt", "two\n")
            commit_everything(repo, "two")
        git_out(repo, "branch", "x")
        git_out(repo, "config", "core.warnAmbiguousRefs", "false")
        code, text, _out, err = run(repo, capsys, "--phase", "1", "--commit", "x")
        assert (code, text) == (1, PLAN)
        assert "git warns that `x` is ambiguous" in err

    def test_refuses_a_commit_head_does_not_descend_from(self, repo, capsys):
        """A4."""
        git_out(repo, "checkout", "-q", "-b", "side")
        write(repo / "f.txt", "side\n")
        side = commit_everything(repo, "side")
        git_out(repo, "checkout", "-q", "-")
        code, text, _out, err = run(repo, capsys, "--phase", "1", "--commit", side)
        assert (code, text) == (1, PLAN)
        assert f"HEAD does not descend from the commit `{side}` names" in err

    @pytest.mark.parametrize("issue", ["0", "-1", "#7", "1.5", "07", ""], ids=repr)
    def test_refuses_an_issue_that_is_no_positive_number(self, repo, capsys, issue):
        """A4."""
        code, text, _out, err = run(repo, capsys, "--phase", "1", f"--deferred={issue}")
        assert (code, text) == (1, PLAN)
        assert f"`{issue}` is no issue number" in err

    @pytest.mark.parametrize(
        "plan, phase, sentence",
        [
            (None, "1", "frame/plan.md is not there"),
            ("# Plan\n", "1", "holds no `## Phases` section"),
            (PLAN + "\n## Phases\n", "1", "holds two `## Phases` section"),
            (PLAN, "3", "holds phase 3 0 times"),
            (PLAN.replace(ROW_2, ROW_1), "1", "holds phase 1 2 times"),
            (PLAN, "x", "`x` is no phase number of a plan"),
        ],
        ids=["no plan", "no section", "two sections", "no row", "twice", "no number"],
    )
    def test_refuses_a_phase_that_is_not_there_once(
        self, repo, capsys, plan, phase, sentence
    ):
        """A5."""
        if plan is None:
            plan_of(repo).unlink()
        else:
            write(plan_of(repo), plan)
        code, text, _out, err = run(repo, capsys, "--phase", phase, "--commit", "HEAD")
        assert (code, text) == (1, plan)
        assert sentence in err

    def test_refuses_with_one_line_for_each_cause(self, repo, capsys):
        code, text, _out, err = run(repo, capsys, "--phase", "3", "--deferred", "x")
        assert (code, text) == (1, PLAN)
        assert err.splitlines() == [
            "agentic status-cell: the `## Phases` table of `frame/plan.md` "
            "holds phase 3 0 times",
            "agentic status-cell: `x` is no issue number",
        ]

    def test_accepts_a_cell_that_holds_the_value_and_writes_nothing(
        self, repo, capsys, monkeypatch
    ):
        """A6: the same commit at another length is the value held."""
        full = git_out(repo, "rev-parse", "HEAD")
        held = PLAN.replace(ROW_2, f"| 2 | 1 | d | e | {full[:7]} |\n")
        write(plan_of(repo), held)
        monkeypatch.setattr(CELL.OPEN_ROW, "_replace", None)
        code, text, out, err = run(repo, capsys, "--phase", "2", "--commit", "HEAD")
        assert (code, err, text) == (0, "", held)
        assert out == (
            f"agentic status-cell: phase 2's Status cell already reads {full[:7]}\n"
        )

    def test_accepts_another_value_and_names_the_one_it_replaced(self, repo, capsys):
        """A6."""
        held = PLAN.replace(ROW_2, "| 2 | 1 | d | e | deferred #5 |\n")
        write(plan_of(repo), held)
        code, text, out, _err = run(repo, capsys, "--phase", "2", "--commit", "HEAD")
        head = short_head(repo)
        assert code == 0
        assert text == PLAN.replace(ROW_2, f"| 2 | 1 | d | e | {head} |\n")
        assert out.endswith(f"reads {head}, in place of deferred #5\n")

    def test_accepts_a_plan_of_an_older_header(self, repo, capsys):
        """A7: no `Stands on` column."""
        older = (
            "# Plan\n\n## Phases\n\n| Phase | Delivers | Verified by | Status |\n"
            "|---|---|---|---|\n| 1 | a | b | |\n"
        )
        write(plan_of(repo), older)
        code, text, _out, _err = run(repo, capsys, "--phase", "1", "--commit", "HEAD")
        assert code == 0
        assert text == older.replace("| b | |", f"| b | {short_head(repo)} |")

    def test_accepts_a_plan_that_ends_its_lines_in_crlf(self, repo, capsys):
        """A8: every line of the file keeps CRLF."""
        git_out(repo, "config", "core.autocrlf", "false")
        crlf = PLAN.replace("\n", "\r\n")
        write(plan_of(repo), crlf)
        commit_everything(repo, "crlf")
        code, text, _out, _err = run(repo, capsys, "--phase", "2", "--commit", "HEAD")
        head = short_head(repo)
        assert code == 0
        assert text == crlf.replace(
            "| 2 | 1 | d | e | |", f"| 2 | 1 | d | e | {head} |"
        )

    def test_accepts_a_work_item_under_the_common_git_directory(self, repo, capsys):
        """A records root in local mode: the repository is the one the command
        stands in, as `agentic open-row` finds it."""
        item = repo / ".git" / ITEM
        (item / "frame").mkdir(parents=True)
        write(item / "frame" / "plan.md", PLAN)
        code = CELL.main([str(item), "--phase", "1", "--commit", "HEAD"])
        assert (code, capsys.readouterr().err) == (0, "")
        assert short_head(repo) in read(item / "frame" / "plan.md")

    def test_refuses_a_work_item_no_repository_holds(
        self, tmp_path, monkeypatch, capsys
    ):
        item = tmp_path / "item"
        (item / "frame").mkdir(parents=True)
        write(item / "frame" / "plan.md", PLAN)
        monkeypatch.chdir(tmp_path)
        code = CELL.main([str(item), "--phase", "1", "--commit", "HEAD"])
        assert code == 1
        assert "git names no repository" in capsys.readouterr().err
        assert read(item / "frame" / "plan.md") == PLAN

    def test_refuses_a_directory_that_is_none(self, repo, capsys):
        code = CELL.main([str(repo / "nowhere"), "--phase", "1", "--deferred", "1"])
        assert code == 2
        assert "is not a directory" in capsys.readouterr().err

    def test_refuses_a_plan_that_is_no_text(self, repo, capsys):
        plan_of(repo).write_bytes(b"\xff\xfe\x00")
        code = CELL.main([str(repo / ITEM), "--phase", "1", "--deferred", "1"])
        assert code == 2
        assert "could not be read" in capsys.readouterr().err

    def test_refuses_and_leaves_the_plan_where_the_write_fails(
        self, repo, capsys, monkeypatch
    ):
        """A9: the plan is replaced whole or not at all."""

        def fail(*_args, **_kwargs):
            raise OSError("no room")

        monkeypatch.setattr(os, "replace", fail)
        code, text, _out, err = run(repo, capsys, "--phase", "1", "--deferred", "1")
        assert (code, text) == (2, PLAN)
        assert "could not be written" in err
        assert os.listdir(plan_of(repo).parent) == ["plan.md"]

    @pytest.mark.parametrize(
        "argv",
        [
            ["--phase", "1"],
            ["--commit", "HEAD"],
            ["--phase", "1", "--commit", "HEAD", "--deferred", "1"],
        ],
        ids=["no value", "no phase", "two values"],
    )
    def test_refuses_arguments_argparse_refuses(self, repo, capsys, argv):
        with pytest.raises(SystemExit) as stopped:
            CELL.main([str(repo / ITEM), *argv])
        assert stopped.value.code == 2
        assert read(plan_of(repo)) == PLAN


class Test_resolved:
    def test_accepts_by_asking_git_in_english(self, repo, monkeypatch):
        """The ambiguity is read from git's sentence, which a translated git
        would write in another language."""
        real, seen = CELL.gitcmd.git, []

        def git(root, *args, **kwargs):
            seen.append(kwargs.get("env"))
            return real(root, *args, **kwargs)

        monkeypatch.setattr(CELL.gitcmd, "git", git)
        assert CELL.resolved(str(repo), "HEAD")[2] == ""
        assert seen == [{"LC_ALL": "C"}] * 3

    def test_refuses_with_gits_line_where_the_ancestry_has_no_answer(
        self, repo, monkeypatch
    ):
        """An exit of `merge-base` other than 0 and 1 is no answer, and is
        not reported as a commit HEAD does not descend from."""
        real = CELL.gitcmd.git

        def git(root, *args, **kwargs):
            done = real(root, *args, **kwargs)
            if args[0] == "merge-base":
                done.returncode, done.stderr = 128, "fatal: broken\n"
            return done

        monkeypatch.setattr(CELL.gitcmd, "git", git)
        assert CELL.resolved(str(repo), "HEAD") == (None, None, "fatal: broken")


class Test_rewritten:
    def test_accepts_a_row_that_leaves_its_closing_pipe_off(self):
        assert CELL.rewritten("| 1 | a | old\r\n", 2, "new") == "| 1 | a | new\r\n"

    def test_refuses_to_split_a_cell_at_an_escaped_pipe(self):
        """The column is counted over the pipes the reader splits at, so a
        cell's escaped pipe is not one of them."""
        line = "| a\\|b | | c |\n"
        assert CELL.rewritten(line, 1, "new") == "| a\\|b | new | c |\n"


test_census = census_case(TARGET)
