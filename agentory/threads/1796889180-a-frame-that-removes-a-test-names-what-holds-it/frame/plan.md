# Implementation Plan: a frame that removes, moves or narrows a test names what holds the behaviour it held (#1923)

## Technical context

The tree as read at `7937740c6`.

The work builds on `skills/implement/framing.md` *Rules* (`frame/design.md` G2) and `tests/text/test_a_frame_names_what_the_build_fills.py` (G5). Where a frame names the change of tests is G1.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One item of the checklist in `skills/implement/framing.md`, whose row is the `## Removes` row of the test | A framer that sorts a test as a cut, as owlery#1044's did, and never writes it as a removal meets no item; the item says the framer finds such tests by reading the tests of each file the work changes, splits or moves | chosen: the framer judges each fact of the checklist at its step 5 (G2), and the row already has a cell for what owns a removed pin (G1) |
| A sentence in `agents/framer.md` | Every spawn of every framer pays for it, a fold among them, though only a first frame decides what tests the work removes | rejected: a first frame's rules stand in `skills/implement/framing.md` since #1772 |
| A new section of the design template for tests | A second home for a removal beside `## Removes`, which `agents/framer.md` *A removal is named once, at the frame* forbids | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A framer's checklist asks, for each test the work removes, moves or narrows, what behaviour it held and what holds it after, and keeps the test where nothing would. *Scope* items 1 and 2 | `bin/test tests/text/test_a_frame_names_what_the_build_fills.py -q`, the case seen red before the item is written. The *Done when* run on owlery#1044 part 1 is given to the stage-3 re-measurement of #1922, a later act the owner starts once asked (`routing.md` *Why this way*); the owner answers it, as a row of `gaps.md` `## Not verified` | built `1c8f0ed10` |

## Overlap with the release

Read 2026-12-10 from the spawn prompts the orchestrator wrote. #1924 changes `agents/proofer.md` and `skills/code-review/`, and #1929 changes `skills/implement/orchestration.md` *Under agentic* and *A small change*; neither had a committed frame. This work changes `skills/implement/framing.md` alone, which neither names. #1929's criterion "one review where the change is not a refactor of wiring or a removal of tests" reads the kind of change this item names, but neither text changes the other's. None meets this work, so it merges as it is cleared.

## Operational impact

None: the change is one item of the framer's checklist.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-10 | What did the reading of the frame against #1923 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject | the session drew the frame itself, read against #1923's Asked 1 and 2 and its *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-10 | Which prefix the pull request's title takes: `fix:`. | The framer's checklist let a frame sort a test as a cut without saying what held its behaviour, and every build given owlery#1044's frame removed the wiring cases; the item closes that gap in the framer's method | `skills/commit-pr-convention/SKILL.md` |
