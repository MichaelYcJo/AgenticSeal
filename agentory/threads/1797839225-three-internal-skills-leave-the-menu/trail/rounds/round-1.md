# Review round 1: 1797839225-three-internal-skills-leave-the-menu

```aicd
target: 378b4732b against a35a89a90
```

The round reviewed `a35a89a90..378b4732b` against issue #2075, read through `gh issue view 2075 --json body,comments` with the body as folded in place on 2026-12-21 (its comment 7905376427). The range holds the routing and frame commit `6555acab1`, the build commit `9bed714d9` and the phase close `378b4732b`. The round worked in the branch worktree, as its spawn prompt named it, and ran nothing there but reads and searches. No round ran before this one, so no fact is carried. The repository declares no `agentory/parity.json`, so no parity comparison applies. The diff touches no seam of the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names them: it adds one frontmatter key to three skills and one case, removes no assertion and splits no module, so the round broke nothing.

## Findings

This round found no defect.

## Confirmations

What matched: the change does what the issue asks. *Asked* 1: `skills/writing-style/SKILL.md:13`, `skills/commit-pr-convention/SKILL.md:10` and `skills/verify/SKILL.md:9` each hold `user-invocable: false` as a top-level key inside the frontmatter, above its closing `---` (read). *Asked* 2: the case `test_the_skills_only_the_parties_open_stay_out_of_the_menu_and_loadable` (`tests/behaviour/test_chain_hooks_hardening.py:463`) reads the frontmatter of each of the three, up to the first `\n---\n`, and fails where `user-invocable: false` is missing or where `disable-model-invocation: true` stands (read). *Asked* 3: the diff leaves `implement`, `code-review` and `settle` unchanged, and `git grep -n -E 'user-invocable|disable-model-invocation' -- skills/*/SKILL.md` prints only the three, `core` and `agent-contract` for the first key, and `config`, `update` and `parity-setup` for the second (executed). *Done when* 1 and 2 are what the harness does with the key, and their runs are S1 and S2, which this round did not take (`## Not judged`).

What matched: what worked before still works. No shipped text sends a person to type one of the three. `git grep -n -E '/agentic:[a-z-]+' -- ':!agentory'` prints only `config`, `update` and `parity-setup` (executed). No script of the plugin reads `user-invocable`: `git grep -n -E 'disable-model-invocation|user.invocable' -- lib skills/*/scripts bin hooks .claude-plugin` prints nothing (executed). `skill_groups` (`tests/behaviour/test_chain_hooks_hardening.py:416`) splits the skills by the agents' `skills:` lists and by `disable-model-invocation: true` alone, so the three stay in the on-demand group, which the *Skills* row of `README.md:312` and of `README.ko.md:312` lists. The agents open each of the three by its path, and an agent's definition preloads only `core` and `agent-contract`, so no frontmatter key changes what reaches an agent (read). The README *Commands* list (`README.md:531`) names no one of the three (read).

What matched: the tests protect the change. The case's first assertion fails at `a35a89a90`, where each of the three frontmatters held `name` and `description` alone, and its second fails on a frontmatter that also holds `disable-model-invocation: true` (read). The build's mutation claim in `trail/phases/phase-1.md` agrees with that reading. No other case covers the three: the contract's case (`tests/text/test_the_agent_contract_holds_the_universal_rules.py:161`) reads the contract alone, and `test_no_preloaded_skill_carries_the_flag_that_blocks_its_preload` reads the preloaded skills, which the three are not (read). `agentic layout --pairs` names no pair for `tests/behaviour/test_chain_hooks_hardening.py` (executed).

The case's docstring (`tests/behaviour/test_chain_hooks_hardening.py:466`) cites `docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.md` for "leaves the model's load". That record measured the preload into a spawned agent. The session's own listing with `user-invocable: false` is the control run of `docs/experiments/2026-11-28-disable-model-invocation-blocks-preload.md` (its facts 2 and 3). The docstring pins nothing and no party reads it at a step, so the round opens no finding for it.

## Nits

| What differs | Location |
|---|---|
| The first *Grounding* row credits `docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.md` with "keeps a skill out of the `/` menu and leaves its model invocation". That record measured the preload into a spawned agent, and its *What it did not establish* says it did not measure the menu. The session's listing with `user-invocable: false` is the control run of `docs/experiments/2026-11-28-disable-model-invocation-blocks-preload.md` (facts 2 and 3). No record measured the menu. S1 and S2 read both on the real path, so no reader acts wrongly on the row. | `agentory/threads/1797839225-three-internal-skills-leave-the-menu/frame/design.md` *Grounding* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a session with this branch as the plugin lists none of the three among its slash commands and still loads each through a Skill call, *Done when* 1 and 2. The harness decides both from the key, and no case can read it. The rows S1 and S2 of `gaps.md` `## Not verified` name the orchestrator after `before the preflight`, as the phase's *Verified by* cell gives the runs. | `skills/writing-style/SKILL.md:13`, `skills/commit-pr-convention/SKILL.md:10`, `skills/verify/SKILL.md:9` | the orchestrator |
| The full suite, the repository-wide lint and the typecheck. The records claim no broad run, and the phase record names the narrow runs and the `Fast checks` command alone, so the suite stands `unverified`. | `agentory/threads/1797839225-three-internal-skills-leave-the-menu/trail/phases/phase-1.md` | the orchestrator |

Nothing of this round stays open. What comes due is the orchestrator's runs S1 and S2 on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `git grep -n -E 'user-invocable\|disable-model-invocation' -- skills/*/SKILL.md` | `user-invocable: false` in `agent-contract`, `commit-pr-convention`, `core`, `verify` and `writing-style`; `disable-model-invocation: true` in `config`, `update` and `parity-setup` |
| `git grep -n -E '/agentic:[a-z-]+' -- ':!agentory'` | only `/agentic:config`, `/agentic:update` and `/agentic:parity-setup` |
| `git grep -n -E 'disable-model-invocation\|user.invocable\|frontmatter' -- lib skills/*/scripts bin hooks .claude-plugin` | no line reads either key; the frontmatter readers in `lib/core.py` and `skills/verify/scripts/payload_meter.py` read the core's body and an agent's `name:` and `skills:` |
| `bin/agentic layout --pairs` | exit 0; no pair names `tests/behaviour/test_chain_hooks_hardening.py` or the three skills |
