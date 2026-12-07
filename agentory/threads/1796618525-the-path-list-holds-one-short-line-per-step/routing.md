# Routing: 1796618525-the-path-list-holds-one-short-line-per-step

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1873-the-path-list-holds-one-short-line-per-step |

Answered 2026-12-07 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-07, and approved the release number 0.51.5 in the same batch; the milestone `release: 0.51.5` was opened on that answer and #1873 moved into it. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1873 changes a rule that more than one document states, the form of a row of `frame/questions.md` (its template and the framer's text) and the list `agentic path` and `agentic pr-body` draw under `## Path of the work item`, and it leaves open where a question's summary is written in that form.
- **Implementation `crafter`**: the change spans the path renderer, the pull request body's check, a template, an agent definition and their cases, too large for the orchestrator to build while it holds the run.
- **Review `through the review chain`**: the change alters a format another program reads, the row of `frame/questions.md` that `agentic path` and `agentic pr-body` parse, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The release branch holds no other work item of this release when this one starts, and the version moves at the release in a pull request of its own, as the release branch's history shows, so this work item leaves the version alone.
