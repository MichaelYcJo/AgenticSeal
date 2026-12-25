"""#2116 and #2156: where `agentory/config.json` names a check in `Test
runner`, the orchestrator dispatches that check's workflow on the work item's
branch, no spawn of the inspector waits on the run, and the pull request opens
once the run has passed and the inspector has cleared the work.

The rule stands once, in `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared*. The
other files cite it at the moments they order. Each case pins a sentence the
orchestrator acts on, so a later edit that takes it back is red. Whether the
paragraphs read as one rule is the proofer's to read.
"""

from conftest import flat, flattened, read, section

# No TARGET: its cases read the orchestrator's texts of the review, implement and verify skills.

ORCH = ("skills", "code-review", "dispatch-and-opening.md")
OWNER = "## Orchestrator: the pull request opens once the work item is cleared"
CITED = (
    "`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull "
    "request opens once the work item is cleared*"
)


def _owner():
    return flattened(section(read(*ORCH), OWNER))


def _paragraph(lead, until):
    text = _owner()
    start = text.index(lead)
    return text[start : text.index(until, start)]


def _has(text, *facts):
    for fact in facts:
        assert fact in text, f"the text no longer says {fact!r}"


LEADS = (
    "**Where `Test runner` names a check, files decide",
    "**A dispatched run covers the commit",
    "**No spawn of the inspector waits on the run.**",
    "**The pull request opens once the work item is cleared and",
    "**A dispatched run passes where it completed",
    "**Every other failure of the run",
    "**A failure read while the inspector works",
    "**A verdict of `withheld` or `undecided`",
    "**A row of `gaps.md` that the run answers",
    "**Where no run can be read",
    "**Where `Test runner` reads `local` or is absent",
)


def _between(number):
    """The paragraphs from `LEADS[number]` to the next lead."""
    text = _owner()
    start = text.index(LEADS[number])
    if number + 1 == len(LEADS):
        return text[start:]
    return text[start : text.index(LEADS[number + 1], start)]


def _declared():
    return _between(0)


def _covered():
    return _between(1)


def _spawned():
    return _between(2)


def _opened():
    return _between(3)


def _passes():
    return _between(4)


def _defect():
    return _between(5)


def _working():
    return _between(6)


def _refused():
    return _between(7)


def _rows():
    return _between(8)


def _unread():
    return _between(9)


def _local():
    return _between(10)


def _order_of_a_ticket():
    return flattened(
        section(
            read("skills", "implement", "orchestration.md"),
            "## Orchestrator: the order inside a ticket",
        )
    )


def test_the_facts_and_the_build_close_decide_the_dispatch():
    """S1 and S2: the facts are read from files, and the dispatch comes at
    the build's close and after each fix pass."""
    _has(
        _declared(),
        "files decide whether to dispatch, and no judgment of risk does",
        "any value but `local`, and an absent key reads as `local`",
        "Where exactly one of those files defines such a job",
        "that file declares `workflow_dispatch`",
        "`routing.md` reads `Destination` `open the pull request`",
        "runs `gh workflow run <that workflow> --ref <branch>` at HEAD",
        "once the build's last phase closes, and again once each fix pass ends",
        "whether a verifying round follows the pass or not",
    )


def test_no_workflow_to_dispatch_is_named_and_dispatches_nothing():
    """S8."""
    _has(
        _declared(),
        "Where no file defines the job, more than one does, or the file that "
        "does declares no `workflow_dispatch`, the orchestrator dispatches "
        "nothing and names that in its report",
    )


def test_the_run_is_read_once_without_waiting_and_no_spawn_waits_on_it():
    """S1 and S2 of #2156: the owner, the order of a ticket and the
    preflight's file."""
    _has(
        _spawned(),
        "reads its state before it takes the runs on the real path",
        "again before it makes the commit that precedes the preflight",
        "`gh run view <run> --json status,conclusion,jobs`, which does not wait",
        "the repair of a defect comes before any spawn",
        "A run still in progress holds neither act",
        "once the preflight exits 0 the inspector is spawned or resumed with no "
        "wait on the run",
    )
    order = _order_of_a_ticket()
    _has(
        order,
        "the orchestrator reads the dispatched run's state, without waiting on "
        "it, here and again before the commit that precedes the preflight",
    )
    assert "waits on a dispatched run" not in order
    text = flat("skills", "code-review", "preflight.md")
    _has(
        text,
        f"No spawn of the inspector waits on the dispatched run: {CITED} states "
        "when the run is read",
        "no call of the orchestrator waits on the gate or on the dispatched run "
        "while the inspector works",
    )
    assert "Each spawn of the inspector waits" not in text


