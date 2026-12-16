# Phase 3: 1797320447-the-pr-path-has-no-lanes

## What this phase found

**The frame holds for this phase** (the plan holds no correction row), except the departure named below. Read against HEAD `d6f01411`: `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, `agents/inspector.md` step 4 with its list of the outgoing records, `agents/crafter.md` *Job* and `agents/framer.md` *Job* stood as the plan's *Technical context* names them. The `from` text of the third `change` on `docs/forms/the-inspection.md` stood in *The inspection*, and `docs/running/the-agent-set.md` *What each party writes, and when* stood. Each `to` of `frame/design.md` `## Rule changes` now stands in its file, read with whitespace collapsed as `skills/settle/rule-changes.md` compares it.

**Departure from the frame: who draws.** *Scope* item 6 says the orchestrator resumes "the crafter that built the last phase". The paragraph the build wrote resumes the implementer, as the paragraph opening **A fix pass resumes the implementer** of `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* defines it. That implementer is the crafter that made the last build phase or the last fix pass. Grounds: where a fix pass after the last phase was a fresh crafter, the crafter that built the last phase holds code the fixes changed since, and plan row A5 chose the resume because the resumed context already holds the final code. Judged against plan row A5 and that paragraph. Who reads it: the orchestrator, for a correction row of *Scope* item 6, and the proofer.

**Gaps of the frame filled.**

- *A resume that cannot be made.* The frame names no party where the implementer's context is at the resume threshold or its session no longer exists. The build spawns a fresh crafter and hands it the phase records, where the same paragraph spawns one for a fix pass. Grounds: plan row A6 rejected a fresh crafter on cost alone, where a resume is possible, and either draws from HEAD. Who reads it: the orchestrator and the proofer.
- *Where between the last round and the inspector.* *Scope* item 6 places the drawing once no round follows and before the inspector's spawn. The build places it before the orchestrator's `agentic pr-body <item> --records` run of step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*. Grounds: that run refuses a line the body would refuse (S7) before the preflight and the inspector, as it does for every other record, and a drawing made later would reach the inspector unread by it. Who reads it: the orchestrator and the proofer.
- *What the drawing writes beside the file.* The frame does not say whether the builder's drawing step closes like a phase. `agents/crafter.md` *Job* says the drawing is neither a phase nor a fix pass, so it writes no phase record, no Status cell and no close block, and its commit changes no path but `user-flow.md`. Grounds: `agents/inspector.md` step 4 withholds where a phase with a commit has no record, and G7 owes no round only for a commit of the records alone. Who reads it: the crafter that draws, and the inspector.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.** The row on where the sentence of *Scope* item 6 stands, and on the words that send the crafter, took these. The sentence is a paragraph of its own in *Orchestrator: the run ends with a verifying round*, after the paragraph opening **Whether a round follows a fix pass is read off the chain check**, since that paragraph ends at the point where no round follows. The crafter's words are one bullet of the write list in `agents/crafter.md` *Job*. Of the row on further places that state the body's sections or a work item's files, the search found none this phase's texts left stale. Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives the `--records` run that the new paragraph cites and names no drawing, which the paragraph adds before that run. `agents/proofer.md` *Rules*, in its paragraph opening **A round reads the records a later step acts on**, needs no line for `## User flow`: its third bullet already holds a sentence of any section that says what the work does. No round reads `user-flow.md`, which is drawn after the last round.

**A constraint found by trying.** `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of 15 words shared by `agents/inspector.md` and `skills/code-review/orchestration.md`. So only step 4 of `agents/inspector.md` states which design owes no drawing, and the orchestration's paragraph says "For any other design the orchestrator asks for no drawing." Before this phase, `docs/forms/the-inspection.md` already stated that a design without the section owes no drawing.

**Seen red.** Two new cases of `TestDefinition` in `tests/behaviour/test_the_inspector_inspects.py` hold the texts: `test_step_4_withholds_where_the_drawing_the_frame_owes_is_missing_or_false` and `test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector`. A third, the existing `test_step_4_compares_only_the_outgoing_records`, now holds `user-flow.md` among the outgoing records. Each is seen red against `agents/inspector.md` and `skills/code-review/orchestration.md` as `d6f01411` holds them, one call each. The first fails on the line naming `user-flow.md` as lost from the list, and the second on its four pinned phrases.

```
bin/agentic red --from d6f01411 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider -k test_step_4_compares_only_the_outgoing_records" agents/inspector.md skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as d6f01411 holds them, exit 0 at HEAD 9a23f6ca; 0 of 2 paths did not stand at d6f01411, and 0 files of HEAD's were taken out; 2.1s)
bin/agentic red --from d6f01411 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider -k test_step_4_withholds_where_the_drawing_the_frame_owes_is_missing_or_false" agents/inspector.md skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as d6f01411 holds them, exit 0 at HEAD 9a23f6ca; 0 of 2 paths did not stand at d6f01411, and 0 files of HEAD's were taken out; 1.9s)
bin/agentic red --from d6f01411 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider -k test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector" agents/inspector.md skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as d6f01411 holds them, exit 0 at HEAD 9a23f6ca; 0 of 2 paths did not stand at d6f01411, and 0 files of HEAD's were taken out; 1.5s)
```

The third case fails at `d6f01411` where it looks for the paragraph, which did not stand. Each of its pinned phrases is shown red by a break of that phrase alone, in one batch: the drawing placed after the `--records` run, a crafter in place of the session, the commit holding the other records, the orchestrator asking for a drawing for any other design, and the resume read as a spawn. Each mutant's failing line names the phrase it broke.

```
bin/agentic mutate skills/code-review/orchestration.md --replace 'drawing before its run of `agentic pr-body <item> --records`' 'drawing after its run of `agentic pr-body <item> --records`' --replace <the four others> --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:cacheprovider -k test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector" --out <scratch>/mutants-orchestration
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (4.1s)
```

`<scratch>` is the crafter's scratch directory for this phase. The phase changes prose and the cases that read it, and adds no unit of code, so no other mutation run is owed. No seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* is touched.

**Suites,** at `9a23f6ca`, in the worktree:

```
bin/test tests/text tests/behaviour -q
1441 passed, 24 skipped, 1 warning in 11.32s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 224 check lines in 76 rule files hold.
```

The `Fast checks` command exited 0. Two earlier runs of `tests/text tests/behaviour`, before the build's commit, failed. One failure was the 88-column wrap of `docs/running/the-agent-set.md` and `skills/code-review/orchestration.md`. The other was the 15-word run above. Both were repaired before the commit. No file of the phase's set belongs to a suite the cell does not name. The broad gate was not run, as contract rule 2 states.

**The runs on the real path.** Runs (a) and (b) of the phase's *Verified by* cell each spawn an agent, so the cell gives them to the orchestrator, after this work item's last round. This phase took neither. *Scope* item 11, this work item's own `user-flow.md`, is what run (a) writes, so this phase wrote no drawing. Both runs stand open in `gaps.md` `## Not verified`.
