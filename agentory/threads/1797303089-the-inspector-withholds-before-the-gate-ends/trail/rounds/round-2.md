# Review round 2: 1797303089-the-inspector-withholds-before-the-gate-ends

```iadd
target: d499deb5, fixes 42cec262..d499deb5
```

This is a verifying round. Its target is the diff from round 1's target `42cec262` to `d499deb5`: the frame correction `3a063b6f`, the fix commits `2a11c0ff` and `27001fe2`, and the record of round 1 in `d499deb5`. The base is `release/next` at `ead72190`. `<scratch>` below stands for this round's scratch directory, and `<clone>` for the `git clone --no-local` of the branch made inside it and checked out at `d499deb5`.

Carried from round 1, and not established again: the coordinates of the wait at step 5 of `agents/inspector.md` and of the start command in `skills/code-review/gate-to-pull-request.md`. Also carried is round 1's probe, which showed that a background subshell's PID outlives the shell call that starts it. The fix diff does not touch the start command, so this round did not run that probe again. Every verdict below was reached at `d499deb5`, on the units the fix diff changes.

The close of finding 1 names `27001fe2`, and the edits it describes stand in `2a11c0ff`. `27001fe2` rewords the tail sentence of the same file, `skills/code-review/gate-to-pull-request.md`, which the finding's `location:` names. The close says the first fix made `tests/text/test_no_passage_is_pasted_into_a_second_file.py` fail, and its parenthesis says the check failed already at `3a063b6f`. The probe below agrees with the parenthesis. The check fails with the texts of `42cec262`, round 1's target, on the 16-word run "no run block at the audited commit, as after a run that failed or was stopped,". So the build of phase 1 made the failure, before any fix, and round 1 did not catch it. At `d499deb5` the check passes.

## Findings

## Confirmations

```iadd
confirms: round-1#1
```
What holds: step 5 now reads "Wait on the PID alone: the call names it as a number and no path, and of the gate's run you open `trail/gate.md` alone, by any tool" (`agents/inspector.md:252` to `agents/inspector.md:254`). That sentence has one reading. It keeps the read that step 3 (`agents/inspector.md:97`) and the next sentence of step 5 (`agents/inspector.md:255`) order, and it still forbids the files of H1, as *Scope* item 2 and H1 of `frame/design.md` state. The orchestrator's sentence now names "no path of `gate.pid`, `gate.exit` or `gate.log`" (`skills/code-review/gate-to-pull-request.md:156`). It no longer reaches the path of `trail/gate.md`, which line 141 of that file names in the spawn, and it matches H2's "no path of H1". The two pins (`tests/behaviour/test_the_inspector_inspects.py:419`, `tests/behaviour/test_the_inspector_inspects.py:1057`), the docstring (`tests/behaviour/test_the_inspector_inspects.py:375`) and the changelog fragment's sentence (`agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/changelog.md:3`) follow the new wording. Executed: each fixed sentence was set back to round 1's wording by `agentic mutate`, and each pin went red on its changed fact (`## Probes`). The close's class list is a sample over a keyword class, and the close calls it a sample. This round listed the class again with a wider search, `git grep -n -i -E "file of the gate|gate's files|files of the gate|no path of|opens? no file|neither file|opens? neither|gate\.pid|gate\.exit" d499deb5 -- agents skills docs tests evals templates lib CONTRIBUTING.md` and the work item's records. It printed no other sentence that tells the inspector or the orchestrator which files of the gate's run to open or to name. The fix replaces no mechanism, is not the fix of a race, adds no unit and holds no `recurs:` line, so the close owes none of the lists of *A close is confirmed only where the fix covered its class*. `27001fe2` changes "as after a run that failed or was stopped" to "as after a failed or stopped run" in the tail (`skills/code-review/gate-to-pull-request.md:172`). The meaning stays the same, and no case pins the old wording of the tail. `tests/behaviour/test_the_inspector_inspects.py:445` pins the old wording in step 5, where it still stands (`agents/inspector.md:280`).

