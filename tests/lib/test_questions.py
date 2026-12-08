"""`lib/questions.py`, one class per function.

The one reader of a work item's `frame/questions.md` table, which `agentic
path` and `agentic pr-body` both call (#1844, H1): which lines are table
lines, which tables hold no row, the questions' header and their rows. The
shapes are the ones where the two commands' own readings parted before
this module, `frame/design.md` S1 to S6 of the work item that wrote it.
"""

from conftest import census_case, load_lib_module

TARGET = "lib/questions.py"

QUESTIONS = load_lib_module("questions.py", "questions_under_test")

HEAD = (
    "| # | Question | Who can answer | Options & what each implies "
    "| Default until answered | Status |\n|---|---|---|---|---|---|\n"
)
ROW = "| Q1 | Which reader? | a person | a or b | a | open |\n"


class Test_table_lines:
    """The two cases read one input kind, a line that opens with a pipe
    after up to three spaces, and differ by what stands on the line or
    around it: a row cmark-gfm reads, or a line it does not."""

    def test_accepts_a_row_indented_up_to_three_spaces(self):
        """S1, S5: a row indented two spaces, and three, is a table line, as
        `lib/tables.py` reads it."""
        text = "# Q\n\n  " + ROW + "\n   " + ROW
        assert QUESTIONS.table_lines(text) == [2, 4]

    def test_refuses_a_lone_pipe_an_even_escape_and_a_hidden_row(self):
        """S2, S3, S4: a line of a pipe alone or a pipe and spaces, a row
        whose pipe follows two backslashes, a row in a closed comment and a
        row in a fence are no table line; one backslash before the pipe
        leaves a table line."""
        for text in (
            "# Q\n\n|\n",
            "# Q\n\n|   \n",
            "# Q\n\n| a \\\\| b |\n",
            "# Q\n\n<!--\n" + ROW + "-->\n",
            "# Q\n\n```\n" + ROW + "```\n",
            "# Q\n\n    " + ROW,
        ):
            assert QUESTIONS.table_lines(text) == [], text
        assert QUESTIONS.table_lines("# Q\n\n| a \\| b |\n") == [2]


class Test_rowless:
    """The two cases read one input kind, a header over a delimiter row,
    and differ by what stands directly below the delimiter row, or by the
    delimiter row's width."""

    def test_accepts_a_header_and_a_delimiter_row_with_no_row(self):
        """H1, H2: a header over a delimiter row of its width, with no table
        line directly below the delimiter row, holds no row, indented or
        not, under prose or under a blank line, and a hidden line below it
        is no row."""
        assert QUESTIONS.rowless("# Q\n\n" + HEAD) == {2}
        assert QUESTIONS.rowless("# Q\n\n" + HEAD + "\nA note.\n") == {2}
        indented = "".join("  " + line + "\n" for line in HEAD.splitlines())
        assert QUESTIONS.rowless("# Q\n\n" + indented) == {2}
        assert QUESTIONS.rowless("# Q\n" + HEAD + "<!--\n" + ROW + "-->\n") == {1}

    def test_refuses_a_table_with_a_row_and_a_delimiter_of_another_width(self):
        """S5, S6, H1: a table with a row under its delimiter row holds one;
        a header over a delimiter row of another width opens no table GitHub
        renders; the delimiter row of a table whose first row is written in
        dashes is no header of a table of its own, since the line above it
        is a table line; two pipe lines with no delimiter row are no
        table."""
        assert QUESTIONS.rowless("# Q\n\n" + HEAD + ROW) == set()
        narrow = "# Q\n\n| # | Question | Status |\n|---|---|\n"
        assert QUESTIONS.rowless(narrow) == set()
        dashes = "# Q\n\n" + HEAD + "| - | - | - | - | - | - |\n"
        assert QUESTIONS.rowless(dashes) == set()
        assert QUESTIONS.rowless("# Q\n\n| a note |\n| another |\n") == set()


class Test_header:
    """The two cases read one input kind, a file of table lines, and
    differ by whether a shown line opens with `#` and holds `Question` and
    `Status`."""

    def test_accepts_the_first_shown_header_by_its_three_cells(self):
        """H1: a header of another release is read by its `#`, `Question`
        and `Status` cells, and one inside a closed comment above it is not
        read."""
        text = (
            "# Q\n\n<!--\n| # | Question | Who | Status |\n-->\n\n"
            "| # | Question | Options | Status |\n|---|---|---|---|\n"
        )
        assert QUESTIONS.header(text) == ("#", "Question", "Options", "Status")

    def test_refuses_a_header_without_its_three_cells_as_the_templates(self):
        """H1: a file whose table lines hold no header with the three cells,
        each of the three missing in turn, gives `HEADER`, so the table is
        refused in the template's name."""
        for line in (
            "| a | b |",
            "| Id | Question | Status |",
            "| # | Ask | Status |",
            "| # | Question | Who |",
        ):
            text = "# Q\n\n" + line + "\n"
            assert QUESTIONS.header(text) == QUESTIONS.HEADER, line


