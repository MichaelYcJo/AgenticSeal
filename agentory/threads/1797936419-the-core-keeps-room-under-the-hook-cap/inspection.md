# Inspection: 1797936419-the-core-keeps-room-under-the-hook-cap

`<clone>` is a clone of the branch at a26b170df in the inspector's scratch directory, holding a copy of the worktree's `.venv`, `<installed>` is the root of the installed 0.69.0 plugin, and `<case>` is `.venv/bin/python -m pytest tests/text/test_settle_reads_before_it_removes.py -q -p no:cacheprovider -k how_the_guidance`, run in `<clone>`. The clone's `git status --porcelain` printed nothing before the runs and nothing after them.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new case is red against the core and the settle's file as they stood | `trail/phases/phase-1.md` *What this phase found* | `<case>` with both files as ea3793464 holds them, then at HEAD | holds: 1 failed, on the end of the core's paragraph; at HEAD 1 passed |
| The case's step 5 assertions fail on their own | `trail/phases/phase-1.md` *What this phase found* | `<case>` with `skills/settle/SKILL.md` alone as ea3793464 holds it | holds: 1 failed, on "read each kind of judgment there against what it cost and what it caught" |
| The hook's output stands 278 characters under the cap at a plugin root of 200 characters | `trail/phases/phase-1.md` *What this phase found*; `changelog.md` *Changed* | `core.whole` over the core of ea3793464 and of HEAD, at a root of `lib/core.py#ROOT_ROOM` characters | holds: 9,992 at ea3793464 and 9,722 at HEAD, 278 under `lib/core.py#CAP` |
| The hook prints the core to a session in a clone of the plugin, from the tree's plugin and from the installed one | `trail/phases/phase-1.md` *What this phase found* | `hooks/core-start.py` with a payload whose `cwd` is `<clone>`, with `CLAUDE_PLUGIN_ROOT` set to `<clone>` and then to `<installed>` | holds: exit 0 both times, 9,641 and 9,799 characters, each opening `AICD core from` |
| The two largest growths of the core before the change are 398 and 376 characters, and every other one is 243 or less | the measure posted on the issue | the length of the core's text at each of the 26 newest commits to it as of ea3793464 | holds: 398, 376, 243, 187, 154 are the five largest |
| The removed account of how the settle improves the guidance is gone from the core, and no other file still gives it to the core | `frame/design.md` `## Removes`; `changelog.md` *Changed* | `git grep -n -i -E 'guidance improves\|improves from the\|cost and caught\|costing more than\|command run by the owner\|writes? a source\|judgment had\|A judgment stands on a\|made the judgments' -- . ':!agentory/threads'` | holds: the core ends at "not from memory", step 5 of the settle's procedure holds each part, and each citation of the core's paragraph cites a sentence it keeps. The search is a sample by its words |
| Round 1's finding 1, the place: step 5 sends a new source to a new section or document where no section answers the question | `trail/rounds/round-1.md` finding 1 | `<case>` with `skills/settle/SKILL.md` as e12a0845a holds it | holds: 1 failed, on the sentence that names the place; `skills/settle/SKILL.md:256-260` states it and the section it cites, *The index*, stands |
| Round 1's finding 1, the report: step 12 has the settle's pull request name each such source | `trail/rounds/round-1.md` finding 1 | `<case>` with step 12's new item alone taken out of HEAD's file | holds: 1 failed, on that item |
| The search round 1's close lists | `trail/rounds/round-1.md` finding 1, `answer:` | the finding's `git grep` at HEAD, and a second search over the tree for the places a settle writes to and what its pull request lists | holds: lines 256, 257, 342, 396 and 399 of `skills/settle/SKILL.md`, and no statement outside it that the fix contradicts |
| The fix's first judged clause: a case fails with the change taken out | `skills/implement/orchestration.md` *A small change* | the two runs of the finding's two rows above | holds: each of the two additions is held by its own assertion |
| The fix's second judged clause: no format another program reads is altered | `skills/implement/orchestration.md` *A small change* | `git diff e12a0845a..HEAD -- skills/settle/SKILL.md` | holds: it changes prose of steps 5 and 12 that a settling session reads, and no field, file format or message |
| At 41e2d4246 the hook's output still stands 278 characters under the cap, the room the owner's answer names | the `Answered` line below the first verdict block | `core.whole` over the core of 41e2d4246, at a root of `lib/core.py#ROOT_ROOM` characters | holds: 9,722 characters, 278 under `lib/core.py#CAP` |
| The commits after a26b170df change the work item's records alone, so the close of round 1's finding 1 stands as confirmed | the orchestrator's prompt | `git log --ignore-submodules=none --no-merges --name-only a26b170df..41e2d4246 ^ea3793464` | holds: one commit, touching `frame/questions.md` and `inspection.md` |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Asked 1, measure which paragraphs of the core a party acts on at the start and which only at a later step | the measure posted on the issue, one row per paragraph with who acts on it and when | holds |
| Asked 2, decide how the core keeps room | `skills/core/SKILL.md:87-88`, `skills/settle/SKILL.md:248-262` | holds: the first option of the three, text the start does not need moved to the step that uses it |
| *Done when* 1, the measure is posted on the issue | the issue's comment of 2026-12-22 | holds |
| *Done when* 2, the core has the room the owner sets, or the owner keeps the core as it stands | the owner's answer of 2026-12-22, on the line below the first verdict block and in the issue's comment of that day, and the core's 278 characters of room at 41e2d4246 | holds: the owner took the option the diff builds, and the room is the figure the answer names |

## Notes

No note.

```aicd
target: a26b170df against ea3793464
confirms: round-1#1
Verdict: undecided question: *Done when* 2 of #2134 asks for "the room the owner sets", and no answer of the owner sets one: is the 278 characters of room that moving the settle's passage out of the core gives, 8 on the same measure before it, the room the core should have? Answer yes to keep the change as built; or choose to move the records root's places out of the core too, about 600 characters more, or to print the core from two hooks, thousands of characters, or to keep the core as it stood (the options and their costs are Q1 of `frame/questions.md`). The rest of the audit found no reason to withhold.
```

Answered 2026-12-22 by the owner: yes, the change stays as built, on Q1's recommended option **Move the settle's passage**, so the core's room is the 278 characters that move gives.

```aicd
target: 41e2d4246 against ea3793464
confirms: round-1#1
Verdict: cleared
```
