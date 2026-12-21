# Inspection: 1797829130-a-should-is-deferred-unless-small

`<root>` is the worktree under audit, `<clone>` a `git clone --no-local` of it, at `448718deb` for the rows above the block at that commit and at `bfcb21e0d` for the run after it, in the inspector's scratch directory, with the worktree's `.venv` copied in, `<py>` that copy's interpreter called by its path in `<clone>`, and `<scratch>` that directory. `git -C <clone> status --porcelain` printed nothing before the first run and after the last. A round record was written after the block at `cb83dd366` (`c81145537`, `eabc52a35`, `d0b4b0035`, `432dcb81b`), and after the block at `448718deb` (`bfcb21e0d`, round 4), so each run audits as a first run does. `448718deb` rewraps one paragraph of `skills/code-review/SKILL.md` and changes no word (`git diff -w --word-diff=porcelain 432dcb81b 448718deb` printed no changed word). After `448718deb` the branch's own commits are `95572da5f` (closing records), `11af9f98c` (the repair: `docs/forms/the-round-record.md`, its pin, its operation in `frame/design.md`) and `bfcb21e0d` (round 4 and the *Judgments* row rewritten in place).

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| round-3#1: the case is red at the text before the fix | `trail/rounds/round-3.md` finding 1, `answer:` | in `<clone>`, `skills/code-review/SKILL.md` from `d0b4b0035`, then `<py> -m pytest tests/text/test_review_axes.py -q -p no:xdist -k a_should_is_deferred_unless`; restored from HEAD | holds: 1 failed at `tests/text/test_review_axes.py:714`; at HEAD `tests/text/test_review_axes.py` and `tests/behaviour/test_docs_line_wrap.py` 101 passed (executed) |
| round-3#1: small by count | the same | `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <root> --inspecting`; `git diff --numstat d0b4b0035..448718deb` | holds: one counted path, `skills/code-review/SKILL.md`, and the check owes `confirms: round-3#1` (executed) |
| round-3#1: first judged clause of *A small change* | `skills/implement/orchestration.md` *A small change* | the red row above | holds: the case fails with the change taken out (executed) |
| round-3#1: second judged clause | the same | `git grep -n -e 'Unless it leaves' -e 'wrong sentence an agent' -- lib hooks bin skills/*/scripts .github evals` | holds: exit 1, no program reads the sentence (executed) |
| round-3#1: the fix covers the class of its defect | contract rule 12; `skills/code-review/SKILL.md` *Earlier rounds* | ``git grep -n -e 'is `should`' -e 'are `should`' -e '`should` is a defect' -- . ':!agentory/threads' ':!docs/experiments'``, a sample | does not hold: `docs/forms/the-round-record.md:27-28` still reads "A wrong sentence an agent reads and acts on is `should`." with no condition, the sentence the fix qualified in *The record*, so the two texts still give a wrong sentence that leaves the issue unmet two grades (executed, at `448718deb`). At `bfcb21e0d` holds: `11af9f98c` grades the form's sentence as *The record* does; `git grep -n -i "wrong sentence" -- . ':!agentory/threads' ':!tests'` and ``git grep -n -e 'is `should`' -e 'is `must`' -- skills agents docs templates README.md README.ko.md ':!docs/experiments'`` print only the two qualified sentences, the form's summary at `:17` and `agents/framer.md:31`, a sample (executed); round 4 confirms the close |
| 11af9f98c: the form's new sentence is pinned | `trail/rounds/round-4.md` *Confirmations* | in `<clone>` at `bfcb21e0d`, `docs/forms/the-round-record.md` from `448718deb`, then the case above; restored from HEAD | holds: 1 failed at `tests/text/test_review_axes.py:719`; at HEAD `tests/text/test_review_axes.py` and `tests/behaviour/test_docs_line_wrap.py` 101 passed (executed) |
| 11af9f98c: the new operation of `## Rule changes` says what the document holds | `frame/design.md` `## Rule changes`, the operation on `docs/forms/the-round-record.md` | read its `to` against `docs/forms/the-round-record.md:27-30` | holds: the words agree, rewrapped (read) |
| round 4 owes nothing after it | `trail/rounds/round-4.md` | `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <root> --inspecting` | holds: no finding of round 4 and no confirmation owed; only `bfcb21e0d`, the work item's records, follows round 4's target (executed) |
| 3685857ea, a fix no round read: the probe's cases error at setup on a runner with no git identity, and the fix ends it | the commit's message; no finding names it | in `<clone>` at `3685857ea`, the case file run with no identity anywhere (the identity variables unset, `HOME` an empty directory of `<scratch>`, `GIT_CONFIG_SYSTEM` a file of `<scratch>` setting `user.useConfigOnly`), then the same with the case file from `bfcb21e0d`; restored from HEAD | holds: at `bfcb21e0d` 2 passed and 18 errors, each "Aborting commit due to empty commit message." from `commit -q --no-edit`, the pull request's failure; at HEAD 20 passed, and 20 passed with the session's own identity (executed) |
| 3685857ea: the counted clause and the two judged clauses of *A small change* | `skills/implement/orchestration.md` *A small change* | `git show --stat 3685857ea`; the row above; `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <root> --inspecting` | holds: it changes one test file and no other path, so no counted path; the case file is the change and the row above shows it failing with the change taken out; no program reads a format it changes; the check owes no round (executed). The added `assert "CONFLICT"` reads the merge's own output and writes nothing; `git -C <clone> status --porcelain` printed nothing after the runs (executed) |
| 3685857ea against the issue | issue #2068 *Done when* 2 | read | holds: the probe and its record are unchanged; the case file's cases are the ones phase 2 names (read) |
| phase 1: two mutants of `docs/running/the-run.md` red | `trail/phases/phase-1.md` *Seen red* | the record's `agentic mutate` with both `--replace`, its `--tests` run through `<py> -m pytest` | holds: 2 red, 0 survived (executed, at `432dcb81b`, whose `docs/` and tests `448718deb` leaves as they were) |
| phase 1: mutants of `skills/code-review/orchestration.md` red | the same | the record's printed `--replace`, its `--tests` | holds for the one re-run: red; the elided six not re-run (executed, at `432dcb81b`) |
| 34aef172d's close of round-2#1: the `must` clause and its condition are pinned | `trail/rounds/round-2.md` finding 1, `answer:` | `agentic mutate skills/code-review/SKILL.md` with two `--replace`, one dropping "a decision or" from the `must` clause, one turning "Unless it leaves" into "Where it leaves", `--tests` the case above | holds: 2 red, 0 survived (executed, at `432dcb81b`; both strings stand unwrapped at `448718deb`) |
| phase 1: the cell's search prints only the keep file | `trail/phases/phase-1.md` | the cell's `git grep -P` in `<clone>`, through `LC_ALL=C sort` and `diff` against `frame/keep-1.txt` | holds: exit 0; at `952dcb9ba` two of its patterns alone print 9 lines, so it can fail (executed) |
| `## Removes` rows "The row that judges the run excessive" and "A regression's round owed whatever the count": nothing of them stands | `frame/design.md` `## Removes`; the block at `cb83dd366`, reason (1) | ``git grep -n -e "run's last" -e 'whatever the count' -e 'names the next verifying round' -e 'go on or stop' -e 'go-on' -- . ':!agentory/threads' ':!docs/experiments'``, a sample | holds: the sentence of reason (1) is gone (`git diff cb83dd366..HEAD -- skills/code-review/orchestration.md`); each line printed is a merge's round or a rejection's round, which no row removes (executed) |
| phase 1: `agentic rules --check` exits 0 | `trail/phases/phase-1.md` | `bin/agentic rules --check` in `<clone>` | holds: exit 0, 233 check lines hold, the one `not read` line of `skills/agent-contract/SKILL.md:343` (executed) |
| phase 2: the probe's runs and mutant | `trail/phases/phase-2.md` | not re-run: no commit since `cb83dd366` touches the probe or its case file | carried from the block at `cb83dd366` (read) |
| the suites the phases name pass | phase records | none | the broad run of `trail/gate.md` at `448718deb` answered it, then the runs recorded there at `bfcb21e0d` and `3685857ea` (read) |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Asked 1, a `should` closes `deferred` by default and names its home | `skills/code-review/orchestration.md` *The default* bullet; `docs/running/the-run.md` homes table | holds (read) |
| Asked 2, fixed only where small by count, else an issue | the same paragraph, *The exception*, *A round with no open `must`* and *A round with an open `must`*; `docs/running/the-run.md:16-19`, `README.md:349-352`, `README.ko.md:348-351` | holds: the three restatements now name the ride beside an open `must` (read) |
| Asked 3, a `must` keeps its round, the chain stop unchanged | the same section; `skills/code-review/SKILL.md:373-375`; `git diff --stat 952dcb9ba..HEAD -- lib hooks bin skills/core skills/code-review/scripts skills/implement/scripts .github` | holds: empty diff (executed); a finding that leaves the issue unmet is graded `must` (read) |
| Asked 4, rewrite the deciding text and remove what stood on the old rule | `skills/code-review/orchestration.md` at the paragraph opening **Where the signal is one mechanism**; the keep-file search | holds: the sentence naming a round as the run's last is gone (executed) |
| Done when 1, no round only for `should` fixes, invariant row unchanged | `skills/core/SKILL.md` not in the diff; round 2 read a repair, round 3 a `must`'s fix | holds (executed, read) |
| Done when 2, the probe added under `docs/experiments/...`, its reading after the release | the probe and its record; `gaps.md` later-act row, phase 2 *Verified by* | holds: the probe stands; the reading is the owner's after the release (read) |
| `changelog.md` against HEAD and the issue | `changelog.md:7` and `:13` against the paragraph and *The record* | holds (read) |

