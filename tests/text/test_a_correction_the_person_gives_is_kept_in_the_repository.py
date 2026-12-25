"""A correction the person gives during a run is kept in the repository, and
the settle writes it into the guidance.

Issue #1870. A run kept two corrections of the person in one machine's memory,
where no later run on another machine and no settle read them.
`skills/implement/reports-and-lessons.md` *Orchestrator: where a decision or a lesson
is written* now says who reads the row, and
`skills/implement/kept-corrections.md` *Orchestrator: a correction the person
gives is kept*, cut from that section in #2032, says which correction is
kept, the one row of the work item's plan that keeps it, and that the person
is asked nothing; `templates/records/sdd-plan.md` names the row, and
`skills/settle/SKILL.md` writes it.

Each case reads the file in the tree and pins a sentence of it. What the cases
cannot pin is an orchestrator or a settling session acting on the sentence,
which is read at the run.
"""

import os
import re

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences of three files that state one rule.

ORCHESTRATION = os.path.join(ROOT, "skills", "implement", "orchestration.md")
KEPT = os.path.join(ROOT, "skills", "implement", "kept-corrections.md")
SETTLE = os.path.join(ROOT, "skills", "settle", "SKILL.md")
PLAN_TEMPLATE = os.path.join(ROOT, "templates", "records", "sdd-plan.md")

OPENING = "Which correction the person gave holds for the next run:"
HOME = "## Orchestrator: where a decision or a lesson is written"
REPORTS = os.path.join(ROOT, "skills", "implement", "reports-and-lessons.md")
START = os.path.join(ROOT, "skills", "implement", "start-of-a-run.md")
BATCH = (
    "## Orchestrator: what needs a person is asked in one batch, before the first edit"
)
KEPT_HEADING = "## Orchestrator: a correction the person gives is kept"


def _home():
    return flattened(section(read(REPORTS), HOME))


def _kept():
    """The section of `KEPT`, without the line break it opens with, so its
    first paragraph opens with its lead."""
    return section(read(KEPT), KEPT_HEADING).strip()


def _paragraph(text, opening):
    """The one block of TEXT that begins with OPENING, flattened."""
    blocks = [b for b in text.split("\n\n") if b.startswith(opening)]
    assert len(blocks) == 1, f"the text holds {len(blocks)} blocks opening {opening!r}"
    return flattened(blocks[0])


def _holds(text, facts):
    missing = [fact for fact in facts if fact not in text]
    assert not missing, f"the text no longer says {missing}"


def test_a_correction_of_an_act_a_later_run_takes_again_is_kept():
    """S1, S2 and the sentence on local memory. The correction is kept where
    the act recurs and holds whoever runs it, the person's words decide it, a
    wish is no way of being worked with, and the row is the home."""
    text = _paragraph(
        _kept(),
        "**A correction the person gives during a run of an act that a later run",
    )
    _holds(
        text,
        (
            "takes again, and that holds whoever runs it, is kept",
            "Where the person's words say which of these a correction is, they "
            "decide it",
            "a correction the person says holds beyond this run is kept "
            "whatever the orchestrator would have judged",
            'is no "how the person wants to be worked with", whether the '
            "person puts it as a wish or as an order",
        ),
    )


def test_three_corrections_are_not_kept():
    """S3, S4 and S5."""
    text = _paragraph(
        _kept(),
        "**A correction the person gives during a run of an act that a later run",
    )
    _holds(
        text,
        (
            "A correction of what the work item in progress builds or states, "
            "where no later run takes the corrected act again, is a decision of "
            "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a "
            "decision made after the frame is committed*",
            "corrects an act a later run takes again: the work item records it "
            "as that decision, and a row keeps it as well",
            "A correction the person's words keep to this run is acted on in "
            "this run and written nowhere",
            "that holds for this person and not for another who runs the plugin",
            "local memory may hold it",
        ),
    )


def test_the_row_is_written_once_and_the_person_is_asked_nothing():
    """S1, S12 and H1. One row, its opening spelt so, its three cells, the
    work item whose inspection is not cleared, the commit before the next
    spawn, and the reply that says it is kept."""
    text = _paragraph(
        _kept(),
        "**The correction is kept with one row and no question.**",
    )
    _holds(
        text,
        (
            "asks the person nothing, in a run of any `Automation` answer",
            f"opens with `{OPENING}`, spelt so",
            "naming the act, because the settle's dry run prints this cell as "
            "the row's own line and its `Grounds` cell on a line below it",
            "Its `Grounds` cell gives the person's words",
            "Its `Judged against` cell names the section the corrected act is "
            "read from",
            "in a work item whose inspection is not cleared at HEAD",
            "never a copy in two",
            "at the next point, which the paragraph opening **The orchestrator "
            "commits its records at the points** of "
            "`skills/implement/orchestration.md` *Orchestrator: the order "
            "inside a ticket* names, and before it spawns the inspector",
            "says in plain words that the correction is kept for the runs "
            "after this one and where, and that the person can say it was "
            "meant for this run alone",
        ),
    )


