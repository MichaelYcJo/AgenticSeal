"""#2067, phase 2: where `agentory/config.json` names a check in `Test runner`,
the texts the parties act on say that a CI check holds the broad gate.

The key's reader and the scripts that read it have their own cases
(`tests/lib/test_broad_gate_check.py`, `tests/skills/test_pr_wait.py` and
the files of the gate scripts). What stands here is the sentence of each
document that tells a reader what a declaring repository does, and the
sentence that keeps the recorded run for a repository whose key reads
`local` or is absent. Each case pins the sentence a reader acts on, so a
later edit that takes it back is red.
"""

import json

from conftest import flat, read
from workflows import load

# No TARGET: its cases read the core, the inspector's definition, the orchestrator's texts, the policy documents, both READMEs, the setup text and this repository's own declaration.


def _row(name):
    core = read("skills", "core", "SKILL.md")
    found = [line for line in core.splitlines() if line.startswith(f"| {name} |")]
    assert len(found) == 1, f"the core holds {len(found)} rows named {name}"
    return [cell.strip() for cell in found[0].strip().strip("|").split(" | ")]


def _held_by(name):
    """The `Held by` cell of the invariant NAME, in the section of
    `docs/running/what-a-script-gates.md` that holds it (#2158)."""
    gates = read("docs", "running", "what-a-script-gates.md")
    held = gates.split("\n## What holds each invariant\n")[1].split("\n## ")[0]
    found = [line for line in held.splitlines() if line.startswith(f"| {name} |")]
    assert len(found) == 1, f"the section holds {len(found)} rows named {name}"
    return found[0].strip().strip("|").split(" | ")[1].strip()


def _has(text, *facts):
    for fact in facts:
        assert fact in text, f"the text no longer says {fact!r}"


def test_the_core_row_names_the_declared_check_and_its_holders():
    """Scenario 13 of #2067. The row *No merge without the broad gate* says
    what the tree that merges passed where `Test runner` names a check and
    where it does not, and names `agentic pr-wait`, `agentic pr-merge` and
    the ruleset as the holders of the first. Seen red with the declared half
    of each cell taken out."""
    _name, protects = _row("No merge without the broad gate")
    held_by = _held_by("No merge without the broad gate")
    _has(
        protects,
        "the check `Test runner` names passed on the pull request's head",
    )
    _has(
        held_by,
        "`agentic pr-wait`, `agentic pr-merge` and the ruleset where `Test "
        "runner` names a check",
    )


def test_this_repository_names_the_job_that_runs_the_broad_gate():
    """Scenario 13 and *Scope* item 13 of #2067. `agentory/config.json` holds
    `Test runner` at the name the job of `.github/workflows/test.yml` reports,
    which carries no matrix value, and the key reads as one string, so the
    wait that reads it lists a check this repository's pull requests report.
    Seen red with the key set to `local`."""
    config = json.loads(read("agentory", "config.json"))
    jobs = load(".github/workflows/test.yml")["jobs"]
    names = [job.get("name") for job in jobs.values()]
    assert config["Test runner"] in names, (config["Test runner"], names)
    assert config["Test runner"] == "broad gate"


def test_the_inspector_reads_no_gate_record_where_a_check_is_named():
    """Scenario 9 of #2067. Step 5 opens no `trail/gate.md` and names no PID
    where the key names a check, step 3 re-runs nothing of the suite that
    check holds, and the description and *Job* say no run stands beside the
    spawn. The lead of step 5 stays, since the core's row and the READMEs cite
    it. Seen red with the declared sentence of step 5 taken out."""
    text = flat("agents", "inspector.md")
    _has(
        text,
        "with no run beside it where the key names a check",
        "there no run is started and no `trail/gate.md` stands",
        "5. **Read the gate's record.** Where `agentory/config.json` at the "
        "audited commit names a check in `Test runner`, a string other than "
        "`local`, no gate runs beside your spawn and your prompt names no PID: "
        "open no `trail/gate.md`, read no record here, and go on to the "
        "writing of `inspection.md` below.",
        "where `agentory/config.json` names a check in `Test runner` the check "
        "`agentic pr-wait` reads on the pull request after your verdict, answers "
        "it, and `gaps.md` `## Not verified` holds that suite's row, so such a "
        "claim takes no row of `## Claims re-run` and you re-run nothing of that "
        "suite",
        "where `Test runner` names a check, that step reads no record and the "
        "rest holds",
        "a key that will not read is refused before the preflight's commit, by "
        "the orchestrator's run over the records, and not by the preflight",
    )


