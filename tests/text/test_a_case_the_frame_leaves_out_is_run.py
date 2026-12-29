"""A case the frame leaves out is run, and the frame's word does not settle it.

#2146: a review round passed a case that the frame had narrowed or dropped, on
the frame's word. The frame now lists such a case, the orchestrator reads that
list before the build, and the finding round runs each row and answers the
issue in each case its words cover. #2176 has the orchestrator decide each such
row before the build, and #2177 has an "as today" of a failure run at the base
and at the target. Each case here holds what the design of the work item that
took its issue asks of a text, in an acceptance row or in *Scope*. #2189 and
#2190 add what a row says of the base, and the order in which a deferral is
written. #2200 has no rare state lift a bar, and #2193 has the messages that
follow a case decided as built ask what its mechanism decides, and end. Whether a
party does what the text says is the party's act, which no case holds.
"""

import os
import subprocess
import sys

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold the texts that state the rules of #2146, #2176,
# #2177, #2189, #2190, #2193 and #2200.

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
    "| What the base gives in it, and what shows it "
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
            "A row of *Cases left out* states what the base gives in the case and "
            "what shows it",
            "Handle a case in which the harm comes, or in which something that "
            "worked at the base no longer does",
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
            "a row that lacks the base's result or what shows it",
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
            "The sixth names what handling the case would add",
            "The seventh reads `open` until the orchestrator decides the row",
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
            "`deferred <date>, <home>: worked at the base and stops: nothing; "
            "<grounds>`",
            "goes in a message after that answer. The framer rejects none",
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
            "A message after it may hold cases decided as built, the question on "
            "what a mechanism decides and rows to fill, and nothing else",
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
            "something that worked at the base stops in it",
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
            "added after the first build spawn: the rule on an `open` row below "
            "holds of each",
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


def test_the_template_asks_what_the_base_gives_and_what_shows_it():
    """#2190, rows A1 and A2: the cell, and the order of the two results."""
    holds(
        flattened(section(read(TEMPLATE), "## Scope")),
        (
            "| What the base gives in it, and what shows it | What the tree gives "
            "in it once the work is built |",
            "The third says what a person or another program gets at the base, the "
            "commit named under the title, after the same events as the fourth "
            "cell states",
            "the command that ran them there with what it gave, or the file and "
            "the quoted line",
            "For a case in what the work first adds, it says what they get at the "
            "base instead",
            "A third cell that cannot be shown says so and why",
            "| <what the base gives, and what shows it> |",
        ),
        TABLE,
    )


def test_a_row_is_held_against_what_worked_at_the_base_before_it_is_deferred():
    """#2190, rows A3 and A5."""
    holds(
        decided(),
        (
            "A row is not deferred while its cell *What the base gives in it, and "
            "what shows it* lacks the result or what shows it",
            "opens what the cell names, the file at the quoted line or the command "
            "and what it gave, and runs nothing for it",
            "compares that cell with the one on what the tree gives once the work "
            "is built",
            "and so answers, before it weighs any ground, whether something that "
            "worked at the base stops",
            "`<grounds>` open with what the two cells on the base and on the built "
            "work give, then say why the other bars do not hold where one comes "
            "near, and then weigh",
            "A cell that says the result cannot be shown, and why, is filled, and "
            "its row is not deferred: it is decided as built, or keeps `open`",
        ),
        DECIDED,
    )


def test_a_row_that_lacks_the_base_goes_to_the_framer_to_be_filled():
    """#2190, row A4."""
    holds(
        decided(),
        (
            "where the table has no column for it",
            "where it is empty",
            "where it holds a result and nothing that shows it",
            "where what it names does not show the result",
            "as a row to fill, which is no proposal",
            "the reading's four numbers do not count it",
            "or, where the framer's answer first gave the row, in a message after "
            "that answer",
            "Each row is sent once to be filled",
            "Where the session drew the frame, it fills the cell itself",
        ),
        DECIDED,
    )
    holds(
        flattened(read(READING)),
        (
            "except a case decided as built and a row to fill",
            "hands it a case decided as built or a row to fill",
        ),
        READING,
    )
    holds(
        flattened(read(FRAMING)),
        (
            "a row of *Cases left out* that it sends you to fill, which is neither",
            "adding its column where the table has none",
        ),
        FRAMING,
    )
    holds(
        flattened(read(AFTER)),
        ("or a row of that table that it sends to be filled",),
        AFTER,
    )


def test_the_exception_stands_in_the_item_before_the_cell_and_the_build():
    """#2189, rows A6, A7 and A8."""
    text = decided()
    holds(
        text,
        (
            "The build begins at that spawn, or at that edit",
            "the orchestrator first rewrites that item in the issue's body, or in "
            "the file that holds the body where the session has no tracker",
            "Each such item takes it where the case departs from several",
            "Where the edit is refused or fails, the row is not deferred",
            "Only then does the orchestrator write `deferred <date>, <home>: "
            "worked at the base and stops: nothing; <grounds>`",
            "Both writes end before the build begins",
            "takes one whose time is not before the branch's first commit outside "
            "`agentory/`, or one that stands outside the item as a note or a "
            "comment, as an agent's word, and withholds",
        ),
        DECIDED,
    )
    assert text.index("first rewrites that item") < text.index(
        "Only then does the orchestrator write"
    )


