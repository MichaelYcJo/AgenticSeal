# Implementation Plan: a should is deferred unless its fix is small

## Technical context

The tree as read at `952dcb9ba`.

- `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*: the home of the new rule and of every paragraph it replaces (G2, G3).
- `skills/code-review/scripts/chain_check.py#records` and `lib/small_change.py`: what reads a fix after the last round, unchanged (G1).
- `docs/running/the-run.md` *The run*, `docs/forms/the-round-record.md` *The round record*, `docs/README.md`: the policy the operations of `## Rule changes` change.
- `skills/implement/agentic-route.md` *Under agentic*, `skills/implement/frame-reading.md`, `skills/verify/orchestration.md`, `skills/implement/before-the-preflight.md`, `templates/records/sdd-plan.md`, `skills/code-review/SKILL.md`, `agents/proofer.md`, `README.md`, `README.ko.md`: the other statements of the old rule (*Scope* items 2 to 6).
- The probe's blob in the clone's object store (G7).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. A `should` is deferred to an issue unless its fix is one the core's row gives to the inspector; the orchestrator judges that before the fix, `lib/small_change.py` reads the count after it, and the inspector confirms each close | A fix the orchestrator judged small reads as not small after the commit, and a round runs to read it | chosen: no round is spawned for a `should`, and the invariant's own round catches a misjudgment, so the core's row needs no exception (*Scope* item 1) |
| A2. Only a `must` buys a round, and a `should` is fixed with no reader (direction E as written) | A fix after the last round that no round and no inspector reads | rejected: it breaks *No fix that no round reads*, as the owner's decision on #2064 states |
| A3. `agentic close` refuses a `fixed` `should` whose tail is not small | The refusal comes after the commit, so the commit stands and a round is still owed | rejected: the chain check already owes that round (G1), and no record shows a fix the new refusal would have caught |
| A4. Keep the rule: a `should` buys a round unless the orchestrator stops | 21 of 32 rounds after a first here and 93 of 184 in Owlery stood only for a `should` (G7); #2065 and #2066 each ran a second round for that alone (G6) | rejected: the record the issue names |
| A5. In a round with an open `must`, a `should` judged small rides in the `must`'s fix pass | A small fix widens the verifying round the `must` already owes | chosen: it buys no round, and the bound is the one of a `should` alone, as the issue's item 2 asks |
| A6. Any `should` rides in a `must`'s fix pass, whatever its size | 57 `should` findings were defects an earlier fix of their own work item made (G7), and a larger fix gives its verifying round more to find | rejected: the issue's item 2 bounds every `should` fix |
| A7. Every `should` of a round with an open `must` is deferred | A small fix is deferred beside a `must` and fixed alone, for no round saved | rejected |
| A8. The orchestrator commits a `should`'s fix only where the tail stays small with it, and undoes an edit that would pass the bound before any commit | A count read by hand differs from the reader's, and a round runs (A1) | chosen: nothing is committed that the rule then has to take out |
| A9. Commit the fix, and revert it where the check reads the tail as not small | The revert is a commit of the tail too, so the count only grows and a round is still owed (G1) | rejected |
| A10. Remove the row that judges the run excessive, the weighing of whether the rounds still pay, the default of three and the one review | A must loop has no point of weighing | chosen: a `must` kept its fix pass and round after any stop, so the weighing never decided a `must`'s round, and with A1 it decides no `should`'s either (G4). The routes of a regression and the signals stay |
| A11. Keep the weighing and the one review, and remove only the row that judges the run excessive | The weighing decides nothing, and "when the orchestrator stops, every finding takes a home" reads, without that row, as leave to defer a `must` | rejected: the premise that keeps the structure, a choice left to weigh, does not hold (G4) |
| A12. A `should` not fixed takes rung 2 or 3, and rung 4 goes | A repository with no tracker and no one to name has no home | chosen: rung 3 is an `agentory/follow-up.md` row where there is no tracker, and the issue's item 2 sends the deferral to an issue; no finding reaches rung 4 (G8) |
| A13. A `should` with a `regression:` line takes the same rule, and only a `must` goes to the framer | A frame defect shown by a `should` waits for its issue | chosen: a reframe buys rounds, and G2's paragraph already refused the framer to every regression but a `must` |
| A14. The probe is recovered from its blob and trimmed: no join of judgments, the window as arguments | The blob is pruned before the build | chosen: the code already reproduces #2064's figures at HEAD (G7). Where the blob is gone, the build writes the probe from the method of #2064's first comment, and the phase record says so |
| A15. The rule stands in `skills/code-review/orchestration.md`, and `docs/running/the-run.md` cites it | A reader of *The run* finds the rule one citation away | chosen: the chain stop and the verifying round's rules stand there, and *The run* already cites that section for the routes |
| A16. Further places outside the policy root that state the old rule | A place the search did not print keeps the old rule | left to the build: phase 1's search is a sample (G10), so the proofer reads each further place the build finds in `trail/phases/phase-1.md` under `## What this phase found` |
| A17. At rung 3, one new `from-review` issue holds the `should` findings one round defers, each a numbered item, and each close names it | One issue mixes grounds that are fixed at different times, so it stays open until its last item is done | chosen: the orchestrator's reading at the spawn proposed it. #2065's and #2066's first rounds held two and three `should` findings, so one issue a finding opens about that many a work item, each with its own triage, title and milestone. Several closes may name one issue (G13) |
| A18. One new issue for each deferred `should` | The owner's backlog grows by every deferred finding of every round | rejected: A17 |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A `should` closes deferred to an issue unless its fix is small enough for the inspector to read, and the weighing of whether the rounds still pay goes. *Scope* items 1 to 6; operations 1 to 7 of `## Rule changes` | `bin/test tests/text tests/behaviour -q`; `bin/test tests/skills/test_close_blocks.py tests/skills/test_chain_check.py -q`; `bin/agentic rules --check`; the search in the form of `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*, with `-P -e 'run excessive' -e 'one review' -e 'default of three' -e 'three finding rounds' -e 'stop paying' -e 'say why not' -e 'rung 4'` over `-- . ':!agentory/threads' ':!docs/experiments'`, against `frame/keep-1.txt`. Done when 1: before the merge, a case reading *Scope* item 1's paragraph in the tree, and `skills/core/SKILL.md` unchanged in the diff. The run on the real path is the orchestrator's: its closes of this work item's own rounds under the branch's text. Where no round of this item raises a `should`, the promise is first applied by the first run under the release, and the owner's reading after it (Done when 2) shows it | b0cdfef71 |
| 2 | nothing | The probe that sorts why each review round stands, kept in the tree with the baseline it prints. *Scope* item 7; H1 | `bin/test tests/docs/test_2026_12_21_were_the_should_rounds_worth_their_cost_probe.py -q`; `bin/test tests/text tests/behaviour -q`; `bin/agentic layout --check tests`. On the real path: H1's command over this repository's clone and Owlery's at the default window, printing G7's figures, which the experiment's record states. The reading after the release is a later act, the owner's | 6452548cf |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2067, CI is the broad run's evidence (its issue read 2026-12-21; its frame not committed) | `skills/verify/orchestration.md` *The broad gate*, whose firing paragraph #2067's item 2 rewrites and whose clause on three finding rounds this item removes; `README.md` and `README.ko.md` *The review chain*, whose paragraph on the broad gate follows the sentence this item rewrites; `skills/implement/before-the-preflight.md`, whose memo cell names "before the broad run" | #2067 | #2064's decision orders #2067 third and this item fourth. Both rewrite sentences in place, so the later item merges the release branch and keeps each. Where #2067's pull request has not merged when this item is cleared, as its ruleset change waits on the owner, this item merges first and #2067 keeps its sentences in the merge |

