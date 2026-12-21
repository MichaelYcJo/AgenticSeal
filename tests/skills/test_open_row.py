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
from test_unverified_check import none_block, row_block

TARGET = "skills/implement/scripts/open_row.py"

ROOT = pathlib.Path(conftest.ROOT)
OPEN = load_module(ROOT / TARGET, "open_row_under_test")
GATE = load_module(ROOT / "skills/verify/scripts/gate_records.py", "open_row_gate")
R = GATE.readers()

ITEM = "agentory/threads/1-item"
WORKFLOW = ".github/workflows/test.yml"

FIRST = row_block(1, "S1 on the real path", "the broad run: the orchestrator")
SHUT = row_block(2, "S3", "the orchestrator", "recorded in `routing.md`")
MEMO = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n" + FIRST + "\n" + SHUT + "\n## Not done\n\nnothing\n"
)
NO_CHANGE = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n" + none_block("all of it ran") + "\n## Not done\n\nnothing\n"
)
# A memo of the form before the blocks.
OLD = (
    "# Closing memo: 1-item\n\n"
    "## Not verified\n\n| Item | Who must answer |\n|---|---|\n"
    "| S1 | the broad run |\n"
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


def added(memo, block):
    """MEMO with BLOCK after its last block, a blank line on each side."""
    return memo.replace(SHUT, SHUT + "\n" + block)


def arm(top):
    """What the records arm says of the open rows of the memo of TOP."""
    return GATE.answerers(R, str(top), str(top / ITEM), ITEM)


def read(memo):
    return OPEN.GAPS.check_text(memo)


class Test_main:
    @pytest.mark.parametrize(
        "argv, answerer",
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
        self, repo, capsys, argv, answerer
    ):
        """S9, A7: one open row block whose `item:` is the text and whose
        `answerer:` is the opening as `lib/answerer.py` spells it, with the
        next id, after the memo's last block; every other line is as it was;
        the records arm passes it."""
        code, memo, out, err = run(repo, capsys, "--row", "S2 on a later act", *argv)
        assert (code, err) == (0, "")
        assert memo == added(MEMO, row_block(3, "S2 on a later act", answerer))
        line = memo.split("\n").index("unverified: 3")
        assert out.startswith(f"agentic open-row: opened the row at line {line} of ")
        assert arm(repo) == []
        assert read(memo).reading == "rows"

    def test_accepts_before_the_preflight_and_the_arm_names_it(self, repo, capsys):
        """S9: the row is read as its kind; the records arm refuses that kind
        at the preflight, with its own sentence."""
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "before-preflight"
        )
        assert (code, err) == (0, "")
        assert memo == added(MEMO, row_block(3, "S2", "before the preflight"))
        said = [said for _p, _l, said in arm(repo)]
        assert len(said) == 1 and "closes before the preflight" in said[0]

    def test_accepts_words_after_the_colon_and_writes_a_pipe_as_it_is(
        self, repo, capsys
    ):
        """S9: the words follow a colon and a space, and a block value holds
        a pipe as it stands."""
        words = "the orchestrator | after the round"
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2 a|b", "--answer", "broad-run", "--words", words
        )
        assert (code, err) == (0, "")
        assert memo == added(MEMO, row_block(3, "S2 a|b", f"the broad run: {words}"))

    def test_gives_the_row_to_the_none_block(self, repo, capsys):
        """A7: an `unverified: none` block gives way to the row."""
        (repo / ITEM / "gaps.md").write_text(NO_CHANGE, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, err) == (0, "")
        assert memo == NO_CHANGE.replace(
            none_block("all of it ran"), row_block(1, "S2", "the broad run")
        )
        assert read(memo).reading == "rows"

    def test_takes_one_more_than_the_highest_id(self, repo, capsys):
        text = MEMO.replace("unverified: 1\n", "unverified: 9\n")
        (repo / ITEM / "gaps.md").write_text(text, encoding="utf-8", newline="")
        code, memo, _out, _err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert code == 0 and "unverified: 10\n" in memo

    def test_keeps_a_memo_with_crlf_line_ends_in_them(self, repo, capsys):
        crlf = MEMO.replace("\n", "\r\n")
        (repo / ITEM / "gaps.md").write_text(crlf, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, err) == (0, "")
        assert memo == added(MEMO, row_block(3, "S2", "the broad run")).replace(
            "\n", "\r\n"
        )

    def test_begins_a_memo_from_the_template_where_none_stands(self, repo, capsys):
        """A7: the template's title with the work item's directory name, no
        second-rung section, the row in place of the template's block, and the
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
            + row_block(1, "S2", "a later act, phase 1")
            + "\n"
            + not_done
        )
        assert "Scope confirmation" not in memo
        assert read(memo).reading == "rows"
        assert arm(repo) == []

    def test_writes_the_none_block_over_a_none_block(self, repo, capsys):
        (repo / ITEM / "gaps.md").write_text(NO_CHANGE, encoding="utf-8", newline="")
        code, memo, out, err = run(repo, capsys, "--nothing", "--why", "no change")
        assert (code, err) == (0, "")
        assert memo == NO_CHANGE.replace("all of it ran", "no change")
        assert out.startswith("agentic open-row: wrote the `unverified: none` block")
        assert read(memo).reading == "none"

    def test_begins_a_memo_holding_the_none_block(self, repo, capsys):
        (repo / ITEM / "gaps.md").unlink()
        code, memo, _out, err = run(repo, capsys, "--nothing", "--why", "no change")
        assert (code, err) == (0, "")
        assert "## Not verified\n\n" + none_block("no change") + "\n## Not done" in memo
        assert read(memo).reading == "none"

    def test_refuses_the_none_block_over_a_row(self, repo, capsys):
        """A7: a memo holding a row, open or closed."""
        code, memo, _out, err = run(repo, capsys, "--nothing", "--why", "x")
        assert (code, memo) == (1, MEMO)
        assert "holds a row, which the `unverified: none` block" in err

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
                "a block cannot hold the path 'a`b.yml'",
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
        """S10: `agentic close-row` finds a row by a text its `item:` holds,
        so a text an open row holds would find two, and a text that holds an
        open row's item leaves that row no text of its own."""
        code, memo, _out, err = run(repo, capsys, "--row", row, "--answer", "broad-run")
        assert (code, memo) == (1, MEMO)
        assert "hold one the other" in err and "at line 5" in err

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
            (["--row", " S2", "--answer", "broad-run"], "no white space"),
            (["--row", "<what>", "--answer", "broad-run"], "placeholder"),
        ],
        ids=[
            "lf",
            "cr",
            "blank text",
            "words with a break",
            "blank words",
            "reason with a break",
            "empty reason",
            "leading white space",
            "a placeholder",
        ],
    )
    def test_refuses_a_value_a_block_cannot_hold(self, repo, capsys, argv, said):
        (repo / ITEM / "gaps.md").write_text(NO_CHANGE, encoding="utf-8", newline="")
        code, memo, _out, err = run(repo, capsys, *argv)
        assert (code, memo) == (1, NO_CHANGE)
        assert said in err, err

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

    @pytest.mark.parametrize(
        "bad, said",
        [
            (OLD, "is the head of the table"),
            ("## Not verified\n\n- nothing\n  why: x\n", "holds no row block"),
            (
                MEMO.replace("state: open", "state: Open"),
                "a state is `open` or `closed`",
            ),
        ],
        ids=["old form", "no block", "unread"],
    )
    def test_refuses_a_memo_its_reader_cannot_count(self, repo, capsys, bad, said):
        """A7: the memo is unchanged."""
        (repo / ITEM / "gaps.md").write_text(bad, encoding="utf-8", newline="")
        code, memo, _out, err = run(
            repo, capsys, "--row", "S2", "--answer", "broad-run"
        )
        assert (code, memo) == (1, bad)
        assert said in err, err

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
        assert OPEN.main([str(tmp_path / "none"), "--nothing", "--why", "x"]) == 2
        assert "is not a directory" in capsys.readouterr().err
        memo = repo / ITEM / "gaps.md"
        memo.write_bytes(b"\xff\xfe not utf-8")
        assert OPEN.main([str(repo / ITEM), "--nothing", "--why", "x"]) == 2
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
            ["--nothing"],
            ["--nothing", "--why", "x", "--row", "S2"],
            ["--nothing", "--why", "x", "--words", "x"],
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
            "the block with no why",
            "a row with the block",
            "words with the block",
        ],
    )
    def test_refuses_arguments_with_exit_2(self, repo, argv):
        with pytest.raises(SystemExit) as stopped:
            OPEN.main([str(repo / ITEM), *argv])
        assert stopped.value.code == 2