def test_the_person_answers_the_reply_and_where_no_row_can_be_written():
    """S6, S7, S8 and S9."""
    home = flattened(_kept())
    _holds(
        home,
        (
            "Where the person says the correction was for this run alone, the "
            "orchestrator removes the row if the work item's inspection is not "
            "cleared at HEAD, and the removal reaches the branch at the next "
            "point, which the paragraph opening **The orchestrator commits its "
            "records at the points** of `skills/implement/orchestration.md` "
            "*Orchestrator: the order inside a ticket* names. Where it is "
            "cleared, the orchestrator changes no record",
            "Where every work item of the run is cleared and none is left to "
            "start, the correction is an issue in the tracker",
            "writes no row, because no settle of that repository writes the "
            "plugin's file",
            "the table's second row still has that work item edit the file in "
            "place, and the row is written as well",
            "The table is the one of `skills/implement/reports-and-lessons.md` "
            "*Orchestrator: where a decision or a lesson is written*",
            "takes the home the paragraph opening *A problem that recurs "
            "within a run gets a prevention home at once* of "
            "`skills/implement/orchestration.md` *Orchestrator: the order "
            "inside a ticket* gives it, and the row stays",
        ),
    )


def test_a_later_run_reads_the_rows_before_its_batch():
    """S13, S14 and A18. The search reads the files of the resolved root and
    not git's tracked files, a run with no row reads no kept correction, and
    a row about an agent's act reaches it through `routing.md`."""
    text = _paragraph(
        section(read(START), BATCH).strip(),
        "**Two parties read the row of a kept correction.**",
    )
    _holds(
        text,
        (
            "reads each row still under the records root before it puts its batch",
            "for the row the paragraph opening **The correction is kept with "
            "one row and no question.** of `skills/implement/kept-corrections.md` "
            "*Orchestrator: a correction the person gives is kept* gives: its "
            f"`Judgment` cell opens with `{OPENING}`",
            "`grep -n -F` over the files of the resolved root, and not over "
            "git's tracked files, which hold no row of a root kept in local "
            "mode",
            "it also runs `git grep -n -F` for the same opening over that "
            "branch's tree",
            "as the section its `Judged against` cell names would state once corrected",
            "already states the correction or has changed past it, the section holds",
            "finds no row, or no `threads/` directory, reads that as no kept "
            "correction",
            "written as a rule under `## Why this way` of the `routing.md` of "
            "each work item it applies to, with the row's coordinate as its "
            "source",
            "A session that resumes a run reads the rows committed before it stopped",
            "the settle removes the row with its work item's directory",
        ),
    )


def test_the_batch_names_the_row_as_a_third_source_of_a_rule():
    """S14. The paragraph on a rule's source names a kept correction read at
    the run's start beside the batch and the policy document, and still
    leaves a rule given for an earlier run alone."""
    text = _paragraph(
        section(read(START), BATCH),
        "**A rule that restricts what agents may do in a run comes only from",
    )
    _holds(
        text,
        (
            "from the person's answer in this run's batch, from a policy "
            "document, or from a row of a kept correction that the "
            "orchestrator read at this run's start",
            "A rule a person gave for an earlier run alone bound that run "
            "alone, and the orchestrator does not carry it into this one",
            "a correction the person gave for the runs after is a row of that "
            "kind, and it is carried",
        ),
    )


def test_local_memory_does_not_hold_a_correction_of_an_act():
    """The section's first sentence names the correction beside the decision
    and the lesson, and its last paragraph leaves memory what holds for one
    person."""
    home = _home()
    _holds(
        home,
        (
            "writes each decision, each lesson and each correction of a run "
            "into the repository, never into a session's local memory",
            "and what holds for this person alone. A rule in it that another "
            "session has to follow is a lesson, or a correction, with no home "
            "yet",
        ),
    )


def test_the_plan_template_gives_the_kept_correction_its_opening():
    """The template's *Judgments of the run* names the row beside the
    prefix row's opening and cites the section that gives its form."""
    text = flattened(section(read(PLAN_TEMPLATE), "## Judgments of the run"))
    _holds(
        text,
        (
            f'"{OPENING}", spelt so, in the form `skills/implement/'
            "kept-corrections.md` *Orchestrator: a correction the person gives "
            "is kept* gives",
            '"Which prefix the pull request\'s title takes:"',
        ),
    )


def test_the_settle_writes_a_kept_correction_though_no_other_row_is_its_kind():
    """S10 and S11. Step 5 writes the row into the section its `Judged
    against` cell names in the first settle that reads it, writes nothing
    where the section states it or the code moved past it, and step 12 names
    the row in the pull request body with what the settle did."""
    steps = section(read(SETTLE), "## The settling session's procedure")
    lines = steps.split("\n")

    def step(n):
        start = next(i for i, line in enumerate(lines) if line.startswith(f"{n}. "))
        end = next(
            (i for i in range(start + 1, len(lines)) if re.match(r"\d+\. ", lines[i])),
            len(lines),
        )
        return flattened("\n".join(lines[start:end]))

    five = step(5)
    _holds(
        five,
        (
            f"opens with `{OPENING}` keeps a correction the person gave, and "
            "is written into the section its `Judged against` cell names in "
            "the first settle that reads it, though no other row is of its "
            "kind",
            "Where that section already states the correction, or the code "
            "has moved past it, the settling session writes nothing into the "
            "section and names the row in step 12 with that reason",
        ),
    )
    _holds(
        step(12),
        (
            "each row that keeps a correction the person gave with what the "
            "settle did with it",
        ),
    )
