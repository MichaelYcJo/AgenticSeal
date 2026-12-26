# Review round 2: 1798276100-a-frames-as-today-passes-a-regression

```aicd
target: 6b52f90b9bce1c011dcfee3c7f8a0af4fd7509d7, fixes cb5251a87..6b52f90b9
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/SKILL.md:92` now excepts "a case that a ground of" the left-out rule passes, so a deferred case that stage 1 ran has one answer. A row that reads `open` meets no ground and still stands. The search of the finding, run again, prints this sentence, `skills/implement/framing.md:312`, which already excepts a deferred case, and no other rule. A break that takes the exception out turned a case red.

```aicd
confirms: round-1#2
```
What holds: `agents/inspector.md` *Job* takes an exception timed before the branch's first commit outside `agentory/` as part of the item, and any other as an agent's word. `skills/implement/frame-reading.md:160` has the orchestrator write the date and the time with its zone, so the inspector can compare the two without opening the frame. A deferral whose home is a row of `agentory/follow-up.md` commits inside `agentory/` and does not move that point. The clause is pinned: a break of it turned a case red.

```aicd
confirms: round-1#3
```
What holds: the second bar at `skills/implement/frame-reading.md:167` reads "outside an exception the orchestrator wrote for a deferral". A case the issue names in the owner's words stays barred. A break that takes the words out turned a case red.

```aicd
confirms: round-1#4
```
What holds: a case decided only from the framer's answer goes in a message after it, the framer rejects none, and a larger cost comes back to the orchestrator once. Its grounds have a row of their own, also where the session drew the frame, so the run's table still counts only the readings. `skills/implement/framing.md:341` and `skills/implement/decisions-after-the-frame.md:201` say the same as `skills/implement/frame-reading.md:140`. A case that cannot be handled and is barred keeps `open`, by the last paragraph of that section.

```aicd
confirms: round-1#5
```
What holds: the opening of `skills/implement/frame-reading.md` names the framer and both moments at which it opens the section.

```aicd
confirms: round-1#6
```
What holds: both sentences are pinned. The two breaks that survived in round 1 are red at this target, each in a case of `tests/text/test_a_case_the_frame_leaves_out_is_run.py`.

What matched: whether the fixes do what the issues ask. #2176 asks that the orchestrator decides each row before the build and that a later step can read the decision. The round, the inspector and the framer now each have one reading of it. The fixes change nothing of #2177's texts but one case, which pins more words.

What matched: whether what worked before still works. Proposals keep their one exchange and the framer's right to reject them, and an undecided case is judged as before.

What matched: whether the tests protect the fixes, by the breaks of `## Probes`. The fix diff touches no seam: it changes prose and the cases that read it.

The sentence on the inspector's reference in `docs/running/the-agent-set.md` can be taken out with no case failing. The same rule is pinned in `agents/inspector.md`, which is what the inspector acts on, so no finding is opened on it.

The orchestrator's reason for not measuring the changed proofer again holds against the frame's own condition. The proofer's text changed in one sentence and one bar, and both now ask for what run 2 is reported to have done: run the deferred case and raise nothing on it. Neither touches the "as today" rule, or a row that reads `open`, which run 1 measured. What run 2 gave is carried as a claim, as in round 1.

## Nits

| What differs | Location |
|---|---|
| The row on further statements of R1 to R7 sends its reader to the phase record. The account for R6 and R7 stands in the close of finding 6 in `trail/rounds/round-1.md` | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/frame/plan.md` *Alternatives considered* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an inspector takes a timed exception as the text says. No run of an inspector over one was made, and this round spawns no agent | `agents/inspector.md` *Job* | the orchestrator, at the first inspection of a work item that holds such an exception |
| What the two measuring runs raised, which was read as a claim | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/gaps.md` rows 1 and 2 | the orchestrator, who holds the kept records |
| The full suite and the typecheck, `unverified` as the build labels them | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/gaps.md` row 3 | the broad run |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_wording.py <clone>`, the script of round 1, over the frame's fenced texts at this target | each text was found in the file the frame names, and none was missing |
| `bin/agentic mutate skills/code-review/SKILL.md` with `bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_review_axes.py -x -q -p no:xdist`: the words that keep the orchestrator's deferral out of the first ground, and the stage 1 exception, each taken out | baseline passed, both red |
| `bin/agentic mutate skills/implement/frame-reading.md` with the same cases: `keeps open` made `is deferred`, the words on the orchestrator's exception taken out of the second bar, and "rejects none" taken out | baseline passed, all three red |
| `bin/agentic mutate agents/inspector.md` with the same cases: "and an agent's word otherwise" taken out | red in `test_a_deferral_that_departs_from_an_item_is_written_into_it` |
| `bin/agentic mutate docs/running/the-agent-set.md` with `bin/test tests/text tests/behaviour -x -q`: the sentence on the orchestrator's exception taken out | survived |
| `git grep -n -i -E "one message\|one exchange\|the exchange\|whatever the frame says\|names the case itself" -- agents skills docs templates` | no sentence of the rules states the old bound of the exchange, the old stage 1 sentence or the old bar |
