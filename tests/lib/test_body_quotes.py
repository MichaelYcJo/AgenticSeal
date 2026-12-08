"""`lib/body_quotes.py`, one class per function.

The rows of a work item's records the pull request body quotes, and the
lines it quotes them in (`frame/design.md` H1 to H3, S1 to S10 of #1888): the
prefix row of the plan's *Judgments of the run* and each row of
`frame/questions.md` whose `Who can answer` cell reads `a person`.
"""

from conftest import census_case, load_lib_module

TARGET = "lib/body_quotes.py"

QUOTES = load_lib_module("body_quotes.py", "body_quotes_under_test")

PREFIX = (
    "| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. "
    "| The work repairs a defect. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |\n"
)
OTHER = "| 2026-12-08 | A round spawned past the default. | One more. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |\n"


def plan(*rows, heading="## Judgments of the run", header=None):
    """A plan whose judgments' table holds ROWS."""
    header = (
        header or "| Date | Judgment | Grounds | Judged against |\n|---|---|---|---|\n"
    )
    return f"# Plan\n\n## Phases\n\nNone.\n\n{heading}\n\n{header}{''.join(rows)}"


QHEAD = (
    "| # | Summary | Question | Who can answer | Options & what each implies "
    "| Default until answered | Status |\n|---|---|---|---|---|---|---|\n"
)


def asked(*rows, head=QHEAD):
    return "# Questions\n\n" + head + "".join(rows)


def qrow(
    number="Q1", who="a person", question="Which one?", default="(a)", status="open"
):
    return f"| {number} | Summary | {question} | {who} | **(a)** or **(b)** | {default} | {status} |\n"


