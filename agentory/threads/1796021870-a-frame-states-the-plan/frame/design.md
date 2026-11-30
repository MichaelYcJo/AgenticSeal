# Design: a frame states the plan and leaves the code to the build (#1702)

## Grounding

The tree as read at `4eaa7d1e2`.

| Policy clause | What it fixes for this work |
|---|---|
| G1 `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening "A document is cut by who opens it and at which step" | the guide has one home, in a file its writer already opens, and every other reader cites that home |
| G2 `skills/core/SKILL.md` *The rule a mechanism is kept against* | a script gates only a fact it reads exactly, so no script reads a frame for two wordings of one fact; a rule that is added names what goes in return |
| G3 `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the paragraph opening "A fact of a work item has one record" | a fact already has one record among a work item's records. This work states the same of the places inside the frame's files and changes nothing in that clause |
| G4 `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | *Grounding* and *Technical context* are claims about the commit the framer read, which HEAD does not contradict; a sentence that says what the work does or concludes is held against HEAD. The work item's subject is not the policy root |
| G5 `docs/forms/the-inspection.md` *The inspection* | the inspector's acts have one home, `agents/inspector.md`, and that document names none of them |
| G6 `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph on the orchestrator's read of the frame | the party that holds the issue finds, the framer decides, one exchange bounds it, and the procedure's home is `skills/implement/orchestration.md` |
| G7 `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold* | the fix pass's stop decides by whether *Scope*, *Data & interfaces* or the phase's plan row writes a unit's name or path, so both headings and a fold's unit name are read by another party |
| G8 `skills/settle/rule-changes.md` *Rule changes* | an operation on a document with a `.ko.md` edition carries one on that edition, in a form `rule_changes.py` reads |

Facts the frame stands on:

- **F1, executed.** `gh issue view 1702 --json body,comments` on 2026-11-30 returned no comment, so the body is the whole request: the guide's table, its *Done when* and the owner's decisions of 2026-11-30.
- **F2, executed.** `git grep -n -F -e "by the code's coordinates" -e 'by file:line' 4eaa7d1e2 -- . ':!agentory/threads/1796021870-a-frame-states-the-plan'`, run from the top level, printed the placeholder of `templates/records/sdd-design.md` *Data & interfaces* and the placeholder of `templates/records/sdd-plan.md` *Technical context*, and no other line. `## Removes` names both. The search can fail: it printed both lines at that commit.
- **F3, executed.** `git grep -n -i -e 'signature' -e 'interface' -e "code's coordinates" -e 'by file' -- agents skills templates docs ':!skills/writing-style' ':!skills/legacy-parity'` at `4eaa7d1e2` lists the sentences that ask a frame for code detail. Beside the two placeholders of F2 it found the unit fold of `skills/implement/fold-and-reframe.md`, which asks for "the unit's interface in *Data & interfaces*, where it has one". This is a sample under contract rule 12: it finds the wordings searched for.
- **F4, read.** The cases that read the files this work edits stand in `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, `tests/behaviour/test_the_set_a_work_item_always_has.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/text/test_the_rules_have_one_owner.py`. They hold the mark at the template's foot, the empty `## Rule changes`, the `## Removes` header, the plan template's table headers, and the citations that tie the framer's rule to the orchestrator's section. None holds a placeholder this work rewrites.
- **F5, read.** A work item can have a format that crosses a boundary and nothing else for *Data & interfaces*: #1682's frame, read on its branch at `39de55216`, adds a `Merge` row to `routing.md`, a field `lib/routing.py` reads.
- **F6, read.** A session whose `routing.md` answers `Planning` with `the session` frames from the templates and `skills/implement/SKILL.md` *3. The SDD file set*, and does not preload `agents/framer.md`.

## Scope

In:

