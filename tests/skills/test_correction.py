"""`skills/implement/scripts/correction.py`, `agentic correct`, one class per
function.

A case builds a git repository under its `tmp_path` holding one work item's
frame, commits it, edits the working tree as the orchestrator would, writes
a correction file beside the repository and runs the command's `main`. A
placement is read back through the settle's reader of the table,
`settle.py#plan_rows`, so a row is judged by the reader that reads it and by
no spelling this file chose (#2049, S1 to S11 of its design).
"""

import os
import pathlib

import conftest
import pytest
from conftest import census_case, commit_everything, git_out, git_repo, load_module

TARGET = "skills/implement/scripts/correction.py"

ROOT = pathlib.Path(conftest.ROOT)
CORRECT = load_module(ROOT / TARGET, "correction_under_test")
SETTLE = CORRECT.SETTLE

ITEM = "agentory/threads/1-item"

DESIGN = (
    "# Design: item\n\n"
    "## Scope\n\n1. **One.** The command.\n\n"
    "## User scenarios & acceptance *(mandatory)*\n\n"
    "| Scenario | Given / When / Then | Verifiable how |\n|---|---|---|\n"
    "| S1 | given | a case |\n\n"
    "## Rule changes\n\n- add\n  file: docs/a.md\n  section: A\n  to: one\n\n"
    "## Removes\n\n| Removes | Coordinate | Where it lands, or why it can go |\n"
    "|---|---|---|\n| a | b | c |\n\n"
    "Framed 2026-12-20 by framer, before the build.\n"
)
PLAN = (
    "# Implementation Plan: item\n\n"
    "## Phases\n\n| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n| 1 | nothing | it | `bin/test` | |\n\n"
    "## Operational impact\n\n- **A new command.** It reads git.\n\n"
    "## Judgments of the run\n\n"
    "| Date | Judgment | Grounds | Judged against |\n|---|---|---|---|\n"
    "| 2026-12-20 | What is the prefix? `feat`. | a reason | a document |\n"
)
QUESTIONS = (
    "# Questions: item\n\n| # | Summary | Question | Status |\n"
    "|---|---|---|---|\n| Q1 | s | q | open |\n"
)

# Each part H2 compares, as a `corrects` line names it, and the edit that
# rewrites it in the working tree: `(file, old, new)`.
PARTS = {
    "`frame/design.md` *Rule changes*, the first operation": (
        "frame/design.md",
        "  to: one\n",
        "  to: two\n",
    ),
    "`frame/design.md` *Removes*, the row of `a`": (
        "frame/design.md",
        "| a | b | c |",
        "| a | b | d |",
    ),
    "`frame/plan.md` *Phases*, phase 1's *Verified by* cell": (
        "frame/plan.md",
        "`bin/test` |",
        "`bin/test -q` |",
    ),
    "`frame/plan.md` *Operational impact*, which names git": (
        "frame/plan.md",
        "It reads git.",
        "It reads git and a file.",
    ),
    "`frame/questions.md` Q1": ("frame/questions.md", "| q |", "| q? |"),
}


def item_files(item, design=DESIGN, plan=PLAN, questions=QUESTIONS):
    """The frame files written under ITEM, a path."""
    frame = item / "frame"
    frame.mkdir(parents=True, exist_ok=True)
    for name, text in (
        ("design.md", design),
        ("plan.md", plan),
        ("questions.md", questions),
    ):
        (frame / name).write_text(text, encoding="utf-8", newline="")


def committed(tmp_path, **texts):
    """`(repository, item)`: a repository under TMP_PATH whose HEAD holds the
    work item's frame, TEXTS replacing a file's text by its keyword."""
    repo = git_repo(tmp_path / "repo")
    item = repo / ITEM
    item_files(item, **texts)
    commit_everything(repo, "frame")
    return repo, item


def edit(item, path, old, new):
    """The file PATH of ITEM with OLD replaced by NEW, which it must hold."""
    target = item / path
    text = target.read_text(encoding="utf-8")
    assert old in text, (path, old)
    target.write_text(text.replace(old, new), encoding="utf-8", newline="")


def correction(*corrects, holds="the new statement", **fields):
    """A `- correct` item naming CORRECTS, one line each."""
    values = {
        "date": "2026-12-21",
        "holds": holds,
        "grounds": "a round's finding",
        "against": "`skills/implement/decisions-after-the-frame.md`",
        **fields,
    }
    lines = ["- correct", f"  date: {values['date']}", "  corrects:"]
    lines += [f"    {said}" for said in corrects]
    lines += [f"  {name}: {values[name]}" for name in ("holds", "grounds", "against")]
    return "\n".join(lines) + "\n"