No note.

```aicd
target: cb83dd366 against 952dcb9ba
confirms: round-1#3
Verdict: withheld reason: (1) `skills/code-review/orchestration.md:432-433`, "The row that decides either names the next verifying round as the run's last.", still states the stop by a row that `frame/design.md` `## Removes` rows "The row that judges the run excessive, and its binding of every later row" and "A regression's round owed whatever the count, the row each go-on or stop takes, ..." remove (round-1#2, deferred #2074, raised by the proofer); (2) `frame/design.md` `## Rule changes` operation 2's `to`, "A `should` is fixed in the run only where that row gives its fix to the inspector", is contradicted by `skills/code-review/orchestration.md` *A round with an open `must`*, where a small `should` rides in the `must`'s fix pass and its verifying round reads it, and the settle would write that `to` (round-1#1, deferred #2074); (3) `gaps.md` `## Not verified` row 2 and `frame/plan.md` *Judgments of the run* row 2 say the two findings closed `deferred #2074` before any fix, but #2074 was opened after the fix commit `4827cb622`, so the cell claims an order its record does not show (the orchestrator's)
```

```aicd
target: 448718deb against 952dcb9ba
Verdict: withheld reason: round-3#1, fixed `467720029` by the orchestrator: the close does not hold for the class of its defect, since `docs/forms/the-round-record.md:27-28` still reads "A wrong sentence an agent reads and acts on is `should`." with no condition, against the `must` clause of `skills/code-review/SKILL.md:373-375` for which the fix qualified *The record*'s same sentence, so a reader of the round record's form still grades a wrong sentence that leaves the issue unmet `should` (contract rule 12). The three reasons of the block at `cb83dd366` are met at HEAD
```

```aicd
target: bfcb21e0d against 952dcb9ba
Verdict: cleared
```

```aicd
target: 3685857ea against 952dcb9ba
Verdict: cleared
```
