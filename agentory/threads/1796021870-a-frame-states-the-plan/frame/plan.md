# Implementation Plan: a frame states the plan and leaves the code to the build (#1702)

## Technical context

The tree as read at `4eaa7d1e2`.

The work is text that agents read, and cases that hold its citations. It builds on these files:

- `agents/framer.md`, whose *Rules* hold what a framer writes and whose *Job* already has a phase's Delivers cell cite the design's *Scope* items by number.
- `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`, which every frame begins from.
- `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, which already has the orchestrator look for what would grow the review load, and send each reading as a proposal.
- `agents/inspector.md`, whose step on the parties against each other names a disagreement as a `withheld` reason, and whose *Never* bars re-judging the design.
- `skills/implement/fold-and-reframe.md`, the fold for a unit a fix needs.

Constraints: the headings, table headers and mark that design *Data & interfaces* names stay as they read. A file every spawn preloads carries no check line (`skills/settle/rule-changes.md` *A rule has one shape*), so the cases of design *Scope* item 8 find the new sentences by their own words.

Failure scenario of the chosen approach, six months on: a work item of several phases whose later phase calls a function the earlier phase wrote. The frame no longer names that function, so the later phase learns its name and arguments from the earlier phase's record, `trail/phases/phase-N.md`, and from the tree. A crafter that leaves the name out of that record costs the next phase a read of the diff. That is cheaper than a frame sentence the build proves wrong, which costs a finding, a fix pass and a fold.

The fold of 2026-11-30 read the tree at `6d984086a`. Phase 2 builds on `agents/framer.md` and the two templates as phase 1 left them, on the texts and cases that read the definition's structure (design F9), and on `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*, which it cites and does not change. Its constraints are the formats design *Data & interfaces* keeps.

