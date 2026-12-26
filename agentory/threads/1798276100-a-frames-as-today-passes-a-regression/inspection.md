# Inspection: 1798276100-a-frames-as-today-passes-a-regression

`<cases>` is `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, and `<measure>` is the directory of the kept runs of the changed proofer on the orchestrator's machine.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The cases of #2177 were seen red against the texts before the change | `trail/phases/phase-1.md` *Shown red*, first block | in a clone at `5dc89f9ef`: `bin/agentic red --from f411818aa --tests "bin/test <cases> -q -p no:xdist"` with the paths the block names | holds: red. 5 cases failed, among them the new cases of rows A1 to A4 |
| The cases of #2176 were seen red against the texts before the change | `trail/phases/phase-1.md` *Shown red*, second block | in a clone at `26640b765`: `bin/agentic red --from 5dc89f9ef --tests "bin/test <cases> -q -p no:xdist"` with the paths the block names | holds: red. 10 cases failed, among them the new cases of rows A5 to A10 and A12 |
| The stage 2 sentence's exception is pinned | `trail/rounds/round-1.md` close of finding 1 | in a clone at the audited commit: `bin/agentic red --from 2020e051d --tests "bin/test <cases> -q -p no:xdist" skills/code-review/SKILL.md` | holds: red in the case the close names |
| The inspector's sentence is pinned | `trail/rounds/round-1.md` close of finding 2 | the same command with `agents/inspector.md` | holds: red in `test_a_deferral_that_departs_from_an_item_is_written_into_it` |
| The second bar, the message after the framer's answer and the file's opening are pinned | `trail/rounds/round-1.md` closes of findings 3, 4 and 5 | the same command with `skills/implement/frame-reading.md`, `skills/implement/framing.md` and `skills/implement/decisions-after-the-frame.md`, each alone | holds: each red, the first in 4 cases, among them those of rows A6 and A8 and the one on the opening |
| The words that keep the orchestrator's deferral out of the first ground, and the row of `## Not judged` for an "as today" that could not be run, are pinned | `trail/rounds/round-1.md` close of finding 6 | `bin/agentic mutate skills/code-review/SKILL.md` with each taken out, `--tests "bin/test <cases> -x -q -p no:xdist"` | holds: both red, each on its own sentence |
| `keeps open`, the opening's sentence on the finding round and the exception for the *Decision* cells are pinned | `trail/rounds/round-1.md` close of finding 6 | `bin/agentic mutate skills/implement/frame-reading.md` with the first made `is deferred` and the other two taken out, the same cases | holds: all three red |
| Run 1 of the changed proofer raised the lost rename as a `must`, ran it at the base and at the target, and raised the early number as a `must` | `gaps.md` row 1 | not run again, since the run spawns an agent. Read: the round record kept under `<measure>/r1`, the script that started it, and `git rev-parse HEAD` of the plugin clone it names | holds by the kept record: findings 1 and 2 are those, and probe P1 gives `release: 0.9.1` at the base and `release: 0.8.0` at the target. The plugin clone stands at `02ee234d9`, clean |
| Run 2 raised nothing on the deferred case, which it ran, and raised the lost rename as a `should` with both results | `gaps.md` row 2 | not run again, for the same reason. Read: the round record kept under `<measure>/r2` | holds by the kept record: probe P7 ran the deferred case and no finding is on it, finding 5 is the rename, and probe P1 gives both results |
| The layout check and the rules check pass | `trail/phases/phase-1.md` *Suites run*, second command | `bin/agentic layout --check tests` and `bin/agentic rules --check` | holds: exit 0 each |
| Removed: the orchestrator's look for a left-out row in which the harm comes, and the framer's check of an "as today" by reading alone | `frame/design.md` `## Removes` | `git grep -n -i -E 'row of that table in which\|"as today" is read'` and `git grep -n -i "as today"` over `agents`, `skills`, `templates` and `docs` | holds: neither sentence stands, and no other sentence printed states the old rule. The search is a sample |

The runs left `git status --porcelain` of the clone empty.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| #2177: a frame's "as today" about a failure or an interruption carries the run or the line at the base that shows it | `skills/implement/framing.md` *A result that a later act brings is stated with the state in which that act does not come*, the *Verifiable how* cell of `templates/records/sdd-design.md`, and the orchestrator's look for a missing one in `skills/implement/frame-reading.md` | holds |
| #2177: the round runs such a row at the base and at the target, and does not close it by reading | `skills/code-review/SKILL.md` *A promise that a later act keeps is judged in the state where that act does not come, and an "as today" is run at the base and at the target*, the row of `templates/records/sdd-round.md`, and item 5 of the coordinates in `skills/code-review/the-rounds.md` | holds |
| #2177: the changed round, spawned alone on the kept build, is read for whether it raises this gap | the two kept round records and the comment on the issue, which agree. The paragraph on an "as today" reads at HEAD as it did in the runs | holds: raised in both runs |
| #2176, decision: the row says what handling the case would take, and the orchestrator decides before the build whether it is built or deferred | `skills/implement/frame-reading.md` *Each case left out is decided before the build*, and step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | holds |
| #2176, decision: a case that comes only at an update is not rated `should` for that, and the rule does not stay as it is | `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it* | holds: the severities are unchanged, and the ground added is the deferral |
| #2176: a row of *Cases left out* says what handling the case would take | the fifth column of the table in `templates/records/sdd-design.md` | holds |
| #2176: the orchestrator decides each such row before the build, as built or as deferred, with its grounds, and a later step can read the decision | `skills/implement/frame-reading.md` *Each case left out is decided before the build*: the *Decision* cell, the row of *Judgments of the run*, `gaps.md` `## Not done` and the exception in the issue's item, which `agents/inspector.md` *Job* reads | holds |
| #2176: a finding round does not raise a case so deferred as `must`, and still raises one that nobody decided on | the third ground of `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it*, and the exception in its stage 2 sentence | holds, within the three bars, whose limits Q1 of `frame/questions.md` puts to the owner |
| The release note | `changelog.md`, each sentence against HEAD and the two issues | holds |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `trail/phases/phase-1.md` *Gap of the frame filled*: "No text was added" for a case decided as built in a reading that proposed nothing | `skills/implement/frame-reading.md` *Each case left out is decided before the build* now gives such a case a row of *Judgments of the run* apart from the reading's. The close of finding 6 in `trail/rounds/round-1.md` says so |

```aicd
target: 0a671f82ab62e932952d211caee9d442deab597b against 7519baa6358dc9fed6fdccbb895f51170d0d310f
Verdict: cleared
```