1. `agents/framer.md` gains one rule, the guide, and it is the guide's home. The rule holds the two columns of the issue's table, the question that decides a sentence (whether another person or program breaks when it changes), and the one-place rule: a fact stands once across `frame/design.md`, `frame/plan.md` and `frame/questions.md`, and every other place cites it by heading or item number.
2. `templates/records/sdd-design.md`: each section's placeholder says what that section holds in the guide's terms, so a session that frames from the template alone (F6) meets the guide section by section. *Data & interfaces* keeps its heading and holds the formats that cross a boundary; a work that has none writes one line saying so. The headings, the two table headers, the empty `## Rule changes`, the `## Removes` table and the mark stay as they read.
3. `templates/records/sdd-plan.md` *Technical context*: the placeholder asks for the files the work builds on and no line number. The rest of the template is unchanged.
4. A coordinate in a frame names the file a claim stands in, with the document's heading where the plugin's citation form takes one. It names a unit of code only for a thing that stands in the tree and that a later reader has to find: a `## Removes` row, whose column keeps its form. It holds no line number.
5. `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*: the read also looks for a fact stated in two places and for a sentence of code detail the guide leaves to the build. Each goes to the framer as a proposal in the same message, and the step cites item 1's rule. The exchange, its bound of one message each way and its counts are unchanged.
6. `agents/inspector.md` names one case: two statements of one fact in the frame that disagree with each other, or a frame sentence saying what the work does or concludes that HEAD contradicts, is a claim that does not hold, written in `inspection.md` with `withheld`. *Never* keeps its bar on re-judging the design, so a frame that repeats a fact in agreeing words, or holds code detail, is no finding of the inspector's.
7. `skills/implement/fold-and-reframe.md`, the fold for a unit a fix needs: the fold keeps writing the unit's name or path (G7), and states an interface in *Data & interfaces* only where the unit crosses a boundary. It states no arguments of a unit that crosses none.
8. Cases in the files of F4 that hold what a reader resolves: that the framer's definition carries the rule, that the orchestrator's section cites it, that the inspector's definition names the case, and that the two templates no longer ask for the code's coordinates or a line number.

Out, each with its reason:

- **A script, an eval case or a mark that reads a frame for a repeated fact or for code detail.** No script can tell two wordings of one fact apart (G2), and the issue leaves it to a reader's judgment.
- **A bound on a frame's length, its rows or its coordinates.** The guide decides sentence by sentence, and a count is context and no criterion (G2).
- **`## Rule changes` written once where G8 asks for the edition's operation too.** The form is read by a script, and the settle writes each edition from its own operation.
- **Frames already committed, this release's other work items' among them.** Item 6 reads them as it reads any frame. Nothing rewrites them to the guide.
- **`agents/crafter.md`, `agents/proofer.md`, `skills/implement/fix-pass.md` and `templates/records/sdd-questions.md`.** The builder still judges the frame before building to it, the fix pass's stop reads the headings item 2 keeps, and the questions template's columns already hold a question with its default.
- **A row of `agentory/follow-up.md` that measures the change.** The issue names no measure, and the run's comment on the flow log already counts the exchange's proposals.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the guide reaches its writer | Given a framer spawned from the changed definition, or a session framing from the changed templates, when it writes a frame, then it has read what a frame states and what it leaves to the build before the first section | a case holds the rule in `agents/framer.md`; the search of `frame/plan.md` phase 1, F2's patterns run at HEAD, prints nothing |
| S2 a frame leaves the code to the build | Given work whose build adds functions, constants, timers or messages, when the frame is written, then it states the results a person or another program sees as statements a test can hold, with the cases of failure, concurrent runs, interruption and older builds, and holds no function's arguments, no internal constant or timer, no message's full text and no line number | the orchestrator's read (S5); the proofer reads the rule's text against the issue's table |
| S3 one place for a fact | Given a fact a frame needs in a second section or file, when the framer writes the second place, then that place cites the first by heading or item number and restates nothing | the orchestrator's read (S5) |
| S4 a work with no boundary format | Given work that changes no message between processes, no file another program reads and no field a check reads, when the frame is written, then *Data & interfaces* holds one line saying so and the heading stands | the proofer reads the template's placeholder |
| S5 the first reader | Given a framer's frame that states one fact in two places or holds a sentence of code detail, when the orchestrator reads it against the issue before the first build spawn, then each goes to the framer as a proposal in that read's one message, and the framer agrees, agrees with a change, or rejects with grounds, a rejection becoming one row of `frame/plan.md` *Alternatives considered* | a case holds that the orchestrator's section cites the framer's rule |
| S6 a detail that crosses a boundary stays | Given a proposal against a sentence that another person or program reads, such as a field a check reads, when the framer answers, then it rejects with that ground and the sentence stays | the proofer reads the rule's deciding question |
| S7 a frame spawned as committed | Given a read that finds nothing, when the orchestrator spawns the build, then no row is written for the read, as before this work | the proofer reads the section's unchanged sentences |
| S8 the last reader, a disagreement | Given a frame whose two statements of one fact disagree, or whose sentence of what the work does HEAD contradicts, when the inspector compares the parties, then `inspection.md` reads `withheld` and names both coordinates | a case holds that `agents/inspector.md` names the case |
| S9 the last reader, style | Given a frame that repeats a fact in agreeing words or holds code detail HEAD agrees with, when the inspector reads it, then it writes no finding for either | the proofer reads *Never* beside the new case |
| S10 a dated section | Given a statement of the tree in *Grounding* or *Technical context* that the build moved, when the inspector reads it, then it is no disagreement (G4) | the proofer reads the case's wording against G4 |
| S11 a fold for a unit | Given a fix that needs a unit the frame does not name, when the framer folds it, then the frame writes the unit's name or path, and its interface only where the unit crosses a boundary, and the fix pass that follows is not stopped again for that unit | the proofer reads the fold's sentence against G7 |
| S12 an older frame | Given a frame committed before this work, when any party reads it after the release, then S8 applies to it and nothing asks for its rewrite | the proofer reads that no sentence added names frames by date |

## Data & interfaces

This work changes no format that crosses a boundary. The headings, table headers and mark of the two templates, which `chain_check.py`, `settle.py`, `skills/implement/fix-pass.md` and the cases of F4 read, stay as they read (*Scope* item 2).

## Rule changes

- nothing
  why: the rule this work adds stands in `agents/framer.md`, which is no document of the policy root. The policy clauses it stands on, G3, G5 and G6, name the homes this work edits and stay as they read.

## Removes

The rule of *Scope* item 1 is added, and these go in return. What they cost is the issue's record: three frame sentences of code detail in owlery #474's phase 1 that the build proved wrong, and about fifteen sentences rewritten for one decision in owlery #393's run.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the placeholder asking for schema deltas, endpoints and payload shapes "by the code's coordinates" | `templates/records/sdd-design.md` *Data & interfaces* | the section's new placeholder asks for the formats that cross a boundary, and the code's coordinates are the build's |
| the words "by file:line" of the placeholder | `templates/records/sdd-plan.md` *Technical context* | the placeholder asks for the files, and a line number is found by opening the file |
| the clause that a unit's fold writes "the unit's interface in *Data & interfaces*, where it has one" | `skills/implement/fold-and-reframe.md`, the paragraph opening "A fold sent for a unit a fix needs" | the clause as *Scope* item 7 states it, in the same paragraph |

Framed 2026-11-30 by framer, before the build.