def test_the_orchestrator_takes_no_broad_run_where_a_check_is_named():
    """Scenario 10 of #2067. The broad gate section of the verify skill says
    no broad run is taken, and its *Three returns and stop* counts the
    declared check's failure; the order of the implement skill starts no gate
    and spawns the inspector with no PID; a commit after the newest broad run
    owes none. Seen red with each sentence taken out."""
    verify = flat("skills", "verify", "orchestration.md")
    _has(
        verify,
        "**Where `agentory/config.json` names a check in `Test runner`, no broad "
        "run is taken.**",
        "`agentic gate --record` is not run, and the inspector is spawned with no PID",
        "a failure of the check `Test runner` names that sends the work back to "
        "the loop",
    )
    order = flat("skills", "implement", "orchestration.md")
    _has(
        order,
        "where `agentory/config.json` names a check in `Test runner` it starts "
        "no gate and spawns the inspector with no PID",
    )
    routed = flat("skills", "implement", "start-of-a-run.md")
    _has(
        routed,
        "the broad run, or the check `Test runner` names, is owed just the same",
    )
    review = flat("skills", "code-review", "dispatch-and-opening.md")
    _has(
        review,
        "Where `agentory/config.json` names a check in `Test runner`, no broad "
        "run is taken and no commit owes one, since the check runs again at "
        "each push and `agentic pr-wait` reads it at HEAD",
        "*No merge without the broad gate*",
    )


def test_the_pull_request_steps_read_a_declared_check_and_rerun_it_once():
    """Scenario 10 of #2067. The order from the preflight to the pull request
    says no `agentic gate --record` and no PID stand where a check is named,
    that the base of `agentic pr-body` is the ref `resolve_base` gives, and
    that the broad run's row stays open into the pull request. The exit 1 row
    of `agentic pr-wait` has the orchestrator rerun the failed jobs of a check
    that failed in a file the diff does not reach once, and return the work to
    the loop at a second failure or a failure the diff reaches. Seen red with
    the rerun taken out."""
    text = flat("skills", "code-review", "preflight.md")
    _has(
        text,
        "**Where `agentory/config.json` names a check in `Test runner`, no broad "
        "run is a step of the order above, and the inspector is spawned with no "
        "PID.**",
        "`skills/verify/scripts/gate_base.py#resolve_base` gives for the base",
        "The broad run's row of the closing memo, spelt `the broad run`, stays "
        "open into the pull request, where `agentic pr-wait <N>` reads the "
        "check's result, as the pull request's checks row stays open",
    )
    _has(
        flat("skills", "code-review", "open-pull-request.md"),
        "reruns the failed jobs once with `gh run rerun <run> --failed` and "
        "waits again, and at a second failure, or at a failure the diff reaches, "
        "returns the work to the implement and review loop",
        "or, where `agentory/config.json` names a check in `Test runner`, that "
        "check is skipped or not listed",
    )


def test_a_merge_of_the_base_owes_a_declaring_repository_no_broad_run():
    """Scenario 10 of #2067. A merge owes no broad run and no stand-in where a
    check is named, since the check runs again at the merge's push. Seen red
    with the paragraph taken out."""
    text = flat("skills", "code-review", "merge-of-the-base.md")
    _has(
        text,
        "**Where `agentory/config.json` names a check in `Test runner`, a merge "
        "owes no broad run and no stand-in.** The check runs again at the "
        "merge's push, and `agentic pr-wait <N>` reads it at HEAD",
    )


def test_the_closing_memo_and_the_route_name_the_declared_check():
    """Scenario 10 of #2067. The `broad-run` kind of the closing memo is
    answered by the declared check where a key names one, its row staying open
    into the pull request; and the combination the route does not allow reads
    the check beside the broad run. Seen red with each phrase taken out."""
    memo = flat("skills", "implement", "SKILL.md")
    _has(
        memo,
        "or, where `agentory/config.json` names a check in `Test runner`, that "
        "check on the pull request's head, which `agentic pr-wait` reads",
    )
    before = flat("skills", "implement", "before-the-preflight.md")
    _has(
        before,
        "or, where `agentory/config.json` names a check in `Test runner`, into "
        "the pull request, where `agentic pr-wait` reads the check's result",
    )
    route = flat("skills", "implement", "agentic-route.md")
    _has(
        route,
        "a work item whose pull request opens without the broad run, or the "
        "check `Test runner` names, or without a cleared inspection",
    )


