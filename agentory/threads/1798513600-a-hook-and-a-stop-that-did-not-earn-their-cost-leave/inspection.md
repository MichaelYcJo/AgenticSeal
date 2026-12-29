# Inspection: 1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave

## Claims re-run

Each run stood in a clone at the audited commit; `<scratch>` is the inspector's scratch directory.

| Claim | Source | Command | Result |
|---|---|---|---|
| `agentic replace` gives the same output, exit code and edited record as at the base | `trail/phases/phase-1.md` *S2, the command at the base and at HEAD* | `python3 <scratch>/s2.py <scratch>`, a script of the inspector's that runs `skills/implement/scripts/record_replace.py` of a clone at `b88e0a926` and of one at `e2fcd7dd1` over ten sets of records: copies left, no copy, two places, a `trail/` file, `inspection.md`, more places than the limit, a deletion, an insertion, an absent text, equal texts | holds: stdout, stderr, exit code and the record are equal in each set |
| The hook's registration and the rewritten sentence of `decisions-after-the-frame.md` were seen red | `trail/phases/phase-1.md` *Mutation table* | the recorded `bin/agentic red --from 1f0d8d2af` command | holds: red, both named cases fail, the text case on the `agentic replace` sentence |
| The new sentence of the policy root and the changed section order were seen red | `trail/phases/phase-2.md` *Departures, gaps and choices* | the recorded `bin/agentic red --from 72e64fa1f` command | holds: red, the case on a gap and a handover and the case on the class section fail |
| A break of `lib/stale_copies.py` turns a case that stays red | `trail/phases/phase-1.md` *Mutation table* | `bin/agentic mutate lib/stale_copies.py` with 14 pairs: the absolute check, the linked root, the marker, the linked path, `threads/` as a link, `trail/`, a linked record, a cut word before and after, each half of the floor, the second occurrence in one record, the limit, the cut of a long span; under `bin/test tests/lib/test_stale_copies.py -x -q -p no:xdist` | holds: 14 red, 0 SURVIVED |
| The order of the places was seen red | `trail/phases/phase-1.md` *Mutation table* | the recorded `bin/agentic mutate` command with `reverse=True` | holds: red |
| The calls of `agentic replace` into the look are held | `trail/phases/phase-1.md` *Mutation table* | `bin/agentic mutate skills/implement/scripts/record_replace.py` with 3 pairs, the `places`, `records` and `context` calls taken out, under `bin/test tests/skills/test_record_replace.py -x -q -p no:xdist` | holds: 3 red, 0 SURVIVED |
| The case on a changed quote was seen red | `trail/phases/phase-1.md` *Mutation table* | the recorded `bin/agentic mutate skills/code-review/pr-first-part.md` command | holds: red |
| Nothing of `## Removes` stands | `frame/design.md` `## Removes` | the searches R1 and R2 of `frame/design.md`; `git ls-files`; `git grep -n 'def located\|names_the_places_the_hook_names' -- lib tests`; and a search of each tracked file with its line breaks joined, for words of the hook, the wait and the unit fold, outside `agentory/threads/` and `docs/experiments/`. A sample | holds: no file, function, case or sentence of them stands. `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md` names the hook in a dated measurement |
| The fix of `round-1#1` | `trail/rounds/round-1.md` finding 1 | `git diff 627489e70..HEAD -- agentory/threads/<item>/`, read against #2205's *Limits* and the body of #2208 | holds: `changelog.md` and `frame/design.md` give 8 as a lower bound and say what was counted |
| The fix of `round-1#2` | `trail/rounds/round-1.md` finding 2 | the same diff, read against `agents/inspector.md` *Rules* | holds: `changelog.md` and `frame/plan.md` name the writer's search and the round, and no inspector |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| #2208 decided: the hook leaves with its entry, its tests and every statement of it | `hooks/edit-leaves-copies.py`, `hooks/hooks.json`, `tests/hooks/test_edit_leaves_copies.py`, `README.md`, `README.ko.md`, `SECURITY.md`, `CONTRIBUTING.md`, `docs/running/what-a-script-gates.md`, `skills/code-review/pr-first-part.md`, `skills/implement/decisions-after-the-frame.md` | holds |
| #2208 decided: `agentic replace` keeps naming the places, and `lib/stale_copies.py` stays with what it uses | `lib/stale_copies.py`, where `located` alone went; `skills/implement/scripts/record_replace.py`, whose docstring alone changed | holds |
| #2208 decided: nothing takes the hook's place | the whole diff | holds: no mechanism is added |
| #2208 done when: an `Edit` of a record prints no note and no `PostToolUse` hook is registered | `hooks/hooks.json` | holds: `Stop`, `SessionStart` and `PreToolUse` are its events |
| #2208 done when: `agentic replace` prints what it printed before | the first row of *Claims re-run* | holds |
| #2208 done when: no text of the plugin says that an `Edit` names the copies | the search of *Claims re-run* | holds |
| #2208 done when: the row of #1612 leaves `agentory/follow-up.md` | `agentory/follow-up.md` | holds. The other rows that left are those the owner's decisions of 2026-12-29 on #2205 and #2206 name; the row on #2192 stays |
| #2209 decided: the section leaves with the definition of a unit, the fold that designs one, the statements that cite them and their tests | `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/SKILL.md`, `skills/code-review/orchestration.md`, `skills/code-review/the-rounds.md`, `agents/framer.md`, `docs/running/the-agent-set.md`, `tests/text/` | holds |
| #2209 decided: a fix pass builds what its fix needs, and the round after reads the new part | `skills/implement/SKILL.md` *The frame is judged before it is built to*; `agents/proofer.md`, "A new unit in the fix diff has been reviewed by nobody, so review it as code" | holds |
| #2209 decided: an open design choice and a regression the frame caused still go to a framer | `skills/implement/decisions-after-the-frame.md`, the paragraph on what a framer answers; `skills/code-review/the-rounds.md`, the table of routes | holds: both stand |
| #2209 done when: no text has a fix pass or a builder wait because a part has no name in the frame | the same files, and `agents/crafter.md` | holds |
| #2209 done when: the text that stays has one reading of when a finding goes to a framer | the two files of the row above on the framer, `skills/implement/fold-and-reframe.md`, `skills/code-review/orchestration.md`, `docs/running/the-agent-set.md` | holds: each gives an open design choice or the regression route |
| #2209 done when: the row of #1614 leaves `agentory/follow-up.md` | `agentory/follow-up.md` | holds |
| The release note | `changelog.md`, each sentence against HEAD, #2205, #2208 and #2209 | holds |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `trail/phases/phase-1.md` *Departures, gaps and choices*, "neither #2205 nor #2206 mentions #1633" | The reading posted on #2206 holds a row for #1633, whose proposal is that the row leaves, and the owner decided so. `frame/design.md` *Scope* item 6 and `agentory/follow-up.md` at HEAD follow it |

```aicd
target: e2fcd7dd10455b64c52a97fcfc7876aba92224c2 against b88e0a926e8f1f3195e9586353aae92914330ab9
Verdict: cleared
```
