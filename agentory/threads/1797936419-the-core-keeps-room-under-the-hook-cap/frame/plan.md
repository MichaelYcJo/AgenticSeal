# Implementation Plan: the core keeps room under the hook cap

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Move the core's account of how the settle improves the guidance into the settle's step 5 | A session that improves the guidance outside a settle no longer reads how in the core. The core still says the guidance improves from the record, and step 5 names the owner's command | chosen: it is the one passage of the core that a single party acts on at a single step whose file is already open (`frame/grounding.md` F4), and it leaves 277 characters of room (F6), more than any growth of F5 but two. `frame/questions.md` Q1 holds the owner's choice |
| Keep the sentence "The guidance improves from that record, not from memory." in the core | It costs 56 characters of the room | chosen: `docs/releasing/release-checklist.md` and `skills/settle/SKILL.md` cite the core for it, and it tells every party why a judgment is written down |
| Add no case that holds the room of S1, beside the one that holds the cap | The room is used up by later changes and nobody is told before the cap | chosen: a case below the cap would be a lower cap, which refuses the sentences the room is for |
| The wording of step 5's new sentences, and the test file that holds the new case | A reader could look for the text in another place | left to the build: no other person, program or later phase breaks on either way, since the case holds each of the four parts wherever in the step it stands |
| A further statement of R1's fact that the search did not print | A copy outside the search keeps the old account | left to the build: the proofer stands on it, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The core loses the passage only a settle acts on, the settle's own step states it, and the core stands about 270 characters further under the harness's cap. *Scope* items 1 to 3; R1 | `bin/test tests/lib/test_core.py tests/hooks/test_core_start.py -q`; `bin/test tests/text tests/behaviour -q`; `bin/test tests/skills/test_settle.py tests/skills/test_payload_meter.py -q`; and the command of the `Fast checks` key. The new case is seen red against the two files as they stood. The issue's *Done when* 1, the measure on the issue, is the orchestrator's post, since no agent posts. *Done when* 2 is what the tree's core makes the hook print. Its run on the real path is `hooks/core-start.py` of the tree, run with `CLAUDE_PLUGIN_ROOT` set to the worktree and a payload whose `cwd` is the worktree: its first line opens `AICD core from`. The builder runs it, and reads the length S1 asks for. S4's run needs an installed plugin at another root, so the builder makes it with the installed plugin's `hooks/core-start.py` and that plugin's root. The settle after the release first applies step 5's text, and the settling session takes that act; until then the new case holds the rule | c832b06f1 |

## Overlap with the release

Read on 2026-12-22 from each issue by `gh issue view <N>`. Neither item had a committed frame on that date.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2133 | No file for certain. Its issue asks a measure first, and a rule it then changes may be one the core states or may add a sentence to `skills/core/SKILL.md`, which `tests/lib/test_core.py` holds under the cap | #2134 | This is the smaller diff and waits on no measure, and a sentence #2133 adds to the core then has room, where at `ea3793464` it would have 7 characters |

#2135 changes the CI workflow and the orchestrator's CI step in `skills/implement/orchestration.md` or the file that step names. It does not meet this work, so either may merge first.

## Operational impact

No migration, environment variable or dependency. Every session in a repository with an `agentory/` root and every spawned agent holds 270 characters less of the core.

- **Failure direction.** No gate changes. The case on the cap refuses what it refused before.
- **Prompt budget.** None.
- **Platforms not tested.** The work changes text and one case that reads it, and no code that depends on a platform.
- **What it removes.** `frame/design.md` `## Removes`.

This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-22 | Which prefix the pull request's title takes: `fix:`. | A session whose plugin root is long, or the next sentence added to the core, made the hook print no core; the change gives the core room again and moves a rule to the step that uses it, a correction of existing behaviour rather than a new one. | `skills/commit-pr-convention/SKILL.md` |
