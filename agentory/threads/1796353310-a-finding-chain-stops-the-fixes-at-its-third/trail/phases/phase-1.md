# Phase 1: 1796353310-a-finding-chain-stops-the-fixes-at-its-third

## What this phase found

**The frame held.** Each coordinate the build met stood as `frame/design.md` *Grounding* states it: `chain_check.py#records` reads each record through `round_of`, `Finding` carries `reopens`, `recurs` and `heading_line`, and `lib/` modules are loaded by `sibling.load`. No `chosen` row or handover was kept differently, and no gap of the frame was filled. The notice message of H1 is built exactly as H1's order gives it.

**Choices taken from the `left to the build` rows.**

- L1. `lib/finding_chain.py` holds two public functions, `chains(rounds)` and `notices(rounds)`, and the constant `REACHED`, which is H1's words. `THIRD` is the length at which a chain is named. The message is `` `round-N#n` `` then a space, `REACHED`, `: `, then the chain's findings joined by `, `. The module is handed the `Round` and `Finding` tuples `chain_check.py` already builds, so it imports nothing.
- L2. The row of signals gains the entry "a chain of findings joined by `reopens:` or `recurs:` lines reaches its third finding, which stops the fixes with no weighing", citing the new paragraph by its bold opening. The paragraph is *A chain of findings that reaches its third finding stops the fixes, and the orchestrator weighs nothing to stop them*, placed after the paragraph opening **A row that judges the run excessive binds every row after it**. `chain_check.py` run over this design reported no copy of a rule document's 15-word run.
- L3. Where the `reopens:` line and the `recurs:` line name chains of one length, the `reopens:` line's is taken, because a longer chain replaces the held one only where it is strictly longer. The tie has its own case.

**Further places (L4).** The search was `git grep -n -i 'not converging\|signals that the run\|a signal below\|judges the run excessive\|stop row\|cheapest home' -- ':!agentory/threads' ':!tests'` and `git grep -n -l 'reopens:' -- ':!agentory/threads' ':!tests'`, a sample of keywords. Each hit was read. Nothing outside the two files named under *Changed* needed a change.

- Changed: `skills/code-review/orchestration.md` (the row and the new paragraph), `skills/code-review/scripts/chain_check.py` (the records arm, its docstring's arm list and its `Order:` paragraph).
- Stands: `skills/code-review/orchestration.md` lines naming "the stop row" and the regression's route cite the paragraph opening **A row that judges the run excessive binds every row after it**, which stands as it was, and the new paragraph states its own homes as the one exception to that paragraph's rung 2, 3 or 4. `skills/implement/orchestration.md` *Doable within this pull request* cites the stop section for remaining items and states no home of its own. `skills/core/SKILL.md` names signals in general. `.github/scripts/finding_counts.py`, `lib/fields.py`, `skills/code-review/SKILL.md`, `docs/forms/the-round-record.md` and `docs/checks/the-pull-request-check.md` state the `reopens:` and `recurs:` lines' spelling or duty, which this work does not change.
- Under `docs/` (a gap only `## Rule changes` fills): `docs/running/the-run.md` *The run*, the paragraph opening **A leftover finding goes where somebody will act on it**, still says the cheapest home is the one to take. The operation of `## Rule changes` amends it at the settle, and the build did not edit it.

**What the module's cases do not hold.** S6 names a `confirms:` line and a finding the reader refused as joining nothing. `chain_check.py#round_of` hands the module neither, so the module has no input to which a case could give either, and the cases hold the joins the module does read to refuse: a `regression:` line, a reference to no finding and a reference to a round that is not an earlier one. The refused finding is held through the entry point instead, by `test_chain_notice_prints_no_notice_for_a_finding_the_reader_refused`, added in the fix pass for round 1.

**Seen red.**

- The module's cases: written before the module, failing at collection on the missing file.
- The entry-point cases (`tests/skills/test_chain_check.py#Test_records`, its `test_chain_notice_*` cases): written before the change to `chain_check.py`. Two failed against the old code, the one that expects the notice under `--worktree` and the one that expects it only there. The case for a finding reopened once passes against the old code, since no notice prints there at all. Round 1 ran two mutants of `chain_check.py` against it, the `WORKTREE` condition removed and the notices extended into `problems`, and the case stayed green under both. It goes red with `THIRD = 2` in `lib/finding_chain.py`, as the round ran it, so it pins the threshold through the entry point and nothing else.
- The case reading `skills/code-review/orchestration.md` (`tests/text/test_review_axes.py#test_the_orchestrator_stops_the_fixes_at_a_chains_third_finding`): written after the text it reads, which is out of order. It was shown red by `agentic mutate` over the committed file, with each fact it pins removed in turn: 7 mutants, 7 red.

**Mutation of `lib/finding_chain.py`.** The first run had 5 mutants, 3 red and 2 surviving. One survivor removed the `said[1] is None` guard, which changed no result because `ended` holds no key without a finding number, so the guard was removed from the code and the survivor is gone with it. The other, `n < here.number` read as `n <= here.number`, was a missing case: a finding naming an earlier finding of its own round. `test_refuses_a_reference_to_the_same_round` was added, and the mutant went red on it.

**A step that does not match its message.** The second commit, whose message is about `chain_check.py`, also carries the module's edit and the added case that the mutation run of the first commit asked for.

**The read of the range.** `agentic range` was run after the records were committed, and the account stands in the hand-back, as `skills/implement/SKILL.md` *The account of that read quotes its commands* asks of the crafter.
