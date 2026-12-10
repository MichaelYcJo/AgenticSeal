# Design: a frame that removes, moves or narrows a test names what holds the behaviour it held (#1923)

## Grounding

The tree as read at `7937740c6`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The change adds one item to a checklist the framer already reads and no mechanism, so `## Removes` names nothing |

**G1. Where a frame names the change of tests.** `read`: `templates/records/sdd-design.md` `## Removes`, whose first cell offers "a test pin" among what a frame removes and whose last cell asks for "the file or record that now owns it, or why nothing needs to". No other section of the frame templates names a test the work takes out, so a removed, moved or narrowed test is a `## Removes` row, and its last cell is where the sentence #1923 asks for stands.

**G2. Where the framer reads the rule.** `read`: `skills/implement/framing.md` *Rules*, the rule opening **Each fact of the checklist is stated, or left to the build in so many words.**, whose items are "the kinds of gap that builders filled most often", each stating where the work meets it and how the framer finds out. `agents/framer.md` sends the framer to that file for a first frame, and step 5 of its *Order of work* judges each fact of the checklist. The new fact is one more item there, so no other file sends the framer to it.

**G3. The sentence is the lean process's.** `read`: `docs/experiments/2026-12-10-iadd-against-vanilla/lean.sh`, the `design` step's prompt, part (3): "for every existing test the change removes, moves or narrows, which behaviour it protected and what protects that behaviour afterwards, the wiring between modules and the effects on git or files included; where nothing would, keep the test." #1922's benchmark ran that prompt on owlery#1044, and its design kept the wiring cases that every build given the IADD frame removed (#1923's body).

**G4. The policy root states no item of the checklist.** `executed`: `grep -rln "Each fact of the checklist" docs/` prints nothing, so the change edits `skills/implement/framing.md` in place and writes no `## Rule changes` operation.

**G5. The text case of the checklist.** `read`: `tests/text/test_a_frame_names_what_the_build_fills.py`, whose `_item` reads one item of the rule by its bold lead and whose cases pin each item's sentences.

## Scope

In:

1. **One item of the checklist** in `skills/implement/framing.md` *Rules*, under the rule of G2, for a test the work removes, moves or narrows: where the work meets it, how the framer finds it, and that its `## Removes` row's last cell names the behaviour the test held, the wiring between modules and effects on git or on files included, and the case that holds that behaviour after the change; where no case would, the frame keeps the test. S1, S2.
2. **Its text case** in `tests/text/test_a_frame_names_what_the_build_fills.py`. S1, S2.

Out:

- **The weighing of alternatives against failure cases** (#1923 Asked 2) stays as it is; this work does not touch `agents/framer.md` or the plan template.
- **The design template.** Its `## Removes` last cell already asks what owns a removed pin (G1); the item says what that cell holds for a test.
- **The benchmark run of *Done when*.** It is the stage-3 re-measurement's, with the owner as answerer (`routing.md` *Why this way*).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a removed or moved test | Given a work item whose change removes an existing case, moves it to another file or level, or narrows what it asserts, when the framer writes the frame, then a `## Removes` row names that test, the behaviour it held, the wiring and the effects on git or files among it, and the case that holds the behaviour after the change | the text case of *Scope* item 2 |
| S2 nothing would hold it | Given the same work where no case would hold the behaviour after the change, as the call that wires an extracted function in, when the framer writes the frame, then the frame keeps the test and writes no row for it | the text case of *Scope* item 2 |
| S3 the *Done when* | #1922's benchmark run again on owlery#1044 part 1 with the changed framer; the blind reviewer's four miswirings each fail a test in the result | the stage-3 re-measurement of #1922, as `frame/plan.md` *Phases* states |

## Data & interfaces

The work has no handover.

## Rule changes

- nothing
  why: `skills/implement/framing.md` is a skill's supporting file and not the policy root, which states no item of the checklist (G4)

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change adds one item to a checklist the framer reads at its step 5 |

Framed 2026-12-10 by the session, before the build.
