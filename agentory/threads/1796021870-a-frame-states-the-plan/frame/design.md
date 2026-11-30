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

The fold of 2026-11-30 read the tree at `6d984086a`. The clauses and facts below are of that commit.

| Policy clause | What it fixes for this work |
|---|---|
| G9 `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph on the questions that belong to the frame | a question of the frame whose answer is a behaviour, a time or an output is probed by the framer before it writes. The clause governs a question a frame asks. Which questions a frame asks is this work's to state, and the clause stays as it reads |
| G10 `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* | the home of what a keep file holds, which search has one, and the commands that read it. It has the framer write each keep file before the build |
| G11 `skills/core/SKILL.md` *The rule a mechanism is kept against*, the sentences on rewriting in place and on asking whether a structure should change | the refactor rewrites the definition's paragraphs where they stand, and no paragraph stays because it stood |

- **F7, executed.** `gh issue view 1702 --json body,comments`, run again on 2026-11-30 for the fold, returned no comment. The body then held *Rewritten in place, not added to*, the *Done when* item on a sentence that points a framer at what the guide leaves to the build, and the owner's decision that widens the scope.
- **F8, the orchestrator's message to the fold, opened by nobody else.** The owner said on 2026-11-30 that the base structure of `agents/framer.md` is what sets a frame's scope and writing wrong. The structure is therefore derived from the framer's job and the issue's guide, each paragraph of the definition is mapped onto it, phase 1's commits may be reverted whole, and the templates' section lists are open. The orchestrator answers for these words.
- **F9, executed.** `git grep -n -F` at `6d984086a`, once for each `## ` heading and each bold lead of `agents/framer.md`, over the tree outside `agentory/threads`, found these readers of the definition's structure. `tests/text/test_every_agent_reads_the_contract.py` holds the headings `## Job`, `## Order of work`, `## Never` and `## Rules`, in that order, for each agent's definition. `skills/implement/routing-question.md` cites *You ask nobody anything*. `skills/implement/fold-and-reframe.md` cites *An orchestrator's reading of the frame is answered in one exchange*, *Order of work* step 4 and the guide's name. `templates/records/sdd-plan.md` *Overlap with the release* cites *Order of work* step 4. `templates/records/sdd-design.md` and `skills/implement/orchestration.md` cite the guide's name. Cases find a rule by its bold lead in `tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_the_handoff_before_round_one.py` and `tests/text/test_the_rules_have_one_owner.py`; `tests/text/test_review_axes.py` reads step 4 by its number; and `tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py` reads *Rules* for the probe's directory. This is a sample under contract rule 12, since a citation wrapped across two lines escapes it. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads each citation of the tracked files outside the records, so the suite reaches the rest.
- **F10, read.** The graders of the cases under `evals/behaviour/framer/`, written by `evals/scripts/rule_cases.py`, read a frame for a probe's answer as a line of `## Grounding` labelled `executed`, and for a *Verified by* cell in each phase.
- **F11, read.** `trail/phases/phase-1.md`, the paragraph opening "Phase boundary": phase 1's *Verified by* cell named test paths inside the suite, and the build found other test files of the same suite that read a path the phase changed.
- **F12, executed.** `git grep -l -F` at `6d984086a`, once for the words of each heading of `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`, printed for each heading a reader outside the two templates: a script under `lib/`, `skills/settle/scripts/` or `evals/scripts/`, an eval case's scaffold, a case under `tests/`, or a skill or a definition that cites the heading.

## Scope

In:

Items 1 to 8 are phase 1's and items 9 to 13 are phase 2's. Item 10 says what phase 2 does with each paragraph phase 1 wrote into `agents/framer.md`.

