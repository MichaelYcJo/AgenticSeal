"""A run's records reach the branch at the points where a committed tree is
read, in one commit at each point.

Issue #1938, reopened. On three runs of the plugin the commits of records
alone did not fall, because each of them was produced by a sentence that
ordered a commit at its own step. `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* now holds one paragraph that names
the points, and each sentence that ordered a record's commit at its own step
writes the record and cites that paragraph.

Each case reads the files in the tree and pins a sentence of one. What the
cases cannot pin is an orchestrator acting on the paragraph, which is read at
a run: whether the commits of a real run fall is the later act the plan's
*Phases* row names.
"""

import os

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences of eight files that state one rule.

ORCHESTRATION = os.path.join(ROOT, "skills", "implement", "orchestration.md")
FRAME_READING = os.path.join(ROOT, "skills", "implement", "frame-reading.md")
# The paragraphs on a correction the person gives, cut from the section on
# where a decision or a lesson is written in #2032.
KEPT = os.path.join(ROOT, "skills", "implement", "kept-corrections.md")
KEPT_HEADING = "## Orchestrator: a correction the person gives is kept"
START = os.path.join(ROOT, "skills", "implement", "start-of-a-run.md")
REVIEW = os.path.join(ROOT, "skills", "code-review", "orchestration.md")
# The rounds, cut from `REVIEW` in #2155.
ROUNDS = os.path.join(ROOT, "skills", "code-review", "the-rounds.md")
PREFLIGHT = os.path.join(ROOT, "skills", "code-review", "preflight.md")
BROAD_RUN = os.path.join(ROOT, "skills", "code-review", "broad-run.md")
AFTER = os.path.join(ROOT, "skills", "code-review", "after-the-inspection.md")
SKILL = os.path.join(ROOT, "skills", "implement", "SKILL.md")
FIX_PASS = os.path.join(ROOT, "skills", "implement", "fix-pass.md")
FRAMING = os.path.join(ROOT, "skills", "implement", "framing.md")
FRAMER = os.path.join(ROOT, "agents", "framer.md")
CRAFTER = os.path.join(ROOT, "agents", "crafter.md")

TICKET = "## Orchestrator: the order inside a ticket"
OPENING = (
    "The orchestrator commits its records at the points where a committed tree "
    "is read, in one commit at each point."
)
# How every other place cites the paragraph.
CITATION = "paragraph opening **The orchestrator commits its records at the points**"


def _paragraph(text, opening):
    """The one block of TEXT that begins with OPENING, flattened."""
    blocks = [b for b in text.split("\n\n") if flattened(b).startswith(opening)]
    assert len(blocks) == 1, f"the text holds {len(blocks)} blocks opening {opening!r}"
    return flattened(blocks[0])


def _points():
    """The paragraph that names the points, with the bullets that follow it."""
    ticket = section(read(ORCHESTRATION), TICKET)
    start = ticket.index("**" + OPENING[:30])
    # Since #2032 the paragraph that names the file of a decision made after
    # the frame stands where the decision's own paragraphs stood.
    end = ticket.index("**A decision made after the frame's commit is weighed")
    return flattened(ticket[start:end])


def _holds(text, facts):
    missing = [fact for fact in facts if fact not in text]
    assert not missing, f"the text no longer says {missing}"


def test_the_orchestrator_commits_at_the_points_where_a_committed_tree_is_read():
    """H1 and rows A2, A4, A5, A6, A8, A9 and A11. One paragraph names each
    point, says what waits between two of them, and keeps one work item's
    records in one commit."""
    points = _points()
    assert points.startswith("**" + OPENING + "**"), points[:200]
    _holds(
        points,
        (
            # A record written between two points waits.
            "A record the orchestrator writes between two points waits "
            "uncommitted in the worktree",
            # A2: routing.md in the work item's first commit; the framer
            # commits nothing.
            "The work item's first commit, which other files call the routing "
            "commit. `routing.md` rides in it with the frame the framer handed "
            "back",
            "and the framer commits nothing",
            # A3: the reading's row.
            "the frame's commit comes first and the fold with the row rides in "
            "one commit before the build",
            # A8: a spawn or a resume of a crafter or a proofer, and no
            # framer's spawn.
            "A spawn of a crafter or a proofer, and a resume of one",
            "are committed first, in one commit, since the party reads the commits",
            "A framer's spawn is no point",
            # A4: a record that names a commit follows it, a round record
            # waits for its pass.
            "A record that names a commit follows that commit",
            "A correction that a close block names `fixed` is committed before "
            "that close is appended",
            "waits uncommitted while the pass appends its closes",
            # A5 and A6: the scripts that read HEAD.
            "the commit before `agentic gate --preflight` holds every record "
            "written since the last point",
            "the gate's record with `inspection.md` reach the branch in one "
            "commit before the push",
            "A failing run's lines in `trail/gate.md` are committed alone before "
            "anything else",
            # A9: an interruption and a hand-over.
            "A run that stops between two points leaves its records in the "
            "worktree, and a session that resumes there commits them at its "
            "next point",
            "The end of a run, and a hand-over to another session or machine",
            # A7 and A11.
            "The builder's phase is one commit of records after its runs",
            "each one's records reach the branch in a commit of its own with its "
            "own trailer",
        ),
    )


