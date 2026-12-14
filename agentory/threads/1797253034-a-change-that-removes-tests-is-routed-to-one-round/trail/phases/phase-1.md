# Phase 1: 1797253034-a-change-that-removes-tests-is-routed-to-one-round

## What this phase found

The frame holds as built: no correction row stands, and each statement of it that the build used matched the tree (the paragraph opening **A route is raised when the work outgrows it**, *The frame is read against the issue at the spawn*, and the cases of `tests/behaviour/test_waiver_decided_at_start.py` and `tests/behaviour/test_the_inspector_inspects.py` that find them by words).

Departure: the reading stands in a paragraph of its own placed after the one opening **A route is raised when the work outgrows it**, not inside it. Grounds: `test_a_route_is_raised_to_a_crafter_or_the_full_default` finds the sentence "A route is not lowered" in that paragraph and `frame/design.md` H2 keeps the opening, so a split would have broken the pinned paragraph. The new paragraph is in the same section, *Under agentic*, and its `Judged against` cell names the original paragraph by its opening. Judged against `frame/design.md` H2 and `frame/plan.md` *Alternatives considered*, the row on the pinned sentences.

Choice taken from the `left to the build` row on further places that cite the raise: the searches of `frame/design.md` G5 found none beyond the two places changed, so no other file was edited.

The case is `test_a_route_of_fewer_rounds_is_read_against_the_removes_before_a_round`, added to its group in `tests/behaviour/test_waiver_decided_at_start.py`, next to the case of the raise paragraph. It pins the reading and the citation. It was shown red by `agentic mutate` over `skills/implement/orchestration.md`: one mutant took the citation out of the spawn section, one the reading's sentence on a rewrite, one the sentence that raises the route.

```
agentic mutate skills/implement/orchestration.md --replace <citation> <deleted> --replace <rewrite sentence> <deleted> --replace <raise sentence> <deleted> --tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -x -p no:xdist -k removes_before_a_round"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

Narrow run at the phase's end (executed):

```
bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_choice_left_to_the_build_owes_no_fold.py tests/text/test_a_language_section_of_writing_style_opens_alone.py -q
```

```
247 passed in 1.17s
```
