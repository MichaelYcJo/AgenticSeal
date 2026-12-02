# Review round 1: 1796215386-a-fold-resumes-or-spawns-the-framer

```iadd
target: a1d35809a against origin/release/next
```

The round read the branch against its merge base `21a228c31`, in a `git clone --no-local` of the repository at `a1d35809a` under the round's scratch directory. This is the work item's first round, so no fact was carried from an earlier record: every coordinate below was opened at the target.

## Findings

No finding. The axes walked were these. Stage 1 covered the six *Scope* items, the acceptance rows A1 to A4, handover H1, the `chosen` rows D1 and D5, the `left to the build` rows D10 and D11, `## Removes` and `## Rule changes`. Stage 2 covered every other statement in the tree that says a fold resumes the framer, the paragraph pointers and section citations the new paragraph sits among, the checks of G11, whether the new cases can fail, and what an orchestrator, a framer or the repository owner would do on reading each changed sentence.

## Confirmations

What matched: *Scope* item 1 and row A1. At `skills/implement/orchestration.md:226-242` the paragraph led **A fold is a fresh framer's, whether or not the session that framed still exists.** says the orchestrator spawns a fresh framer for each fold and resumes none. It says the spawn prompt hands the framer the decisions and the frame's last commit and names `skills/implement/fold-and-reframe.md`. It states both grounds A1 gives: the context a resume carries into every call, rewritten to the cache at the fold's first call, and the frame every fold reads whole by `skills/implement/fold-and-reframe.md:31-34`. It also says where what a fresh fold gives up stands, *Grounding*, *Alternatives considered* or a gap of the frame. It cites #1786 and holds no token count. The reading at the spawn is kept apart at `skills/implement/orchestration.md:241-242`. Read.

What matched: the claim in `skills/implement/orchestration.md:240` that "#1786 holds the readings this rule stands on". `gh issue view 1786 --json comments` printed the comment `issuecomment-7346456636` of 2026-12-02. It holds G5's table and its cache-read and cache-write ranges, G6's one fresh fold with every figure G6 gives, and G7's reading exchange, each beside the probe's method and the date, as *Scope* item 6 asks. The issue body holds #1751's table. Executed.

What matched: *Scope* items 2 and 3 and row A2. `skills/implement/fold-and-reframe.md:3-5` and `:10` no longer offer a resume, `:45` reads "Spawned for a fold, you read", and the citation of `agents/framer.md` *Order of work* steps 4 and 5 stands at `:49-50`. `agents/framer.md:457-458` drops "whether you were spawned or resumed". Read.

What matched: *Scope* item 4. The docstring of `tests/text/test_the_rules_have_one_owner.py#test_the_framer_folds_a_decision_it_is_sent` no longer says "resumed or spawned again". `test_a_fold_is_a_fresh_framer_spawn` holds row A1 and the extended case holds row A2. `bin/test tests/text/test_the_rules_have_one_owner.py -q` passed 84 cases at the target. Executed.

What matched: the phase record's `seen red` claim, `trail/phases/phase-1.md:13`. The round restored the three rule files to their text at `51a2904f8` in its clone. Both cases then failed, each on the line the phase quotes: "the rule of `agents/framer.md` that names `skills/implement/fold-and-reframe.md` still says a framer may be resumed", and "holds 0 rules led" the new lead. Restoring only `skills/implement/fold-and-reframe.md` failed the A2 case on its own guard, "`skills/implement/fold-and-reframe.md` still says a framer may be resumed". The phase's mutation batches were read as claims and not re-run. Executed.

What matched: handover H1 and row A3. At `agentory/follow-up.md:53`, the row of *Schedulable items with nowhere else to go* holds each element H1 names. It names the readings by `agentic cost` on each fold's framer transcript, taken apart, and the comparison figures 246,772 to 438,969, 674,934 to 9,340,242, 82,565 and 1,429,815, and 252,565 to 387,291. The last range matches the issue body's first calls for #1751's folds. It says the summed context alone decides nothing, that the reading is posted on #1786, gives the threshold of a cache write not below 246,772, and leaves the cache read to the owner. Its *Who must answer* cell is `the repository owner`. Read.

What matched: the orchestrator's judgment on the row's two wording departures from H1, which the crafter's hand-back named. The row cites "the readings measured for #1786 on 2026-12-02" and not "the readings on #1786 (*Scope* item 6)". It names the rule by its paragraph **A fold is a fresh framer's** and not by *Scope* item 1. H1 describes what the row names, and each thing it describes is there under the same referent. The row states the figures themselves, so its reader needs no pointer to find them. A citation of *Scope* item 1 would point at a design that leaves the tree at the settle while the row stays, and the paragraph is where the rule then stands. No reader of the row acts otherwise for either difference, so neither is a mismatch of H1. Read.

