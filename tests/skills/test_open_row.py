"""`skills/implement/scripts/open_row.py`, `agentic open-row`, one class per
function.

A case builds a git repository under its `tmp_path` whose HEAD holds one work
item's records, stands in it, and runs the command's `main`. A written row is
read back through the memo's reader, `lib/gaps.py#check_text`, and through the
records arm's read of an open row, `gate_records.py#answerers`, so a row is
judged by the readers that read it (#2065, S9 to S11 and S13 of its design).
"""

import os
import pathlib

import conftest
import pytest
from conftest import census_case, commit_everything, git_repo, load_module

TARGET = "skills/implement/scripts/open_row.py"

ROOT = pathlib.Path(conftest.ROOT)
OPEN = load_module(ROOT / TARGET, "open_row_under_test")
GATE = load_module(ROOT / "skills/verify/scripts/gate_records.py", "open_row_gate")
R = GATE.readers()

ITEM = "agentory/threads/1-item"
WORKFLOW = ".github/workflows/test.yml"

MEMO = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n"
    "| Item | Who must answer |\n|---|---|\n"
    "| S1 on the real path | the broad run: the orchestrator |\n"
    "| closed S3 | recorded in `routing.md` |\n\n"
    "## Not done\n\nnothing\n"
)
NO_CHANGE = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n"
    "- nothing\n  why: all of it ran\n\n"
    "## Not done\n\nnothing\n"
)
PLAN = (
    "# Plan\n\n## Phases\n\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | a | b | |\n"
    "| 2 | 1 | c | d | |\n\n"
)


