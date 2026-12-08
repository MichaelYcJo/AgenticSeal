# Routing: 1796695983-path-names-records-under-the-git-directory

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | the session |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1857-path-names-records-under-the-git-directory |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.52.0`. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `the session`**: #1857 fixes the change at its coordinate, `skills/code-review/scripts/run_path.py#_checkout`, and names the order its two tests take, so no design choice is left open.
- **Implementation `crafter`**: the owner asked on 2026-12-03 that a small diff go to a Sonnet crafter rather than to the session.
- **Review `straight to the PR`**: the change is small by `skills/implement/orchestration.md` *A small change*: it changes one file outside its tests by fewer than 50 lines, a case that asserts the reason fails with it taken out, and the line it changes is a stderr note that only the tests and a person read.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description orders #1856 before #1857, since both change `run_path.py`; #1856 merged into `release/next` at `67e233130`, which this branch starts from. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states.
