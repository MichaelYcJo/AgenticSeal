# Implementation Plan: 1796915825-the-frame-is-rewritten-after-each-round

## Technical context

The tree as read at `e9936fcda`.

The work builds on these files, each for the assumption the named row of `frame/design.md` *Grounding* shows:

- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* and `skills/implement/fold-and-reframe.md`, which hold the rule the work changes (G2).
- `agents/crafter.md`, `agents/proofer.md` and `agents/inspector.md`, whose reading steps hold no rule for a row that corrects the frame (G3).
- `templates/records/sdd-plan.md` *Judgments of the run* and the orchestrator's row for each decision, which the correction row is a form of (G4).
- `skills/implement/SKILL.md` *Document layout*, which already says how a frame sentence is read against HEAD, and where the reading rule goes.
- The scripts that read a frame, which name the parts a decision still rewrites in place (G1).
- The other places that state or cite the fold (G5).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The orchestrator's correction row carries each decision, the orchestrator rewrites in place only the parts of the frame a script or a human output reads, and the three readers read the row as the frame's statement (design *Scope* items 1 and 3 to 6) | A builder that misses a row builds the corrected sentence, and the round that reads the row finds it: one finding and one fix pass, which on owlery#1130 took the minutes of several folds. A decision the orchestrator states loosely stands with no second judgment, where the fold's framer changed four of six (design *The reading of Asked 1*) | chosen: the issue asks for it, the producer of the cost is the rule itself (design G2), and it removes the framer spawn of 3.0 to 5.6 minutes for each decision the orchestrator can state. The row's fixed opening, the reading order and the prompt's coordinates answer the missed row; the proofer's reading of the row catches a build to the old sentence; `frame/questions.md` Q1 gives the second judgment's worth to #1940 |
| Keep the fold as it stands: a fresh framer rewrites every sentence that states each decision | The cost measured: 6% to 7% of a run's wall-clock time on the three Owlery runs, and a `withheld` verdict on owlery#1133 where one `chosen` row had not been folded | rejected: seven of the eighteen folds read changed no part a script reads, and no reader needed the rewritten sentences where a row held the decision |
| Keep a framer for every decision, and have it rewrite only the parts a script reads | The spawn stays: a fresh framer that read the frame and rewrote one sentence took 1.2 minutes and 0.14M, and each measured fold spent most of its calls reading. It keeps the second judgment on every decision | rejected: it saves the rewrite and keeps most of the cost the issue names. The framer's answer is kept where a decision leaves a design choice open (design H5) |
| The orchestrator's row carries every decision, and no framer is spawned after the frame is committed | Between the phases of owlery#1044 the orchestrator sent the framer a choice between two designs that it did not settle itself, and the answer said what phase 2's module imports. With no framer the orchestrator decides the design that the next phase builds | rejected: `skills/core/SKILL.md` has the framer judge what the work should be, and the condition of #1938's comment *Two conditions on the proposals* is this case |
| One fold at the end of the run, after the last round | A fix pass and the next phase build before the fold, so they need the row anyway. The rewrite of `## Rule changes` then follows the last round, and only the inspector reads the text the settle writes into `docs/` | rejected: the row already carries the decision to each reader, and a part a script reads is rewritten with the decision, so the round that reads the fix reads it |
| The parts rewritten in place are those a script or a human output reads, by that test (design H3) | A part the list misses holds an old statement that a script copies into the pull request body or the settle writes into `docs/` | chosen: the issue gives the test and lists four sections. The test also names the rows of `frame/questions.md`, which `lib/questions.py` reads for `agentic path` and the body, and a keep file, which `agentic range` reads (design G1), so the list is built from the readers and not from the four names |
| Only the four sections the issue lists are rewritten in place | A decision that changes a question's default leaves `agentic pr-body` quoting the old default to the owner | rejected: the issue's own test names the row |
| A correction row is the frame's statement over every frame sentence that disagrees with it, whether or not it names the sentence (design H2) | A row worded loosely overrides a sentence it did not mean to. The row's cell states what holds whole, and the round reads each row against the target | chosen: a fact often stands in *Scope*, an acceptance row and a handover at once. A row that corrected only the sentences it names would send the orchestrator to search for each, which is the cost the work removes, or leave a reader an old sentence to build or withhold on |
| A correction row corrects only the sentences it names | The orchestrator names two of three statements of a fact, and the crafter builds the third | rejected: it keeps the search and the failure of the fold |
| The correction is a row of *Judgments of the run* with a fixed opening (design H1) | A row written without the opening corrects nothing, and the readers hold the old sentence. A round names such a row as a finding (design row A10) | chosen: the orchestrator already writes this row for each decision, the settle and a resumed session already read the table, and one row there already has a fixed opening that a script reads (design G4) |
| A section of `frame/plan.md` of its own for corrections | The decision is written twice, as the judgment's row and as the correction, or the settle's reading of the judgments loses the decisions | rejected: two places for one fact |
| A mark at each corrected sentence that points to the row | Each sentence has to be found first, which is the fold's search | rejected |
| The reading rule stands in `skills/implement/SKILL.md` *Document layout*, and the three definitions cite it by its lead (design H2) | A proofer or an inspector opens one more section. Both already cite that section for how a dated frame section reads against HEAD | chosen: the section answers for how a frame statement is read against HEAD, which is the rule's subject, so the rule is no new subject there. Three statements of it in the three definitions would be read on every spawn and could drift apart, which is the failure owlery#1133 showed between the proofer and the inspector |
| A supporting file of its own for the reading rule | Three parties open one more file on every spawn for one paragraph | rejected |
| The prompt that spawns or resumes a builder names the correction rows as coordinates (design *Scope* item 1) | An orchestrator that omits a row from the prompt leaves the builder the reading order alone, which still holds | chosen: contract rule 5 has a builder open each coordinate its prompt names, so the row is opened by an existing rule at no new record |
| The builder's hand-back lists each correction row it built to | One more line in every hand-back and phase record, which #1938 shrinks | rejected: the round reads the build against the rows whatever the builder lists |
| One phase holds the rule, the three readings and the cases | A reviewer reads one larger diff | chosen: the issue's *Risks* ask that the crafter's reading change in the commit that changes the fold. Between two phases the tree would hold a fold rule with no reader for its rows, or readers of a row nothing writes |
| Each further place outside `docs/` that states, cites or routes the fold of a decision, beyond those design *Scope* item 7 and G5 name | | left to the build: the round reads each further place the build changed or left, with its reason, in `trail/phases/phase-1.md` under `## What this phase found` |
| Each further case whose facts pin a sentence the work rewrites, beyond the rows of design `## Removes` | | left to the build: the round and the inspector read each such case, with the behaviour it held and the case that holds it after, in `trail/phases/phase-1.md` under `## What this phase found`, where `docs/running/the-agent-set.md` *What each party writes, and when* has a removal the frame left unnamed written |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A decision made after the frame is committed stands as a row of the plan that the crafter, the proofer and the inspector read as what the frame states, a framer answers only an open design choice, and only the parts of the frame a script reads are rewritten in place. Design *Scope* items 1 to 8; H1 to H6. `changelog.md`. | `bin/test tests/<file> -q` on each test module the phase touched, and `bin/test tests/text tests/behaviour -q`. The first *Done when* item of #1939, the reading posted on the issue, is design row A12: the orchestrator posts design *The reading of Asked 1*, since no agent posts. The second item, the blind re-run, is design row A13, which a later act first applies: before the merge the rule is held by the cases of design rows A1 to A11, each reading its file in the tree; the later act is the benchmark of #1940, which runs once the release's work items have merged; and the party is the session that runs #1940. | |

