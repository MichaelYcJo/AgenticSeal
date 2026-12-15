# Phase 3: 1797303088-a-base-failing-case-leaves-no-broad-run

## What this phase found

The frame held as its correction rows state it, with phases 1 and 2 as their records describe them. Nothing departs from the frame.

- `skills/verify/failing-on-base.md` holds the inspector's reading of the two lines (S12, S13, S15) and cites `skills/verify/orchestration.md` *The broad gate* as the home of H4's row form, since a copy of it in two files fails `tests/text/test_no_passage_is_pasted_into_a_second_file.py`.
- Step 5 of `agents/inspector.md` opens that file only where the last run block holds either line; a record with no run block at the audited commit keeps `no broad run at HEAD` (S14). The core's row now reads "a `Broad gate` run ... recorded at HEAD", and `tests/lib/test_core.py` holds the whole output under its cap.
- `skills/verify/orchestration.md` *The broad gate* gives the orchestrator S16 and S17 (the `new?` runs at the base, the row of H4, `--on-base-by-hand`, the kept output of H5) and leaves a run over `failing on base too` files no return. `skills/code-review/gate-to-pull-request.md` states the exit-1 steps, the second spawn of the inspector over a recorded run, and the pull request check that fails only in a named file (S18). The operation on `docs/running/what-a-script-gates.md` stands as the design states it.
- Pins that stated the earlier rule were rewritten with the sentence in the same commit: `tests/behaviour/test_the_inspector_inspects.py` (step 5's wording, the second spawn). `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py` holds the new sentences, one case for each of S12 to S19.
- Left to the build, taken: the wording of each sentence, and putting the orchestrator's H4/H5 steps in *The broad gate* with the steps to the pull request citing it. Further places that stated the earlier rule, found by the searches of `frame/design.md` G11 run again at HEAD: `skills/verify/orchestration.md` (the bullet on one run of two) and `gaps.md` (its *Not verified* and *Not done* rows, which phase 1 wrote for a state that no longer holds); both are rewritten in place. The searches are a sample.
- `agentic range --from cd4c7306` over the work item, read for a statement HEAD contradicts: it found the two above and no other. The run block of this work item's own `trail/gate.md` is the orchestrator's to write.

Seen red: the cases of `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py` read the text of the files they pin. `agentic red` against `bd853f34` stopped at an import (the supporting file did not stand there), so each pinned sentence was deleted in turn with `agentic mutate`:

```
bin/agentic mutate skills/verify/orchestration.md --replace ... (4 pairs) --tests "bin/test tests/text/test_a_run_that_failed_only_at_the_base_is_read.py -q -p no:xdist"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (1.3s)
bin/agentic mutate agents/inspector.md --replace 'and open it for no other record.' '' --tests "..."
1 failed, 6 passed in 0.02s
bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace ... (2 pairs) --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.9s)
bin/agentic mutate skills/verify/failing-on-base.md --replace ... (4 pairs) --tests "..."
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (5.1s)
bin/agentic mutate skills/core/SKILL.md --replace 'recorded at HEAD, or at' 'passed at HEAD, or at' --tests "..."
1 failed, 6 passed in 0.10s
```

The phase's *Verified by* cell gives the inspector's verdict over the work item of phase 1's first run and over that of its second to the orchestrator, because the run spawns an agent. `gaps.md` holds the row naming it.

Suites run at the phase boundary: `bin/test tests/text tests/behaviour tests/lib/test_core.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py -q` (green after the repair above), `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check`.
