# Review round 1: 1797917129-ci-runs-at-the-builds-close

```aicd
target: 334a25bd0 against release/next
```

This is the work item's first round, so it carries no fact from an earlier record. The range holds the merge c5c00e605 of the base, whose own resolution changes nothing (`git show c5c00e605` prints no combined diff). The round reviewed the branch's own commits against the tree as merged, and none of #2117's text.

## Findings

### 1. After a repair is pushed to an open pull request, the inspector's next spawn waits for an exit 0 of `agentic pr-wait` that cannot come before the inspector clears

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/orchestration.md:670-673`, `tests/text/test_ci_is_dispatched_before_the_inspector.py:138-148`, `agentory/threads/1797917129-ci-runs-at-the-builds-close/frame/design.md:45`, `agentory/threads/1797917129-ci-runs-at-the-builds-close/frame/plan.md:12`
evidence: executed `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_wait.py -q -p no:xdist -k "test_refuses_absent_unfilled_and_behind_head_by_name or test_refuses_a_failed_check_naming_its_workflow_and_name"` (2 passed); executed `git grep -n -F 'pr-wait <N>` to exit 0' -- .` (4 lines, the four places above); read `skills/code-review/scripts/pr_wait.py:16-26`, `skills/code-review/scripts/chain_check.py:122`, `skills/code-review/scripts/chain_check.py:1664-1700`, `.github/workflows/hygiene.yml:121-124`, `skills/code-review/gate-to-pull-request.md:51`
```

Why it matters: the new sentence at `skills/code-review/orchestration.md:670-673` says that, where `Test runner` names a check and the pull request has opened, "the inspector's next spawn waits for `agentic pr-wait <N>` to exit 0 at the pushed HEAD". That exit 0 never comes while the inspection has lapsed. `agentic pr-wait` exits 0 only where every check on HEAD passed or was skipped, and it reads the checks of every workflow (`skills/code-review/scripts/pr_wait.py:16-26`). The `hygiene` workflow runs `chain_check.py` on every push to the pull request (`.github/workflows/hygiene.yml:121-124`). At a ready pull request, that script fails a newest `cleared` verdict that a commit outside the closing records follows, as lapsed (`skills/code-review/scripts/chain_check.py:122` and `#inspection`; the case `test_refuses_absent_unfilled_and_behind_head_by_name` passed on it). It also fails the body, whose inspection mark no longer matches what `agentic pr-body` composes at HEAD. A repair is a commit outside the records, so at the pushed HEAD the `hygiene` check fails and `agentic pr-wait <N>` exits 1 naming it (`test_refuses_a_failed_check_naming_its_workflow_and_name` passed on the decision). Only an inspector's new `cleared` verdict and a rewritten body turn that check green, and the sentence holds that inspector until the check is green. An orchestrator that follows the sentence either waits with no end or treats the `hygiene` failure as a defect to repair, under the row of exit 1 at `skills/code-review/gate-to-pull-request.md:51`. Before this change, the repair path on an open pull request spawned the inspector after the round and the runs on the real path, with no such wait. So this is a regression of that path, and it stands on every repository whose key names a check and that installs the pull request's check. The frame told the build to do this: `frame/design.md` row S11 and `frame/plan.md` A6 state the same wait, and `frame/grounding.md` *Alternatives dropped* (the row "Spawn the inspector beside the pull request's checks after a repair") weighs the cost of an inspector beside the checks, and not what `hygiene` reports at the pushed HEAD. The decision A6 protects, that no second inspection follows a failed check, stays whole if the wait is on the run of the check `Test runner` names and not on every check.

The search for the sentence's words, `git grep -n -F 'pr-wait <N>` to exit 0' -- .`, printed four places: the owner paragraph, the case that pins it, S11 and A6. It is a sample, since a sentence stating the wait in other words escapes it. `skills/code-review/gate-to-pull-request.md:97-99` cites the owner paragraph for the wait and states none of its words, so it stays as written. The snippet below covers the owner paragraph and the case. S11 and A6 are the orchestrator's rewrite, to the same words.

```markdown
gate at the pull request. Where `Test runner` names a check and the pull
request has opened, the orchestrator dispatches nothing, since a repair's push
starts the pull request's own checks. The inspector's next spawn waits on the
run of the workflow that defines the job at the pushed HEAD, found with
`gh run list --workflow <that workflow> --commit <HEAD> --event pull_request
--json databaseId` and waited on with `gh run watch <run> --exit-status`, and
that run passes as the paragraph above gives. The spawn does not wait for
`agentic pr-wait <N>` to exit 0, since the pull request's check of the records
refuses the lapsed inspection and the body until the inspector has cleared HEAD
and the body is written again; `agentic pr-wait <N>` is run after that write,
as `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives.
```

```python
        "Where `Test runner` names a check and the pull request has opened, the "
        "orchestrator dispatches nothing, since a repair's push starts",
        "waits on the run of the workflow that defines the job at the pushed HEAD",
        "The spawn does not wait for `agentic pr-wait <N>` to exit 0",