def test_a_commit_no_run_covers_is_dispatched_in_the_spawns_turn():
    """S3 and S5 of #2156."""
    _has(
        _covered(),
        "`git diff --name-only <run's commit> <commit>` lists only files "
        "under `agentory/threads/<work-item-id>/`, or nothing",
        "Where the paragraph above dispatches and the pull request is not yet open",
        "the orchestrator then pushes, dispatches and spawns the inspector in the "
        "same turn, the dispatch first",
        "A merge of the base that leaves a `cleared` verdict standing",
        "owes no dispatch, since the opening reads the run at the audited commit "
        "and the pull request's checks read the merged tree",
    )


def test_the_pull_request_opens_on_a_cleared_verdict_and_a_passed_run():
    """S4 of #2156: the owner, the section's first paragraph, the order of a
    ticket and the opening's file."""
    _has(
        _opened(),
        "once the work item is cleared and the run the opening reads has passed, "
        "in whichever order the two came",
        "That run is the newest dispatched run that covers the audited commit",
        "under a `Test runner` that reads `local` or is absent the newest "
        "dispatched run whether or not it covers it",
        "Where no dispatch was made, or a paragraph below leaves the opening "
        "unheld on the run, the opening waits on none",
        "may write and commit `pr.md` and write the body",
        "`gh run watch <run> --exit-status` before `gh pr create`, with nothing "
        "between the two but the look for skipped cases",
    )
    assert "its pass is the opening's second condition" in _owner()
    _has(
        _order_of_a_ticket(),
        "owns when, the dispatched run's pass among its conditions",
    )
    _has(
        flat("skills", "code-review", "open-pull-request.md"),
        "holds the opening on a dispatched run, the wait on it stands before `gh "
        "pr create`, followed only by the look for skipped cases that section "
        "gives, and `pr.md` and the body may be written before that wait",
        "The run of `agentic pr-body` writes the inspection mark",
    )


def test_a_resumed_session_and_a_superseded_run():
    """S15 of #2156."""
    _has(
        _spawned(),
        "A session that resumes after a stop finds it the same way, by the "
        "branch, the event and the commit, reads the verdict from the newest "
        "block of `inspection.md`",
        "Where the pull request is not yet open and no dispatched run it finds "
        "covers the audited commit, it dispatches at HEAD where a dispatch is "
        "owed, and the opening waits on that run",
        "a newer dispatch on the same branch has superseded is left to finish "
        "and decides nothing",
        "each work item reads only its own branch's run",
        "waits on the run for the opening only after the hand-back, while the wait "
        "for a row only a dispatched run answers stands before the preflight",
    )


def test_what_a_passing_run_is_and_how_a_failure_is_read():
    """S5: `gh run view <run> --exit-status` is no wait, and a failure is read
    as a failed check of the pull request is."""
    _has(
        _passes() + _defect(),
        "completed with the conclusion `success` and, under a named check, lists "
        "a job of the key's name that concluded `success`",
        "the row of exit 1 of the table",
        "`gh run rerun <run> --failed`",
    )


def test_the_jobs_are_listed_before_a_log_and_a_job_no_runner_took_is_rerun_once():
    """S2 of #2135. The orchestrator lists the run's jobs before it opens a
    log, reads the three values of a job no runner took, and where every
    listed job is such a job or needs one it opens no log and reruns once, and
    the opening, not the spawn, waits on the rerun. Seen red with the
    paragraph taken out."""
    _has(
        _passes(),
        "first lists the jobs of the newest attempt that neither succeeded nor "
        "were skipped, and opens a log only after it",
        "gh api --paginate 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100' "
        """--jq '.jobs[] | select(.conclusion != "success" and .conclusion != """
        """"skipped") | {name, conclusion, runner_id, steps: (.steps | length)}'""",
        "No runner took a job whose `conclusion` is `cancelled`, whose "
        "`runner_id` is the number 0 and whose `steps` is 0, and a `runner_id` "
        "of null is another state",
        "Where every listed job is such a job or needs one, directly or through "
        "another job, by the `needs:` of the workflow file, the orchestrator "
        "opens no log and reruns once with `gh run rerun <run> --failed`, and "
        "the opening waits on that attempt of the same run",
        "A rerun holds the opening and no spawn, and the orchestrator makes it "
        "beside a working inspector too",
    )


def test_a_second_leg_no_runner_took_is_named_and_holds_no_opening():
    """S3 of #2135, and S9 of #2156."""
    _has(
        _passes(),
        "Where the rerun's list again holds a job no runner took, the "
        "orchestrator reruns no more for it, names the job in its report, and "
        "does not hold the opening on it",
    )