class Test_rows:
    """The two cases read one input kind, a questions file, and differ by
    whether its table is one the walker reads whole."""

    def test_accepts_each_row_as_its_number_question_and_status(self):
        """S5, H1: each row of the questions' table, an indented table
        among them, as `(#, Question, Status)`, and no sentence."""
        assert QUESTIONS.rows("# Q\n\n" + HEAD + ROW) == (
            [("Q1", "Which reader?", "open")],
            None,
        )
        indented = "".join("  " + line + "\n" for line in (HEAD + ROW).splitlines())
        assert QUESTIONS.rows("# Q\n\n" + indented)[0] == [
            ("Q1", "Which reader?", "open")
        ]

    def test_refuses_a_table_the_walker_refuses_and_says_nothing_of_none(self):
        """S1, S6, H1: a row with no header the walker finds, and a header
        over a delimiter row of another width, give no row and the walker's
        sentence; a file with no table line, a lone pipe among them, gives
        neither."""
        rows, why = QUESTIONS.rows("# Q\n\n  " + ROW)
        assert rows == [] and "holds no `| # | Summary | Question" in why
        narrow = "# Q\n\n| # | Question | Status |\n|---|---|\n"
        rows, why = QUESTIONS.rows(narrow)
        assert rows == [] and "delimiter row of 2 cells" in why
        assert QUESTIONS.rows("# Q\n\nNothing is open.\n") == ([], None)
        assert QUESTIONS.rows("# Q\n\n|\n") == ([], None)


SHEAD = (
    "| # | Summary | Question | Who can answer | Options & what each implies "
    "| Default until answered | Status |\n|---|---|---|---|---|---|---|\n"
)


def srow(summary="Which reader?", options="**One** or **Two**", status="open"):
    return f"| Q1 | {summary} | Which reader, and why? | a person | {options} | One | {status} |\n"


class Test_facts:
    """The cases read one input kind, a questions file, and differ by the
    fact a row lacks or the table's refusal (H1, H2, H3 of #1873)."""

    def test_accepts_a_row_with_its_summary_option_and_line(self):
        """H3: a row gives its number, summary, the name of the option its
        `Status` names, the `Status` cell, its 1-based line and no lack; an
        `open` row names no option and lacks none; of a `Status` that names two
        options, the first is the row's option."""
        text = (
            "# Q\n\n" + SHEAD + srow(status="answered 2026-12-07 by the owner: **Two**")
        )
        text += srow(status="open").replace("Q1", "Q2")
        got, why = QUESTIONS.facts(text)
        assert why is None
        assert got[0] == QUESTIONS.Fact(
            "Q1",
            "Which reader?",
            "Two",
            "answered 2026-12-07 by the owner: **Two**",
            5,
            (),
            "Which reader, and why?",
            "a person",
            "One",
        )
        assert (got[1].option, got[1].lacks, got[1].line) == (None, (), 6)
        two = srow(status="answered 2026-12-07 by the owner: **Two**, not **One**")
        assert QUESTIONS.facts("# Q\n\n" + SHEAD + two)[0][0].option == "Two"

    def test_gives_the_cells_a_header_lacks_as_none(self):
        """H3 of #1888: a row's `Question`, `Who can answer` and `Default
        until answered` cells stand as written, and the last two are None
        where the header holds no such cell."""
        older = (
            "# Q\n\n| # | Question | Status |\n|---|---|---|\n| Q1 | Which? | open |\n"
        )
        got = QUESTIONS.facts(older)[0][0]
        assert (got.question, got.who, got.default) == ("Which?", None, None)

    def test_refuses_a_row_with_no_summary_in_each_way_it_has_none(self):
        """H1, H3: an empty `Summary` cell and a header with no `Summary`
        cell each give the row no summary and the lack `summary`."""
        empty = "# Q\n\n" + SHEAD + srow(summary="")
        assert QUESTIONS.facts(empty)[0][0].summary is None
        assert QUESTIONS.facts(empty)[0][0].lacks == (QUESTIONS.LACKS_SUMMARY,)
        older = "# Q\n\n" + HEAD + ROW
        got = QUESTIONS.facts(older)[0][0]
        assert (got.summary, got.lacks) == (None, (QUESTIONS.LACKS_SUMMARY,))

    def test_refuses_a_status_that_names_no_option_exactly(self):
        """H2: a `Status` in words, one whose bold name differs from the
        option's in a letter's case, and a bold span no option holds name no
        option; the row lacks `option`, and both lacks are given in order."""
        for status in (
            "answered 2026-12-07 by the owner: the default",
            "answered 2026-12-07 by the owner: **one**",
            "answered 2026-12-07 by the owner: **Three**",
        ):
            got = QUESTIONS.facts("# Q\n\n" + SHEAD + srow(status=status))[0][0]
            assert got.option is None and got.lacks == (QUESTIONS.LACKS_OPTION,), status
        both = QUESTIONS.facts("# Q\n\n" + SHEAD + srow("", status="closed"))[0][0]
        assert both.lacks == (QUESTIONS.LACKS_SUMMARY, QUESTIONS.LACKS_OPTION)

    def test_refuses_a_table_the_walker_refuses_and_says_nothing_of_none(self):
        """H3: where `tables.gfm_table` refuses the table the facts are none
        and the sentence is the walker's; a file with no table line gives
        neither."""
        narrow = "# Q\n\n| # | Question | Status |\n|---|---|\n"
        got, why = QUESTIONS.facts(narrow)
        assert got == [] and "delimiter row of 2 cells" in why
        assert QUESTIONS.facts("# Q\n\nNothing is open.\n") == ([], None)


test_census = census_case(TARGET)
