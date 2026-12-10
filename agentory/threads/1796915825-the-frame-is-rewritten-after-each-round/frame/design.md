# Design: 1796915825-the-frame-is-rewritten-after-each-round

## Grounding

The tree as read at `e9936fcda`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Each agent judges its own target, independently of the others** | The framer still answers a decision that leaves a design choice open (*Scope* item 2, H5). The orchestrator's row carries a decision whose answer the finding, the hand-back or the owner's words already give |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | The invariants stand as they are. A correction row and a section rewritten in place are committed before the round or the inspector that reads them, so the row *No fix that no round reads* holds each as it holds a fold today (*Scope* item 1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The correction row's opening is a line of the plugin's forms in one spelling (H1), and `## Removes` names what the rule takes out with its catch record |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the code: the skills, the agent definitions and a template. It edits those in its pull request, and states each rule of `docs/` it changes as an operation of `## Rule changes` |
| `skills/implement/orchestration.md` *Under agentic*, the bullet **Planning** | Its test of an open design choice is the test that sends a decision to a framer (H5), cited and not restated |
| `skills/settle/rule-changes.md` *Rule changes* | Each `file:` below is a row of `docs/README.md`. No document `## Rule changes` names has a `.ko.md` edition (`executed`, `find docs -name '*.ko.md'`, which lists `docs/layout/one-root-by-lifetime.ko.md` and two files under `docs/experiments/`) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work adds a rule and a line form, so `## Removes` names the mechanism that goes and what it caught against what it cost. The suites of a contribution are `bin/test tests/<file> -q` and `bin/test tests/text tests/behaviour -q` (*What a contribution is asked for*) |

Each row below is labelled `executed` where a command gave it and `read` where a file did.

| # | Fact | How it was shown |
|---|---|---|
| G1 | The scripts read these parts of a frame: `## Rule changes` (`skills/settle/scripts/rule_changes.py`), `## Removes`, `## Phases` and `## Operational impact` (`skills/code-review/scripts/pr_body.py`), `## Phases` (`skills/code-review/scripts/run_path.py`), `## Judgments of the run` (`lib/body_quotes.py`, `run_path.py`, `skills/settle/scripts/settle.py`), the rows of `frame/questions.md` (`lib/questions.py`), a keep file (`skills/implement/scripts/range_read.py`) and the pact anchor table of `frame/design.md`, which `skills/verify/scripts/pact_check.py` finds by its header and not by a heading (`docs/layout/the-pact.md` *The pact anchor*). No script names *Scope*, *User scenarios & acceptance*, *Data & interfaces*, *Grounding*, *Technical context*, *Alternatives considered* or *Overlap with the release* | `executed`: `git grep -n -E 'Alternatives considered\|Data & interfaces\|User scenarios\|Overlap with the release\|## Scope\|Grounding\|Technical context' -- 'lib/*.py' 'skills/*/scripts/*.py' 'bin/*'`, which printed no line, and `git grep -n -E '"## (Rule changes\|Removes\|Phases\|Operational impact)\|= "Rule changes' -- '*.py' ':!tests' ':!evals'`, which printed the readers named here; `read`: the docstrings of `lib/questions.py` and `range_read.py`. The two searches look for headings, so they could not print a reader of a table's header. `executed` at `f2d5fd397`, for round 1's finding 1: `git grep -n -E 'design\.md\|plan\.md\|questions\.md' -- 'lib/*.py' 'skills/*/scripts/*.py' 'bin/*' 'hooks/*'`, which lists each script that names a frame file and prints `pact_check.py` and `lib/tables.py` for the anchor table, and `git grep -n 'Pact \| Clause \| Hash' e9936fcda -- skills/verify/scripts/pact_check.py`, which shows the reader stood at the commit this section reads |
| G2 | What produces the symptom stands in the repository: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* sends every decision made after the frame is committed to a framer, and `skills/implement/fold-and-reframe.md` has that framer search the work item's directory and rewrite in place every sentence that states the fact. The issue asks to change this producer, so the frame changes it as asked | `read`: both files |
| G3 | The three readers read the frame whole and hold no rule for a row that corrects it: `agents/crafter.md` *Order of work* step 2, `agents/proofer.md` *Order of work* step 6 and its rule opening **A round reads the records a later step acts on**, and `agents/inspector.md` *Order of work* steps 2 and 4. Step 4 withholds where a frame sentence that says what the work does is one HEAD contradicts, and the proofer's rule writes the same difference as a nit | `read`: the three files |
| G4 | The orchestrator already writes one row of `frame/plan.md` *Judgments of the run* for each decision, before it sends the decision, and commits it with the fold. The row's `Judgment` cell names a question and then its answer, and one row has a fixed opening that a script reads, "Which prefix the pull request's title takes:" | `read`: `skills/implement/orchestration.md`, the paragraph opening **The orchestrator writes its row before it sends a decision**, and `templates/records/sdd-plan.md` *Judgments of the run* |
| G5 | The places outside the two rule files that state or cite the fold of a decision: `agents/framer.md`, `agents/inspector.md`, `agents/proofer.md`, `skills/implement/SKILL.md`, `skills/implement/fix-pass.md`, `skills/code-review/orchestration.md`, `skills/code-review/SKILL.md`, `skills/code-review/gate-to-pull-request.md`, `templates/records/sdd-plan.md`, `README.md`, `README.ko.md`, `docs/running/the-agent-set.md`, `docs/running/the-run.md`, `docs/forms/the-round-record.md`, and the test files `## Removes` names. The search is a sample (contract rule 12): the word `fold` also names the body's fold and the settle's, and a sentence may state the rule in other words | `executed`: `git grep -n -i -E "decision's fold\|folded, in place\|fold-and-reframe\|A name is not folded\|One fold reaches\|fresh framer\|framer's fold\|to the framer as a decision\|waits for the fold\|decision made after the frame\|read against itself\|before the next crafter" -- . ':!agentory/threads' ':!docs/experiments'` |
| G6 | `docs/layout/the-record-layout.md` and `docs/checks/` name `fold-and-reframe.md` only as a file a framer opens, and state nothing of what a fold rewrites, so they hold as they stand | `read`: the lines G5's search printed in them |
| G7 | The eval cases under `evals/behaviour/` hold no case of a fold, of a correction of the frame or of the inspector's reading of the frame against itself: the lines that name *Judgments of the run* there are the scaffolds' plan fixtures | `executed`: `git grep -l -i -E "Judgments of the run\|read against itself\|fold" -- evals/behaviour` |
| G8 | `agentic fold` held the documents under `docs/` to the `Document token ceiling` of `agentory/config.json` with none past it. The work's operations shorten two paragraphs of `docs/running/the-agent-set.md` and change sentences of the other documents `## Rule changes` names | `executed`: `bin/agentic fold` |
| G9 | On 2026-12-11 the frame of #1926 stood committed on its own branch and on no release ref (`executed`: `git for-each-ref --format='%(refname)' --contains` on that commit). Its *Scope* leaves the reading of a *Judgments of the run* row as a correction to #1939, has the crafter read `frame/plan.md` as it does today, and moves two paragraphs out of `skills/implement/SKILL.md` | `read`: that frame's `frame/design.md` *Scope* |
| G10 | On 2026-12-11 the work items of #1938 and #1925 each held a routed branch and no committed frame | `executed`: `git log --oneline -3` in each worktree |

### The reading of Asked 1

Measured on 2026-12-11 from the transcripts of the 0.56.0 runs and the fold commits git keeps. The probes stand under the framer's scratch directory and wrote nothing in the tree.

**What one fold costs.** A fold is one framer spawn. The figures are each framer transcript's first entry to its last, with `timeline.py`'s weights (`executed`: `test_tmp_fold_spawns.py` and `test_tmp_framer_segments.py`, which read each `subagents/*.jsonl` whose `meta.json` names `agentic:framer`).

| Run (0.56.0, fresh framer for each fold) | Fold | Minutes | Calls | Weight | Frame sections it changed |
|---|---|---|---|---|---|
| owlery#1130, 64 minutes | round 1's two findings | 3.9 | 18 | 0.39M | `Rule changes`, *Scope*, acceptance, *Data & interfaces*, a `chosen` row; added a *Grounding* row and `rejected` rows; `questions.md` |
| owlery#1133, 163 minutes | round 1's finding | 4.1 | 20 | 0.40M | `Rule changes`, *Scope*, acceptance, a `chosen` row; added a *Grounding* row and a `rejected` row; `questions.md` |
| owlery#1133 | the `chosen` row the inspector withheld on | 1.2 | 11 | 0.14M | one sentence of one `chosen` row |
| owlery#1133 | the form's sentence, the defect the inspector found | 5.6 | 32 | 0.55M | `Rule changes`, *Scope*, acceptance, *Data & interfaces*, a `chosen` row; added *Grounding*, *Technical context* and `rejected` rows; `questions.md` |
| owlery#1044 part 1, stopped at 116 minutes | between phase 1 and phase 2 | 4.1 | 25 | 0.46M | a `chosen` row, a `rejected` row; added a *Grounding* row and a `rejected` row |
| owlery#1044 part 1 | round 1's finding | 3.0 | 21 | 0.45M | `Removes`, a *Phases* row, *Grounding*, a `chosen` row, a `left to the build` row; added a `rejected` row |
| #1916 | round 1's count | 3.4 | 26 | 0.44M | *Grounding*, a `chosen` row, `questions.md` |
| #1927 | round 1's finding | 3.4 | 19 | 0.36M | `Rule changes`, `Removes`, *Operational impact*, acceptance, *Data & interfaces*, a `chosen` row, a `rejected` row, `questions.md` |

- A fold of a decision took 3.0 to 5.6 minutes and 0.36M to 0.55M. The fold of one sentence took 1.2 minutes and 0.14M, which is the floor of a fresh framer spawn that reads the frame.
- The orchestrator spent 0.6 to 1.6 minutes before each fold on its row and its prompt (`executed`: the same probe, the time from the previous agent's result to the fold's spawn, for the folds that followed an agent directly).
- The folds held 3.9 of owlery#1130's 64 minutes, 10.9 of owlery#1133's 163, and 7.1 of owlery#1044's 116. Of the 14-minute span the issue names on owlery#1130, the fold was 3.9 minutes and its row 0.6; the fix pass and the closes were the rest (`executed`: `git log` of the run's clone beside the transcript).
- The runs of #1918, #1924 and #1929 resumed their framer for each fold. Those folds took 0.4 to 2.4 minutes each at 224k to 342k of context, which `skills/implement/orchestration.md`, the paragraph opening **A fold is a fresh framer's**, has since replaced.

**Which sections the folds changed.** Each commit after a frame's first that changed a frame file was read hunk by hunk, each changed line placed under the `## ` heading it stands in (`executed`: `test_tmp_fold_sections.py`, over the branches of the work items 0.55.0 and 0.56.0 released, #1916, #1918, #1923, #1924, #1927 and #1929, and over the three Owlery clones). Commits that changed a Status cell or a *Judgments of the run* row alone are the orchestrator's records and are no fold. #1923 held no fold.

| Folds after a build | Changed a section a script reads (`Rule changes`, `Removes`, a *Phases* row, *Operational impact*) | Changed no such section |
|---|---|---|
| This repository, the six released work items: 12 | 7 | 5 |
| The three Owlery runs: 6 | 4 | 2 |

- Of the 18 folds, 16 rewrote or added sentences in sections no script reads: *Scope*, acceptance, *Data & interfaces*, *Grounding*, *Technical context*, the rows of *Alternatives considered*, *Overlap with the release* and the head of `questions.md`. Two changed a script-read section alone.
- The seven that changed no script-read section are the folds the change removes whole: among them the count of #1916, the `chosen` row of owlery#1133 and the fold between the phases of owlery#1044.
- In the other eleven, the script-read sections held 1 to 9 of each fold's changed lines.

**What the change can save.** Where the orchestrator's row carries the decision and no framer is spawned, the saving is the spawn: 3.0 to 5.6 minutes a fold, less the minute the orchestrator spends on a script-read section. On the three runs that is at most 4 of 64 minutes, 11 of 163 and 7 of 116, which is 6% to 7% of a run. The 14-minute span is mostly the fix pass and the closes, which #1938 takes up.

**What the fold gave, which the change gives up.** In four of the six Owlery folds the framer answered `agree with a change` and did not write the decision as it was sent: it set the tie that round 1 of owlery#1130 left open, corrected a wording of round 1 on owlery#1133 that named a generated name, and added an input to round 1's proposal on owlery#1044. It ran a probe in three of the six (`read`: each fold's hand-back, printed by `test_tmp_one_handback.py`). The fourth, the fold between the phases of owlery#1044, was sent as a choice between two designs, and the framer decided it with a probe. No measurement here shows whether those changes made the merged code better. *Scope* item 2 keeps a framer for a decision sent as an open choice, and `frame/questions.md` Q1 gives the rest to #1940.

**The fold of owlery#1133 after the withheld verdict.** The 1.2-minute fold of one `chosen` row ran while a test ran in the background, so it added no minute to the 62 between the withheld verdict and the cleared one. What that sentence cost was the withheld reason itself: the second inspection took 8.6 minutes (`executed`: the same probe). A correction row that the inspector reads as the frame's statement removes both.

## Scope

In:

1. **A decision made after the frame is committed stands as a correction row.** In `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the orchestrator writes each decision as a correction row (H1) and commits it before the spawn or the resume that reads it. In the same commit it rewrites in place each statement of the decision's fact in a section a script or a human output reads (H3), and no other sentence of the frame. The search that section asks before a commit that changes a statement stays, and binds that rewrite; a commit that adds a correction row alone takes none, as that section already says of a commit that adds a row. A statement a builder's hand-back names in a frame file takes the same two writes in place of today's removal or narrowing. A name of the code that HEAD contradicts takes no row, as it takes no fold today, and the paragraph that says so keeps its lead. The prompt that spawns or resumes a builder names, as coordinates, the correction rows committed since the frame's commit. Acceptance rows A1, A2, A7 to A11.
2. **A framer answers a decision only where it leaves a design choice open, or a fix needs a unit the frame does not name.** The same section sends a decision to a fresh framer by the test H5 states, and sends no other. `skills/implement/fold-and-reframe.md` states what that framer writes: its answer as rows it adds, a `chosen` row beside the `rejected` rows and a handover where the answer leaves one, and each H3 section its answer changes. It searches for and rewrites no other statement, and its hand-back names the frame statements its answer corrects, which the orchestrator's correction row then names. The fold sent for a unit a fix needs, and the route of a `regression:`, stand as they are. The version move and a prevention home are the orchestrator's decisions, written by item 1. Acceptance rows A3 and A4.
3. **A correction row is what the frame states, in one rule the readers cite.** `skills/implement/SKILL.md` *Document layout* holds the rule (H2). The sentences of that section and of the paragraph opening **Before the builder closes a phase or a fix pass** that speak of a fold follow items 1 and 2. Acceptance rows A5 to A9.
4. **The crafter builds to a correction row.** `agents/crafter.md` *Order of work* step 2 reads the correction rows of `frame/plan.md` before the frame's other sections and cites H2, and step 3 judges the frame as the rows correct it. Acceptance row A5.
5. **A round holds the build to a correction row.** `agents/proofer.md` *Order of work* step 6 and the rule opening **A round reads the records a later step acts on** cite H2: a sentence a correction row corrects gives no finding and no nit, a build that follows the corrected sentence against the row is a finding, and a row of *Judgments of the run* that corrects the frame without H1's opening is a finding of the kind `acted-on record` located in that row. The sentence on the inspector's withholding says that the orchestrator corrects a nit by a correction row. Acceptance rows A6 and A10.
6. **The inspector withholds on no sentence a correction row corrects.** `agents/inspector.md` *Order of work* steps 2 and 4 change as H4 states. Acceptance row A7.
7. **Each other place that states or routes the fold follows items 1 and 2.** `skills/code-review/orchestration.md`: the bullets of the rule opening **A round's findings go where their `kind:` line sends them**, the rule opening **A nit obtains no fix pass, no round and no spawn**, and the sentences on a statement a fix pass's hand-back names. `skills/implement/SKILL.md` *The frame is judged before it is built to*. `skills/implement/fix-pass.md`, `skills/code-review/SKILL.md`, `skills/code-review/gate-to-pull-request.md` and `agents/framer.md`, where each cites a paragraph by a lead H6 changes or says that every decision reaches a framer. `templates/records/sdd-plan.md` *Judgments of the run*, which gains the correction row's opening beside the prefix row's. `README.md` and `README.ko.md`, the paragraph on the parties working in turn. The documents of `docs/` change by the operations of `## Rule changes`.
8. **The cases.** Each acceptance row names the case that holds it. The cases stand in the test files that hold the rules they replace, which `## Removes` names.

Out:

- **The exchange before the first build spawn.** `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* stays: no builder has read the frame at that moment, so no reader can build to an old sentence, and the framer that framed answers in one message.
- **A reframe on the review chain's route.** A `regression:` routed to the framer redraws part of the design, and the issue names the fold of a decision.
- **The fold sent for a unit a fix needs.** It adds a design the frame did not hold and rewrites no sentence, so the issue's cost is not in it, and no fold of this kind stood among those measured.
- **What a record holds and which sections each party opens.** They are #1938's, and stand on H1 to H3 (`frame/plan.md` *Overlap with the release*).
- **What else the inspector withholds on, the round a small fix owes and the inspection after a withheld verdict.** They are #1925's, and stand on H4.
- **A script that lists the correction rows.** H1's opening lets `grep -F` and a later script find them; #1938 *Asked* 4 decides whether one extracts them.
- **The eval cases.** G7.
- **`.claude-plugin/plugin.json`.** The version moves at the release.
- **The invariants of `skills/core/SKILL.md`.** No row of that table changes.

## User scenarios & acceptance *(mandatory)*

Each case below reads its file in the tree and no copy of it.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 A decision the orchestrator can state | Given a committed frame and a round finding, a hand-back or an owner's remark whose answer its words give. When the orchestrator takes the decision. Then it writes one correction row in H1's form, spawns no framer, and commits the row before the next spawn or resume | A case that reads `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* for H1's opening, H6's first lead and the commit before the spawn |
| A2 A decision that changes a section a script reads | Given A1's decision changes what a part H3 lists states. Then the same commit rewrites that statement in place, and rewrites no sentence outside those parts | The same case, for the sections H3 lists, and a case that reads `templates/records/sdd-plan.md` *Judgments of the run* for H1's opening |
| A3 A decision that leaves a design choice open | Given a decision H5's test sends. Then the orchestrator spawns a fresh framer, which adds its answer as rows, rewrites the H3 sections its answer changes and no other sentence, and names in its hand-back the statements its answer corrects. Where the framer agrees, the row the orchestrator wrote before the spawn becomes the correction row, as H1 states, and a decision the framer rejects leaves a row without H1's opening | A case that reads `skills/implement/fold-and-reframe.md` and H6's second lead in `skills/implement/orchestration.md`, and a case that reads the paragraph opening **The orchestrator writes its row before it sends a decision** of the same section for the row's life |
| A4 A fix that needs a unit the frame does not name | Then it waits for the framer as before this work | The cases of `tests/text/test_review_axes.py` that hold `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold*, unchanged |
| A5 A builder meets a correction row | Given a correction row and the frame sentence it corrects. When a crafter, or the orchestrator that builds, reads the work item. Then it builds what the row states, and its prompt named the row | Cases that read `agents/crafter.md` step 2 and H2's paragraph in `skills/implement/SKILL.md` *Document layout*, and A1's case for the prompt |
| A6 A round meets a correction row | Then the corrected sentence gives no finding and no nit, and a build to the corrected sentence is a finding | A case that reads `agents/proofer.md` for its citation of H2 |
| A7 The inspector meets a correction row | Then the corrected sentence gives no `withheld` reason, the row's statement is read against HEAD, and a row that disagrees with a section H3 lists is a `withheld` reason naming both | A case that reads `agents/inspector.md` step 4 for H4 |
| A8 Two rows correct one statement | Then the row lower in the table is what the frame states | A5's case on H2's paragraph |
| A9 A work item framed before this work, or a run that ends at a usage limit | Given a plan whose rows of *Judgments of the run* hold no row with H1's opening. Then no row corrects its frame, which is read as before. Given a session that resumes a run. Then the committed correction rows are what it reads the frame by, and nothing else carries a decision | A5's case on H2's paragraph |
| A10 A row that corrects the frame without the opening | Given a row of *Judgments of the run* that says a frame sentence no longer holds and does not open as H1 states. Then it is no correction row, each reader holds the frame's sentence, and a round names the row as a finding | A6's case |
| A11 A decision on an earlier phase that changes what a later phase builds | Given a plan of more than one phase and a decision after phase 1 that changes what phase 2 builds. Then the decision is a correction row, phase 2's row of *Phases* is rewritten in place where its cells change, the prompt that spawns phase 2 names the row, and a framer answers first only where H5's test sends the decision | A1's and A3's cases |
| A12 The reading of *Asked* 1 | *The reading of Asked 1* above is posted on #1939 | The orchestrator posts it, since no agent posts |
| A13 The blind re-run | A run of owlery#1130 and of a plan of more than one phase under the changed rules takes less wall-clock time, with no rise in what the reviewers find and no build to a corrected sentence | #1940's benchmark, a later act (`frame/plan.md` *Phases*) |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **A correction row** is a row of `frame/plan.md` *Judgments of the run* whose `Judgment` cell opens with the words `Which frame statement this corrects:`, spelt so. After the colon the cell names each frame statement the orchestrator saw that the row corrects, each as the backticked file, the heading in italics and the item, the row or the handover by its number or its opening words. It then states what holds in their place, whole, so that a reader builds from the cell and opens no old sentence; where a framer added a `chosen` row or a handover that states it, the cell cites that row in place of the statement. A row for a statement the frame did not hold, such as a gap a builder filled, names the section a frame states it in. The row the orchestrator writes before it sends a decision to a framer and the correction row are one row. Before the framer answers, that row states the decision as it was sent and does not open with H1's words. Once the framer agrees, with a change or without, the orchestrator opens the row's `Judgment` cell with H1's words and keeps the decision as it was sent in the `Grounds` cell. A row for a decision the framer rejects never takes H1's opening, since it corrects no statement. Outside that, the `Grounds` and `Judged against` cells are as in every row. No script reads the opening in this work | the crafter, the proofer, the inspector, a framer spawned later, a session that resumes the run, the settling session; #1938 and #1925 |
| H2 | **The reading rule** stands in `skills/implement/SKILL.md` *Document layout*, in the paragraph whose lead is **A correction row is what the frame states.** It says: a reader of the frame reads the correction rows first; where a correction row and a sentence of `frame/design.md` or `frame/plan.md` disagree, the row is the frame's statement, whether or not the row names that sentence; of two correction rows on one statement the lower is the statement; the corrected sentence is no statement of the frame, so nobody builds to it, finds on it or withholds on it; and a correction row is read against HEAD as a frame sentence that says what the work does is read | `agents/crafter.md`, `agents/proofer.md` and `agents/inspector.md`, which cite the paragraph by its lead and restate none of it; #1938, #1925 and #1926 |
| H3 | **The parts of a frame rewritten in place** are those a script or a human output reads: `## Rule changes` and `## Removes` of `frame/design.md`, and its pact anchor table, which `agentic pact` reads (`docs/layout/the-pact.md` *The pact anchor*); of `frame/plan.md`, a row of *Phases*, whose Status cell stays the builder's, and *Operational impact*; a row of `frame/questions.md`; and a keep file, whose lines stay the party's that `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* gives them to. Each holds the statement itself after a decision, so a script reads no correction row. A decision that changes one of them also has its correction row | the orchestrator, a framer spawned for a decision, `agentic pr-body`, `agentic path`, `agentic pact`, the settle; #1938 |
| H4 | **The inspector's reading.** In `agents/inspector.md` *Order of work* step 4, the frame read against itself is the frame as its correction rows correct it, by H2. A sentence a correction row corrects gives no `withheld` reason anywhere in the step. The row's statement is read against HEAD in its place, and a statement of it that HEAD contradicts is a `withheld` reason naming the row. A correction row that disagrees with a section H3 lists is a `withheld` reason naming both. Step 2 names the correction rows among what the inspector reads, before the frame. This work changes no other sentence of step 4 | the inspector; #1925, whose *Asked* 5 decides each difference no correction row covers |
| H5 | **What sends a decision to a framer.** The orchestrator sends a decision to a fresh framer where it leaves a design choice open, by the test `skills/implement/orchestration.md` *Under agentic* gives the `Planning` row: more than one answer meets the words of the finding, the hand-back or the owner, and the answers differ in a result a person or another program sees, in the cases that fail, or in what a phase not yet built builds. A fix that needs a unit the frame does not name goes to a framer as `skills/implement/fix-pass.md` states. Every other decision is the orchestrator's row alone | the orchestrator; #1938, #1926 |
| H6 | **The leads that change** in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, by which other files cite the paragraphs. **A decision made after the frame is committed is folded, in place, into `frame/design.md` or `plan.md` before the next crafter spawns or is resumed.** becomes **A decision made after the frame is committed stands as a correction row, and a part of the frame a script reads is rewritten in place.** **The framer writes a decision's fold, because the framer judges what the work should be.** becomes **A framer answers a decision only where it leaves a design choice open.** **One fold reaches every statement of the fact it changes.** becomes **A commit that changes a statement reaches every statement of the fact.** The leads **A name is not folded.** and **A fold is a fresh framer's, whether or not the session that framed still exists.** stay | each file *Scope* item 7 names, the cases, and the frames of #1938, #1925 and #1926 where they cite a paragraph by its lead |

## Rule changes

- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: A
    scope a spawn gives beyond the plan's row reaches the plan through the framer's fold,
    before that spawn (`skills/implement/orchestration.md` *Orchestrator: the order inside a
    ticket*), and is never a section of the record.
  to: A
    scope a spawn gives beyond the plan's row reaches the plan as a correction row of
    *Judgments of the run* and in the phase's row of *Phases*, before that spawn
    (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*), and is
    never a section of the record.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: to file a leftover, to fold a decision into the frame, would reach the next session only
  to: to file a leftover, to correct the frame after it is committed, would reach the next session only
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: **A fix that needs a unit the frame does not name waits for the framer's fold,
    which designs the unit before the fix pass builds it, and every other fold
    after a fix or a build, except the fold of a gap of the frame and the fold of
    a handover or a `chosen` row the build could not keep, only removes or narrows
    what HEAD contradicts, and no fold answers a statement the build contradicts
    only in a name, an argument or a coordinate of the code.** Such a difference
    stays in the phase record's line on the departure, or in a close block's
    `answer:` after a fix pass: the code and that line hold it, and no later
    reader acts on the frame's wording of it. A fold after a build answers a
    changed promise, a changed scope, or a coordinate a later step reads by its
    value. The framer judges what the work should be, so it designs the unit,
    and the crafter builds it to that design. For the same reason the framer's
    fold decides a gap of the frame that a builder filled, and rewrites a
    handover or a `chosen` row the build could not keep, since a later phase or
    another reader stands on each. What a unit is, the fix pass's stop and its
    reason are `skills/implement/fix-pass.md` *A fix that needs a unit the
    frame does not name waits for the fold*. The order and the narrowing are
    `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*.
    check: tests/text/test_the_rules_have_one_owner.py
  to: **A decision made after the frame is committed stands as a correction row of
    `frame/plan.md` *Judgments of the run*, which each reader of the frame reads as
    what the frame states, and only a part of the frame a script or a human output
    reads is rewritten in place.** Those parts are listed where the row's form is.
    A rewrite of every sentence that stated the fact took a framer spawn of three
    to six minutes after each round, and seven of the eighteen folds read for #1939
    changed no part a script reads. The orchestrator writes the row. The framer
    judges what the work should be, so a decision whose words admit more than one
    design reaches it, and so does a unit a fix needs that no frame sentence names;
    its answer stands as the rows it adds. No row answers a statement the build
    contradicts only in a name, an argument or a coordinate of the code: the
    phase record's line on the departure, or a close block's `answer:` after a
    fix pass, holds it. The row's form, what sends a decision to a framer and the
    order are `skills/implement/orchestration.md` *Orchestrator: the order inside
    a ticket*, how a row is read is `skills/implement/SKILL.md` *Document layout*,
    and what a unit is, the fix pass's stop and its reason are
    `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
    name waits for the fold*.
    check: tests/text/test_the_rules_have_one_owner.py
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: **A phase record states what its phase found at the commit that closed
    it, and a fold reads the orchestrator's rows against the frame it
    leaves.** A fix that makes a sentence of a phase record false of HEAD
    leaves the sentence, and the close block's `answer:` names it and what
    HEAD holds, so no record of a moment is half rewritten to the present;
    what a repair may still correct is `skills/implement/fix-pass.md` *The
    close blocks, last*'s. A framer's fold searches the work item's records
    for each name and word of the fact it changes before it reads the frame
    whole, and its hand-back names each statement the fold contradicts that
    the framer does not write, a *Judgments of the run* row among them
    (`skills/implement/fold-and-reframe.md`, #1718).
  to: **A phase record states what its phase found at the commit that closed
    it.** A fix that makes a sentence of a phase record false of HEAD
    leaves the sentence, and the close block's `answer:` names it and what
    HEAD holds, so no record of a moment is half rewritten to the present;
    what a repair may still correct is `skills/implement/fix-pass.md` *The
    close blocks, last*'s. A framer that answers a decision rewrites no
    sentence outside the parts of the frame a script reads, and its hand-back
    names the frame statements its answer corrects, which the orchestrator's
    correction row then names (`skills/implement/fold-and-reframe.md`, #1939).
- change
  file: docs/running/the-run.md
  section: The run
  from: the framer folds
    it into the frame, or it goes into the code, and it is never deferred to
    the pull request body.
  to: it stands as a correction row of `frame/plan.md` *Judgments of the run*,
    or it goes into the code, and it is never deferred to
    the pull request body.
- change
  file: docs/running/the-run.md
  section: The run
  from: and a decision folded into the frame after the frame was committed, are judgments and not sequences
  to: and a correction of the frame after the frame was committed, are judgments and not sequences
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: a `frame gap`
    to the framer's fold and an `acted-on record` to the keeper of that record
  to: a `frame gap`
    to the frame, which the orchestrator answers with a correction row unless a
    framer's answer is owed, and an `acted-on record` to the keeper of that record
- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: A decision made later in the run is folded by the framer too, so each
    sentence of the frame that says what the work is or why is the framer's; the
    orchestrator folds only the statements a crafter's hand-back names as contradicted by
    HEAD in a promise, in the scope or in a coordinate a later step reads by its value.
    One exchange bounds it, so neither a loop nor the orchestrator overriding the framer can
    start.
  to: A decision made later in the run stands as a
    correction row that the orchestrator writes. A framer answers it first only where
    its words admit more than one design, or where a fix needs a unit that no frame
    sentence names, so a choice of what the work is stays the framer's. One exchange
    bounds the reading before the first build spawn, so neither a loop nor the
    orchestrator overriding the framer can start.
- change
  file: docs/releasing/issues-and-milestones.md
  section: An issue is its body and its comments together
  from: How a decision is folded into the body, and into the frame once the item is
    framed, is
  to: How a decision is folded into the body, and how it stands in the frame once the
    item is framed, is

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The mechanism: a framer's fold of every decision into every sentence that states it. In the 18 folds read it cost 3.0 to 5.6 minutes and 0.36M to 0.55M each on the 0.56.0 runs. What it caught: in four of six Owlery folds the framer changed the decision it was sent (*The reading of Asked 1*) | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | The correction row holds the decision (H1), and a framer still answers an open design choice (H5). `frame/questions.md` Q1 holds what the measurement decides |
| The rule sentences that every decision reaches a framer, that a fold is committed into `frame/design.md` or `plan.md` before the next crafter, and that the message to the framer names the sections a fact often stands in | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | The same section, under the leads H6 gives |
| The framer's search of the work item's directory for each name and word of a decision's fact, its rewrite of every sentence the search prints, and its reading of the orchestrator's row against the frame its fold leaves | `skills/implement/fold-and-reframe.md` | Nothing needs it: a correction row is the frame's statement over each sentence that disagrees (H2), so no sentence is left to find |
| The orchestrator's removal or narrowing, in place, of a frame sentence that a builder's hand-back names outside the parts H3 lists | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | A correction row (*Scope* item 1) |
| The inspector's `withheld` reason on a frame sentence that a correction row corrects | `agents/inspector.md` *Order of work* | H4 |
| Test pin: the case `test_a_fold_searches_the_names_and_words_before_it_reads_the_frame_whole` | `tests/text/test_a_rule_reaches_the_copies_it_names.py#test_a_fold_searches_the_names_and_words_before_it_reads_the_frame_whole` | It held that the fold file has the framer search and rewrite. The rule goes, and A3's case holds that the framer rewrites no sentence outside H3 |
| Test pin: the case `test_a_fold_reads_the_orchestrators_row_against_the_frame_it_leaves` | `tests/text/test_a_rule_reaches_the_copies_it_names.py#test_a_fold_reads_the_orchestrators_row_against_the_frame_it_leaves` | It held that the framer names each statement its fold contradicts. A3's case holds that the hand-back names the statements its answer corrects |
| Test pin, narrowed: the facts of `test_a_decision_after_the_frame_stands_as_a_correction_row`, formerly `test_a_decision_after_the_frame_is_folded_into_it`, that name the frame files a decision is folded into and the sections the message to the framer names | `tests/text/test_the_rules_have_one_owner.py#test_a_decision_after_the_frame_stands_as_a_correction_row` | It held that a decision stands where the next crafter reads it. A1's and A2's case holds the correction row and the commit before the spawn |
| Test pin, narrowed: the facts of the two cases on a gap and on a handover or a `chosen` row the build could not keep | `tests/text/test_the_rules_have_one_owner.py#test_the_framers_fold_answers_a_gap_and_a_handover_the_build_could_not_keep` and `#test_a_gap_and_a_handover_the_build_could_not_keep_take_a_correction_row` | They held that a gap and such a handover do not vanish, since a later phase stands on each. A1's case holds that each takes a correction row, and A3's that it reaches a framer where it leaves a design choice open |
| Test pin, narrowed: the fact of `test_a_recurring_problem_gets_a_prevention_home` that cites the paragraph by a lead H6 changes | `tests/text/test_the_rules_have_one_owner.py#test_a_recurring_problem_gets_a_prevention_home` | The case keeps what it holds, that a prevention home is a decision, under the new lead |
| Test pin, narrowed: the facts of `test_a_frame_gap_goes_to_a_correction_row_and_never_to_a_fix_pass`, formerly `test_a_frame_gap_goes_to_the_framer_and_never_to_a_fix_pass`, and `test_the_orchestrator_corrects_a_nit_with_no_round` that send a `frame gap` finding, and a nit on a handover or a `chosen` row, to the framer | `tests/text/test_review_axes.py#test_a_frame_gap_goes_to_a_correction_row_and_never_to_a_fix_pass` and `#test_the_orchestrator_corrects_a_nit_with_no_round` | They held that neither goes to a fix pass and that a nit owes no round. The rewritten cases hold both, with the correction row in the framer's place |

Framed 2026-12-11 by framer, before the build.
