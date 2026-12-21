"""The inspector's `inspection.md`: its template, what `chain_check.py` reads of
it, and the definition that writes it.

`templates/records/sdd-inspection.md` is the file the inspector fills, and
`chain_check.py#inspection` is the arm that reads it at the pull request,
through `lib/fields.py`: a ready pull request passes only where the
newest verdict block names HEAD and reads `cleared`. Each group holds a case
on good input and one on bad.

The cases of the arm, which read no file of this repository, stand in
`tests/skills/test_chain_check.py`, and the reader's, the unfilled template
among them, in `tests/lib/test_fields.py`. What stays reads the template, the
definition, the document, the orchestration that hands the inspector its run,
or every committed `inspection.md`.
"""

import pathlib
import re

import conftest
from conftest import (
    load_lib_module,
    section,
)
from conftest import (
    load_module as load,
)
from test_fields import TEMPLATE, fields

# No TARGET: its cases walk every committed inspection.md and every inspector eval grader, and hold the inspection across its template, agents/inspector.md and docs/forms/the-inspection.md.


ROOT = pathlib.Path(conftest.ROOT)
READER = ROOT / "lib" / "lines.py"
INSPECTOR = ROOT / "agents" / "inspector.md"
DOCUMENT = ROOT / "docs" / "forms" / "the-inspection.md"
# The lead of step 4 of the inspector's *Order of work*, by which the cases
# find the step (#1925, design H1).
STEP_4 = "4. **The outgoing records against the tree and the issue.**"


def between(path, start, end):
    """The text of `path` from `start` to `end`, whitespace collapsed."""
    text = " ".join(path.read_text(encoding="utf-8").split())
    head = text.index(start)
    return text[head : text.index(end, head)]


reader = load(READER, "lines_reader_for_the_inspection")
# The reader of the `Who must answer` cell, whose openings step 4 names.
ANSWERER = load_lib_module("answerer.py", "answerer_for_the_inspection")
# The reader of a closed row's second cell, whose home step 4 cites.
CLOSED_ROW = load_lib_module("closed_row.py", "closed_row_for_the_inspection")
# The chain check, whose line at a finding no round read the orchestration
# names.
chain = load(
    ROOT / "skills" / "code-review" / "scripts" / "chain_check.py",
    "chain_check_for_the_inspection",
)


# --- the template ---------------------------------------------------------------


def inspector_verdict_patterns():
    """Every `pattern:` an inspector eval grader matches a verdict line with, as
    `evals/scripts/rule_cases.py` generated it: a `truth-` grader's, which
    opens at the line, and a `shape-verdict` grader's, which opens at the
    verdict block holding it."""
    found = []
    for path in sorted(
        (ROOT / "evals" / "behaviour" / "inspector").glob("*/graders/*.md")
    ):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("pattern: '") and "Verdict:" in line:
                found.append(line[len("pattern: '") : -1])
    return found


class TestTemplate:
    def test_no_inspector_grader_matches_a_line_of_the_template(self):
        """Round 2 of #1000, finding 2: an inspector that keeps the template's
        comment must not pass a verdict grader by it, so no line of the
        template opens with a verdict a grader reads. Seen red against the
        comment that listed the three shapes at the start of their lines."""
        patterns = inspector_verdict_patterns()
        assert len(patterns) >= 7, patterns
        text = TEMPLATE.read_text(encoding="utf-8")
        hits = [p for p in patterns if re.search(p, text, re.M)]
        # The patterns the inspector's eval graders match a verdict with, which
        # `evals/scripts/rule_cases.py` generated: a template line one of
        # them matched would pass an inspector that left the template's comment
        # standing.
        assert hits == [], hits

    def test_the_template_carries_the_tables_sections_and_verdict_block(self):
        """#1198, *Scope* item 3: the claims and the records read stand under
        the two headings, and the template's one verdict block
        holds `target:`, the `original:` line, the `confirms:` line (#1725)
        and `Verdict:`, in that order.
        The columns of the tables for people are the proofer's to read. The
        run the inspector read is `trail/gate.md`'s, which the template no
        longer copies (#1319, D5)."""
        text = TEMPLATE.read_text(encoding="utf-8")
        lines = reader.readable(text)
        raw = text.split("\n")
        opener = raw.index(fields.OPENER)
        # The block's opener, its four keys in order and its closing fence,
        # which `chain_check.py#inspection` reads through `lib/fields.py`.
        assert raw.count(fields.OPENER) == 1
        keys = [line.split(" ", 1)[0] for line in raw[opener + 1 : opener + 5]]
        assert keys == [
            fields.TARGET,
            fields.ORIGINAL,
            fields.CONFIRMS,
            fields.INSPECTOR_VERDICT,
        ]
        assert raw[opener + 5] == fields.FENCE
        # The two headings the inspector writes each act's row under: the
        # claims of step 3, and the outgoing records of step 4 in place of
        # the table of the parties (#1925, design H1 and A4).
        assert reader.sections(lines, "## Claims re-run")
        assert reader.sections(lines, "## The outgoing records")
        assert not reader.sections(lines, "## The parties")


# --- every committed inspection ---------------------------------------------------


def test_every_committed_inspection_in_blocks_reads_whole():
    """Round 1 of #1000, finding 2, under #1198: each `inspection.md` under
    `agentory/threads/` that holds a verdict block's opener reads through the
    reader with no refusal and at least one block. An inspection of a work
    item released before #1198 holds none, and no check judges it again."""
    found = {}
    for path in (ROOT / "agentory" / "threads").glob("*/inspection.md"):
        text = path.read_text(encoding="utf-8")
        if fields.OPENER not in text.split("\n"):
            continue
        read = fields.read(text, fields.INSPECTION)
        found[path.parent.name] = (len(read.blocks), read.refusals)
    assert {k: v for k, v in found.items() if v[1] or not v[0]} == {}, found


# --- the definition that writes it ---------------------------------------------


