# Review round 1: 1797936420-a-leg-no-runner-took-reads-as-not-taken

```aicd
target: 8f29a4d2a against origin/release/next
```

## Findings

### 1. The exit 1 row reads the leg no runner took one way and the `Test runner` check that failed because of it another way

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/gate-to-pull-request.md:51`, `tests/text/test_ci_is_dispatched_before_the_inspector.py:293`
evidence: executed `gh api "repos/{owner}/{repo}/actions/runs/<run>/attempts/1/jobs?per_page=100" --jq '.jobs[] | select(.conclusion != "success" and .conclusion != "skipped") | {name, conclusion, runner_id, steps: (.steps | length)}'` for the runs 50995922733, 51014542719 and 50817889511; `git grep -n -F 'otherwise reads the named checks' -- skills docs templates tests`; read `skills/code-review/gate-to-pull-request.md:51`, `skills/code-review/orchestration.md:664`, `skills/code-review/scripts/pr_wait.py#decide`
```

Why it matters: the state of this issue reaches `agentic pr-wait` as two named checks, not one. In each of the three runs read, the list holds the macOS leg as `cancelled` and the `broad gate` job as `failure`, and `skills/code-review/scripts/pr_wait.py#decide` names every check in either state. The new part of the row covers only "a named check that was cancelled". The `broad gate` check failed, so it falls under "otherwise", and the row then gives it other instructions:

- **Before the rerun**, "otherwise reads the named checks' logs and repairs the work" opens the log of `broad gate`. The section the row cites says the opposite for the same job: where every listed job is one no runner took or needs one, the orchestrator "opens no log" (`skills/code-review/orchestration.md:664`).
- **After the rerun**, where no runner takes the leg again, `broad gate` has failed a second time. The new part says the work does not go back to the loop. The part on the check `Test runner` names says that "at a second failure" it does, and that the return is counted. An orchestrator that applies the row check by check can send a change with no defect to a fix pass, which is the cost the issue reports.

The row also says "reruns once" with no condition, while the cited section withholds the rerun where another failed job goes to a fix pass. An orchestrator that acts on the row's summary reruns a run that the repair's push replaces.

The snippet rewrites the opening of the row's third cell, up to "except where the check failed only in a test file", and leaves the rest of the cell as it is. The search for the sentence printed this one row. It is a sample, since a statement in other words escapes it. The snippet leaves three statements that the fix pass or the orchestrator owes: the docstring of the case at `tests/text/test_ci_is_dispatched_before_the_inspector.py:293`, and `frame/design.md` *Scope* item 3 and scenario S8, which name the cancelled check alone.

```text
for a named check that was cancelled and whose line does not say that no runner took its job, reads that check's run by `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* before any log, and for a job no runner took reruns once and runs the wait again, and at a second time says so in its report, does not treat the pull request as checked and does not return the work to the loop; takes a named check of that run that failed and whose job needs the job no runner took, the check `Test runner` names among them, as part of the same state, so it opens no log of it and counts neither its first nor its second failure as a failure of the work; does not rerun where that section withholds the rerun for another failed job; for every other named check, reads its log and repairs the work, except where
```

And in `test_a_cancelled_check_at_the_pull_request_is_read_by_its_run_first`, two more facts for `_has(row, ...)`:

```python
        "takes a named check of that run that failed and whose job needs the "
        "job no runner took, the check `Test runner` names among them, as part "
        "of the same state, so it opens no log of it and counts neither its "
        "first nor its second failure as a failure of the work",
        "does not rerun where that section withholds the rerun for another "
        "failed job",
```

```aicd
verdict: fixed c9695a308
answer: The exit 1 row takes a failed check whose job needs the job no runner took as part of the same state, opens no log of it and counts neither of its failures as the work's, and keeps the cited section's exception to the rerun. The case holds both parts and its docstring names them, and `agentic red --from 8f29a4d2a` over `skills/code-review/gate-to-pull-request.md` read red. `frame/design.md` *Scope* item 3, S8 and `changelog.md` state the same. `git grep -n -F 'otherwise reads the named checks' -- skills docs templates tests` prints nothing at c9695a308. The read of the range ran at c9695a308: `bin/agentic range agentory/threads/1797936420-a-leg-no-runner-took-reads-as-not-taken --from 8f29a4d2a --out <scratch>/range.txt` printed `wrote: <scratch>/range.txt, 123 lines`, and the read reached line 123, `<scratch>` being the orchestrator's scratch directory. It left no statement HEAD contradicts. The one commit after it is the formatter's join of two string literals in the case. The search is a sample by its words, and a statement of the same fact in other words would stand outside it.
```

## Confirmations

What matched: the change does what the issue asks. The script, run as the workflow's step runs it with `PYTEST_WIDE=abandoned`, exits 1 and prints the line that names the job as not taken. `skills/code-review/orchestration.md:650` to `:682` give the job list, the three values and the one rerun before any log. The same list on the first attempts of runs 50995922733 and 51014542719, the two the issue names, shows the macOS leg with `cancelled`, 0 and 0 beside `broad gate`. Finding 1 is about the pull request's row, which the issue's *Done when* does not name.

What matched: what worked before still works. `.github/scripts/broad_gate_job.py#failing` passes and fails on the same results as at the base, only the text of a line changes, and the workflow's diff is a comment. The log of run 50995922733 shows GitHub handing the step `PYTEST_WIDE: abandoned`.

What matched: the paragraph's opening "On a run that failed" reaches a repository with no job like `broad gate`. Run 48617795854 has no such job, its list holds only the leg no runner took, and GitHub concluded it `failure`.

What matched: the tests protect the script's change. The cases of `tests/github/test_broad_gate_job.py` run it in its own process for each of the three jobs and for the other results.

What matched: the diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. No call is moved out of a split module, and the phrase that one text case dropped is held by the cases that replace it.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the full suite, the repository-wide lint and the typecheck pass at the target | `gaps.md` *Not verified* | the orchestrator, from CI run 51040654824 and the broad gate |

## Probes

| Command | Result |
|---|---|
| `LINT=success PYTEST=success PYTEST_WIDE=abandoned VERSION_SKIP= BASE_REF= python3 lib/stop_commands.py python3 .github/scripts/broad_gate_job.py` | exit 1; printed `broad gate: not passed` and `pytest-wide: abandoned (not taken: no runner took at least one of its jobs)` |
| the job list of `skills/code-review/orchestration.md:655`, with `/attempts/1` after the run's id, on runs 50995922733 and 51014542719 | each printed `pytest (macos-latest, 3.12, 10)` with `cancelled`, 0 and 0, and `broad gate` with `failure`, a runner and 5 steps |
| the same list as the skill gives it, on run 50995922733, whose newest attempt passed | exit 0 and no line |
| the same list's four values, on the first attempt of run 48617795854 | the macOS leg alone, with `cancelled`, 0 and 0; the attempt's conclusion is `failure` |