class Test_answerer_value:
    def test_accepts_the_opening_alone_or_with_its_words(self):
        assert OPEN.answerer_value("broad-run", None, None) == "the broad run"
        assert OPEN.answerer_value("later-act", "2", "the settle") == (
            "a later act, phase 2: the settle"
        )

    def test_refuses_a_coordinate_the_hole_cannot_hold(self):
        with pytest.raises(ValueError, match="cannot hold"):
            OPEN.answerer_value("later-act", "two", None)


class Test_row_pairs:
    def test_accepts_the_keys_of_an_open_row_in_order(self):
        assert [key for key, _ in OPEN.row_pairs(2, "a", "b")] == [
            "unverified:",
            "item:",
            "answerer:",
            "state:",
        ]

    def test_refuses_a_closure_on_an_open_row(self):
        assert "closure:" not in [key for key, _ in OPEN.row_pairs(1, "a", "b")]


class Test_none_pairs:
    def test_accepts_the_block_that_says_the_memo_holds_no_row(self):
        assert OPEN.none_pairs("x") == [("unverified:", "none"), ("grounds:", "x")]

    def test_refuses_the_keys_of_a_row(self):
        keys = [key for key, _ in OPEN.none_pairs("x")]
        assert "item:" not in keys and "state:" not in keys


