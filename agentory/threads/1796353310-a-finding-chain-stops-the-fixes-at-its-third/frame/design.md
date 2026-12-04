# Design: a finding chain stops the fixes at its third (#1829)

## Grounding

The tree as read at `f05a03845`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-run.md` *The run* | Finding rounds are counted from the last design change, a reframe or a new phase the owner approved, and every decision to stop is a row of `frame/plan.md` *Judgments of the run*. So a chain counts the findings of rounds from the last design change on (*Scope* item 3, S7), and the chain's stop is written as such a row. The homes table and its sentence "the cheapest home that reaches a party who agreed to act is the one to take, and a new issue is not the default" are what the owner's rule narrows for the findings the chain's stop leaves unfixed, so `## Rule changes` amends that sentence. |
| `docs/forms/the-round-record.md` *The round record* | A `reopens:` line names a finding of the round before whose close did not hold, and `severity:` is `must` or `should`, with no script deciding on the word. So the chain's notice reads no `severity:` (H1), and the orchestrator applies the `must` and `should` split (*Scope* item 3). |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | The check reads the `iadd` blocks of a round record and nothing else of it, and neither severity nor answer decides anything. The notice reads two lines of those blocks and decides nothing, and it prints under `--worktree` alone, which no pull request run passes, so the section holds as it stands. |
| `docs/running/what-a-script-gates.md` *The checks* | The row of `skills/code-review/scripts/chain_check.py` already names the `iadd` blocks of the round records among what it reads, and a notice refuses nothing, so its *Reads* and *Unread* cells hold as they stand. |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The notice is a mechanism the work adds. `## Removes` says why nothing goes in return, and `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what the notice reads. |

Facts the plan stands on. G2 to G4 and G6 are structural assumptions of the plan.

- **G1, executed.** How often a chain reaches its third finding, and what the single `recurs:` signal caught. A probe, `test_tmp_chains.py` under the framer's scratch directory, read every `trail/rounds/round-N.md` of the tree at `f05a03845` through `chain_check.py`'s own record reader and walked the `reopens:` and `recurs:` lines. It printed 43 work items with round records, 10 `reopens:` lines and 7 `recurs:` lines. One chain reached a third finding: in `1796274095-the-readings-leave-the-rolling-log`, round 2 finding 1 carries `recurs: round-1#1`, round 3 finding 1 carries `reopens: round-2#1` and `recurs: round-2#1`, and round 3 finding 2, a `should`, carries `recurs: round-2#1`. Under the owner's rule that run's round 3 `should` would have gone to an issue in place of its fix pass, and its round 4 would have read the `must`'s fix alone. The same work item's `frame/plan.md` *Judgments of the run* holds the row "How does the note write a reading's body?", whose grounds open with "Round 2's finding 1, which recurs": the orchestrator redesigned the approach at the chain's second finding, on the single `recurs:` signal. That is the catch record `## Removes` cites.
- **G2, read.** `skills/code-review/scripts/chain_check.py` (its module docstring and its records arm) reads every `round-N.md` of a work item routed through the review chain, in number order, through one reader that returns each finding's `reopens:` and `recurs:` references as a round number and a finding number. `--worktree` reads the records from the working tree, and the docstring says CI never passes it. Every notice prints after every refusal, on stdout where the run ends with 0 or 1, and changes no exit code.
- **G3, read.** Two parties run that read today. `agents/proofer.md` *Order of work* step 7 has the proofer run `chain_check.py --baseline <base> --root <the branch worktree> --worktree` before it hands back, correct what it refuses in its record, and weigh each notice printed at a line of a work item's `frame/design.md`. A notice at a line of a round record is not among those it weighs, so its definition holds as it stands. `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* has the orchestrator run the same read once it has committed a fix pass's round record. It runs none between the proofer's hand-back and the fix pass, which is where the chain's notice is read (*Scope* item 3).
- **G4, read.** `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the paragraph opening **A row that judges the run excessive binds every row after it**: from the stop row on, a `must` gets its fix pass and its verifying round unless the core's row *No fix that no round reads* gives that pass to the inspector; every other finding takes rung 2, 3 or 4 of the homes, or a fix that row gives to the inspector; a `must` with a `regression:` line is routed by *A regression is routed by comparing the fix with the frame*; only a design change ends the stop. The chain's stop is written as that row (*Scope* item 3), so each of these holds for it, except the homes of a finding that is not a `must`, which the owner's rule narrows to an issue.
- **G5, read.** `skills/code-review/SKILL.md` *Earlier rounds*: a `recurs:` line names the newest earlier finding, of any earlier round, whose function or method the new finding's place also stands in, and it may stand beside a `reopens:` or a `regression:` line on one finding. `lib/fields.py` spells both lines as `round-<N>#<n>`. So two lines of one finding can name the same finding or two different ones (S4).
- **G6, read.** `lib/small_change.py` and `lib/merge_resolution.py` are readers `chain_check.py` loads from `lib/` by path, and `lib/file_length.py`'s docstring states that every module under `lib/` is standard library only, in Python 3.9 syntax. That is where *Scope* item 1 places the new reader.
- **G7, executed.** The places that state, cite or read what the work changes. `git grep -n -i 'not converging\|signals that the run\|a signal below\|judges the run excessive\|stop row' f05a03845 -- ':!agentory/threads'` and `git grep -n -l 'recurs' f05a03845 -- ':!agentory/threads'`. The table and the stop paragraph of `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* are *Scope* item 3's. `tests/text/test_review_axes.py#test_the_orchestrator_reads_a_recurs_line_as_a_signal_and_routes_nothing` holds the single `recurs:` signal and the sentence "A `recurs:` line marks this signal for one unit", both of which the work keeps (`frame/plan.md` A8), so it holds as it stands. These hold as they stand, since none states the signals or the stop's homes: `docs/running/the-run.md` *The run* cites the section for the signals; the row *Doable within this pull request* of `skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records* reads remaining items and cites the section for the stop; `skills/core/SKILL.md` names signals in general; `skills/implement/fix-pass.md` *A finding with a `recurs:` line is owed the whole class of its unit* and `skills/code-review/SKILL.md` state the line's duty and grammar, which stay; `skills/verify/orchestration.md` and `tests/text/test_a_segment_feeds_the_flow_log.py` count the lines in the flow log; `lib/fields.py`, `templates/records/sdd-round.md`, `tests/lib/test_fields.py` and `tests/skills/test_chain_check.py` hold the line's spelling; the `skills/settle/` hits use the verb "recurs" of another subject. The search is a sample (contract rule 12), and `frame/plan.md` L4 leaves each further place.
- **G8, read.** The checks of the tree a commit of this work meets. `CONTRIBUTING.md` *The test layout* holds a new module under `lib/` to one test file, `tests/lib/test_<stem>.py`, with its `TARGET` line, one class per public function and `test_census`, which `bin/agentic layout --check` reads. `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` reads each `.py` path a shipped document names. `chain_check.py`'s rule-changes arm parses this design's `## Rule changes` and names as a notice a `to` that shares a run of 15 words with another rule document. `agentory/config.json` declares no `File length` key, so no file limit holds, and its `Document token ceiling` of 25000 estimated tokens is far above `docs/running/the-run.md`, which `wc -c` measured at 13799 bytes.
- **G9, executed.** The operation of `## Rule changes` reads and applies. A probe, `test_tmp_rule_changes.py`, ran `skills/settle/scripts/rule_changes.py`'s `parse` on this design and its `apply_op` on `docs/running/the-run.md`, in a `git clone --no-local` of the tree at `574768d27` under the framer's scratch directory: one `change` operation parsed, and it applied with no error, its `from` found in *The run*.

