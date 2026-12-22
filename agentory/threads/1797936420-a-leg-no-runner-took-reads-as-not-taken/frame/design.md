# Design: a leg no hosted runner took is reported as not taken

The tree as read at `ea3793464`.

## Scope

Both halves of the issue's *Asked* 1 were weighed. The broad gate job reports the leg in a line of its own, and the orchestrator reruns the run once. No workflow retries it (`frame/plan.md` A1). The broad gate stays red on such a leg in every case.

In:

1. **The broad gate job's line, this repository's own.** `.github/scripts/broad_gate_job.py` prints H1 for a needed job whose result is `abandoned`, and exits 1 as it does today. Its docstring names the value among the results it reads, and says that GitHub's documentation does not list it. The job's `permissions:`, its `needs:` and its `env:` in `.github/workflows/test.yml` do not change.
2. **How the orchestrator tells the state, in every repository.** `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **A dispatched run passes where it completed with the conclusion `success`**. On a run that failed, the orchestrator first lists the run's jobs with the command of H2, and opens a log only after it. The paragraph states H2's reading of a job no runner took, and what follows from it in rows S2 to S7. It names no job, no line and no workflow of this repository. It may be cut in two paragraphs, and the later paragraph of the section that reads a pull request's run "as a dispatched run's above" then reaches both.
3. **The same reading at the pull request.** `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the table's row of exit 1, cites item 2's paragraph for a check that was cancelled and whose line does not say that no runner took its job, and takes a failed check of the same run whose job needs that job, the `Test runner` check among them, as part of the same state (S8). It restates neither the command nor the three values. What the row says of a check whose line does say so, which `agentic pr-wait` prints only under `Rerun wait`, stays.
4. **This repository's policy.** `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, as the row of `## Rule changes` gives it.
5. **The other statements of what fails the job.** The comment above the `broad-gate` job in `.github/workflows/test.yml`, and the sentence of `CONTRIBUTING.md` on the CI jobs, each name a leg no runner took among what fails the job.
6. **The cases.** `tests/github/test_broad_gate_job.py` holds S1, its docstring's S2 included. `tests/text/test_ci_is_dispatched_before_the_inspector.py` holds S2 to S7 on the file of item 2, and S8 on the file of item 3. `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, which holds the paragraph item 4 rewrites, holds S9. The phrases these files and `tests/text/test_the_settings_have_a_front_door.py` already pin stay in the texts, or their pins are rewritten with them.

Out:

- **A retry by the workflow**, from inside the run or from a second workflow (`frame/plan.md` A1).
- **`agentic pr-wait`, `agentic pr-merge`, `Rerun wait` and `skills/code-review/scripts/unstarted_job.py`.** Both commands meet the state as a cancelled leg beside a failed `Test runner` check, and exit 1 on it. That is right, since the leg has not passed. `Rerun wait` is for a repository whose own workflow reruns the job, and this one has none (`frame/grounding.md` F9).
- **The core.** *No merge without the broad gate* stands as it is.
- **`skills/implement/orchestration.md`.** Its step 2 cites the section of item 2 and states no condition of it, so it needs no word.
- **A push to `main` whose leg no runner took.** No party of a run waits on that run, and the issue asks about the orchestrator's CI step.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The broad gate job names the state | Given `LINT`, `PYTEST` or `PYTEST_WIDE` holds `abandoned`, when the script runs, then it exits 1 and prints H1 for that job. A job whose result is `failure`, `cancelled`, `skipped` without its reason, absent, or any other value prints the line it prints today, with nothing of H1's bracket. Where one needed job is `abandoned` and another failed, each has its own line | Cases of `tests/github/test_broad_gate_job.py` that run the script in its own process |
| S2 A dispatched run whose only trouble is a job no runner took | Given H2's list holds such a job, and every job on it is such a job or needs one, directly or through another job, by the `needs:` of the workflow file; then the orchestrator opens no log, reruns once with `gh run rerun <run> --failed`, and waits on the same run again with `gh run watch <run> --exit-status`. The inspector is held until that wait ends | A case reading `skills/code-review/orchestration.md` in the tree |
| S3 A second time | Given the rerun's list again holds a job no runner took; then the orchestrator reruns no more for it, names the job in its report, and does not hold the inspector on it, as the paragraph says today. `agentic pr-wait` stays the gate at the pull request | The same case file |
| S4 Another job failed as well | Given the list holds a failed job that does not need the job no runner took; then that job's log is read and judged as today. Where it goes to a fix pass, the run is not rerun, since the dispatch after the pass runs every leg again. Where the diff does not reach the failing file, the one `gh run rerun <run> --failed` serves both jobs | The same case file |
| S5 The rerun's leg runs and fails | Given the rerun gave the leg a runner and a case failed there; then it is read as a first failure of that leg. The rerun for want of a runner does not use up the one rerun a failure in a file the diff does not reach has | The same case file |
| S6 It is no return | A job no runner took names no defect of the work, so it goes to no fix pass and counts as no return of `skills/verify/orchestration.md` *The broad gate*'s *Three returns and stop* | The same case file |
| S7 What the reading cannot tell, and a read or a rerun that is refused | A job that was cancelled while queued, by a person or a newer run, holds the same three values and is treated the same, at the cost of one rerun. Where `gh` refuses the list, the failed jobs' logs are read as today. Where `gh` refuses the rerun and the run is already running again, as where the repository's own workflow reran it, the orchestrator waits on that attempt. Where `gh` refuses it otherwise, S3 applies | The same case file |
| S8 At the pull request | Given `agentic pr-wait <N>` exits 1 and names a cancelled check whose line does not say that no runner took its job; then the orchestrator reads that check's run by item 2's paragraph before any log. For a job no runner took it reruns once, unless item 2's paragraph withholds the rerun for another failed job, and runs the wait again. A named check of that run that failed because its job needs that job has no log opened and counts as no failure of the work. At a second time it says so in its report, does not treat the pull request as checked, and does not return the work to the loop | A case reading `skills/code-review/gate-to-pull-request.md` in the tree |
| S9 A person who opens a red `broad gate` check of this repository | The policy tells them that H1's bracket means no runner took a leg, that the check stays red, and that a rerun of the failed jobs answers it rather than a commit | A case reading `docs/releasing/branch-and-release.md` in the tree |
| S10 Older builds | A run of a commit before this work prints `pytest-wide: abandoned` with no bracket. H2 reads such a run the same, since it reads the run's jobs and not the line | The command of H2 on a run of that kind, `frame/grounding.md` F4 |

