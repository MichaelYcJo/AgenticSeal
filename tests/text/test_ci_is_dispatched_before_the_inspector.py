"""#2116: where `agentory/config.json` names a check in `Test runner`, the
orchestrator dispatches that check's workflow on the work item's branch and
reads the result before the inspector.

The rule stands once, in `skills/code-review/orchestration.md`
*Orchestrator: the pull request opens once the work item is cleared*. The
other files cite it at the moments they order. Each case pins a sentence the
orchestrator acts on, so a later edit that takes it back is red. Whether the
paragraphs read as one rule is the proofer's to read.
"""

from conftest import flat, flattened, read, section

# No TARGET: its cases read the orchestrator's texts of the review, implement and verify skills.

ORCH = ("skills", "code-review", "orchestration.md")
OWNER = "## Orchestrator: the pull request opens once the work item is cleared"
CITED = (
    "`skills/code-review/orchestration.md` *Orchestrator: the pull request "
    "opens once the work item is cleared*"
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
        "a job no runner took as naming no defect of the work",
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
    text = flat("skills", "code-review", "gate-to-pull-request.md")
    start = text.index("**The stated limit:")
    limit = text[start : text.index("**A repository that still opens a draft", start)]
    _has(
        limit,
        "where no dispatched run is read before the inspector",
        CITED,
        "the inspector's next spawn waits as that section",
    )
    start = text.index("**Run `agentic pr-body <item> --records` on the working tree")
    spawn = text[start : text.index("**Where `agentory/config.json` names a", start)]
    _has(spawn, f"waits on the dispatched run that {CITED}")