## Scope

In:

1. `lib/finding_chain.py`, a new module, reads the chain each finding of one work item's round records ends, by the rules H1 states. It reads the findings' references alone, and no `severity:`, `verdict:` or `kind:` (S1 to S6, S9).
2. `skills/code-review/scripts/chain_check.py`: the records arm, in a run with `--worktree`, prints H1's notice for each finding item 1 names, and refuses nothing for it. A run without `--worktree` prints none. The module docstring's records arm and its `Order:` paragraph state the notice (S1, S8).
3. `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*:
   - The row *The signals that the run is not converging* gains the third finding of a chain of findings joined by `reopens:` or `recurs:` lines, and says that this signal stops the fixes without a weighing, citing the paragraph below. Every signal the row holds today stays (`frame/plan.md` A8).
   - A new paragraph after the paragraph opening **A row that judges the run excessive binds every row after it** states the chain's stop. Once the orchestrator has committed a round's record, and before it obtains that round's fix pass, it runs the read the proofer runs, with `--worktree`, and reads H1's notice. A chain counts the findings of rounds from the last design change on, so the orchestrator reads each finding the notice names against it. At the round that holds a chain's third finding, the orchestrator writes the stop row, its grounds naming the chain's findings. From that round on, an open `must` gets its fix pass, and its verifying round unless the core's row *No fix that no round reads* gives that pass to the inspector. Every other open finding, a `should` by the form, is closed by the orchestrator with `deferred #<N>`, where `#<N>` is an issue: rung 2 or rung 3 of the homes of `docs/running/the-run.md` *The run*, never rung 4 and never a fix. A chain's second finding, a first reopen among them, gets its fix pass as any finding does. The stop binds every later row as the paragraph above states, and only a design change ends it (S7).