What matched: the orchestrator's judgment on *Scope* item 1 ("rewritten in place"), `## Removes` row 1 ("the same sentences already state") and the sentence under the table ("in the same sentences"). At HEAD the rule stands as a paragraph of its own, `skills/implement/orchestration.md:226`, and the resume sentences are gone from the G1 paragraph. D10 leaves that placement to the build, and the phase record reads it at `trail/phases/phase-1.md:7`. By the paragraph opening **A name is not folded** (`skills/implement/orchestration.md:146-168`), the one part of a `## Removes` row read by value is its coordinate. Row 1's coordinate names the paragraph the removed sentences stood in, and HEAD confirms it. The template's *Where it lands* cell asks for "the file or record that now owns it" (`templates/records/sdd-design.md:35-37`), and that is the same section of the same file at HEAD. A reader of the pull request body who follows the row opens that section and meets the rule in the paragraph just above the one named. Every element CONTRIBUTING.md *What it removes* asks of the section holds: what goes, and that the work adds no count, mark, check or command. So the wording changes nothing its reader does, and the round names no finding. Read.

What matched: D11 and the rewritten lead of **One fold reaches every statement of the fact it changes**, `skills/implement/orchestration.md:170-174`. "Before the next crafter spawns or is resumed to read the decisions" ties the batch to the same moment as the section's lead at `:91-93`, "before the next crafter spawns or is resumed". So the rewrite narrows nothing the section did not already bind. The paragraph's pointers still hold: **A name is not folded** points at "the paragraph above and the one below" (`:167-168`), and the G1 paragraph's "as the next paragraph states" (`:269`) still reaches the rejection rule at `:274`, because the new paragraph stands before it, as `trail/phases/phase-1.md:7` says. Read.

What matched: no other text says a fold may resume the framer. `git grep -n -i -E "resum" -- skills agents docs templates evals README.md README.ko.md CONTRIBUTING.md hooks lib bin`, with the fix-pass lines filtered out, printed only the lines the phase record lists at `trail/phases/phase-1.md:9`. Each speaks of a crafter's spawn or fix-pass resume, a resumed session in general, or another resume. A second search for a framer's session, the same framer or the framer that framed printed only `skills/implement/orchestration.md:242`, which is the reading at the spawn. Both are samples on words (contract rule 12). A statement in other words escapes them. Executed.

What matched: the checks G11 names. `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` passed 123 cases at the target. The census check was read as the phase's claim, not re-run. Executed.

What matched: `docs/running/the-run.md:130` still cites the paragraph opening **The orchestrator writes its row before it sends a decision** for what a row of *Judgments of the run* states, and that paragraph keeps those words and that content at `skills/implement/orchestration.md:244-272`. Read.

What matched: the closing memo and the changelog. Each row of `gaps.md` `## Not verified` names its answerer, the orchestrator for the broad gate and for row A4. Its label of the suite is honest: the phase ran `tests/text` and `tests/behaviour` and calls the rest unverified. Each sentence of `changelog.md` holds against the target. Read.

The new case `test_a_fold_is_a_fresh_framer_spawn` reads a paragraph no other case of `tests/text/test_the_rules_have_one_owner.py` reads, so it covers what its group did not. The file declares no `TARGET`, so no pair of `agentic layout --pairs` applies to it.

A note outside the findings: `frame/design.md` G12 says no file under `skills/` or `agents/` cites an issue by number, but at the base `skills/implement/orchestration.md` already cited #1675 and issue #35, and `skills/settle/SKILL.md` cited #1651 (`git grep -n -P '(?<![\w&/\-<])#\d{2,}'`). *Grounding* is a record no later step acts on, and the precedent supports the citation *Scope* item 1 chose rather than contradicting it, so this is no finding.

The pre-record run of `chain_check.py --worktree` printed no notice at `frame/design.md` and no line for the `File length` key, which `agentory/config.json` does not set. So no file was weighed for its subjects.

When this round leaves nothing open, what comes due is the orchestrator's: its runs on the real path, then the broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at the target, which no agent runs (contract rule 2); the round ran the four modules named under `## Probes` and labels the rest `unverified` | the whole tree | the orchestrator, by the broad gate of `skills/verify/orchestration.md` *The broad gate* |
| Row A4: a fold on the changed tree spawns a framer and sends no message to the framer that framed | `gaps.md` `## Not verified` row 2 | the orchestrator, at its next fold on the changed tree |
| The phase's mutation batches over the three rule files, read as claims and not re-run | `trail/phases/phase-1.md:15-19` | the inspector, where it weighs the build's account |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py -q`, in the clone at `a1d35809a` | 84 passed, exit 0 |
| `git checkout 51a2904f8 -- skills/implement/orchestration.md skills/implement/fold-and-reframe.md agents/framer.md`, then `bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k "fresh_framer_spawn or folds_a_decision"`, then the three files restored from HEAD | 2 failed, exit 1: the A2 case on the definition's resume guard, the A1 case on "holds 0 rules led" the new lead; `git status --short` empty after the restore |
| `git checkout 51a2904f8 -- skills/implement/fold-and-reframe.md`, then the same run with `-k folds_a_decision`, then the file restored from HEAD | 1 failed, exit 1, on "`skills/implement/fold-and-reframe.md` still says a framer may be resumed"; `git status --short` empty after the restore |
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` | 123 passed, 1 warning, exit 0 |
| `gh issue view 1786 --json title,body,comments` | the body with #1751's table, and three comments, the third `issuecomment-7346456636` of 2026-12-02 holding G5 to G7 |