def test_another_failed_job_is_read_and_one_rerun_can_serve_both():
    """S4 of #2135."""
    _has(
        _passes(),
        "A failed job that does not need it has its log read and judged as the "
        "paragraph below on every other failure gives",
        "where it goes to a fix pass, the run is not rerun, since the dispatch "
        "after the pass runs every leg again",
        "the one `gh run rerun <run> --failed` serves both jobs",
    )


def test_the_rerun_for_want_of_a_runner_is_apart_from_the_others_and_no_return():
    """S5 and S6 of #2135."""
    _has(
        _passes(),
        "is read as a first failure of that leg, so the rerun for want of a "
        "runner does not use up the one rerun of a failure in a file the diff "
        "does not reach",
        "Such a job names no defect of the work, so no log of it is opened, it "
        "goes to no fix pass, and it counts as no return of "
        "`skills/verify/orchestration.md` *The broad gate*'s *Three returns and "
        "stop*",
    )


def test_what_the_list_cannot_tell_and_a_refused_list_or_rerun():
    """S7 of #2135."""
    _has(
        _passes(),
        "A job cancelled while queued, by a person or a newer run, holds the "
        "same three values and is treated the same, at the cost of one rerun",
        "Where `gh` refuses the list, the failed jobs' logs are read",
        "Where `gh` refuses the rerun and the run is already running again, as "
        "where the repository's own workflow reran it, the opening waits on "
        "that attempt",
        "where `gh` refuses it otherwise, the orchestrator names the job in its "
        "report and does not hold the opening on it",
    )


def test_a_failure_goes_to_a_fix_pass_and_counts_as_a_return():
    """S7 of #2156, in the owner and in *Three returns and stop*."""
    _has(
        _defect(),
        "A failure for a defect of the work opens no pull request, whatever the "
        "verdict, whether it is read before the spawn, beside the inspector or "
        "after `cleared`",
        "to the fix pass of the round in progress",
        "otherwise to a repair of its own. That repair takes no close block",
        "*No fix that no round reads*",
        "the orchestrator dispatches again at the repair",
        "*Three returns and stop*",
        "The repair's commit lapses a `cleared` verdict, so the inspector is "
        "started again at the repaired commit, and a `pr.md` already written is "
        "written again after the new verdict",
    )
    returns = flat("skills", "verify", "orchestration.md")
    start = returns.index("**Three returns and stop.**")
    _has(
        returns[start:],
        f"a failure of the dispatched run that {CITED} sends to a fix pass or "
        "to a repair of its own",
    )


def test_a_failure_beside_the_inspector_stops_no_inspector():
    """S6 of #2156."""
    _has(
        _working(),
        "stops no inspector",
        "may list the jobs, read the logs and make the one rerun",
        "edits and commits nothing in the branch until the inspector has handed back",
    )


def test_a_withheld_verdict_reads_the_run_before_its_repair():
    """S8 of #2156: the owner and the verdict's file."""
    _has(
        _refused(),
        "opens no pull request, whatever the run gives",
        "a run that has failed for a defect is answered in the same repair, with "
        "one dispatch and one inspection after it",
        "a run in progress holds no repair",
        "After a repair of the records alone the run still covers",
        "after a repair outside them under a named check a new dispatch supersedes "
        "the run",
    )
    _has(
        flat("skills", "code-review", "after-the-inspection.md"),
        f"Before any repair the orchestrator reads the dispatched run as {CITED} "
        "gives, so that one repair answers the verdict's reason and a run that "
        "failed for a defect",
    )


def test_the_rows_close_before_the_preflight_only_where_the_run_has_passed():
    """S11 and S12 of #2156: the owner, the preflight's file and the file of
    the runs on the real path."""
    _has(
        _rows(),
        "where a run that covers HEAD has passed at the read before that commit, "
        "each `gaps.md` row the run answered closes through `agentic close-row`",
        "Where no such run has passed by then",
        "the rows stay open through the inspection, the opening and the merge, "
        "and `agentic pr-wait` reads their answer",
        "No commit closes a row of either kind on the dispatched run between the "
        "audited commit and the merge",
        "whose commit takes these rows again",
        "where the run passed later, once: directly after the wait that precedes "
        "`gh pr create`, over each row still open",
        "takes its row in a commit that is a repair of the records alone and "
        "owes the inspector again",
        "Where the opening waits on no run, it takes no such look, and once the "
        "pull request is open none is owed",
        "waits on such a run that covers HEAD, dispatching it first where none "
        "does, and closes the row before the preflight",
    )
    _has(
        flat("skills", "code-review", "preflight.md"),
        "unless a dispatched run of `skills/code-review/dispatch-and-opening.md` "
        "that covers HEAD had passed at the read before the preflight's commit, which then closes "
        "the row the run answered",
    )
    _has(
        flat("skills", "implement", "before-the-preflight.md"),
        "unless the orchestrator's read before the preflight's commit found a "
        "dispatched run",
        "that covers HEAD passed, so that this commit closed the row",
        "the orchestrator waits on a run that covers HEAD before it closes the "
        "row, and dispatches one where none does",
    )


