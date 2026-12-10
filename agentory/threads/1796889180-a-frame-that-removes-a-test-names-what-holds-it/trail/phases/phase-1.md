# Phase 1: 1796889180-a-frame-that-removes-a-test-names-what-holds-it

## What this phase found

**Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.** The frame holds. The item stands in `skills/implement/framing.md` *Rules*, last of the checklist rule's items, and its case in `tests/text/test_a_frame_names_what_the_build_fills.py` reads it by its bold lead through `_item`. The orchestrator built the phase itself, as `routing.md` answers `Implementation` with `the session`.

**Seen red, contract rule 15.** `bin/test tests/text/test_a_frame_names_what_the_build_fills.py -q -k takes_out`, with the case written and no item in the file, gave `1 failed`; with the item, the module gave `15 passed`.

**Mutation, `agentic mutate skills/implement/framing.md` with `--tests "bin/test tests/text/test_a_frame_names_what_the_build_fills.py -q -x -p no:xdist"`.** At `1c8f0ed10`, four mutants over the item's four acts: keeping the test where nothing would hold the behaviour, an extracted function's case not holding its wiring, the wiring and effects among what the row names, and where the framer finds the tests. 4 red, 0 survived.

**The change is small** by `skills/implement/orchestration.md` *A small change*: `git diff --numstat 3c017274f 1c8f0ed10` printed `9 0 skills/implement/framing.md` and `16 0` for the case module; one file outside the tests, nine lines, a case that fails with the item taken out, and no format another program reads.