class Test_quotes:
    """The cases read one input kind, a plan and a questions' file, and
    differ by the row, the cell or the header they hold."""

    def test_accepts_the_prefix_row_then_each_persons_row_in_order(self):
        """S1, S2, H2: the prefix row gives its `Judgment` cell and then its
        `Grounds` cell, and each person's row its `Question` cell and then its
        default where it is open, its `Status` cell where it is answered, each
        in the form `- "<cell>" (<coordinate>)`, with the row's line."""
        text = asked(
            qrow("Q1"),
            qrow(
                "Q2",
                question="Which two?",
                status="answered 2026-12-08 by the owner: **(b)**",
            ),
        )
        got, causes, notes = QUOTES.quotes(plan(OTHER, PREFIX), text)
        assert (causes, notes) == ([], [])
        assert got == [
            QUOTES.Quote(
                '- "Which prefix the pull request\'s title takes: `fix:`." '
                "(`frame/plan.md` *Judgments of the run*)",
                "frame/plan.md",
                12,
            ),
            QUOTES.Quote(
                '- "The work repairs a defect." (`frame/plan.md` *Judgments of the run*)',
                "frame/plan.md",
                12,
            ),
            QUOTES.Quote(
                '- "Which one?" (`frame/questions.md` Q1)', "frame/questions.md", 5
            ),
            QUOTES.Quote('- "(a)" (`frame/questions.md` Q1)', "frame/questions.md", 5),
            QUOTES.Quote(
                '- "Which two?" (`frame/questions.md` Q2)', "frame/questions.md", 6
            ),
            QUOTES.Quote(
                '- "answered 2026-12-08 by the owner: **(b)**" (`frame/questions.md` Q2)',
                "frame/questions.md",
                6,
            ),
        ]

    def test_quotes_no_row_a_measurement_or_the_work_answers(self):
        """S3: rows whose cell reads `a measurement` or `the work` are not
        quoted, and with no person's row the quotes are the prefix row's
        two lines, a file that is not there among the cases."""
        text = asked(qrow("Q1", who="a measurement"), qrow("Q2", who="the work"))
        for questions in (text, None, "# Questions\n\nNothing is open.\n"):
            got, causes, notes = QUOTES.quotes(plan(PREFIX), questions)
            assert [q.rel for q in got] == ["frame/plan.md"] * 2
            assert (causes, notes) == ([], [])

    def test_refuses_a_plan_with_no_prefix_row_in_each_way_it_has_none(self):
        """S4: a plan that is not there, one with no section, one whose table
        the reader refuses, and one with no row in the spelling, each refuse
        at `frame/plan.md` with no quote."""
        for text, said in (
            (None, "is not there"),
            (
                "# Plan\n\n## Phases\n\nNone.\n",
                "holds no `## Judgments of the run` section",
            ),
            (
                plan(PREFIX, header="| Date | Judgment |\n|---|---|\n"),
                "holds no `| Date | Judgment | Grounds",
            ),
            (plan(OTHER), "holds no row under `## Judgments of the run`"),
            (
                plan(PREFIX.replace("Which prefix", "Which kind of prefix")),
                "holds no row under",
            ),
        ):
            got, causes, _notes = QUOTES.quotes(text, None)
            assert got == [], said
            assert len(causes) == 1, said
            where, line, why = causes[0]
            assert (where, line) == ("frame/plan.md", 0), said
            assert (
                said in why and "Which prefix the pull request's title takes:" in why
            ), said

    def test_refuses_a_second_prefix_row_at_its_line(self):
        """S5: two rows in the spelling refuse at the second row's line."""
        got, causes, _notes = QUOTES.quotes(plan(PREFIX, OTHER, PREFIX), None)
        assert got == []
        assert [(w, line) for w, line, _why in causes] == [("frame/plan.md", 13)]
        assert "second row" in causes[0][2]

    def test_refuses_an_empty_quoted_cell_naming_the_cell(self):
        """S6: an empty `Grounds` cell, an empty `Question` cell and an open
        row's empty default each refuse at the row's line naming the cell,
        and an answered row's empty default quotes its status."""
        _got, causes, _notes = QUOTES.quotes(
            plan(PREFIX.replace("The work repairs a defect.", "")), None
        )
        assert [(w, line, "`Grounds`" in why) for w, line, why in causes] == [
            ("frame/plan.md", 11, True)
        ]
        _got, causes, _notes = QUOTES.quotes(plan(PREFIX), asked(qrow(question="")))
        assert [(w, line, "`Question`" in why) for w, line, why in causes] == [
            ("frame/questions.md", 5, True)
        ]
        _got, causes, _notes = QUOTES.quotes(plan(PREFIX), asked(qrow(default="")))
        assert [
            (w, line, "`Default until answered`" in why) for w, line, why in causes
        ] == [("frame/questions.md", 5, True)]
        answered = qrow(default="", status="answered 2026-12-08 by the owner: **(a)**")
        assert QUOTES.quotes(plan(PREFIX), asked(answered))[1] == []

    def test_refuses_a_cell_github_would_misread_at_the_rows_line(self):
        """S7: a cell holding a closing keyword, a `details` tag or a `<!--`
        no `-->` closes is refused at its row's line, in the plan and in the
        questions' file; the same text in a code span is not."""
        for cell, said in (
            ("Closes #5 now", "closing keyword before #5"),
            ("a </details> tag", "`</details>`"),
            ("<!-- never closed", "`<!--` that no `-->` closes"),
        ):
            _got, causes, _notes = QUOTES.quotes(
                plan(PREFIX.replace("The work repairs a defect.", cell)), None
            )
            assert [(w, line) for w, line, _why in causes] == [("frame/plan.md", 11)], (
                cell
            )
            assert said in causes[0][2], cell
            _got, causes, _notes = QUOTES.quotes(
                plan(PREFIX), asked(qrow(question=cell))
            )
            assert [(w, line) for w, line, _why in causes] == [
                ("frame/questions.md", 5)
            ], cell
        spanned = "`Closes #5`, `</details>`, `<!--` and a closed <!-- x --> comment"
        assert QUOTES.quotes(plan(PREFIX), asked(qrow(question=spanned)))[1] == []

    def test_names_a_cell_outside_the_form_and_quotes_nothing_of_its_row(self):
        """S8: a `Who can answer` cell that is none of the three values, an
        empty one and `the owner` among them, quotes nothing of its row, is
        named by the row's `#` cell and its text, and refuses nothing; the
        rows beside it are read."""
        text = asked(qrow("Q1", who="the owner"), qrow("Q2", who=""), qrow("Q3"))
        got, causes, notes = QUOTES.quotes(plan(PREFIX), text)
        assert causes == []
        assert [q.text for q in got[2:]] == [
            '- "Which one?" (`frame/questions.md` Q3)',
            '- "(a)" (`frame/questions.md` Q3)',
        ]
        assert len(notes) == 2
        assert "row Q1" in notes[0] and "`the owner`" in notes[0]
        assert "row Q2" in notes[1] and "an empty cell" in notes[1]

    def test_quotes_no_row_of_a_table_the_reader_refuses(self):
        """S9: a questions' table `lib/questions.py` refuses quotes no row
        and names nothing: the refusal's note is the caller's."""
        narrow = "# Q\n\n| # | Question | Status |\n|---|---|\n"
        got, causes, notes = QUOTES.quotes(plan(PREFIX), narrow)
        assert [q.rel for q in got] == ["frame/plan.md"] * 2
        assert (causes, notes) == ([], [])

    def test_names_a_header_of_an_older_form_and_quotes_none(self):
        """S10: a header with no `Who can answer` cell, and one with no
        `Default until answered` cell, each quote no row and name the cell
        the header lacks."""
        for lacking in ("Who can answer", "Default until answered"):
            cells = [c for c in QHEAD.split("\n")[0].strip("|").split("|")]
            keep = [c.strip() for c in cells if c.strip() != lacking]
            head = "| " + " | ".join(keep) + " |\n|" + "---|" * len(keep) + "\n"
            row = "| Q1 | S | Which one? | **(a)** | (a) | open |\n"
            row = (
                row
                if lacking == "Who can answer"
                else "| Q1 | S | Which one? | a person | **(a)** | open |\n"
            )
            got, causes, notes = QUOTES.quotes(plan(PREFIX), asked(row, head=head))
            assert [q.rel for q in got] == ["frame/plan.md"] * 2, lacking
            assert causes == [], lacking
            assert len(notes) == 1 and f"`{lacking}`" in notes[0], lacking


test_census = census_case(TARGET)
