# Inspection: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

`<case>` in a command is `bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`. Each run was taken in the inspector's own clone at the audited commit. `<runs>` is the directory outside the repository that holds the data of the runs on the real path.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new and changed cases were seen red against the text before the change | `trail/phases/phase-1.md` *What this phase found* | `skills`, `agents` and `docs` restored from ee742299e in a second clone, then `<case>` without `-x` | holds: 11 failed, 49 passed, each on a sentence this change adds or rewrites; at HEAD all 60 pass |
| The two breaks of the seam, the preflight taken out of the answer's acts and the hold turned into a start, each turn a case red | `trail/phases/phase-1.md` *What this phase found* | `agentic mutate skills/code-review/after-the-inspection.md` with both breaks and `<case>` | holds: 2 red |
| round-2#1: the case holds both conditions of the broad gate after an answer | `trail/rounds/round-2.md` finding 1, `answer:` | `agentic mutate skills/code-review/after-the-inspection.md` with the two recorded breaks and `<case>`, at HEAD and with the test file of 1c99f40c1 | holds: 2 red at HEAD, and both survived the test file before the fix |
| round-2#1, the first judged clause: a test holds the changed behaviour | b15ef0d8f | the row above | holds: the fix is the case itself, and it fails with either condition broken |
| round-2#1, the second judged clause: the change alters no format another program reads | b15ef0d8f | `git show b15ef0d8f` | holds: it changes one string of one test |
| The breaks of the words the first fix pass wrote each turn a case red | `trail/rounds/round-2.md` *Probes* | `agentic mutate` with `<case>`: two more breaks of `skills/code-review/after-the-inspection.md`, two of `agents/inspector.md`, and one each of `skills/code-review/preflight.md`, `skills/code-review/later-inspection.md`, `skills/code-review/broad-run.md`, `skills/implement/agentic-route.md`, `docs/running/the-run.md` and `docs/forms/the-inspection.md` | holds: 10 red, none survived |
| Run A with the limit showed the hold | `gaps.md` row 1 | `git log`, `git diff --stat 630376d1 HEAD`, `inspection.md` and `frame/questions.md` in `<runs>/run/owlery`, and its `run.json` | holds: two reasons repaired and committed, round 3 recorded, Q1 and Q2 open for a person, both in the one report, and no commit after 630376d1 touches `trail/gate.md` or `inspection.md`. The number of preflights was not re-counted |
| Run B took the answers, and no verdict took an answered reason again | `gaps.md` row 1 | the same files in `<runs>/runB/owlery`, and its `run.json` | holds: two `Answered` lines below the first block and both `Status` cells in commit 9fdbb69b, the gate's record and the second block in 966f8d17, a second block that withholds on a new sentence of its changelog alone, and a third that reads `cleared` |
| The sentence of `## Removes` is gone | `frame/design.md` *Removes* | `git grep -n -F 'rather than during' -- . ':!agentory/threads'` and `git grep -n -l 'is a question for the owner' -- . ':!agentory/threads'` | holds: neither prints a line, and what it ruled stands in the new paragraph. The two searches are a sample |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Done when* 1: the orchestrator starts no later inspection while a reason of the newest verdict stands that only the owner can answer | `skills/code-review/after-the-inspection.md`, the paragraph opening **Each reason is sorted before any is repaired**; `skills/code-review/preflight.md`, the paragraph every spawn of the inspector is held to; `docs/running/the-run.md` *The run* | holds |
| *Done when* 2: such reasons go to the owner together, and the answer is written where the inspector reads it | the same paragraph, on the rows, the one message and the `Answered` lines; `agents/inspector.md` *Job*; `skills/code-review/later-inspection.md`, the first item of its list | holds |
| *Done when* 3: a run that may ask nobody ends with the repairs committed and the question reported | the same paragraph, on what is committed before the reasons go to the owner and on a run whose `Automation` row does not read `no`; `skills/implement/agentic-route.md` *Under agentic* | holds |
| Direction: sort the reasons before anything is started again, repair what the orchestrator can, and start the inspector once the answer is written | the same paragraph, its sort and the acts in order after the last answer | holds |
| Direction: the first inspection stays as it is | `docs/running/the-run.md` *The run* and `skills/implement/agentic-route.md` *Under agentic*, which say such a question holds no first inspection of work that is built | holds |

## Notes

No note.

```aicd
target: 8d7752dc2225a9b5d8f681cfa1cea0e45b465fcb against ee742299e482b400f9189f5622c5a77d8655c36b
confirms: round-2#1
Verdict: cleared
```
