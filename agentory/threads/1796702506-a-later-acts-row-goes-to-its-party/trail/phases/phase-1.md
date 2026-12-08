# Phase 1: 1796702506-a-later-acts-row-goes-to-its-party

## What this phase found

- **The frame held.** `git grep -n "settling session" -- skills/implement/orchestration.md` printed one line, step 2's, as `frame/design.md` *Grounding* states; the cases of `tests/text/test_the_rules_have_one_owner.py` held the group of the later act's row as the frame says. Judged against `frame/design.md` *Scope*.
- **Wording taken from the build's share.** `frame/plan.md` leaves the sentence and the case's name to the build. Step 2 now reads "stays open naming the act and the party the cell names, as `skills/code-review/SKILL.md` *A promise is read four ways* states". The case is `test_the_order_leaves_a_later_acts_row_open_for_the_party_the_cell_names`, placed after the group's `test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so`. Nobody reads it but the next editor of step 2.
- **Seen red.** The case failed with `skills/implement/orchestration.md` restored to `23ece0501` by the scratch-index round trip of contract rule 22 (`-k later_acts_row_open`): `AssertionError: step 2 no longer says 'stays open naming the act and the party the cell names'`, naming the first guard. The file was restored from HEAD after and `git status --porcelain` printed nothing. Run shown (`executed`).
- **Mutation run not taken.** The unit that adds behaviour is a sentence of a skill text; the case's red above is the removal of that sentence, which is the mutant a text unit has. `agentic mutate` was not run (`read`).
- **Suite.** `bin/test tests/text/test_the_rules_have_one_owner.py -q`: 86 passed (`executed`, at `ecd8349b9`).
- **S2 read.** Step 2 and `skills/code-review/SKILL.md` *A promise is read four ways* both say the row names the act and the party of the cell (`read`).
