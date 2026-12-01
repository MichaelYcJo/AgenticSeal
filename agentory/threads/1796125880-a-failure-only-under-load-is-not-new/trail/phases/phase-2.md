# Phase 2: 1796125880-a-failure-only-under-load-is-not-new

## What this phase found

**The frame holds against the tree at `209840891` for this phase.** The paths and sections it names stand: `agents/inspector.md` *Order of work*, whose step 1 reads `trail/gate.md` and whose step 2 reads the diff (G5), and `skills/verify/orchestration.md` *The broad gate* with *Three returns and stop*. H2 stands as phase 1 built it: `skills/verify/scripts/broad_gate.py#once_line` writes each line, with a path that holds a backtick or a line break written as JSON writes a string. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Choice taken from the `left to the build` row of `frame/plan.md` *Alternatives considered*: where in `agents/inspector.md` *Order of work* the read of H2 stands.** It stands in step 3, *A claim against the fact*, as that step's third act, after the sample re-run and the `## Removes` read, and each such file is a row of `## Claims re-run`. The grounds: `docs/forms/the-inspection.md` *The inspection* says the inspector's acts are step 3's and step 4's and that each act is one row of `## Claims re-run` or `## The parties`. The gate's word is a claim of the gate's, that no run pins the failure on the tree, and the read holds it against the diff, which step 2 has already opened. A step of its own would renumber steps 3, 4 and 5, which texts across the tree cite by number; `git grep -n -E 'inspector\.md`? (\*Order of work\*,? )?steps? [0-9]' -- ':!agentory/threads'` lists them. The first commit, `885e4e2f4`, put the read at the end of step 2; `371273faa` moved it to step 3 once the read of `docs/forms/the-inspection.md` showed step 2 outside the acts that section names.

**Decisions.**

- **H3 is a `withheld` reason that step 5 writes, not a verdict that ends the audit.** Step 3's other acts and step 4 gather reasons. The definition's opening paragraph, step 1 and step 2 return early, each where nothing after it can be read. Here the rest of the audit can still be read, so the orchestrator gets every reason in one verdict. Judged against `agents/inspector.md` *Rules*, **A verdict names what it rests on**.
- ***Three returns and stop* counts the returns the broad gate's reading sends, not those a failed gate run sends.** H3 follows a run that passed, so the paragraph's opening clause, which counted only a failed run's returns, could not hold H3. The clause now names the broad gate's reading, and the next sentence names the two returns: a `new` file of a failed gate run and the inspector's `withheld` over a file a passing run read `failing in one run of two`. Judged against `frame/design.md` *Scope* item 6 and D7.
- **The bullet for `failing in one run of two` says that the word alone is no return.** It read "It is no return", which H3 would contradict. The bullet now names the inspector's read beside the gate's report and the orchestrator's. Judged against contract rule 19.
- **A sentence phase 1 wrote, which the fold at `1e2a96c62` made stale, is rewritten in the same file.** The comparison paragraph of `skills/verify/orchestration.md` *The broad gate* said "the suite passes where the second run passes". The fold's D2 and the gate at `26acd095c` also require the second run's record to hold passing each file the first run failed, and the paragraph now says so. `templates/setup/config.md` rule 3 already said it. Judged against `skills/implement/SKILL.md` **Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD**.
- **`3a1abbfa1` rewraps the lines the edits left long, and changes no word.** `git diff -w --word-diff=plain` over it printed no changed word.
- **The changelog fragment is written here, since this is the last phase.** It covers both phases. It closes with `### Process changes`, since the work's diff changes `agents/crafter.md`, `agents/inspector.md` and `skills/verify/orchestration.md` (`docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*). No version moves, as `frame/plan.md` *Operational impact* states.
- **No keep file.** The frame names none for phase 2, and this phase writes no line of a kept kind.

**Where each case stands, and how it was seen red** (executed). Both cases were written before the texts, in `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, and run against the texts at `209840891`: `bin/test tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py -q -p no:xdist -k "withheld_over_a_file_of_one_run_of_two or each_file_of_one_run_of_two"` gave 2 failed.

- `test_the_inspector_reads_each_file_of_one_run_of_two_against_the_diff` (*Scope* item 5, S11): red at "the inspector's order of work does not read the files the gate read `failing in one run of two`".
- `test_an_inspectors_withheld_over_a_file_of_one_run_of_two_is_a_trip` (*Scope* item 6, the H3 half of S12): red in the same run. Its failing line was not read there, so each of its two guards was then shown red alone by mutation, below, and its failing line read for that guard.

Whether the inspector reads the diff rightly is no case's: the inspector's eval cases and phase 2's run on the real path hold it, and both are the orchestrator's (`gaps.md` `## Not verified`).

**Mutation, one command per break, each verdict read, the tree clean after each** (executed, at `371273faa`). Each command ran `bin/agentic mutate <file> --replace <old> <new> --tests "bin/test tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py -q -p no:xdist -k <cases>"`.

| Unit | Break | Cases | Verdict, and the failing line |
|---|---|---|---|
| `agents/inspector.md` step 3, the read of H2 | the read's sentences deleted | `each_file_of_one_run_of_two` | red, at "does not read the files the gate read `failing in one run of two`" |
| the same | `` `skills/verify/scripts/broad_gate.py#once_line` `` replaced by `` `once_line` `` | `each_file_of_one_run_of_two` | red, at "does not say where the line it reads is written" |
| `skills/verify/orchestration.md` *Three returns and stop* | the coordinate `` (`agents/inspector.md` *Order of work*, step 3) `` deleted | `withheld_over_a_file_of_one_run_of_two` | red, at "does not name the inspector's definition" |
| the same | `` `withheld` `` replaced by `verdict` | `withheld_over_a_file_of_one_run_of_two` | red, at "does not count the inspector's `withheld`" |

At `3a1abbfa1`, with the read then at the end of step 2, the first, second and fourth breaks ran too, and in place of the third a break that cut the whole clause on the inspector's `withheld` from *Three returns and stop*. Each was red at the line its row names above.