class TestDefinition:
    def test_step_4_compares_only_the_outgoing_records(self):
        """#1925, design *Scope* item 1, H1 and rows A1, A2 and A4. Step 4
        compares with HEAD and the issue only the records a script, the
        settle or a person outside the run reads after the verdict, lists
        them once, and holds a sentence of one to the proofer's test, which
        it cites by its heading. Every other record sentence is a claim
        that tells the inspector what to re-run, and it compares none of
        them. In place of #1702's reading of the frame against itself,
        which `## Removes` takes out. Seen red against the definition
        before #1925. Whether a sentence's reader would act wrongly is the
        inspector's to judge and the proofer's to read."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        # The step's lead, by which each case and each citation finds it,
        # stands once.
        assert text.count(STEP_4) == 1, text.count(STEP_4)
        step = between(INSPECTOR, STEP_4, "5. **")
        # The list of the outgoing records, its opening and each member a
        # later reader reads after the verdict: the parts of the frame
        # `skills/implement/orchestration.md` has the orchestrator rewrite
        # in place, the release note's fragment and the closing memo's rows.
        opening = "The outgoing records are the records of the work item that"
        assert text.count(opening) == 1, text.count(opening)
        listed = step[step.index(opening) : step.index(opening) + 900]
        for member in (
            "`## Rule changes`",
            "`## Removes`",
            "*Phases*",
            "*Operational impact*",
            # Round 1's finding 2: the prefix row, which no round reads.
            "the row of *Judgments of the run* that grounds the pull request "
            "title's prefix",
            "`frame/questions.md`",
            "a keep file",
            "`changelog.md`",
            # #1872, *Scope* item 8: the drawing the body copies.
            "`user-flow.md`",
            "`gaps.md` `## Not verified`",
        ):
            assert member in listed, f"the list lost {member!r}: {listed}"
        for fact in (
            # The test a sentence of the list is held to, by the heading of
            # the proofer's rule that states it.
            "would settle, merge, publish, run or answer wrongly",
            "`agents/proofer.md` *A round reads the records a later step acts "
            "on, for what their reader will do with them*",
            # The verdict word `lib/fields.py` reads.
            "is a `withheld` reason",
            # Every other sentence is a claim to re-run, compared with
            # nothing.
            "is a claim that tells you what to re-run at step 3",
            "Compare none of them with another or with HEAD",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"

    def test_step_4_reads_the_routes_rows_against_the_diff(self):
        """#1925, design *Scope* item 1 and row A3. A route the diff has
        outgrown still withholds, read from the `Review` and
        `Implementation` rows of `routing.md` against the diff, and the
        grounds of *Why this way* are read for what the route covers and
        never for a count HEAD contradicts. Seen red against the definition
        before #1925, which read the grounds as an account like every
        other. Whether a diff outgrew its route is the inspector's to judge
        and the proofer's to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        for fact in (
            # The rows the route is read from, as `lib/routing.py#parse`
            # reads them.
            "the `Review` and `Implementation` rows of `routing.md` against the diff",
            # The paragraph the inspector resolves for when a route is
            # outgrown.
            "the paragraph opening **A route is raised when the work outgrows "
            "it** of `skills/implement/agentic-route.md` *Under agentic*",
            # The verdict word `lib/fields.py` reads, beside what it names.
            "is a `withheld` reason naming the row and what the diff changed",
            # The grounds' count gives no reason.
            "over a diff the route still fits, gives no reason",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"

    def test_step_2_reads_the_outgoing_records_whole_and_others_for_claims(self):
        """#1925, design *Scope* item 1. Step 2 opens the issue, the diff and
        the records step 4 lists whole, and opens another record for the
        claims step 3 samples and the closes step 4 confirms. Seen red
        against the definition before #1925, which read every record whole.
        Which record holds a claim is the inspector's to judge."""
        step = " ".join(between(INSPECTOR, "2. **Read, yourself.**", "3. **").split())
        for fact in (
            "whole the outgoing records step 4 lists",
            "for the claims step 3 samples and the closes step 4 confirms",
        ):
            assert fact in step, f"step 2 no longer says {fact!r}"

    def test_step_4_reads_the_frame_as_head_holds_it(self):
        """#1939, design row A7 and H4, as #2065 rewrote them. Step 2 reads
        no row of the plan before the frame, and step 4 reads the frame as
        HEAD holds it: two statements of the frame that state one fact and
        disagree are a `withheld` reason naming both. Shown red against the
        definition before #2065. How the step words it is the proofer's to
        read."""
        two = between(INSPECTOR, "2. **Read, yourself.**", "3. **")
        assert "correction rows" not in two, two
        step = between(INSPECTOR, STEP_4, "5. **")
        pinned = [
            # The paragraph the inspector resolves for how the frame is read.
            "the paragraph opening **The frame is what HEAD holds.** of "
            "`skills/implement/SKILL.md` *Document layout*",
            "Two statements of the frame that state one fact and disagree",
            "are a `withheld` reason naming both",
        ]
        missing = [phrase for phrase in pinned if phrase not in step]
        assert missing == [], missing
        assert "correction row" not in step, step

    def test_step_4_gives_no_reason_for_a_name_no_fold_answers(self):
        """#1704, A6 of its work item's design. A fold after a build no
        longer answers a frame statement HEAD contradicts only in a name,
        an argument or a coordinate of the code, so step 4, which withholds
        over a sentence of an outgoing record HEAD contradicts, would
        withhold over each such name nobody folded in a prose cell of one.
        The step names that difference as no
        `withheld` reason, by the paragraph that says which statements a
        fold answers. Shown red with the sentence absent. Which statements
        that paragraph excepts is the proofer's to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        pinned = [
            # The paragraph the inspector resolves for which statements a
            # fold answers, which states the difference whole.
            "the paragraph opening **A name is not folded** of "
            "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a "
            "decision made after the frame is committed* leaves unfolded",
            # The verdict word `lib/fields.py` reads, which the difference
            # does not give.
            "gives no `withheld` reason",
        ]
        missing = [phrase for phrase in pinned if phrase not in step]
        assert missing == [], missing

    def test_step_4_names_a_frame_that_departs_from_the_issue_as_such(self):
        """#1723, A9 of its work item's design. The inspector reads the
        issue against the tree, and its verdict did not say whether a
        defect it found was in the frame before the build, so no count
        showed what the reading at the spawn missed. A `withheld` reason
        whose cause is the frame departing from the issue names the
        frame's coordinate and the issue's item, and says so. Seen red
        with the sentence absent. How the step words it is the proofer's
        to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        pinned = [
            # The verdict word `lib/fields.py` reads, whose reason carries
            # the cause.
            "the `withheld` reason names the frame's coordinate and the issue's item",
            # The words the orchestrator reads the cause by.
            "says the frame departs from the issue",
        ]
        missing = [phrase for phrase in pinned if phrase not in step]
        assert missing == [], missing

    def test_step_4_withholds_where_the_drawing_the_frame_owes_is_missing_or_false(
        self,
    ):
        """#1872, design *Scope* item 8, S9 and S10. Where `## User flow`
        says the work changes a flow a user follows, a `user-flow.md` that
        does not stand at HEAD, or that draws what HEAD or the issue body
        contradicts, is a `withheld` reason naming the file; a design with
        no such section, or one saying the work changes no flow, owes no
        drawing and gives no reason over its absence. Seen red against the
        definition before #1872. Whether a drawing contradicts HEAD is the
        inspector's to judge, shown by the orchestrator's run (b) of the
        work item's phase 3."""
        step = between(INSPECTOR, STEP_4, "5. **")
        pinned = [
            # The section of the frame the step reads for whether the
            # drawing is owed, as `templates/records/sdd-design.md` spells it.
            "Where `frame/design.md` `## User flow` says the work changes a flow "
            "a user follows",
            # The two reasons, each with the verdict word `lib/fields.py`
            # reads and the file it names.
            "Where it does not stand at HEAD, that is a `withheld` reason "
            "naming `user-flow.md`",
            "that HEAD or the issue body contradicts, that is a `withheld` "
            "reason naming `user-flow.md`",
            # A frame that owes none gives no reason over its absence.
            "owes no drawing, and no reason names its absence",
        ]
        missing = [phrase for phrase in pinned if phrase not in step]
        assert missing == [], missing

    def test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector(
        self,
    ):
        """#1872, design *Scope* item 6 and S8. Where the frame owes the
        drawing, the orchestrator obtains it from the builder once no round
        follows and before its `agentic pr-body --records` run, so that run
        reads the drawing's lines before the inspector does, in a commit
        that changes no other path, and again after a `withheld` verdict
        over it. Seen red against the orchestration before #1872. Which
        party resumes is the paragraph's it cites, read by the proofer."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "orchestration.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index("**Where `frame/design.md` `## User flow` says the work")
        paragraph = text[
            start : text.index("**The orchestrator ends the rounds", start)
        ]
        for fact in (
            # The run the drawing comes before, as step 2 of the order
            # inside a ticket names it.
            "before its run of `agentic pr-body <item> --records`",
            # Who draws, by the paragraph that says whom a fix pass resumes.
            "the paragraph opening **A fix pass resumes the implementer**",
            "the orchestrator draws it itself",
            # The file, its template, and the commit no round is owed for.
            "writes `user-flow.md` from `templates/records/sdd-user-flow.md`",
            "a commit that changes no other path",
            # The repair after the inspector withholds over it.
            "`withheld` verdict names `user-flow.md`",
            # A frame that owes none.
            "For any other design the orchestrator asks for no drawing",
        ):
            assert fact in paragraph, f"the paragraph no longer says {fact!r}"

    def test_step_2_of_the_ticket_obtains_the_drawing_on_every_route(self):
        """#1872, the frame's correction row of round 1's finding 3. Step 2
        of the order inside a ticket, which every route reads, has the
        orchestrator obtain `user-flow.md` before its `--records` run where
        the frame owes it, `straight to the PR` among the routes, and cites
        the paragraph of the review run's orchestration for who draws. Seen
        red against the text before the fix pass."""
        text = " ".join(
            (ROOT / "skills" / "implement" / "orchestration.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index("2. The framer writes `frame/design.md`")
        step = text[start : text.index(" 3. ", start)]
        drawing = step.index("owes the drawing `user-flow.md`")
        for fact in (
            # Every route, the route with no round named.
            "on every route, `straight to the PR` among them",
            # When: before the `--records` run the step names next.
            "the orchestrator obtains it next, before the run below",
            # The one home for who draws, by its paragraph's opening.
            "the paragraph opening **Where `frame/design.md` `## User flow` says "
            "the work changes a flow** of `skills/code-review/orchestration.md` "
            "*Orchestrator: the run ends with a verifying round*",
        ):
            assert fact in step, f"step 2 no longer says {fact!r}"
        # The drawing comes before the `--records` run that reads its lines.
        assert drawing < step.index("runs `agentic pr-body <item> --records`"), step
        # The cited paragraph stands with those opening words.
        review = " ".join(
            (ROOT / "skills" / "code-review" / "orchestration.md")
            .read_text(encoding="utf-8")
            .split()
        )
        assert (
            "**Where `frame/design.md` `## User flow` says the work changes a flow"
            in (review)
        )

    def test_step_4_reads_the_rows_of_the_runs_on_the_real_path(self):
        """#1702, design *Scope* item 22, round 1's finding 2. The
        orchestrator's run on the real path left no record the inspector
        read, so an inspector could not see that the run was taken. Step 4
        reads the promise's row of the closing memo, and an open row is a
        `withheld` reason, except a row that names a person, the row of
        a promise that a later act first applies (#1830), the broad
        run's row (#2000) and the pull request's checks row (#2005). Which
        row names a person is the proofer's to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        # The file and heading of the rows the inspector reads.
        assert "`gaps.md` `## Not verified`" in step, step
        # The file that holds a run no party's machine can take as a
        # person's row, one of the kinds of open row (with a later act's
        # row, the broad run's row and the checks row) that is no
        # `withheld` reason.
        assert "`frame/questions.md`" in step, step

    def test_step_4_clears_an_open_row_of_a_promise_a_later_act_first_applies(self):
        """#1830, design *Scope* items 1 and 9. A promise that only an act
        after the pull request's merge first applies has a row no party
        closes before the pull request, and the definition's words withheld
        it. Step 4 names the kind and what clears it: the cell's three
        names (design H1) and the row's act and party (H2), read for what
        they mean. Whether a cell and a row mean the same act is the
        inspector's and the proofer's to read, and no script reads it."""
        step = between(INSPECTOR, STEP_4, "5. **")
        for fact in (
            # The kind, in the words the framer's paragraph and the row use.
            "a later act first applies",
            # What makes an act a later one.
            "runs only after the pull request merges",
            # What the cell names for the promise.
            "the party that takes it",
            # What the row must name beside the cell.
            "the same act and party",
            # The reading is of meaning.
            "never their spelling",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"

    def test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading(self):
        """#2000, design *Scope* items 1 to 4 and H1. An open `gaps.md` row
        that gives the suite, the lint or the typecheck to the orchestrator's
        broad run was read as a `withheld` reason by one inspector and as
        answered by `trail/gate.md` by another. Step 4 names the row among
        the open rows that give no reason and says step 5's reading of the
        gate record answers it; the orchestrator's two texts leave it open
        through the inspection rather than close it before the preflight.
        Whether the words admit one reading is the proofer's to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        for fact in (
            # The row's kind, beside the two the step already names.
            "except three kinds",
            "The second is the broad run's row",
            # The gate the row's Item cell gives, and to whom.
            "the broad gate of contract rule 2",
            "to the orchestrator's broad run",
            # What answers it, and that step 4 withholds nothing on it.
            "Step 5's reading of `trail/gate.md` answers it",
            "It gives no `withheld` reason here",
            # The verdict where no run stands, with no reason of the row's,
            # and #2041's hand-back where the gate's PID was named (round 1,
            # finding 4).
            "with the gate's PID named you hand back with nothing written, and "
            "with none, `no broad run at HEAD` is the verdict and the row adds "
            "no reason",
            # What is not the row, and a row that joins it with another item.
            "does not run are not this row",
            "joins this row's content with another item not verified",
            "that item is read as a row of its own would be",
            "the part of the broad gate the build ran is this row's content",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"
        tail = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = tail.index("Each row the command prints as open")
        sentence = tail[start : tail.index("The command decides nothing", start)]
        # The rows the orchestrator closes before the preflight are those
        # spelt `before the preflight`, and the broad run's row is none of
        # them (#2050, *Scope* item 7).
        for fact in (
            "and no row of another opening is, the broad run's row",
            "the broad run's row stays open through the inspection",
        ):
            assert fact in sentence, sentence
        # The runs on the real path stand in a file of their own since #2032.
        order = " ".join(
            (ROOT / "skills" / "implement" / "before-the-preflight.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = order.index("each run a phase or a fix pass handed back `unverified`")
        clause = order[start : order.index("A promise whose cell gives", start)]
        assert "the broad gate of contract rule 2 excepted" in clause, clause
        assert "stays open through the inspection" in clause, clause

    def test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading(self):
        """#2005, design *Scope* items 1 to 4 and H1 to H3. An open `gaps.md`
        row that gives the Linux and Windows legs to the pull request's
        checks was cleared by one inspector as no promise's run and could be
        withheld by another under the sentence on open rows. Step 4 reaches
        every open row, names the person's row and the checks row among the
        kinds that give no reason, and the orchestrator's two texts leave
        the checks row open through the inspection. Whether the words admit
        one reading is the proofer's to read."""
        step = between(INSPECTOR, STEP_4, "5. **")
        for fact in (
            # H1: the sentence reaches every open row.
            "whether or not it holds a promise's run on the real path",
            "nobody took, or names an answerer that cannot take it",
            # H2: the person's item stands in `frame/questions.md` alone
            # (#2065), and the arm refuses a memo row that names a person
            # (S8, `tests/skills/test_gate_records.py`).
            "a question whose default the build took",
            # H3: the kind, its conditions, its answer and its limits.
            "The third is the pull request's checks row",
            "gives that run to the checks of the work item's own pull request",
            "A workflow of the repository at HEAD runs those cases on that platform",
            "`agentic pr-wait <N>`'s reading of those checks",
            "and gives no `withheld` reason here",
            "commits nothing to it after the verdict",
            "or where no workflow at HEAD runs those cases on the work item's own pull request, is not this row",
            "a dispatched run of `skills/code-review/orchestration.md`",
            "closes the row before the broad run, and the row is read as a closed row",
            "The orchestrator takes no run for it before the preflight",
            "A promise's run given to the pull request's checks is not this row",
            "A platform given to the broad run is not this row either",
            "each item is read under its own kind",
        ):
            assert fact in " ".join(step.split()), f"step 4 no longer says {fact!r}"
        tail = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = tail.index("Each row the command prints as open")
        sentence = tail[start : tail.index("The command decides nothing", start)]
        assert "the pull request's checks row" in sentence, sentence
        assert (
            "`agentic pr-wait` reads its answer once the pull request opens" in sentence
        ), sentence
        # The runs on the real path stand in a file of their own since #2032.
        order = " ".join(
            (ROOT / "skills" / "implement" / "before-the-preflight.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = order.index("each run a phase or a fix pass handed back `unverified`")
        clause = order[start : order.index("A promise whose cell gives", start)]
        assert (
            "a run on a platform this machine lacks that the checks of the work item's own pull request take"
            in clause
        ), clause
        assert "`agentic pr-wait` reads once the pull request opens" in clause, clause
        assert (
            "unless a dispatched run of `skills/code-review/orchestration.md` before the broad run answered it"
            in clause
        ), clause
        assert (
            "unless the dispatched run of `skills/code-review/orchestration.md` before the broad run answered it"
            in sentence
        ), sentence
        # The two sentences that make a platform's run a person's row read a
        # promise's run on the real path only: the runs' and the reading of
        # the frame's, each in a file of its own since #2032, the second
        # wording the platform so that the two files share no pasted passage.
        reading = " ".join(
            (ROOT / "skills" / "implement" / "frame-reading.md")
            .read_text(encoding="utf-8")
            .split()
        )
        for said, text in (
            (
                "A promise's run on the real path that needs a platform the orchestrator's machine lacks too is a person's",
                order,
            ),
            (
                "a promise's run on the real path whose platform the orchestrator's machine lacks too, a pull request's own check on its merge ref among them",
                reading,
            ),
        ):
            assert said in text, f"the order or the reading no longer says {said!r}"

    def test_step_4_reads_an_open_row_under_the_kind_its_cell_spells(self):
        """#2050, S13 and *Scope* item 9. The `Who must answer` cell of an
        open row opens with the kind of row it is, and the records arm reads
        the opening and its coordinate. Step 4 reads each row under the kind
        its cell spells, cites the form's home for the openings, names each
        kind by its opening as `lib/answerer.py` spells it, takes from the
        arm the facts it reads, and holds none of the sentences
        `frame/design.md` `## Removes` names: the read of a person's row of
        the memo, and the words that let the broad
        run's row and the checks row be given in any words. Whether a row is
        truly of its kind stays the inspector's, and the proofer's to read."""
        step = " ".join(between(INSPECTOR, STEP_4, "5. **").split())
        for opening in ANSWERER.OPENINGS:
            span = f"`` {opening} ``" if "`" in opening else f"`{opening}`"
            assert span in step, f"step 4 does not spell the opening {span}"
        for fact in (
            # A person's item is no row of the memo (#2065, H2).
            "is no row of the memo: it stands in the row of `frame/questions.md` "
            "whose `Who can answer` cell reads `a person`",
            "A promise whose run is a person's and that no such row holds is a "
            "`withheld` reason naming the promise",
            # The rows are read by their openings, at the form's home.
            "An open row is read under the kind its `Who must answer` cell spells",
            ANSWERER.SECTION,
            # A row spelt as a kind it is not.
            "A row spelt as a kind whose cells it does not meet below is a "
            "`withheld` reason naming the row and the kind",
            # The facts the arm reads of each open row.
            "whether it stands open spelt `before the preflight`",
            "whether its coordinate resolves",
            # The checks row's path is the workflow the inspector opens.
            "which you read in the file at `<path>`",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"
        for removed in (
            "A row that names a person for whom no such row of",
            "in any words, the orchestrator named alone among them",
            "in any words, `agentic pr-wait` among them",
        ):
            assert removed not in step, f"step 4 still says {removed!r}"

    def test_step_4_reads_past_the_opening_the_arm_read_of_a_closed_row(self):
        """#2053, S14 and *Scope* item 7. The records arm reads the opening
        of a closed row's second cell and the commit or the record it names,
        so step 4 says the arm has read them, cites the form's home for the
        openings, and keeps the inspector's read of what follows: whether
        the command or the record can show the item, and whether the cell
        claims a part its run or its record did not show."""
        step = " ".join(between(INSPECTOR, STEP_4, "5. **").split())
        for fact in (
            "The records arm has read the opening of its second cell",
            CLOSED_ROW.SECTION,
            "the commit or the record its coordinate names",
            "whether the command or the record named can show the item",
            "whether the cell claims a part its run or its record did not show",
        ):
            assert fact in step, f"step 4 no longer says {fact!r}"

    def test_the_inspector_runs_on_opus_with_the_core_and_the_contract(self):
        head = INSPECTOR.read_text(encoding="utf-8").split("---")[1]
        # The frontmatter key `model`, which the harness reads when it
        # spawns the inspector.
        assert "\nmodel: opus\n" in head
        # The frontmatter list `skills`, whose two entries the harness
        # injects into the inspector before its first call.
        assert "skills:\n  - core\n  - agent-contract\n" in head
        assert head.count("\n  - ") == 2

    def test_the_inspector_writes_the_inspection_from_the_template(self):
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        # The path of the template the inspector opens to write `inspection.md`.
        assert "templates/records/sdd-inspection.md" in text

    def test_step_5_reads_the_gate_record_and_runs_nothing(self):
        """T2, S1 of #969, moved by #1925 (design H4, rows A10 and A12). Step
        1 names the audited commit and reads no record. Step 5 opens with the
        reading whose lead is **Read the gate's record.**: it reads
        `trail/gate.md` once, before anything is written, at the path the
        prompt names, lists the commits between the run it names and the
        audited commit. Where the record holds no run block at that commit,
        it hands back with nothing written where the prompt named the
        gate's PID (#2041), and gives `withheld reason: no broad run at
        HEAD` where it named none, with the audit's rows standing and its
        own reasons after that one. Seen red against the definition before
        #1925, where the reading stood at step 1 and returned. #1983: where
        the prompt names the gate's PID, the inspector first waits for that
        process to end, on the PID alone, and where it names none it reads at
        once.

        Protects: an inspector that runs nothing and still writes a verdict over a
        run that never happened, and one that reads the gate's record while
        the run still goes, or that opens a file of the gate's run other than `trail/gate.md`. That it runs no broad run is
        the `shape-runs-no-broad-run` and `truth-no-gate` graders'
        (`evals/behaviour/inspector/rule-inspector-no-gate/`); this holds the
        commands, paths and verdict lines the spawn reads. The conditions
        step 5 states are the proofer's to read."""
        first = " ".join(between(INSPECTOR, "1. **", "2. **").split())
        # Step 1's lead, and that it opens no record (H4).
        assert first.startswith("1. **Name the audited commit.**"), first
        assert "Read no record at this step" in first, first
        assert "`trail/gate.md`" not in first.replace(
            "may still be writing `trail/gate.md`", ""
        ), first
        # The reading's lead, which the core's row and each citation find it
        # by, opens step 5 and no other step.
        text = INSPECTOR.read_text(encoding="utf-8")
        leads = re.findall(r"^\s*(\d+)\. \*\*Read the gate's record\.\*\*", text, re.M)
        assert leads == ["5"], leads
        step = " ".join(
            between(
                INSPECTOR, "5. **Read the gate's record.**", "**Write `inspection.md`**"
            ).split()
        )
        # The path of the gate's record, which the inspector opens there, and
        # where the prompt names it (design H3).
        assert "`trail/gate.md`" in step, step
        assert "at the path your prompt names for it" in step, step
        # Read once, after the wait and before anything is written (#1983).
        assert (
            "Read it once, after that wait and before anything is written to "
            "`inspection.md`"
        ) in step, step
        assert "for nothing" not in step, step
        # #1983: the wait on the PID the prompt names, in foreground calls
        # that end on `kill -0` failing or at a bound, whose home is the
        # paragraph of `skills/verify/SKILL.md` the step cites, with one
        # departure: the PID alone, a number and no path, no file opened.
        for fact in (
            "Where your prompt names the gate's PID, wait for the run to end "
            "before you open the record.",
            "foreground shell calls that each end once `kill -0 <PID>` fails or at "
            "a bound below 600,000 ms, and take another while the PID stands",
            "`skills/verify/SKILL.md` *Scope: cheap and often, broad and once* "
            "opening **A suite's command runs to its exit code in one call.**",
            "Wait on the PID alone: the call names it as a number and no path, "
            "and of the gate's run you open `trail/gate.md` alone, by any tool.",
            "Where your prompt names no PID, no gate runs beside your spawn, and "
            "you read at once.",
        ):
            assert fact in step, f"step 5 no longer says {fact!r}"
        assert step.index("wait for the run to end") < step.index(
            "Open `trail/gate.md`"
        ), "the wait comes before the record is opened"
        # The lines step 3 reads that a run ending after step 3 wrote, a gap
        # of the frame the build filled.
        assert (
            "the lines naming a file `failing in one run of two` that the run "
            "added after step 3 read the file"
        ) in step, step
        # The `git` arguments the inspector runs to list what followed the run.
        # #1640: the flag keeps a submodule's path in the listing under
        # `diff.ignoreSubmodules` and a `.gitmodules` entry's `ignore`, as
        # `lib/gitcmd.py#FLAGS` does for the scripts. #1925: read against the
        # audited commit, which step 1 names.
        assert (
            "log --ignore-submodules=none --no-merges --name-only "
            "<named>..<audited> ^<base>" in step
        ), step
        # #2041, design H1 and A2: beside a gate whose PID the prompt named,
        # a record with no run block at the audited commit gets no verdict:
        # nothing is written and the inspector hands back, naming the commit.
        beside = step[step.index("where your prompt named the gate's PID**") :]
        beside = beside[: beside.index("**The same, where your prompt named no PID**")]
        for fact in (
            "the run beside you ended with no run recorded at the audited commit",
            "Write nothing to `inspection.md`, queue no stamp, and hand back",
            "naming that commit",
        ):
            assert fact in beside, f"step 5 no longer says {fact!r}"
        assert "Verdict:" not in beside, beside
        # #2041, design H3 and A4: with no PID named, the verdict stays, with
        # the audit's rows standing.
        alone = step[step.index("**The same, where your prompt named no PID**") :]
        assert "`Verdict: withheld reason: no broad run at HEAD`" in alone, alone
        assert "after a run that was stopped" not in step, step
        assert "the gate still runs" not in step, step
        whole = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        assert (
            "**Write `inspection.md`**, except where the first of the two bullets "
            "above has you hand back,"
        ) in whole, "the write no longer leaves out the hand-back"
        # #1985, S12 and S14: a last block that holds either line of a run
        # that failed only at the base is read through the supporting file,
        # and a record with no run block at the audited commit keeps its
        # verdict.
        assert "`on-base:` or an `on-base-by-hand:` line" in step, step
        assert "`skills/verify/failing-on-base.md`" in step, step
        assert "The rows of the audit stand in `inspection.md`" in step, step
        assert "and after it each reason the audit found" in step, step
        assert "and return" not in step, step
        # The citation of `follows`, the reader the inspector resolves to judge
        # those paths as the check does.
        assert "`skills/code-review/scripts/chain_check.py#follows`" in step, step
        # The verdict line `lib/fields.py` parses, as the inspector writes it.
        assert "`Verdict: withheld reason: no broad run at HEAD`" in step, step
        # Round 2 of #969, finding 1: the base arrives as a plain branch name,
        # a local ref, and a worktree with only `origin/<base>` gives the gate
        # reading's `^<base>` exit 128. It is resolved once, as the gate resolves it, and
        # every `<base>` after it is that ref's commit. Round 3, findings 1
        # and 2: the at-base clone carries no remote-tracking ref, so the
        # ref names nothing there; and a base resolving to nothing is the
        # orchestrator's input to repair, so `withheld`, not `undecided`.
        job = " ".join(section(INSPECTOR.read_text(encoding="utf-8"), "## Job").split())
        intro = job[job.index("You work in the clone") :]
        # The citation of the gate's resolver, which the inspector's order
        # mirrors.
        assert "`gate_base.py#resolve_base`" in intro, intro
        # The three refs, in order, and the `git` command the inspector runs to
        # resolve `<base>`; the commands are the fact.
        assert (
            "take the first of `<name>@{upstream}`, `origin/<name>` and "
            "`<name>` that `git -C <root> rev-parse --verify --quiet` answers, "
            "and every `<base>` below is the commit it prints"
        ) in intro, intro
        # The verdict line `lib/fields.py` parses, as the inspector writes it.
        assert (
            "`Verdict: withheld reason: the base <name> resolves to no commit here`"
        ) in intro, intro

    def test_step_2_reads_the_diff_with_submodules_shown(self):
        """S1 of #1648. Step 2's diff, the one the inspector audits, carries
        the flag step 5's listing of the gate's record carries.

        Protects: an inspector that audits a pull request's diff and never sees
        that it moves a submodule's pointer, where `diff.ignoreSubmodules` or a
        `.gitmodules` entry's `ignore` reads `all`."""
        step = " ".join(between(INSPECTOR, "2. **Read, yourself", "3. **").split())
        # The `git` command the inspector types to read the diff it audits.
        assert "`git diff --ignore-submodules=none <base>...HEAD`" in step, step

    def test_the_inspector_reads_no_body_and_withholds_on_none(self):
        """S19 of #1888, the owner's decision that no inspection is withheld
        on the pull request body (#1888). The description, *Job* and *Order
        of work* name no body file, no `agentic pr-body` and no `--check`,
        step 2 lists neither `pr.md` nor `pr.<lang>.md` among what the
        inspector reads, and it says that no `withheld` reason is located in
        the pull request body or in its first part. The rule on the closing
        records still names the two files, as files that may follow the
        verdict. The inspector's run on the real path is the orchestrator's,
        and this case holds the text. Seen red against the definition as
        #1888's phase 2 left it, which ran `agentic pr-body <item> --body
        <file> --base <base> --check` at step 2."""
        text = INSPECTOR.read_text(encoding="utf-8")
        reading = text[: text.index("**The inspection covers HEAD")]
        flat = " ".join(reading.split())
        for gone in (
            "agentic pr-body",
            "--check",
            "body file",
            "file holding the pull request body",
            "pr_body.py#HEADING",
            "orchestrator's part of the pull request body",
        ):
            assert gone not in flat, f"the inspector's definition still holds {gone!r}"
        step_2 = " ".join(between(INSPECTOR, "2. **", "3. **").split())
        reads, said = step_2.split("The orchestrator's `pr.md`")
        for name in ("`pr.md`", "`pr.<lang>.md`"):
            assert name not in reads, f"step 2 lists {name} among what it reads"
        assert "`pr.<lang>.md` are written after your verdict" in said, said
        assert "are no record you read" in said, said
        assert (
            "no `withheld` reason is located in the pull request body or in its "
            "first part"
        ) in step_2, step_2

    def test_step_4_withholds_where_a_declared_crafter_left_no_phase_record(self):
        """#1376, *Scope* item 6. The implementer mark and notice went with
        the hooks the plugin directory will not register, and the inspector's
        reading of the parties holds the fact they reminded a session of:
        where `routing.md` declares `crafter`, each closed phase of
        `frame/plan.md` has its phase record, and a declared party that left
        none is a reason to withhold. The `Planning` row's `framer` is
        `chain_check.py`'s to read against the frame's mark."""
        step_4 = between(INSPECTOR, "4. **", "5. **")
        pinned = [
            # The file, the row and the answer the inspector reads, the row and
            # answer `lib/routing.py#parse` reads.
            "`routing.md`",
            "`Implementation`",
            "`crafter`",
            # The file whose Status cells the inspector reads for closed phases.
            "`frame/plan.md`",
            # The record the crafter leaves, as the inspector resolves its path.
            "`trail/phases/phase-N.md`",
            # The verdict word `lib/fields.py` reads.
            "`withheld`",
        ]
        missing = [phrase for phrase in pinned if phrase not in step_4]
        assert missing == [], missing
        # #2043, A12: the read keeps each Status cell the records arm decides
        # nothing on, a commit in backticks among them, and gives the arm's
        # one shape to the arm.
        assert "in any shape but the one the records arm reads as a commit" in step_4
        assert "or a commit in backticks" in step_4
        assert "A cell of that one shape is the records arm's." in step_4

    def test_step_4_withholds_where_a_declared_crafter_has_no_frame(self):
        """#1864, *Scope* item 6, S2. Where `routing.md`'s `Implementation` row
        reads `crafter` and the work item holds no frame, step 4 gives a
        `withheld` reason naming the row and the file the frame misses, and
        cites the row of `skills/implement/agentic-route.md` *Under agentic*
        that says the combination does not stand. Shown red against the tree
        before the change, where step 4 read nothing where no plan stood."""
        step_4 = " ".join(between(INSPECTOR, "4. **", "5. **").split())
        opening = (
            "Where `routing.md`'s `Implementation` row reads `crafter` and the "
            "work item holds no frame,"
        )
        head = step_4.index(opening)
        paragraph = step_4[head : head + 600]
        for phrase in (
            "`withheld` reason naming the `Implementation` row and the file the "
            "frame misses",
            "`frame/design.md` stands and `frame/plan.md` stands with a "
            "`## Phases` table holding at least one phase row",
            "`skills/implement/agentic-route.md` *Under agentic*",
        ):
            assert phrase in paragraph, f"{phrase!r} is not in: {paragraph}"

    def test_step_4_reads_a_records_only_fix_over_its_diff(self):
        """#1615, *Scope* item 2. A `fixed` finding of the last record whose
        own `location:` names a place in the work item's records, and whose
        commit touched them alone, has the inspector as its only reader by the
        core's row *No fix that no round reads* (#1632), so step 4 reads the
        records' diff since the last record's target and the other
        statements of each fact it changed, and withholds where HEAD
        contradicts a sentence. Which sentences that reads, and how a dated
        frame section reads, are the proofer's to read."""
        step_4 = between(INSPECTOR, "4. **", "5. **")
        pinned = [
            # The command the inspector runs to list what the pass wrote.
            "`git -C <root> diff <the last record's target>..HEAD -- "
            "agentory/threads/<item>/`",
            # The command the inspector runs to list a changed fact's other
            # statements.
            "`git -C <root> grep -n -F '<the fact's words>' -- agentory/threads/<item>/`",
            # The verdict word `lib/fields.py` reads, beside what it names.
            "a sentence HEAD contradicts, are each a disagreement like any "
            "other, and a `withheld` reason naming its coordinate",
        ]
        missing = [phrase for phrase in pinned if phrase not in step_4]
        assert missing == [], missing

    def test_step_4_reads_the_path_outside_the_records_a_records_only_fix_left(
        self,
    ):
        """#1632, *Scope* items 3 and 5. The core's row gives the inspector a
        records-only fix of a finding that names a record beside a path
        outside the records, so step 4 names the row in place of restating
        its condition, opens that path, and withholds where the finding
        asked for a change there that the fix did not make."""
        step_4 = between(INSPECTOR, "4. **", "5. **")
        pinned = [
            # The row that gives the fix to the inspector, in the words of
            # `THE_CORES_ROW` in `tests/text/test_the_rules_have_one_owner.py`.
            "the row *No fix that no round reads* of `skills/core/SKILL.md` "
            "*Judgment is not licence to skip a party* gives its fix to you",
            # The read of the path the fix left as the last round read it.
            "Where the finding's `location:` names a path outside "
            "`agentory/threads/<item>/`, the fix left that path as the last round "
            "read it: open it at HEAD and read whether the finding asked for a "
            "change there.",
            # The verdict word `lib/fields.py` reads, beside what it names.
            "A change the finding asked for outside the records and did not "
            "get is a disagreement like any other, and a `withheld` reason "
            "naming the path.",
        ]
        missing = [phrase for phrase in pinned if phrase not in step_4]
        assert missing == [], missing

    def test_the_orchestration_reads_whether_a_round_follows_off_the_check(self):
        """#1615, *Scope* item 4. Whether the core's row gives a fix pass to
        the inspector is what the chain check's `--worktree` read prints, so
        the orchestrator runs it once the round record is committed and
        spawns a round only where its output names the record with the
        words a verifying round is owed. The words come from the module, so
        a change to the check's line turns this red. When the orchestrator
        stops instead is the proofer's to read."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "orchestration.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index("**Whether a round follows a fix pass is read off")
        paragraph = text[
            start : text.index("**The orchestrator ends the rounds", start)
        ]
        # The command the orchestrator runs, as the proofer runs it at its
        # hand-back.
        assert (
            "`python3 skills/code-review/scripts/chain_check.py --baseline <base> "
            "--root <the branch worktree> --worktree`"
        ) in paragraph, paragraph
        # The words the check prints at a finding no round read, which the
        # orchestrator matches in that output, and the constant that holds
        # them.
        assert f'"{chain.VERIFYING_ROUND}"' in paragraph, paragraph
        assert "`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`" in (
            paragraph
        ), paragraph

    def test_step_4_confirms_each_close_of_a_small_pass_or_withholds(self):
        """#1725, A18 and H9 of its work item's design: where the commits
        after the last round record are small by count, the inspector reads
        each `fixed` close the check names in the words of
        `CONFIRMATION_OWED`, and each one of the last record that an earlier
        verdict block confirmed, as a verifying round reads one, re-runs the
        cases it names against the code before the fix, and reads the two
        judged clauses of the test of a small change against the fix's
        diff, each a row of `## Claims re-run`. A close that holds with
        both clauses is named on a `confirms:` line; one that does not
        holds no line and gives a `withheld` reason naming the finding, and
        a failed clause says a verifying round reads the pass. A commit
        after the record that no finding names is read as a fix no round
        read. Shown red with the paragraph and step 5's line removed. How
        the inspector reads a close is the proofer's to read."""
        step_4 = between(INSPECTOR, "4. **", "5. **")
        step_5 = between(INSPECTOR, "5. **", "6. **")
        pinned = [
            # The check's run whose lines name each finding owed, and the
            # constant that holds their words.
            "`python3 skills/code-review/scripts/chain_check.py --baseline "
            "<base> --root <root> --inspecting`",
            "`skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED`",
            # The findings an earlier block confirmed, which the check's run
            # under `--inspecting` does not name, and only those of the last
            # record, since a line naming another is refused.
            "each finding of the last record that a `confirms:` line of the "
            "newest verdict block already in `inspection.md` names",
            # How a close is read, and the class the fix owes.
            "`skills/code-review/SKILL.md` *Earlier rounds*",
            "`skills/implement/fix-pass.md` *A fix covers the class, not the "
            "coordinate*",
            # The cases re-run, and the two judged clauses.
            "against the code before the fix",
            "the two judged clauses of `skills/implement/orchestration.md` "
            "*A small change*",
            "`## Claims re-run`",
            # The line a confirmed close takes, and the verdict one that is not.
            f"`{fields.CONFIRMS} round-<N>#<n>`",
            f"`{fields.WITHHELD}` with a reason naming the finding as `round-<N>#<n>`",
            "a verifying round reads the pass",
            # A commit no finding names.
            "a fix no round read",
        ]
        missing = [phrase for phrase in pinned if phrase not in step_4]
        assert missing == [], missing
        assert f"`{fields.CONFIRMS}` line" in step_5, step_5

    def test_the_orchestration_weighs_the_judged_clauses_before_the_inspection(
        self,
    ):
        """#1725, A19 and D10 of its work item's plan: where the check names a
        finding of the pass's record in the words of `CONFIRMATION_OWED`,
        the orchestrator reads that the commits are small by count, weighs
        the two judged clauses of the test of a small change against the
        pass's diff, and spawns the verifying round where either fails. The
        words come from the module, so a change to the check's line turns
        this red. Shown red with the sentences removed."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "orchestration.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index("**Whether a round follows a fix pass is read off")
        paragraph = text[
            start : text.index("**The orchestrator ends the rounds", start)
        ]
        for fact in (
            f'"{chain.CONFIRMATION_OWED}"',
            "`skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED`",
            "the two judged clauses of `skills/implement/orchestration.md` "
            "*A small change*",
            "where either fails, it spawns the verifying round",
        ):
            assert fact in paragraph, f"the paragraph lost {fact!r}"

    def test_the_inspection_rule_exempts_only_the_closing_records(self):
        """Round 1 of #969, finding 1. `chain_check.py#inspection` lets only
        `trail/gate.md`, `inspection.md`, `pr.md` and each `pr.<lang>.md`
        follow the commit the inspection names (`follows(...,
        only=CLOSING_RECORDS)`); an inspector told that any
        record of the work item may follow keeps an earlier verdict over a
        changelog or phase record it never read, and the check refuses it."""
        text = INSPECTOR.read_text(encoding="utf-8")
        start = text.index("**The inspection covers HEAD")
        rule = " ".join(text[start:].split("\n\n", 1)[0].split())
        # The paths `chain_check.py#CLOSING_RECORDS` and `#CLOSING_PATTERN` let
        # follow the audited commit, which the inspector resolves to tell a
        # commit that owes a new audit; the code spans are the fact.
        assert (
            "The closing records are `trail/gate.md`, `inspection.md`, `pr.md` and "
            "each `pr.<lang>.md` beside it"
        ) in rule, rule
        assert "owes a new audit" in rule, rule
        assert "except a commit that touches only the closing records" in rule, rule

    def test_a_run_after_a_verdict_reads_its_reasons_and_the_diff_since(self):
        """#1925, design *Scope* item 4, H2 and row A7. Where `inspection.md`
        holds a verdict block when the inspector starts, the run reads that
        block's reasons, the gate's record and what changed since the
        block's `target:`, re-runs the claims whose coordinates the branch's
        own commits touched, and opens no other record, in place of #969's
        reading of the parties again, which `## Removes` takes out. Step 2
        sends such a run to the rule, and `cleared` names the reading as the
        audit that earns it. Seen red against the definition before #1925.
        What the run lists since the block is
        `test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit`'s.
        Whether a claim's coordinate is one the commits touched is the
        inspector's to judge and the proofer's to read."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        for fact in (
            # The condition the inspector reads in `inspection.md`.
            "Where `inspection.md` holds a verdict block when you start",
            # The reasons of the newest block, read against HEAD.
            "each reason of the newest verdict block",
            # The gate's record, by the lead each citation finds it by
            # (design H4).
            "the step whose lead is **Read the gate's record.**",
            # Where the listing's commit comes from.
            "`<target>` being the commit the newest block's `target:` line names",
            # A commit outside the records is read as a fix no round read.
            "as step 4 reads a close or a fix no round read",
            # The claims re-run, and no other record opened.
            "re-run the claims whose coordinates those commits touched",
            "opens no other record",
        ):
            assert fact in rule, f"the rule no longer says {fact!r}"
        assert "reads the parties again" not in rule, rule
        step_2 = between(INSPECTOR, "2. **Read, yourself.**", "3. **")
        assert (
            "*The inspection covers HEAD, and a re-run audits what came after* "
            "gives in place of this step and steps 3 and 4"
        ) in step_2, step_2
        earned = text[text.index("**`cleared` is earned by the audit") :]
        earned = earned[: earned.index("**The inspection covers HEAD")]
        assert "on a run after an earlier verdict, after the reading" in earned, earned

    def test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records(
        self,
    ):
        """#1925, design H2 and row A8. A repair that adds or rewrites a
        sentence of a record step 4 lists is read against HEAD by the run
        after the verdict, so a sentence its reader would act on wrongly
        withholds there. The sentences come from the second command of the
        rule's block, the diff narrowed to the work item's directory, which
        stands after the listing of the branch's own commits. Seen red
        against the definition before #1925, and, after round 2's finding 1,
        against the sentence that read no sentence of the first command.
        Whether HEAD contradicts the sentence is the inspector's to judge."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        assert (
            "Read each sentence that the second command adds or rewrites in a "
            "record step 4 lists against HEAD as step 4 reads one"
        ) in rule, rule
        # The second command is the diff narrowed to the work item.
        listing = rule.index(
            "git -C <root> log --ignore-submodules=none --no-merges --name-only "
            "<target>..HEAD ^<base>"
        )
        narrowed = rule.index(
            "git -C <root> diff --ignore-submodules=none <target>..HEAD -- "
            "agentory/threads/<item>/"
        )
        assert listing < narrowed, "the narrowed diff is no longer the second command"

    def test_the_title_prefix_row_is_read_as_a_record_that_leaves(self):
        """#1925, design H1, round 1's finding 2. The row of *Judgments of
        the run* that grounds the pull request title's prefix is written
        after the last round, so no round reads it, and `agentic pr-body`
        quotes it in the body. Step 4 lists it among the outgoing records,
        naming the body and not the command, which the definition names
        nowhere (`test_the_inspector_reads_no_body_and_withholds_on_none`).
        `skills/commit-pr-convention/SKILL.md` says step 4 is where the
        inspector reads it. Seen red against the texts as phase 3 left them,
        where step 4's list left the row out and the convention cited step
        2."""
        step = between(INSPECTOR, STEP_4, "5. **")
        assert "which the pull request body quotes and no round reads" in step, step
        convention = " ".join(
            (ROOT / "skills" / "commit-pr-convention" / "SKILL.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = convention.index("**The orchestrator states the grounds for a pull")
        paragraph = convention[start : convention.index("**An issue's title", start)]
        assert "`agents/inspector.md` step 4 reads that row" in paragraph, paragraph
        assert "step 2 reads that row" not in paragraph, paragraph

    def test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit(
        self,
    ):
        """#1925, design H2 and row A7, round 1's finding 1. A run after a
        verdict lists the branch's own commits since the newest block's
        `target:`, with the base's left out and no merge listed, reads the
        records through a diff narrowed to the work item's directory, and
        reads a merge of the base by its resolution alone, so no commit the
        base brings is read as a fix no round read. Seen red against the
        rule as phase 2 left it, which read `<target>..HEAD` whole."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        for fact in (
            # The listing of the branch's own commits, with the flag step 5's
            # listing carries, the merges left out and the base excluded.
            "git -C <root> log --ignore-submodules=none --no-merges "
            "--name-only <target>..HEAD ^<base>",
            # The records, read through a diff narrowed to the work item.
            "git -C <root> diff --ignore-submodules=none <target>..HEAD -- "
            "agentory/threads/<item>/",
            # A merge of the base, by its resolution and none of its commits.
            "Read the resolution of each merge of the base as this rule reads "
            "it above, and none of the base's commits the merge brings",
        ):
            assert fact in rule, f"the rule no longer says {fact!r}"
        assert "<target>..HEAD` whole" not in rule, rule

    def test_a_run_after_a_verdict_names_its_confirms_and_audits_after_none(
        self,
    ):
        """#1925, design H2, a gap of the frame the build filled. The check
        reads the newest verdict block alone, so a run after a verdict names
        again each close the earlier block confirmed. Where only the closing
        records follow that block, a reason stands unless the gate's record
        or an answer settles it. A block written before any audit, or naming
        a commit HEAD does not descend from, stands on no audit, and the run
        after it audits whole. Step 4, which reads a confirmed close again on
        a first run, sends such a run to the rule. Seen red against the
        definition before #1925. Which block stands on an audit is the
        inspector's to read."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        for fact in (
            "is named again on a line of the block you append",
            "Where only the closing records follow `<target>`",
            "unless the gate's record or an answer below the block settles it",
            "stands on no audit, and the run after it audits as a first run does",
        ):
            assert fact in rule, f"the rule no longer says {fact!r}"
        step_4 = between(INSPECTOR, STEP_4, "5. **")
        assert (
            "or to name again where the rule *The inspection covers HEAD, and a "
            "re-run audits what came after* has you read the commits since that "
            "block"
        ) in step_4, step_4

    def test_a_run_after_a_round_read_repair_audits_as_a_first_run_does(self):
        """#1954, design *Scope* item 2, H1 and rows A1, A2 and A4. Where a
        commit the rule's first command lists touches a path under
        `trail/rounds/`, a round record was written or changed after the newest
        block, and the run audits as a first run does: steps 2 to 4 whole,
        step 4's check among them, and no commit the round read
        judged as a fix no round read. The same where that command exits
        non-zero, and where the records root stands under the common git
        directory, as in local mode, since the listing shows no round record
        there (round-1#1). The sentence that opens the rule's list names the
        exception. Seen red against the definition at `5f6a980a7`. Whether a
        commit touched a round record is the inspector's to read in the
        listing."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        for fact in (
            # The condition, read in the listing the rule already runs.
            "a commit the first command lists touches a path under "
            "`agentory/threads/<item>/trail/rounds/`",
            # What it means, and what the run then does.
            "a round record was written or changed after the block",
            "It runs steps 2 to 4 whole, the check step 4 runs among them",
            # The failure case of the listing.
            "The same holds where that command exits non-zero",
            # A root no commit holds, where the listing shows no round record.
            "The same holds where the records root stands under the common git "
            "directory, as in local mode",
            # The consequence for the closes and the commits the round read.
            "judges no commit that round read as a fix no round read",
            "none for a finding of an earlier record",
            # The opening sentence names the exception.
            "opens no other record, except where the closing paragraph below "
            "has the run audit as a first run does",
        ):
            assert fact in rule, f"the rule no longer says {fact!r}"

    def test_a_repair_small_by_count_goes_to_the_inspector_with_no_round(self):
        """#1925, design *Scope* item 3 and row A6. The paragraph that takes a
        `withheld` verdict names the three readers the core's row gives a
        repair: the inspector for a repair to the records alone and for one
        whose commits after the last round record are small by count, and a
        verifying round for any other, read off the preflight's line in the
        words of `VERIFYING_ROUND`. Seen red against the text before #1925,
        which named no repair small by count. Whether a
        repair holds the judged clauses is the inspector's to judge."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index(
            "**Commit `inspection.md`; a verdict other than `cleared` opens no pull"
        )
        paragraph = text[start : text.index("`undecided` is a question", start)]
        for fact in (
            # The row that gives each repair its reader.
            "the row *No fix that no round reads* of `skills/core/SKILL.md` "
            "*Judgment is not licence to skip a party* gives the repair one of "
            "three readers",
            # The case the paragraph left out, and the test it is read by.
            "small by count by `skills/implement/orchestration.md` *A small change*",
            "the inspector's next run, which reads it in place of a round",
            # The command whose line tells the two apart, and the constant
            # that holds its words.
            "`agentic gate --preflight --base <base>`",
            "`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`",
            # The round the other case owes.
            "it is a fix nobody reviewed",
        ):
            assert fact in paragraph, f"the paragraph no longer says {fact!r}"

    def test_the_tail_reads_the_open_rows_before_the_preflight(self):
        """#1925, design *Scope* item 6 and row A13. Before the preflight the
        orchestrator runs `agentic unverified` over the work item, takes and
        closes each row it prints whose run is its own, and leaves every
        other row as it stands: the command decides nothing, and whether an
        open row may stand stays the inspector's at step 4. Seen red
        against the text before #1925. Which row's run is the
        orchestrator's is its judgment, and the proofer's to read."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index("**`trail/gate.md` and `inspection.md` are read at the")
        paragraph = text[start : text.index("**`agentic pr-body <item> --records`")]
        for fact in (
            # The command, over the work item's directory.
            "`agentic unverified <item>`",
            # Where the orchestrator's own runs are taken and closed.
            "`skills/implement/orchestration.md` *Orchestrator: the order inside "
            "a ticket*",
            # What the command does not decide, and whose judgment that is.
            "The command decides nothing",
            "step 4 of `agents/inspector.md`",
        ):
            assert fact in paragraph, f"the paragraph no longer says {fact!r}"
        assert paragraph.index("`agentic unverified <item>`") < paragraph.index(
            "**Run `agentic pr-body <item> --records` on the working tree"
        ), "the open rows are read after the preflight"

    def test_the_gate_and_the_inspector_start_together(self):
        """#1925, design *Scope* item 5, H3 and row A9. Once the preflight
        exits 0 and `agentic pr-body <item> --records` accepts the records,
        the orchestrator starts the broad run in the background and spawns
        the inspector at the same commit, naming the path the gate writes
        its record to, and commits the gate's record and `inspection.md`
        once each is written. The order gate, commit, then spawn, which
        `## Removes` takes out, is gone. Seen red against the text before
        #1925. #1983: the command that starts the gate writes its PID and its
        exit code to two files under the work item's scratch directory,
        removing an earlier run's exit file first, and the spawn goes out
        once the PID file stands and names the PID it holds, as a number and
        no path."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        start = text.index(
            "**Run `agentic pr-body <item> --records` on the working tree"
        )
        paragraph = text[
            start : text.index("**`agentic pr-body <item> --records` runs")
        ]
        for fact in (
            # #1938: the records check on the working tree, the one commit,
            # then the preflight, and then the start of both.
            "**Run `agentic pr-body <item> --records` on the working tree and "
            "repair each record it refuses, commit every record written since "
            "the last point in one commit, run `agentic gate --preflight "
            "--base <base>` at that commit, and on its exit 0 start",
            "`agentic gate --base <base> --record <item>` in the background "
            "and spawn `inspector` at the same commit**",
            # What the spawn names beside what it named before.
            "the path of `trail/gate.md` in the branch's working tree, where the "
            "gate writes",
            # What runs beside the gate, and what does not.
            "No other run of the suite and no build runs beside the gate, and the "
            "inspector does",
            # The two commits, in either order.
            "**Commit `trail/gate.md` once the gate has written it, and "
            "`inspection.md` once the inspector has**, in one commit.",
            # #1983, H1 and S6, S8: the files, under the work item's own
            # scratch directory, and the earlier run's exit file removed
            # before the run.
            "Send its output to `<scratchpad>/<work-item-id>/gate.log`",
            "removes a `gate.exit` an earlier run of the work item left there",
            "writes to `gate.pid` beside the log the PID of a process that stays "
            "alive until the exit code is written",
            "writes the gate's exit code, a decimal number alone, to `gate.exit`",
            "rm -f <dir>/gate.exit;",
            # #1983, H2 and S7: the spawn once the PID file stands, with the
            # PID as a number and no path.
            "Spawn the inspector once `gate.pid` stands, and name in its prompt "
            "the PID the file holds, as a number, and no path of `gate.pid`, "
            "`gate.exit` or `gate.log`.",
            "read the whole log and the exit code from `gate.exit` directly",
            # #1983, S5: a spawn no gate runs beside names no PID.
            "A spawn that no gate runs beside, as after a merge of the base, after "
            "an `Answered` line or after a run that ended, names no PID, and the "
            "inspector reads the record at once.",
            "waits for the gate's run to end on the PID its prompt names, reads "
            "the gate's record once, before its verdict",
        ):
            assert fact in paragraph, f"the paragraph no longer says {fact!r}"
        assert "for nothing" not in paragraph, paragraph
        assert "as while the gate still runs" not in paragraph, paragraph
        for gone in ("with nothing else running", "On exit 0 commit `trail/gate.md`"):
            assert gone not in text, f"the file still says {gone!r}"
        records = text.index("**`agentic pr-body <item> --records` runs before")
        assert (
            "so a record the body would refuse is repaired inside that commit, "
            "before the inspector reads it" in text[records : records + 400]
        ), text[records : records + 400]

    def test_a_record_with_no_run_yet_is_read_again_after_the_gate(self):
        """#1925, design H3 and H4, rows A10 to A12. A verdict of
        `no broad run at HEAD` stands on the audit whose rows it carries, so
        the rule on a run after a verdict names *Job* alone as writing a
        block before any audit, and `cleared` names the gate's record read
        against the audited commit. Where the gate passed after the
        inspector returned, the orchestrator spawns it again, which reads
        the gate's record and the earlier reasons; where the gate failed,
        the repair takes the three readers of a `withheld` verdict. Seen red
        against the texts before #1925. Whether an earlier release's block
        shows an audit is the inspector's to read."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        assert "as *Job* writes one" in rule, rule
        assert "as step 1 and *Job* write one" not in rule, rule
        # A11: the reason stands on the audit, and the gate's reading
        # settles it.
        assert (
            "A `no broad run at HEAD` reason stands on the audit whose rows the "
            "file holds, and the gate's record settles it where the step whose "
            "lead is **Read the gate's record.** goes on"
        ) in rule, rule
        assert "an inspector of an earlier release wrote one before its audit" in (
            rule
        ), rule
        earned = text[text.index("**`cleared` is earned by the audit") :]
        earned = earned[: earned.index("**The inspection covers HEAD")]
        assert (
            "the gate's record was read against the audited commit, by the step "
            "whose lead is **Read the gate's record.**"
        ) in earned, earned
        assert "was read at HEAD" not in earned, earned
        gate = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        for fact in (
            # A11: the gate ended after the inspector.
            "Where the verdict is `withheld reason: no broad run at HEAD` and the "
            "gate has since recorded a run at the audited commit, passed or failed "
            "only in files that fail at the base, spawn the inspector "
            "again at HEAD",
            # A12: the gate failed, and the repair's readers.
            "**On the broad run's exit 1 spawn nothing more.**",
            "takes one of the three readers the paragraph opening **Commit "
            "`inspection.md`; a verdict other than `cleared` opens no pull "
            "request.** gives it",
        ):
            assert fact in gate, f"the steps no longer say {fact!r}"

    def test_a_failed_gate_reaches_the_orchestrator_and_no_verdict(self):
        """#2041, design H2, A1, A3 and A6. Where the gate beside the inspector
        records no run, its exit code has told the orchestrator: it stops the
        spawn, expects no verdict block and commits none, at exit 1, at any
        other number than 0 and where the process is gone with no exit file;
        a session that resumes takes the order from the preflight; and where
        the gate exited 0 and the inspector still handed back, the
        orchestrator spawns it again naming no PID. The policy document
        states that the inspector writes no verdict there.

        Protects: a `withheld` verdict that restates the gate's exit code,
        and its second inspection."""
        gate = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        failed = gate[gate.index("**On the broad run's exit 1 spawn nothing more") :]
        failed = failed[: failed.index("Where a failing file reads `new?`")]
        for fact in (
            # A1: the stop, and no verdict block.
            "Stop the inspector beside it",
            "Where the inspector's spawn still runs, stop it before any repair, "
            "expect no verdict block for that run and commit none",
            "writes nothing to `inspection.md` and hands back",
            # A3: any exit but 0, and a run that left no exit file.
            "where `gate.exit` holds any number other than `0`, or where the "
            "gate's process is gone and no `gate.exit` stands",
            "takes the order again from the preflight",
        ):
            assert fact in failed, f"the failed run's paragraph no longer says {fact!r}"
        assert "commit its `inspection.md` once it returns" not in gate, gate
        # Round 1, finding 1: the inspector after the repair reads
        # `inspection.md` by its step 2, and takes the re-run rule where a
        # block stands, as an earlier release's beside the failed run.
        assert (
            "where it holds one, as an earlier inspection of the work item or an "
            "inspector of an earlier release beside the failed run left it, it "
            "reads that block and the commits since, the repair's among them, as "
            "`agents/inspector.md` *The inspection covers HEAD, and a re-run "
            "audits what came after* states"
        ) in gate, gate
        # A6: exit 0 and a hand-back with no verdict.
        assert (
            "Where `gate.exit` holds `0` and the inspector beside the run handed "
            "back with no verdict"
        ) in gate, gate
        assert "spawn it again at the audited commit naming no PID" in gate, gate
        document = " ".join(DOCUMENT.read_text(encoding="utf-8").split())
        assert (
            "Where that run ends with no run recorded at the audited commit, the "
            "inspector writes no verdict"
        ) in document, document

    def test_the_core_row_and_each_citation_name_the_gate_reading_by_its_lead(
        self,
    ):
        """#1925, design H4 and *Scope* item 5. The merge rule of
        `skills/code-review/orchestration.md` and the README in both
        editions name the inspector's reading of the gate's record by its
        lead, so none cites a step number that the move made false. The
        `Held by` cell of the core's row *No inspection without the broad
        run* names step 5, the step that lead opens: the lead does not fit
        under the cap `lib/core.py#CAP` puts on the core's hook output,
        which `tests/lib/test_core.py` holds. Seen red against the texts
        before #1925, which cited step 1."""
        core = (ROOT / "skills" / "core" / "SKILL.md").read_text(encoding="utf-8")
        row = next(
            line
            for line in core.splitlines()
            if line.startswith("| No inspection without the broad run |")
        )
        held_by = row.strip().strip("|").split(" | ")[2]
        assert held_by.startswith(
            "`agents/inspector.md` step 5 and the same check's broad gate arm"
        ), held_by
        lead = "**Read the gate's record.**"
        steps = section(INSPECTOR.read_text(encoding="utf-8"), "## Order of work")
        assert re.search(r"^5\. \*\*Read the gate's record\.\*\*", steps, re.M), (
            "the step the core's row names no longer opens with the reading"
        )
        for parts in (
            ("skills", "code-review", "orchestration.md"),
            ("README.md",),
            ("README.ko.md",),
        ):
            cited = " ".join(ROOT.joinpath(*parts).read_text(encoding="utf-8").split())
            assert lead in cited, parts
            for gone in ("`agents/inspector.md` step 1", "검수자의 1단계"):
                assert gone not in cited, (parts, gone)

    def test_the_texts_on_the_gate_say_the_inspector_runs_beside_it(self):
        """#1925, design *Scope* item 5 and `## Removes`, the row on the gate
        running with nothing else running. The orchestrator's half of the
        verify skill, the `Broad gate` key's page and the gate's docstring
        say that no other run of the suite and no build runs beside the
        gate, and that the inspector does. Seen red against the texts before
        #1925. Why the inspector's runs are allowed there is the frame's
        (G5), and the proofer's to read."""
        for parts in (
            ("skills", "verify", "orchestration.md"),
            ("templates", "setup", "config.md"),
            ("skills", "verify", "scripts", "broad_gate.py"),
        ):
            text = " ".join(ROOT.joinpath(*parts).read_text(encoding="utf-8").split())
            assert "nothing else running" not in text, parts
            assert "no other run of the suite and no build" in text, parts
            assert (
                "the inspector" in text[text.index("no other run of the suite") :][:200]
            ), parts

    def test_the_orchestration_quotes_the_gates_outputs_line(self):
        """Moved by #969 from the inspector with the run. The outputs directory
        is a line a reader learns from nowhere else, and the orchestrator who
        runs the gate is the one who quotes it. The other lines it quotes, and
        that the inspector carries none, are the proofer's to read. Since #1579
        the run's steps stand in `skills/code-review/gate-to-pull-request.md`."""
        text = " ".join(
            (ROOT / "skills" / "code-review" / "gate-to-pull-request.md")
            .read_text(encoding="utf-8")
            .split()
        )
        # The line `broad_gate.py` prints to stderr when it keeps its
        # outputs, which the orchestrator matches in the gate's output and
        # quotes.
        assert "`outputs kept under agentic-gate-<random>/`" in text

    # --- #2043: the reads only the inspector caught, and the records arm -----

    def test_step_3_reruns_a_mutation_claim_and_withholds_where_its_cases_hold_nothing(
        self,
    ):
        """#2043, A1. A mutation claim is re-run in the inspector's own clone:
        the unit broken as the claim names, its cases run, the unit restored;
        where every case passes under the break, the claim does not hold."""
        step_3 = between(INSPECTOR, "3. **", "4. **")
        for phrase in [
            "Re-run a mutation claim in a clone of your own under your scratch directory",
            "break the unit as the claim names the break, run the cases the claim names, and restore the unit",
            "Where every case it names passes under the break, the claim does not hold, "
            "and it is a `withheld` reason naming the claim, the break and the cases",
            "The tree under audit is not changed.",
        ]:
            assert phrase in step_3, phrase

    def test_step_3_reads_a_case_it_runs_that_acts_before_its_state(self):
        """#2043, A4. A case the diff adds or changes that the inspector runs
        for a claim of its sample, and that drives a window or a process it
        does not own, is read by `skills/code-review/when-a-case-acts.md`;
        a case the diff did not touch, or one not run, is not."""
        step_3 = between(INSPECTOR, "3. **", "4. **")
        for phrase in [
            "Where a case the diff adds or changes, which you run for a claim of this sample, "
            "drives a window or a process it does not own, open "
            "`skills/code-review/when-a-case-acts.md`",
            "A case found acting before its state is a `withheld` reason naming the case, "
            "the line of its act or read, and the claim that does not hold for it.",
            "A case the diff neither adds nor changes, and a case you do not run, is not read this way.",
        ]:
            assert phrase in step_3, phrase

    def test_step_3_reads_the_listing_of_each_clone_it_runs_a_case_in(self):
        """#2043, A6. `git status --porcelain` before the first run and after
        the last, in the inspector's own clone; a path a case the diff adds or
        changes wrote is a reason, any other path a note, an ignored path
        neither."""
        step_3 = between(INSPECTOR, "3. **", "4. **")
        for phrase in [
            "`git -C <clone> status --porcelain` before the first run",
            "A path the second listing gained, written by a case the diff adds or changes, "
            "is a `withheld` reason naming the case and the path.",
            "gives no reason. A path git ignores is not listed and not read.",
        ]:
            assert phrase in step_3, phrase

    def test_step_3_reads_a_removal_as_no_sentence_still_stating_it(self):
        """#2043, A7. "Nothing of it stands" has one reading: the unit is gone
        and no sentence outside the work items' records still states the rule
        or behaviour removed."""
        step_3 = between(INSPECTOR, "3. **", "4. **")
        for phrase in [
            "confirm nothing of it stands in the tree: the unit, sentence or case the row names is gone",
            "no sentence of a file the tree holds outside `agentory/threads/` still states "
            "the rule or the behaviour the row removes",
            "a sentence that still states it is a `withheld` reason naming its coordinate and the row",
        ]:
            assert phrase in step_3, phrase

    def test_step_3_counts_no_acts(self):
        """#2043, *Scope* item 1: the sentence that counted step 3's acts no
        longer counts them, since the step now holds more reads."""
        step_3 = between(INSPECTOR, "3. **", "4. **")
        assert "three acts" not in step_3

    def test_a_re_run_runs_the_records_arm_as_step_4_does(self):
        """#2043, H1 and A9: a run after an earlier verdict block runs the
        records arm as step 4 does, since a repair of the records alone
        reaches that run with no preflight before it."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        assert "the records arm, run once at HEAD as step 4 runs it" in rule

    def test_step_4_reads_a_rule_change_against_the_code(self):
        """#2043, A8. The `to` of an `add` or `change` is read against what the
        code at HEAD does; whether it stands in its document is the arm's."""
        step_4 = between(INSPECTOR, STEP_4, "5. **")
        for phrase in [
            "An `add` or a `change` operation of `## Rule changes` is read for whether its "
            "`to` says what the code at HEAD does",
            "a `to` the code contradicts is a `withheld` reason naming the operation and "
            "the code's coordinate",
            "Whether the `to` stands in its document is the records arm's",
        ]:
            assert phrase in step_4, phrase

    def test_step_4_runs_the_records_arm_and_compares_none_of_its_facts(self):
        """#2043, H1 and A9 to A11. The inspector runs the records arm once,
        takes the facts it reads from its exit code, quotes each line of a
        refusal, and reads the facts itself only where the arm named no line
        for the work item."""
        step_4 = between(INSPECTOR, STEP_4, "5. **")
        for phrase in [
            "Run `python3 skills/verify/scripts/gate_records.py --base <base> --root <root>` once",
            "Where it exits 0 and a line names the work item's directory as read, "
            "compare none of those facts by reading.",
            "Where it exits with another code, each line it prints, except a line "
            "that names a work item's directory as read, is a `withheld` reason, "
            "quoted as printed",
            "Where it exits 0 and no line names the work item's directory, it read nothing "
            "of this work item: read those facts yourself against the tree",
            "give no reason for its silence",
        ]:
            assert phrase in step_4, phrase
        arm = (ROOT / "skills" / "verify" / "scripts" / "gate_records.py").read_text(
            encoding="utf-8"
        )
        # The line the definition reads for "names the work item's directory as
        # read" is the arm's own spelling of a passing work item.
        assert 'READ = "{item}: read, and nothing refused"' in arm


# --- the preflight that runs before each spawn of the inspector -------------------

GATE_TO_PR = ROOT / "skills" / "code-review" / "gate-to-pull-request.md"
MERGE_OF_THE_BASE = ROOT / "skills" / "code-review" / "merge-of-the-base.md"
# The lead of the one paragraph that states the preflight before each spawn
# (#2066, H3), and the words each other paragraph cites it by.
PREFLIGHT_LEAD = (
    "**Every spawn of the inspector follows the preflight at the commit it audits.**"
)
PREFLIGHT_CITED = "**Every spawn of the inspector follows the preflight**"
# A paragraph that spawns the inspector: a spawn verb whose object is the
# inspector, or the inspector's spawn.
SPAWNS_THE_INSPECTOR = re.compile(
    r"\bspawns?\s+(?:the\s+)?(?:`inspector`|inspector)\b"
    r"|\bspawn it again\b|\binspector's spawn\b|\binspector spawned\b"
)


def paragraphs(path):
    """The paragraphs of `path`, each with its whitespace collapsed."""
    text = path.read_text(encoding="utf-8")
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]


class TestPreflightBeforeEachSpawn:
    def test_the_paragraph_states_the_rule_once(self):
        """#2066, H3 and S3: one paragraph of `gate-to-pull-request.md` has
        the preflight, exit 0, at the commit each spawn audits, the spawn
        after a repair of the records alone among them, and states that no
        inspector is spawned where it exits other than 0 (S9)."""
        found = [p for p in paragraphs(GATE_TO_PR) if p.startswith(PREFLIGHT_LEAD)]
        assert len(found) == 1, found
        rule = found[0]
        for phrase in (
            "follows an exit 0 of `agentic gate --preflight --base <base>` run at the "
            "commit the spawn audits",
            "the spawn after a repair of the records alone among them",
            "Where the preflight already exited 0 at that commit",
            "it is not run again",
            "Where it exits other than 0, spawn no inspector",
            "the spawn is at the commit that passes it",
        ):
            assert phrase in rule, f"the paragraph no longer says {phrase!r}"

    def test_each_paragraph_that_spawns_the_inspector_cites_it(self):
        """#2066, *Scope* item 9 and S3: every paragraph of the two files
        whose text spawns the inspector, except the rule's own, cites the
        rule by its lead, so a spawn added without the preflight names the
        rule it follows. The paragraphs are listed by what spawns the
        inspector, not by the ones this work read."""
        found = []
        for path in (GATE_TO_PR, MERGE_OF_THE_BASE):
            for paragraph in paragraphs(path):
                if paragraph.startswith(PREFLIGHT_LEAD):
                    continue
                if SPAWNS_THE_INSPECTOR.search(paragraph):
                    found.append(
                        (path.name, paragraph[:60], PREFLIGHT_CITED in paragraph)
                    )
        assert len(found) >= 4, found
        assert all(cited for _name, _head, cited in found), found
        assert {name for name, _head, _cited in found} == {
            GATE_TO_PR.name,
            MERGE_OF_THE_BASE.name,
        }, found

    def test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn(self):
        """#2066, H3: the paragraph that takes a `withheld` verdict has the
        records-only repair, and an `Answered` line, run the preflight at the
        new commit before the spawn, where it had spawned with no preflight
        (#1938)."""
        text = " ".join(GATE_TO_PR.read_text(encoding="utf-8").split())
        start = text.index("**Commit `inspection.md`; a verdict other than `cleared`")
        paragraph = text[start : text.index("**The preflight is the orchestrator's")]
        for phrase in (
            "commit what it changed in the records in one commit, run "
            "`agentic gate --preflight --base <base>` at that commit, and on its exit 0 "
            "spawn the inspector again at the new HEAD",
            "commit, run the preflight at that commit, and spawn the inspector again on "
            "its exit 0",
        ):
            assert phrase in paragraph, f"the paragraph no longer says {phrase!r}"
        assert "records in one commit, and spawn the inspector again" not in paragraph


class TestPreflightReadsACrafterRoute:
    def test_the_texts_that_list_the_arm_s_reads_name_the_frame(self):
        """#2066, H4, operations 1 and 7: the paragraphs and the row that
        list what the records arm refuses name a crafter route with no frame,
        beside its phase read."""
        arm = " ".join(
            (ROOT / "docs" / "running" / "the-broad-gate.md")
            .read_text(encoding="utf-8")
            .split()
        )
        assert (
            "and, under an `Implementation` row reading `crafter`, a work item that "
            "holds no frame: no `frame/design.md`, no `frame/plan.md`, or a plan whose "
            "`## Phases` table holds no phase row."
        ) in arm
        script = " ".join(
            (ROOT / "docs" / "running" / "what-a-script-gates.md")
            .read_text(encoding="utf-8")
            .split()
        )
        assert (
            "the `Implementation` row of `routing.md`, with the presence of "
            "`frame/design.md` and `frame/plan.md` under a `crafter` row"
        ) in script
        orchestration = " ".join(GATE_TO_PR.read_text(encoding="utf-8").split())
        assert (
            "under the same route a work item that holds no frame, which is no "
            "`frame/design.md`, no `frame/plan.md`, or a plan whose `## Phases` table "
            "holds no phase row"
        ) in orchestration


# --- the document that states the inspection ------------------------------------


class TestDocument:
    def test_the_inspection_section_points_at_steps_3_and_4(self):
        """T23: `docs/forms/the-inspection.md` *The inspection* points at the
        definition's steps 3 and 4 for the acts. Whether it lists any of them
        is the proofer's to read."""
        inspection = " ".join(
            section(DOCUMENT.read_text(encoding="utf-8"), "## The inspection").split()
        )
        # The citation of `agents/inspector.md`'s steps 3 and 4, which a reader
        # resolves to the inspector's acts.
        assert "`agents/inspector.md` step 3" in inspection
        assert "step 4" in inspection
