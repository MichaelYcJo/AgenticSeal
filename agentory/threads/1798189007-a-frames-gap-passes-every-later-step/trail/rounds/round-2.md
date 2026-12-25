# Review round 2: 1798189007-a-frames-gap-passes-every-later-step

```aicd
target: e3a56f9c5, fixes 243b6a9b4..e3a56f9c5
```

The range holds the merge 9708f4566 of the base. `git show --remerge-diff` prints no path for it, so this round read the branch's own commits, held against the merged tree.

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/SKILL.md:131` has the round take the table's rows, the items *Scope* puts out and the narrow acceptance rows in every frame. A5 and H4 of `frame/design.md` and `changelog.md` say the same, and the finding's search prints no statement of the old fact outside `trail/rounds/round-1.md`, which describes its own target. The gap the inspection withheld on is closed by e3a56f9c5: with the text of 243b6a9b4 back, the case of A5 fails, and it also fails with the condition put back into the new sentence.

```aicd
confirms: round-1#2
```
What holds: the case of A5 pins the clause on acceptance rows and the whole list of what is no ground. Both breaks of the finding, which every case passed at 243b6a9b4, are red at this target.

What matched: whether the change does what the issue asks. Read for a frame with no table, a frame whose table holds the case, and a frame whose table misses it. The orchestrator's sixth run took the last on owlery#1767, and its posted result, read and not run again, says both gaps were raised.

What matched: whether what worked before still works. For a frame with no table the new sentence asks for the reading the old one asked for, so the five earlier runs still stand for it. What #2147 brought into the tree contradicts no text of this work.

What matched: whether the tests protect the change. The one seam of the fixes is the sentence and the case that pins it, broken as `## Probes` gives.

## Nits

| What differs | Location |
|---|---|
| The merge order puts #2148 before #2147. The row of *Judgments of the run* on the merge at 9708f4566 says that #2147 merged first and that the order changes nothing here. | `agentory/threads/1798189007-a-frames-gap-passes-every-later-step/frame/plan.md` *Overlap with the release* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the inspection should also answer the issue case by case | `agentory/threads/1798189007-a-frames-gap-passes-every-later-step/frame/questions.md` Q1 | a person |

## Probes

| Command | Result |
|---|---|
| `bin/agentic red --from 243b6a9b4 --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" skills/code-review/SKILL.md` | red: 1 failed, 6 passed with the old text, exit 0 at the target. The failing case is `test_a_case_left_out_is_a_finding_by_what_the_target_gives` |
| `bin/agentic mutate skills/code-review/SKILL.md`, the same `--tests`, three replacements: the clause on acceptance rows deleted; the list of non-grounds cut to "a row of `gaps.md`, or that the base gives the same"; "or in a frame with no such section" put before "each item that *Scope* puts out" | 3 mutants, 3 red |
| `git grep -n -E 'no such (section\|table)' -- skills/code-review/SKILL.md agentory/threads/1798189007-a-frames-gap-passes-every-later-step` | lines of `trail/rounds/round-1.md` alone |
