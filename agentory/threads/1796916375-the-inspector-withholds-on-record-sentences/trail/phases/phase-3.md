# Phase 3: 1796916375-the-inspector-withholds-on-record-sentences

## What this phase found

**Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.** The frame holds for *Scope* items 5 and 7, H3 and H4, and the build keeps them as stated, with one handover it could not keep and the gaps and the removals below. The coordinates the frame names for this phase stood at `d3aacdf80` as `frame/design.md` G4 and G11 read them at `e01f5d52e`. `git grep -n -F 'nothing else running'` printed lines in `skills/verify/orchestration.md`, `skills/verify/scripts/broad_gate.py`, `templates/setup/config.md` and `docs/running/the-broad-gate.md`. Step 1 of `agents/inspector.md` held the reading of the gate's record. The row *No inspection without the broad run* of `skills/core/SKILL.md` cited "`agents/inspector.md` step 1". The three places that `trail/phases/phase-2.md` *What phase 3 meets* names stood as it says. `agentory/follow-up.md` holds no item this work is the prerequisite of.

**A handover the build could not keep: the core's cell names the reading by its lead.** H4 and *Scope* item 5 have the `Held by` cell of the row *No inspection without the broad run* name the reading by the lead **Read the gate's record.** in place of "step 1". The build wrote that at `8eb94dd8e`. The phase boundary set then failed `tests/lib/test_core.py::Test_module::test_the_trees_core_stays_under_the_harness_cap`, which was new with this phase. It printed "the hook's whole output is 10,042 characters at a plugin root of 200 characters (lib/core.py#ROOT_ROOM), against a cap of 10,000 (lib/core.py#CAP)". Even "`agents/inspector.md` **Read the gate's record.**", the shortest citation by the lead, adds 21 characters to "`agents/inspector.md` step 1" and keeps the output over the cap, at 10,016 by the 10,042 the case printed less the 26 characters it saves (`read`, not run). *Scope* item 5 also says the row changes in nothing else. So `5a265f26f` has the cell read "`agents/inspector.md` step 5", which is the same length as "step 1". H4 says steps 2 to 7 keep their numbers, so the number holds while they do. `test_the_core_row_and_each_citation_name_the_gate_reading_by_its_lead` pins the cell and pins that step 5 opens with the lead. `skills/code-review/orchestration.md`, `README.md` and `README.ko.md` cite the reading by its lead as H4 states. The readers are the orchestrator, which sends this to the framer, and the proofer. A framer that wants the lead in the cell would have to free room elsewhere in the core, and that is outside this work's *Scope*.

**Gaps of the frame, filled: what the inspector does at the moved reading.** H3 and H4 say where the inspector reads the gate's record and what verdict a missing run block gives. They leave four cases open, and the build filled each in step 5 of `agents/inspector.md` and in the rule *The inspection covers HEAD, and a re-run audits what came after*. The readers are the orchestrator, which sends each gap to the framer, and the proofer.

- **The audit's own reasons.** Under H2, a run after a verdict reads only the newest block's reasons. A `no broad run at HEAD` verdict now stands on a whole audit. If that audit found reasons of its own and the block named only the missing run, the next run would never read those reasons. So the block names `no broad run at HEAD` and then each reason the audit found.
- **Lines that say `failing in one run of two`.** Step 3 reads them, and *Scope* item 2 keeps step 3's text. A gate that ends after step 3 can add such lines. So step 5 reads, as step 3 reads them, the lines that the run added after step 3 read the file.
- **A block from an earlier release.** An inspector of an earlier release wrote `no broad run at HEAD` at step 1, before any audit. Under the new rule that block would read as one that stands on an audit, and the next run would read narrowly and could clear work that no audit read. The rule now says that a `no broad run at HEAD` block that `inspection.md`'s tables show no audit for stands on no audit. The run after it audits as a first run does. The rule also says that a `no broad run at HEAD` reason stands on the audit whose rows the file holds, and that the gate's reading settles it, which is row A11.
- **A prompt that names no path.** H3 has the prompt name the path of `trail/gate.md` in the branch's working tree. An orchestrator of an earlier release names none, and neither does an eval case. So step 5 opens the work item's directory where the prompt names no path.

**A constraint the build found: HEAD can move while the inspector works.** H3 lets the orchestrator commit `trail/gate.md` once the gate has written it. Where the inspector's clone is the branch's worktree, that commit moves HEAD during the audit. Step 1 names the audited commit as the clone's HEAD when the run starts, `target:` names that commit, and step 5's listing runs against `<audited>`. The other commands of the definition still read `HEAD`, and a commit the orchestrator makes then touches the closing records alone, so their result is the same. The reader is the proofer.

