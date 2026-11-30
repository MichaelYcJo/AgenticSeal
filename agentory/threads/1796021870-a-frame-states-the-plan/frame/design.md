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

- **F2, executed.** `git grep -n -F -e "by the code's coordinates" -e 'by file:line' 4eaa7d1e2 -- . ':!agentory/threads/1796021870-a-frame-states-the-plan'`, run from the top level, printed the placeholder of `templates/records/sdd-design.md` *Data & interfaces* and the placeholder of `templates/records/sdd-plan.md` *Technical context*, and no other line. `## Removes` names both. The search can fail: it printed both lines at that commit.
- **F3, executed.** `git grep -n -i -e 'signature' -e 'interface' -e "code's coordinates" -e 'by file' -- agents skills templates docs ':!skills/writing-style' ':!skills/legacy-parity'` at `4eaa7d1e2` lists the sentences that ask a frame for code detail. Beside the two placeholders of F2 it found the unit fold of `skills/implement/fold-and-reframe.md`, which asks for "the unit's interface in *Data & interfaces*, where it has one". This is a sample under contract rule 12: it finds the wordings searched for.
- **F4, read.** The cases that read the files this work edits stand in `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, `tests/behaviour/test_the_set_a_work_item_always_has.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/text/test_the_rules_have_one_owner.py`. They hold the mark at the template's foot, the empty `## Rule changes`, the `## Removes` header, the plan template's table headers, and the citations that tie the framer's rule to the orchestrator's section. None holds a placeholder this work rewrites.
- **F5, read.** A work item can have a format that crosses a boundary and nothing else for *Data & interfaces*: #1682's frame, read on its branch at `39de55216`, adds a `Merge` row to `routing.md`, a field `lib/routing.py` reads.
- **F6, read.** A session whose `routing.md` answers `Planning` with `the session` frames from the templates and `skills/implement/SKILL.md` *3. The SDD file set*, and does not preload `agents/framer.md`.

The fold of 2026-11-30 read the tree at `6d984086a`. The clauses and facts below are of that commit.

| Policy clause | What it fixes for this work |
|---|---|
| G9 `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph on the questions that belong to the frame | a question of the frame whose answer is a behaviour, a time or an output is probed by the framer before it writes. The clause names any question a read-only command answers, and `## Rule changes` narrows it to a question the plan turns on |
| G10 `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* | the home of what a keep file holds, which search has one, and the commands that read it. It has the framer write each keep file before the build |
| G11 `skills/core/SKILL.md` *The rule a mechanism is kept against*, the sentences on rewriting in place and on asking whether a structure should change | the refactor rewrites the definition's paragraphs where they stand, and no paragraph stays because it stood |

- **F8.** The owner's words on the definition's base structure, as the orchestrator carried them to the fold: `frame/plan.md` *Judgments of the run*, the row on the scope.
- **F9, executed.** `git grep -n -F` at `6d984086a`, once for each `## ` heading and each bold lead of `agents/framer.md`, over the tree outside `agentory/threads`, found these readers of the definition's structure:
  - `tests/text/test_every_agent_reads_the_contract.py` holds the headings `## Job`, `## Order of work`, `## Never` and `## Rules`, in that order, for each agent's definition;
  - by name, `skills/implement/routing-question.md` cites *You ask nobody anything*, `skills/implement/fold-and-reframe.md` cites *An orchestrator's reading of the frame is answered in one exchange* and the guide, and `templates/records/sdd-design.md` and `skills/implement/orchestration.md` cite the guide;
  - by step number, `skills/implement/fold-and-reframe.md`, `templates/records/sdd-plan.md` *Overlap with the release* and `tests/text/test_review_axes.py` read *Order of work* step 4;
  - by bold lead, cases in `tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_the_handoff_before_round_one.py` and `tests/text/test_the_rules_have_one_owner.py`; and `tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py` reads *Rules* for the probe's directory.

  This is a sample under contract rule 12, since a citation wrapped across two lines escapes it. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads the citations of the tracked files outside the records, so the suite reaches the rest.
