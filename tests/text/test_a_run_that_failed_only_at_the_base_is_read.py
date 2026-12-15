"""A run that failed only in files the base fails too is read by the inspector,
the orchestrator and the person who decides the merge, each through the text
that owns its part.

Issue #1985. The gate recorded no run over a file the base fails, so the
inspector withheld for `no broad run at HEAD` over a failure no commit of the
work could repair. The gate now records such a run (`tests/skills/test_broad_gate.py`),
`agentic pr-body` names its files (`tests/skills/test_pr_body.py`), and these
cases hold the sentences that tell the other parties what to do: the
inspector's supporting file and the step that opens it, the orchestrator's
half of the broad gate, its steps to the pull request, and the core's row.
What they cannot pin is an agent acting on a sentence, which the run shows.
"""

import os

from conftest import ROOT, flattened, read

# No TARGET: its cases hold sentences of several documents of the plugin.

READING = flattened(read(os.path.join(ROOT, "skills", "verify", "failing-on-base.md")))
INSPECTOR = flattened(read(os.path.join(ROOT, "agents", "inspector.md")))
GATE_TEXT = flattened(read(os.path.join(ROOT, "skills", "verify", "orchestration.md")))
STEPS = flattened(
    read(os.path.join(ROOT, "skills", "code-review", "gate-to-pull-request.md"))
)
CORE = flattened(read(os.path.join(ROOT, "skills", "core", "SKILL.md")))


def test_the_inspector_reads_an_on_base_line_against_the_diff_and_a_run_at_the_base():
    """S12. For each file of an `on-base:` line the inspector reads whether the
    diff reaches the file, and where it does runs it at the base and at the
    audited commit; a case that fails only at the audited commit is a reason.
    Where the diff reaches neither, the line is no reason."""
    for fact in (
        "`on-base:` line names files the gate's own run at the base failed",
        "read whether the diff changes the file or the code its tests exercise",
        "run the file at the base's code and at the audited commit, as contract rule 22 states",
        "fails at the audited commit and passes at the base is a `withheld` reason",
        "Where the diff reaches neither, the line is no reason to withhold",
    ):
        assert fact in READING, f"failing-on-base.md no longer says: {fact}"


def test_the_inspector_reruns_each_file_the_orchestrator_named_by_hand():
    """S13. The inspector runs the command of the orchestrator's row at the
    base and at the audited commit, reads `suite.txt` in the directory its
    spawn names, and withholds over a missing row or directory."""
    for fact in (
        "`on-base-by-hand:` line names files an agent ran at the base",
        "Run that command at the base's code and at the audited commit",
        "the file `suite.txt` in the directory your spawn names",
        "A failure there outside the files the block names is a `withheld` reason",
        "a `withheld` reason that names what is missing",
    ):
        assert fact in READING, f"failing-on-base.md no longer says: {fact}"


def test_the_inspector_reads_a_part_of_the_command_after_the_runner_as_unshown():
    """S15. A part after the runner was shown by no run where the suite
    failed, and the person reorders the key."""
    assert "A part that stands after the test runner" in READING
    assert "so no run showed that part passing" in READING
    assert "The person reorders the key so the runner comes last" in READING


def test_step_5_opens_the_supporting_file_for_either_line_and_for_no_other_record():
    """S12 and S14. Step 5 goes on over a block at the audited commit that
    holds either line and opens the file; a record with no run block at the
    audited commit keeps the verdict `no broad run at HEAD`."""
    step = INSPECTOR[INSPECTOR.index("5. **Read the gate's record.**") :]
    step = step[: step.index("6. **Queue the stamp once")]
    assert "`on-base:` or an `on-base-by-hand:` line" in step
    assert "open `skills/verify/failing-on-base.md`" in step
    assert "open it for no other record" in step
    assert "A file that holds no run block at the audited commit" in step
    assert "`Verdict: withheld reason: no broad run at HEAD`" in step


def test_the_orchestrators_half_of_the_gate_records_the_base_failure_and_runs_new_q_by_hand():
    """S16 and S17. A run the gate recorded is committed as a run that passed,
    needs no second run and is no return; a file reading `new?` is run at the
    base by the orchestrator, written as a row of the plan, and named to the
    gate with the flag and the kept output the inspector reads."""
    for fact in (
        "the gate records the run: it exits 0 and appends a run block with an `on-base:` line",
        "The run is no return and asks for no second run of the gate",
        "runs each failing file at the base's code and at `HEAD` as contract rule 22 states",
        "A file that passes at the base is `new`",
        "one row of `frame/plan.md` *Judgments of the run* for each",
        "`--on-base-by-hand <path>` for each such file",
        "the file `suite.txt`",
        "A later run of the gate in the same work item names the same files again",
        "A run over files that read `failing on base too` is one the gate recorded, so it is no return either",
    ):
        assert fact in GATE_TEXT, f"*The broad gate* no longer says: {fact}"
    assert "so it sends nothing back" in GATE_TEXT


def test_the_steps_to_the_pull_request_leave_a_ci_failure_in_a_named_file_to_the_person():
    """S16 and S18. The inspector is spawned again over a recorded run, the
    exit-1 steps send the orchestrator to the `new?` runs, and a pull request
    check that fails only in a file the record names is left open and asks
    nobody."""
    for fact in (
        "the gate has since recorded a run at the audited commit, passed or failed only in files that fail at the base",
        "Where a failing file reads `new?`, or the command left no record",
        "`--on-base-by-hand <path>` for each file",
        "naming that directory in the inspector's spawn",
        "failed only in a test file the newest run block of `trail/gate.md` names on its `on-base:` or `on-base-by-hand:` line",
        "does not treat the pull request as checked, asks the person nothing and leaves the pull request open for the person",
    ):
        assert fact in STEPS, f"the steps no longer say: {fact}"


def test_the_core_row_asks_for_a_recorded_run_and_not_a_passed_command():
    """S19. The row's second cell reads `recorded at HEAD`; its held-by cell
    is as it was."""
    row = next(
        line
        for line in read(os.path.join(ROOT, "skills", "core", "SKILL.md")).split("\n")
        if line.startswith("| No inspection without the broad run |")
    )
    assert (
        "the inspector clears a tree with a `Broad gate` run of "
        "`agentory/config.json` recorded at HEAD, or at a commit that only the "
        "work item's records follow, which the inspector reads at HEAD itself"
    ) in row
    assert (
        "`agents/inspector.md` step 5 and the same check's broad gate arm; after a "
        "merge of the base, the orchestrator's broad run or `agentic pr-wait`"
    ) in row
    assert CORE
