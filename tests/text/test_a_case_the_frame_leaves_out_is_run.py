"""A case the frame leaves out is run, and the frame's word does not settle it.

#2146: a review round passed a case that the frame had narrowed or dropped, on
the frame's word. The frame now lists such a case, the orchestrator reads that
list before the build, and the finding round runs each row and answers the
issue in each case its words cover. #2176 has the orchestrator decide each such
row before the build, and #2177 has an "as today" of a failure run at the base
and at the target. Each case here holds what the design of the work item that
took its issue asks of a text, in an acceptance row or in *Scope*. Whether a
party does what the text says is the party's act, which no case holds.
"""

import os
import subprocess
import sys

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold the texts that state the rules of #2146, #2176
# and #2177.

TEMPLATE = os.path.join("templates", "records", "sdd-design.md")
FRAMING = os.path.join("skills", "implement", "framing.md")
READING = os.path.join("skills", "implement", "frame-reading.md")
REVIEW = os.path.join("skills", "code-review", "SKILL.md")
PROOFER = os.path.join("agents", "proofer.md")
AFTER = os.path.join("skills", "implement", "decisions-after-the-frame.md")
INSPECTOR = os.path.join("agents", "inspector.md")
ROUNDS = os.path.join("skills", "code-review", "the-rounds.md")
ROUND_TEMPLATE = os.path.join("templates", "records", "sdd-round.md")
AGENTIC = os.path.join(ROOT, "skills", "implement", "scripts", "agentic.py")

TABLE = "### Cases left out"
HEADER = (
    "| The issue's words | Case left out "
    "| What the tree gives in it once the work is built | Why it is left out "
    "| What handling it would take | Decision |"
)
# The kinds of a case, which the framer's template and the round's text each
# name: the round does not open the template, and the framer not the round's
# text. The fourth is worded in each file's own sentence.
KINDS = "an input, a state, an order of two events, "
TEMPLATE_KINDS = f"{KINDS}or one of several members"
ROUND_KINDS = f"{KINDS}or one member of several"
HANDLED = "**A case the issue's words cover is handled or listed as left out.**"
LATER = (
    "**A result that a later act brings is stated with the state in which that "
    "act does not come.**"
)
ANSWERED = "**An item of the issue is answered in each case its words cover.**"
FOUR_WAYS = "**A promise is read four ways.**"
LEFT_OUT = (
    "**A case the frame leaves out is run, and the frame's word does not settle it.**"
)
KEPT = (
    "**A promise that a later act keeps is judged in the state where that act does "
    'not come, and an "as today" is run at the base and at the target.**'
)


def paragraphs(path):
    return [flattened(p) for p in read(path).split("\n\n")]


def paragraph(path, lead):
    found = [p for p in paragraphs(path) if p.startswith(lead)]
    assert len(found) == 1, f"{path} holds {lead!r} {len(found)} times"
    return found[0]


def position(path, lead):
    return paragraphs(path).index(paragraph(path, lead))


def holds(text, facts, where):
    for fact in facts:
        assert fact in text, f"{where} lost {fact!r}"


def test_one_command_prints_the_table_of_cases_left_out_alone():
    """Row A1."""
    run = subprocess.run(
        [sys.executable, AGENTIC, "section", os.path.join(ROOT, TEMPLATE), TABLE],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=ROOT,
    )
    assert run.returncode == 0, run.stderr
    holds(run.stdout, (HEADER, "one row for each case the frame leaves out"), TABLE)
    assert "## User scenarios" not in run.stdout
    assert "what is out with why" not in run.stdout
    scope = section(read(TEMPLATE), "## Scope")
    assert f"\n{TABLE}\n" in scope
    holds(
        flattened(scope.split(TABLE)[0]),
        ("*Cases left out*", "in no other item of *Scope*"),
        "the placeholder of *Scope*",
    )


def test_the_framer_handles_or_lists_each_case_and_reads_past_a_later_act():
    """Row A2."""
    order = [
        position(FRAMING, lead)
        for lead in (HANDLED, LATER, "**Bound each message, not the reading.**")
    ]
    assert order == list(range(order[0], order[0] + 3))
    # The checklist's bullets stand in one paragraph.
    assert (
        "- **A test the work removes, moves or narrows.**"
        in (paragraphs(FRAMING)[order[0] - 1])
    )
    holds(
        paragraph(FRAMING, HANDLED),
        (
            "each *Done when* item, each decision of the issue and the harm",
            "not from the issue's examples",
            "A case that a probe of yours showed is on the list",
            "Handle a case in which the harm comes",
            "never a `left to the build` row",
        ),
        HANDLED,
    )
    holds(
        paragraph(FRAMING, LATER),
        ("when the act stops coming", "state in the same row what stands then"),
        LATER,
    )
    assert "the rows of *Cases left out* among them" in flattened(read(FRAMING))