1. `agents/framer.md` is the guide's home, under the name *A frame states the plan and leaves the code to the build*. The guide holds the two columns of the issue's table, the question that decides a sentence (whether another person or program breaks when it changes), and the one-place rule: a fact stands once across `frame/design.md`, `frame/plan.md` and `frame/questions.md`, and every other place cites it by heading or item number.
2. `templates/records/sdd-design.md`: each section's placeholder says what that section holds in the guide's terms, so a session that frames from the template alone (F6) meets the guide section by section. *Data & interfaces* keeps its heading and holds the formats that cross a boundary; a work that has none writes one line saying so. The headings, the two table headers, the empty `## Rule changes`, the `## Removes` table and the mark stay as they read.
3. `templates/records/sdd-plan.md` *Technical context*: the placeholder asks for the files the work builds on and no line number. Item 11 holds what else of the template changes.
4. A coordinate in a frame names the file a claim stands in, with the document's heading where the plugin's citation form takes one. It holds no line number. It names a unit of code in two places: a `## Removes` row, whose column keeps its form, and the fold for a unit a fix needs (item 7, G7).
5. `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*: the read also looks for a fact stated in two places and for a sentence of code detail the guide leaves to the build. Each goes to the framer as a proposal in the same message, and the step cites item 1's rule. The exchange, its bound of one message each way and its counts are unchanged.
6. `agents/inspector.md` names one case: two statements of one fact in the frame that disagree with each other, or a frame sentence saying what the work does or concludes that HEAD contradicts, is a claim that does not hold, written in `inspection.md` with `withheld`. *Never* keeps its bar on re-judging the design, so a frame that repeats a fact in agreeing words, or holds code detail, is no finding of the inspector's.
7. `skills/implement/fold-and-reframe.md`, the fold for a unit a fix needs: the fold keeps writing the unit's name or path (G7), and states an interface in *Data & interfaces* only where the unit crosses a boundary. It states no arguments of a unit that crosses none.
8. Cases in the files of F4 that hold what a reader resolves: that the framer's definition carries the rule, that the orchestrator's section cites it, that the inspector's definition names the case, and that the two templates no longer ask for the code's coordinates or a line number.
9. `agents/framer.md` is written anew on the structure below, derived from the framer's job and the guide (F8, G11). Each part is written by what it gives the frame and what it leaves to the build, so the guide is how each step reads and no part points a framer at the second column of the guide's table. The order of authority among the sources read is cited from `skills/implement/SKILL.md` *1. Read the documents that outrank the code first*, which an earlier step already opens, and is stated in no step.

   | Part of the definition | What it gives the frame | What it leaves to the build |
   |---|---|---|
   | *Job* | what a frame is: the guide under its name, read before the first step; and the files the framer writes, each with the rows of the guide's first column it holds | what the guide's second column names |
   | *Order of work*, the start | `routing.md` read, the skeleton written, the sections of `skills/implement/SKILL.md` opened | nothing |
   | the reading of what outranks the code: the policy in force and the unsettled rule changes, the `check:` lines, `agentory/follow-up.md`, the ticket with its comments, and the original's output surface where `agentory/parity.json` is declared | the scope's edges, the clauses of *Grounding*, `## Rule changes`, and the results the work owes | nothing |
   | the reading of what the work meets: what earlier work items decided, the process changes, and the release's other open work items | the alternatives nobody argues again, and *Overlap with the release* with its order | nothing |
   | the reading of the tree | the files the work builds on, whether something in the tree already does what the work adds, and a bug's cause as the code or a probe shows it | the units inside those files, with their names and arguments; and how a dependency behaves, except where a result the frame promises or a choice between two approaches turns on it |
   | the judging | each question the plan turns on, answered from a document, the tree or a probe, or made a row of `frame/questions.md` | a question whose answers differ only in how the code is written, which gets no probe and no row |
   | the writing and the hand-back | the frame's files in their order, and the report | nothing |
   | *Never* and *Rules* | what holds at more than one step: who is asked, where a probe runs, what a search cell and a *Verified by* cell hold, the sections a script reads, the mark, the bound on a call, the orchestrator's reading, the fold | nothing |

