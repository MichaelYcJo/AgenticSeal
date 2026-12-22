# Design: 1797915868-the-frame-lists-each-statement-of-a-rewritten-fact

The tree as read at `23f3c6bc738e91f985d615bf2d114e028e901f5e`.

## Scope

In round 1 of each work item of milestone `release: 0.68.1`, the main finding was a sentence elsewhere in the tree that still stated the fact the change had rewritten (#2111). In #2101 the frame's own search had printed that sentence, and the frame judged in `frame/grounding.md` that it held. Neither the crafter nor the inspector opens that file (`frame/grounding.md` *Facts* G1 and G2). This work gives `frame/design.md` one section that holds each fact the work rewrites, every statement of it the frame's search printed, and that search. The builder rewrites from that section, and the orchestrator's reading of the frame and the finding round read it.

In:

1. **The form.** `templates/records/sdd-design.md` gains the section `## Statements of a rewritten fact`, in the form H1 states, between `## Rule changes` and `## Removes`. The result is row A1.
2. **The framer's rule.** `skills/implement/framing.md` *Rules*, the item opening "Another place that states, cites or reads what the work changes" of the checklist rule, names each place its search prints as a row of that section. That replaces the item's clause that names the place in a *Scope* item, a `## Removes` row or a `## Rule changes` row, or says in `frame/grounding.md` why it holds (`## Removes`). A place the build rewrites in a document of the policy root also stands as a row of `## Rule changes`, and a place the build takes out also stands as a row of `## Removes`, since only those rows have the build write the policy root or take a thing out. The search's commands stand in the section, and `frame/grounding.md` holds no copy of them. The item keeps its one `left to the build` row for each further place outside the policy root, and keeps its sentence that a further place in the policy root reaches the framer as a gap. `agents/framer.md` *Job* names the section in its bullet for `frame/design.md`, and the table of *Job* gains its row in the column `A frame states`. The paragraph of the same file opening "A search you write into a cell is run before the cell states its result", `templates/records/sdd-grounding.md` and the sentence of `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* on the lines a later phase changes or removes follow the same home, as R1's table names them. The result is row A2.
3. **The phase that rewrites.** `templates/records/sdd-plan.md` *Phases*, in the comment's sentence on *Delivers*, has the cell cite each fact of the section whose statements the phase rewrites, by its `R<n>`, beside the *Scope* items and the handovers. The result is row A3.
4. **The builder.** `skills/implement/sentences-against-the-code.md` gains the section `## The statements the frame lists`, and its opening paragraph names the step that opens that section. The section has the builder of the phase whose *Delivers* cell cites a fact rewrite each statement the fact's table marks `rewritten`, take out each it marks `removed`, and read each it marks `stands` against what the phase wrote. A `stands` statement that still states the old fact is rewritten, named or written as a gap by where it stands, as the bullets of *Each fact the change removed or changed* give such a sentence, and it is named as a *no* of the frame in `trail/phases/phase-N.md` under `## What this phase found`. *Each fact the change removed or changed* lists the section among the sources of the builder's facts, so the builder's own search still runs for every fact the change removed or changed, the frame's among them. Its account names no place that the frame's table names as `stands` where the build left the place as the row says. `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **A statement HEAD contradicts is fixed where the builder writes it**, sends the phase whose *Delivers* cell cites a fact to that section. `agents/crafter.md` *Job* names the rewrite among the crafter's writes, and step 5 of its *Order of work* opens the section where the phase's *Delivers* cell cites a fact. The results are rows A4 and A5.
5. **The orchestrator's reading.** `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*, its first paragraph, has the orchestrator also look in the section for three things: a fact that a *Scope* item, a handover, a `## Rule changes` row or a `## Removes` row changes and the section does not hold; a statement of a held fact that a search of the orchestrator's own, on the fact's names and words, prints and the fact's table does not name; and a `stands` row whose reason the fact, as the work leaves it, makes false. Each is a proposal to the framer, as that paragraph has every reading go. The result is row A6.
6. **The round.** `agents/proofer.md` *Rules*: the rule opening **A round reads the records a later step acts on** names the section among the parts of `frame/design.md` its list holds. A new rule has a finding round read each statement the section lists at the target, against the fact as the work leaves it. A statement that still states the old fact, or that the target contradicts, is a finding located at that statement. The result is row A7.
7. **The policy.** `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* gains the rule of the `## Rule changes` row, after the paragraph opening **The builder reads each sentence its change wrote**, with a `check:` line naming the case that reads it. The result is row A8.
8. **The cases.** A case reads each of items 1 to 7 in the tree and holds what its row of *User scenarios & acceptance* asks of the text. The statements of this work's own facts are `## Statements of a rewritten fact` below, and the phase rewrites them as its *Delivers* cell states.

Out:

- The inspector. The issue asks nothing of it, and it samples the builder's account of the search as it does now (`agents/inspector.md` *Order of work* step 3). That account still names each place the build left standing that the frame's table does not name.
- A `kind:` value for a finding on a second statement of a rewritten fact. Such a finding takes the first value of the order `skills/code-review/SKILL.md` *The record* gives, as every finding does, and the reading of the issue's *Done when* 2 classes round 1's findings by reading their text, not their `kind:` line (`frame/grounding.md` *Alternatives dropped*).
- A check that refuses a design without the section. The issue asks for none, and the orchestrator's reading (item 5) reads the section before any build.
- How the orchestrator rewrites a frame in place after a decision. `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* rewrites each statement of the decision's fact in every section of every frame file, which reaches the new section as it stands (G8). #2119 changes how that rewrite is made.
- A fix pass. Its facts are those its range removed or changed (`skills/implement/fix-pass.md` *The narrow set, then the read of the range*), and the frame's section adds nothing to them.
- The settle's read of the policy root for a fact stated in two files, which is #2112's.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 The form holds the list | Given `templates/records/sdd-design.md` in the tree, its level-2 headings run `## Scope`, `## User scenarios & acceptance *(mandatory)*`, `## User flow`, `## Data & interfaces`, `## Rule changes`, `## Statements of a rewritten fact`, `## Removes`, and the new section's comment gives H1's form: the `### R<n>` heading, the line naming what changes the fact, the fenced search, the table and its three words, the line for a search that printed no other statement, and the no-change block for a work that rewrites no fact. | a case that reads the template in the tree |
| A2 The framer lists | Given `skills/implement/framing.md` and `agents/framer.md` in the tree, the checklist item has each place its search prints stand as a row of the section, keeps its `left to the build` row for further places outside the policy root and its sentence on a further place in the policy root, and no longer has a place stand in `frame/grounding.md`; `agents/framer.md` *Job* names the section. Given a framer started from a plugin directory that is a clone of the branch, on a work item whose change rewrites a fact, its `frame/design.md` holds the section with each such fact's search and statements. | a case that reads both files in the tree; the framer's run of `frame/plan.md` *Phases* phase 1 |
| A3 The phase cites its facts | Given `templates/records/sdd-plan.md` in the tree, the *Phases* comment has *Delivers* cite each `R<n>` whose statements the phase rewrites, and keeps its citations of the *Scope* items and the handovers. | a case that reads the template in the tree |
| A4 The builder rewrites | Given `skills/implement/sentences-against-the-code.md`, `skills/implement/SKILL.md` and `agents/crafter.md` in the tree, the new section has the builder of the phase whose *Delivers* cell cites a fact rewrite each `rewritten` statement, take out each `removed` one, read each `stands` one against what the phase wrote, and treat a `stands` statement that still states the old fact as *Each fact the change removed or changed* treats such a sentence and as a *no* of the frame; the paragraph of `skills/implement/SKILL.md` and step 5 of the crafter send that phase there, and the crafter's *Job* names the write. | a case that reads the three files in the tree |
| A5 The builder's own search stays | Given `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed*, the builder's facts come from its diff and from the frame's *Scope*, `## Rule changes`, `## Removes` and the new section, and the account names no place the frame's table names as `stands` where the build left it so. | a case that reads the file in the tree |
| A6 The orchestrator reads the list | Given `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*, the reading looks for the three things of *Scope* item 5, each a proposal to the framer. | a case that reads the file in the tree |
| A7 The round reads each statement | Given `agents/proofer.md` *Rules*, the list of records a later step acts on names the section, and the new rule has a finding round read each listed statement at the target, a statement that still states the old fact or that the target contradicts being a finding located there. | a case that reads the file in the tree |
| A8 The policy states the rule | Given `docs/running/the-agent-set.md`, the rule of the `## Rule changes` row stands in the section it names with a `check:` line, and `bin/agentic rules --check` exits 0. | a case that reads the file in the tree; `bin/agentic rules --check` |
| A9 A frame drawn before the release | Given a `frame/design.md` with no such section, as every frame drawn before the release that carries this work, no *Delivers* cell cites an `R<n>`, so no builder opens the new section for it, the builder's own search lists its facts from the diff and the other sections as before, and a round reads no listed statement. | read by the round |
| A10 The share of round 1 findings | Over the first work items framed after the release that carries this work, the share of round 1 findings that are a second statement of a rewritten fact is read against this milestone's: 2 of 2 items, their main finding each, as context. | the later act of `frame/plan.md` *Phases* phase 1 |

## User flow

The work changes no flow a user follows: it changes what a frame holds and which parties read it, and a person's routing answers, approval and pull request stay as they were.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The section `## Statements of a rewritten fact` of `frame/design.md`, standing after `## Rule changes` and before `## Removes`. A rewritten fact is a fact of the tree that a *Scope* item, a handover, a `## Rule changes` row or a `## Removes` row changes, moves or removes. Each fact opens with a level-3 heading `### R<n> <what the fact is about>`, `<n>` counted from 1 in the order of the headings. Under it stand, in this order: one line naming the *Scope* item, handover or row that changes the fact; one fenced block holding each search command as it ran from the repository's top at the commit the design names; and a table whose header is `\| Statement \| The build \|`. Each row's first cell names one statement the search printed, the one the changing item writes among them, as its backticked path, then the heading it stands under in italics where the file has headings, then the sentence's opening words in quotes. Each row's second cell opens with one of three words: `rewritten`; `removed`, followed by the coordinate of its `## Removes` row; or `stands`, followed by why the statement holds once the work leaves the fact as it does. Where the search printed no statement but the one the changing item writes, the line `The search printed no other statement.` stands in place of the table. Where the work rewrites no fact, the section holds the no-change block of `skills/settle/rule-changes.md` *The no-change block* alone. A phase's *Delivers* cell cites `R<n>` for each fact whose statements that phase rewrites. | the framer, which writes it; the builder of the phase whose *Delivers* cell cites the fact, and the builder's search in the plan's last phase (*Scope* item 4); the orchestrator's reading at the spawn (item 5); the proofer of a finding round (item 6); a framer spawned later for a fold |

## Rule changes

| Rule | Document |
|---|---|
| The framer lists in `frame/design.md` each fact the work rewrites, with the statements of it that its search prints and the search that found them, so that a statement missed costs a read at the frame and not a round. The phase that rewrites the fact rewrites its statements, the orchestrator's reading of the frame and the finding round read them, and the builder's own search in the plan's last phase still runs for every fact the change removed or changed. | `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* |

## Statements of a rewritten fact

### R1 Where a frame names each other place that states, cites or reads what the work changes

Changed by *Scope* item 2.

```
git grep -n -i -E 'another place that states|why the place holds|further place|each place the search prints' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'named by a \*Scope\* item|The run goes into|changes or removes by' a58a71ce7 -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/framing.md` *Rules*, "Another place that states, cites or reads what the work changes." | rewritten |
| `skills/implement/framing.md` *Rules*, the paragraph opening "A search you write into a cell is run before the cell states its result", its clauses that a *Scope* item or a `## Removes` row names a line the build changes or removes and that the search's run goes into `## Facts` of `frame/grounding.md` | rewritten |
| `templates/records/sdd-grounding.md`, its line on where a search's run stands | rewritten |
| `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*, the sentence on how the lines a later phase changes or removes are named | rewritten |
| `tests/text/test_a_frame_names_what_the_build_fills.py`, the case that reads that item, its words "a *Scope* item, a `## Removes` row or a `## Rule changes` row" and "why the place holds as it stands" | rewritten |
| `tests/text/test_a_frame_names_what_the_build_fills.py`, the docstring's words "another place that states what the work changes" | stands: they name the kind of gap the item answers, which stays |
| `tests/text/test_the_rules_have_one_owner.py`, the words "corrects in that commit each place the search prints that states the fact" | stands: they pin the orchestrator's search after a decision in `skills/implement/decisions-after-the-frame.md`, which is another fact |

### R2 The sections of `frame/design.md`, and the ones its readers act on

Changed by *Scope* items 1 and 6.

```
git grep -n -F 'sdd-design.md' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'of `frame/design.md`, \*Scope\*|frame/design.md`, including|the frame.s files other than|for the sections that' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E '"## (Rule changes|Removes)"' 23f3c6bc7 -- tests
```

| Statement | The build |
|---|---|
| `templates/records/sdd-design.md` | rewritten |
| `agents/framer.md` *Job*, "`frame/design.md`, from `templates/records/sdd-design.md`" | rewritten |
| `agents/framer.md` *Job*, the table opening "A frame states" | rewritten |
| `agents/proofer.md` *Rules*, the rule opening "A round reads the records a later step acts on", its item "of `frame/design.md`, *Scope*" | rewritten |
| `skills/implement/SKILL.md` *3. The SDD file set*, the row of `frame/design.md`, its cell opening "WHAT:" | stands: the cell already leaves out *Data & interfaces*, `## User flow` and `## Removes`, so it states no closed list of the sections |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, "The frame's files other than `frame/grounding.md`" | stands: it cites the proofer's list for the sections its readers act on, which *Scope* item 6 makes name the new section |
| `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*, "Where the decision leaves no design choice open" | stands: it rewrites each statement of a fact in every section of every frame file, and the sections it names are examples (G8) |
| `docs/running/the-agent-set.md` *What each party writes, and when*, "is named once, in the frame's `## Removes`" | stands: what the work removes stays in `## Removes` |
| `skills/code-review/scripts/pr_body.py`, the comment over `REMOVES` | stands: the body copies the same two sections |
| `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, the asserts that `## Rule changes` stands before `## Removes` and `## Removes` before the mark | stands: the new section stands between the two (G5) |
| `tests/behaviour/test_the_frame_is_cut_by_reader.py`, its reading of the design template | stands: it reads the commit line and the absence of a grounding section |
| `tests/behaviour/test_waiver_decided_at_start.py`, its reading of the design template | stands: it reads the mark |
| `tests/skills/test_pact_check.py`, "`templates/records/sdd-design.md` writes" | stands: it reads the pact table's form |
| `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py`, the comment on the template's scenario heading | stands: it reads the scenarios' heading and header |
| `tests/text/test_the_rules_have_one_owner.py`, its reading of the template's `## Scope` and of the proofer's item "of `frame/design.md`, *Scope*" | stands: it reads *Scope*, and asserts words of the proofer's item that the item keeps |
| `tests/skills/test_pr_body.py`, `tests/lib/test_lines.py` and `tests/text/test_settle_reads_before_it_removes.py`, their `## Removes` and `## Rule changes` | stands: each builds or reads its own text, not the template |

### R3 Which facts the builder's own search lists, and what its account names

Changed by *Scope* item 4.

```
git grep -n -i -E 'lists the facts|facts from its diff|account of (the|its) search|account of that read|for each fact the builder searched' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'searches the tree for each fact' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed*, "The builder lists the facts from its diff" | rewritten |
| `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed*, "For each fact the builder searched for" | rewritten |
| `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed*, "The builder searches the tree for each fact its change removed or changed" | stands: the search still runs for each such fact |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "The builder reads each sentence its change wrote" | stands: the builder still searches for each fact the change removed or changed |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, "The record of the plan's last phase holds the account of its search" | stands: the account stays in that record |
| `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, "The account of that read quotes its commands" | stands: a fix pass's facts are its range's |
| `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*, "The commit's body is the account of the search." | stands: it is the orchestrator's own search after a decision |
| `templates/records/sdd-phase.md`, the comment naming each part of `## What this phase found` | stands: it names the account and cites its home |
| `tests/text/test_a_change_reads_its_sentences_against_the_code.py`, "in the plan's last phase, the account of its search" | stands: that sentence of `skills/implement/SKILL.md` stays |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "The account of that read quotes its commands" | stands: the fix pass's account stays |
| `tests/text/test_the_rules_have_one_owner.py`, "The commit's body is the account of the search." | stands: as the row of `skills/implement/decisions-after-the-frame.md` above |

### R4 The steps at which the builder opens `skills/implement/sentences-against-the-code.md`

Changed by *Scope* item 4.

```
git grep -n 'sentences-against-the-code' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'opens this file at|in the plan.s last phase and in a fix pass' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/sentences-against-the-code.md` *implement, the sentences read against the code*, "The builder opens this file at two steps" | rewritten |
| `agents/crafter.md` *Job*, "in the plan's last phase and in a fix pass, the rewrite of each sentence" | rewritten |
| `agents/crafter.md` *Order of work*, step 5, "Read what the phase changes against the table" | rewritten: it gains the opening of the new section |
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, "A statement HEAD contradicts is fixed where the builder writes it" | rewritten: the paragraph gains the sentence that sends the phase to the new section, and its sentences on the two reads stand |
| `agents/crafter.md` *Order of work*, step 6, "Then open `skills/implement/sentences-against-the-code.md` and make its two reads" | stands: the two reads stay the last phase's |
| `skills/implement/SKILL.md` *3. The SDD file set*, "in the plan's last phase, the account of its search" | stands: as R3 |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "two reads stand in `skills/implement/sentences-against-the-code.md`" | stands: the two reads stay there |
| `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, the list of files whose change asks for a `### Process changes` table, and the sentence on the writer where the last rows are deferred | stands: neither names the steps that open the file |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the citation of *Each fact the change removed or changed* | stands: as R3 |
| `skills/code-review/gate-to-pull-request.md`, `skills/implement/fix-pass.md` and `skills/implement/orchestration.md`, their citations of the file | stands: each names a read of the orchestrator or of a fix pass, which the work leaves |
| `tests/behaviour/test_docs_line_wrap.py`, the file in its covered list | stands: the new section is held to the same width |
| `tests/text/test_a_change_reads_its_sentences_against_the_code.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`, their readings of the file | stands: they pin the two reads and the fix pass's account, which the work leaves |

### R5 What a phase's *Delivers* cell cites

Changed by *Scope* item 3.

```
git grep -n -i -E 'Delivers\*? (cell )?(cites|opens)|cites the design.s|handovers by number|handovers the phase delivers' 23f3c6bc7 -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'delivers\*? cell|\*Delivers\*' 23f3c6bc7 -- agents skills docs templates CONTRIBUTING.md README.md
```

| Statement | The build |
|---|---|
| `templates/records/sdd-plan.md` *Phases*, "*Delivers* opens with what the slice is" | rewritten |
| `agents/framer.md` *Job*, "as a phase's row cites the design's *Scope* items and the handovers by number" | stands: it gives a citation by number as an example, and stays true |
| `tests/text/test_the_rules_have_one_owner.py`, "the handovers by number" and "the handovers the phase delivers" | stands: the rewritten sentence keeps those words |
| `skills/implement/framing.md` *Rules*, the checklist's items on a spelling across a phase boundary and on what a check of the tree holds a commit to | stands: each names what a *Delivers* cell states in its case |
| `skills/implement/SKILL.md` *3. The SDD file set*, "What the phase was asked is the plan's Delivers cell" | stands |
| `docs/running/the-agent-set.md` *What each party writes, and when*, "Delivers cell holds what the phase was asked" | stands |
| `templates/records/sdd-design.md` *Data & interfaces*, the comment on a phase's `Stands on` and *Delivers* cells citing `H<n>` | stands: handovers keep that spelling |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| a rule sentence: the clause of the checklist item that names each place the search prints in a *Scope* item, a `## Removes` row or a `## Rule changes` row, or says in `frame/grounding.md` why the place holds as it stands | `skills/implement/framing.md` *Rules* | `frame/design.md` `## Statements of a rewritten fact`, a row for each place (*Scope* items 1 and 2). The crafter and the inspector open no part of `frame/grounding.md`, so a place judged there reached no builder, as in #2101 (`frame/grounding.md` *Facts* G1 and G2) |
| a test pin: the case's words "a *Scope* item, a `## Removes` row or a `## Rule changes` row" and "why the place holds as it stands" | `tests/text/test_a_frame_names_what_the_build_fills.py#test_another_place_that_states_what_the_work_changes_is_named_or_left` | the same case, which pins in their place the clause of *Scope* item 2 that names each place as a row of the section; it held that each place the search prints is named or reasoned, and it still does |

The work adds a rule, and no other mechanism can go in return. The builder's own search of `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed* stays, as the issue's Asked item 3 keeps it for facts the frame did not foresee, and #2097 shows such a fact: the build moved the commit that carries the version's move, which the frame had stated otherwise (G3). That search first shipped in v0.68.0, and both crafters of `release: 0.68.1` ran on the installed 0.67.0 definition (G4), so it has no run whose catch could be weighed against its cost.

Framed 2026-12-22 by framer, before the build.
