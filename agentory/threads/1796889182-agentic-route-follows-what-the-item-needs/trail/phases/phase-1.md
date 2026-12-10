# Phase 1: 1796889182-agentic-route-follows-what-the-item-needs

## What this phase found

**Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.** The frame holds, with one gap of `## Removes`. *Scope* items 1 to 7 were built as S1 to S7 state; item 8, the two operations of `## Rule changes`, is the settle's to apply. The orchestrator built the phase itself, as `routing.md` answers `Implementation` with `the session`, and answered `frame/questions.md` Q1 with its default before the build (`frame/plan.md` *Judgments of the run*).

**The gap: a further test pin the frame did not name.** `tests/behaviour/test_waiver_decided_at_start.py#test_the_planning_bullet_counts_two_editions_as_one_document` (#1704, A4) pinned the clause "counting a document kept in two languages as one document" of the ground `## Removes` takes out of the **Planning** bullet. The behaviour it held, that a rule kept in two languages did not send an item to a framer twice over, has no ground left to apply to once no count of documents is a ground for `framer`; the new case `test_the_planning_bullet_gives_a_framer_to_an_open_choice_and_counts_nothing` holds that no count of documents stands in the bullet. The case is removed with the clause. The frame's search of G5 did not print it because its phrases named the ground and not that clause.

**The choice left to the build.** S7's paragraph stands where the sentence opening "A framer and nothing more" stood, after the table under **Three combinations do not stand**, since the table's first row is the one S7 cites beside the core. Lines that the edits joined past the wrap limit were rewrapped; `tests/behaviour/test_docs_line_wrap.py` holds both files to 88 columns.

**Seen red, contract rule 15.** With the cases written and the text as it stood, `bin/test tests/behaviour/test_waiver_decided_at_start.py -q` gave `6 failed, 44 passed`; the seventh case, on the review chain's sentence, failed before that sentence changed. At `032c4f378` the module gives `50 passed`.

**Mutation, `agentic mutate skills/implement/orchestration.md` with `--tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -x -p no:xdist"`.** At `032c4f378`, five mutants over the acts the new text makes: the counted clause as a ground, the default of three for a wiring refactor or a removed test, the one review as no cap, a count of lines as a ground for `crafter`, and the orchestrator deciding what no route drops. 5 red, 0 survived.

**Phase boundary set.** `bin/test tests/text tests/behaviour -q` before the records: `3 failed, 1185 passed, 23 skipped`, two line-wrap failures fixed before the commit and the work item's missing `gaps.md`, which this record's commit adds.