def test_the_reading_of_the_frame_looks_for_each_case():
    """Row A3."""
    holds(
        flattened(read(READING)),
        (
            "weaker than the issue asks, case by case",
            "a case that neither an acceptance row nor a row of *Cases left out* holds",
            "a row of that table that does not say what handling the case would take",
            "a result that a later act brings, stated with no word on the state",
            "It also looks for where the frame departs from the issue's direction",
            "A finding round opens that section where a *Decision* cell reads "
            "`deferred`",
            "and a framer opens it where `skills/implement/framing.md`",
            "the orchestrator edits no frame file but the *Decision* cells of the "
            "cases left out",
        ),
        READING,
    )


def test_a_round_answers_the_issue_in_each_case_before_the_promises():
    """Row A4."""
    assert position(REVIEW, ANSWERED) + 1 == position(REVIEW, FOUR_WAYS)
    holds(
        paragraph(REVIEW, ANSWERED),
        (
            "before it opens the frame",
            "answers the first question of stage 1 in each",
            "the third question in each case the diff changes",
            "names the cases it was answered in",
        ),
        ANSWERED,
    )
    assert (
        "does what the issue asks (*An item of the issue is answered in each case "
        "its words cover*)"
    ) in flattened(read(REVIEW))
    template = flattened(section(read(TEMPLATE), "## Scope"))
    holds(template, (TEMPLATE_KINDS,), TEMPLATE)
    holds(paragraph(REVIEW, ANSWERED), (ROUND_KINDS,), ANSWERED)


def test_a_case_left_out_is_a_finding_by_what_the_target_gives():
    """Row A5."""
    assert position(REVIEW, FOUR_WAYS) + 1 == position(REVIEW, LEFT_OUT)
    holds(
        paragraph(REVIEW, LEFT_OUT),
        (
            "takes each row of `### Cases left out`",
            "runs the case at the target",
            "`frame/design.md`, each item that *Scope* puts out",
            "each acceptance row whose *Given* says less than the issue's words",
            "a *Done when* item or a decision of the issue not met",
            "the harm the issue describes, or something that worked at the base",
            "None of these is a ground for passing it: a *Scope* item, an acceptance "
            "row, a `chosen` row, a row of `gaps.md`, a test that pins the result, "
            "that the issue does not name the case, or that the base gives the same",
            "Three grounds pass it",
        ),
        LEFT_OUT,
    )


def test_a_promise_a_later_act_keeps_is_read_where_the_act_does_not_come():
    """Row A6."""
    assert position(REVIEW, LEFT_OUT) + 1 == position(REVIEW, KEPT)
    holds(
        paragraph(REVIEW, KEPT),
        (
            "the state in which the act no longer comes",
            "for a change that moved the act behind that state",
            "A promise the code does not keep there is a finding",
        ),
        KEPT,
    )


def test_the_frames_word_is_no_ground_for_a_case_it_leaves_out():
    """*Scope* item 5 and H5."""
    holds(
        paragraph(PROOFER, "**The implementer's account is a claim.**"),
        (
            "and for a case the frame leaves out only on a ground that passes it by",
            "*A case the frame leaves out is run, and the frame's word does not "
            "settle it*",
        ),
        PROOFER,
    )


def test_the_frame_shows_what_the_base_gave_where_it_says_as_today():
    """#2177, row A1."""
    cell = [
        line
        for line in read(TEMPLATE).splitlines()
        if line.startswith("| <a short name>")
    ]
    assert len(cell) == 1
    holds(
        cell[0],
        (
            'by "as today" or other words',
            "after a failure, an interruption or a race stays as it was",
            "`at the base:`",
        ),
        "the *Verifiable how* cell of the template",
    )
    holds(
        paragraph(FRAMING, LATER),
        (
            "its *Verifiable how* cell holds `at the base:`",
            "the events in their order, the failure coming once",
            "what they gave at the commit you read",
            "the command that ran them there or the file and the quoted line",
            "the row states that result and no",
        ),
        LATER,
    )


def test_the_reading_of_the_frame_looks_for_a_missing_base_result():
    """#2177, row A2."""
    holds(
        flattened(read(READING)),
        (
            'a row that says "as today" of a failure, an interruption or a race '
            "with no `at the base:` in its *Verifiable how* cell",
        ),
        READING,
    )


def test_a_round_runs_an_as_today_at_the_base_and_at_the_target():
    """#2177, row A3."""
    holds(
        paragraph(REVIEW, KEPT),
        (
            "is run and not closed by reading, whatever its `at the base:` says",
            "the same events in the same order at both commits, the failure "
            "coming once",
            "Each such row has a row of `## Probes` that gives both results",
            "or, where the round could not run it at both, a row of `## Not judged`",
            "a result the base gave better",
        ),
        KEPT,
    )


def test_a_round_that_skipped_the_run_is_seen():
    """#2177, row A4."""
    text = flattened(read(ROUNDS))
    holds(
        text,
        (
            "or takes a finding round as having left nothing open",
            "In a finding round's record, the row of `## Probes` or of `## Not judged`",
            "the orchestrator resumes the proofer to run it",
        ),
        ROUNDS,
    )
    rows = [
        line
        for line in section(read(ROUND_TEMPLATE), "## Probes").splitlines()
        if '"as today"' in line
    ]
    assert len(rows) == 1
    holds(rows[0], ("`at the base:`", "`at the target:`"), ROUND_TEMPLATE)