**A gap of the frame, filled: the failed gate under the new order.** The old paragraph said "On the broad run's exit 1 spawn nothing", and the inspector is now already spawned. The paragraph now opens **On the broad run's exit 1 spawn nothing more.** It says that the inspector's verdict is `no broad run at HEAD`, that no pull request opens, and that the orchestrator commits `inspection.md` once it returns. The repair takes one of the three readers that the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.** gives it, which is row A12. The readers are the orchestrator and the proofer.

**Removals `## Removes` does not name.** Each one stood on the old order, gate, then commit, then spawn (contract rule 19). The reader is the orchestrator, which adds a row for each to `## Removes` or names them in a correction row.

- `skills/code-review/gate-to-pull-request.md`: "with nothing else running" in the sentence that runs the preflight and the gate. The `## Removes` row on "nothing else running" names three other files.
- The same file: the failed gate's own repair sequence, which ran a round, then the runs on the real path, then the broad gate again. Its place is taken by the citation of the three readers' paragraph above, which holds the same acts in the new order. `tests/text/test_the_rules_have_one_owner.py::test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` pinned that sequence. It now pins the citation, and its part on the repair path still pins the order of the runs and the broad gate.
- The same file: "`agentic pr-body <item> --records` runs once `trail/gate.md` is committed, because the body's copy of the records includes that record". H3 runs the command before the gate. The paragraph now says the command reads `trail/gate.md` as it stands before the gate writes, and that the body written after the verdict reads the run block the gate added.
- `agents/inspector.md`: step 1's "write `inspection.md` ... and return"; *Job*'s "before you were spawned"; the description's "the orchestrator has run the broad gate"; and step 5's "steps 1 and 2's among them".
- `skills/verify/orchestration.md`: "before the inspector's spawn", "before the inspector is spawned" and "what it inspects after it". `skills/verify/scripts/broad_gate.py`: "before it spawns the inspector", "which the inspector writes after it" and "this run comes before the inspector is spawned".

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.** The reader of each choice is the proofer.

- **The row on where a case stands and what the eval scaffold builds.** The five new cases stand in `tests/behaviour/test_the_inspector_inspects.py` *TestDefinition*:
  - `test_step_5_reads_the_gate_record_and_runs_nothing`, for H4 and A10;
  - `test_the_gate_and_the_inspector_start_together`, for A9;
  - `test_a_record_with_no_run_yet_is_read_again_after_the_gate`, for A11 and A12;
  - `test_the_core_row_and_each_citation_name_the_gate_reading_by_its_lead`, for H4 and the `Held by` cell as the handover above leaves it;
  - `test_the_texts_on_the_gate_say_the_inspector_runs_beside_it`, for the `## Removes` row on "nothing else running".

  The eval case of A1 is `evals/behaviour/inspector/rule-inspector-record-sentence/`. It is written by `evals/scripts/rule_cases.py`, since `evals/README.md` says the rule cases are generated and never edited by hand. It is the cleared case with one sentence added to its phase record: "`src/textutil.py` also holds `whisper` ...". HEAD contradicts that sentence, and no later step acts on it. `shape-verdict` reads `cleared`. `truth-record-sentence`, a `not_contains` grader, holds that `inspection.md` names `whisper` nowhere. Its case stands in `tests/evals/test_rule_cases.py`.
- **The row on wording.** Step 1's lead is **Name the audited commit.**
- **The row on further places outside `docs/`.** Beyond G11's list, the build rewrote these places:
  - `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, which ran the record, then `agentic pr-body --records`, then the inspector;
  - `skills/code-review/orchestration.md`, the paragraph that cited "`agents/inspector.md` step 1";
  - `README.md` and `README.ko.md`, the local-mode paragraph that cited step 1, and the inspector's row of the agent table, which said "after the broad gate";
  - `CONTRIBUTING.md`, `bin/test` and `tests/run_tests.py`, which said the full suite runs "before the inspector is spawned";
  - the body of the `shape-runs-no-broad-run` grader of each inspector eval case, which said the run is the orchestrator's "before the spawn".

**Cases changed to follow the move.** `test_step_1_reads_the_record_and_runs_nothing` pinned the reading at step 1, which `## Removes` moves. It is rewritten in the same file as `test_step_5_reads_the_gate_record_and_runs_nothing`, which pins the reading at step 5 and pins step 1's new text. These cases changed too:
- `tests/text/test_the_rules_have_one_owner.py`: `test_the_orchestrator_writes_the_body_file_after_the_verdict` and `test_the_order_writes_the_prefix_row_before_the_preflight_and_pr_md_after_the_verdict` find the new order by its new words.
- `tests/text/test_a_moved_rule_leaves_its_definition.py`: `test_each_reader_of_a_window_case_names_the_file_and_the_condition` ends step 4 at step 5's new lead.
- `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` finds the failed gate's paragraph by its new lead.
- `tests/evals/test_rule_cases.py`: the list of inspector cases gains the new case, and `Test_inspector_case.shapes` reads each case's verdict from `INSPECTOR_RUNS`. It used to read the verdict from a name ending in `-cleared`, and the new cleared case's name does not end that way.