The second fold of 2026-11-30 read the tree at `76e9f9a2e`. Phase 2 also builds on `agents/crafter.md` *Order of work* (design F14).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The guide's home is `agents/framer.md`; the templates apply it section by section and the orchestrator's step cites it | the orchestrator opens the framer's definition for one rule at the read | chosen: every framer spawn preloads the file, and the issue's *Done when* names it. The cost falls once per work item, at a step that already reads the frame |
| The home is `skills/implement/SKILL.md` *3. The SDD file set* | every builder opens that file and pays for a rule only a frame's writer acts on | rejected, by design G1 |
| The home is a new file under `skills/implement/`, opened by the framer and the orchestrator | a first frame opens one more file at every spawn, for a rule every spawn needs | rejected, by design G1 |
| Keep *Data & interfaces*, narrowed to the formats that cross a boundary | a framer reads the old heading as an invitation to the code's interfaces | chosen. The premise that keeps it, checked: work items have such formats (design F5), and `skills/implement/fix-pass.md` reads the heading (design G7) |
| Replace *Data & interfaces*: rename it, or remove it and put boundary formats in *Scope* | a rename leaves the fix pass's stop and the fold citing a heading that earlier designs do not have; a removal leaves a field a check reads with no place of its own | rejected |
| A coordinate is the file, the heading where a document has one, and a unit of code in the two places design *Scope* item 4 names | a claim about one function of a long file sends its reader to search the file | chosen: a `## Removes` row is confirmed gone by the inspector, which a file alone cannot show, the fix pass's stop reads a fold's unit by its name (design G7), and every other claim is found by opening the file |
| A coordinate is the file alone, in those two places too | the inspector cannot confirm a removed unit from its file's name, and the fix pass stops again for a unit the fold could not name | rejected |
| The unit fold keeps the unit's name and states an interface only where the unit crosses a boundary | a fix pass builds the unit with arguments the framer would not have chosen | chosen: the fix pass's stop decides by name (design G7), and the round after reads the unit as it reads any fix |
| Leave the unit fold as it reads | *Data & interfaces* then means the code's interface in a fold and a boundary's format in a first frame | rejected |
| Drop the unit's name from the fold | the fix pass that follows finds no name in the frame and stops again | rejected |
| The orchestrator's existing read looks for the two things, in its one exchange | a read that finds neither still costs its reading | chosen: the step already reads the whole frame, before any build is spent |
| A proofer axis for a repeated fact or code detail in the frame | the finding arrives after the build, where each frame sentence costs a fix pass and a fold | rejected: the issue places the first reader where a frame costs least to change |
| A script or an eval case that reads a frame for either | it reports two wordings of one fact as different facts, or passes them | rejected, by design G2 |
| The inspector's case stands with its acts, and *Never* stays | an inspector reads the case as leave to judge a frame's length | chosen: the case names disagreement alone, and *Never* stands beside it |
| State the one-place rule in `docs/layout/the-record-layout.md` too | the settle and the framer's rule then state one fact in two files | rejected: design G3 already holds the rule between records, and this work's rule cites nothing of it a reader needs restated |
| Phase 2 rewrites `agents/framer.md` over phase 1's commits | a reader of the branch's history meets the guide as a rule first and as *Job*'s paragraph second | chosen: the sentences phase 1 wrote outside the definition and the templates stand under the refactor, and so does each of its cases (design *Scope* item 13) |
| Revert phase 1's commits whole, and build the refactor from the frame's commit | the orchestrator's read, the inspector's case, the unit fold and their cases are written a second time and read by a round a second time | rejected |
| The guide stands in *Job*, under its name, merged with what each file holds | a text that cites the name finds it in another section of the same file | chosen: a framer reads it before the first step, and *Job* then states once what each of the frame's files holds |
| The guide stays a paragraph of *Rules* | a framer meets the steps before the guide, and the paragraphs before it are written as they were | rejected, by the issue's *Rewritten in place, not added to* |
| The guide is spread over the steps and has no paragraph of its own | the design template, the unit fold and the orchestrator's read cite a name no paragraph carries | rejected |
| The definition keeps the headings *Job*, *Order of work*, *Never* and *Rules* | a framer reads the old headings as the old content | chosen. The premise that keeps them, checked: a case holds them for each agent's definition, and other texts cite them (design F9) |
| The definition takes headings of its own, one for each row of design *Scope* item 9 | the framer's definition is the one definition a reader cannot find a rule in by the headings the others share, and the case that holds them carves it out | rejected |
| Each source of the reading stays, tied to what it gives the frame | a source that gives a work nothing is still opened | chosen: the order of work asks what each reading is for, and a source goes only by a work that reads what it caught |
| Drop the earlier work items' rounds and the process changes from the reading | an alternative an earlier round argued through is argued again in a plan | rejected in this fold, which does not repeat the wide reading and so read no record of what either caught |
| A probe is run for a question the plan turns on | a framer judges a question to be the build's, and the build meets it with no row | chosen: the builder decides it in its phase record, as `skills/implement/SKILL.md` *3. The SDD file set* has it decide a row of the work's. G9's clause is kept |
| Probes leave the framer's definition | a question a command answers in a minute becomes a row for a person | rejected, by design G9 and F10 |
| The frame states the result owed and leaves a dependency's behaviour to the build | the build finds the dependency cannot give the result, after the frame is committed | chosen: the exception of design *Scope* item 9 covers a result or a choice that turns on the dependency, and the issue's first example is a sentence of the other kind proved wrong |
| The search rule keeps the framer's own act and cites the keep file's home | a framer that does not open the cited section writes a keep file in another form | chosen: the section is the one home of that form (design G10), and the builder and the round read the file against it |
| The keep file leaves the frame, and the builder writes it | the party that removes the lines also lists the lines that may stay | rejected: design G10's section has the framer write it before the build, and this fold read no record that weighs the mechanism |
| A *Verified by* cell names each suite's command | a crafter runs a suite's command over more files than the phase touched | chosen: the cell cannot go green over a file it did not run, and design F11 shows a list of files written before the build was short |
| A *Verified by* cell names the suite's test files the phase will change | the list is a sentence about the code written before the code | rejected, by design F11 |
| The two templates keep their section lists, and the placeholders of design *Scope* item 11 change | a framer reads *Technical context* as a place for an account of the code | chosen. The premise that keeps them, checked: each heading has a reader outside the templates (design F12), and frames already committed carry them |
| The templates take the rows of the guide's first column as their headings | each script, eval scaffold and case of design F12 reads a heading that frames written before the change carry and frames written after it do not | rejected |
| *Technical context* is removed, and the files the work builds on go to *Grounding* | the section dated to the framer's commit that `skills/implement/orchestration.md` and the inspector read is gone from the plan | rejected |
| The run on the real path is written into the framer's paragraph on a *Verified by* cell, and into the crafter's two steps that hold its labels | a crafter reads the cell's suite commands and passes over the run named beside them | chosen, by the issue's section of design F13: the cell is where a phase's done is stated, and the crafter's step already runs what the cell names |
| A rule of its own in each definition for the run on the real path | each definition holds two paragraphs on one cell, and the older one says the suite's command is what holds a phase | rejected, by the issue's *Rewritten in place, not added to* |
| A promise no party of the build can run is named in the cell with who takes it, and labelled `unverified` | the run is left to a party that does not take it | chosen: the label names its answerer (contract rule 4), and a build that waits for a run it cannot take does not close |
| Every promise is run on the real path inside the build, with no exception | a promise whose real path spawns an agent stops the build, since no agent spawns one (contract rule 6) | rejected |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 8 | each case of *Scope* item 8 red with the sentence it holds deleted, and green with it; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names, which hold the test files of design F4; `bin/test tests/skills/test_chain_check.py -q`, which reads the design template; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P1* below prints nothing | `fa8ab190e` |
| 2 | design *Scope* items 9 to 16. It waits for phase 1, which is built | the case design *Scope* item 13 adds, red with the guide moved out of *Job* and green with it there; each case that moves with a paragraph, red with the sentence it holds deleted; `bin/test tests/<file> -q` on each test module the phase changes and `bin/test tests/text tests/behaviour -q`, the forms `CONTRIBUTING.md` *What a contribution is asked for* names for the suite; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changes. The phase promises no absence over the tree, so it has no search and no keep file. The runs on the real path: a *Done when* item of the issue that says what a file states is run by the suite's cases above, which read the tree's own files and no copy. A *Done when* item that says what a framer or a crafter then does is run only by an agent spawned from the built definitions, which no party of the build can take (contract rule 6); `frame/questions.md` rows 1 and 2 hold those runs, the orchestrator takes them, and the builder labels their claims `unverified` | `e43ec03e0` |