- **F10, read.** The graders of the cases under `evals/behaviour/framer/`, written by `evals/scripts/rule_cases.py`, read a frame for a probe's answer as a line of `## Grounding` labelled `executed`, and for a *Verified by* cell in each phase.
- **F11, read.** `trail/phases/phase-1.md`, the paragraph opening "Phase boundary": phase 1's *Verified by* cell named test paths inside the suite, and the build found other test files of the same suite that read a path the phase changed.
- **F12, executed.** `git grep -l -F` at `6d984086a`, once for the words of each heading of `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`, printed for each heading a reader outside the two templates: a script under `lib/`, `skills/settle/scripts/` or `evals/scripts/`, an eval case's scaffold, a case under `tests/`, or a skill or a definition that cites the heading.

The second fold of 2026-11-30 read the tree at `76e9f9a2e`.

- **F14, read.** `agents/crafter.md` has no paragraph of its own on labels. Its *Order of work* holds them in the step that runs the phase's set under the commands the *Verified by* cell names, and in the hand-back step, whose clause has each claim labelled as contract rule 4 asks. `skills/verify/SKILL.md` gives `executed` its meaning: the command was run, its output read and its exit code checked.

The third fold of 2026-11-30 read the tree at `e0df84b59`, with phase 2 built and round 1 committed.

| Policy clause | What it fixes for this work |
|---|---|
| G12 `skills/legacy-parity/SKILL.md` *The original's coordinates* | in a migration, *Grounding* lists the original's output surface item by item, each with its coordinate at the baseline, which the tracer opens |
| G13 `skills/implement/SKILL.md` *4. The closing memo — only what the diff cannot show* | a row of `gaps.md` `## Not verified` is closed in place by the word `closed`, in a form a script reads |

- **F16, read.** The measurement the owner's decision on the reading stands on: issue #1702's comment of 2026-11-30, and the scratch frame of #1704 it measures, whose *Grounding* held a policy table and facts that no edge, decision or order of that frame cited, such as that `routing.md` stands and that `agentory/follow-up.md` holds no row for the work.

## Scope

In:

Items 1 to 8 are phase 1's, items 9 to 16 are phase 2's and items 17 to 25 are phase 3's. Where a phase 3 item changes what an earlier item built, the earlier item cites it. Item 10 says what phase 2 does with each paragraph phase 1 wrote into `agents/framer.md`.

1. `agents/framer.md` is the guide's home, under the name *A frame states the plan and leaves the code to the build*. The guide holds the two columns of the issue's table, the question that decides a sentence (whether another person or program breaks when it changes), and the one-place rule: a fact stands once across `frame/design.md`, `frame/plan.md` and `frame/questions.md`, and every other place cites it by heading or item number.
2. `templates/records/sdd-design.md`: each section's placeholder says what that section holds in the guide's terms, so a session that frames from the template alone (F6) meets the guide section by section. *Data & interfaces* keeps its heading and holds the formats that cross a boundary; a work that has none writes one line saying so. The headings, the two table headers, the empty `## Rule changes`, the `## Removes` table and the mark stay as they read.
3. `templates/records/sdd-plan.md` *Technical context*: the placeholder asks for the files the work builds on and no line number. Item 11 holds what else of the template changes.
4. A coordinate in a frame names the file a claim stands in, with the document's heading where the plugin's citation form takes one. It holds no line number. It names a unit of code in a `## Removes` row, whose column keeps its form, in the fold for a unit a fix needs (item 7, G7), and in the place item 21 adds.
5. `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*: the read also looks for a fact stated in two places and for a sentence of code detail the guide leaves to the build. Each goes to the framer as a proposal in the same message, and the step cites item 1's rule. The exchange, its bound of one message each way and its counts are unchanged.
6. `agents/inspector.md` names one case: two statements of one fact in the frame that disagree with each other, or a frame sentence saying what the work does or concludes that HEAD contradicts, is a claim that does not hold, written in `inspection.md` with `withheld`. *Never* keeps its bar on re-judging the design, so a frame that repeats a fact in agreeing words, or holds code detail, is no finding of the inspector's.
7. `skills/implement/fold-and-reframe.md`, the fold for a unit a fix needs: the fold keeps writing the unit's name or path (G7), and states an interface in *Data & interfaces* only where the unit crosses a boundary. It states no arguments of a unit that crosses none.
8. Cases in the files of F4 that hold what a reader resolves: that the framer's definition carries the rule, that the orchestrator's section cites it, that the inspector's definition names the case, and that the two templates no longer ask for the code's coordinates or a line number.
9. `agents/framer.md` is written anew on the structure below, derived from the framer's job and the guide (F8, G11). Each part is written by what it gives the frame and what it leaves to the build, so the guide is how each step reads and no part points a framer at the second column of the guide's table.

   | Part of the definition | What it gives the frame | What it leaves to the build |
   |---|---|---|
   | *Job* | what a frame is: the guide under its name, read before the first step; and the files the framer writes, each with the rows of the guide's first column it holds | what the guide's second column names |
   | *Order of work*, the start | `routing.md` read, the skeleton written, the sections of `skills/implement/SKILL.md` opened | nothing |
   | the reading of what outranks the code and of what the work meets, each source read as item 17 states | the scope's edges, the clauses of *Grounding* that item 18 admits, `## Rule changes`, the results the work owes, the alternatives nobody argues again, and *Overlap with the release* with its order | nothing |
   | the reading of the tree | the files the work builds on, whether something in the tree already does what the work adds, and a bug's cause as the code or a probe shows it | the units inside those files, with their names and arguments; and how a dependency behaves, except where a result the frame promises or a choice between two approaches turns on it |
   | the judging | each question the plan turns on, answered from a document, the tree or a probe, or made a row of `frame/questions.md` | a question whose answers differ only in how the code is written, which gets no probe and no row |
   | the writing and the hand-back | the frame's files in their order, and the report | nothing |
   | *Never* and *Rules* | what holds at more than one step: who is asked, where a probe runs, what a search cell holds, what a *Verified by* cell names (item 14), the sections a script reads, the mark, the bound on a call, the orchestrator's reading, the fold | nothing |

