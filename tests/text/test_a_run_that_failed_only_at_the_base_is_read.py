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
GATE_RECORD = flattened(
    read(os.path.join(ROOT, "skills", "code-review", "gate-record.md"))
)
# The orchestrator's half of the broad gate keeps what binds a declared check
# too; what reads the orchestrator's own run is `broad-run.md`'s.
RETURNS_TEXT = flattened(
    read(os.path.join(ROOT, "skills", "verify", "orchestration.md"))
)
GATE_TEXT = flattened(read(os.path.join(ROOT, "skills", "code-review", "broad-run.md")))
OPEN_STEPS = flattened(
    read(os.path.join(ROOT, "skills", "code-review", "open-pull-request.md"))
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
        "fails at the audited commit and does not fail at the base, a case the base "
        "does not hold among them, is a `withheld` reason that names the file and "
        "the case",
        "Where the diff reaches neither, the line is no reason to withhold",
    ):
        assert fact in READING, f"failing-on-base.md no longer says: {fact}"


def test_each_rerun_withholds_over_a_case_the_base_does_not_fail():
    """S24, round 1's finding 2. Under both lines a case that fails at the
    audited commit and does not fail at the base, a case the base does not hold
    among them, is a reason, and the earlier wording, a case that passes at the
    base, stands nowhere. Seen red with the wording back in one place."""
    clause = (
        "and does not fail at the base, a case the base does not hold among them, "
        "is a `withheld` reason that names the file and the case"
    )
    assert READING.count(clause) == 2, "the clause stands under each line"
    assert "and passes at the base" not in READING


def test_the_inspector_reruns_each_file_the_orchestrator_named_by_hand():
    """S13. The inspector runs the command of the orchestrator's row at the
    base and at the audited commit, reads `suite.txt` in the directory its
    spawn names, and withholds over a missing row or directory."""
    for fact in (
        "`on-base-by-hand:` line names files an agent ran at the base",
        "Run that command at the base's code and at the audited commit",
        "the file `suite.txt` in the directory your spawn names",
        "A failure there outside the files the block names is a `withheld` reason",
        "a case that fails at the audited commit and does not fail at the base, a "
        "case the base does not hold among them, is a `withheld` reason",
        "a file the line names that the output shows no failure of",
        "a `withheld` reason that names what is missing",
    ):
        assert fact in READING, f"failing-on-base.md no longer says: {fact}"


def test_the_inspector_reads_a_part_of_the_command_after_the_runner_as_unshown():
    """S15. A part after the runner was shown by no run where the suite
    failed, and the person reorders the key."""
    assert "Where the block holds either line, read the `Broad gate` key" in READING
    assert "A part that stands after the test runner" in READING
    assert "so no run showed that part passing" in READING
    assert "Where the key runs a script of the repository, read the order" in READING
    assert "The person reorders the key, or the script, so the runner comes last" in (
        READING
    )


def test_step_5_opens_the_supporting_file_for_either_line_and_for_no_other_record():
    """S12 and S14. Step 5 goes on over a block at the audited commit that
    holds either line and opens the file; a record with no run block at the
    audited commit keeps the verdict `no broad run at HEAD`."""
    step = INSPECTOR[INSPECTOR.index("5. **Read the gate's record.**") :]
    step = step[: step.index("6. **Queue the stamp once")]
    assert "open `skills/code-review/gate-record.md`" in step
    step = GATE_RECORD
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
        "so a case the branch added or broke in a file the base fails keeps the file "
        "from this word",
    ):
        assert fact in GATE_TEXT, f"broad-run.md no longer says: {fact}"
    for fact in (
        "A run the gate recorded over files that read `failing on base too` exited 0 "
        "and is no failed run",
        "a failed run whose files read only `failing in one run of two` or "
        "`failing on base too` shows no breakage",
        "so it sends nothing back",
    ):
        assert fact in RETURNS_TEXT, f"*The broad gate* no longer says: {fact}"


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
    ):
        assert fact in GATE_TEXT, f"the steps no longer say: {fact}"
    for fact in (
        "failed only in a test file the newest run block of `trail/gate.md` names on its `on-base:` or `on-base-by-hand:` line",
        "does not treat the pull request as checked, asks the person nothing and leaves the pull request open for the person",
    ):
        assert fact in OPEN_STEPS, f"the steps no longer say: {fact}"