Both phases' sets fall in the suite `bin/test` runs over `tests/`. No phase names a command of the eval harness under `evals/`: `frame/questions.md` holds its row.

*Command P1*, run from the repository's top level. Its patterns are the two placeholders design `## Removes` names, over the whole tree, and it keeps no line.

```
git grep -n -F -e "by the code's coordinates" -e 'by file:line' -- . ':!agentory/threads/1796021870-a-frame-states-the-plan'
```

## Overlap with the release

The spawn names two other work items of the release, #1672 and #1682. #1672's build was read at `488c28b29` and #1682's frame at `39de55216`, both on 2026-11-30. Both meet this work in a file, and neither in a section. For the fold, the files design *Scope* items 9 to 13 change were read against #1672's branch at `327ab199f` and #1682's at `e9c628a1b` on 2026-11-30, and phase 2 adds no meeting to the rows below. For the second fold, `agents/crafter.md` was read against #1672's branch at `705c73011` and #1682's at `11626a4c9` the same day, and neither changes it.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1672 | `skills/implement/orchestration.md`: #1672 changes *What the answer writes*, and this work changes *The frame is read against the issue at the spawn* | #1672 | the owner's order of 2026-11-30, in the issue body. The two sections share no sentence |
| #1682 | `skills/implement/orchestration.md`: #1682 changes *What the answer writes* and *Under agentic*; and `tests/behaviour/test_waiver_decided_at_start.py`, where #1682 changes cases and phase 1 added the case that holds the orchestrator's citation of the guide, beside the case of the frame's reading | #1682 | the owner's order of 2026-11-30. This work is the smaller diff of text, and built last it writes its sentences over the file as both leave it |

Neither item's frame is rewritten to the guide (design *Scope*, Out).

## Operational impact

None for a deployer: no migration, variable, dependency or compatibility break. This pull request carries no version move.

