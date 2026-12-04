# Implementation Plan: a finding chain stops the fixes at its third (#1829)

## Technical context

The tree as read at `f05a03845`.

- `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*: the row of signals, the paragraph opening **A row that judges the run excessive binds every row after it**, and the paragraph opening **Where the signal is one mechanism whose edges each fix pass chased** (`frame/design.md` *Grounding* G3, G4 and G7).
- `skills/code-review/scripts/chain_check.py`, its records arm and its module docstring (G2).
- `lib/`, where the new reader stands beside the readers the check already loads (G6).
- `docs/running/the-run.md` *The run*, which `## Rule changes` amends.
- The tree's checks a commit meets (G8).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The chain is read by a script: `lib/finding_chain.py` walks the `reopens:` and `recurs:` lines, and `chain_check.py --worktree` prints H1's notice, which the orchestrator reads before a round's fix pass (*Scope* items 1 to 3) | A chain whose lines a proofer wrote wrongly is named or missed as the lines say, which is the same error a reader by eye makes from the same lines | chosen: the length of a chain is a fact the form's lines give exactly, and `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* gives such a fact to a script. The issue's defect is a signal nobody sees, and the issue's *Done when* 2 asks for a case that holds a run of rounds, which only a reader that runs can be held to |
| A2. Text alone: the row of signals names the chain, and the orchestrator walks the round records' lines by eye at each round | The orchestrator has to open every earlier record at every round to count joins across rounds, the walk the issue says no run took. The case *Done when* 2 asks for would have nothing to run | rejected |
| A3. A refusal: `chain_check.py` refuses a fix pass that closes a `should` `fixed` after a chain's third finding | The script would decide on the `severity:` word, which `docs/forms/the-round-record.md` *The round record* gives to the agents and to no script, and a refusal at the pull request comes after the fix pass it would have saved | rejected |
| A4. The notice also in runs without `--worktree`, CI's among them | Nobody acts on it at the pull request, since the stop row already records the chain, and it prints again on every later run of every pull request that carries the work item, the release's among them | rejected |
| A5. A subcommand of its own, such as `agentic chain` | One more command, its entry in the command table and its documents, for a read the proofer and the orchestrator already run (G3) | rejected |
| A6. A hook that prints the chain when a proofer's spawn returns | A mechanism that fires on every proofer spawn in every repository, with its own cases and its own platform behaviour, to save the orchestrator one command it already runs after a fix pass | rejected |
| A7. A new line of the finding block, written by the proofer, that names the chain | A field that restates what the `reopens:` and `recurs:` lines already hold, and a line the proofer writes for a stop decision, which `docs/running/the-run.md` *The run* gives to the orchestrator alone | rejected |
| A8. The single `recurs:` signal stays in the row of signals, with the sentences on it in the paragraph opening **Where the signal is one mechanism whose edges each fix pass chased**, and the chain's third finding is added beside it | A unit's first return is weighed while a finding's first reopen is not, so two returns of one defect read as different signals | chosen: the two answer different questions. The single `recurs:` line asks the orchestrator to weigh what a mechanism decides, and has a catch on record (G1); the chain's third finding stops the fixes with no weighing, as the owner's rule asks. The owner's rule says a first reopen is fixed as any finding is, and the weighing at a first `recurs:` line spends no fix pass |
| A9. The chain's third finding takes the place of the single `recurs:` signal | The redesign G1 records, made at a chain's second finding, would wait one more round and its fix pass | rejected: it removes a mechanism whose record holds a catch, which `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps |
| A10. The chain's stop is written as the stop row of the paragraph opening **A row that judges the run excessive binds every row after it**, with no weighing, and binds every later row as that paragraph says (*Scope* item 3) | None found | chosen: one stop with one set of consequences, the routes of a `must` regression and the end at a design change among them (G4). A stop of its own kind would give the orchestrator two sets of rules to tell apart at every later round |
| A11. Under the chain's stop, every open finding that is not a `must` is closed `deferred #<N>` to an issue, rung 2 or rung 3 of the homes, never rung 4 alone and never a fix the core's row gives to the inspector | A `should` an inspector-read fix could have closed goes to an issue instead | chosen: the owner's rule closes each such finding `deferred` to a follow-up issue, and the issue's *Done when* 1 spells it `deferred <issue>`. Rung 3's `agentory/follow-up.md` row, in a repository with no tracker, takes the place of an issue there, under the condition the stop paragraph already sets for it. `## Rule changes` amends the policy sentence that makes the cheapest home the default |
| A12. A chain counts the findings of rounds from the last design change on, the orchestrator reading each finding the notice names against it | A notice can name a chain the orchestrator then discounts, after a reframe | chosen: only a design change ends a stop (G4), and the count of finding rounds starts again there (`docs/running/the-run.md` *The run*). A chain that reached back past the redesign would stop the redesign's first finding round at once |
| A13. A chain counts across design changes | The first finding round of a redesign stops at once where a `recurs:` line names a unit the old design held | rejected |
| A14. The script cuts chains at the last `Reframed` line of `frame/design.md` | A design change the owner approved as a new phase leaves no line a script reads, so the script would count some design changes and not others | rejected |
| A15. A `regression:` line joins no chain | A regression that a `reopens:` line then reopens starts a new chain at itself | chosen: the owner's rule names `reopens:` and `recurs:` lines, and a regression has its own routes, the framer's at a unit's second (*A regression is routed by comparing the fix with the frame*). A regression in a unit an earlier finding named also carries a `recurs:` line (G5), so it joins by that line |
| A16. The chain reader in a module of its own under `lib/`, which `chain_check.py` calls (*Scope* item 1) | None found | chosen: reading a chain is one judgment, and `lib/` holds the readers the check loads (G6) |
| A17. The chain reader as units inside `chain_check.py` | The pull request check's module, which answers for the pull request's records, grows a second subject | rejected |
| A18. The row of signals is replaced by fixed rules, each signal with its own count and its own consequence | Every signal the owner did not decide would get a count nobody chose, against `skills/core/SKILL.md` *A rule is guidance for a judgment, not a sequence to execute* | rejected: the structure stays on that premise, read in the core: the orchestrator weighs the other signals, and the owner's rule makes one of them a stop |
| L1. The names of the new module's units, the name of H1's constant and the module it stands in, and the text of the notice's message beyond what H1 fixes | No reader breaks | left to the build: one phase writes the reader, the notice, the paragraph that cites the constant and the cases that read both. Where `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` reads the `.py` path the paragraph cites, the build meets it in the same phase (G8) |
| L2. The wording of *Scope* item 3's paragraph, its bold opening, and the words of the row's new entry | No reader breaks | left to the build: the entry and the paragraph are written and cited in one phase, and the case of *Scope* item 4 holds the facts item 3 lists. The paragraph shares no run of 15 words with the `to` of `## Rule changes`, which the check names as a copy (G8) |
| L3. Which chain the notice names where two chains of the same greatest length end at one finding | No reader breaks | left to the build: each is a chain of three findings or more, so the stop follows from either |
| L4. Each further place outside `docs/` that states the signals or the stop's homes, beyond those G7's search printed | A sentence left stating the old homes | left to the build: the proofer stands on the build's list, and reads it in `trail/phases/phase-1.md` under `## What this phase found`. A further place under `docs/` is a gap of the frame, which only an operation of `## Rule changes` changes |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 4, and H1 | `bin/test tests/lib/test_finding_chain.py tests/skills/test_chain_check.py tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/behaviour/test_this_repository_passes_its_own_checks.py -q`; `bin/agentic layout --check`; `uvx ruff check` and `uvx ruff format --check` on each Python file the phase touches; `python3 skills/code-review/scripts/chain_check.py --baseline <the release branch> --root <the branch worktree> --worktree`, read for this design's `## Rule changes` and the notices it names. On the real path: for the issue's *Done when* 1, the case of *Scope* item 4 that reads `skills/code-review/orchestration.md` in the tree; for *Done when* 2, the case of *Scope* item 4 that runs `chain_check.py`'s entry point with `--worktree` over round records in a temporary git repository. S7's run is the orchestrator's at the next run that meets a chain, since it spawns agents | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1831, read as its issue on 2026-12-04, with no branch or frame to read | The orchestrator's texts: #1831 asks for its two rules "where a fix, a row or a close is written", and *Scope* item 3 writes the paragraph where the orchestrator writes the chain's stop row and its close blocks, in `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* | #1829 | The orchestrator ordered #1831 after this item (`routing.md` *Why this way*), so #1831's frame reads this paragraph in its tree and places its rules beside it, with no second edit of the paragraph by either item |

#1805 and #1830 were read as issues, each branch holding its `routing.md` alone (`0c8d802ce` and `8e75883d5`, read on 2026-12-04). #1830 changes the inspector's definition, which this work does not read or change. #1805 asks `agentic pr-body` to draw the `regression:` and `recurs:` edges the records hold, and this work changes neither the form of those lines nor the body's composer, so neither meets this work.

## Operational impact

No migration, environment variable or dependency. The new module is standard library only.

For `pr.md`, by `CONTRIBUTING.md` *What a change to a gate must carry*:

- **Failure direction.** The notice refuses nothing and moves no exit code, so it neither blocks nor allows more. A notice that names a chain wrongly stops the fixes early, and the cost is a `should` sent to an issue in place of a fix. A notice missed leaves the orchestrator with the row of signals, as today.
- **Prompt budget.** None. The orchestrator reads the notice and asks nobody, and the issues the stop opens are acts the run already takes at rung 3.
- **Platforms not tested.** No process inspection. The module reads text the record reader already returns, on every platform the suite runs.
- **What it reads.** The `reopens:` and `recurs:` lines of the finding blocks, through the record reader the records arm already uses, under `--worktree` alone. A line or a record that reader does not read stays named or refused as today, and joins no chain. The proofer judges whether each line is owed, and the orchestrator judges whether a chain's findings stand in rounds from the last design change on.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
