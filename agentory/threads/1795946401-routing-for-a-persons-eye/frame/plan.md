# Implementation Plan: 1795946401-routing-for-a-persons-eye

## Technical context

The tree as read at `03c98e14`.

*Under agentic* weighs `direct` on the change's size, what it touches, whether a gate, a hook or a check script is among it, and how a defect would show, and gives each row a criterion. None of them asks who says the work is done, so a change whose done is a person's taste reads, on those four, as a change to text a person reads, and takes a work item and its rounds. Failure scenario of the chosen approach, six months on: an orchestrator reads "a person's eye" for any text a person reads, and routes a rule an agent reads `direct`, a change whose defect shows only as an agent misreading it later. The fourth signal still sends such a change to a work item, and the paragraph names design, copy and tone as what a person's eye decides.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A new rung on the ladder of *Orchestrator: when a work item is required* for work judged by taste | the ladder sorts by behaviour, and under `agentic` it is one signal and not a bound, so a rung would not change the route `agentic` takes | rejected |
| Grounds in *Under agentic* | the failure scenario above | chosen (design G1) |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 and 2 | `uv run --no-project tests/run_tests.py -q tests/text tests/behaviour` | ac57bd1c |

## Overlap with the release

The release's other work items are #1690 on `fix/1690-hook-reads-its-own-worktree`, whose frame was committed at `cad9a240` on 2026-11-29, and #1689 on `fix/1689-clean-base-merge-keeps-inspection`, being framed by a framer then. #1690 changes `skills/implement/orchestration.md` *What the answer writes*, and this work changes *Under agentic* in the same file; the sections differ, so git merges them. #1689's `routing.md` *Why this way*, committed on 2026-11-29, names `skills/code-review/orchestration.md` as the guidance it weighs, a file this work does not change.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1690 | `skills/implement/orchestration.md`, different sections | #1690 | #1690 carries the version move, which the release's first pull request carries (`skills/implement/merge-order.md`) |

## Operational impact

None: the change adds grounds an orchestrator weighs, and no command, record or check changes. This work item carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-29 | Which prefix the pull request's title takes: `fix:`. | *Under agentic* opens with the rule that the orchestrator turns off every party an item does not need, and its signals gave no ground to turn off the rounds for work whose done is a person's eye, which they do not converge on; the text is one an orchestrator acts on, so `docs:` does not fit. | `skills/commit-pr-convention/SKILL.md`, its prefix table |
