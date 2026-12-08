# Closing memo: 1796769424-pr-wait-ends-at-a-job-no-runner-took

## Not verified

| Item | Who must answer |
|---|---|
| The issue's first promise on the real path, the hold and then the answer from the repository's rerun: that `bin/agentic pr-wait <N>`, run on a pull request whose HEAD holds a job GitHub cancelled for want of a runner, in a repository that declares `Rerun wait` and reruns that job, holds the check and answers from the rerun. No party of the run can make such a job, so the cases of `tests/skills/test_pr_wait.py#Test_wait` that follow its comment on `Rerun wait` and those of `tests/skills/test_pr_merge.py#Test_reads` that follow its comment on `Rerun wait` stand in, each through a stub `gh` that answers the values of `frame/design.md` *Grounding* G4 | a person, who answers `frame/questions.md` Q1; until then its default, **Merge on the stand-in**, and a person writes `Rerun wait` in a repository that reruns and reads the wait at the next such job |
| The issue's second promise on the real path, today's answer where nothing is rerun: `<worktree>/bin/agentic pr-wait <N>` on this work item's own pull request, in this repository, which declares no key. It needs the open pull request, which the build's machine lacks | the orchestrator, which takes the run once the pull request opens, with the worktree's `bin/agentic` and not the installed release's, and closes this row (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| closed The suite, the repository-wide lint and the format check over the tree at the phase's last commit: the crafter ran the narrow set, `bin/test` over `tests/text`, `tests/behaviour`, `tests/lib`, `tests/skills/test_agentic.py`, `tests/skills/test_pr_wait.py`, `tests/skills/test_pr_merge.py` and `tests/skills/test_unstarted_job.py`, and `uvx ruff check` and `uvx ruff format --check` over `skills`, `lib` and `tests`, not the broad run | the orchestrator ran `bin/agentic gate --base release/next --record agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took` at `866399c7c`, the merge of `origin/release/next` at `040b6cc52` into the branch, against that base, committed in `042ac271e`: `BROAD GATE PASSED`, `suite ✓ 7380 passed · 23 skipped`, `chain ✓ exit 0` |

## Not done

- The key is not written in this repository's own `agentory/config.json`: this repository reruns nothing (`frame/design.md` *Grounding* G3), and `frame/design.md` *Scope* leaves it out.
- The sentences of `docs/running/what-a-script-gates.md` *The checks* stay as they are: the operations of `frame/design.md` `## Rule changes` state them, and the settle writes them.
- No annotation of a job is read, by `frame/plan.md` *Alternatives considered*, so a job cancelled while it was queued is held for the declared seconds as one no runner took.
- The further places outside the policy root that state what the wait reads or when it ends, beyond the files `frame/design.md` *Grounding* G15 lists, are named in `trail/phases/phase-1.md` under `## What this phase found`, with the command and what it did not reach.
