"""#2116: where `agentory/config.json` names a check in `Test runner`, the
orchestrator dispatches that check's workflow on the work item's branch and
reads the result before the inspector.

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


def _declared():
    return _paragraph(
        "**Where `Test runner` names a check, files decide",
        "**The newest dispatched run",
    )


def _waited():
    return _paragraph(
        "**The newest dispatched run", "**A dispatched run passes where it completed"
    )


def _passes():
    return _paragraph(
        "**A dispatched run passes where it completed", "**Where no run can be read"
    )


def _unread():
    return _paragraph("**Where no run can be read", "**Where `Test runner` reads")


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


def test_the_run_is_waited_on_and_has_passed_before_the_inspector():
    """S3 and S4, and S13's run of one's own branch, a superseded run and a
    resumed session."""
    _has(
        _waited(),
        "`gh run watch <run> --exit-status` before it takes the runs on the real path",
        "Before it spawns the inspector, that run has passed at HEAD, or at a "
        "commit that only commits changing files under "
        "`agentory/threads/<work-item-id>/` follow",
        "a merge of the base, the orchestrator dispatches again and waits "
        "before the spawn",
        "a newer dispatch on the same branch has superseded is left to finish "
        "and decides nothing",
        "each work item reads only its own branch's run",
        "how a session that resumes after a stop finds it",
    )


def test_what_a_passing_run_is_and_how_a_failure_is_read():
    """S5: `gh run view <run> --exit-status` is no wait, and a failure is read
    as a failed check of the pull request is."""
    _has(
        _passes(),
        "completed with the conclusion `success` and lists a job of the key's "
        "name that concluded `success`",
        "the row of exit 1 of the table",
        "`gh run rerun <run> --failed`",
    )


def test_the_jobs_are_listed_before_a_log_and_a_job_no_runner_took_is_rerun_once():
    """S2 of #2135. The orchestrator lists the run's jobs before it opens a
    log, reads the three values of a job no runner took, and where every
    listed job is such a job or needs one it opens no log, reruns once, waits on the same
    run and holds the inspector. Seen red with the paragraph taken out."""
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
        "opens no log, reruns once with `gh run rerun <run> --failed`, waits on "
        "the same run again with `gh run watch <run> --exit-status`, and holds "
        "the inspector until that wait ends",
    )


def test_a_second_leg_no_runner_took_is_named_and_holds_no_inspector():
    """S3 of #2135."""
    _has(
        _passes(),
        "Where the rerun's list again holds a job no runner took, the "
        "orchestrator reruns no more for it, names the job in its report, and "
        "does not hold the inspector on it",
    )


def test_another_failed_job_is_read_and_one_rerun_can_serve_both():
    """S4 of #2135."""
    _has(
        _passes(),
        "A failed job that does not need it has its log read and judged as the "
        "next paragraph gives",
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
        "where the repository's own workflow reran it, the orchestrator waits "
        "on that attempt",
        "where `gh` refuses it otherwise, it names the job in its report and "
        "does not hold the inspector on it",
    )


def test_a_failure_goes_to_a_fix_pass_and_counts_as_a_return():
    """S6, in the owner and in *Three returns and stop*."""
    _has(
        _passes(),
        "goes to a fix pass before any inspection",
        "otherwise a repair of its own. That repair takes no close block",
        "*No fix that no round reads*",
        "the orchestrator dispatches again after it",
        "*Three returns and stop*",
    )
    returns = flat("skills", "verify", "orchestration.md")
    start = returns.index("**Three returns and stop.**")
    _has(
        returns[start:],
        f"a failure of the dispatched run that {CITED} sends to a fix pass or "
        "to a repair of its own",
    )


def test_a_run_that_cannot_be_read_holds_nothing_and_an_open_pull_request_dispatches_none():
    """S10 and S11."""
    _has(
        _unread(),
        "Where `gh` refuses the dispatch, no run of the branch at HEAD can be found",
        "lists no job of the key's name or lists it skipped",
        "spawns the inspector without holding it on that run",
        "Where `Test runner` names a check and the pull request has opened, the "
        "orchestrator dispatches nothing, since a repair's push starts",
        "waits for the run of the workflow that defines the job at the pushed "
        "HEAD to pass",
        "`gh run list --workflow <that file> --commit <HEAD> --event "
        "pull_request --json databaseId`",
        "Where no single file defines the job, or no such run is found, the "
        "inspector is not held on it",
        "The spawn does not wait for `agentic pr-wait <N>` to exit 0",
        "`agentic pr-wait <N>` runs once the inspection and the body's write "
        "are pushed",
    )


def test_a_local_key_keeps_the_judgment_of_a_platform_risk():
    """S7."""
    text = _owner()
    start = text.index("**Where `Test runner` reads `local` or is absent")
    _has(
        text[start:],
        "dispatch only where the work's risk is platform-specific, before the "
        "broad run",
        "Line endings, the shell and the Python version are such risks",
    )


def test_the_branch_that_comes_back_is_not_pushed_and_the_rows_close_on_a_finished_run():
    """S9 and S12."""
    text = _owner()
    _has(
        text,
        "Under `stop before the pull request` the orchestrator pushes nothing "
        "and dispatches nothing, whatever `Test runner` reads",
        "which is `gh run watch <run> --exit-status`, a command that waits for "
        "the run to complete",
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
    assert runs.index("waits on a dispatched run") < runs.index(
        "takes its runs on the real path"
    )


def test_the_pull_requests_half_cites_the_rule():
    """*Scope* item 3: the stated limit holds only where no dispatched run is
    read, and the repair and the inspector's spawn cite the owner."""
    text = flat("skills", "code-review", "open-pull-request.md")
    start = text.index("**The stated limit:")
    limit = text[start : text.index("**A repository that still opens a draft", start)]
    _has(
        limit,
        "where no dispatched run is read before the inspector",
        CITED,
        "the inspector's next spawn waits as that section",
    )
    text = flat("skills", "code-review", "preflight.md")
    start = text.index("**Run `agentic pr-body <item> --records` on the working tree")
    spawn = text[start : text.index("**Where `agentory/config.json` names a", start)]
    _has(spawn, f"waits on the dispatched run that {CITED}")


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