## Operational impact

A run built on this release fixes a `should` only where its fix is small, and opens an issue, or comments on one that owns the ground, for every other. The person sees those issues where they saw a second round before.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | What did the reading of the frame against the issue propose? 1 proposal: 1 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back committed at `832795631`, and this commit holds the fold. The proposal: the `should` findings one round defers at rung 3 go to one new `from-review` issue for that round, each a numbered item, so a run opens one issue a round and not one a finding; the framer agreed and added G13, that several closes naming one home read as one does. The issue's *Asked* items 1 to 4 and *Done when* item 1 stand in phase 1, *Done when* item 2's probe in phase 2 and its reading after the release. `## Removes` removes rules and cases that held the old weighing, so the route takes the review chain. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-21 | Does a round 2 run after round 1? No. | Round 1 raised three `should` findings and no `must`. Under the rule this branch sets, the two whose fixes are not small closed `deferred #2074` before any fix, one `from-review` issue for the round, and the third was fixed by the orchestrator after the round as one counted path, which the chain check reads as small by count and owing the inspector's confirmation; no round stands to read a `should`'s fix. | `skills/code-review/orchestration.md`, the paragraph opening **A `should` is deferred unless its fix is small**, at HEAD |
| 2026-12-21 | Which prefix the pull request's title takes: `feat:`. | The change alters when the orchestrator fixes a finding and when a round runs, which is what an agent does, whatever the issue's `refactor:` title. | `skills/commit-pr-convention/SKILL.md` |
