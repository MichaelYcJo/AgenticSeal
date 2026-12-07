"""A `questions.md` row said what was being asked and never who could answer
it, so three kinds of question wore one shape on the page.

#84's second comment measured all three inside one run's four rows. One of
them was a **measurement** sitting in the human batch: six probes at about
three seconds each settled it, and they showed the issue's own instruction was
wrong. Queued behind a person it would have cost a round trip and returned an
opinion, which is the wrong instrument for it. A third kind — **the work** —
cannot be answered at framing time by anybody, and holding it open waits for
somebody who was never coming.

`templates/records/sdd-questions.md` is the file a session types into. The
column has to be in the shipped table, because a session bootstraps from the
template and never reads the argument for it; the argument and the three
values are `skills/implement/SKILL.md` *3. The SDD file set*, which the
framer opens. This module pins the header and the three values. How a first
frame's report, step 7 of `skills/implement/framing.md` *Order of work*,
splits on them is the orchestrator's to read at each framer report.
"""

from conftest import flat, read

# No TARGET: its cases hold the answerer column across the questions template and skills/implement/SKILL.md.

ANSWERERS = ("a person", "a measurement", "the work")


# --- the template -----------------------------------------------------------


def test_the_questions_template_carries_the_answerer_column():
    """S7 of #84. The column is in the shipped table or it does not exist:
    a session copies `templates/records/sdd-questions.md` and writes rows into
    whatever header it finds there."""
    tpl = read("templates", "records", "sdd-questions.md")
    header = (
        "| # | Summary | Question | Who can answer "
        "| Options & what each implies | Default until answered | Status |"
    )
    # The table header a session fills its rows into, `Who can answer`
    # among its columns.
    assert header in tpl, (
        "`templates/records/sdd-questions.md` has no `Who can answer` column in its "
        "table header. Prose about the three kinds is worth nothing here -- "
        "the header is what a session fills in"
    )
    body = tpl[tpl.index(header) :]
    # The separator row with one cell per column, which a Markdown renderer
    # reads to draw the six columns.
    assert "|---|---|---|---|---|---|---|" in body, (
        "the separator row still has the old column count, so the table "
        "renders with the answerer cell folded into its neighbour"
    )


def test_the_summary_and_the_chosen_option_are_written_where_the_form_says():
    """H1 and H2 of #1873. The questions' template holds the seven-cell
    header and says in its row where the summary and the chosen option's bold
    name are written; the framer's definition says it writes both; and
    `skills/implement/SKILL.md` *3. The SDD file set* spells a `Status` as
    `answered <date> by <who>: **<name>**`, which no script reads unless the
    text a session works from says so."""
    tpl = read("templates", "records", "sdd-questions.md")
    assert "| # | Summary | Question |" in tpl
    row = tpl[tpl.index("| Q1 |") :]
    assert "one phrase on one line" in row
    assert "answered <date> by <who>: **<option name>**" in row
    framer = flat("agents", "framer.md")
    assert "`Summary` cell holds the question as one phrase on one line" in framer
    assert "opens with its name in bold" in framer
    skill = flat("skills", "implement", "SKILL.md")
    assert "`answered <date> by <who>: **<name>**`" in skill
    assert "adds it to that cell with its name in bold" in skill


def test_the_skill_names_the_three_answerers():
    """Three values, spelled out. A free-text column collects the name of
    whoever the framer had in mind, which is the same as no column: the point
    is that a MEASUREMENT is never queued behind a person, and that only
    works if `a measurement` is a value a reader recognises."""
    tpl = flat("skills", "implement", "SKILL.md")
    for value in ANSWERERS:
        # The three values a framer writes into the `Who can answer` cell;
        # the orchestrator reads them, and the grader
        # `evals/behaviour/framer/rule-framer-generated-page/graders/shape-no-measurement-row.md`
        # matches `a measurement` in that cell.
        assert f"**{value}**" in tpl, (
            f"`skills/implement/SKILL.md` no longer offers `{value}` as one "
            "of the three answers the column takes"
        )