10. Each paragraph of `agents/framer.md` as it stands at `6d984086a` has the fate below. A paragraph that is kept keeps its sentences, and its place where the row names none.

    | Paragraph | Fate | What the refactor leaves |
    |---|---|---|
    | the front matter's `description` | rewritten | it says the framer states the plan and leaves the code to the build, in place of saying that it reads the repository widely |
    | the sentence under the title | kept | |
    | *Job*, the paragraph opening "You draw the frame" | kept | |
    | *Job*, the paragraph opening "Your writes are" | merged with the guide's paragraphs | the files written, their templates, and the bar on `routing.md` and on a write not named stay. What each file holds is stated once, by the guide. The clause on a phase's Delivers cell goes, since the one-place rule already gives it as its example. The keep files are named by citing G10's section |
    | *Order of work* steps 1, 2 and 3 | kept | |
    | *Order of work* step 4 | rewritten | the two reading rows of item 9, each source named with what it gives the frame. The sentence ranking the policy over the ticket and the code goes (item 9). The definition of when two work items meet stays, in one place, for the plan template to cite |
    | *Order of work* step 5 | rewritten, and merged with the rule *What the tree can answer, you answer* | the rows of item 9 on the tree and on the judging. Of the assumptions settled before a frame rests on one, the two on what the tree already does and on a bug's cause stay, and the one on a library's API becomes the exception of item 9's row on the tree |
    | *Order of work* steps 6, 7 and 8 | kept | |
    | *Never* | kept | |
    | *You ask nobody anything* | kept | |
    | *What the tree can answer, you answer* | merged into the judging step, and gone as a rule | its sentence on a fact that reaches the framer in prose stays in that step |
    | *A question a command answers is answered by running it* | rewritten | it governs a question the plan turns on (G9). The scratch directory, the clone, the bar on the repository's checks and the answer's line in `## Grounding` labelled `executed` stay as they read (F9, F10) |
    | *A search you write into a cell is run before the cell states its result* | rewritten | a search cell is written for an absence the work promises over the tree. The paragraph keeps the framer's own act: the search is run at the commit *Grounding* names before the cell states its result, and each line it prints is named by the *Scope* item or the `## Removes` row that takes it, or kept by a keep file. What a keep file holds, the pathspec and what the search excludes are cited from G10's section and stated in no sentence here |
    | *Each phase's Verified by cell names the command of every suite its set falls in* | rewritten | the cell names the command of each suite the phase's change can fall in, as the repository's contribution guide names it. Which files of a suite the phase touches is the build's (F11) |
    | *Replacing a structure is weighed with keeping it* | kept | |
    | *`questions.md` is the residue, not a collection* | kept | |
    | *A row only a person can answer is reproduced in full in the report* | kept | |
    | *A frame states the plan and leaves the code to the build*, phase 1's | moved to *Job* and merged with the paragraph opening "Your writes are" | its name, its table, the one-place paragraph and the coordinate paragraph |
    | *A design states its rule changes*, *A removal is named once, at the frame*, *A mark is not the answer to a blocked step*, *Your mark goes at the foot of `frame/design.md`* | kept | |
    | *Bound each call, not the reading* | kept | the step it names follows item 9 |
    | *An orchestrator's reading of the frame is answered in one exchange*, and the pointer to `skills/implement/fold-and-reframe.md` | kept | |

