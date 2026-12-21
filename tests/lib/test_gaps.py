"""`lib/gaps.py`, one class per function.

The reader of a closing memo: a block's keys, one memo's text or file, and a
work item's open rows and notices. The readers run in the process on texts,
with no git; `Test_open_record_rows` reads the world of work items a settle
can remove, which `tests/skills/test_unverified_check.py` builds once and
this file imports.
"""

import os
import re

import pytest
import test_unverified_check
from conftest import ROOT, census_case, load_lib_module
from test_unverified_check import (
    CANONICAL,
    CLOSED_ITEM,
    OPEN_ITEM,
    TABLE,
    TUI,
    WINDOWS,
    WORK,
    memo,
    memo_at,
    none_block,
    row_block,
    section,
)

TARGET = "lib/gaps.py"

GAPS = load_lib_module("gaps.py", "gaps_for_its_own_file")
# The world of work items a settle can remove, a fixture built once in the
# file this one imports it from.
settle = test_unverified_check.settle

HEAD = "| Item | Who must answer |"


def line_of(text, needle):
    """The line number TEXT gives its first line that is NEEDLE."""
    return text.split("\n").index(needle) + 1


def rows_of(text):
    found = GAPS.check_text(text)
    return found.reading, [(r.id, r.item, r.answerer, r.state) for r in found.rows]


def reads_unread(text):
    """The refusals of TEXT, which has to read `unread`."""
    found = GAPS.check_text(text)
    assert found.reading == GAPS.UNREAD, found
    assert found.errors, found
    return found.errors


class Test_is_open:
    def test_accepts_the_open_state(self):
        (row, _) = GAPS.check_text(CANONICAL).rows
        assert GAPS.is_open(row) is True

    def test_refuses_the_closed_state(self):
        (row,) = GAPS.check_text(
            section(row_block(2, "a thing", "someone", "a run"))
        ).rows
        assert GAPS.is_open(row) is False


class Test_said:
    def test_accepts_a_row_as_its_id_item_and_answerer(self):
        (row, _) = GAPS.check_text(CANONICAL).rows
        assert GAPS.said(row) == (
            "1  how the gate renders in a TUI  —  user, on the next session"
        )

    def test_refuses_to_print_the_closure(self):
        (row,) = GAPS.check_text(section(row_block(1, "a", "b", "the closure"))).rows
        assert "the closure" not in GAPS.said(row)


class Test_none_block:
    def test_accepts_the_none_block(self):
        (block,) = GAPS.check_text(section(none_block())).blocks
        assert GAPS.none_block(block) is True

    def test_refuses_a_row_block(self):
        (block,) = GAPS.check_text(section(TUI)).blocks
        assert GAPS.none_block(block) is False


