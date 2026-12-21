# Implementation Plan: 1797839225-three-internal-skills-leave-the-menu

## Technical context

The tree as read at `a35a89a90`.

The work builds on the frontmatter of the three skills and the cases of `tests/behaviour/test_chain_hooks_hardening.py`; its assumptions are the rows of `frame/design.md` *Grounding*.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. `user-invocable: false` on the three | | chosen: the field the harness reads for the menu, measured to leave the model's load |
| A1a. `disable-model-invocation: true` | the session no longer loads the three when the work calls for them | rejected |
| The file the case of *Scope* item 2 stands in | | left to the build: only this repository's suite runs it, so no other program and no later phase breaks on either file |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The three skills only the parties open leave the person's slash menu, and a case keeps them loadable. *Scope* items 1 and 2 | `bin/test <the test file the case stands in> tests/behaviour/test_chain_hooks_hardening.py tests/text/test_the_agent_contract_holds_the_universal_rules.py -q`, and the `Fast checks` command of `agentory/config.json`. *Done when* 1 and 2 are what the harness does with the field, so their runs on the real path are S1 and S2: headless `claude -p` sessions with this worktree as the plugin, which the orchestrator takes because the run starts a session | `9bed714d9` |

## Overlap with the release

Read on 2026-12-21: #2069 (frame committed), #2073 and #2082 (framing) change none of the three skills' frontmatter and none of `tests/behaviour/test_chain_hooks_hardening.py`, and none meets this work.

## Operational impact

- A person who typed `/agentic:writing-style`, `/agentic:commit-pr-convention` or `/agentic:verify` no longer finds them in the menu; a session still loads each when the work calls for it.
- **The version.** This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | Which prefix the pull request's title takes: `feat:`. | The change alters what a person meets: three commands leave the `/agentic:` menu, which is a behaviour of the plugin a person sees, and no defect of an earlier release is fixed. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