11. The two templates keep their section lists (`frame/plan.md` *Alternatives considered*, the rows on the lists), and these placeholders change. `templates/records/sdd-design.md` *Grounding*: the line on facts asks for a fact that a *Scope* edge, a verdict of the plan or a phase's order stands on, labelled `executed` or `read`, and for no account of the code as it stands. `templates/records/sdd-plan.md` *Technical context*: the clause on the failure scenario of the chosen approach goes, since the chosen row of *Alternatives considered* holds it. `templates/records/sdd-plan.md` *Overlap with the release*: its citation of the step that defines when two work items meet follows item 10.
12. Each text that cites a paragraph item 10 moves, merges or renumbers changes in the same commit, so the citation resolves: the texts F9 lists, and whichever the suite's citation case finds beyond them.
13. Cases. Phase 1's cases stay, since each holds a sentence the refactor keeps. One case is added, holding that the guide stands in *Job*, above *Order of work*. A case older than this work that reads a paragraph item 10 rewrites, such as the one that reads the reading step by its number, moves with the paragraph and keeps what it held.

Out, each with its reason:

- **A script, an eval case or a mark that reads a frame for a repeated fact or for code detail.** No script can tell two wordings of one fact apart (G2), and the issue leaves it to a reader's judgment.
- **A bound on a frame's length, its rows or its coordinates.** The guide decides sentence by sentence, and a count is context and no criterion (G2).
- **`## Rule changes` written once where G8 asks for the edition's operation too.** The form is read by a script, and the settle writes each edition from its own operation.
- **Frames already committed, this release's other work items' among them.** Item 6 reads them as it reads any frame. Nothing rewrites them to the guide.
- **`agents/crafter.md`, `agents/proofer.md`, `skills/implement/fix-pass.md` and `templates/records/sdd-questions.md`.** The builder still judges the frame before building to it, the fix pass's stop reads the headings item 2 keeps, and the questions template's columns already hold a question with its default.
- **The keep file as a mechanism: G10's section, `agents/crafter.md`, `skills/implement/scripts/range_read.py` and `lib/optin.py`.** A keep file is a file a phase's command reads, so by the guide's question it is a format that crosses a boundary. Whether the mechanism stays is weighed against what it caught, which a fold does not read. Item 10 takes out of the framer's definition what repeats that section.
- **The sources the reading names.** Each stays, tied to what it gives the frame (item 9). Dropping one is weighed against what it caught, which a fold does not read.
- **The headings `## Job`, `## Order of work`, `## Never` and `## Rules`.** A case holds them for each agent's definition, and the other definitions are cited by them (F9). The structure of item 9 stands inside them.
- **The cases under `evals/behaviour/framer/` and their graders.** Item 10 keeps what they read (F10). Whether they pass under the refactored definition is the row of `frame/questions.md`.
- **`docs/running/the-agent-set.md` and `skills/implement/SKILL.md` *3. The SDD file set*.** What they say of the framer and of the frame's files stands under the refactor (G9, `## Rule changes`).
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
| S13 the guide before the first step | Given a framer spawned from the refactored definition, when it reaches *Order of work*, then it has read the guide in *Job*, and no later paragraph asks it for what the guide leaves to the build | the case of *Scope* item 13; the proofer reads each paragraph against *Scope* item 10 |
| S14 a question about the code's inside | Given a question whose answers differ only in how the code is written, when the framer judges, then it runs no probe for it and writes no row | the orchestrator's read (S5); the proofer reads the judging step |
| S15 a question the plan turns on | Given a question whose answer is a behaviour, a time or an output and decides a sentence the frame states, when the framer judges, then it probes before it writes, and the answer is a line of `## Grounding` labelled `executed` | the proofer reads the rule against G9; the graders of F10 read the line |
| S16 a dependency | Given work that rests on a dependency, when the frame is written, then it states the result the work owes and does not describe how the dependency behaves, unless a promised result or a choice between two approaches turns on it | the proofer reads the reading step against the issue's first example |
| S17 an absence over the tree | Given a phase whose result is that the tree no longer holds something, when the framer writes its *Verified by* cell, then the search has been run and each line accounted for, and a keep file is written as G10's section states | the proofer reads the rule beside G10's section and finds no sentence stated in both |
| S18 the suites of a phase | Given a phase, when the framer writes its *Verified by* cell, then the cell names each suite's command and no list of the suite's files the phase will touch | the proofer reads the rule against F11 |
| S19 a citation of a moved paragraph | Given a text that cites a paragraph of the definition by its name or its step number, when phase 2 closes, then the citation resolves | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and the cases F9 names |
| S20 a fold spawned fresh | Given a framer spawned for a fold after the refactor, when it opens `skills/implement/fold-and-reframe.md`, then the reading it is told not to repeat is named by a citation that resolves | the case that holds the fold's citations |
| S21 a session framing from the templates | Given a session that frames from the two templates alone (F6), when it fills *Grounding* and *Technical context*, then it writes a fact where a sentence of the frame stands on it, and the chosen approach's failure scenario once | the proofer reads the two placeholders against *Scope* item 11 |