class Test_check_text:
    def test_accepts_the_rows_of_a_memo_as_rows(self):
        found = GAPS.check_text(memo(CANONICAL))
        assert found.reading == GAPS.ROWS and not found.errors, found
        assert [(r.id, r.item, r.answerer, r.closure) for r in found.rows] == [
            (1, "how the gate renders in a TUI", "user, on the next session", None),
            (
                2,
                "whether Windows hooks fire",
                "a maintainer with a Windows machine",
                None,
            ),
        ]

    def test_gives_a_row_its_block_line_and_each_keys_line(self):
        text = section(TUI)
        (row,) = GAPS.check_text(text).rows
        assert row.line == line_of(text, "```aicd")
        assert row.lines["state:"] == line_of(text, "state: open")

    def test_reads_a_closed_row_with_its_closure(self):
        (row,) = GAPS.check_text(
            section(row_block(4, "a thing", "someone", "ran `x` at `abc1234`"))
        ).rows
        assert (row.id, row.state, row.closure) == (
            4,
            "closed",
            "ran `x` at `abc1234`",
        )

    def test_reads_the_none_block_as_none(self):
        found = GAPS.check_text(memo(section(none_block())))
        assert (found.reading, found.rows, found.errors) == (GAPS.NONE, [], [])

    def test_reads_a_block_the_other_opener_opens(self):
        assert rows_of(section(TUI.replace("```aicd", "```iadd")))[0] == GAPS.ROWS

    @pytest.mark.parametrize(
        "text",
        [
            "## Not done\n\n" + TUI,
            TUI + "\n# Closing memo\n",
            "## Not verified\n\nprose\n\n## Not verified\n\n" + TUI,
            "no heading at all\n\n" + TUI,
        ],
        ids=[
            "under another section",
            "above the first heading",
            "under a second heading",
            "no heading",
        ],
    )
    def test_reads_a_row_wherever_it_stands(self, text):
        """A6."""
        reading, rows = rows_of(text)
        assert reading == GAPS.ROWS and rows[0][3] == "open", rows

    @pytest.mark.parametrize(
        "old, new, says",
        [
            (
                "answerer: user, on the next session\nstate: open",
                "state: open\nanswerer: user, on the next session",
                "stands after",
            ),
            ("state: open", "state: open\nstate: open", "a second `state:`"),
            ("item: how the gate renders in a TUI\n", "", "no `item:` line"),
            ("answerer: user, on the next session\n", "", "no `answerer:` line"),
            ("state: open\n", "", "no `state:` line"),
            ("state: open", "state: Closed", "a state is `open` or `closed`"),
            ("state: open", "state: done", "a state is `open` or `closed`"),
            ("state: open", "state: closed", "holds a `closure:` line"),
            ("state: open", "state: open\nclosure: a run", "holds no `closure:`"),
            ("state: open", "state: open\ngrounds: x", "belongs to the"),
            ("item: how", "item:  how", "no white space"),
            (
                "item: how the gate renders in a TUI",
                "item: <what was not verified>",
                "placeholder",
            ),
            ("item: how the gate renders in a TUI", "item:", "item:"),
            ("unverified: 1", "unverified: 01", "a row's number"),
            ("unverified: 1", "unverified: 0", "a row's number"),
            ("unverified: 1", "unverified: " + "1" * 16, "a row's number"),
            ("state: open", "state: open\n", "a blank line"),
            ("state: open", "state: open\nwho: me", "no field of a memo block"),
        ],
        ids=[
            "a key out of order",
            "a key twice",
            "no item",
            "no answerer",
            "no state",
            "a capitalised state",
            "another state",
            "closed with no closure",
            "open with a closure",
            "a row with grounds",
            "a value opening with white space",
            "a placeholder value",
            "an empty value",
            "a leading zero",
            "zero",
            "sixteen digits",
            "a blank line in the block",
            "a key of no kind",
        ],
    )
    def test_refuses_a_block_of_the_form(self, old, new, says):
        """A3, each member one case."""
        assert old in TUI
        errors = reads_unread(section(TUI.replace(old, new, 1)))
        assert says in errors[0][1], errors

    @pytest.mark.parametrize(
        "block, says",
        [
            ("```aicd\nunverified: none\n```\n", "holds a `grounds:` line"),
            (
                "```aicd\nunverified: none\nitem: x\ngrounds: y\n```\n",
                "holds `grounds:` and no `item:`",
            ),
            (
                "```aicd\nunverified: none\ngrounds: <why>\n```\n",
                "placeholder",
            ),
        ],
        ids=["no grounds", "a row's key", "a placeholder"],
    )
    def test_refuses_a_none_block_the_form_does_not_hold(self, block, says):
        errors = reads_unread(section(block))
        assert says in errors[0][1], errors

    @pytest.mark.parametrize(
        "found, says",
        [
            ((TUI, TUI), "id 1 is held by the block"),
            ((TUI, none_block()), "beside a row block"),
            ((none_block(), none_block()), "a second `unverified: none`"),
        ],
        ids=["a duplicate id", "none beside a row", "two none blocks"],
    )
    def test_refuses_blocks_that_do_not_hold_together(self, found, says):
        errors = reads_unread(section(*found))
        assert any(says in why for _, why in errors), errors

    @pytest.mark.rule("record-comment-line-refused")
    def test_refuses_a_comment_line_at_its_line(self):
        """S6 of #1012: a record carries no HTML comment. The words are
        pinned here, once, because they are all a consuming repository is
        told to do (contract rule 14)."""
        text = memo(section("<!-- guidance\n-->\n", TUI))
        said = (
            "the line begins with `<!--`, and a record carries no HTML comment: "
            "the check reads one as text, so delete the comment"
        )
        errors = reads_unread(text)
        assert (line_of(text, "<!-- guidance"), said) in errors

    @pytest.mark.parametrize(
        "around",
        [
            "~~~\nunclosed\n\n{block}",
            "- an item\n\n  ```\n  x\n  ```\n\n{block}",
            "> ```\n> x\n> ```\n\n{block}",
            "<div>\n\n{block}",
            "<one block for each row>\n\n{block}",
        ],
        ids=[
            "a fence that never closes",
            "a fence in a list item",
            "a fence in a block quote",
            "below an HTML block",
            "below a placeholder line",
        ],
    )
    def test_refuses_a_fence_the_walk_cannot_place(self, around):
        reads_unread("## Not verified\n\n" + around.format(block=TUI))

    @pytest.mark.parametrize(
        "extra",
        ["", TUI, none_block()],
        ids=["alone", "beside a row", "beside a none block"],
    )
    def test_reads_the_table_head_as_the_old_form_whatever_else_it_holds(self, extra):
        """A4."""
        text = TABLE + "\n" + extra
        found = GAPS.check_text(text)
        assert found.reading == GAPS.OLD_FORM, found
        ((line, why),) = found.errors
        assert line == line_of(text, HEAD)
        assert why == GAPS.SAID_OLD_FORM
        assert "each row as a block" in why.replace("rewrite ", "")

    def test_reads_the_head_with_trailing_white_space(self):
        assert GAPS.check_text(HEAD + "   \n").reading == GAPS.OLD_FORM

    @pytest.mark.parametrize(
        "text",
        [
            "## Not verified\n\n- nothing\n  why: all executed.\n",
            "## Not verified\n\nnothing was left unproved.\n",
            "",
        ],
        ids=["the block before", "prose", "no line"],
    )
    def test_reads_a_memo_with_no_block_as_no_block(self, text):
        found = GAPS.check_text(text)
        assert (found.reading, found.errors) == (
            GAPS.NO_BLOCK,
            [(1, GAPS.SAID_NO_BLOCK)],
        )

    @pytest.mark.parametrize("info", ["AICD", "Aicd", "iadd x", "aicd json"])
    def test_names_a_fence_like_a_block_and_reads_on(self, info):
        """A5: the fence is named at its line and decides no reading."""
        fence = WINDOWS.replace("```aicd", "```" + info)
        text = section(TUI, fence)
        found = GAPS.check_text(text)
        assert found.reading == GAPS.ROWS and len(found.rows) == 1, found
        ((line, why),) = found.notices
        assert line == line_of(text, "```" + info) and why.startswith("not read: ")

    def test_reads_a_memo_of_only_a_fence_like_a_block_as_no_block(self):
        found = GAPS.check_text(section(TUI.replace("```aicd", "```AICD")))
        assert found.reading == GAPS.NO_BLOCK and found.notices, found


