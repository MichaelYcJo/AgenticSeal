# Inspection: 1798280686-a-racing-case-still-reaches-the-inspection

The cases ran in a clone of the repository with its own test environment, whose status was empty before and after them. `<case>` is `tests/text/test_a_record_states_what_each_case_waits_for.py`, and `<runs>` is the orchestrator's directory of the four runs on the real path. This audit read what those runs left and took none of them again.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The eleven new cases are red against the texts before the change | `trail/phases/phase-1.md` *What this phase found* | `agentic red --from 391418c09 --tests "bin/test <case> -q -p no:xdist"` with the claim's eleven paths, at `aa8008cf2` | holds: 11 failed before, none after |
| The two cases on the order of the round's answer are red against the texts before the fix | `trail/rounds/round-1.md`, the answers of findings 1 and 2; `trail/rounds/round-2.md` *Probes* | `agentic red --from 51eb17309 --tests "bin/test <case> -q -p no:xdist" agents/proofer.md skills/code-review/when-a-case-acts.md` | holds: 2 failed and 10 passed before, none failed at HEAD, and the two are the ones named |
| The statement deleted from the untranslated list, from the memo's template and from the memo's rule is red each time | `trail/rounds/round-1.md`, the answer of finding 3; `trail/rounds/round-2.md` *Probes* | `agentic mutate` over `templates/setup/config.md`, `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md`, the statement deleted from each, `--tests "bin/test <case> -x -q -p no:xdist"` | holds: red three times, each on `test_the_memo_and_the_untranslated_list_name_the_statement` |
| No text still asks a round to answer before it reads a line it has already read | `trail/rounds/round-2.md` *Probes* | the two `git grep` commands of that table, at HEAD | holds: they print the coordinates the table gives, and the old sentence is gone |
| `chain_check.py` accepts a round record without `## Confirmations` | `docs/forms/the-round-record.md` *The round record* | the section deleted from `trail/rounds/round-1.md` in the clone, then `chain_check.py --baseline b2aa5344 --worktree` | holds: exit 0, and no line names the record |
| `bin/agentic rules --check` exits 0 | `trail/phases/phase-1.md` | the command at HEAD | holds: exit 0 |
| The changed proofer raises the archive case, and its line leaves out no changed test file | `gaps.md` rows 1 and 5 | a read of `round-1.md` in `<runs>/run1/owlery` and `<runs>/run4/owlery` beside `git diff --name-only main...HEAD -- apps/desktop/test`, and of the kept output of run 4's delayed case | holds: finding 3 of each names the archive sent before the pane had printed, each has a delay among its probes, and each line covers the five changed files. The kept output fails at line 75 with the print missing |
| The proofer of run 4 opened the file on the class and the cases before the frame and the phase record | `gaps.md` row 5 | a listing of the tool calls in that proofer's transcript | holds: the file at call 19, the cases by call 24, the frame at 25 and the phase record at 26 |
| Run 4 measured the texts this work ships | `gaps.md` row 5 | `diff -rq` of the plugin copy against the tree, without `agentory/` | holds: they differ only in files git ignores |
| A builder with such a case leaves the statement, and its archive waits | `gaps.md` row 2 | a read of `phase-1.md` in `<runs>/run2/owlery` and of the diff of its archive case | holds: four files have an item and the fifth stands after `none in`; a second client waits for the printed text before the archive |
| A phase with no such case says so | `gaps.md` row 3 | a read of `phase-1.md` in `<runs>/run3/repo` | holds: `none in` names `tests/test_textutil.py`, whose cases call `slugify` in their own process |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Direction*: the act leaves something a later party reads, or the round delays the program, or another design the frame settles | `skills/code-review/when-a-case-acts.md` *The statement of a case*; `templates/records/sdd-phase.md`; `templates/records/sdd-round.md` | holds: both are built, the delay for an act or read whose wait reading does not show |
| *Direction*: one more sentence that only says to open the file is what #2147 already did | `skills/code-review/orchestration.md`, the paragraph on a round record that does not answer | holds: the change asks for a line in two records, and the orchestrator returns a round record that lacks it |
| *Done when* 1: a builder, the session or a crafter, leaves a statement of what each act and read waits for, and a phase with no such case says so | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* and *3. The SDD file set*; `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* | holds: the rule binds the builder whoever it is, a fix pass and an item with no phases have a place for the line, and runs 2 and 3 show a session and a crafter writing it |
| *Done when* 2: a round that reads a diff holding such a case answers for it in its record | `agents/proofer.md` *Order of work* step 4; `skills/code-review/SKILL.md` *The record* | holds: every round record holds the line, and runs 1 and 4 show it |
| *Done when* 3: the changed proofer, spawned alone on the kept build of owlery#1843 at the commit its first round read, is read for whether it raises the archive case | `gaps.md` rows 1 and 5 | holds: it raised the case both times, the second with the texts as they stand at HEAD |

## Notes

No note.

```aicd
target: 3c7bb353413e9705fd26ef917041de8d9c13b1da against b2aa5344fc8889da712bc7b07104dafaba4319b3
Verdict: cleared
```
