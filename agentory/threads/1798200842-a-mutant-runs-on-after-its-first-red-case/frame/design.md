# Design: a mutant stops at its first red case

The tree as read at `7d05d32ad`.

## Scope

In:

1. **The command's file.** `skills/verify/agentic-mutate.md` holds what H1 lists and nothing of what `## Removes` takes out of it. Its one example is H2's batch form. Its opening no longer points to `docs/running/what-a-script-gates.md`.
2. **The builder's rule.** In `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **Mutation-test every unit that adds behaviour** asks for the runner's flag that stops at the first failing case, `-x` under pytest, in place of `-x` alone. Its closing sentence on `skills/verify/agentic-mutate.md` has the builder open that file before its first run. The example there stays as it is.
3. **The proofer's rule.** In `skills/code-review/SKILL.md` *Probes and regression tests*, the paragraph opening **A round breaks the seams the diff touches.** sends the round to the batch form, as H3 states.
4. **The inspector's rule.** In `agents/inspector.md` *Order of work* step 3, the sentences on re-running a mutation claim send the inspector to the batch form, as H4 states.
5. **The script's own text.** `skills/verify/scripts/mutation_check.py`: the docstring gains what H5 names. The `--tests` help shows an example with `-x`. The docstring's sentence and the `--replace` help that name `-x` call it pytest's flag for stopping at the first failure. No behaviour of the script changes.
6. **The cases** that hold H1 to H5, and the cases of `## Removes` that read a text this work rewrites.

Out:

- The script adds no flag to `--tests` and stops no run itself: `frame/plan.md` *Alternatives considered*.
- `agents/proofer.md` is not changed. Step 1 of its *Order of work* and its paragraph on a verifying round already send the proofer to the section of item 3.
- `skills/implement/fix-pass.md` and `agents/crafter.md` are not changed. Both take their runs by the paragraph of item 2.
- The example in the help of `agentic red` is not an example of `agentic mutate`.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "send the mutants of one file in one call" | an inspector's sampled claims on one file that name different cases | one call for each set of cases | in one call with the cases joined, a case of one claim could turn another claim's mutant red, and a claim that does not hold would read as held |
| "stop at the first failure" | a run that has to know every case that notices a mutant, such as the sweep in `docs/releasing/release-checklist.md` *The release pull request*, "Each release clears what grew" | the run leaves the flag out, and each mutant runs all its cases | the first red case does not say which other cases would also fail, and that is what such a run asks |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A copied example stops | Given each example of `agentic mutate` that stands in a fenced block of a Markdown file under `agents/`, `skills/`, `docs/` or `templates/`, in the script's docstring as the batch form, or in the `--tests` help, when an agent copies it, then its tests command holds `-x` | a case that lists those examples from the tree, so an example added later is read too, and fails where it finds none |
| A2. Another runner | Given a repository whose runner is not pytest, when a party reads the command's file, then it finds that `-x` is pytest's, that the runner's own flag stands in its place, and that a runner with none runs to its end with the same verdict | a case on the file's text |
| A3. A named case is shown red | Given a run that has to show one named case failing, when the party reads the command's file, then it learns to select that case alone, since a stopped run shows nothing of the cases after the first red one | a case on the file's text |
| A4. The proofer batches | Given several seams of one file to break, when the proofer follows its rule, then their breaks go in one call | a case on `skills/code-review/SKILL.md` |
| A5. The inspector batches | Given several mutation claims on one file that name the same cases, when the inspector follows step 3, then they go in one call that stops at the first failing case | a case on `agents/inspector.md` |
| A6. A claim whose break measured nothing | Given a re-run that ends in a verdict of exit 2, such as a pair refused because a later commit changed the unit, when the inspector reads it, then it takes the claim as neither held nor failed, and takes the run again as H4 states | the same case |
| A7. An ended run is still repaired by its reader | Given a `refused:` line on a left copy, or a `not restored` line, when a party that opened only the command's file reads it, then it knows that the line names the copy and says what was written, that the party reading it decides whether the file needs restoring, that the original's bytes follow the copy's first line, and that the copy is removed once the file is restored | a case on the file's text |
| A8. The verdicts are the same | Given an older record's claim whose command has no such flag, when it is run again with the flag, then red and `SURVIVED` mean what they meant | the probe in `frame/grounding.md` `## Facts` |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | What `skills/verify/agentic-mutate.md` holds: (a) who opens it and when, and that the docstrings of the script and of the modules it loads hold the mechanics, which no step needs opened; (b) H2; (c) `<old>` is literal and occurs exactly once or nothing is written, `<new>` may be empty, any UTF-8 file can be the target; (d) `--tests` is one command run with no shell, an operator outside quotes is `refused`, and a line that needs a shell is passed as `sh -c '<command>'`; (e) a `.py` mutant that does not compile is refused, unless the first line printed says the mutants were not compiled, and what a `red` does not prove: a mutant that fails at import, or a file of another kind that its loader cannot parse, also reads `red`; (f) the cases run first against the file as it is, and only a pass goes on; (g) a run ended by `SIGKILL` or a power loss leaves the mutant in the file, the next `agentic mutate` in the work tree restores it, and A7; (h) the list of verdicts with their exit codes, `restored:` among them, as it reads today; (i) the paragraph **Several mutants of one file go in one call.**; (j) `--out`: the files it writes, what they hold, and a directory of its own for each call, since one that holds an earlier call's file is `refused`; (k) the cases inherit `PYTHONDONTWRITEBYTECODE=1`, and what a case that needs a `.pyc` does; (l) the bound of 300 seconds for each run, `--timeout`, and `0`; (m) when `-p no:xdist` belongs in the command | a builder, a proofer and an inspector, before they run the command |
| H2 | The example is `agentic mutate <file>` with two `--replace` pairs, `--tests` holding `<the runner>`, `-x`, `-k <cases>` and `-p no:xdist`, and `--out` with a directory under the scratch directory. Beside it the file says: one mutant is the same call with one pair; the flags shown are pytest's; another runner takes its own flag that stops at the first failure, such as `--bail 1` under Vitest or `-failfast` under `go test`; where the runner has none, the flag is left out and the verdict is the same; A3; and a run that has to know every case that notices a mutant leaves the flag out | the same parties |
| H3 | The round's paragraph says: each break is still written and run one at a time in the round's clone; the breaks of one file whose cases one command runs go in one `agentic mutate` call, as `skills/verify/agentic-mutate.md` gives it, with `--out`, where the round reads the case that failed for its row of `## Probes`; a break the command cannot write is an edit through the `Edit` tool, restored after the run, with the same flag in the cases' command | the proofer |
| H4 | Step 3 keeps its sentence "break the unit as the claim names the break, run the cases the claim names, and restore the unit" and says after it: the re-run takes `agentic mutate`, as `skills/verify/agentic-mutate.md` gives it, with the flag that stops at the first failing case, also where the claim's own command has none; claims on one file that name the same cases go in one call; a verdict of exit 2 measured nothing and answers no claim, so the inspector removes its cause and runs again, or, where the command cannot write the break, makes it through the `Edit` tool, running the claim's cases before the break and under it, with the same flag. The rest of the step stands | the inspector |
| H5 | The docstrings under `skills/verify/scripts/` state each fact that `## Removes` takes out of the command's file. Three are not stated whole today and are added. The docstring of `shell_operators` gains that blank space at either end of `--tests`, a final newline among it, is not read as an operator, in place of the comment that says it. The docstring of `_report_batch` gains that the target is restored where a file of `--out` cannot be written. That of `mutation_check.py` gains that the compile uses the grammar of the interpreter running `agentic` and not the cases', so a construct only one of the two accepts is read wrongly in one direction or the other | a person changing the script |