@pytest.fixture(autouse=True)
def no_home(monkeypatch):
    """No case's paths stand under this machine's home directory unless the
    case says so."""
    monkeypatch.setattr(OPEN.MACHINE, "home", lambda expanded=None, path=None: [])


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A repository under TMP_PATH whose HEAD holds the work item's memo, its
    plan and a workflow file, stood in."""
    top = git_repo(tmp_path / "repo")
    item = top / ITEM
    (item / "frame").mkdir(parents=True)
    (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
    (item / "frame" / "plan.md").write_text(PLAN, encoding="utf-8", newline="")
    (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
    (top / ".github" / "workflows").mkdir(parents=True)
    (top / WORKFLOW).write_text("name: t\n", encoding="utf-8")
    commit_everything(top, "the records")
    monkeypatch.chdir(top)
    return top


def run(top, capsys, *argv):
    """`(exit code, memo text after, stdout, stderr)` of the command over the
    work item of TOP with ARGV."""
    code = OPEN.main([str(top / ITEM), *argv])
    out = capsys.readouterr()
    memo = top / ITEM / "gaps.md"
    text = memo.read_bytes().decode("utf-8") if memo.exists() else None
    return code, text, out.out, out.err


def added(memo, line):
    """MEMO with the table line LINE as its last row of `## Not verified`."""
    return memo.replace(
        "| closed S3 | recorded in `routing.md` |\n",
        ("| closed S3 | recorded in `routing.md` |\n" + line + "\n"),
    )


def arm(top):
    """What the records arm says of the open rows of the memo of TOP."""
    return GATE.answerers(R, str(top), str(top / ITEM), ITEM)


class Test_main:
    @pytest.mark.parametrize(
        "argv, cell",
        [
            (["--answer", "later-act", "--phase", "2"], "a later act, phase 2"),
            (["--answer", "broad-run"], "the broad run"),
            (
                ["--answer", "pr-checks", "--workflow", WORKFLOW],
                f"the pull request checks, `{WORKFLOW}`",
            ),
        ],
        ids=["later-act", "broad-run", "pr-checks"],
    )
    def test_accepts_each_kind_with_a_coordinate_that_resolves(
        self, repo, capsys, argv, cell
    ):
        """S9: one open row whose Item cell is the text and whose second cell
        is the opening as `lib/answerer.py` spells it, the table's last row;
        every other line is as it was; the records arm passes it."""
        code, memo, out, err = run(repo, capsys, "--row", "S2 on a later act", *argv)
        assert (code, err) == (0, "")
        assert memo == added(MEMO, f"| S2 on a later act | {cell} |")
        assert out.startswith("agentic open-row: opened the row at line 9 of ")
        assert [said for _p, _l, said in arm(repo) if "S2" in said] == []
        assert arm(repo) == []

    def test_accepts_before_the_preflight_and_the_arm_names_it(self, repo, capsys):
        """S9: the row is read as its kind; the records arm refuses that kind
        at the preflight, with its own sentence."""
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "before-preflight"
        )
        assert (code, err) == (0, "")
        assert memo == added(MEMO, "| S2 | before the preflight |")
        said = [said for _p, _l, said in arm(repo)]
        assert len(said) == 1 and "closes before the preflight" in said[0]

    def test_accepts_words_after_the_colon_and_writes_a_pipe_escaped(
        self, repo, capsys
    ):
        """S9: the words follow a colon and a space; a pipe in either cell is
        written `\\|`, which the reader gives back as `|`."""
        code, memo, _out, err = run(
            repo,
            capsys,
            "--row",
            "S2 a|b",
            "--answer",
            "broad-run",
            "--words",
            "the orchestrator | after the round",
        )
        assert (code, err) == (0, "")
        line = "| S2 a\\|b | the broad run: the orchestrator \\| after the round |"
        assert memo == added(MEMO, line)
        rows = OPEN.GAPS.check_text(memo)[0]
        assert rows[-1][1:] == (
            "S2 a|b",
            "the broad run: the orchestrator | after the round",
        )

    def test_gives_the_row_to_the_no_change_block_as_the_table(self, repo, capsys):
        """S11: a section holding the no-change block gives way to the table."""
        (repo / ITEM / "gaps.md").write_text(NO_CHANGE, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, err) == (0, "")
        assert memo == NO_CHANGE.replace(
            "- nothing\n  why: all of it ran\n",
            "| Item | Who must answer |\n|---|---|\n| S2 | the broad run |\n",
        )
        assert OPEN.GAPS.check_text(memo)[2] == []

    def test_keeps_a_memo_with_crlf_line_ends_in_them(self, repo, capsys):
        crlf = MEMO.replace("\n", "\r\n")
        (repo / ITEM / "gaps.md").write_text(crlf, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, err) == (0, "")
        assert memo == crlf.replace(
            "| closed S3 | recorded in `routing.md` |\r\n",
            "| closed S3 | recorded in `routing.md` |\r\n| S2 | the broad run |\r\n",
        )

    def test_begins_a_memo_from_the_template_where_none_stands(self, repo, capsys):
        """S11: the template's title with the work item's directory name, no
        second-rung section, the row in place of the placeholder row, and the
        template's `## Not done` as it stands."""
        (repo / ITEM / "gaps.md").unlink()
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "later-act", "--phase", "1"
        )
        assert (code, err) == (0, "")
        template = (ROOT / "templates/records/sdd-gaps.md").read_text(encoding="utf-8")
        not_done = template[template.index("## Not done") :]
        assert memo == (
            "# Closing memo: 1-item\n\n"
            "## Not verified\n\n"
            "| Item | Who must answer |\n|---|---|\n"
            "| S2 | a later act, phase 1 |\n\n" + not_done
        )
        assert "Scope confirmation" not in memo
        assert OPEN.GAPS.check_text(memo)[2] == []
        assert arm(repo) == []

    def test_writes_the_no_change_block_where_no_row_stands(self, repo, capsys):
        """S11: `--nothing` writes the block, with `why:` where given."""
        text = MEMO.replace(
            "| S1 on the real path | the broad run: the orchestrator |\n"
            "| closed S3 | recorded in `routing.md` |\n",
            "",
        ).replace("| Item | Who must answer |\n|---|---|\n", "")
        (repo / ITEM / "gaps.md").write_text(
            text.replace("## Not verified\n\n", "## Not verified\n\n- nothing\n"),
            encoding="utf-8",
            newline="",
        )
        code, memo, out, err = run(repo, capsys, "--nothing", "--why", "no change")
        assert (code, err) == (0, "")
        assert "## Not verified\n\n- nothing\n  why: no change\n\n## Not done" in memo
        assert out.startswith("agentic open-row: wrote the no-change block in ")
        assert OPEN.GAPS.check_text(memo) == ([], [], [])

    def test_begins_a_memo_holding_the_no_change_block(self, repo, capsys):
        (repo / ITEM / "gaps.md").unlink()
        code, memo, _out, err = run(repo, capsys, "--nothing")
        assert (code, err) == (0, "")
        assert "## Not verified\n\n- nothing\n\n## Not done\n" in memo
        assert OPEN.GAPS.check_text(memo) == ([], [], [])

    def test_refuses_the_no_change_block_over_a_row(self, repo, capsys):
        """S10: a section holding a row, open or closed."""
        code, memo, _out, err = run(repo, capsys, "--nothing")
        assert (code, memo) == (1, MEMO)
        assert "holds a row in `## Not verified`" in err

    @pytest.mark.parametrize(
        "argv, said",
        [
            (
                ["--answer", "later-act", "--phase", "3"],
                "the `## Phases` table of `frame/plan.md` holds no phase 3",
            ),
            (
                ["--answer", "later-act", "--phase", "0"],
                "`0` is no phase number of a plan",
            ),
            (
                ["--answer", "pr-checks", "--workflow", ".github/none.yml"],
                "no file stands at `.github/none.yml`",
            ),
            (
                ["--answer", "pr-checks", "--workflow", ".github/workflows"],
                "a directory, and no file, stands at `.github/workflows`",
            ),
            (
                ["--answer", "pr-checks", "--workflow", "../outside.yml"],
                "`../outside.yml` leaves the repository",
            ),
            (
                ["--answer", "pr-checks", "--workflow", "a`b.yml"],
                "a cell cannot hold the path 'a`b.yml'",
            ),
        ],
        ids=[
            "no such phase",
            "phase zero",
            "no workflow file",
            "a directory",
            "leaves the repository",
            "a backtick",
        ],
    )
    def test_refuses_a_coordinate_that_does_not_resolve(self, repo, capsys, argv, said):
        """S10: exit 1, the memo as it stood."""
        code, memo, _out, err = run(repo, capsys, "--row", "S2", *argv)
        assert (code, memo) == (1, MEMO)
        assert said in err, err

    def test_refuses_a_phase_the_table_holds_twice(self, repo, capsys):
        plan = repo / ITEM / "frame" / "plan.md"
        plan.write_text(
            PLAN.replace(
                "| 2 | 1 | c | d | |", "| 2 | 1 | c | d | |\n| 2 | 1 | e | f | |"
            ),
            encoding="utf-8",
            newline="",
        )
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "later-act", "--phase", "2"
        )
        assert (code, memo) == (1, MEMO)
        assert "holds phase 2 2 times" in err

    def test_refuses_a_phase_where_no_plan_stands(self, repo, capsys):
        (repo / ITEM / "frame" / "plan.md").unlink()
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "later-act", "--phase", "1"
        )
        assert (code, memo) == (1, MEMO)
        assert "the work item holds no `frame/plan.md`" in err

    @pytest.mark.parametrize(
        "row",
        [
            "on the real path",
            "S1",
            "the real",
            "S1 on the real path",
            "S1 on the real path, again",
        ],
        ids=["tail", "head", "middle", "the whole item", "a text that holds the item"],
    )
    def test_refuses_a_text_an_open_row_holds_or_that_holds_one(
        self, repo, capsys, row
    ):
        """S10: `agentic close-row` finds a row by a text its Item cell
        holds, so a text an open row holds would find two, and a text that
        holds an open row's item leaves that row no text of its own."""
        code, memo, _out, err = run(repo, capsys, "--row", row, "--answer", "broad-run")
        assert (code, memo) == (1, MEMO)
        assert "hold one the other" in err and "at line 7" in err

    @pytest.mark.parametrize(
        "argv, said",
        [
            (
                ["--row", "a\nb", "--answer", "broad-run"],
                "the text holds a line break",
            ),
            (
                ["--row", "a\rb", "--answer", "broad-run"],
                "the text holds a line break",
            ),
            (["--row", "  ", "--answer", "broad-run"], "the text is empty"),
            (
                ["--row", "S2", "--answer", "broad-run", "--words", "a\nb"],
                "the words holds a line break",
            ),
            (
                ["--row", "S2", "--answer", "broad-run", "--words", " "],
                "the words is empty",
            ),
            (["--nothing", "--why", "a\nb"], "the reason holds a line break"),
            (["--nothing", "--why", ""], "the reason is empty"),
        ],
        ids=[
            "lf",
            "cr",
            "blank text",
            "words with a break",
            "blank words",
            "reason with a break",
            "empty reason",
        ],
    )
    def test_refuses_a_line_break_or_nothing(self, repo, capsys, argv, said):
        """S10: a row of the table is one line, and a cell holds a text."""
        (repo / ITEM / "gaps.md").write_text(NO_CHANGE, encoding="utf-8", newline="")
        code, memo, _out, err = run(repo, capsys, *argv)
        assert (code, memo) == (1, NO_CHANGE)
        assert said in err

    def test_refuses_a_path_of_this_machine(self, repo, capsys, monkeypatch, tmp_path):
        home = str(tmp_path / "home" / "m")
        monkeypatch.setattr(
            OPEN.MACHINE, "home", lambda expanded=None, path=None: [home]
        )
        for argv in (
            ["--row", f"read {home}/x", "--answer", "broad-run"],
            ["--row", "S2", "--answer", "broad-run", "--words", f"{home}/y"],
        ):
            code, memo, _out, err = run(repo, capsys, *argv)
            assert (code, memo) == (1, MEMO)
            assert "would name this machine's home directory" in err

    def test_refuses_a_text_the_reader_would_read_as_closed(self, repo, capsys):
        """S10: the reader does not return a text that opens `closed` as an
        open row."""
        code, memo, _out, err = run(
            repo, capsys, "--row", "closed S2", "--answer", "broad-run"
        )
        assert (code, memo) == (1, MEMO)
        assert "does not return the new row as written" in err

    def test_refuses_a_memo_its_reader_refuses(self, repo, capsys):
        bad = MEMO.replace("| S1 on the real path |", "| S1 | on the real path |")
        (repo / ITEM / "gaps.md").write_text(bad, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, memo) == (1, bad)
        assert "gaps.md`:7: 3 cells, expected 2" in err

    def test_refuses_a_work_item_no_repository_holds(self, tmp_path, capsys):
        item = tmp_path / "loose"
        item.mkdir()
        (item / "gaps.md").write_text(MEMO, encoding="utf-8", newline="")
        outside = tmp_path / "elsewhere"
        outside.mkdir()
        cwd = os.getcwd()
        os.chdir(outside)
        try:
            code = OPEN.main([str(item), "--row", "S2", "--answer", "broad-run"])
        finally:
            os.chdir(cwd)
        assert code == 1
        assert (
            "git names no repository holding the work item" in capsys.readouterr().err
        )
        assert (item / "gaps.md").read_text(encoding="utf-8") == MEMO

    def test_refuses_a_write_that_fails_with_exit_2(self, repo, capsys, monkeypatch):
        """S13: the memo is replaced whole through a file beside it, so a
        replace that fails leaves the old text and no file beside it."""

        def broken(src, dst):
            raise OSError("disk full")

        monkeypatch.setattr(os, "replace", broken)
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, memo) == (2, MEMO)
        assert "could not be written (disk full)" in err
        assert sorted(os.listdir(repo / ITEM)) == ["frame", "gaps.md", "routing.md"]

    def test_refuses_what_it_cannot_read_with_exit_2(self, repo, tmp_path, capsys):
        assert OPEN.main([str(tmp_path / "none"), "--nothing"]) == 2
        assert "is not a directory" in capsys.readouterr().err
        memo = repo / ITEM / "gaps.md"
        memo.write_bytes(b"\xff\xfe not utf-8")
        assert OPEN.main([str(repo / ITEM), "--nothing"]) == 2
        assert "could not be read" in capsys.readouterr().err

    @pytest.mark.parametrize(
        "argv",
        [
            [],
            ["--row", "S2"],
            ["--answer", "broad-run"],
            ["--row", "S2", "--answer", "none"],
            ["--row", "S2", "--answer", "later-act"],
            ["--row", "S2", "--answer", "broad-run", "--phase", "1"],
            ["--row", "S2", "--answer", "pr-checks"],
            ["--row", "S2", "--answer", "broad-run", "--workflow", WORKFLOW],
            ["--row", "S2", "--answer", "broad-run", "--why", "x"],
            ["--nothing", "--row", "S2"],
            ["--nothing", "--words", "x"],
        ],
        ids=[
            "nothing given",
            "no kind",
            "no row",
            "unknown kind",
            "no phase",
            "a phase of another kind",
            "no workflow",
            "a workflow of another kind",
            "a reason of a row",
            "a row with the block",
            "words with the block",
        ],
    )
    def test_refuses_arguments_with_exit_2(self, repo, argv):
        with pytest.raises(SystemExit) as stopped:
            OPEN.main([str(repo / ITEM), *argv])
        assert stopped.value.code == 2


