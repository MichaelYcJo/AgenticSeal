# Inspection: 1798200842-a-mutant-runs-on-after-its-first-red-case

## Claims re-run

Each run was taken in a clone at the audited commit, and the clone's `git status` was empty before the first and after the last. `NEW` is `tests/text/test_a_mutation_run_stops_at_its_first_red_case.py`, and `BYTECODE` is `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`.

| Claim | Source | Command | Result |
|---|---|---|---|
| The cases that hold the new text fail against the code before the change | `trail/phases/phase-1.md` *Cases* | `bin/agentic red --from 211f7b704` with the record's `--tests` and its five paths | holds: exit 1 on the old paths, exit 0 at HEAD. 13 cases failed, the record's twelve and the one the fix pass added |
| The two cases of the fix pass fail against the code before the fixes | `trail/rounds/round-1.md` findings 1 and 2, `answer:` | `bin/agentic red --from f5903ef05 --tests "bin/test BYTECODE tests/behaviour/test_the_inspector_inspects.py -q" agents/inspector.md skills/verify/scripts/mutation_check.py` | holds: the case on the blank space rule and the case on step 3 failed, and no other |
| A1 fails with `-x` out of the example in `skills/verify/agentic-mutate.md` | `trail/phases/phase-1.md` *Cases* | the record's `bin/agentic mutate`, `-k every_example` | holds: red, and the failing line names that file's example |
| A1 fails with `-x` out of the example in `skills/implement/SKILL.md` | the same | the record's `bin/agentic mutate`, `-k every_example` | holds: red, and the failing line names that file's example |
| A1 fails with `-x` out of the script docstring's batch form, and the `--tests` help case with `-x` out of its example | the same | one `bin/agentic mutate skills/verify/scripts/mutation_check.py` with the record's two pairs, `--tests "bin/test NEW -x -q -p no:xdist"` | holds: 2 red, each at the case the record names |
| The moved assertion on the copy's path fails on its break | the same | the record's `bin/agentic mutate skills/verify/scripts/mutation_copy.py`, `-k two_signals` | holds: red at the assertion on the copy's path |
| The batch form with `--out` works on the real path, and each file names one failed case | `trail/phases/phase-1.md` *The run on the real path* | the record's `bin/agentic mutate skills/verify/scripts/mutation_output.py`, two pairs | holds: 2 red, one failed case in each of `mutant-1.txt` and `mutant-2.txt` |
| The inspector's batch sentence and the hand-made break's flag are each held by a case | `trail/rounds/round-1.md` and `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate agents/inspector.md`, the batch sentence and "with the same flag" taken out, `-k step_3` | holds: 2 red at `test_step_3_reruns_the_claims_of_one_file_and_cases_in_one_call` |
| The proofer's batch and its flag are each held by a case | `trail/rounds/round-1.md` `## Probes` | `bin/agentic mutate skills/code-review/SKILL.md`, the one call turned into a call each and the flag's clause taken out, `-k breaks` | holds: 2 red at `test_a_round_batches_the_breaks_of_one_file` |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Each example of the command that an agent copies stops at the first failure, where the runner has such a flag, and a case holds that | `skills/verify/agentic-mutate.md:17`, `skills/implement/SKILL.md:416`, `skills/verify/scripts/mutation_check.py:67` and the `--tests` help; `tests/text/test_a_mutation_run_stops_at_its_first_red_case.py` | holds: each carries `-x`, and the file says what a runner with another flag, or with none, takes. The first form in the script's docstring is a synopsis whose cases are the placeholder `<command>`, and no example to copy |
| A proofer and an inspector are sent to the batch form | `skills/code-review/SKILL.md:314`, `agents/inspector.md:103` | holds: each is sent to `skills/verify/agentic-mutate.md`, whose example is the batch, and each puts in one call the breaks of one file that the same cases answer |
| `skills/verify/agentic-mutate.md` holds what a party needs to run the command and read its verdict, and what left it stands in the docstring | the file at HEAD beside the file at the base; the docstrings of `mutation_check.py`, `mutation_copy.py` and `mutation_output.py` | holds: the call, the verdicts, the exit codes, the batch, `--out` and the repair of a left copy stay. The splitting of `--tests`, the compile and its grammar, the order of a run, the copy and the start, the edges of `--out` and the process group stand in the docstrings |
| Direction: the opening no longer points to a section of `docs/running/what-a-script-gates.md` | `skills/verify/agentic-mutate.md:3` | holds: the pointer is gone, and the row of `agentic mutate` in that document still says who runs it |
| Direction: nothing of a catch is lost, and a party that meets a `not restored` line has the line | `skills/verify/agentic-mutate.md` on a stopped run and on a left copy; the diff of `mutation_check.py` | holds: the script's diff changes docstrings, help text and one comment, so its verdicts are as they were. The file says when a run has to select one case or leave the flag out |

`changelog.md` was read against HEAD and the issue, and neither contradicts a sentence of it. The route of `routing.md` fits the diff.

## Notes

No note.

```aicd
target: 79530f0600ae9bf16644f5dd1b2499897f55a811 against 17474b9565e6c342dbf8175023aaf6b1c17be708
Verdict: cleared
```
