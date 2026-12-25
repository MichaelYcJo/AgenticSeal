# Implementation Plan: a mutant stops at its first red case

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The flag is stated in the texts a party copies from, and the script is left as it is | a party types its own command without the flag, and the run costs time and no catch | chosen: the runner is the repository's, and only the party that types the command knows its flag |
| The command's file shows one example, the batch, and one mutant is that call with one pair | a reader with one mutant takes out a pair and `--out` | chosen: the first example is the one agents copy |
| The proofer is sent from `skills/code-review/SKILL.md` alone | a proofer reads its definition and not the section | chosen: step 1 of its definition has it follow that file, and the rule on breaks has its one home there |
| The inspector joins only claims that name the same cases | more calls where claims differ | chosen: the first row of *Cases left out* in `frame/design.md` |
| What a party acts on stays in the command's file, though the issue moves "the mechanics of the copy" out | the file is longer than the issue's count suggests | chosen: H1 (g) is two or three sentences, and a reader of a `refused:` line needs them |
| The wording and order of the texts of H1 to H5, outside the words that `frame/design.md` quotes or says stay | two builders word them differently | left to the build: a reader acts on the facts, and the round reads the text against H1 to H5 |
| A place outside the policy root that states a fact of R1 to R3 and that no search there printed | an old statement stays beside the new one | left to the build: the proofer stands on it, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The command that agents copy for a mutation run stops each mutant at its first red case and takes the mutants of one file together; the builder, the proofer and the inspector are sent to that form; and the command's file holds only what a party needs to run it and read its verdict. *Scope* items 1 to 6; H1 to H5; R1, R2, R3. No judgment is open beyond the two `left to the build` rows. | `bin/test` over the test files the change touches, with `tests/skills/test_mutation_check.py`, `tests/skills/test_mutation_copy.py`, `tests/skills/test_mutation_output.py`, `tests/text/test_review_axes.py`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, `tests/behaviour/test_docs_line_wrap.py` and `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`. The issue's first *Done when* item: the case of A1, which reads the examples in the tree, seen red with `-x` taken out of one. The second item: the cases of A4 to A6, which read `skills/code-review/SKILL.md` and `agents/inspector.md` in the tree. The item says where a party is sent, which those files state, so no agent is spawned for it. The third item: the cases of A2, A3 and A7 on the command's file, and the case on the docstrings. Once, on the real path: H2's example with two pairs over a unit of a scratch clone, through `bin/agentic mutate`, each mutant red and each file of `--out` naming one failed case. | dbcad67f5 |

## Overlap with the release

Read on 2026-12-25: the issues of #2145, #2154, #2155, #2156, #2158 and #2159, the frame of #2145 on its branch and the changes there. The frames of #2154 and #2159 were not written yet, so for those two the issue was read. #2145, #2154, #2156 and #2159 name no file this work changes.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2158 | `agents/inspector.md`: this work edits step 3 of *Order of work*, and #2158 moves the re-run rule and the reading of the gate's record out of the file | #2157 | #2158 starts after this one merges, and its cut then takes the file as this work leaves it |
| #2155 | `skills/implement/SKILL.md`: this work edits one paragraph of *2. Implement test-first, and let each rule name its test*, and #2155 edits the opening | #2157 | the sections differ and this diff is the smaller, so a merge of the base costs #2155 nothing |

## Operational impact

- **Failure direction.** No gate changes. A wrong text here costs time or a second run, and each verdict of `agentic mutate` is what it was.
- **Prompt budget.** None: no question goes to a person.
- **Platforms not tested.** The probes ran on macOS. The script's behaviour does not change.
- No migration, no new environment variable and no new dependency. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. A1 holds the issue's first *Done when* item, A4 to A6 the second, and A2, A3 and A7 with `## Removes` the third. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | A mutant's run ends at its first red case with the verdict it had, and the command's file is shorter with no rule dropped. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | A7, H1 (a), H1 (e) and H5 are corrected to what phase 1 built. | A `refused:` line says what was written and leaves to its reader whether the target needs restoring, a file that does not compile leaves its mutants uncompiled, and one more fact of `--out` stood in no docstring whole. | the docstrings of `skills/verify/scripts/mutation_copy.py` and `skills/verify/scripts/mutation_check.py` |