def test_a_refused_edit_takes_out_what_another_item_took():
    """#2189, row A8."""
    holds(
        decided(),
        (
            "Where the edit is refused or fails, the row is not deferred, and an "
            "item that already took the exception loses it, as the rule on a "
            "kept exception below has it",
        ),
        DECIDED,
    )


def test_a_stopped_deferral_has_three_outcomes():
    """#2189, row A9."""
    holds(
        decided(),
        (
            "The exception then stands in the item and the cell reads `open`",
            "Where the build has not begun, the session that resumes decides the "
            "row as any open row",
            "Where it defers, it writes the exception into each item the case "
            "departs from that still lacks it, and then the cell",
            "Where the case is built or the row keeps `open`, the rule on a kept "
            "exception takes the exception out",
            "Where the build has begun, the row is not deferred, and both rules "
            "above hold: the one on a kept exception and the one on an `open` "
            "row",
        ),
        DECIDED,
    )


def test_a_missed_exception_sets_the_cell_back_and_takes_the_others_out():
    """#2189, row A10."""
    holds(
        decided(),
        (
            "the build has begun and an item the case departs from holds no "
            "exception, the orchestrator writes no exception and sets the cell "
            "back to `open`",
            "Each other item that holds an exception then loses it, by the rule "
            "on a kept exception above, and the rule on an `open` row above holds "
            "of the row",
        ),
        DECIDED,
    )


def test_an_item_keeps_an_exception_only_for_a_deferred_row():
    """#2189, row A12."""
    holds(
        decided(),
        (
            "An item holds an exception that says the orchestrator deferred a "
            "case only while the row's *Decision* cell reads `deferred`, or "
            "between the two writes of a deferral",
            "In every other state the orchestrator takes the exception out of "
            "each item that holds it, as soon as it decides or finds that the row "
            "is not deferred, also once the build has begun",
            "The item then reads as it did before the deferral, and what the "
            "owner wrote stays",
            "A cell that is set back to `open` is written before the exceptions "
            "are taken out",
        ),
        DECIDED,
    )


def test_an_exception_that_cannot_be_taken_out_settles_nothing():
    """#2189, row A13."""
    holds(
        decided(),
        (
            "the orchestrator makes it again before it spawns the inspector",
            "Where it fails again, the item keeps the exception, and that settles "
            "nothing",
        ),
        DECIDED,
    )


def test_an_open_row_waits_only_for_a_finding_round_still_to_come():
    """#2189, rows A14, A15 and A16."""
    holds(
        decided(),
        (
            "An `open` row waits for nothing but a finding round that is still to come",
            "In a work item that takes the review chain, before its finding "
            "round, the row waits for that round",
            "Where no finding round has read the row as `open` and none is to "
            "come, as in a work item routed `straight to the PR` or one whose "
            "finding round has run",
            "the orchestrator settles the row itself, whatever left it `open`, as "
            "soon as it finds this and at the latest before it spawns the "
            "inspector",
            "raises no route and spawns no finding round for it",
            "decided as built where the build has not begun. After that, it is a "
            "decision made after the frame is committed",
            "a row of `frame/questions.md` whose `Who can answer` cell reads `a "
            "person`",
            "departs from a decision or a *Done when* item of the issue, or a bar "
            "above holds of it or cannot be ruled out, the default of that "
            "question is that the work item waits for the answer",
            "a `cleared` verdict does not take the answer's place",
            "In every other case the default leaves the case as the built work "
            "gives it, and the run goes on",
        ),
        DECIDED,
    )


def test_the_policy_root_states_what_a_row_says_and_when_a_deferral_stands():
    """*Scope* item 6."""
    path = os.path.join("docs", "running", "the-agent-set.md")
    holds(
        paragraph(
            path,
            "**A frame lists each case the issue's words cover that it leaves out",
        ),
        (
            "A row says what the base gives in the case and what shows it, and no "
            "row that lacks this is deferred",
            "stands in that item before the build begins",
            "No item keeps such an exception for a case that is not deferred",
        ),
        path,
    )
    holds(
        paragraph(path, "**The orchestrator reads the frame against the issue"),
        ("a row of *Cases left out* that the framer has to fill, are no proposals",),
        path,
    )


def test_a_rare_state_lifts_no_bar():
    """#2200, rows S1 and S2: the bars are read before anything is weighed."""
    text = decided()
    holds(
        text,
        (
            "A case is not deferred where one of these holds of it",
            "a row on which a bar holds is a barred row",
            "something that worked at the base stops in it. A refusal that the "
            "base gave is something that worked, unless the issue asks to end "
            "that refusal in the case",
            "A bar holds whatever handling the case would take, however rare the "
            "state is, and however small the harm looks",
            "The exception in the bar on the issue's harm, for a state that the "
            "merged version cannot bring about, is that bar's alone and lifts no "
            "other",
        ),
        DECIDED,
    )
    order = [
        text.index(lead)
        for lead in (
            "The build begins at that spawn",
            "A case is not deferred where one of these holds",
            "A row is not deferred while its cell",
            "On a row on which no bar holds, the orchestrator weighs",
            "- **Built.**",
        )
    ]
    assert order == sorted(order)
    assert "no longer does, the row is not deferred" not in text


