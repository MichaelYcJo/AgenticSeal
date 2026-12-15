# Phase 1: 1797303089-the-inspector-withholds-before-the-gate-ends

## What this phase found

The frame held as written, and no correction row stands in `frame/plan.md` *Judgments of the run*. Every `chosen` row and both handovers were built as stated, and none of the frame's statements was found contradicted by HEAD.

**The files the build moved or wrote.** The two operations of `frame/design.md` `## Rule changes` stand in `docs/forms/the-inspection.md` *The inspection* and `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator*, each `to` as the design states it, re-wrapped inside 88 columns. The paragraph of `skills/code-review/gate-to-pull-request.md` and step 5 of `agents/inspector.md` carry *Scope* items 1 and 2. The step 5 case and the tail's case of `tests/behaviour/test_the_inspector_inspects.py` carry item 3, and the rows of `## Removes` are taken out as the design names them.

**Choices taken from the `left to the build` rows**, read by the proofer against *Scope* items 1 and 2:

- The wording of the two sentences and of the command that writes H1's files. The command is written in the paragraph as one example, with `<dir>` standing for `<scratchpad>/<work-item-id>`: the files and the gate's log are named by absolute path, since the gate must run in the worktree and the command's directory is the orchestrator's. The `(...) &` subshell is the process whose PID `gate.pid` holds, and it ends after `echo $? >"<dir>/gate.exit"`, so H1's "alive until the exit code is written" holds. Grounds: `frame/design.md` H1, judged against `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call.**
- A spawn that no gate runs beside names no PID. The paragraph lists the three it names (after a merge of the base, after an `Answered` line, after a run that ended), which are the three the frame's G6 lists. Grounds: `frame/design.md` G6 and S5.
- Step 5 reads "after that wait and before anything is written" where it read "now, before anything is written". The word `now` read as "at once" and so said the opposite of the wait. Grounds: `frame/design.md` *Scope* item 2.
- No further file of `tests/` reads a changed sentence beyond the ones G7 names. The set that names `agents/inspector.md`, `gate-to-pull-request.md`, `the-inspection.md` or `the-broad-gate.md` was listed with `git grep -l` over `tests/` and run whole (the suites below).

**No gap of the frame was filled.** Contract rule 23 of #1982 is not in this branch's base, so no rule of the tree bounds the inspector's wait here. The wait names a PID as a number and no path, so it holds under rule 23 in either merge order (`frame/design.md` G11). #1985, which merges first, changes the same step 5 and the same tail of `skills/code-review/gate-to-pull-request.md`: this branch is built against its own base, and the merge of the two is the later merge's (`frame/plan.md` *Overlap with the release*).

**Absence search.** `git grep --no-color --no-line-number -P 'wait\w* for nothing' -- . ':!agentory/threads'` prints no line, against the four lines of G8. The two assertions that say the phrase is gone read `"for nothing" not in step` and `"for nothing" not in paragraph`, since an assertion spelt with the phrase would be a line of the search. The search keeps no line, so no keep file stands.

**Seen red.** The wait's sentences of step 5 were each deleted from `agents/inspector.md` in one batch of `agentic mutate`, and each broke `test_step_5_reads_the_gate_record_and_runs_nothing`. The three are the opening sentence on the PID, the sentence "Wait on the PID alone ...", and the sentence on a prompt that names no PID.

```
bin/agentic mutate agents/inspector.md --replace "wait for the run to end before you open the record." "" --replace "Wait on the PID alone: ..." "" --replace "Where your prompt names no PID, ..." "" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -q -k step_5_reads" --out <scratch>/m1
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.0s)
```

The seam of the tail is the paragraph of `skills/code-review/gate-to-pull-request.md`: the sentence that spawns the inspector on the PID file, the removal of an earlier run's exit file, and the sentence that no-gate spawns name no PID were each taken out, and each broke `test_the_gate_and_the_inspector_start_together`. The first mutant's failing line names the missing sentence "Spawn the inspector once `gate.pid` stands ...".

```
bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace "Spawn the inspector once `gate.pid` stands, ..." "" --replace "first removes a `gate.exit` an earlier run of the work item left there, then" "then" --replace "A spawn that no gate runs beside" "A spawn" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -q -k the_gate_and_the_inspector_start" --out <scratch>/m2
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.9s)
```

**Suites run.** `bin/test` over the 22 test files that name `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md`, `docs/forms/the-inspection.md` or `docs/running/the-broad-gate.md` (found by `git grep -l -E` over `tests/`), with `tests/behaviour/test_docs_line_wrap.py` and `tests/behaviour/test_a_cited_section_stands_in_its_file.py`: 1296 passed, 23 skipped. The whole suite is the orchestrator's broad run (contract rule 2). The run on the real path that spawns an inspector is the orchestrator's, and `gaps.md` holds its row.