DECIDED = "## Each case left out is decided before the build"


def decided():
    return flattened(section(read(READING), DECIDED))


def test_a_left_out_row_says_what_handling_it_would_take():
    """#2176, row A5."""
    run = subprocess.run(
        [sys.executable, AGENTIC, "section", os.path.join(ROOT, TEMPLATE), TABLE],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=ROOT,
    )
    assert run.returncode == 0, run.stderr
    holds(
        run.stdout,
        (
            "| What handling it would take | Decision |",
            "The fifth names what handling the case would add",
            "The sixth reads `open` until the orchestrator decides the row",
            "| <what handling it would add> | `open` |",
        ),
        TABLE,
    )


def test_the_orchestrator_decides_each_row_before_the_build():
    """#2176, row A6."""
    holds(
        decided(),
        (
            "as built or as deferred before the first build spawn",
            "what handling the case would take, as the row says",
            "as a decision and not a proposal",
            "takes the place of the case's row",
            "`deferred <date>, <home>: <grounds>`",
            "goes in a message after that answer that holds such cases and nothing "
            "else",
            "The framer rejects none",
            "the orchestrator decides the row once more",
            "Where the session drew the frame, it handles the case itself",
            "One row of *Judgments of the run*, apart from a reading's row and "
            "with none of its numbers",
        ),
        DECIDED,
    )
    holds(
        flattened(read(FRAMING)),
        (
            "except a case it decides as built, which is a decision",
            "Answer each proposal with agree",
            "A message after it may hold cases decided as built and nothing else",
            "and reject none",
        ),
        FRAMING,
    )
    holds(
        flattened(read(AFTER)),
        (
            "neither is a case left out that the orchestrator decides as built "
            "before the first build spawn",
        ),
        AFTER,
    )
    order = flattened(read(os.path.join("skills", "implement", "orchestration.md")))
    holds(
        order,
        (
            "it opens that file's *Each case left out is decided before the "
            "build* where `frame/design.md` *Cases left out* holds a row, also "
            "where the session drew the frame",
        ),
        "step 2 of the order inside a ticket",
    )


def test_a_deferral_that_departs_from_an_item_is_written_into_it():
    """#2176, row A7."""
    holds(
        decided(),
        (
            "departs from a decision or a *Done when* item of the issue",
            "rewrites that item in the issue's body",
            "so that the item excepts the case",
            "with the date and the time with its zone",
        ),
        DECIDED,
    )
    holds(
        flattened(read(INSPECTOR)),
        (
            "part of the item where the time it gives is before the branch's "
            "first commit outside `agentory/`, and an agent's word otherwise",
        ),
        INSPECTOR,
    )


def test_a_case_under_a_bar_is_not_deferred():
    """#2176, row A8."""
    holds(
        decided(),
        (
            "something that worked at the base no longer does in it",
            "the issue names the case itself, outside an exception the "
            "orchestrator wrote for a deferral",
            "the harm the issue describes comes in it, unless only a state that "
            "the merged version cannot bring about",
            "Only an answer of the owner's leaves out a case",
        ),
        DECIDED,
    )
    holds(
        paragraph(REVIEW, LEFT_OUT),
        (
            "A deferral under a bar is a finding that names the bar",
            "the issue's body leaves the case out in words that are not the "
            "orchestrator's deferral",
        ),
        LEFT_OUT,
    )
    holds(
        decided(),
        (
            "A row that is barred and not built keeps `open`, and so does a row "
            "added after the first build spawn",
        ),
        DECIDED,
    )


def test_a_deferred_case_within_the_limits_passes_and_an_undecided_one_does_not():
    """#2176, rows A9 and A10."""
    holds(
        paragraph(REVIEW, LEFT_OUT),
        (
            "the row's *Decision* cell reads `deferred`, and what the case gave "
            "is under no bar of",
            "a row that reads `open` or has no *Decision* cell is one nobody "
            "decided on",
        ),
        LEFT_OUT,
    )
    assert (
        "stands whatever the frame says, except on a case that a ground of *A "
        "case the frame leaves out is run" in flattened(read(REVIEW))
    )


def test_a_person_meets_each_deferred_case_in_the_memo():
    """#2176, row A12."""
    holds(
        decided(),
        ("`nothing owed`", "The builder names the case in `gaps.md` `## Not done`"),
        DECIDED,
    )
    facts = (
        "each case among it whose *Decision* cell in `frame/design.md` *Cases "
        "left out* reads `deferred`, with what the case gives and the home the "
        "cell names",
    )
    memo = os.path.join("templates", "records", "sdd-gaps.md")
    holds(flattened(section(read(memo), "## Not done")), facts, memo)
    builder = os.path.join("skills", "implement", "SKILL.md")
    holds(
        flattened(
            section(
                read(builder),
                "### 4. The closing memo holds only what the diff cannot show",
            )
        ),
        (
            "A case that the *Decision* column of `frame/design.md` *Cases left "
            "out* marks `deferred` is one of those",
            "what the case gives and where the cell says it goes",
        ),
        builder,
    )