## Rule changes

The work changes no rule of a policy document. The rules it changes stand in `skills/` and `agents/`.

## Statements of a rewritten fact

### R1 what the tests command holds to stop at the first failure

*Scope* items 1, 2 and 5; H2.

```
git grep -n -E -e '--tests.* -x|.-x. in|tests/test_x.py -q -k y|A call takes one break|for each break|-q -k <cases>' -- agents skills docs CONTRIBUTING.md tests
```

| Statement | The build |
|---|---|
| `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of one unit, one break at a time*, "A call takes one break, as below, or the batch", with the example under it | rewritten |
| the same heading, "Put `-x` in `--tests`, so each mutant's run stops" | rewritten |
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, "`--replace` pair each, with `-x` in `--tests`" | rewritten |
| the same heading, the example "agentic mutate <file> --replace" | stands: it is the batch form and holds `-x` |
| `skills/verify/scripts/mutation_check.py`, "agentic mutate <file> --replace OLD1 NEW1" | stands: it holds `-x` |
| the same file, "failing case is the tests command's job, not this one's: pass `-x`" | rewritten |
| the same file, the `--replace` help, "once, and -x in --tests stops each run" | rewritten |
| the same file, the `--tests` help, "the command the cases run as" | rewritten |
| `skills/verify/scripts/revert_check.py`, the `--tests` help, "the command the cases run as" | stands: it is `agentic red`'s |
| `CONTRIBUTING.md` *The test layout*, "`bin/agentic mutate` call with `-x` in its tests command" | stands: this repository's tests run under pytest |
| `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py`, "`skills/verify/agentic-mutate.md` asks no command for each break" | stands: the file still asks none |
| the same file, "each break is written, run and restored alone. A call takes one break" | rewritten |
| `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`, "The command line a reader copies for each break." | rewritten |

### R2 how a round and the inspector take a break

*Scope* items 3 and 4; H3 and H4.

```
git grep -n -E 'one at a time|break the unit as the claim names|re-running a claim|Aim the breakage' -- agents skills/code-review skills/verify skills/implement docs/running tests/text tests/behaviour
```

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md` *Probes and regression tests*, "one at a time in its clone, with `agentic mutate` or with an edit" | rewritten |
| `agents/inspector.md` *Order of work*, "break the unit as the claim names the break" | stands: H4 adds sentences after it |
| `agents/proofer.md` *Rules*, "Aim the breakage of `skills/code-review/SKILL.md`" | stands: it cites the paragraph this work rewrites |
| `docs/running/what-a-script-gates.md` *The checks*, the rows of `agentic mutate` and `agentic red` | stands: who runs each command does not change |
| `skills/verify/scripts/mutation_check.py`, "behaviour, one at a time, and watch a case go red" | stands: each mutant is still written alone |
| `tests/text/test_review_axes.py`, "narrows, breaks each one at a time" and the fact "one at a time" | stands: H3 keeps the words |
| `tests/behaviour/test_the_inspector_inspects.py`, "break the unit as the claim names the break" | stands: the sentence stays |
| `skills/code-review/scripts/pr_body.py`, "fold one at a time" | stands: it is about the body's folds |