10. Each paragraph of `agents/framer.md` as it stands at `6d984086a` has the fate below. A paragraph that is kept keeps its sentences. Where a kept paragraph says what a frame holds or how it is written, its row says why it asks for nothing the guide's second column names. What a rewritten or merged paragraph loses is a row of `## Removes`.

    | Paragraph | Fate | What the refactor leaves, or why the paragraph is kept |
    |---|---|---|
    | the paragraphs that govern procedure alone: the sentence under the title; *Job*, the paragraph opening "You draw the frame"; *Order of work* steps 1, 2 and 3; *Never*; *You ask nobody anything*; *A row only a person can answer is reproduced in full in the report*; *Your mark goes at the foot of `frame/design.md`*; *Bound each call, not the reading*; *An orchestrator's reading of the frame is answered in one exchange*; the pointer to `skills/implement/fold-and-reframe.md` | kept | the step *Bound each call, not the reading* names follows item 9 |
    | the front matter's `description` | rewritten | it says the framer states the plan and leaves the code to the build |
    | *Job*, the paragraph opening "Your writes are" | merged with the guide's paragraphs | the files written, their templates, and the bar on `routing.md` and on a write not named. What each file holds is stated once, by the guide. The keep files are named by citing G10's section |
    | *Order of work* step 4 | rewritten | the two reading rows of item 9, each source named with what it gives the frame. The definition of when two work items meet stays, in one place, for the plan template to cite |
    | *Order of work* step 5 | rewritten, and merged with the rule *What the tree can answer, you answer* | the rows of item 9 on the tree and on the judging. The assumptions on what the tree already does and on a bug's cause stay |
    | *Order of work* step 6 | kept | it opens the prose rules for the records' language |
    | *Order of work* step 7 | kept | it gives the order the frame's files are written in |
    | *Order of work* step 8 | kept | each line of the report it lists is a row of the guide's first column, a label, or a path |
    | *What the tree can answer, you answer* | merged into the judging step, and gone as a rule | its sentence on a fact that reaches the framer in prose |
    | *A question a command answers is answered by running it* | rewritten | it governs a question the plan turns on (G9). The scratch directory, the clone, the bar on the repository's checks and the answer's line in `## Grounding` labelled `executed` stay as they read (F9, F10) |
    | *A search you write into a cell is run before the cell states its result* | rewritten | a search cell is written for an absence the work promises over the tree. The paragraph keeps the framer's own act: the search is run at the commit *Grounding* names before the cell states its result, and each line it prints is named by the *Scope* item or the `## Removes` row that takes it, or kept by a keep file. The rest is cited from G10's section |
    | *Each phase's Verified by cell names the command of every suite its set falls in* | rewritten | the cell names two things. One is the command of each suite the phase's change can fall in, as the repository's contribution guide names it; which files of a suite the phase touches is the build's (F11). The other is the run of item 14, named by the product's entry point and a person's inputs, which are what a person sees and no file of a suite |
    | *Replacing a structure is weighed with keeping it* | kept | it asks for one row of *Alternatives considered*, the guide's row on the decision taken and what was dropped. It names a structure as a whole and none of its units |
    | *`questions.md` is the residue, not a collection* | kept, and its last sentence rewritten by item 20 | it is the guide's row on open questions with their defaults, and its head points at a ground and restates none |
    | *A frame states the plan and leaves the code to the build*, phase 1's | moved to *Job* and merged with the paragraph opening "Your writes are" | its name, its table, the one-place paragraph and the coordinate paragraph |
    | *A design states its rule changes* | kept | `## Rule changes` is a form a script reads, the guide's row on a field a check reads |
    | *A removal is named once, at the frame* | kept | `## Removes` is one of the places the guide's coordinate paragraph lets a unit be named, and the paragraph cites where the review reads it |
    | *A mark is not the answer to a blocked step* | kept | it decides whether a work adds a mechanism, an edge of the scope, and what `## Removes` owes in return |

