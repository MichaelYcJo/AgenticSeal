# Design: a should is deferred unless its fix is small

## Grounding

The tree as read at `952dcb9ba`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No fix that no round reads* | A change after the last round is the inspector's where it touched the work item's records alone, or is small by count with each close confirmed. A `should` fixed only inside that row buys no round, so the row needs no new exception and stays as it is (*Scope*, out) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A weighing whose every outcome equals the default decides nothing and goes (G4, A10), and no check is added without a record of what it would catch (A3) |
| `docs/running/the-run.md` *The run* | The homes a finding takes. Operations 1 to 5 of `## Rule changes` |
| `docs/forms/the-round-record.md` *The round record* | What `should` means for its fix. Operation 6 |

- **G1** (read) `skills/code-review/scripts/chain_check.py#records`: the check passes a `fixed` finding of the last round record whose commit touched the work item's records alone. It passes each other `fixed` one only where `lib/small_change.py#read` reads every commit after that record's `target:` as small by count, and then owes a `confirms:` line of `inspection.md`; otherwise it prints that a verifying round is owed. The count is over the whole tail and sums each commit, so a revert adds to it (A8, A9).
- **G2** (read) `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the paragraph opening **A row that judges the run excessive binds every row after it**: from that row on, a `must` gets its fix pass and every other finding takes a home that costs no round, or a fix the core's row gives to the inspector. That is the rule this work makes the default for every round.
- **G3** (read) the same section, the paragraph opening **The orchestrator ends the rounds when they stop paying**, and `docs/running/the-run.md` *The run*, its second paragraph: the orchestrator weighs at the third finding round, or the first for an item routed for one review, whether to go on or stop, and a stop is the row of G2.
- **G4** (read) with G2 the default, every outcome of G3's weighing equals the default: a `must` keeps its fix pass and round in both, and a `should` buys no round in both. The one review of `skills/implement/agentic-route.md` *Under agentic* differs from the default of three only in where that weighing falls.
- **G5** (read) `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **Two commits after the build are the orchestrator's**: a fix written after the last round is the orchestrator's, and the reading of `skills/implement/fix-pass.md` *The narrow set, then the read of the range* binds it.
- **G6** (executed) the two fresh cases, from the round records under `agentory/threads/1797814042-a-fact-stands-in-one-record/trail/rounds/` (#2065) and `agentory/threads/1797823018-the-inspector-judges-the-change/trail/rounds/` (#2066). In each, round 1 held only `should` findings, two and three. Round 2's two findings each carry `reopens: round-1#<n>` in #2065 and `regression: round-1#1` in #2066, and their `answer:` lines say the orchestrator fixed them after the last round as small by count. The commits between round 1's and round 2's `target:` commits change 4 paths with 22 lines (#2065) and 8 paths with 42 lines (#2066) outside the records and the tests, read with `git diff-tree --numstat` and the exclusions of `lib/small_change.py`. Under this design round 1's fixes were not small: each `should` is deferred, or only those that fit one path are fixed, and round 2 does not run.
- **G7** (executed) the round sort of #2064's first comment. Its probe and case file stand in the clone's object store, unreachable since #2063's branch was deleted (read 2026-12-21): the blob `6f42a5cc33899d093fdee7020df4282295f201f7` is `probe.py` and `3baf6c405818baadbfe884f394ed57ac1f373e1b` its case file. Placed in a scratch clone at `952dcb9ba` and run as `python3 -I docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py <this repository's clone> <Owlery's clone> --out <scratch>`, it printed the comment's figures: 63 rounds over 31 items here, 21 `should fix` of 32 after the first; 295 over 112 items in Owlery, 93 of 184. It exits 1, since it refuses every `should` fix no judgment row names and #2063 made no judgments. Its `findings.tsv` holds 395 `should` findings, 338 closed `fixed`. 57 `should` findings carry a `regression:` line, 45 of them closed `fixed`: the issue's "57 of 338" counts the first figure against the second.
- **G8** (read) `docs/running/the-run.md` *The run*, the homes table: rung 4, the round record alone, is for a finding that names nobody. With a `must` always fixed and a `should` deferred to an issue, no finding reaches it.
- **G9** (read) `lib/chain_stop.py` and `agentic close` (`skills/implement/scripts/close_blocks.py`) refuse a `fixed` close of a `should` past a chain's third finding. Nothing here changes them.
- **G10** (executed) the search of phase 1's *Verified by* cell, at `952dcb9ba`, printed 35 lines. Two are kept, of the kinds below; every other is a line a *Scope* item or a `## Removes` row names.

| Kept kind | Why it stays |
|---|---|
| `docs/layout/the-record-layout.md`, "one review round" | names one round's record, not a route |
| `evals/scripts/rule_cases.py`, "one review of a diff" | an eval case's description of a proofer's one round |

- **G11** (executed) the seven operations of `## Rule changes` read with no error through `skills/settle/scripts/rule_changes.py#parse`, and `#apply_op` placed each in its document at `952dcb9ba`, run by a scratch probe.
- **G12** (executed) `chain_check.py --worktree` over this item names, at operations 2 and 3, five test pins of text they take out of `docs/running/the-run.md`. The pin of `tests/behaviour/test_chain_hooks_hardening.py` is a `## Removes` row. Three cases of `tests/behaviour/test_the_inspector_inspects.py` hold "**The orchestrator ends the rounds" as the end of a slice of `skills/code-review/orchestration.md`, which loses that paragraph (*Scope* item 2). The case of `tests/text/test_review_axes.py` reads the signals row of that file, which stays, so it holds as it stands.
- **G13** (read) `lib/fields.py` reads a close's `deferred <home>` as any text, and `skills/code-review/scripts/chain_check.py` and `lib/chain_stop.py` compare no home with another finding's: a `deferred` close owes nothing, and the stop asks only that the home read `#<N>`. So several closes naming one issue read as one close does today.

## Scope

1. **Where a `should` is deferred, and who judges a fix small.** One paragraph of `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, opening **A `should` is deferred unless its fix is small**, takes the place of the paragraph of G2 and is the one statement of the rule. Every other text cites it.
   - Before any fix of a round, the orchestrator closes each open `should` `deferred #<N>`, at rung 2 or rung 3 of the homes `docs/running/the-run.md` *The run* gives. At rung 3, the `should` findings one round defers go to one new `from-review` issue for that round, each finding a numbered item of it, and each close names that issue (G13). Rung 3 as an `agentory/follow-up.md` row keeps the condition G2's paragraph gave it.
   - The exception is a `should` whose fix the orchestrator judges small, before the fix: one that touches the work item's records alone, or one that holds the three clauses of `skills/implement/orchestration.md` *A small change*, the counted clause judged on the finding's paste-ready fix.
   - In a round that holds no open `must`, no round follows, so the fix is the orchestrator's (G5). It commits a fix only where the commits after the round's `target:` stay small by count with it. A `should` whose fix would pass the bound is closed `deferred #<N>` and its edit is undone uncommitted. After the commit, `lib/small_change.py` reads the count exactly through the chain check, and the inspector confirms each close (G1).
   - In a round that holds an open `must`, a `should` judged small rides in the `must`'s fix pass, and the verifying round that pass owes reads it.
   - A `should` that carries a `regression:` or `reopens:` line takes the same rule. Only a `must` takes a route of *A regression is routed by comparing the fix with the frame*.
   - Where the chain check still owes a verifying round after a `should`'s fix, the round runs.
   - Past a chain's third finding, the paragraph opening **A chain of findings that reaches its third finding stops the fixes** holds, and gives no fix.
   - The orchestrator's close blocks reach the branch at the next point of the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, as the removed paragraph of Scope item 2 sent the homes of a stop.
2. **The weighing of whether to go on goes** (G3, G4). In the same section: the paragraph opening **The orchestrator ends the rounds when they stop paying**, and of its table every row but the signals; and the paragraph opening **The verifying round a regression's fix pass is owed whatever the count**. The signals row stays, as what the routes of a regression and the paragraph opening **Where the signal is one mechanism** read, and that paragraph's "the weighing is owed there" names the decision it owes. With it go operations 1 and 2 of `## Rule changes`, and the one review of `skills/implement/agentic-route.md` *Under agentic*: the **Review** bullet, the paragraph opening **A route is raised when the work outgrows it**, and the reading of `## Removes`, which then reads a `straight to the PR` route alone and raises it to the review chain. Also `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* on that reading, the clause of `skills/verify/orchestration.md` *The broad gate* on three finding rounds, and the placeholder clause of `templates/records/sdd-plan.md` *Judgments of the run* on a round spawned past the default. The three cases of G12 that end a slice at the removed paragraph's opening end it at the paragraph that now follows, and assert what they assert today.
3. **The rest of that section cites Scope item 1.** The chain stop drops its sentence citing G2's paragraph and its words on rung 4. The lead of *A regression is routed by comparing the fix with the frame* states the `must`-only route for every round. The paragraph opening **The run does not end on the condition that a round found nothing** sends a finding with a `reopens:` line by its severity.
4. **What a `should` means for its fix, where the proofer reads it.** `skills/code-review/SKILL.md` *The record* drops "to fix or say why not" and cites Scope item 1. In `agents/proofer.md` *Rules*, the rule opening **A verifying round answers the closed findings**, the sentence on a spawn prompt that stops the run at a number of rounds says instead that a round writes each finding at the severity *The record* defines, whatever that severity decides of its fix. A finding that shows a decision or a *Done when* item of the issue unmet is a `must`, in `skills/code-review/SKILL.md` *The record*.
5. **A memo row follows the same rule.** `skills/implement/before-the-preflight.md` *Orchestrator: drain the rows before the broad run, and keep the records*, the destination of *Doable within this pull request*: the clause that held once a row judged the run excessive holds in every run.
6. **The README.** `README.md` and `README.ko.md` *The review chain*: the sentence that the session weighs after each round whether another pays states Scope item 1 in one sentence, in both editions.
7. **The probe** (Done when 2). `docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py`, recovered from G7's blob with its case file, without the join of judgments, and with the interface of H1. The experiment's record, `docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost.md`, in the sections `docs/experiments/README.md` gives, holds the baseline the probe prints at its default window and names the reading after the release as the owner's.

Out of scope:

- `skills/core/SKILL.md`: the invariant row is unchanged.
- `lib/small_change.py`, `chain_check.py`, `agentic close` and `lib/chain_stop.py`: unchanged, and no check is added (A3).
- A `rejected` finding in the last record still owes one round to read the rejection. It reads no fix, so the probe sorts such a round as `no fix`, a class of 2 rounds here and 6 in Owlery (G7), and changing the check's refusal is not asked.
- The reading after the release, Done when 2's run: the owner's, as `routing.md` states.
- A `must`'s fix pass and round, and the chain stop: unchanged, as the issue's item 3 asks.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 small, alone | Given a round whose open findings are `should` and one fix small by count, when the orchestrator closes them, then it fixes that one after the round, the chain check owes the inspector's confirmation and no round follows | a case reading Scope item 1's paragraph in the tree; the orchestrator's run of phase 1's cell |
| S2 not small | Given a `should` whose fix passes the bound, then it is closed `deferred #<N>` before any fix, and no commit is made for it | the same case |
| S3 several | Given `should` findings whose fixes pass the bound together, then the orchestrator commits fixes only while the tail stays small, and defers the rest | the same case |
| S4 beside a `must` | Given a round with an open `must`, then a `should` judged small rides in the `must`'s fix pass and its verifying round reads both; any other is deferred | the same case |
| S5 a regression | Given a `should` with a `regression:` or `reopens:` line, then it takes Scope item 1's rule and no route to the framer | a case reading *A regression is routed by comparing the fix with the frame* |
| S6 past the stop | Given a chain at its third finding, then `agentic close` refuses a `fixed` `should` as it does today | `tests/skills/test_close_blocks.py`, unchanged |
| S7 misjudged | Given a committed `should` fix the check reads as not small, then the verifying round the invariant owes runs | `tests/skills/test_chain_check.py`, unchanged |
| S8 records alone | Given a `should` fixed in the work item's records alone, then no round follows | `tests/skills/test_chain_check.py`, unchanged |
| S9 no weighing | No text of the plugin states three finding rounds, one review, a row that judges the run excessive, rung 4, or a `should` as fix or say why not | phase 1's search and keep file |
| S10 the probe | Given this repository's and Owlery's clones, the default window prints G7's figures and H1's per-item reading; a clone git cannot read exits 2; a window after the release reads only rounds first committed in it | the probe's case file; phase 2's run |

## User flow

The work changes no flow a user follows: the person answers the batch and reads the pull request as before, and a deferred `should` reaches them as an issue the run opens, as rungs 2 and 3 do today.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `python3 -I docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py <agenticseal clone> <owlery clone> [--since <ISO 8601 time>] [--until <ISO 8601 time>] [--out <dir>]`. A round is read where its record's first commit falls at or after `--since` and at or before `--until`, by default `2026-12-15T05:49:24+09:00` (`v0.60.0`'s commit time) and `2026-12-21T09:00:00+09:00`. For each repository it prints the rounds read and their work items, the count of each class (`first`, `branch again`, `merge`, `must fix`, `should fix`, `no fix`, `unread`), the share of rounds after a work item's first that are `should fix`, and the findings that carry a `regression:` line, in all and per work item. It writes `rounds.tsv` and `findings.tsv` in `--out`, by default its own directory. Exit 0 where both clones read, 2 where one cannot be read as a git repository | the owner, for the reading after the release |