def test_a_run_that_cannot_be_read_holds_nothing_and_an_open_pull_request_dispatches_none():
    """S10 and S13 of #2156."""
    _has(
        _unread(),
        "neither the spawn nor the opening is held",
        "Where `gh` refuses the dispatch, a dispatch leaves no run of the branch "
        "that can be found, or, where `Test runner` names a check, the run lists "
        "no job of the key's name or lists it skipped",
        "`agentic pr-wait` stays the gate at the pull request",
        "Where `Test runner` names a check and the pull request has opened, the "
        "orchestrator dispatches nothing for a repair, since a repair's push starts",
        "The inspector is started again with no wait on the pushed commit's checks",
        "`agentic pr-wait <N>` reads every check at HEAD, and its exit 1 names a "
        "failure the repair left",
    )


def test_a_local_key_keeps_the_judgment_of_a_platform_risk():
    """S14 of #2156, and the platform risk the key `local` keeps."""
    _has(
        _local(),
        "dispatch only where the work's risk is platform-specific, before the "
        "broad run",
        "Line endings, the shell and the Python version are such risks",
        "Neither the broad run nor the spawn waits on that run, and the opening does",
        "whether or not the run covers the audited commit",
        "since this key owes no dispatch after a fix pass",
        "A dispatched run passes here where it completed with the conclusion `success`",
        "the dispatch after its repair is the run the opening waits on",
    )


def test_the_branch_that_comes_back_is_not_pushed_and_the_rows_close_on_a_finished_run():
    """S9 and S12 of #2116."""
    text = _owner()
    _has(
        text,
        "Under `stop before the pull request` the orchestrator pushes nothing "
        "and dispatches nothing, whatever `Test runner` reads",
        "which is `gh run watch <run> --exit-status`, a command that waits for "
        "the run to complete",
        "returns at once on a completed run",
    )
    assert "gh run view <run> --exit-status" not in text


def test_the_order_of_a_ticket_cites_the_rule_at_both_moments():
    """*Scope* item 2: the order states no condition and cites the owner where
    the build closes and where the runs on the real path are taken."""
    order = flattened(
        section(
            read("skills", "implement", "orchestration.md"),
            "## Orchestrator: the order inside a ticket",
        )
    )
    start = order.index("The proofer's rounds follow the build's last phase.")
    close = order[start : order.index("Before a round", start)]
    _has(close, "after each fix pass", CITED)
    start = order.index("Once the last round leaves no finding open")
    runs = order[start : order.index("The orchestrator then drains", start)]
    assert runs.index("reads the dispatched run's state") < runs.index(
        "takes its runs on the real path"
    )


def test_the_pull_requests_half_cites_the_rule():
    """*Scope* item 6 of #2156: the stated limit holds only where no
    dispatched run is read before the opening, and the repair's spawn cites
    the owner."""
    text = flat("skills", "code-review", "open-pull-request.md")
    start = text.index("**The stated limit:")
    limit = text[start : text.index("**A repository that still opens a draft", start)]
    _has(
        limit,
        "where no dispatched run is read before the pull request opens",
        CITED,
        "the inspector is started again with no wait on the pushed commit's checks",
    )


def test_a_cancelled_check_at_the_pull_request_is_read_by_its_run_first():
    """S8 of #2135: the exit 1 row cites the owner for a cancelled check,
    before any log, and states what a job no runner took gets there, and what
    a failed check whose job needs that job gets. Seen red with each part of
    the row taken out."""
    text = flat("skills", "code-review", "open-pull-request.md")
    row = text[text.index("| 1 | a check on HEAD failed") :]
    row = row[: row.index("| 2 | ")]
    _has(
        row,
        "for a named check that was cancelled and whose line does not say that "
        f"no runner took its job, reads that check's run by {CITED} before any "
        "log",
        "for a job no runner took reruns once and runs the wait again, and at a "
        "second time says so in its report, does not treat the pull request as "
        "checked and does not return the work to the loop",
        "takes a named check of that run that failed and whose job needs the "
        "job no runner took, the check `Test runner` names among them, as part "
        "of the same state, so it opens no log of it and counts neither its "
        "first nor its second failure as a failure of the work",
        "does not rerun where that section withholds the rerun for another failed job",
    )