11. The two templates keep their section lists (`frame/plan.md` *Alternatives considered*, the rows on the lists), and these placeholders change. `templates/records/sdd-design.md` *Grounding*: the line on facts asks for a fact that a *Scope* edge, a verdict of the plan or a phase's order stands on, labelled `executed` or `read`, and for no account of the code as it stands. `templates/records/sdd-plan.md` *Technical context*: the clause on the failure scenario of the chosen approach goes, since the chosen row of *Alternatives considered* holds it. `templates/records/sdd-plan.md` *Overlap with the release*: its citation of the step that defines when two work items meet follows item 10.
12. Each text that cites a paragraph or a step that item 10 or item 15 moves, merges or renumbers changes in the same commit, so the citation resolves: the texts F9 lists, and whichever the suite's citation case finds beyond them.
13. Cases. Phase 1's cases stay, since each holds a sentence the refactor keeps. One case is added, holding that the guide stands in *Job*, above *Order of work*. A case older than this work that reads a paragraph item 10 rewrites, such as the one that reads the reading step by its number, moves with the paragraph and keeps what it held. Cases are added for items 14 and 15, each holding what a reader resolves there.
14. `agents/framer.md`, the paragraph on a *Verified by* cell (item 10's row), and `templates/records/sdd-plan.md` *Phases*, whose table header stays: for each promise of the issue that a phase delivers, the cell names one run on the real path with no stand-in, which is the product's own entry point, its real dependencies and the inputs a person gives it. A promise is a *Done when* item of the issue; where the issue lists none, a promise is a row of the frame's *User scenarios & acceptance*, so the promises are not derived a second time. The cases that use a stand-in keep holding the mechanism. Where no party of the build can take the run, since it spawns an agent or needs a platform the build's machine lacks, the framer writes in the cell which of the two causes holds, and the orchestrator takes the run at the place item 22 gives. No other cause excuses the run, and a crafter that cannot take a run the cell names hands its promise back `unverified`, without writing an exception of its own. Item 23 says which run a promise takes.
15. `agents/crafter.md` *Order of work*, rewritten in place (F14): the step that runs the phase's set also takes each run on the real path the cell names, and the hand-back step labels a claim that a promise holds `executed` only from that run. A run with a stand-in is `executed` for what its case holds. A promise no run on the real path reached is `unverified`, with who answers it.
16. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* names the orchestrator's step of item 14, in the sentence that orders the acts, rewritten in place. Item 22 gives the step's place and its record.
17. The reading is narrowed, and the reading steps of `agents/framer.md` are rewritten to it in place. A framer reads these for every work item, since each is a bounded read that shows a question the framer cannot know to ask: `routing.md`; the ticket with its comments; `agentory/follow-up.md`; the index of the policy root; `agentory/parity.json` where it is declared; and each other work item the spawn names or the issue orders this work against. It reads the rest only for a question the plan turns on: a policy document the index gives for the work's subject, with its `check:` lines and the unsettled `## Rule changes` on it; an earlier work item's records; the process changes; and the tree, as item 9's row on it states. The plan template's *Overlap with the release* names the same set of work items.
18. A clause or a fact goes into `## Grounding` only where a *Scope* edge, a decision or a phase's order stands on it. A source that gave the frame none, and a clause every work item is held to whatever its subject, such as a contract rule, are named in the report's line on what was read and in no file of the frame. The definition's reading steps say so, and the *Grounding* placeholder of `templates/records/sdd-design.md` asks the same of its table and of its facts. A probe's answer stays a line labelled `executed`, since a decision stands on it (F10).
19. `templates/records/sdd-design.md` *Scope*: the placeholder asks for what is in and what is out with why, and cites by its row of *User scenarios & acceptance* each result a person or another program sees. The results stand in that table, which has the *Verifiable how* column.
20. `agents/framer.md` *`questions.md` is the residue, not a collection*: its last sentence says that a question whose answers would not change what gets built is the build's, citing the judging step, and is written in no file of the frame.
21. The guide's coordinate paragraph and its table row name one more place for a unit of code: where `agentory/parity.json` is declared, each item of the original's output surface in `## Grounding`, in the form G12's section gives, a line number at the baseline among it. The baseline is a commit the build does not change, so the reason a frame holds no line number does not reach it.
22. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the sentence that orders the acts: the orchestrator's runs on the real path stand in the sequence, once the last round leaves no finding open and before the broad run. A fix that a failing run causes is then read by a round. At the same place the orchestrator takes a run that a phase or a fix pass handed back `unverified`, and crafter step 7 names the orchestrator for it. The record of each such run is the promise's row of `gaps.md` `## Not verified`: the builder writes the row, and the orchestrator closes it in G13's form, naming the command it ran and the commit it ran at. `skills/implement/SKILL.md` *3. The SDD file set* names the orchestrator beside the builder for that file. `agents/inspector.md` reads those rows where it compares the parties, and a promise whose row stands open is a `withheld` reason. Where a run needs a platform that the orchestrator's machine lacks too, the frame holds it as a person's row of `frame/questions.md`, the row of `gaps.md` names that person, and that open row is no `withheld` reason.
23. `agents/framer.md`, the paragraph on a *Verified by* cell, and `templates/records/sdd-plan.md` *Phases*: where a promise is what a file of the tree states, its run on the real path is a case that reads that file in the tree and no copy of it. Where a promise is what a party or a program does under that file, the run starts that party or program.
24. `docs/running/the-agent-set.md` takes the operation of `## Rule changes`, which the settle writes.
25. The build's own: round 1's findings 7 and 9, as `trail/rounds/round-1.md` states them; a case for each of items 17 to 23 that holds what a reader resolves there; and each text and case that cites a sentence these items move, changed in the same commit (item 12).

Out, each with its reason:

- **A script, an eval case or a mark that reads a frame for a repeated fact or for code detail.** No script can tell two wordings of one fact apart (G2), and the issue leaves it to a reader's judgment.
- **A bound on a frame's length, its rows or its coordinates.** The guide decides sentence by sentence, and a count is context and no criterion (G2).
- **`## Rule changes` written once where G8 asks for the edition's operation too.** The form is read by a script, and the settle writes each edition from its own operation.
- **Frames already committed, this release's other work items' among them.** Item 6 reads them as it reads any frame. Nothing rewrites them to the guide.
- **`agents/crafter.md` outside items 15 and 22, `agents/proofer.md`, `skills/implement/fix-pass.md` and `templates/records/sdd-questions.md`.** The builder still judges the frame before building to it, the fix pass's stop reads the headings item 2 keeps, and the questions template's columns already hold a question with its default.
- **`skills/verify/SKILL.md` and contract rule 4, which give the labels their meaning.** `executed` keeps its meaning (F14). Item 15 says which run a claim of a promise needs, and the issue names the crafter's definition for it.
- **The keep file as a mechanism: G10's section, `agents/crafter.md`, `skills/implement/scripts/range_read.py` and `lib/optin.py`.** A keep file is a file a phase's command reads, so by the guide's question it is a format that crosses a boundary. Whether the mechanism stays is weighed against what it caught, which a fold does not read. Item 10 takes out of the framer's definition what repeats that section.
- **The headings `## Job`, `## Order of work`, `## Never` and `## Rules`.** A case holds them for each agent's definition, and the other definitions are cited by them (F9). The structure of item 9 stands inside them.
- **The cases under `evals/behaviour/framer/` and their graders.** Item 10 keeps what they read (F10). Whether they pass under the refactored definition is the row of `frame/questions.md`.
- **`skills/implement/SKILL.md` *3. The SDD file set* outside item 22, and `skills/legacy-parity/SKILL.md` and `agents/tracer.md`.** What they say of the frame's files and of a migration's coordinates stands, and item 21 writes the guide to it.
- **A row of `agentory/follow-up.md` that measures the change.** The issue names no measure, and the run's comment on the flow log already counts the exchange's proposals.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 what phase 1 built | *Scope* items 1 to 8 | the cases of *Scope* item 8; *Command P1* of `frame/plan.md` prints nothing; the proofer reads each item's text against the issue's table |
| S2 a detail that crosses a boundary stays | Given a proposal against a sentence that another person or program reads, such as a field a check reads, when the framer answers, then it rejects with that ground and the sentence stays | the proofer reads the guide's deciding question |
| S3 a read that finds nothing | Given a read of the frame that finds no repeated fact and no code detail, when the orchestrator spawns the build, then no row is written for the read, as before this work | the proofer reads the section's unchanged sentences |
| S4 a dated section | Given a statement of the tree in *Grounding* or *Technical context* that the build moved, when the inspector reads it, then it is no disagreement (G4) | the proofer reads the inspector's case against G4 |
| S5 an older frame | Given a frame committed before this work, when any party reads it after the release, then *Scope* item 6 applies to it and nothing asks for its rewrite | the proofer reads that no sentence added names frames by date |
| S6 the refactored definition | *Scope* items 9 and 10 | the case of *Scope* item 13 on the guide's place; the proofer reads each paragraph against its row of item 10; the graders of F10 read the probe's line |
| S7 the templates | *Scope* item 11 | the proofer reads the placeholders; phase 1's template cases |
| S8 a citation of a moved paragraph | *Scope* item 12 | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and the cases F9 names |
| S9 a promise and its run on the real path | *Scope* items 14 and 15 | the cases *Scope* item 13 adds for them; the proofer reads the framer's paragraph, the plan template and the crafter's steps against the issue's section *A promise is run on the real path in the phase that delivers it* |
| S10 the narrowed reading and round 1's answers | *Scope* items 17 to 25 | the cases of *Scope* item 25; the proofer reads each item against the finding of `trail/rounds/round-1.md` it answers; the orchestrator's run of `frame/plan.md` phase 3 |

## Data & interfaces

This work changes no format that crosses a boundary. It keeps these as they read:

- the headings, table headers and mark of the two templates, which `chain_check.py`, `settle.py`, `skills/implement/fix-pass.md` and the readers of F4 and F12 read (*Scope* items 2 and 11);
- the headings of `agents/framer.md` that a case holds, and the name of each paragraph another text cites (F9, *Scope* item 12);
- the line of `## Grounding` labelled `executed` that holds a probe's answer, and the *Verified by* column, which the graders of F10 read.

## Rule changes

- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: So does a question whose answer is a behaviour, a time or an output a read-only command gives:
  to: So does a question the plan turns on whose answer is a behaviour, a time or an output a read-only command gives:

## Removes

The guide of *Scope* item 1 is added, and these go in return. The rows from the paragraph opening "Your writes are" down to the plan template's are phase 2's, and those below them are phase 3's. The inspector's read of *Scope* item 22 is added so that the record of a run has a reader, and nothing goes in return for it. The run of *Scope* item 14 is a rule added to a cell that stands, and nothing goes in return for it: the cases that use a stand-in keep holding the mechanism, as the issue states. What they cost is the issue's record: the first run on the real path in owlery #474 was the inspector's, three frame sentences of code detail in owlery #474's phase 1 that the build proved wrong, and about fifteen sentences rewritten for one decision in owlery #393's run.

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
| the reading of the policy in force, of the earlier work items' records and of the process changes for every work item | `agents/framer.md` *Order of work*, the two reading steps | each is read for a question the plan turns on (*Scope* item 17) |
| the sentence "Where different answers would not change what gets built, write the assumption down and continue" | `agents/framer.md` *`questions.md` is the residue, not a collection* | the judging step of *Order of work*, which leaves such a question to the build |
| the clause asking for what a person or another program sees once the work is built | `templates/records/sdd-design.md` *Scope* | the row of *User scenarios & acceptance* in the same template |
| the sentence opening "The orchestrator spawns the inspector only once it has taken", which stands beside the order of the acts | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | the sentence that orders the acts, in the same paragraph |

Framed 2026-11-30 by framer, before the build.