def test_the_policy_documents_say_what_a_declaring_repository_does():
    """*Rule changes* of #2067's phase 2. The broad gate document opens with
    the declared case and says `local` keeps the recorded run as an absent key
    does; the inspection document, the arms document, the release document
    and the method document each carry their half. Seen red with each
    sentence taken out."""
    gate = flat("docs", "running", "the-broad-gate.md")
    _has(
        gate,
        "**Where `agentory/config.json` names a check in `Test runner`, a CI "
        "check takes the broad gate, and the orchestrator takes no broad run.**",
        "A repository whose key reads `local`, which an absent key reads as, "
        "keeps the recorded run the rest of this document states",
        "and a merge of the base owes no broad run, since the check runs again at "
        "the merge's push",
    )
    _has(
        flat("docs", "forms", "the-inspection.md"),
        "Where the key names a check, no run stands beside it and it reads no "
        "gate record",
    )
    _has(
        flat("docs", "running", "the-routing-declaration.md"),
        "or, where a `Test runner` is declared, the check CI runs on the pull "
        "request's head",
    )
    release = flat("docs", "releasing", "branch-and-release.md")
    _has(
        release,
        "**Both rulesets require the `lint` and `broad gate` jobs of "
        "`.github/workflows/test.yml`",
        "no broad run, since the `broad gate` check runs again at the merge's push",
    )
    _has(
        flat("docs", "method", "aicd.md"),
        "or, where the repository declares a CI check that runs it, reads that "
        "check on the pull request",
    )


def test_the_ruleset_table_and_the_checklist_name_each_required_check():
    """S1 and S2 of #2162. A person sets the two rulesets up from the table,
    so a check it leaves out is a check no merge waits on. Seen red against
    both documents as they stood before."""
    text = read("docs", "releasing", "branch-and-release.md")
    rows = text.split("\n| Ruleset | Targets |")[1].split("\n\n")[0].splitlines()[2:]
    table = [
        [cell.strip() for cell in row.strip().strip("|").split(" | ")] for row in rows
    ]
    assert [row[0] for row in table] == ["`main`", "`release`"]
    for row in table:
        assert row[3] == "`lint`, `release`, `broad gate`", row
    _has(
        flat("docs", "releasing", "release-checklist.md"),
        "The rulesets hold the `lint`, `broad gate` and `release` jobs there",
    )


def test_the_policy_says_what_answers_a_leg_no_runner_took():
    """S9 of #2135. A red required check is answered by a commit, except where
    no hosted runner took a job: the `broad gate` check stays red, its log
    names the job as not taken, and a rerun answers it. Seen red with the
    exception taken out."""
    _has(
        flat("docs", "releasing", "branch-and-release.md"),
        "A required check that is red is answered by the commit that turns it "
        "green, except where no hosted runner took the `lint` job or a `pytest` "
        "leg other than macOS: the `broad gate` check stays red, its log names that job as "
        "`not taken: no runner took at least one of its jobs`, and a rerun of "
        "the failed jobs answers it",
    )


def test_the_setup_writes_local_and_names_no_check():
    """*Scope* item 13 of #2067. The bootstrap writes `"Test runner": "local"`
    beside the `Broad gate` key, asks whether a check of the pull-request
    workflow runs the command, and proposes no check's name. Seen red with the
    paragraph taken out."""
    boot = flat("skills", "implement", "bootstrap.md")
    _has(
        boot,
        '`"Test runner": "local"`',
        "the same question asks whether a check of the pull-request workflow "
        "runs it, and names none",
        "The orchestrator proposes no check's name and reads none off a "
        "workflow file, since only a person writes it",
    )


def test_both_readmes_say_where_the_broad_gate_runs_in_a_declaring_repository():
    """*Scope* item 12 of #2067. The README and its Korean edition each say
    the `Test runner` key moves the broad gate to a CI check. Seen red with
    each sentence taken out."""
    _has(
        flat("README.md"),
        "no session runs the broad gate: that check passing on the pull "
        "request's head is the evidence, the inspector reads no gate record",
    )
    _has(
        flat("README.ko.md"),
        "그 검사가 pull request 의 head 에서 통과한 것이 증거이고, 검수자는 gate "
        "기록을 읽지 않으며",
    )
