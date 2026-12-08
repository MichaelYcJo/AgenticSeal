# Closing memo: 1796702509-a-failed-git-in-follows-is-not-read

## Not verified

| Item | Who must answer |
|---|---|
| closed by the orchestrator's `agentic gate` at `8ec68799b` against `60534c859`: 7225 passed, 22 skipped, chain check exit 0 (`trail/gate.md`). The broad gate: the full suite, the repository-wide lint and the typecheck at the phase's HEAD | The orchestrator, who runs `agentic gate` after the build and any review rounds (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The operations of `frame/design.md` `## Rule changes` against the policy root: phase 1 edits no file of `docs/` | The proofer of the round after the phase reads each against `docs/forms/the-inspection.md` and `docs/running/what-a-script-gates.md`; the settle after the release that carries this work writes them |
| `agentic pr-merge`'s refusal at exit 1 for the inspection arm's new problem, through `gh` on a real pull request: the build ran the arm's problem through `chain_check.py` and the command's existing case in `tests/skills/test_pr_merge.py`, and no run of `agentic pr-merge` on a pull request | The orchestrator, who takes `agentic pr-merge` once the work item is cleared (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| A git other than the one of the build's machine: the exits `merge-base --is-ancestor` and `rev-parse --verify --quiet` give for no answer were read from the cases that stand in for git (`exiting`), and from git 2.50.1 for G2 of the frame, and no older git ran | The orchestrator, through the pull request's CI, whose runners carry a newer git than `lib/gitcmd.py#OLDEST` |

## Not done

Nothing of *Scope* items 1 to 6 was left. Item 7 is the settle's, as the second row above says.