class Test_row_line:
    def test_accepts_cells_with_no_pipe_as_they_stand(self):
        assert OPEN.row_line("S1", "the broad run") == "| S1 | the broad run |"

    def test_refuses_to_leave_a_pipe_unescaped(self):
        assert OPEN.row_line("a|b", "c|d") == "| a\\|b | c\\|d |"


class Test_second_cell:
    def test_accepts_the_opening_alone_or_with_its_words(self):
        assert OPEN.second_cell("broad-run", None, None) == "the broad run"
        assert OPEN.second_cell("later-act", "2", "the settle") == (
            "a later act, phase 2: the settle"
        )

    def test_refuses_a_coordinate_the_hole_cannot_hold(self):
        with pytest.raises(ValueError, match="cannot hold"):
            OPEN.second_cell("later-act", "two", None)


class Test_with_table:
    def test_accepts_a_memo_whose_table_ends_with_no_line_end(self):
        text = MEMO.replace("\n\n## Not done\n\nnothing\n", "")
        text += "\n"
        after = OPEN.with_table(text.rstrip("\n"), "| S2 | the broad run |")
        assert after.endswith("| S2 | the broad run |\n")
        assert OPEN.GAPS.check_text(after)[2] == []

    def test_refuses_a_memo_with_no_section(self):
        assert OPEN.with_table("# memo\n", "| a | b |") is None


class Test_reads_back:
    def test_accepts_one_open_row_more_and_the_others_as_they_were(self):
        after = added(MEMO, "| S2 | the broad run |")
        assert OPEN.reads_back(MEMO, after, "S2", "the broad run") is None

    def test_refuses_another_row_changed_or_a_cell_changed(self):
        after = added(MEMO, "| S2 | the broad run |").replace("| S1 on", "| S1 in")
        assert OPEN.reads_back(MEMO, after, "S2", "the broad run") == ""
        after = added(MEMO, "| S2 | the broad run |")
        assert OPEN.reads_back(MEMO, after, "S2", "the broad run: x") == ""

    def test_refuses_a_memo_the_reader_refuses(self):
        after = added(MEMO, "| S2 | a | b |")
        said = OPEN.reads_back(MEMO, after, "S2", "a")
        assert said == "; the reader says at line 9: 3 cells, expected 2"


test_census = census_case(TARGET)