## Overlap with the release

Read on 2026-12-11. The work items of #1938 and #1925 each held a routed branch and no committed frame, and the frame of #1926 stood on its own branch (design G9 and G10), so each row states what this work changes that the other reads.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1925, the inspector | `agents/inspector.md` *Order of work* steps 2 and 4, where this work adds the sentences of design H4 and changes no other. `agents/proofer.md`, the sentence of the rule opening **A round reads the records a later step acts on** on the inspector's withholding, and `skills/code-review/orchestration.md`, the rule opening **A nit obtains no fix pass, no round and no spawn**, whose last sentences weigh a fold against the inspector's withholding. #1925 *Asked* 5 stands on H1, H2 and H4: after this work a frame sentence a correction row corrects is no difference, so *Asked* 5 decides only the differences no row covers | #1939 | H4 is the reading #1925 aligns the rest of step 4 with, and this work's change to that step is a few sentences inside a step #1925 rewrites. Merged first, it is integrated inside the rounds #1925 spends anyway |
| #1938, the records | `agents/crafter.md` *Order of work* step 2, `agents/proofer.md` step 6 and `agents/inspector.md` step 2, which #1938 *Asked* 4 cuts to the sections each party acts on: the correction rows of *Judgments of the run* are among what each acts on, by H2. `skills/implement/fix-pass.md` and `skills/code-review/gate-to-pull-request.md`, which #1938 *Asked* 2 changes and this work touches where they cite a lead of H6. What a record holds stands on H3, the parts of a frame still rewritten in place, and on the two `left to the build` rows above, which have a phase record hold what the build found | #1939 | The issue's order, and #1938 decides which sections a party opens only once this work has said which of them hold the frame's statement |
| #1926, the crafter, in the release after this one | `skills/implement/SKILL.md`: #1926 moves the paragraph opening **Before the builder closes a phase or a fix pass** to `skills/implement/fix-pass.md`, and this work changes that paragraph's sentences on a fold. `agents/crafter.md` *Order of work* steps 2 and 10. #1926's frame has the crafter read `frame/plan.md` as it does today and leaves the correction to this work, so it is read again against H1, H2 and H5 | #1939 | The owner's order of 2026-12-11 (#1922), and #1926's frame names this work as the one that changes the reading |