**Seen red, contract rule 15.** The cases were written first and run against the texts at `d3aacdf80`:

```
bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/evals/test_rule_cases.py -q -p no:xdist
```

It gave `10 failed, 173 passed`. Each new case failed on the first line it pins:
- step 1's lead, which read **Read the gate's record.**;
- the tail's opening sentence;
- `as *Job* writes one`;
- the core's cell, which read "`agents/inspector.md` step 1";
- `nothing else running` in `skills/verify/orchestration.md`;
- the list of inspector cases, which lacked `rule-inspector-record-sentence`;
- a `KeyError` on that case.

The three changed cases that find text by its new words failed with `ValueError: substring not found`. The absence lines, such as `"and return" not in step` and `"was read at HEAD" not in earned`, would pass against a text that only lacked the new sentence. So each one was shown red with its own guard alone broken, in the mutation runs below. Two assertions were added after the build commit `8eb94dd8e`. Commit `2dd17dc8c` adds the one on the lines a run adds after step 3, and commit `99f1b4507` adds the one on a reason that stands on the audit. Each was shown red by the mutant that deletes the sentence it pins. After the edit, the narrow set gave `281 passed` and exit 0:

```
bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/evals/test_rule_cases.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/behaviour/test_evals_layout.py tests/behaviour/test_docs_line_wrap.py tests/text/test_broad_gate_rule.py -q -p no:xdist
```

**Mutation, `agentic mutate`.** Each mutant breaks one sentence that a case pins, and no mutant survived.

- `agents/inspector.md` at `2dd17dc8c`, with `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -x -p no:xdist -k 'step_5_reads or no_run_yet'"`. 13 mutants, 13 red, 0 survived:
  - step 1's lead made the gate's lead;
  - "no record at this step" made "the record";
  - "prompt names for it" made "prompt names";
  - "Read it once, now," made "when the gate ends";
  - "wait for nothing" made "wait for the gate";
  - "that the run added after step 3 read" made "that step 3 read";
  - `<named>..<audited>` made `<named>..HEAD`;
  - "the gate still runs or after it failed" made "the gate failed";
  - "the audit stand in `inspection.md` all the same" made "are left out";
  - "and after it each reason" made "and nothing after it";
  - "as *Job* writes one" made "as step 1 and *Job* write one";
  - the clause on an earlier release's block made "as one stands";
  - the `cleared` rule's reading against the audited commit made "`trail/gate.md` was read at HEAD".
- `agents/inspector.md` at `99f1b4507`, `-k no_run_yet`. 2 mutants, 2 red: "stands on the audit" made "on no audit", and "the step whose lead is" made "step 1 whose lead is".
- `skills/code-review/gate-to-pull-request.md` at `99f1b4507`, `-k 'start_together or no_run_yet'`. 11 mutants, 11 red:
  - "in the background and spawn" made "and then spawn";
  - "at the same commit" made "after it";
  - the path's clause dropped;
  - the sentence on what runs beside the gate made "Nothing else runs beside the gate";
  - "On exit 0" put back before the commit sentence;
  - "has since passed" made "has failed";
  - the failed gate's lead made "spawn nothing.";
  - "takes one of the three readers" made "takes a round";
  - "runs before the gate" made "runs after the gate";
  - "repaired before the inspector" made "repaired after the inspector";
  - "with nothing else running" put back into the preflight's sentence.
- Single mutants with `-k 'core_row or beside_it'`, each red:
  - at `99f1b4507`, the core's cell made "`agents/inspector.md` step 5", against the case as it then stood. At `5a265f26f`, with `-k core_row`, the cell made "`agents/inspector.md` step 1";
  - the citation in `skills/code-review/orchestration.md` made "`agents/inspector.md` step 1";
  - the same citation in `README.md`;
  - the Korean citation in `README.ko.md`, put back to "검수자의 1단계".
- Two mutants each with the same `--tests`, each red:
  - `skills/verify/orchestration.md`: "nothing else running" put back, and "the inspector" made "the proofer";
  - `templates/setup/config.md`: the same two mutants;
  - `skills/verify/scripts/broad_gate.py`: the same two mutants.
