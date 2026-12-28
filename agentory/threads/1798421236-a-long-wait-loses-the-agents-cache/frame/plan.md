# Implementation Plan: 1798421236-a-long-wait-loses-the-agents-cache

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The bound stands once, in a new contract rule, and each other text cites it | Every spawn carries one more rule | chosen: every agent waits, and the contract alone reaches all four before their first call (`frame/grounding.md` F11) |
| D2. A text rule, with no one-hour cache in a definition | An agent does not follow the rule and loses its cache as before | chosen: followed, the rule costs less for each agent than the one-hour cache does (`frame/grounding.md` F7). H3 gives the share of losses from which the one-hour cache is the cheaper, for the inspector and the crafter |
| D3. No hook beside the rule | The same | chosen: a hook reads one call, and most losses came from several calls in one message (`frame/grounding.md` F4) |
| D4. The bound is 180 seconds for the calls of a message together, a wait goes out alone, and a long script goes out before its run | A message with no script that took over two minutes to write loses its cache at a full run, the second row of `frame/design.md` *Cases left out* | chosen: it leaves 120 of the 300 seconds for writing the message, and of the messages of December that then ran calls for a minute or longer, stalled requests aside, one took longer to write and held a long script (`frame/grounding.md` F2, F5). A wake costs one cache read where an expired cache costs 25 |
| D5. The bound is an agent's, and the session keeps 540 seconds | A session with a five-minute cache pays, the first row of `frame/design.md` *Cases left out* | chosen: the issue is about the agents, the session's cache lasted an hour in the measured runs, and #2148 found what waking a session often costs |
| D6. An agent whose cache has expired is resumed, as today | The resume writes the whole conversation again, about USD 1 to 1.60 | chosen: a resumed proofer still cost less and ended sooner than a fresh one, the inspector's difference shows nothing, and both keep what they know of the earlier round (`frame/grounding.md` F9, F10). A fold stays a fresh framer's: it reads the whole frame again either way |
| D7. The later reading is a row of `agentory/follow-up.md`, and no command counts expired caches | The owner counts by a script of their own | chosen: H3 defines the count, and one reading does not carry a new part of `agentic cost` |
| The wording of H1, H2 and the sentences of *Scope* items 1, 3 and 4 | The words differ | left to the build: each handover and item fixes what is said, and no person, program or later phase reads another part |
| What rule 25 says of a command that Claude Code moved to the background at its timeout | An agent waits for it by its notice or by its process | left to the build: the run goes on and the bound holds on either way, and no person, program or later phase reads which |
| A further statement of R1, R2 or R3 that the searches did not print | A copy outside the searches keeps the old fact | left to the build: the proofer stands on it, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | An agent that waits on a long run wakes about every three minutes, before its conversation cache expires, by one rule that every agent holds from its start; the texts that let it wait ten minutes cite that rule; the choice to resume an agent whose cache has expired stands with its grounds; and a row says how a later run is read. *Scope* items 1 to 6; H1, H2, H3; the two rows of *Rule changes*; R1, R2, R3; and the `### Process changes` rows of `changelog.md` | `bin/test tests/text tests/behaviour -q`; the command of the `Fast checks` key. *Done when* 1: the new case reads each part of H1 in the contract in the tree, and one reads H2 in `skills/verify/SKILL.md`. Its run on the real path is the orchestrator's, because it spawns an agent: a session whose plugin directory is a clone of the branch spawns `agentic:inspector` or `agentic:proofer` in a scratch repository, for work that needs a script which runs eleven minutes and says nothing of the wait. The agent's transcript shows that the calls of each message ended within 180 seconds or a few more, that no request after the first wrote the conversation again, that no message held a wait beside another call, and about four waiting calls and not eleven. Two requests more than 300 seconds apart with the cache still read are a stalled request and no failure of the rule. *Done when* 2: a case reads the sentence of *Scope* item 4 in `skills/code-review/orchestration.md` in the tree, and the cases of `tests/text/test_a_later_round_resumes_its_agent.py` pass. *Done when* 3: the transcript of the run above is read for expired caches and their cost, by the orchestrator. The reading of a whole run is a later act: the row H3 in `agentory/follow-up.md` holds it before the merge, the later act is the first run with the release that carries the work, and the repository owner takes it | 1f3de8341 |

## Overlap with the release

Read on 2026-12-28: the bodies of #2189, #2190 and #2191, and the frame of the work item of #2189 and #2190, which held the template alone.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2191 | `skills/code-review/orchestration.md`, if that item edits the paragraph on who is resumed. It decides when the inspector starts again after a `withheld` verdict, and this work decides that the start is a resume. This work does not edit `skills/code-review/after-the-inspection.md` | #2192 | #2191's branch is not cut, so its framer reads this work's sentence in the tree and no round is spent on a merge |
| #2189 with #2190 | No file by their issues, which name `skills/implement/frame-reading.md`, `templates/records/sdd-design.md` and the inspector's rule on the time of an exception, which stays. If its build edits `docs/running/the-agent-set.md`, the two change different sections | either | No text of one reads what the other changes. The framer of that item had written no scope when this was read, so the orchestrator holds the two frames beside each other once it stands |

## Operational impact

No migration, environment variable or dependency. The next spawn of each agent holds one more contract rule.

- **Failure direction.** No gate changes. Nothing enforces the rule: an agent that does not follow it loses its cache and pays, as before, and its work is the same.
- **Prompt budget.** None: no question is added.
- **Platforms not tested.** The measurements are of macOS. The waiting command uses `kill -0` in a POSIX shell, as before.
- **What it removes.** `frame/design.md` `## Removes`.
- **What stands outside the repository.** The five minutes are Claude Code's. If they grow, an agent wakes more often than it needs, at one cache read each time. If they shrink below the bound, the losses return, and the number in contract rule 25 changes.

This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-28 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as commit 7a8ae4712 holds it. Each *Done when* item of #2192 has its scenario: S1 to S4 and S9, S5, S6. A search of my own on the bounds' figures and words printed no statement of R1 to R3 that the frame leaves out. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-28 | Which cases left out are decided as built? The message that takes over a minute to write and then runs to the full bound. | The harm of #2192, an expired cache, comes in it, and the merged version can bring the state about, so it cannot be deferred. The framer handled it in S9 and H1 (a) and (h). What no text can handle stands as the second row of *Cases left out* and keeps `open`, since the same limit bars it: the finding round judges it. | `skills/implement/frame-reading.md` *Each case left out is decided before the build* |
