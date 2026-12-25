# Phase 1: 1798200842-a-mutant-runs-on-after-its-first-red-case

## What this phase found

**Departures and gaps of the frame.**

- A7 of `frame/design.md` says the party knows that the line says whether to restore. Not every `refused:` line says so: the one for a copy that cannot be opened, in `skills/verify/scripts/mutation_copy.py#start`, says only that nothing was written. `skills/verify/agentic-mutate.md` therefore says that the line names the copy and says what was written, and that the party reading it decides whether the file needs restoring. Judged against that function and contract rule 19. The round reads it.
- H5 names one fact that no docstring stated. A second was stated only in part: that a `--out` file that cannot be written leaves the target restored. The sentence is added to the docstring of `mutation_check.py#_report_batch`, the home `## Removes` gives the `--out` edge cases.
- H1 (e) reads as "a `.py` mutant that does not compile is refused". That is false where the file does not compile as it is, so the command's file adds "unless the first line printed says the mutants were not compiled". Judged against `mutation_check.py#compiled`.
- The command's file does not name `mutation_copy.py` or `mutation_output.py`. A shipped document that names a script with no `agentic` subcommand fails `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`. It cites "the modules it loads from the same directory".

**Choices from the `left to the build` rows of `frame/plan.md`.** The wording and order of H1 to H5 are as committed. No place outside the policy root that states a fact of R1 to R3, beyond the frame's tables, was found by the searches below.

**Cases.** The new file is `tests/text/test_a_mutation_run_stops_at_its_first_red_case.py`. A4 is in `tests/text/test_review_axes.py`, and A5 and A6 are in `tests/behaviour/test_the_inspector_inspects.py`. The twelve new or rewritten cases that hold new text were seen red against the code before the change:

```
bin/agentic red --from 211f7b704 --tests "bin/test tests/text/test_a_mutation_run_stops_at_its_first_red_case.py tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/text/test_review_axes.py tests/behaviour/test_the_inspector_inspects.py -q" agents/inspector.md skills/code-review/SKILL.md skills/implement/SKILL.md skills/verify/agentic-mutate.md skills/verify/scripts/mutation_check.py
agentic red: red (exit 1 with the paths as 211f7b704 holds them, exit 0 at HEAD e071e3136; 0 of 5 paths did not stand at 211f7b704, and 0 files of HEAD's were taken out; 1.8s)
```

A1 was seen red with `-x` taken out of the example in `skills/verify/agentic-mutate.md`, a mutation claim:

```
bin/agentic mutate skills/verify/agentic-mutate.md --replace '.py -x -q -k <cases>' '.py -q -k <cases>' --tests "bin/test tests/text/test_a_mutation_run_stops_at_its_first_red_case.py -x -q -k every_example -p no:xdist" --out <scratch>/m1
1 failed, 7 deselected in 0.02s
```

It was also seen red with `-x` taken out of the example in `skills/implement/SKILL.md`, the same case's mutation claim:

```
bin/agentic mutate skills/implement/SKILL.md --replace '<module> -x -k <cases>' '<module> -k <cases>' --tests "bin/test tests/text/test_a_mutation_run_stops_at_its_first_red_case.py -x -q -k every_example -p no:xdist" --out <scratch>/m2
1 failed, 7 deselected in 0.02s
```

It was also seen red with `-x` taken out of the batch form in the script's docstring, a mutation claim:

```
bin/agentic mutate skills/verify/scripts/mutation_check.py --replace '--tests "<command> -x"' '--tests "<command>"' --tests "bin/test tests/text/test_a_mutation_run_stops_at_its_first_red_case.py -x -q -k every_example -p no:xdist" --out <scratch>/m3
1 failed, 7 deselected in 0.02s
```

The case on the `--tests` help was seen red with `-x` taken out of its example, a mutation claim:

```
bin/agentic mutate skills/verify/scripts/mutation_check.py --replace 'tests/test_x.py -x -q -k y' 'tests/test_x.py -q -k y' --tests "bin/test tests/text/test_a_mutation_run_stops_at_its_first_red_case.py -x -q -k tests_help -p no:xdist" --out <scratch>/m4
1 failed, 7 deselected in 0.02s
```

The one seam is the assertion on the copy's path, which moved from the command's file to the docstring of `mutation_copy.py`. The case `test_the_texts_state_the_copy_the_next_start_and_the_two_signals` in `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py` was seen red on its break:

```
bin/agentic mutate skills/verify/scripts/mutation_copy.py --replace '**Place.** `<git dir>/agentic-mutate/<name>.copy`' '**Place.** a copy' --tests "bin/test tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py -x -q -k two_signals -p no:xdist" --out <scratch>/m5
1 failed, 4 deselected in 0.02s
```

The same case's `SIGTERM` and `SIGHUP` assertions also moved to the docstring of `mutation_check.py`. Each word stands there more than once, and no break of them was run.

**The run on the real path** that the *Verified by* cell names was taken in a scratch clone at `e071e3136`. Both mutants were red, and `mutant-1.txt` and `mutant-2.txt` each named one failed case:

```
bin/agentic mutate skills/verify/scripts/mutation_output.py --replace 'if os.path.lexists(directory) and not os.path.isdir(directory):' 'if False:' --replace 'if held:' 'if False:' --tests "bin/test tests/skills/test_mutation_output.py -x -q -k refuses -p no:xdist" --out <scratch>/real-out
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.2s)
```

**Phase runs.** `bin/test` over the files of the *Verified by* cell, the four test files the change touched and the new one among them, at `dbcad67f5`: 418 passed, 30 skipped, exit 0. The `Fast checks` command at the same commit exited 0.

**Account of the search.** The facts are R1 to R3 and `## Removes` of the frame.

The example and the text on what `--tests` holds to stop at the first failure:

```
git grep -n -E -e '--tests.* -x|.-x. in|tests/test_x.py -q -k y|A call takes one break|for each break|-q -k <cases>' -- agents skills docs CONTRIBUTING.md tests
git grep -l -e 'agentic-mutate' -e 'agentic mutate' -e 'mutation_check' -- . ':!agentory'
```

- `docs/releasing/release-checklist.md`: its sweep asks which cases notice a mutant, so it leaves the flag out, as `frame/design.md` *Cases left out* says.

How a round and the inspector take a break:

```
git grep -n -E 'one at a time|break the unit as the claim names|re-running a claim|Aim the breakage' -- agents skills/code-review skills/verify skills/implement docs/running tests/text tests/behaviour
git grep -n -e 're-run a mutation' -e 'Re-run a mutation' -e 'with `agentic mutate` or' -e 'runs? the break again' -e 're-running a claim' -- . ':!agentory'
```

No place beyond those the frame's table names as `stands` states the old fact.

What the command's file holds:

```
git grep -n -E 'agentic-mutate\.md|"agentic-mutate' -- agents skills docs CONTRIBUTING.md tests
git grep -n -e 'holds the command' -e 'agentic-mutate\.md' -e 'and its bound' -e 'mutant run.*-x' -e 'with `-x`' -e 'pass `-x`' -e 'one break' -e 'break at a time' -- . ':!agentory'
```

- `skills/verify/SKILL.md` *A unit: `agentic mutate`*, "one break at a time": each mutant is still written alone.
- `skills/verify/scripts/mutation_copy.py`, "writes one break at a time": the same.
