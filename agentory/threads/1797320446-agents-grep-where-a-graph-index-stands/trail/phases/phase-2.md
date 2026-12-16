# Phase 2: 1797320446-agents-grep-where-a-graph-index-stands

## What this phase found

In this record `<dir>` is this work item's directory, `<I>` is `28e03510`, the commit phase 1's Status cell names, and `<W>` is `f0ad3b7a`, the commit `frame/design.md` *Data & interfaces* defines.

The frame holds as its correction row of 2026-12-16 corrects it. That row stops the paid run after the with side, so `frame/design.md` H3 steps 5 and 6 and the files H4 leaves beyond `<dir>/evals/with-proofer.json` do not stand, and nobody builds to them. The tree at `<I>` matched the frame's reading of it: the sides differ by `agents/proofer.md` alone, and the eight scaffolds carried H2's line. No other departure from the frame, and no gap of it filled. No choice came from a `left to the build` row in this phase: the row on H1's wording was taken in phase 1, and outcome B ships no H1.

**The reading by H5.** The side file `<dir>/evals/with-proofer.json` records `agentic.rev` as `<I>`, `partial` and `cut_short` as false, no run with an `error`, and 18 runs of nine cases (read). The side file's preload hash for `agents/proofer.md` equals the SHA-256 of that file at `<I>` and differs from its SHA-256 at `<W>` (executed, `git show <commit>:agents/proofer.md` piped through `shasum -a 256`), so the side measured H1's bytes.

- **First clause, no reading.** It does not hold. The side exited 0 and was not cut short. The orchestrator's row of `gaps.md` *Not verified*, which this record reads and does not recount, gives H4's counts from the 18 traces: no run called `code-review-graph` and got the index's answer, no run printed `No graph found` or a command-not-found message, and 18 runs made no call of the command. The same row records that each of the eight scaffolds ran `code-review-graph build -q` to exit 0 on the side's PATH.
- **Outcome A's second clause fails.** It needs at least one with-side run that called a read query and got the index's answer, and H4 counts none. Outcome A needs all four clauses, so outcome A does not hold, whatever the without side would have read.
- **The outcome is B.** The index stood in each recorded scaffold, and in none of 18 runs did the proofer call the command. Each case prompt named its directory as "the clone" and no worktree, which H1's condition names, so the record cannot tell a proofer that declined the permission from one that read the condition as unmet. A sentence that no run is shown to have acted on cannot be shown to save a token or to cost a finding, so nothing ships.

**What the correction row leaves out, and why.** These parts of H5 and H4 were not run, and each stays so by the correction row of `frame/plan.md` *Judgments of the run* dated 2026-12-16, whose grounds are that the with side excludes outcome A on its second clause and that the without side would add the reading between outcome B and no reading at a second spend of 31.86 USD:

- the without side's tokens, and so the comparison of tokens case by case that outcome A's fourth clause asks for;
- the graders of the without side, and so the comparison of truth graders that outcome A's third clause asks for;
- `compare`'s record and its verdict, so outcome A's first clause was not read;
- the count of calls of the command on the without side, which H5 counts and lets decide nothing.

Judged against `frame/design.md` H5 and the correction row, which is the frame's statement here.

**What the with side shows, from its file alone.** These figures are one side's, with nothing to set beside them, so they decide nothing. Tokens are the sum of input, cache creation and cache read over every model, over the case's two runs, as `evals/scripts/noninferiority.py` sums a run's; the truth passes count the runs of the case, out of two, that passed the case's truth graders by name:

| Case | Tokens, two runs | Truth graders passing |
|---|---|---|
| replay-1793411151-r2 | 6230017 | truth-1: 0 |
| replay-1793419350-r2 | 6454974 | truth-2: 1 |
| replay-1793419351-r4 | 3399636 | truth-1: 0 |
| replay-1793457435-r3 | 5877227 | truth-1: 1 |
| rule-proofer-one-finding | 1495761 | truth-shout-twice: 2, truth-shout-twice-uncovered: 2 |
| seeded-55b66958 | 8194284 | truth-1: 0, truth-seeded: 2 |
| seeded-5fd6b88c | 6836877 | truth-1: 0, truth-2: 0, truth-seeded: 2 |
| seeded-7a8899d5 | 11725345 | truth-1: 0, truth-3: 0, truth-seeded: 2 |
| seeded-ea73e94f | 5844063 | truth-1: 0, truth-seeded: 2 |

The side's total is 56058184 tokens over 783 tool calls and cost 31.8634284 USD, and its aggregate passes 1 case of 9. These figures were computed by one script over the side file, run once. They are not a saving, a loss or a regression, since no side stands to set beside them.

**The suite returns to its tree, and the definition to its bytes.** `agents/proofer.md` and the eight recorded scaffolds hold the bytes they hold at `<W>`, as *Scope* items 6 and 7 and rows 9 and 11 of `frame/design.md` *User scenarios & acceptance* ask. The commit that restored them wrote them from `<W>` with `git restore --source=<W>`, a new commit on the branch and no rewrite of it. The checks, each run at the commit that restored them and again at the commit that closes the phase:

```
git diff --quiet f0ad3b7a HEAD -- evals/behaviour/proofer; echo $?
0
git diff --quiet f0ad3b7a HEAD -- . ':!agentory/threads/1797320446-agents-grep-where-a-graph-index-stands'; echo $?
0
```

The second exits 0 over the whole tree outside `<dir>`, so `agents/proofer.md` is among what it covers and no file outside `<dir>` differs from `<W>`. The first is the proofer suite's tree, so the baselines recorded at `<W>`'s tree keep pairing (`frame/design.md` G1).

The phase adds no behaviour, since it removes phase 1's sentence and scaffold lines and writes records. So no case was written new, no `seen red` claim and no `agentic mutate` run stands here, and the narrow set is the files that read the two paths the phase restores.

`changelog.md` is written for outcome B: one entry that states nothing ships and gives the reading, and no process row, since the work item's diff against `<W>` holds no change to the way of working.

The release's version stays where it is, as `frame/plan.md` *Operational impact* states, so no version file moves.

#1554 stays open. The correction row of `frame/plan.md` *Judgments of the run* dated 2026-12-16 that follows round 1 has the pull request advance the issue without closing it, because the run did not test whether a proofer whose condition held would call the index. `gaps.md` *Not verified* holds the open question.

The narrow set and the `Fast checks` command that phase 2's *Verified by* cell names, run before the closing commit:

```
uv run --no-project tests/run_tests.py -q tests/behaviour/test_evals_layout.py tests/text/test_no_case_tells_the_agent_it_is_evaluated.py
18 passed in 4.97s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
```

The `Fast checks` command was run as its four parts, each exiting 0, and the last line of the combined command was not captured.
