# Implementation Plan: 1795946399-hook-reads-its-own-worktree

## Technical context

The tree as read at `03c98e14`.

`hooks/ask-under-automation.py#main` calls `routing.open_declarations(payload["cwd"])` and keeps each pair whose `automation` reads `yes`, once per work item and branch. `open_declarations` runs `git worktree list --porcelain`, reads every listed worktree's root through `declarations`, and keeps a declaration whose branch any worktree has checked out. Failure scenario of the chosen approach, six months on: an orchestrator that stays in the main checkout and builds its work item in a linked worktree through `git -C` is not refused when it asks under `Automation` `yes`, and puts a question to a person who is not there. The rule still stands in `docs/running/the-run.md` *The run*, which the orchestrator read when it wrote `routing.md`; the hook no longer repeats it at that call.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Keep every worktree, and skip the items whose worktree another session has open | no record says which session holds a worktree, so the reading would be a guess | rejected (design *Scope*, Out) |
| Keep every worktree, and let the call through when the calling worktree's branch names no work item | a session on `main` starting a request is let through, but a session on its own item's branch in a worktree is still refused for every other worktree's run | rejected: it keeps the refusal #1690 observed for every session that has a work item of its own |
| Read the calling worktree alone | the failure scenario above | chosen (design G1) |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 5 | S1's case red at `03c98e14` and green after; `uv run --no-project tests/run_tests.py -q tests/lib/test_routing.py tests/hooks tests/behaviour tests/text`; `uvx ruff check` and `format --check` on the changed Python files | cf03588a |

## Overlap with the release

The release's other work items are #1689 on `fix/1689-clean-base-merge-keeps-inspection`, framed by a framer and not committed when read on 2026-11-29, and #1688 on `docs/1688-routing-for-a-persons-eye`, whose `routing.md` alone was committed then. #1688 changes `skills/implement/orchestration.md` *Under agentic*, and this work changes *What the answer writes* in the same file; the sections differ, so git merges them.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1688 | `skills/implement/orchestration.md`, different sections | #1690 | this item carries the version move, which the release's first pull request carries (`skills/implement/merge-order.md`) |

## Operational impact

This pull request carries the release's version move: phase 1's commit that adds `changelog.md` moves `.claude-plugin/plugin.json` to the version the release branch's name gives, read from `routing.md` *Why this way*'s base and the branch's name in `git branch -r`, as `docs/releasing/branch-and-release.md` *Cutting a release* states. A session in a worktree of its own is no longer refused for another worktree's `Automation` `yes` run.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-29 | Which prefix the pull request's title takes: `fix:`. | The hook refused a call it was written to let through: a session that runs no `Automation` `yes` work item was stopped for another session's run, which is a hook firing where it should not. | `skills/commit-pr-convention/SKILL.md`, its prefix table |