class Test_check_file:
    def test_accepts_a_memo_on_disk(self, tmp_path):
        found = GAPS.check_file(memo_at(tmp_path, CANONICAL))
        assert found.reading == GAPS.ROWS and len(found.rows) == 2

    def test_refuses_a_file_it_cannot_open(self, tmp_path):
        found = GAPS.check_file(str(tmp_path / "gaps.md"))
        ((line, why),) = found.errors
        assert line == 0 and why.startswith("cannot be read: ")
        assert found.reading == GAPS.UNREAD

    def test_the_template_is_the_shape_the_checker_reads(self, tmp_path):
        """A1: a template copied and never filled in has to fail, and one
        filled in reads as rows."""
        with open(
            os.path.join(ROOT, "templates", "records", "sdd-gaps.md"), encoding="utf-8"
        ) as f:
            template = f.read()

        d = tmp_path / "specs" / "1780000000-work"
        d.mkdir(parents=True)
        p = d / "gaps.md"

        p.write_text(template, encoding="utf-8")
        found = GAPS.check_file(str(p))
        assert found.reading == GAPS.UNREAD
        assert "placeholder" in found.errors[0][1], found.errors

        p.write_text(re.sub(r"<[^<>]*>", "words", template), encoding="utf-8")
        found = GAPS.check_file(str(p))
        assert found.reading == GAPS.ROWS and not found.errors, found.errors


class Test_open_record_rows:
    def test_accepts_every_open_row_of_the_record(self, settle):
        assert GAPS.open_record_rows(str(settle), f"specs/{OPEN_ITEM}") == [
            (
                "gaps.md",
                "1  how the gate renders in a TUI  —  user, on the next session",
                "how the gate renders in a TUI",
            ),
            (
                "gaps.md",
                "2  whether Windows hooks fire  —  a maintainer with a Windows machine",
                "whether Windows hooks fire",
            ),
        ]
        assert GAPS.open_record_rows(str(settle), f"specs/{CLOSED_ITEM}") == []
        assert GAPS.open_record_rows(str(settle), "specs/1780000099-none") == []

    def test_refuses_to_read_a_memo_it_cannot_count_as_nothing_open(self, tmp_path):
        """A count this cannot read is not a count of nothing."""
        memo_at(tmp_path, TABLE)
        ((name, said, item),) = GAPS.open_record_rows(str(tmp_path), f"specs/{WORK}")
        assert name == "gaps.md" and item == ""
        assert said.startswith("cannot be read (line ") and HEAD in said, said


class Test_open_record_notices:
    def test_accepts_a_fence_like_a_block_and_names_its_line(self, tmp_path):
        memo_at(tmp_path, section(TUI, WINDOWS.replace("```aicd", "```AICD")))
        ((name, line, why),) = GAPS.open_record_notices(str(tmp_path), f"specs/{WORK}")
        assert name == "gaps.md" and line > 1 and why.startswith("not read: ")

    def test_refuses_to_name_any_where_no_memo_stands(self, tmp_path):
        assert GAPS.open_record_notices(str(tmp_path), "specs/none") == []


test_census = census_case(TARGET)
