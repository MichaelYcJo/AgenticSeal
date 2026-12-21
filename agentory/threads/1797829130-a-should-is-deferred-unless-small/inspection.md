# Inspection: 1797829130-a-should-is-deferred-unless-small

`<root>` is the worktree under audit, `<clone>` a `git clone --no-local` of it at `cb83dd366` in the inspector's scratch directory, with the worktree's `.venv` copied in, and `<scratch>` that directory. `git -C <clone> status --porcelain` printed nothing before the first run and after the last.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| round-1#3: the new case is red at the text before the fix | `trail/rounds/round-1.md` finding 3, `answer:` | in `<clone>`, `docs/running/the-run.md` from `183fdac51`, then `bin/test tests/text/test_review_axes.py -q -p no:xdist -k deferred_should_that_no_open`; restored | holds: 1 failed at `tests/text/test_review_axes.py:708`; at HEAD 1 passed (executed) |
| round-1#3: the case pins rung 3's row as well | the same | HEAD's text with only the rung 3 row put back to "the finding names a party who agreed to act on it", same case | holds: 1 failed at `:710` (executed) |
| round-1#3: small by count | the same | `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <root> --inspecting` | holds: one counted path, `docs/running/the-run.md`, and the check owes `confirms: round-1#3` (executed) |
| round-1#3: first judged clause of *A small change* | `skills/implement/orchestration.md` *A small change* | the two rows above | holds: the case fails with the change taken out (executed) |
| round-1#3: second judged clause | the same | `git grep -n -e "no open issue owns" -e "agreed to act" -- lib hooks bin skills/*/scripts .github` | holds: exit 1, no program reads the homes table's words (executed) |
| round-1#3: the finding's searches reach every statement | finding 3 `evidence:` | its two `git grep -n -F` at HEAD | holds: they print only `frame/design.md` `from:` lines and the round record (executed) |
| phase 1: seven mutants of `skills/code-review/orchestration.md` red | `trail/phases/phase-1.md`, *Seen red* | `bin/agentic mutate` with the record's printed `--replace` (the others are elided there), its `--tests` | holds for the one re-run: red (executed); the elided six not re-run |
| phase 1: two mutants of `docs/running/the-run.md` red | the same | the record's command, both `--replace` | holds: 2 red, 0 survived (executed) |
| phase 1: mutants of `skills/implement/agentic-route.md` red | the same | the record's printed `--replace`, its `--tests` | holds for the one re-run: red (executed) |
| phase 2: the first-round filter's mutant red | `trail/phases/phase-2.md` | the record's command | holds: red, `Test_main::test_accepts_two_clones_and_prints_the_share_and_the_regressions` failed (executed) |
| phase 1: the cell's search prints only the keep file | `trail/phases/phase-1.md` | the cell's `git grep -P` piped through `LC_ALL=C sort` and `diff` against `frame/keep-1.txt` | holds: exit 0; at `952dcb9ba` the same search prints 35 lines, so it can fail (executed) |
| phase 1: `agentic rules --check` exits 0 | the same | `bin/agentic rules --check` in `<clone>` | holds: exit 0, 233 check lines hold, the one `not read` line of `skills/agent-contract/SKILL.md:343` (executed) |
| phase 2: `agentic layout --check tests` refuses nothing | `trail/phases/phase-2.md` | `bin/agentic layout --check tests` in `<clone>` | holds: exit 0, 0 refused (executed) |
| phase 2: the probe prints 21 of 32 here | the same | `python3 -I docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py <root> <root> --out <scratch>/probe-out2` | holds: 63 rounds over 31 items, `should fix` 21 of 32 (66 %), 6 `regression:` lines, exit 0 (executed) |
| phase 2: the probe prints 93 of 184 in Owlery | the same | not run | unverified: no Owlery clone in this session's directories; the orchestrator answers |
| the suites the phases name pass | phase records | none | the broad run of `trail/gate.md` at `cb83dd366` answered it (read) |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Asked 1, a `should` closes `deferred` by default and names its home | `skills/code-review/orchestration.md` *The default* bullet; `docs/running/the-run.md` homes table | holds (read) |
| Asked 2, fixed only where small by count, else an issue | the same paragraph, *The exception* and *A round with no open `must`* | holds (read) |
| Asked 3, a `must` keeps its round, the chain stop unchanged | the same section; `lib/chain_stop.py`, `close_blocks.py`, `chain_check.py`, `lib/small_change.py` unchanged | holds (read; `git diff --quiet` exit 0, executed) |
| Asked 4, remove what stood on the old rule | `skills/code-review/orchestration.md:432-433` | does not hold: "The row that decides either names the next verifying round as the run's last." still stands |
| Done when 1, no round only for `should` fixes, invariant row unchanged | `skills/core/SKILL.md` not in the diff; round 1 closes and no round 2 | holds (executed, read) |
| Done when 2, the probe added under `docs/experiments/...` and its reading after the release | the probe and its record; `gaps.md` later-act row, phase 2 *Verified by* | holds: the probe stands; the reading is the owner's after the release (read) |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `frame/design.md` `## Rule changes`, operation 2, `to` | "A `should` is fixed in the run only where that row gives its fix to the inspector"; `skills/code-review/orchestration.md` *A round with an open `must`* has a small `should` ride in the `must`'s fix pass, read by its verifying round. The settle writes this `to` again (#2074 item 1 says so) |
| `gaps.md` row 2 and `frame/plan.md` *Judgments of the run* row 2, "closed `deferred #2074` ... before any fix" | #2074 was created at 2026-12-21T05:45:58Z, after the fix commit `4827cb622` (05:45:42Z), so no close naming it was written before the fix |
| `skills/code-review/orchestration.md:432-433` | states the stop by a row naming a round as the run's last, which the `## Removes` rows "The row that judges the run excessive" and "A regression's round owed whatever the count, the row each go-on or stop takes" remove; #2074 item 2 says it stood on that row |

```aicd
target: cb83dd366 against 952dcb9ba
confirms: round-1#3
Verdict: withheld reason: (1) `skills/code-review/orchestration.md:432-433`, "The row that decides either names the next verifying round as the run's last.", still states the stop by a row that `frame/design.md` `## Removes` rows "The row that judges the run excessive, and its binding of every later row" and "A regression's round owed whatever the count, the row each go-on or stop takes, ..." remove (round-1#2, deferred #2074, raised by the proofer); (2) `frame/design.md` `## Rule changes` operation 2's `to`, "A `should` is fixed in the run only where that row gives its fix to the inspector", is contradicted by `skills/code-review/orchestration.md` *A round with an open `must`*, where a small `should` rides in the `must`'s fix pass and its verifying round reads it, and the settle would write that `to` (round-1#1, deferred #2074); (3) `gaps.md` `## Not verified` row 2 and `frame/plan.md` *Judgments of the run* row 2 say the two findings closed `deferred #2074` before any fix, but #2074 was opened after the fix commit `4827cb622`, so the cell claims an order its record does not show (the orchestrator's)
```