def run(tmp_path, item, text, capsys, *extra):
    """`(exit code, plan text after, stdout, stderr)` of the command over
    ITEM and the correction file TEXT, written beside the repository."""
    path = tmp_path / "correction.txt"
    path.write_text(text, encoding="utf-8", newline="")
    code = CORRECT.main([str(item), str(path), *extra])
    out = capsys.readouterr()
    plan = (item / "frame" / "plan.md").read_bytes().decode("utf-8")
    return code, plan, out.out, out.err


def judgments(plan):
    """The rows the settle's reader returns, without their lines, and what
    it names as unread."""
    rows, unread = SETTLE.plan_rows(plan)
    return [tuple(cells) for _line, *cells in rows], unread


class Test_main:
    def test_accepts_a_row_naming_no_compared_part(self, tmp_path, capsys):
        """S1: the table's last row is H3's, the reader returns its four
        values, every other line of the plan is as it was, and the exit is
        0."""
        _repo, item = committed(tmp_path)
        text = correction("`frame/design.md` *Scope* item 1")
        code, plan, out, err = run(tmp_path, item, text, capsys)
        assert (code, err) == (0, "")
        assert "placed 1 correction row in" in out
        row = (
            "2026-12-21",
            "Which frame statement this corrects: `frame/design.md` *Scope* item "
            "1. In their place: the new statement",
            "a round's finding",
            "`skills/implement/decisions-after-the-frame.md`",
        )
        rows, unread = judgments(plan)
        assert unread == []
        assert rows[-1] == row
        assert plan == PLAN + CORRECT._row(row) + "\n"

    @pytest.mark.parametrize("named", sorted(PARTS))
    def test_refuses_a_named_part_that_stands_as_head_holds_it(
        self, tmp_path, capsys, named
    ):
        """S2, for each member of H2's list: exit 1, the plan unchanged, and
        one line naming the `corrects` line, the part and the commit."""
        repo, item = committed(tmp_path)
        head = git_out(repo, "rev-parse", "HEAD")
        code, plan, _out, err = run(tmp_path, item, correction(named), capsys)
        assert code == 1
        assert plan == PLAN
        lines = err.strip().split("\n")
        assert len(lines) == 1, err
        shown = "`frame/questions.md`"
        if "questions" not in named:
            shown = named[: named.index("*", named.index("*") + 1) + 1]
        assert f"correction.txt:4: {shown} stands as HEAD ({head[:12]})" in lines[0]

    @pytest.mark.parametrize("named", sorted(PARTS))
    def test_accepts_a_named_part_rewritten_in_the_working_tree(
        self, tmp_path, capsys, named
    ):
        """S3: the part edited and not committed, as an `Edit` of the
        orchestrator's or a framer's fold leaves it."""
        _repo, item = committed(tmp_path)
        edit(item, *PARTS[named])
        code, plan, _out, err = run(tmp_path, item, correction(named), capsys)
        assert (code, err) == (0, "")
        assert judgments(plan)[0][-1][1].startswith(
            "Which frame statement this corrects: " + named
        )

    def test_refuses_a_rewrite_an_earlier_commit_holds_until_since_names_its_parent(
        self, tmp_path, capsys
    ):
        """S4: the part rewritten in a commit and unchanged since is refused
        against HEAD, and placed with `--since` the commit before it."""
        repo, item = committed(tmp_path)
        before = git_out(repo, "rev-parse", "HEAD")
        named = "`frame/plan.md` *Phases*, phase 1's *Verified by* cell"
        edit(item, *PARTS[named])
        commit_everything(repo, "the rewrite")
        code, plan, _out, err = run(tmp_path, item, correction(named), capsys)
        assert code == 1 and "stands as HEAD" in err
        code, plan, _out, err = run(
            tmp_path, item, correction(named), capsys, "--since", before
        )
        assert (code, err) == (0, "")
        assert len(judgments(plan)[0]) == 2

    @pytest.mark.parametrize("since", ["no-such-ref", "--all"])
    def test_refuses_a_since_git_does_not_resolve_with_exit_2(
        self, tmp_path, capsys, since
    ):
        """S4: a `--since` git does not resolve exits 2 and writes nothing."""
        _repo, item = committed(tmp_path)
        text = correction("`frame/design.md` *Scope* item 1")
        code, plan, _out, err = run(tmp_path, item, text, capsys, f"--since={since}")
        assert code == 2 and plan == PLAN
        assert f"--since {since} names no commit" in err

    def test_refuses_a_coordinate_the_work_item_does_not_hold(self, tmp_path, capsys):
        """S5: a path naming no file of the work item, a line with no code
        span, a design or plan line with no heading, and a heading that file
        does not hold at level 2, each named at its line."""
        _repo, item = committed(tmp_path)
        text = correction(
            "`frame/nothing.md` the line",
            "*Scope* of the design",
            "`frame/design.md`, the scope",
            "`frame/plan.md` *Technical context*",
            "`../1-item/frame/plan.md` *Phases*",
        )
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == PLAN
        lines = err.strip().split("\n")
        # The command names the correction file as it was given, with the
        # platform's separators, so its file name is taken by the platform's
        # own rule.
        assert [os.path.basename(line.split(": ", 2)[1]) for line in lines] == [
            "correction.txt:4",
            "correction.txt:5",
            "correction.txt:6",
            "correction.txt:7",
            "correction.txt:8",
        ]
        assert "`frame/nothing.md` names no file" in lines[0]
        assert "opens with no code span" in lines[1]
        assert "is named with no `*<heading>*`" in lines[2]
        assert "holds no level-2 heading" in lines[3] and "`Phases`" in lines[3]
        assert "`../1-item/frame/plan.md` names no file" in lines[4]

    def test_accepts_a_heading_that_holds_asterisks_matched_whole(
        self, tmp_path, capsys
    ):
        """S5: `User scenarios & acceptance *(mandatory)*` is a heading of
        the design, named whole between its asterisks."""
        _repo, item = committed(tmp_path)
        text = correction(
            "`frame/design.md` *User scenarios & acceptance *(mandatory)**, S1",
            "`routing.md` is no file here",
        )
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and "`routing.md` names no file" in err and plan == PLAN
        assert "mandatory" not in err
        (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
        code, _plan, _out, err = run(tmp_path, item, text, capsys)
        assert (code, err) == (0, "")

    @pytest.mark.parametrize(
        "text, line, why",
        [
            ("prose\n" + correction("`frame/plan.md` *Phases*"), 1, "outside an item"),
            ("- nothing\n  why: no\n", 1, "no item of a correction file"),
            (
                correction("`routing.md`").replace("  date: 2026-12-21\n", ""),
                1,
                "needs `date`",
            ),
            (correction("`routing.md`", grounds=""), 6, "`grounds` is empty"),
            (correction("`routing.md`") + "  date: again\n", 8, "`date` given twice"),
            (
                correction("`routing.md`") + "  why: extra\n",
                8,
                "not a field of `correct`",
            ),
        ],
    )
    def test_refuses_a_file_its_grammar_refuses(
        self, tmp_path, capsys, text, line, why
    ):
        """S6: the line is named and nothing is written."""
        _repo, item = committed(tmp_path)
        (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == PLAN
        assert f"correction.txt:{line}: " in err and why in err, err

    def test_refuses_a_file_with_no_item(self, tmp_path, capsys):
        """S6."""
        _repo, item = committed(tmp_path)
        code, plan, _out, err = run(tmp_path, item, "\n\n", capsys)
        assert code == 1 and plan == PLAN
        assert "holds no `- correct` item" in err

    def test_accepts_several_items_in_the_files_order(self, tmp_path, capsys):
        """S7: each row in the file's order."""
        _repo, item = committed(tmp_path)
        text = correction("`frame/design.md` *Scope* item 1", holds="first")
        text += correction("`frame/design.md` *Scope* item 1", holds="second")
        code, plan, out, _err = run(tmp_path, item, text, capsys)
        assert code == 0 and "placed 2 correction rows" in out
        rows = judgments(plan)[0]
        assert [r[1].rsplit(": ", 1)[1] for r in rows[1:]] == ["first", "second"]

    def test_refuses_every_item_where_the_second_is_refused(self, tmp_path, capsys):
        """S7: a refused second item places none."""
        _repo, item = committed(tmp_path)
        text = correction("`frame/design.md` *Scope* item 1", holds="first")
        text += correction("`frame/plan.md` *Phases*", holds="second")
        code, plan, out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == PLAN and out == ""
        assert "correction.txt:11: `frame/plan.md` *Phases* stands as" in err

    def test_refuses_the_same_file_run_twice(self, tmp_path, capsys):
        """S8: the table already holds the row, so the second run places
        nothing; two items composing one row are refused as well."""
        _repo, item = committed(tmp_path)
        text = correction("`frame/design.md` *Scope* item 1")
        assert run(tmp_path, item, text, capsys)[0] == 0
        once = (item / "frame" / "plan.md").read_text(encoding="utf-8")
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == once
        assert "already holds this item's row, at line 18" in err
        code, plan, _out, err = run(
            tmp_path, item, correction("`routing.md`") * 2, capsys
        )
        assert code == 1 and "is the row of the item at line 1" in err

    @pytest.mark.parametrize(
        "plan, why",
        [
            (
                PLAN.replace("## Judgments of the run", "## Judgments"),
                "holds no `## Judgments of the run`",
            ),
            (
                PLAN.replace("| Judged against |", "| Against |"),
                "holds no `| Date | Judgment | Grounds | Judged against |` table",
            ),
            (PLAN + "text\n", "a line with no pipe"),
            (
                PLAN + "\n## judgments of the run\n",
                "opens like `## Judgments of the run`",
            ),
        ],
    )
    def test_refuses_a_plan_its_reader_does_not_read(self, tmp_path, capsys, plan, why):
        """S9: the reader's sentence is printed and nothing is written."""
        _repo, item = committed(tmp_path, plan=plan)
        text = correction("`frame/design.md` *Scope* item 1")
        code, after, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and after == plan
        assert why in err, err

    def test_refuses_a_missing_plan_or_correction_file_with_exit_2(
        self, tmp_path, capsys
    ):
        """S9: no `frame/plan.md`, a correction file that cannot be read, and
        a work item that is no directory each exit 2."""
        _repo, item = committed(tmp_path)
        text = tmp_path / "correction.txt"
        text.write_text(correction("`routing.md`"), encoding="utf-8")
        assert CORRECT.main([str(item), str(tmp_path / "none.txt")]) == 2
        assert "none.txt could not be read" in capsys.readouterr().err
        assert CORRECT.main([str(tmp_path / "gone"), str(text)]) == 2
        assert "is not a directory" in capsys.readouterr().err
        (item / "frame" / "plan.md").unlink()
        assert CORRECT.main([str(item), str(text)]) == 2
        assert "plan.md could not be read" in capsys.readouterr().err

    def test_accepts_an_untracked_work_item_naming_each_part_not_compared(
        self, tmp_path, capsys
    ):
        """S10: the commit holds no copy of the file, so the part is named as
        not compared and the row is placed; the hand-written row is as it
        was and nothing is said of it."""
        repo = git_repo(tmp_path / "repo")
        item = repo / ITEM
        item_files(item)
        named = "`frame/plan.md` *Phases*, phase 1's *Verified by* cell"
        code, plan, _out, err = run(tmp_path, item, correction(named), capsys)
        assert code == 0
        lines = err.strip().split("\n")
        assert len(lines) == 1
        assert "correction.txt:4: `frame/plan.md` *Phases* was not compared" in err
        assert plan.startswith(PLAN)

    def test_accepts_a_git_that_does_not_answer_as_not_compared(
        self, tmp_path, capsys, monkeypatch
    ):
        """S10: git gives no answer, so nothing is compared and the row is
        placed."""
        _repo, item = committed(tmp_path)

        def unrun(root, *args, **kwargs):
            raise CORRECT.gitcmd.Unrun(["git", *args], "git: not found")

        monkeypatch.setattr(CORRECT.gitcmd, "git", unrun)
        code, plan, _out, err = run(
            tmp_path, item, correction("`frame/questions.md` Q1"), capsys
        )
        assert code == 0
        assert "`frame/questions.md` was not compared, since git names no commit" in err
        assert len(judgments(plan)[0]) == 2

    def test_refuses_a_write_that_fails_with_exit_2(
        self, tmp_path, capsys, monkeypatch
    ):
        """S11: the plan holds its old text, and nothing is left beside it."""
        _repo, item = committed(tmp_path)

        def broken(src, dst):
            raise PermissionError("denied")

        monkeypatch.setattr(os, "replace", broken)
        text = correction("`frame/design.md` *Scope* item 1")
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 2 and plan == PLAN
        assert "plan.md could not be written" in err
        assert sorted(p.name for p in (item / "frame").iterdir()) == [
            "design.md",
            "plan.md",
            "questions.md",
        ]

    def test_accepts_crlf_ends_and_a_value_holding_a_pipe(self, tmp_path, capsys):
        """H3: the row takes the line end of the line above it, and a `|` in
        a value reads back as given."""
        crlf = PLAN.replace("\n", "\r\n")
        _repo, item = committed(tmp_path, plan=crlf)
        text = correction("`routing.md`", holds="a | b")
        (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
        code, plan, _out, _err = run(tmp_path, item, text, capsys)
        assert code == 0
        assert plan.startswith(crlf) and plan.endswith(" |\r\n")
        assert plan.replace("\r\n", "").count("\n") == 0
        assert judgments(plan)[0][-1][1].endswith("In their place: a | b")

    def test_refuses_a_value_that_does_not_read_back(self, tmp_path, capsys):
        """H3: an escaped pipe in a value would be written as a cell the
        reader stops at, so the item is refused."""
        _repo, item = committed(tmp_path)
        (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
        text = correction("`routing.md`", holds="a \\| b")
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == PLAN
        assert "correction.txt:1: its row would not read back" in err

    def test_refuses_only_the_item_whose_row_does_not_read_back_alone(
        self, tmp_path, capsys
    ):
        """Round 1, finding 1: the reader stops at the first row it cannot
        read, so one item's escaped pipe once named every item of the file.
        Only the item whose row fails alone is named, with the reader's own
        sentence, and the item after it, whose row reads back, is not."""
        _repo, item = committed(tmp_path)
        (item / "routing.md").write_text("# Routing\n", encoding="utf-8")
        text = correction("`routing.md`", holds="a \\| b")
        text += correction("`routing.md`", holds="plain second")
        code, plan, _out, err = run(tmp_path, item, text, capsys)
        assert code == 1 and plan == PLAN
        lines = err.strip().split("\n")
        assert len(lines) == 1, err
        assert "correction.txt:1: its row would not read back" in lines[0]
        assert (
            "; the reader says: has a `Date | Judgment | Grounds | Judged" in (lines[0])
        )
        assert "correction.txt:8:" not in err


class Test_place:
    def test_accepts_the_row_after_the_delimiter_of_an_empty_table(self, tmp_path):
        """H3: a table with no row takes the row under its delimiter row, and
        a value broken over lines lands as one line."""
        (tmp_path / "frame").mkdir()
        (tmp_path / "routing.md").write_text("x\n", encoding="utf-8")
        plan = PLAN[: PLAN.index("| 2026-12-20")] + "\n## After\n"
        text = correction("`routing.md`", holds="one\n    two")
        new, refusals, notices, count = CORRECT.place(
            str(tmp_path), plan, "frame/plan.md", text, "c", None, "no commit"
        )
        assert (refusals, notices, count) == ([], [], 1)
        assert new.endswith(
            "|---|---|---|---|\n| 2026-12-21 | Which frame statement "
            "this corrects: `routing.md`. In their place: one two | "
            "a round's finding | `skills/implement/decisions-after-the-frame.md` |"
            "\n\n## After\n"
        )

    def test_refuses_a_plan_with_no_judgments_section(self, tmp_path):
        """S9."""
        (tmp_path / "routing.md").write_text("x\n", encoding="utf-8")
        new, refusals, _notices, count = CORRECT.place(
            str(tmp_path),
            "# Plan\n",
            "frame/plan.md",
            correction("`routing.md`"),
            "c",
            None,
            "no commit",
        )
        assert (new, count) == (None, 0)
        assert refusals == [
            "`frame/plan.md` holds no `## Judgments of the run`, so no row was placed"
        ]


class Test_coordinate:
    def test_accepts_the_longest_heading_the_line_names(self, tmp_path):
        """H2: of two headings the line could name, the longer."""
        item_files(tmp_path, plan="# P\n\n## Phases\n\n## Phases* two\n")
        found, why = CORRECT.coordinate(str(tmp_path), "`frame/plan.md` *Phases* two*")
        assert (found, why) == (("frame/plan.md", "Phases* two"), None)
        found, _ = CORRECT.coordinate(str(tmp_path), "`frame/questions.md` anything")
        assert found == ("frame/questions.md", None)

    def test_refuses_a_heading_below_level_two_or_inside_a_fence(self, tmp_path):
        """H2: a level-3 heading and a heading in a fence are no level-2
        heading of the file."""
        item_files(tmp_path, plan="# P\n\n### Phases\n\n```\n## Removes\n```\n")
        for said in ("`frame/plan.md` *Phases*", "`frame/plan.md` *Removes*"):
            found, why = CORRECT.coordinate(str(tmp_path), said)
            assert found is None and "its level-2 headings are: none" in why


class Test_part:
    def test_accepts_every_line_up_to_the_next_heading_of_level_two_or_higher(self):
        text = "# T\n\n## A\n\none\n### sub\ntwo\n## B\n\nthree\n# C\nfour\n"
        assert CORRECT.part(text, "A") == (("", "one", "### sub", "two"),)
        assert CORRECT.part(text, "B") == (("", "three"),)
        assert CORRECT.part(text, None) == (tuple(text.rstrip("\n").split("\n")),)

    def test_refuses_to_read_a_line_end_as_a_difference(self):
        """A copy whose lines end `\\r\\n` is the part a copy ending `\\n`
        is, line for line."""
        text = "## A\nx\n"
        assert CORRECT.part(text.replace("\n", "\r\n"), "A") == CORRECT.part(text, "A")
        assert CORRECT.part(text, "B") == ()

    def test_refuses_a_heading_of_the_same_name_below_level_two(self):
        """H2: a part is under a level-2 heading, so a level-3 heading of the
        same text is a line of the part above it and no part of its own."""
        text = "## A\nx\n### A\ny\n"
        assert CORRECT.part(text, "A") == (("x", "### A", "y"),)


class Test_compare:
    def test_accepts_a_part_that_differs_from_the_commit(self, tmp_path):
        repo, item = committed(tmp_path)
        head = git_out(repo, "rev-parse", "HEAD")
        edit(item, "frame/plan.md", "It reads git.", "It reads more.")
        assert CORRECT.compare(
            str(item), "frame/plan.md", "Operational impact", head, "HEAD"
        ) == (None, None)

    def test_refuses_a_part_equal_to_the_commits(self, tmp_path):
        repo, item = committed(tmp_path)
        head = git_out(repo, "rev-parse", "HEAD")
        refusal, notice = CORRECT.compare(
            str(item), "frame/design.md", "Removes", head, "HEAD"
        )
        assert notice is None
        assert refusal.startswith("`frame/design.md` *Removes* stands as HEAD holds it")


class Test_resolve:
    def test_accepts_a_revision_git_resolves(self, tmp_path):
        repo, item = committed(tmp_path)
        assert CORRECT.resolve(str(item), "HEAD") == (
            git_out(repo, "rev-parse", "HEAD"),
            "",
        )

    def test_refuses_an_option_and_a_name_git_does_not_resolve(self, tmp_path):
        _repo, item = committed(tmp_path)
        assert CORRECT.resolve(str(item), "-p") == (
            None,
            "git reads a revision that opens with `-` as an option",
        )
        commit, why = CORRECT.resolve(str(item), "nothing-here")
        assert commit is None and why


class Test_read_items:
    def test_accepts_each_coordinate_with_its_own_line(self):
        text = "\n" + correction("`a.md` one", "`b.md` two")
        read, refusals = CORRECT.read_items(text, "c")
        assert refusals == []
        assert [(line, named) for line, _values, named in read] == [
            (2, [(5, "`a.md` one"), (6, "`b.md` two")])
        ]

    def test_refuses_an_item_of_another_kind(self):
        read, refusals = CORRECT.read_items("- add\n  file: x\n", "c")
        assert read == []
        assert refusals == [
            "c:1: `- add` is no item of a correction file, whose items are `- correct`"
        ]


class Test_cells:
    def test_accepts_the_four_cells_h3_gives(self):
        values = {
            "date": "2026-12-21",
            "corrects": "`a.md` one\n`b.md` two",
            "holds": "new\nwords",
            "grounds": "g",
            "against": "a",
        }
        assert CORRECT.cells(values) == (
            "2026-12-21",
            "Which frame statement this corrects: `a.md` one; `b.md` two. In "
            "their place: new words",
            "g",
            "a",
        )

    def test_refuses_to_keep_a_blank_line_of_a_value(self):
        values = {
            "date": "d",
            "corrects": "`a.md`\n\n",
            "holds": "x\n\n  y",
            "grounds": "g",
            "against": "a",
        }
        assert CORRECT.cells(values)[1].endswith("`a.md`. In their place: x y")


test_census = census_case(TARGET)