## User flow

The work changes no flow a user follows: the orchestrator reads a failed run another way, and a person answers and receives the same things.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | One line of the broad gate job's log under `broad gate: not passed`, two spaces before it as before every such line: `<job>: abandoned (not taken: no runner took at least one of its jobs)`, `<job>` being `lint`, `pytest` or `pytest-wide`. "At least one", because the result covers a whole matrix and does not say how its other legs ended | A person who opens the check. No program and no shipped text reads it |
| H2 | The list of a run's jobs that neither succeeded nor were skipped, as the newest attempt holds them: `gh api --paginate 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100' --jq '.jobs[] \| select(.conclusion != "success" and .conclusion != "skipped") \| {name, conclusion, runner_id, steps: (.steps \| length)}'`, the `\|` being this table's spelling of a pipe. A job no runner took is one whose `conclusion` is `cancelled`, whose `runner_id` is the number 0 and whose `steps` is 0. A `runner_id` of null is another state | The orchestrator, in every repository that has the plugin |

## Rule changes

| Rule | Document |
|---|---|
| The `broad gate` check stays red where no hosted runner took a leg, its log names that leg's job as not taken, and a rerun of the failed jobs answers it, where any other red required check is answered by a commit | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* |

## Statements of a rewritten fact

### R1 What the broad gate job reads and fails on

*Scope* items 1 and 5.

```
git grep -n -i -E 'timed out or|`cancelled` or|broad gate: not' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `.github/scripts/broad_gate_job.py`, "(`success`, `failure`, `cancelled` or `skipped`)" | rewritten |
| `.github/scripts/broad_gate_job.py`, "Every other result fails it, a leg that failed, timed out or was cancelled among them" | rewritten |
| `.github/scripts/broad_gate_job.py`, "broad gate: not passed" | stands: the heading line does not change, and H1 comes under it |
| `.github/workflows/test.yml`, "A leg that failed, timed out or was cancelled fails it." | rewritten |
| `CONTRIBUTING.md`, "and fails on a leg that failed, timed out or was cancelled" | rewritten |
| `tests/github/test_broad_gate_job.py`, "a leg failed, timed out or was cancelled, or `lint` did" | rewritten |
| `skills/implement/scripts/agentic.py`, "a git that timed out or exited non-zero" | stands: it is about a git call and not the job |

### R2 What the orchestrator does with a job no runner took

*Scope* items 2 and 3.

```
git grep -n -i -E 'job no runner|no runner (took|takes)|runner took' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, "the orchestrator reads its failed jobs' logs, reruns a failure" with "and takes a job no runner took as naming no defect of the work" | rewritten |
| the same section, "A job that no runner takes a second time is named in the report" | rewritten |
| `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the row of exit 1, "reads the named checks' logs and repairs the work" | rewritten |
| the same row, "for a check whose line says that no runner took its job" | stands: `agentic pr-wait` prints that line only under `Rerun wait`, where the repository's own workflow reruns the job |
| the same section, "a cancelled check whose job no runner took counts as pending" | stands: it is `Rerun wait`'s hold, which does not change |
| `tests/text/test_ci_is_dispatched_before_the_inspector.py`, "a job no runner took as naming no defect of the work" | rewritten with the sentence it pins, or kept where that wording stays |
| `tests/text/test_the_settings_have_a_front_door.py`, "no runner took its job" | stands: it pins the part of the exit 1 row that stays |
| `templates/setup/config.md` *Each key's choices* and *Rerun wait*, the statements on a job no runner took | stands: they describe what the wait does under the key, and their three values are H2's |
| `docs/running/what-a-script-gates.md`, the rows of `agentic pr-wait` and `agentic pr-merge` | stands: neither command changes |
| `skills/code-review/scripts/pr_wait.py`, `skills/code-review/scripts/pr_merge.py` and `skills/code-review/scripts/unstarted_job.py`, the docstrings and the message on a job no runner took | stands: none of the three changes, and none says what the orchestrator does |
| `tests/skills/test_pr_wait.py`, `tests/skills/test_pr_merge.py` and `tests/skills/test_unstarted_job.py`, the cases on such a job | stands: the code they hold does not change |

### R3 What answers a red required check

*Scope* item 4 and the row of `## Rule changes`.

```
git grep -n -i -E 'red is answered|turns it green|required check' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "A required check that is red is answered by the commit that turns it green." | rewritten |
| the same section, "Ruleset", the table's head with "Required checks" | stands: the ruleset requires what it did |
| `.github/workflows/test.yml`, "GitHub counts a skipped required check as passed" | stands: it is about a skipped check |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the two statements on a skipped required check | stands: as the row above |
| `docs/checks/the-fold.md` and `lib/gitcmd.py`, "already answered is answered" | stands: neither is about a check |

## Removes

- nothing
  why: the work adds one line to a script and one read before a log. The read replaces the opening of a log for this state, and the sentences it changes are rewritten in place. No gate, hook or key is added, so none has to go in return.

Framed 2026-12-22 by framer, before the build.
