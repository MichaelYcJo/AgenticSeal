# Phase 4: 1796021870-a-frame-states-the-plan

## What this phase found

**The frame holds for phase 4 against HEAD `d56a18abd`.** Design F17 reads as the tree stood: crafter step 9 runs a fix pass in place of step 7, step 7 holds a phase's runs on the real path and the row of `gaps.md` `## Not verified`, and the sentence of `skills/implement/fix-pass.md` *The narrow set, then the read of the range* on the commands a fix pass runs named the suites' commands alone (read). Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**The fourth fold `d56a18abd` added the design `## Removes` row for the sentence on the spawn's line.** `trail/phases/phase-3.md` records that design `## Removes` named no row for it. That was true at phase 3's close, and phase-3.md stays as that phase's record. Judged against `docs/running/the-agent-set.md` *What each party writes, and when*.

**Decision: the sentence is rewritten in place, and the paragraph keeps its one rule.** The fix pass takes what the *Verified by* cells of the phases whose paths the fixes changed give the builder: the suites' commands, and the run on the real path of each promise whose run covers a changed path. The sentences after it say what goes back `unverified` and when the fix pass writes the row. No paragraph stands beside the old one. Judged against design *Scope* item 26 and the owner's ask, carried in the spawn, that the rewrite stand in place.

**Decision: the row's answerers are named in the fix pass's own words, with the citation crafter step 7 gives.** The orchestrator's pass opens `skills/implement/fix-pass.md` and no crafter definition, so the sentence names the orchestrator and the person a row of `frame/questions.md` names. It cites `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* for where the orchestrator takes the run. Its words are not step 7's, so `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads no shared run (executed). Judged against design *Scope* items 22 and 26, and against the guide's one-place paragraph in `agents/framer.md` *Job*.

**Decision: an open row stands for the run, and a row closed before the fix does not.** A closed row records a run over the path as it stood before the fix, and a row is closed by marking it, never deleted (`skills/implement/SKILL.md` *4. The closing memo — only what the diff cannot show*). So the fix pass writes a new row where only a closed one stands. Judged against design *Scope* item 26.

**No sentence of the files the fix pass is read with contradicts the new one (read).** Crafter step 9 sends a fix pass to `skills/implement/fix-pass.md` in place of step 7's run, and the file now holds that run. Crafter step 10 labels a promise in a fix pass's hand-back as in a phase's. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* already has the orchestrator take each run a phase or a fix pass handed back `unverified`, and close the row the builder writes. `skills/implement/SKILL.md` *Find the runner, and type the narrow form* cites the section for the commands a fix pass types, and those commands stand in it.

**The case of *Scope* item 26** is `tests/text/test_a_moved_rule_leaves_its_definition.py::test_a_fix_pass_takes_the_runs_its_fixes_reach_and_writes_the_row_of_each_it_does_not`. It stands beside the case that reads the same section, `test_whoever_makes_the_fix_pass_makes_the_reading_of_the_range`. Its citation fact reads the words around the citation. The section's next paragraph cites the same orchestrator's section for the fold, so the bare citation stayed green with the new sentence gone. Commit `3065aad6f` narrowed it.

**Seen red** (executed). The case first ran against the tree at `d56a18abd`, before the text changed, and failed on the run it names. After the build commits, one batch ran as `bin/agentic mutate skills/implement/fix-pass.md --replace <old> <new> ... --tests "sh -c '... bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k fix_pass_takes_the_runs >> <log> 2>&1'"`. The baseline passed, and each mutant printed `red`. Each failing line was read in the log for the guard named. `git status --short` printed nothing after the run.

| Mutation | Failing line |
|---|---|
| the sentences from "Where a cell gives the run" to the paragraph's end, deleted | `` '`unverified`' `` |
| "and the run on the real path of each promise whose run covers a path the fixes changed" removed | the run's phrase |
| `unverified` removed from "goes back" | `` '`unverified`' `` |
| `gaps.md` `## Not verified` turned to "the closing memo" | `` '`gaps.md` `## Not verified`' `` |
| the citation turned to *Orchestrator: how the work is routed* | the citation with "where" and "places it" |
| "whose row of `frame/questions.md` holds" turned to "who holds" | `` '`frame/questions.md`' `` |
| "a row closed before the fix does not" turned to "so does a row closed before the fix" | `'a row closed before the fix does not'` |
| `*Verified by*` removed from the first sentence | `` '*Verified by*' `` |

**No mutation run is owed.** The phase changes prose and the case that reads it, and adds no unit of code (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*, the *Prose only* row). The runs above are the red showings contract rule 15 asks of the new case.

**Phase boundary** (executed, scoped). With the records written, `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q` passed 15, and `bin/test tests/text tests/behaviour -q` passed 917 and skipped 11. Its one warning names `skills/code-review/SKILL.md`, which this phase does not change. Other test files read a path the phase changed, the work item's records among them. They ran under `bin/test`, the suite that owns them, though the phase's *Verified by* cell names only the two forms above for it: `tests/lib/test_core.py`, `tests/lib/test_gaps.py`, `tests/lib/test_routing.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_mutation_check.py`, `tests/skills/test_pact_check.py`, `tests/skills/test_passages.py`, `tests/skills/test_payload_meter.py`, `tests/skills/test_session_cost.py`, `tests/skills/test_settle.py`, `tests/skills/test_unverified_check.py`, `tests/skills/test_range_read.py`, `tests/skills/test_pr_body.py`, `tests/test_conftest.py`, `tests/test_censuses.py`, `tests/skills/test_rules.py` and `tests/evals/test_rule_cases.py` passed 1736. `uvx ruff check` and `uvx ruff format --check` on the changed test file passed. `bin/agentic unverified` read this work item's `gaps.md` as 5 open and 0 closed, and `bin/agentic rules --check` exited 0.

**The runs on the real path.** The phase delivers no *Done when* item of its own. What `skills/implement/fix-pass.md` states is run by the case above, which reads that file in the tree, so no row of `gaps.md` is added. What a fix pass then does under the file is part of the issue's item on the run on the real path, whose run `frame/questions.md` row 2 and its open row of `gaps.md` hold for the orchestrator.

**No keep file.** The phase promises no absence over the tree, as its *Verified by* cell states, so no line was added to, changed in or removed from a keep file.
