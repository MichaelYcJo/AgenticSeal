# Inspection: 1798421235-a-left-out-case-reaches-the-issue-too-late

`<clone>` is a clone of the audited commit under the inspector's scratch directory, and `<run>` the directory in which the run on the kept frame stands. `<cases>` is `tests/text/test_a_case_the_frame_leaves_out_is_run.py`.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| Each new and each changed case of phase 1 is red against the texts at `be51ba0ff` | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `bin/agentic red --from be51ba0ff --tests "bin/test <cases> -q -p no:xdist" templates/records/sdd-design.md skills/implement/frame-reading.md skills/implement/framing.md skills/implement/decisions-after-the-frame.md docs/running/the-agent-set.md` | holds: 17 failed and 11 passed at `be51ba0ff`, exit 0 at HEAD, the cases of both fix passes among the red ones |
| The cases of round 2's fix are red against the section at `220b401e3`, 5 failed and 23 passed | `trail/rounds/round-2.md:54` | in `<clone>`: `bin/agentic red --from 220b401e3 --tests "bin/test <cases> -q -p no:xdist" skills/implement/frame-reading.md` | holds: 5 failed, 23 passed, exit 0 at HEAD, and each failing line names the changed sentence: the barred row, the stopped run, the missed exception, the edit that fails again and the `open` row |
| First judged clause of a small change, for `fa8397d75`: a test holds the changed behaviour | `trail/rounds/round-2.md:54` | the red above, and in `<clone>` the mutant of the next row that takes out the limit before the inspector's spawn | holds: the cases fail with the change taken out |
| Second judged clause, for `fa8397d75`: no format another program reads is altered | `trail/rounds/round-2.md:54` | `git diff 220b401e3..HEAD -- skills docs templates agents tests` | holds: prose of one section and its cases; the spelling of the *Decision* cell and the table's header are not in the diff |
| Breaks of one statement each of the rules on an exception turn a case red | `trail/rounds/round-2.md` *Probes*, the third row | in `<clone>`: `bin/agentic mutate skills/implement/frame-reading.md`, six `--replace` pairs: the end of both writes before the build, the state between the two writes, the owner's words, the second edit, the exceptions of the other items, and the limit before the inspector's spawn | holds: 6 red, 0 survived, each failing in the case that names the statement |
| What the `evidence:` search and the search of R5 leave standing agrees with the rule | `trail/rounds/round-2.md:54` | `git grep` with the two patterns the `answer:` quotes | holds: the lines are those the `answer:` names, and none promises a finding round that no text brings |
| The run on the kept frame wrote the exception into the item and then the cells, before any build, and deferred no row without the base's result | `gaps.md` row 1 | read of `<run>/issue-1767.md`, `<run>/run.json`, and `git show` of the kept clone's last commit | holds: the item's exception reads 11:17 +0900, the commit with both `deferred` cells is of 11:17:31 +0900, both rows hold the base's result with what shows it and grounds that speak of the base, and the barred row keeps `open`; cost and duration agree. The second at which each file was written, and the five messages to a framer, were not read again |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| #2189, first *Done when*: the exception stands in the *Done when* item before the build begins, and the inspector takes a later one as an agent's word | `skills/implement/frame-reading.md` *Each case left out is decided before the build*, the bullet **Deferred.** | holds: the item is rewritten first, then the cell, "Both writes end before the build begins", and a later one, or one outside the item, is taken as an agent's word and withheld on |
| #2189, second: the same for the file that holds the issue's body | the same bullet | holds: the file stands in the sentence that opens the bullet, so the order, the limit and the cost hold of it |
| #2189, third: the inspector's rule on the time is unchanged | `git diff 7b2e27795 HEAD -- agents` | holds: no diff |
| #2189, *Direction*: whether a script can read the times is for the frame to weigh | `frame/plan.md` D1 | holds: weighed, and no script added |
| #2190, first *Done when*: each row says what the base gives and what shows it | `templates/records/sdd-design.md` *Cases left out*, the third column; `skills/implement/framing.md`, the paragraph on a case that is handled or listed | holds |
| #2190, second: the decision reads that statement against the bar on what worked at the base | `skills/implement/frame-reading.md`, the paragraph opening **A row is not deferred while its cell** | holds: the orchestrator opens what the cell names, compares the two cells, and the grounds say why the bar does not hold |
| #2190, third: a row that lacks it is not deferred until the framer has filled it | the same paragraph and the one after it; `skills/implement/framing.md`, the paragraph on the reading's exchange | holds: the row goes to the framer once to be filled, and one that still lacks it is built or keeps `open` |
| Sentences the diff adds or rewrites outside the work item's directory | `docs/running/the-agent-set.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/frame-reading.md`, `skills/implement/framing.md`, `templates/records/sdd-design.md`, `<cases>`, against the sections they cite in `docs/running/the-run.md`, `skills/code-review/SKILL.md`, `skills/implement/orchestration.md` and `agents/inspector.md` | holds: none contradicted |
| `changelog.md` | HEAD and both issues | holds: each sentence agrees with the section and the template |
| `frame/design.md` `## Removes` | the row and the diff | holds: it removes nothing |
| `routing.md` | the diff | holds: the route fits |

## Notes

No note.

```aicd
target: 0d9fff383ba4b818b523787d2c741b0eec913a85 against 7b2e27795006e1fff630ff7d9cb573dc9def82b6
confirms: round-2#1
Verdict: cleared
```