def test_each_step_that_ordered_a_commit_cites_the_paragraph():
    """Scope item 2. The step that ordered the prefix row's commit, the reading's
    row, the answer's `routing.md`, the round record's commit and the
    gate's commit each write the record and cite the paragraph, so none
    orders a commit of its own."""
    ticket = section(read(ORCHESTRATION), TICKET)
    step = flattened(
        ticket[
            ticket.index("2. The framer writes") : ticket.index(
                "3. The pull request body"
            )
        ]
    )
    _holds(
        step,
        (
            "writes the prefix row of `frame/plan.md` *Judgments of the run*, "
            "for every work item",
            "It then runs `agentic pr-body <item> --records`",
            "repairs each record it refuses",
            "It commits every record written since the last point in one commit, "
            "as the " + CITATION + " below states",
            CITATION,
            "runs `agentic gate --preflight` at that commit",
        ),
    )
    assert "and commits it before `agentic gate --preflight`" not in step
    assert step.index("`agentic pr-body <item> --records`") < step.index(
        "`agentic gate --preflight` at that commit"
    ), "the preflight runs before the records check"

    orchestration = flattened(read(ORCHESTRATION))
    reading = _paragraph(
        section(
            read(FRAME_READING), "## The frame is read against the issue at the spawn"
        ),
        "**Each reading leaves one row",
    )
    _holds(
        reading,
        (
            CITATION,
            "in the frame's commit where the reading proposed nothing",
        ),
    )
    assert "commits it before the first crafter spawn" not in orchestration

    answer = _paragraph(
        section(read(START), "### What the answer writes"),
        "**The orchestrator writes the file with the `Write` tool",
    )
    assert answer.startswith(
        "**The orchestrator writes the file with the `Write` tool, and commits "
        "it in the work item's first commit.**"
    ), answer
    assert CITATION in answer
    assert "`Write` tool, then commits it" not in orchestration


def test_a_round_record_waits_for_its_fix_pass_and_reaches_the_branch_once():
    """Row A4. The read of whether a round follows a pass takes the working
    tree, so the record of a round whose pass follows is not committed before
    the pass, and the sentence that kept it alone in a commit is gone."""
    review = flattened(read(REVIEW) + "\n\n" + read(ROUNDS))
    _holds(
        review,
        (
            "the orchestrator reads whether a round follows the pass on the "
            "working tree, and changes none of the round record's lines",
            "The record as the pass left it reaches the branch once for the "
            "whole pass, in the commit of the next point",
            "Once the pass has left the round record, the orchestrator runs",
            "committed before it spawns the verifying round, and before the "
            "close that names it `fixed` where one does",
        ),
    )
    for gone in (
        "That commit holds `trail/rounds/round-N.md` alone.",
        "Once it has committed the pass's round record",
        "orchestrator has committed a round's record, and before it obtains",
        "states, in a commit of its own, before it spawns the verifying round",
    ):
        assert gone not in review, f"the file still says {gone!r}"
    assert CITATION in review
    fix_pass = flattened(read(FIX_PASS))
    assert CITATION in fix_pass
    assert "committed before it appends the close blocks" in fix_pass
    assert "in a commit of its own before it appends" not in fix_pass