```

```aicd
verdict: fixed 9c5dbbde6
answer: The finding holds. The owner paragraph now has the inspector's next spawn wait on the pushed commit's pull_request run of the workflow that defines the `Test runner` job, and runs `agentic pr-wait` once the inspection and the body's write are pushed, as S11 and A6 hold at ed3beed85 (the frame rewrite is the orchestrator's commit). The proofer's paragraph was applied in my own words, with one addition it did not cover and the frame does not state, a gap filled by analogy with A7: where no single file defines the job, or no such run is found, the inspector is not held; the orchestrator reads it and writes it into the frame. The case pins the new sentences. `git grep -n -F 'pr-wait <N>` to exit 0' -- .` now prints one line, the case's pin of "does not wait", which states the new rule. `agentic red --from ed3beed85` over the owner file ended red (1 failed, 9 passed there), and three mutants of the paragraph were red. `trail/phases/phase-1.md` says under its first gap that the inspector waits for `agentic pr-wait`; HEAD has it wait on the run. Account of the read, at HEAD 9c5dbbde6: `agentic range agentory/threads/1797917129-ci-runs-at-the-builds-close --from 334a25bd0 --out <scratch>/fix-1/range.txt` printed `range: 334a25bd0..9c5dbbde6`, `154 lines`, `bytes: 24585 in the file, 21409 in its hunks, 2966 in its records`, `bound: 40 lines, printed hunks cut at it: 0`, and routing.md and the three frame files as not printed whole; the file was read to line 154. Sample search for the fact (a sample: a sentence stating the wait in other words escapes it, anywhere in the tree): `git grep -n -i -e "next spawn" -e "waits for .agentic pr-wait" -e "to exit 0 at the pushed" -- .`; left standing are `gate-to-pull-request.md`, which cites the owner for the wait without its words, `frame/design.md` S11, `frame/plan.md` A6 and `frame/grounding.md`, which state the new rule or a dropped alternative, and hits about other spawns. Narrow set run: the six test files of the phase, 169 passed, and the `Fast checks` command exit 0.
```

## Confirmations

What matched: the change does what the issue asks for its *Asked* 1 to 3 and *Done when* 1. The paragraph opening **Where `Test runner` names a check, files decide whether to dispatch** at `skills/code-review/orchestration.md:611-625` turns the dispatch on the named check and on its workflow's `workflow_dispatch`. The next paragraphs, at `skills/code-review/orchestration.md:627-663`, dispatch at the build's close and after each fix pass, read the run before the inspector and send a failure to a fix pass before any inspection. `agentic pr-wait` stays the gate at the pull request (`skills/code-review/orchestration.md:665-669`). *Done when* 2 is a later act, whose open row in `gaps.md` matches the plan's cell. Read against `.github/workflows/test.yml:3-22` and `.github/scripts/broad_gate_job.py`: a dispatch runs every leg, and the `broad gate` job is never skipped there.

What matched: where `Test runner` reads `local` or is absent, the behaviour is unchanged. The paragraph at `skills/code-review/orchestration.md:675-690` keeps the judgment of a platform risk with its dispatch before the broad run, and the shared clauses moved into the paragraph at `skills/code-review/orchestration.md:594-609` without a change of meaning. The repair path on an open pull request is the one path that changed, and finding 1 holds it.

What matched: the tests protect the change. Three seams of the diff, broken one at a time, each failed a case (`## Probes`): the gate's sentence on the pull request's checks row, the stated limit, and the open pull request's wait. The paste check, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, passed over the tree, which is the test #2097 failed in CI.

## Nits

| What differs | Location |
|---|---|
| The `chosen` row A11 says "The rule stands in its one paragraph", and A12 leaves "whether it stands as one paragraph or two". The build wrote six paragraphs, from the one opening **A dispatch of the repository's CI on the work item's branch** to the one opening **Where `Test runner` reads `local` or is absent**. No reader acts differently on the count. | `agentory/threads/1797917129-ci-runs-at-the-builds-close/frame/plan.md` *Alternatives considered* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The run on the real path: the push, the dispatch of `.github/workflows/test.yml` on the branch and the wait with `gh run watch <run> --exit-status`, as the paragraphs read. This includes whether `gh workflow run` prints the new run's address and how soon `gh run list` lists it. No dispatch was made, since a dispatch is a write to GitHub the round does not make. | `gaps.md` row 1 | the orchestrator, before the preflight |
| The full suite, the repository-wide lint and the typecheck, `unverified` as contract rule 2 leaves them | `gaps.md` row 2 | the orchestrator: the check `Test runner` names, on the pull request's head |
| The new case file and the edited pins on Windows | `gaps.md` row 3 | the pull request checks, `.github/workflows/test.yml`, read by the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q` | 5 passed |
| `agentic mutate skills/code-review/gate-to-pull-request.md` replacing the clause "the dispatched run of `skills/code-review/orchestration.md`, read before the inspector's spawn, answered it" with the same clause without "read before the inspector's spawn", `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist"` | red: 1 failed, 11 passed |
| `agentic mutate skills/code-review/gate-to-pull-request.md` replacing the stated limit's lead "where no dispatched run is read before the inspector.**" with its lead before the change, `--tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist"` | red: 1 failed, 9 passed |
| `agentic mutate skills/code-review/orchestration.md` replacing the open pull request's wait for `agentic pr-wait <N>` with "the inspector is spawned at once", `--tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist"` | red: 1 failed, 5 passed, in `test_a_run_that_cannot_be_read_holds_nothing_and_an_open_pull_request_dispatches_none` |
| `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_wait.py -q -p no:xdist -k "test_refuses_absent_unfilled_and_behind_head_by_name or test_refuses_a_failed_check_naming_its_workflow_and_name"` | 2 passed: a commit after the inspection reads as lapsed, and a failed check of another workflow makes `agentic pr-wait` decide exit 1 |