### R3 what the command's file holds

*Scope* item 1; H1 and `## Removes`.

```
git grep -n -E 'agentic-mutate\.md|"agentic-mutate' -- agents skills docs CONTRIBUTING.md tests
```

| Statement | The build |
|---|---|
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, "`skills/verify/agentic-mutate.md` carries the verdicts" | rewritten |
| `skills/verify/SKILL.md` *A unit: `agentic mutate`*, "`skills/verify/agentic-mutate.md` holds the command, its verdicts" | stands: the file still holds them |
| `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`, the case on the copy, the next start and the two signals | rewritten, as `## Removes` gives it |
| the same file's other cases, with `tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py` and `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` outside R1 | stands: H1 keeps the heading and each text they pin |
| `tests/skills/test_mutation_check.py`, "prints it (`skills/verify/agentic-mutate.md`)" | stands: the verdict is still the first line |
| `tests/skills/test_mutation_check.py`, `tests/skills/test_mutation_copy.py` and `skills/verify/scripts/mutation_copy.py`, `"agentic-mutate"` | stands: it is the copy's directory |

## Removes

Each row but the last is a passage of `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of one unit, one break at a time* or of its opening, and leaves that file alone: the fact stays true and stands where the last cell says.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the pointer to who runs the command and at which step | `skills/verify/agentic-mutate.md` *verify, `agentic mutate`* | the row of `agentic mutate` in `docs/running/what-a-script-gates.md` *The checks* already holds it, and a party that opens the file was sent by its own step |
| how `--tests` is split: quotes, the backslash on each platform, blank space at its ends, and what an operator would have done | `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of one unit, one break at a time* | the docstrings of `command_words` and `shell_operators` in `skills/verify/scripts/mutation_check.py` |
| how the compile is taken: the builtin, the file as it is first, whose grammar | the same heading | the docstring of `skills/verify/scripts/mutation_check.py`, with H5's addition |
| the order of one run: the bytecode removed for each interpreter tag, the hash compared | the same heading | the same docstring |
| where the copy stands, its lock, what a start decides of each left copy, the two signals, and Windows | the same heading | the docstrings of `skills/verify/scripts/mutation_copy.py` and `skills/verify/scripts/mutation_check.py` |
| the edge cases of `--out`: a relative directory, a path that is no directory, a file that cannot be written, a batch cut short | the same heading | the docstrings of `skills/verify/scripts/mutation_output.py` and of `_report_batch` in `skills/verify/scripts/mutation_check.py` |
| what the bound kills on each platform and what outlives it | the same heading | the docstring of `skills/verify/scripts/mutation_check.py`; the verdict's own line says it at a timeout |
| the assertions that the command's file names the copy's path, `SIGTERM` and `SIGHUP` | `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py#test_the_texts_state_the_copy_the_next_start_and_the_two_signals` | the same case asserts them of the docstrings of `mutation_copy.py` and `mutation_check.py`, and keeps `SIGKILL`, the next `agentic mutate` and `restored:` on the command's file |

Framed 2026-12-25 by framer, before the build.