This plan states no order between #1925 and #1938.

## Operational impact

- **No migration.** A work item framed before this work holds no correction row, and its frame is read as before (design row A9). A run in flight when the plugin is upgraded keeps the folds it already committed, which state their decisions in place.
- **No new dependency, environment variable or script.** The change is text that agents read, a template and the cases that read them.
- **Failure direction.** The readers now take a correction row over a frame sentence. Wrong in the direction of the row, a loosely worded row overrides a sentence it did not mean to, which the round reads against the target. Wrong in the direction of the sentence, a builder builds what a decision replaced, which the round finds against the row. No gate blocks more or allows more: no script reads the row's opening.
- **Prompt budget.** The change puts no question in front of a person.
- **Platforms.** The change holds no process inspection and no shell form.
- **What it removes.** Design `## Removes`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-11 | What did the reading of the frame against the issue propose? 0 proposals to the framer | The frame meets the issue's *Asked* 1 to 3; its reading of *Asked* 1 is posted on #1939 (issuecomment-7591319525) | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-11 | In which order do the release's three items merge? #1939, then #1925, then #1938 | This plan states no order between #1925 and #1938. #1938's frame (`f74974218`) leaves `inspection.md`, `agents/inspector.md` and `skills/code-review/gate-to-pull-request.md` to #1925, so the two overlap little; #1925 cuts the path after a withheld verdict, the larger share of the tail in the ledger on #1922 (issuecomment-7591630473) | `skills/implement/merge-order.md` |
| 2026-12-11 | Who builds? The session, as routed; no raise to `crafter` | One phase of rule text and cases; a crafter spawn adds its floor and its rules' extra cost (#1926's frame) | `skills/implement/orchestration.md` *Under agentic* |