class Test_with_block:
    def test_accepts_a_memo_whose_last_block_ends_with_no_line_end(self):
        text = "## Not verified\n\n" + FIRST.rstrip("\n")
        block = row_block(2, "S2", "the broad run")
        after = OPEN.with_block(text, block)
        assert after == "## Not verified\n\n" + FIRST + "\n" + block
        assert read(after).reading == "rows"

    def test_refuses_to_join_a_block_to_the_line_that_follows(self):
        text = "## Not verified\n\n" + FIRST + "prose\n"
        after = OPEN.with_block(text, row_block(2, "S2", "x"))
        assert after.endswith("```\n\nprose\n")
        assert read(after).reading == "rows"


class Test_reads_back:
    NEW = (3, "S2", "the broad run")

    def test_accepts_one_open_row_more_and_the_others_as_they_were(self):
        after = added(MEMO, row_block(3, "S2", "the broad run"))
        assert OPEN.reads_back(MEMO, after, self.NEW) is None

    def test_refuses_another_row_changed_or_a_value_changed(self):
        after = added(MEMO, row_block(3, "S2", "the broad run")).replace(
            "item: S1 on", "item: S1 in"
        )
        assert OPEN.reads_back(MEMO, after, self.NEW) == ""
        after = added(MEMO, row_block(3, "S2", "the broad run: x"))
        assert OPEN.reads_back(MEMO, after, self.NEW) == ""

    def test_refuses_a_memo_the_reader_refuses(self):
        after = added(MEMO, row_block(1, "S2", "the broad run"))
        said = OPEN.reads_back(MEMO, after, (1, "S2", "the broad run"))
        assert said.startswith("; the reader says at line ") and "id 1" in said

    def test_refuses_a_memo_that_reads_as_rows_after_the_none_block(self):
        assert OPEN.reads_back(None, MEMO, None) == ""

    def test_refuses_to_write_a_memo_that_does_not_read_back(
        self, repo, capsys, monkeypatch
    ):
        """The row the composed text does not hold is refused, and nothing is
        written."""
        monkeypatch.setattr(OPEN, "composed", lambda memo, title, block: (memo, ""))
        code, memo, _out, err = run(
            repo, capsys, "--row", "S9", "--answer", "broad-run"
        )
        assert code == 1 and "does not return the new block" in err, (code, err)
        assert memo == MEMO


test_census = census_case(TARGET)
