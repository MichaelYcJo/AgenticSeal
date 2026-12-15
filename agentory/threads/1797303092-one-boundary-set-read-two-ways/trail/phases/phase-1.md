# Phase 1: 1797303092-one-boundary-set-read-two-ways

## What this phase found

The frame held as written: no correction row stands in `frame/plan.md` *Judgments of the run*, and the *Phase boundary* row and the paragraph under the table read as `frame/design.md` G1 states.

The one choice a `left to the build` row gave was where *Scope* item 1 stands. It stands in a paragraph of its own under the table, between the paragraph that opens **The plan's last phase and a fix pass run the files they changed** and the paragraph on a suite's command, and the *Phase boundary* row is unchanged. Grounds: the row is one long table cell, and a clause added to it would read as part of its list; no reader breaks either way (`frame/plan.md` *Alternatives considered*, the last row). Judged against `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*. The case of *Scope* item 2 reads the paragraph by its lead, and the existing case of the row's clauses holds as it stood.

No frame statement was contradicted by HEAD, and no gap of the frame was filled.

The new case in `tests/text/test_broad_gate_rule.py` pins the paragraph's sentences for rows 1 to 4 of *User scenarios & acceptance*. It was seen red against the file before the change:

```
agentic red --from 9d45118e --tests "uv run --no-project tests/run_tests.py -q tests/text/test_broad_gate_rule.py -k class_the_plan_row" skills/verify/SKILL.md
agentic red: red (exit 1 with the paths as 9d45118e holds them, exit 0 at HEAD 5cd9dd34; 0 of 1 paths did not stand at 9d45118e, and 0 files of HEAD's were taken out; 2.3s)
```

The paragraph is text, a unit that adds behaviour for the reader. Three sentences of it were broken in one `agentic mutate` call, each mutant naming the case above:

```
agentic mutate skills/verify/SKILL.md --replace "stays in the set whether or not it reads a changed path" "goes to the broad run" --replace "A phase a later phase builds on keeps the class, since" "A phase a later phase builds on, since" --replace "the cases of the set are the cases and files the row names by name" "the cases of the set are the cases" --tests "uv run --no-project tests/run_tests.py -q tests/text/test_broad_gate_rule.py -x -k class_the_plan_row" --out <scratch>/mut
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (2.9s)
```

The seams the diff touches: the change moves no unit and wires no call, so no seam row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* applies beyond the case above.

Suites run at the phase boundary, over the one test file the phase changed (executed, scoped, at 5cd9dd34): `uv run --no-project tests/run_tests.py -q tests/text/test_broad_gate_rule.py` printed `16 passed`. `uvx ruff check` and `uvx ruff format` over that file passed. The full suite, the repository-wide lint and the tests that read `skills/verify/SKILL.md` outside that file are the broad run's, which the repository's `Broad gate` key runs. The measured crafter run of the *Verified by* cell is the orchestrator's (`gaps.md`).