```iadd
confirms: round-1#2
```
What holds: `3a063b6f` rewrites the three sentences in place. `## Removes` row 1 of `frame/design.md` now names "the wait on the gate's PID, which its spawn names (H2)". Row 3 names "the wait on the gate's PID with its citation". *Operational impact*, **Platforms not tested.**, of `frame/plan.md` says "the inspector's wait runs `kill -0` alone, and the orchestrator's adds `[ -f <file> ]`". All three match step 5 at `d499deb5`. The correction row is the last row of *Judgments of the run*, and its `Judgment` cell opens with `Which frame statement this corrects:`, as `skills/implement/SKILL.md` *Document layout* asks. The row states what the inspector does, and that matches the target. The `## Overlap with the release` row on #1982 says the wait "opens no file of H1", and that matches the target too.

What matched: whether the change still does what the issue asks after the fixes. Read: the fixes leave the order of step 5 as it was, the wait on the PID before the one read of `trail/gate.md` (`agents/inspector.md:246` to `agents/inspector.md:258`). The spawn still names the PID and the path of `trail/gate.md` (`skills/code-review/gate-to-pull-request.md:141`, `skills/code-review/gate-to-pull-request.md:155` to `skills/code-review/gate-to-pull-request.md:156`). So an inspector beside a running gate still waits, which is the issue's *Done when*.

What matched: whether what worked before still works, within the fix diff. Read: the reworded tail still gives `Verdict: withheld reason: no broad run at HEAD` for a record with no run block after a failed or stopped run, and the sentence on spawns that no gate runs beside is unchanged (`skills/code-review/gate-to-pull-request.md:170` to `skills/code-review/gate-to-pull-request.md:175`). Executed: the duplicate-passage check, which the phase 1 build had broken, passes at `d499deb5` (`## Probes`).

What matched: whether the tests protect the fixes, the seams broken. The fix diff touches two seams, the step 5 sentence and the orchestrator's spawn sentence, each pinned by a case of `tests/behaviour/test_the_inspector_inspects.py`. Executed: each sentence was set back to round 1's wording, the defect the finding named. `test_step_5_reads_the_gate_record_and_runs_nothing` and `test_the_gate_and_the_inspector_start_together` each failed on the line naming the fixed fact (`## Probes`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an inspector spawned with a PID takes the wait calls, opens `trail/gate.md` alone, and gets past `withheld reason: no broad run at HEAD` on a gate that outlasts its audit | `gaps.md` `## Not verified`, first row | the orchestrator, by its run on the real path |
| The whole suite, the lint and the typecheck. The fix pass ran narrow files and the lint, and the second row of `gaps.md` `## Not verified` still names the orchestrator's broad run, so the `unverified` label is honest | `gaps.md` `## Not verified`, second row | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| in `<clone>` at `d499deb5`: `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` | 5 passed |
| in `<clone>`, with `agents`, `skills` and `docs` checked out from `2a11c0ff`, then from `42cec262`, then from `ead72190`, each time `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist`, and the three directories restored to `d499deb5` after | at `2a11c0ff` and at `42cec262`, 1 failed and 4 passed: `test_no_pair_of_rule_documents_shares_a_run` failed with "agents/inspector.md and skills/code-review/gate-to-pull-request.md share 2 runs of 15 words; the longest is 16 words". At `ead72190`, 5 passed |
| in `<clone>`: `` bin/agentic mutate agents/inspector.md --replace "and of the gate's run you open \`trail/gate.md\`" "and you open no file of the gate's run," --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -q -k step_5_reads" --out <scratch>/m1 ``, the backslashes as the shell took them | red: `test_step_5_reads_the_gate_record_and_runs_nothing` failed with "step 5 no longer says" and the fixed sentence |
| in `<clone>`: `` bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace "no path of \`gate.pid\`, \`gate.exit\` or \`gate.log\`." "no path of the gate's files." --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -q -k the_gate_and_the_inspector_start" --out <scratch>/m2 ``, the backslashes as the shell took them | red: `test_the_gate_and_the_inspector_start_together` failed with "the paragraph no longer says" and the fixed sentence |