A framer spawned from the installed plugin reads the installed release's definition, so the guide binds framers only from the release that carries this work. This work item's own frame and build run under the definition before it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-30 | Which model the framer of this work item runs on: Fable, not the session's model. | The owner said on 2026-11-30 that #1702 matters enough for Fable, since it rewrites the guide every later framer reads; a framer spawned on the session's model had begun and was stopped before it committed, and its uncommitted frame file was removed. | `docs/running/the-agent-set.md` *What a spawn costs* |
| 2026-11-30 | Which scope this work item takes: a refactor of `agents/framer.md` and the frame templates as a whole, not the guide added as a rule. The guide is how each step of the framer's definition is written, each paragraph that leads a framer to code-level detail is rewritten to the guide or removed, and phase 1's rule is folded into that structure rather than standing beside it. The structure is derived from the framer's job and the guide, not from the definition's present section order or from phase 1's rule; phase 1's commits (`cc4e15caa^..6d984086a`) may be reverted in whole where that is cleaner, and the templates' section lists are open to the same judgment. | The owner said on 2026-11-30, reading phase 1's scope, that the rules must not only grow and that #1702 was expected to refactor the framer's structure so it writes what the guide asks; then that the definition's base structure is what sets the scope and the writing wrong, so a paragraph added to it leaves contradicting sentences. The owner folded *Rewritten in place, not added to* and a *Done when* item into #1702's body the same day. | `skills/core/SKILL.md` *The rule a mechanism is kept against*; #1702's body *Rewritten in place, not added to* |
| 2026-11-30 | Which run holds a promise of the issue: one run on the real path with no stand-in, named in the *Verified by* cell of the phase that delivers that *Done when*, and the only ground on which `agents/crafter.md` labels a claim of that promise `executed`. The scope gains `agents/crafter.md`, whose steps that run the phase's set and hand back are rewritten in place (design F14), and the real-path run is written into the *Verified by* paragraph the refactor already rewrites, not beside it. | The owner added the section *A promise is run on the real path in the phase that delivers it* and a *Done when* item to #1702's body on 2026-11-30, from MichaelYcJo/owlery#474, where stand-in cases held the mechanism and the first run of two real launchers on the real port was the inspector's. | #1702's body *A promise is run on the real path in the phase that delivers it*; `skills/core/SKILL.md` *The rule a mechanism is kept against* |
| 2026-11-30 | Which bounds the framer's two additions to the real-path run take: where the issue lists no *Done when*, a promise is a row of the frame's *User scenarios & acceptance*; and a run no party of the build can take is excused only by its spawning an agent or needing a platform the build's machine lacks, written by the framer in the cell, and taken by the orchestrator before the inspector spawns. *Scope* item 14 is folded to this. | The framer's second fold added both bounds, which the owner's section did not state. In MichaelYcJo/owlery#474 the first real run was the inspector's; an exception any party may write, or one the inspector answers, would let that recur. A promise read from the issue's prose where *Done when* is absent would state the promises a second time beside the scenarios. | #1702's body *A promise is run on the real path in the phase that delivers it*; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| 2026-11-30 | Which prefix the pull request's title takes: `feat:`. | Beside correcting what the framer writes, the work adds a run a promise is held by, which the orchestrator takes before the inspector spawns; no run took it before. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-11-30 | Which party takes this work item's runs on the real path, and where the orchestrator is told to: the orchestrator, after phase 2 and before the inspector, as *Scope* item 14 states; *Scope* item 16 adds the step to `skills/implement/orchestration.md`, built with the phase's continuation, and `frame/questions.md` row 2 is folded to it. | Phase 2's hand-back named row 2 as reading the run at the first frame under the release, against item 14, and found no procedure text telling the orchestrator to take the run. A rule the orchestrator follows that stands in no orchestrator text is a sentence nobody acts on. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*; #1702's body *A promise is run on the real path in the phase that delivers it* |
| 2026-11-30 | Which reading the scope gains: the framer's reading and `## Grounding` are narrowed to what the plan stands on. A source is read for a question the plan turns on, and a clause or a fact is written into `## Grounding` only where a *Scope* edge, a decision or a phase's order stands on it; the reading's steps and the design template's *Grounding* placeholder are rewritten to that in place. | The owner decided on 2026-11-30, reading the measurement of a frame written under the built definition for #1704 (issue #1702's comment of that date): its code detail was gone, but its *Grounding* held a ten-row policy table and nine findings for a change to a few paragraphs, as long as Owlery #474's. | #1702's body *Rewritten in place, not added to*; `skills/core/SKILL.md` *The rule a mechanism is kept against* |
