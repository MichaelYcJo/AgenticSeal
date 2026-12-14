# Phase 2: 1797253037-the-crafter-drops-effect-assertions-and-polls-its-run

## What this phase found

**The frame holds, read against the tree at `47bd63aa2`.** Phase 1's texts stand as its record has them: the seams' row opens `| A seam the change touches:` in `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, and its test file stands. The correction row of `frame/plan.md` *Judgments of the run* that opens `Which frame statement this corrects:` for *Scope* item 2, *Scope* item 1's bullet and S2 holds: the `chosen` row opening "A break of a seam that no case left after the change fails" is what this phase builds, and the phase 1 row's text of *Scope* item 1 ("Where no case fails on a break, the builder keeps...") needs no change here, since it already owes the case and the new sentence adds only that the base's cases do not decide it. The other correction row (the wait, 2026-12-14) is phase 1's and was built there. No gap of the frame was filled, and no `left to the build` row applies except the wording of the sentence, which the row of the plan names as stated in the seams' row.

**What the phase wrote.** One sentence pair added at the end of the seams' row's second cell: the owed case stands "whether or not a case at the base failed on the same break", and "No party breaks a seam at the base to decide whether a case is owed." The sentence stands in the row only, so `skills/implement/SKILL.md` and `skills/code-review/SKILL.md` (which cite the row) are unchanged and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` still passes. `changelog.md` gained the entry for it. The `agentic mutate` row of `docs/running/what-a-script-gates.md` stays the settle's, as phase 1 left it.

**Each new assertion seen red alone.** Both facts were added to the one case `test_the_seams_have_one_list_in_a_row_of_the_verify_skill`, and each was broken alone with `agentic mutate` on the text, failing on its own line:

```
agentic mutate skills/verify/SKILL.md --replace ", whether or not a case at the base failed on the same break. No party" ". No party" --tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py -q -p no:xdist -x"
red: AssertionError: the seams' row lost 'whether or not a case at the base failed on the same break'
```

```
agentic mutate skills/verify/SKILL.md --replace " No party breaks a seam at the base to decide whether a case is owed." "" --tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py -q -p no:xdist -x"
red: AssertionError: the seams' row lost 'No party breaks a seam at the base to decide whether a case is owed.'
```

Each is a break of the one unit the change adds, the sentence, and no call is wired in, so there is no seam of the kind of the row to break beyond these. `agentic mutate` restored the file after each run (`git status` printed nothing after).

**The narrow run.** `bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py tests/text/test_broad_gate_rule.py tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` printed `118 passed`. The files read the three texts the change touches: the verify skill (the first two and the wrap test), and the changed text's neighbours in the review and broad gate cases.

**What this phase did not do.** No crafter run of owlery#1044, as *Phases* row 2 says. The broad run is the orchestrator's. Both stand in `gaps.md`.