## Rule changes

- remove
  file: docs/running/the-run.md
  section: The run
  from: A round opening nothing that needs a fix does not count toward the three finding rounds, which mark where the orchestrator weighs a loop that is not converging and are no cap: such a round is the loop having converged.
- change
  file: docs/running/the-run.md
  section: The run
  from: **The orchestrator ends the rounds when they stop paying, and a run has three finding rounds by default, counted from the last design change, as the point where it weighs that rather than spawning the next round by habit.** A work item that the orchestrator routed under `agentic` for one review has one finding round as that point, counted the same way, and the **Review** bullet of `skills/implement/agentic-route.md` *Under agentic* says which items those are. The lean side of the benchmark of 2026-12-10 reached its result with one review and a fix pass (`docs/experiments/2026-12-10-iadd-against-vanilla.md`, #1929). A design change is a reframe, or a new phase the owner approved in `frame/plan.md`, so the first finding round that reviews new work starts the count again at one, whatever the record's number. The signals the orchestrator weighs at that point, and the routes of a regression, are `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*'s. A regression's fix pass is followed by one verifying round whatever the count, unless the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives the pass to the inspector. Every such decision, past the third round or at it, is a row of `frame/plan.md` *Judgments of the run* naming the counts weighed and this section; the proofer writes no line for it. When the orchestrator stops, every finding still open takes a home from the table below and reads `deferred <home>`. These decisions are the orchestrator's, and the orchestrator asks no person to make them.
  to: **A round after a work item's first is owed and never weighed: a
    `must`'s fix pass owes one, as a merge of the base and a design change
    do, and a `should` buys none.** A fix pass is followed by its verifying
    round unless the row *No fix that no round reads* of
    `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives
    the pass to the inspector. A `should` is fixed in the run only where
    its fix is small, read by the inspector or, beside an open `must`, by the
    verifying round that `must`'s fix pass owes, and otherwise goes to an
    issue, as `skills/code-review/orchestration.md` *Orchestrator: the run ends
    with a verifying round* states in the paragraph that opens **A `should`
    is deferred unless its fix is small**. While a `should` bought a round,
    21 of this repository's 32 rounds after a work item's first, and 93 of
    Owlery's 184, stood only to read a `should`'s fix (#2064). A design
    change is a reframe, or a new phase the owner approved in
    `frame/plan.md`, and the first finding round that reviews it starts
    again the count of a chain of findings that section reads. The routes
    of a regression, and the signals that a run is not converging, are that
    section's too. Each route the orchestrator takes is a row of
    `frame/plan.md` *Judgments of the run* naming this section; the proofer
    writes no line for it. These decisions are the orchestrator's, and the
    orchestrator asks no person to make them.
- change
  file: docs/running/the-run.md
  section: The run
  from: The one exception is a finding that is not a `must` and stands open at or after the round where a chain of findings joined by `reopens:` or `recurs:` lines reaches its third finding: its home, and what holds the stop, are stated once, in `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, in the paragraph that opens **A chain of findings that reaches its third finding**. The repository owner chose that such a run fixes its `must` findings alone and sends the rest to an issue (#1829).
  to: A `must` takes rung 1. A `should` takes rung 1 only where its fix is
    small, and rung 2 or rung 3 otherwise, as
    `skills/code-review/orchestration.md` *Orchestrator: the run ends with
    a verifying round* states once, in the paragraph that opens **A
    `should` is deferred unless its fix is small**, and past a chain's
    third finding in the paragraph that opens **A chain of findings that
    reaches its third finding**.
- remove
  file: docs/running/the-run.md
  section: The run
  from: | 4 | it names nobody | the round record alone, and the pull request body |
- change
  file: docs/running/the-run.md
  section: The run
  from: rows below; the cheapest home that reaches a party who agreed to act is the one to take, and a new issue is not the default.
  to: rows below; the cheapest home that fits is the one to take, and a new issue is taken only where no open issue owns the ground.
- change
  file: docs/running/the-run.md
  section: The run
  from: | 3 | the finding names a party who agreed to act on it |
  to: | 3 | no open issue owns the ground |
- change
  file: docs/running/the-run.md
  section: The run
  from: The decisions this section leaves to the orchestrator, to go on past the third round or to stop and a regression's route, are judgments and not sequences, and `skills/core/SKILL.md` *A judgment stands on a source document, and is written down with both* asks that each be written where the next session reads it.
  to: The decision this section leaves to the orchestrator, a regression's
    route, is a judgment and not a sequence, and `skills/core/SKILL.md` *A
    judgment stands on a source document, and is written down with both*
    asks that it be written where the next session reads it.
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: `severity:` is `must` (fix before merge) or `should` (fix, or say why not);
  to: `severity:` is `must` (fix before merge) or `should` (fixed in the
    run only where its fix is small, and otherwise deferred to an issue, as
    `skills/code-review/orchestration.md` *Orchestrator: the run ends with
    a verifying round* states);
- change
  file: docs/README.md
  section: docs/running/
  from: | `docs/running/the-run.md` | the orchestrator's rules for the review chain's run, its bound and end, and for what it hands each agent |
  to: | `docs/running/the-run.md` | the orchestrator's rules for the review chain's run, the rounds it owes and its end, and for what it hands each agent |
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: A wrong sentence an agent reads and acts on is `should`.
  to: A wrong sentence that leaves a decision or a *Done when* item of the issue unmet is `must`, as `skills/code-review/SKILL.md` *The record* grades it; any other wrong sentence an agent reads and acts on is `should`.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The row that judges the run excessive, and its binding of every later row | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the paragraph opening **A row that judges the run excessive binds every row after it** | Scope item 1's paragraph, as the rule of every round (G2) |
| The weighing of whether the rounds still pay, with its rows of what the next round catches and what going on and stopping cost | the same section, the paragraph opening **The orchestrator ends the rounds when they stop paying** | Nothing: every outcome equals the default (G4). The signals row stays |
| A regression's round owed whatever the count, the row each go-on or stop takes, and the homes taken when the orchestrator stops | the same section, the paragraph opening **The verifying round a regression's fix pass is owed whatever the count** | A regression's pass owes its round as any fix pass does, by the core's row; a finding's home is Scope item 1's |
| The chain stop's citation of the removed paragraph, and "never rung 4" | the same section, the paragraph opening **A chain of findings that reaches its third finding stops the fixes** | The paragraph states its own binding; rung 4 goes (G8) |
| The condition "Once a row has judged the run excessive" on the `must`-only route | the same section, *A regression is routed by comparing the fix with the frame* | The route holds in every round (Scope item 3) |
| Three finding rounds, the one review, the benchmark sentence, and the stop's homes | `docs/running/the-run.md` *The run*, operations 1 and 2 | The new second paragraph |
| Rung 4 of the homes | `docs/running/the-run.md` *The run*, operation 4 | No finding reaches it (G8) |
| The one review, its raise to the default of three, and the reading of a route of fewer rounds | `skills/implement/agentic-route.md` *Under agentic* | The **Review** axis keeps `straight to the PR` and the review chain, and the reading of `## Removes` reads a `straight to the PR` route alone (Scope item 2) |
| The reading of a route of fewer rounds than three | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* | The same reading, of a `straight to the PR` route |
| "the review chain runs three finding rounds by default" | `skills/verify/orchestration.md` *The broad gate* | Nothing: no count of rounds stands |
| "a round spawned past the default or the run ended" | `templates/records/sdd-plan.md` *Judgments of the run* | Nothing: no default of rounds stands |
| The clause that held once a row judged the run excessive | `skills/implement/before-the-preflight.md` *Orchestrator: drain the rows before the broad run, and keep the records* | The same rule, in every run (Scope item 5) |
| "to fix or say why not" | `skills/code-review/SKILL.md` *The record* | Scope item 1's paragraph, cited |
| "(fix, or say why not)" | `docs/forms/the-round-record.md` *The round record*, operation 6 | The same |
| The sentence on a spawn prompt that stops the run at a number of rounds | `agents/proofer.md` *Rules*, the rule opening **A verifying round answers the closed findings** | Its rewrite in place (Scope item 4) |
| The assertion of "three finding rounds by default" | `tests/behaviour/test_chain_hooks_hardening.py#test_the_run_names_its_default_round_count_and_the_follow_up_file` | It held the run's bound on rounds. The same case pins the new second paragraph of *The run* and `follow-up.md`, and stays the paragraph's `check:` target |
| The one-review assertions | `tests/behaviour/test_waiver_decided_at_start.py#test_the_review_bullet_routes_by_what_the_item_needs` | They held where the one review weighs. The case keeps its other assertions and pins the bullet's two routes |
| The whole case | `tests/behaviour/test_waiver_decided_at_start.py#test_the_review_chain_leaves_the_counts_of_rounds_to_the_run` | It held that the weighing paragraph named its point for both routes. No weighing stands; the case of Scope item 1's paragraph holds what replaces it |
| "An item given one review takes the default of three" | `tests/behaviour/test_waiver_decided_at_start.py#test_a_route_is_raised_to_a_crafter_or_the_full_default` | It held the raise from one review. The case keeps the `crafter` raise and the sentence that no route is lowered |
| "one review or `straight to the PR`" and "raised to the default of three, or kept" | `tests/behaviour/test_waiver_decided_at_start.py#test_a_route_of_fewer_rounds_is_read_against_the_removes_before_a_round` | They held the reading for both routes. The case pins the same reading of a `straight to the PR` route |
| "never rung 4 and never a fix" | `tests/text/test_review_axes.py#test_the_orchestrator_stops_the_fixes_at_a_chains_third_finding` | It held the stop's homes. The case pins "never a fix" and the rest as it does today |

Framed 2026-12-21 by framer, before the build.