def test_a_run_block_after_the_verdict_owes_the_inspector_where_it_names_a_new_file():
    """S23, round 1's finding 5. The inspection form states the rule and the
    orchestration of the pull request cites it; the body's opening sentence
    states no party's read of the files. Seen red with each sentence out. The
    sentence that cites the form stands in the file of a merge of the base,
    cut from the orchestration of the pull request in #2032."""
    form = flattened(read(os.path.join(ROOT, "docs", "forms", "the-inspection.md")))
    orchestration = flattened(
        read(os.path.join(ROOT, "skills", "code-review", "merge-of-the-base.md"))
    )
    for fact in (
        "A run block the gate appends after the verdict owes the inspector again where "
        "it names, on its `on-base:` or its `on-base-by-hand:` line, a file that the "
        "block the inspector read does not name",
        "A later block whose lines name no file beyond those of the block the "
        "inspector read owes no inspector",
    ):
        assert fact in form, f"the inspection form no longer says: {fact}"
    assert (
        "owes the inspector again as `docs/forms/the-inspection.md` *The inspection* states"
        in (orchestration)
    )


def test_the_gate_compares_cases_inside_a_file_in_each_text_that_states_the_word():
    """S21, round 1's finding 1. The broad gate's policy document, the key's
    template and the orchestrator's half each state that `failing on base too`
    needs the base's record to hold failing each case a run at `HEAD` failed in
    the file."""
    broad = flattened(read(os.path.join(ROOT, "docs", "running", "the-broad-gate.md")))
    config = flattened(read(os.path.join(ROOT, "templates", "setup", "config.md")))
    assert (
        "a case being the part of a node id the gate's recorder wrote that follows its file, "
        "compared inside the file the record places by its path" in broad
    )
    assert (
        "keeps the file from that word, and the gate's report names the case" in broad
    )
    assert (
        "each case, by the part of its node id after the file, that either run at `HEAD` failed in the file is held failing there"
        in config
    )
    assert "the report names each such case" in config
    assert (
        "A file the base fails reads `new` too where a run at `HEAD` failed in it a case"
        in GATE_TEXT
    )


def test_the_key_template_states_the_exception_to_the_red_session_rule():
    """Round 1's inspection of #1985. Where a session at `HEAD` is red behind an
    exit of 0 or stopped part-way, the template says the run appends no block
    except where the second run passes or stops nothing and fails only in files
    the base fails or named by hand, and a second run with a stopped session
    still fails the run. Seen red with the unconditional sentence put back."""
    config = flattened(read(os.path.join(ROOT, "templates", "setup", "config.md")))
    assert (
        "In either case the failure form says so and no run block is appended to "
        "`trail/gate.md`, except in two cases"
    ) in config
    assert (
        "counts no session stopped part-way and fails only in files the base fails too, or files named by hand"
        in config
    )
    assert "A second run that counts a stopped session fails the run" in config
    assert (
        "unless the second run at `HEAD` passes as above, the failure form says so, "
        "and no run block is appended"
    ) not in config


def test_the_core_row_asks_for_a_recorded_run_and_not_a_passed_command():
    """S19, and #2067 *Scope* item 8. The row *No merge without the broad
    gate* keeps the recorded run for a tree whose key names no check: the
    core's cell on what it protects reads `recorded at HEAD`, and the
    `Held by` cell of `docs/running/what-a-script-gates.md` *What holds each
    invariant* names step 5 and the broad gate arm beside `agentic pr-wait`."""
    row = next(
        line
        for line in read(os.path.join(ROOT, "skills", "core", "SKILL.md")).split("\n")
        if line.startswith("| No merge without the broad gate |")
    )
    assert (
        "or the inspector cleared a run recorded at HEAD, or at a commit only the "
        "work item's records follow"
    ) in row
    gates = read(os.path.join(ROOT, "docs", "running", "what-a-script-gates.md"))
    holder = next(
        line
        for line in gates.split("\n## What holds each invariant\n")[1].split("\n")
        if line.startswith("| No merge without the broad gate |")
    )
    assert (
        "else `agents/inspector.md` step 5, which reads by "
        "`skills/code-review/gate-record.md`, the same check's broad gate arm and, "
        "after a merge of the base, the broad run or `agentic pr-wait`"
    ) in holder
