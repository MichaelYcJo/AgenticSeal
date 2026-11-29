# Routing: 1795946400-clean-base-merge-keeps-inspection

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Branch | fix/1689-clean-base-merge-keeps-inspection |

Answered 2026-11-29 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-29 for #1688 and #1689, so the orchestrator chose each row under `skills/implement/orchestration.md` *Under agentic*. Read on 2026-11-29 at `03c98e14`: the issue's first *Done when* line already holds in this repository's check, since `skills/code-review/scripts/chain_check.py#follows` lists the branch's commits with `--no-merges` and leaves the base's own commits out, which `tests/skills/test_chain_check.py` `test_reads_the_branchs_own_commits_across_a_merge_of_the_base` pins. What still costs an inspection for a merge that brings only the base's commits is guidance: `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **A merge after the inspector's verdict owes `agentic pr-body` on the body file and the inspector again**. Whether the check, as the issue's third line names it, or the guidance should hold the issue's second line, a merge's own resolution, is a design choice to weigh against what each costs here, and the rule stands in several documents (that section, `skills/core/SKILL.md`'s invariant table, `agents/inspector.md`), so a framer draws the frame. The session builds it, since the change is expected to be a few paragraphs and at most one arm of the check. A defect would show as an inspection skipped where a resolution changed code, so the review chain reads it. Every question the orchestrator foresees has a default the tree or the framer gives, so `Automation` reads `yes`.

The issue's *Done when* names `pr-check/skills/code-review/scripts/chain_check.py` and its pinned copies, which are another repository's paths; this repository's check is `skills/code-review/scripts/chain_check.py`, with no pinned copy.

The base is the release branch of the patch milestone `release: 0.42.1`, cut from `main` on 2026-11-29 for this request. The release holds two other work items of this request, #1690 and #1688. The item that carries the version move merges first, and the order of the rest is `skills/implement/merge-order.md`'s.