def test_the_records_check_runs_on_the_working_tree_before_the_one_commit():
    """Row A5 and row A6. `agentic pr-body --records` repairs a record before
    the commit that precedes the preflight, and the gate's record and the
    inspection are one commit."""
    gate = " ".join(flattened(read(p)) for p in (PREFLIGHT, BROAD_RUN, AFTER))
    _holds(
        gate,
        (
            "**Run `agentic pr-body <item> --records` on the working tree and "
            "repair each record it refuses, commit every record written since "
            "the last point in one commit, run `agentic gate --preflight "
            "--base <base>` at that commit",
            "repaired inside that commit, before the inspector reads it",
            "once the inspector has**, in one commit.",
        ),
    )
    assert "in one commit or in two" not in gate
    # Round 1 finding 1: the `agentic unverified` repair waits for the one commit.
    assert "the output names and commits it" not in gate
    assert (
        "the repair waits uncommitted for the one commit of the paragraph "
        "opening **Run `agentic pr-body <item> --records` on the working tree**"
    ) in gate
    # Round 1 finding 2: the repair after a `withheld` verdict runs the records
    # check before its one commit.
    assert (
        "run `agentic pr-body <item> --records` on the working tree and repair "
        "what it refuses, commit what it changed in the records in one commit, "
        "run `agentic gate --preflight --base <base>` at that commit, and when "
        "that exits 0 start the inspector again"
    ) in gate
    assert "commit what it changed in the records, run" not in gate
    # Round 2 finding 2: the verifying round's record rides in the one commit
    # before the preflight on the repair path.
    assert "once that round's record is committed" not in gate
    assert (
        "commit every record written since the last point, the round's record "
        "among them, in one commit, run the preflight at that commit"
    ) in gate
    assert (
        "**Run `agentic gate --preflight --base <base>`, and on its exit 0" not in gate
    )


def test_a_phase_commits_its_records_in_one_commit_and_the_framer_commits_nothing():
    """Row A7 and Scope item 4. The builder's phase is one commit of the Status
    cell, the phase record, `gaps.md` and `changelog.md`, stated where the
    builder reads it; the framer commits nothing, and the frame's commit is
    the orchestrator's."""
    sdd = _paragraph(
        section(read(SKILL), "### 3. The SDD file set"),
        "**A phase's records reach the branch in one commit, after the phase's runs.**",
    )
    _holds(
        sdd,
        (
            "The commit holds the Status cell, the phase record, and `gaps.md` "
            "and `changelog.md` as the phase leaves them",
            "no record of the phase stands in a commit of its own",
            "The cell names the last commit that holds the phase's code or "
            "tests, since no commit names itself",
        ),
    )
    crafter = flattened(read(CRAFTER))
    assert (
        "Commit the Status cell, the phase record, `gaps.md` and `changelog.md` "
        "in one commit" in crafter
    )
    framer = flattened(section(read(FRAMER), "## Never"))
    assert (
        "- Commit anything: the frame's commit is the orchestrator's, in the commit that the "
        + CITATION
        in framer
    ), framer
    framing = flattened(read(FRAMING))
    assert "you run it before you hand the frame back" in framing
    assert "you run it before you commit the frame" not in framing


def test_a_persons_correction_row_waits_for_the_next_point():
    """Round 1 finding 2. A framer's spawn is no point, so the row of a
    correction the person gave is committed at the next point and before the
    inspector's spawn, not before each spawn or resume."""
    home = flattened(section(read(KEPT), KEPT_HEADING))
    assert (
        "The orchestrator commits the row at the next point, which the " + CITATION
    ) in home
    assert "and before it spawns the inspector" in home
    assert "commits the row before its next spawn or resume" not in home


def test_the_orchestrators_own_closes_wait_for_the_next_point():
    """Round 2 finding 3. The close blocks of a stop and of the framer's route
    reach the branch at the next point, not at their own step, and a person's
    answer that removes a kept row reaches it the same way."""
    review = flattened(read(REVIEW) + "\n\n" + read(ROUNDS))
    assert "commits the close blocks of that step together" not in review
    assert "and commits every such block in one commit" not in review
    assert (
        "the close blocks of that step reach the branch together at the next point"
    ) in review
    assert (
        "every such block waits uncommitted for the commit before the redesign's "
        "`crafter` spawn"
    ) in review
    home = flattened(section(read(KEPT), KEPT_HEADING))
    assert "removes the row in a new commit" not in home
    assert (
        "and the removal reaches the branch at the next point, which the " + CITATION
    ) in home


def test_the_policy_documents_state_the_points_this_build_writes():
    """Round 2 finding 1. The build writes its rules into `docs/`: the routing check says `routing.md` is committed in the work
    item's first commit, and the round record's form says where a pass's record
    and the orchestrator's own closes reach the branch."""
    check = flattened(
        read("docs", "checks", "the-routing-check.md"),
    )
    assert (
        "writes `routing.md` before it edits anything else and commits it in the "
        "work item's first commit"
    ) in check
    assert "writes and commits `routing.md` before it edits" not in check
    form = flattened(read("docs", "forms", "the-round-record.md"))
    assert (
        "commits it, once for the whole pass, at the point that follows the pass, "
        "which the " + CITATION
    ) in form
    assert "before it reads whether a round follows the pass" not in form
    assert (
        "the orchestrator writes the close block of every finding it closes at "
        "that step, and those blocks reach the branch together at the next point"
    ) in form
    assert "writes and commits the close block of every finding" not in form
