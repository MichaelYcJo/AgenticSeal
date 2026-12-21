# Design: 1797839225-three-internal-skills-leave-the-menu

## Grounding

The tree as read at `a35a89a90`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/experiments/2026-11-28-disable-model-invocation-blocks-preload.md` | its control run measured that `user-invocable: false` leaves a skill in the session's listing and its body whole, so the session still loads each of the three (*Scope* item 1, S2); its flagged run measured that `disable-model-invocation: true` blocks the load, so the case of *Scope* item 2 refuses it on the three. No record measured the `/` menu, which S1 reads on the real path |

- (read) The frontmatter of `skills/writing-style/SKILL.md`, `skills/commit-pr-convention/SKILL.md` and `skills/verify/SKILL.md` holds `name` and `description` alone; `skills/core/SKILL.md` and `skills/agent-contract/SKILL.md` carry `user-invocable: false`.
- (executed) `grep -n -A8 '^skills:' agents/*.md`: every definition under `agents/` lists `core` and `agent-contract` and no other skill. An agent opens each of the three by its path at the step its definition names (`agents/crafter.md` steps 5, 7, 8; `agents/proofer.md` step 7; `agents/framer.md` step 4; `agents/inspector.md`), which no frontmatter changes. #2075's body said otherwise and was folded in place on 2026-12-21 (its comment 7905376427).
- (read) `tests/behaviour/test_chain_hooks_hardening.py#skill_groups` splits the skills by `disable-model-invocation: true` and by the agents' `skills:` lists, and `#test_the_skills_row_lists_the_on_demand_skills` holds the README's on-demand sentence to that split. `user-invocable: false` is no term of the split, so the three stay on-demand and the README rows of `README.md` and `README.ko.md` *Skills* stay true.
- (read) `tests/text/test_the_agent_contract_holds_the_universal_rules.py#test_the_contract_is_a_skill_that_preloads_and_is_not_a_command` pins the contract's `user-invocable: false`.

## Scope

In:

1. `skills/writing-style/SKILL.md`, `skills/commit-pr-convention/SKILL.md` and `skills/verify/SKILL.md` each gain `user-invocable: false` in their frontmatter, as `skills/core/SKILL.md` carries it (S1, S2).
2. A case reads the frontmatter of each of the three and fails where it does not hold `user-invocable: false` or where it holds `disable-model-invocation: true` (S3).

Out:

- `implement`, `code-review`, `settle`, `legacy-parity`, `config`, `update` and `parity-setup` stay as they are: a person's request reaches each (the issue's *Asked* 3).
- The README's *Skills* rows: the three stay skills a session loads on its own, which the rows say.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the menu | Given a headless session with this worktree as the plugin, its list of slash commands holds `agentic:config` and no `agentic:writing-style`, `agentic:commit-pr-convention` or `agentic:verify` | the session's init event, the orchestrator's run |
| S2 the model's load | In the same kind of session, a Skill call on each of the three loads its body | the session's transcript, the orchestrator's run |
| S3 the flag that would block it | A frontmatter of the three without `user-invocable: false`, or with `disable-model-invocation: true`, fails the case | the case, shown red against each of the two |

## User flow

The work changes no flow a user follows: a person never ran the three, and the commands a person runs stay listed.

## Data & interfaces

The work has no handover: one phase, and the field is the harness's.

## Rule changes

- nothing
  why: no document of the policy root states which skills the `/` menu lists.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | |

Framed 2026-12-21 by the session, before the build.