## Data & interfaces

This work changes no format that crosses a boundary. It keeps these as they read:

- the headings, table headers and mark of the two templates, which `chain_check.py`, `settle.py`, `skills/implement/fix-pass.md` and the readers of F4 and F12 read (*Scope* items 2 and 11);
- the headings of `agents/framer.md` that a case holds, and the name of each paragraph another text cites (F9, *Scope* item 12);
- the line of `## Grounding` labelled `executed` that holds a probe's answer, and the *Verified by* column, which the graders of F10 read.

## Rule changes

- nothing
  why: the guide stands in `agents/framer.md`, which is no document of the policy root. The policy clauses this work stands on, G3, G5, G6 and G9, name the homes it edits and stay as they read. G9's clause governs a question a frame asks, and *Scope* item 9 states which questions those are.

## Removes

The guide of *Scope* item 1 is added, and these go in return. The rows from the paragraph opening "Your writes are" down are phase 2's. What they cost is the issue's record: three frame sentences of code detail in owlery #474's phase 1 that the build proved wrong, and about fifteen sentences rewritten for one decision in owlery #393's run.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the placeholder asking for schema deltas, endpoints and payload shapes "by the code's coordinates" | `templates/records/sdd-design.md` *Data & interfaces* | the section's new placeholder asks for the formats that cross a boundary, and the code's coordinates are the build's |
| the words "by file:line" of the placeholder | `templates/records/sdd-plan.md` *Technical context* | the placeholder asks for the files, and a line number is found by opening the file |
| the clause that a unit's fold writes "the unit's interface in *Data & interfaces*, where it has one" | `skills/implement/fold-and-reframe.md`, the paragraph opening "A fold sent for a unit a fix needs" | the clause as *Scope* item 7 states it, in the same paragraph |
| what each of the frame's files holds, and the clause on a phase's Delivers cell | `agents/framer.md` *Job*, the paragraph opening "Your writes are" | the guide's paragraphs in *Job* |
| the sentence that ranks the policy over the ticket and the code | `agents/framer.md` *Order of work* step 4 | `skills/implement/SKILL.md` *1. Read the documents that outrank the code first*, which the step before it opens |
| the rule as a paragraph of *Rules* | `agents/framer.md` *What the tree can answer, you answer* | the judging step of *Order of work* |
| the assumption that a library's API is read at its installed version before the frame rests on it | `agents/framer.md` *Order of work* step 5 | the build learns it, and the exception of *Scope* item 9's row on the tree holds the rest |
| the sentences on what a keep file holds, on the search's pathspec and on what it excludes | `agents/framer.md` *A search you write into a cell is run before the cell states its result* | `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* |
| the request for the command of each suite "that owns a test file the phase changes" | `agents/framer.md` *Each phase's Verified by cell names the command of every suite its set falls in* | the cell names the suite's command, and the files are the build's |
| the guide's place among *Rules* | `agents/framer.md` *A frame states the plan and leaves the code to the build* | *Job*, in the same file |
| the clause asking for the failure scenario of the chosen approach | `templates/records/sdd-plan.md` *Technical context* | the chosen row of *Alternatives considered* in the same template |

Framed 2026-11-30 by framer, before the build.
