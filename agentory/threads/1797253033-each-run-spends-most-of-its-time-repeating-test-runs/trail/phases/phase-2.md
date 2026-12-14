# Phase 2: 1797253033-each-run-spends-most-of-its-time-repeating-test-runs

## What this phase found

The frame held as its *Judgments of the run* rows leave it; no correction row stands. The build departs from it nowhere, and no `chosen` row or handover failed to keep. H1 is built as stated.

Choices taken from `left to the build` rows:

- How the call finds, before the baseline runs, that the directory can be written: `mutation_output.prepare` makes a file in it with `tempfile.mkstemp` and removes it at once. Grounds: a mode bit read with `os.access` does not hold on Windows, and the call has to say what its own write would meet. No caller or later phase reads how the call finds it. Judged against `frame/plan.md` *Alternatives considered*, the row on that choice.
- The input cases of `--out` that H1 and rows A8 to A12 do not name, which the proofer reads here: a name counts as a file of H1's form where it matches `mutant-<n>.txt`, `<n>` an integer without a leading zero, so `mutant-01.txt` and `mutant-1.log` do not refuse the directory and a directory named in that form does; the check is `mutation_output.NAME`. A path that stands as a dangling symlink reads as something other than a directory. The `--out` check runs before the start that restores a copy an ended run left, so a refusal leaves the target as it stood. A batch of one pair writes `mutant-1.txt` with the line a single run prints. A directory refused after it was made, by a later refusal of the call such as an `OLD` that does not land, stays made and empty. Grounds: H1 states what the caller sees and nothing of these; judged against H1 and `skills/implement/SKILL.md` *The frame is judged before it is built to*, the paragraph on a choice no other party breaks on.

`seen red`. The four cases of `tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py` failed against `skills/implement/SKILL.md` and `skills/verify/agentic-mutate.md` as the commit before the phase holds them:

```
bin/agentic red --from 66887af85 --tests "bin/test tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py -q -p no:xdist" skills/implement/SKILL.md skills/verify/agentic-mutate.md
agentic red: red (exit 1 with the paths as 66887af85 holds them, exit 0 at HEAD 5775bacca; 0 of 2 paths did not stand at 66887af85, and 0 files of HEAD's were taken out; 1.0s)
```

Mutation claims, from `agentic mutate` over the two units the phase adds, each batch with `--out` and each red read in its mutant's file for the case it names. The first batch broke `mutation_output.py` seven ways: the number pattern of `NAME` cut to one digit, the check on a path that is not a directory taken out, `exist_ok` turned off, the probe file left, the refusal of a held name taken out, the line and the output joined with no newline, and the file named for the next number.

```
bin/agentic mutate skills/verify/scripts/mutation_output.py --replace '[1-9][0-9]*' '[1-9]' ... --tests "bin/test tests/skills/test_mutation_output.py -x -q -p no:xdist" --out <scratch>/mutants-output
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (25.1s)
```

The second batch broke `mutation_check.py`'s use of it six ways: the call to `prepare` taken out, the single run's file numbered 2, the batch's output left out of the file, the batch not handed the directory, the single run's line replaced, and the single run's write taken out.

```
bin/agentic mutate skills/verify/scripts/mutation_check.py --replace 'mutation_output.prepare(args.out)' 'pass' ... --tests "bin/test tests/skills/test_mutation_check.py -x -q -p no:xdist -k Test_out_option" --out <scratch>/mutants-check
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (21.8s)
```

`<scratch>` is the builder's scratch directory, a leaf of the session's scratchpad named for the work item and the phase.

Suites, `executed`, scoped, each under `bin/test`, the one command that owns each of these files: `tests/skills/test_mutation_output.py`, `tests/skills/test_mutation_check.py`, `tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py`, with `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` and `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py` beside them, which read paths the phase changed. `ruff check` and `ruff format --check` over the changed files passed. The files that read a changed path and the tree-wide files are the broad run's.

Real path of rows A8 to A11, `executed`: `bin/agentic mutate skills/verify/scripts/mutation_output.py` with three `--replace` pairs, `--tests "bin/test tests/skills/test_mutation_output.py -x -q -p no:xdist"` and `--out <scratch>/real-path`. It printed two `red` mutants and one `SURVIVED` (a comment), and exited 1. `mutant-1.txt`, `mutant-2.txt` and `mutant-3.txt` stood in the directory and no baseline file; each opened with the line the call printed for that mutant, and the cases' output followed, the failing case's name in the two red files. The same call again on that directory ended `refused: --out <scratch>/real-path already holds mutant-1.txt ...`, exit 2, with the three files as they were and the target unchanged. Row A12's cut batch is held by a case with an interrupt in the second mutant's wait, not by a run on the real path.

Rule changes: the operation of `## Rule changes` on the row of `agentic mutate` in `docs/running/what-a-script-gates.md` is the settle's, as `skills/implement/SKILL.md` *Document layout* gives a work item whose subject is the code, so the phase did not edit that document.

Sentence search (contract rule 19, a sample): `git grep -n -e 'One line is printed per pair' -e 'one line per mutant' -e 'prints .mutant'` printed `skills/verify/agentic-mutate.md` and two docstrings of `mutation_check.py`. The paragraph and the module docstring now say where the output of a red or a surviving mutant stands; the docstring of `_report_batch` names `out`. No other text states what a batch prints.

Departure from the spawn: none. The orchestrator's prompt named `changelog.md` for the last phase, as `agents/crafter.md` *Job* does, so it is written here, with its `### Process changes` table for the two agent definitions phase 1 changed.