def test_only_a_row_under_no_bar_is_weighed_and_its_cell_answers_the_bar():
    """#2200, row S3."""
    holds(
        decided(),
        (
            "On a row on which no bar holds, the orchestrator weighs what handling "
            "the case would take, as the row says, against who meets the result "
            "and for how long",
            "How rare the state is counts in that weighing, and in no bar",
            "The words from `worked` to `nothing;` are fixed, and they answer the "
            "bar on what worked at the base: a cell that would need another word "
            "than `nothing` there is not a deferral, and its row is built or "
            "keeps `open`",
        ),
        DECIDED,
    )


def test_a_deferral_written_without_the_answer_is_decided_anew():
    """#2200, row S4."""
    holds(
        decided(),
        (
            "A cell that reads `deferred` without the words from `worked` to "
            "`nothing;` was written before this rule",
            "Where the build has not begun, the orchestrator decides the row anew, "
            "and the rule on a kept exception below holds where the row ends as "
            "not deferred",
            "Where the build has begun, the cell stands, and the finding round "
            "runs the row as it runs any deferred row",
        ),
        DECIDED,
    )


def test_a_barred_row_brought_by_a_built_case_asks_about_the_mechanism():
    """#2193, row S5: the next message, its question and the last message."""
    holds(
        decided(),
        (
            "Where handling a case brings a barred row, the next message asks what "
            "the mechanism decides",
            "leaves or brings a barred row, or a row whose cell for the base is "
            "not filled, the orchestrator's next message decides as built each "
            "barred row that is worth a build and puts the question below on it, "
            "and it does not ask for the mechanism to be widened",
            "where it holds rows to fill alone it puts no question",
            "The question is put once in a work item. After its answer one more "
            "message may go, with the cases that are then decided as built, and "
            "it is the last",
            "No more than four messages go in all, the reading's among them, and "
            "the fourth is the last whatever it holds",
            "The reading's message, and a message on a row that an answer first "
            "gave, go as stated above",
            "Each message after the reading's may also hold rows to fill, and holds "
            "nothing beside cases decided as built, the question and rows to fill",
            "After the last, a barred row that is not handled keeps `open`, and so "
            "does a row still to be filled",
            "with no message where it is deferred",
        ),
        DECIDED,
    )
    holds(
        decided(),
        (
            "which mechanism of the frame leaves it, what that mechanism has to "
            "know to decide right, and which fact shows this directly",
            "adds each such fact it has read, as a coordinate",
            "*The rule a mechanism is kept against*",
            "takes out of the frame what then decides nothing",
            "what it looked at and why no such fact serves",
            "The framer puts the same question to itself first",
            "Where the session drew the frame, it puts the question to itself and "
            "sends no message",
        ),
        DECIDED,
    )


def test_the_count_of_the_messages_stands_in_a_record_before_each_goes():
    """#2193, row S9: a session that resumes reads how many messages went out."""
    holds(
        decided(),
        (
            "The same row says how many messages to the framer have gone out, the "
            "reading's and the one about to go among them, and whether one of them "
            "put the question below",
            "The orchestrator writes it, or brings it up to date, before it sends "
            "any message after the reading's, one that holds rows to fill alone "
            "among them, and a session that resumes reads the count there",
        ),
        DECIDED,
    )


def test_the_framer_puts_the_question_before_it_hands_a_barred_row_back():
    """#2193, row S5: the framer's half."""
    holds(
        paragraph(
            FRAMING,
            "**An orchestrator's reading of the frame is answered in one exchange.**",
        ),
        (
            "the question on what a mechanism decides",
            "Where your handling of one would leave a row on which a bar of that "
            "section holds, put that question to yourself before you hand the row "
            "back, and answer it where the orchestrator puts it",
        ),
        FRAMING,
    )


def test_the_policy_root_states_the_bar_and_the_bound():
    """*Scope* item 5 of the work item that took #2193 and #2200."""
    path = os.path.join("docs", "running", "the-agent-set.md")
    holds(
        paragraph(
            path,
            "**A frame lists each case the issue's words cover that it leaves out",
        ),
        (
            "A case in which something that worked at the base stops, a refusal "
            "among it, is not deferred however rare its state is, and the cell of "
            "a deferral says that nothing of the kind stops",
        ),
        path,
    )
    holds(
        paragraph(path, "**The orchestrator reads the frame against the issue"),
        (
            "Where handling a case decided as built brings another that may not be "
            "deferred, the next message asks what the mechanism decides",
            "the messages before the build are bounded",
        ),
        path,
    )