4. The cases:
   - item 1's module, for each of S1 to S6 and S9;
   - `chain_check.py` run through its entry point with `--worktree`, over a temporary repository holding one work item routed through the review chain with three round records: where one finding reopens twice, the run prints H1's notice for round 3's finding; where the finding reopens once, it prints none; and the first run again without `--worktree` prints none, its exit code the same (the issue's *Done when* 2, S1, S2, S8);
   - a case reading `skills/code-review/orchestration.md` in the tree: the signals row names a chain's third finding, and the paragraph of item 3 says that an open `must` gets its fix pass and every other open finding is closed `deferred #<N>`, and cites the words of H1's constant (the issue's *Done when* 1).

Out:

- Owlery's side, MichaelYcJo/owlery#801.
- What a `must` meets after the stop. Its fix passes, its verifying rounds and the routes of a regression stay as they stand, and its chain can grow past three findings. The issue's rule names the fix pass a `must` gets and nothing more.
- A `regression:` line joins no chain. The owner's rule names `reopens:` and `recurs:` lines, and a regression has its own routes (`frame/plan.md` A13).
- The single `recurs:` signal and the sentences on it in the paragraph opening **Where the signal is one mechanism whose edges each fix pass chased** stay (`frame/plan.md` A8).
- The proofer's definition, the round record's form and the flow log's counts. The proofer writes no line for a stop (`docs/running/the-run.md` *The run*), the chain is read from the lines the form already holds, and the flow log already counts both lines (G7).
- The pull request: a run without `--worktree`, CI's among them, prints no notice (`frame/plan.md` A4).
- The rules of #1831, which changes the orchestrator's texts after this item merges.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 reopened twice | Given three round records where round 2's finding 1 carries `reopens: round-1#1` and round 3's finding 1 carries `reopens: round-2#1`, when `chain_check.py --worktree` reads them, then it prints one H1 notice, at `round-3.md` and round 3 finding 1's heading, naming `round-1#1`, `round-2#1` and `round-3#1`. The issue's *Done when* 2 | the case of *Scope* item 4 that runs the entry point; the module's case |
| S2 reopened once | Given three round records where round 2's finding 1 carries `reopens: round-1#1` and round 3 confirms it, when the read runs, then it prints no H1 notice, and the orchestrator fixes round 2's finding as any finding. The issue's *Done when* 2 | the same two cases |
| S3 recurs lines | Given a chain joined by `recurs:` lines alone, or by a `reopens:` line and a `recurs:` line in turn, that reaches a third finding, then the notice names it as S1's. A chain of two such findings prints none | the module's case |
| S4 two lines on one finding | Given a finding whose `reopens:` and `recurs:` lines name the same finding, then that is one join, and the chain counts it once. Given lines naming two findings, then the chain is the longer of the two the finding ends | the module's case |
| S5 a longer chain | Given a chain of four findings, then the read names its third and its fourth finding, each with its own notice, and every later read names them again | the module's case |
| S6 what joins nothing | Given a `regression:` or a `confirms:` line, a line naming a finding no record holds, or a finding the reader refused, then it joins no chain. The records arm refuses a line naming no finding as it does today | the module's case |
| S7 the orchestrator stops the fixes | Given a notice for round N's finding whose chain's findings stand in rounds from the last design change on, when the orchestrator acts on round N, then it writes the stop row naming the chain, obtains a fix pass for round N's open `must` findings alone, and closes every other open finding `deferred #<N>` to an issue, an open one that owns the ground or a new one, and does the same at each later round until a design change. Given a chain that holds fewer than three findings of rounds from the last design change on, then no stop follows from it. The issue's *Done when* 1 | the case of *Scope* item 4 reading `skills/code-review/orchestration.md`; the orchestrator's next run that meets a chain, which spawns agents |
| S8 runs without `--worktree` | Given any run without `--worktree`, a pull request's CI run and the broad gate's `--inspecting` run among them, then it prints no H1 notice. No run's exit code moves for the notice | the case of *Scope* item 4 that runs the entry point |
| S9 older records | Given records written before the `recurs:` line existed, then chains join by their `reopens:` lines alone | the module's case |
| S10 a new session | Given an orchestrator in a new session, when it runs the read, then the notice names the same chains, since it is read from the committed records alone | the notice's rules (H1), which read nothing but the records |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The chain's notice. A chain joins a finding to the finding its `reopens:` line names and to the finding its `recurs:` line names, where an earlier record of the same work item holds that finding. The chain a finding ends holds the finding and the longest chain that ends at a finding it is joined to, and a finding joined to none ends a chain of one. A `regression:` line and a `confirms:` line join nothing, and a finding the record reader refused joins nothing. In a run of `chain_check.py` with `--worktree`, for each work item routed through the review chain, the records arm adds one notice for each finding that ends a chain of three findings or more, in every record, at the round record's path and the line of the finding's `### <n>.` heading. Its message holds, in this order: the finding as `round-<N>#<n>` in backticks; the words of one constant, exactly `a chain of findings joined by reopens: or recurs: lines has reached its third finding`; and the findings of the chain, oldest first and the finding itself last, each as `round-<N>#<n>` in backticks, joined by `, `. It prints as every notice of the run prints, refuses nothing and moves no exit code. A run without `--worktree` adds none | the orchestrator, by the paragraph of *Scope* item 3, which cites the constant; the cases of *Scope* item 4 |

## Rule changes

- change
  file: docs/running/the-run.md
  section: The run
  from: **A leftover finding goes where somebody will act on it, and the
    orchestrator writes why there.** The homes, with when each fits, are the
    rows below; the cheapest home that reaches a party who agreed to act is
    the one to take, and a new issue is not the default. The row the
    orchestrator writes in `frame/plan.md` *Judgments of the run* names the
    home and the party:
  to: **A leftover finding goes where somebody will act on it, and the
    orchestrator writes why there.** The homes, with when each fits, are the
    rows below; the cheapest home that reaches a party who agreed to act is
    the one to take, and a new issue is not the default. The one exception is
    a finding that is not a `must` and stands open at or after the round
    where a chain of findings joined by `reopens:` or `recurs:` lines reaches
    its third finding: its home is an issue, rung 2 or rung 3, as
    `skills/code-review/orchestration.md` *Orchestrator: the run ends with a
    verifying round* states, because the repository owner chose on
    2026-12-04 that such a run fixes its `must` findings alone and sends the
    rest to a follow-up issue. The row the orchestrator writes in
    `frame/plan.md` *Judgments of the run* names the home and the party:

## Removes

- nothing
  why: The work adds the chain's stop, its line in the row of signals and a notice that refuses nothing, and nothing in the tree does their job, so nothing can go in return. The single `recurs:` signal is the text nearest to them, and it was weighed as what could go and stays: its record holds a catch (G1), the redesign of `1796274095-the-readings-leave-the-rolling-log` at the chain's second finding, which the chain's stop at the third would have come one round too late for. It costs a weighing at a finding's first return in one unit and no fix pass, and the owner's rule leaves that return's fix as it stands. What weighs the notice later is its own record: each stop row whose grounds name a chain, and each chain a run's records hold that no such row followed.

Framed 2026-12-04 by framer, before the build.
