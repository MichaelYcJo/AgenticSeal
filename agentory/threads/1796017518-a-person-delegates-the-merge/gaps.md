# Closing memo: 1796017518-a-person-delegates-the-merge

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator |
| `agentic pr-merge` against a real pull request: no case and no probe ran `gh pr merge`, and its answer at a merge queue or at a branch protection that refuses the squash was not seen. The read-only answers of `gh repo view`, `gh api …/compare` and `gh pr view` were read live on 2026-11-30 (`trail/phases/phase-1.md`) | the orchestrator, at the first delegated merge of a run, reading the command's line against the pull request's state on GitHub |
| `agentic pr-merge` on Linux and Windows. Phase 1 ran on macOS alone | the `tests` workflow's Linux and Windows legs at the pull request, read by the orchestrator |
| Question 3 put to a person through `AskUserQuestion`: no case and no probe of phase 2 put the batch, so how the harness shows question 3 beside question 1 in one call, and that a person reads its two answers as the table means them, was not seen | the orchestrator, at the next request whose pull requests go into a branch other than the default branch |

## Not done

nothing