- `skills/implement/orchestration.md`, with `--tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -x -p no:xdist -k order_writes_the_prefix_row"`: "spawns the inspector at the same commit" made "then the inspector runs". Red.
- `evals/scripts/rule_cases.py`, with `--tests "bin/test tests/evals/test_rule_cases.py -q -x -p no:xdist -k 'record_sentence or holds_no_pr_md'"`. 6 mutants, 6 red:
  - the run's sixth field dropped;
  - its verdict made `withheld`;
  - the sentence's append made `""`;
  - `RECORD_WORD` made `shout`;
  - the grader's `match="not_contains"` dropped;
  - `if sentence:` made `if not sentence:`.
- `test_the_texts_on_the_gate_say_the_inspector_runs_beside_it` reads the words "the inspector" within 200 characters after the sentence. A rewrite that keeps those words in another sense would pass. That reading is the proofer's.

**The phase boundary set.**

- At `99f1b4507`, `bin/test tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_evals_layout.py -q` gave `51 passed` and exit 0, and `bin/test tests/text tests/behaviour -q` gave `1216 passed, 23 skipped` and exit 0.
- The test files outside those two directories that the phase changed or that read a path it changed ran under the same runner, in one command:

  ```
  bin/test tests/evals tests/skills/test_broad_gate.py tests/hooks/test_core_start.py tests/lib/test_core.py tests/test_run_tests.py tests/skills/test_passages.py tests/github/test_rules_notices.py tests/skills/test_rules.py tests/test_censuses.py tests/lib/test_config.py tests/github/test_release_report.py tests/hooks/test_spawn_marks_orchestrator.py tests/hooks/test_wait_for_spawned_agents.py tests/skills/test_chain_check.py tests/lib/test_fields.py -q
  ```

  It gave `1 failed, 1422 passed` and exit 1. The failure was `test_the_trees_core_stays_under_the_harness_cap`, the handover above, and `5a265f26f` repairs it. The *Verified by* cell names neither `tests/evals/test_rule_cases.py`, which this phase changed, nor `tests/lib/test_core.py`, which reads `skills/core/SKILL.md`. Both belong to the suite `bin/test` runs, so no command is missing. The list of files was drawn by `git grep -l` on the changed paths' names over `tests/*.py`, and each file was judged by name for whether it reads one of them. That list is a sample.
- At `5a265f26f`, the three commands gave `51 passed`, `1216 passed, 23 skipped` and `1423 passed`, each with exit 0. After this record, `gaps.md` and `changelog.md` were committed at `3c67ed044`, `bin/test tests/text tests/behaviour tests/github/test_publish_release_note.py tests/skills/test_unverified_check.py -q` gave `1350 passed, 23 skipped` and exit 0. `agentic unverified` over the work item exited 0 and printed three open rows. The closing read of the range then found prose that still named step 1, and `9ffaa021d` rewrote it: a docstring and a comment of `tests/behaviour/test_the_inspector_inspects.py`, a docstring of `tests/text/test_the_rules_have_one_owner.py` and a line of `skills/verify/orchestration.md` past the wrap. On the tree that commit holds, run before it was made, `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_docs_line_wrap.py tests/text/test_broad_gate_rule.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py -q -p no:xdist` gave `208 passed` and exit 0. The second command printed one warning from `tests/behaviour/test_a_cited_section_stands_in_its_file.py`. It names `skills/code-review/SKILL.md:491` as a contract citation in a spelling the check does not read. This phase does not change that file.

**The eval suite changed.** `evals/README.md` *Two sides compare only over one suite* says `compare` refuses two sides whose `evals/behaviour/inspector/` trees differ. The orchestrator's run of A1, which `gaps.md` `## Not verified` holds, therefore needs a baseline side run over this suite. The four earlier cases also changed, but only in the body of one grader each.

**The inspector's file in the gate's tree.** `frame/design.md` G5 says the inspector's runs write no file of the branch's working tree. The inspector still writes `inspection.md` in the clone its prompt names, and that clone can be the branch's worktree while the gate's suite runs there. `tests/text/test_a_cited_commit_outlives_the_squash.py` walks the records and leaves `inspection.md` out (`read`). No other test file was read for whether it walks an uncommitted `inspection.md`. Whether that load or that file makes the suite fail more often is `frame/questions.md` Q1, a measurement for #1940.

**Places left standing, with why.**
- `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* still says the gate runs "with nothing else running" and that the orchestrator commits the record and then spawns the inspector. `docs/forms/the-inspection.md` *The inspection* still says the inspector runs after the broad run has written `trail/gate.md`. Both belong to the settle, through the operations of `frame/design.md` `## Rule changes`.
- `skills/verify/scripts/broad_gate.py` and `templates/setup/config.md` still say the preflight runs "before the inspector is spawned", and the preflight still does.
- `README.md` *How it works* still says "The inspector reads the gate's record and every other party's". That is still true: the inspector reads the outgoing records whole and the other records for the claims it re-runs.
- The comment at `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py:179` says what #969 moved. It is history, and it states no present order.
