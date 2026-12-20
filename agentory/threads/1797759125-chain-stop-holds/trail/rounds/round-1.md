# Review round 1: 1797759125-chain-stop-holds

```aicd
target: 75f6bc24f against 27cbc1432
```

`<scratch>` below is this round's scratch directory, `<scratchpad>/1797759125-chain-stop-holds/round-1/`. `<clone>` is `<scratch>/clone`, a `git clone --no-local` of the repository checked out at `75f6bc24f`. `<item>` is `1797726828-closed-row-from-its-run`, #2053's work item. A replay copy is a directory under `<scratch>` that holds `<item>/trail/rounds/round-1.md`, `round-2.md` and `round-3.md` and `<item>/frame/plan.md`, each written by `git show 27cbc1432:agentory/threads/<item>/<path>`. In each copy, the close block of round 3's finding 1 was taken out with the `Edit` tool, so that finding is open as the proofer left it. `<scratch>/replay/fixed.md` holds one block, `closes: 1` with `verdict: fixed 4930d9504`. `<scratch>/replay/deferred.md` holds one block, `closes: 1` with `verdict: deferred #2056`.

This is the work item's first round, so no earlier round's fact was carried.

## Findings

### 1. The plan's failure direction says `agentic close` places the block wherever it could not read a row, and it refuses the close where the plan's table cannot be read

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797759125-chain-stop-holds/frame/plan.md:60`
evidence: executed `cd <scratch>/replay2 && python3 <clone>/skills/implement/scripts/close_blocks.py <item>/trail/rounds/round-3.md ../replay/deferred.md` (exit 1); read `lib/chain_stop.py:181-186`, `skills/implement/scripts/close_blocks.py:229-237`, `agentory/threads/1797759125-chain-stop-holds/frame/design.md` S11
```

Why it matters: `frame/plan.md` *Operational impact* holds the failure direction, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a gate, and `agentic pr-body` copies it into the pull request body. The person who merges reads it to weigh where the new refusal can be wrong. The paragraph's last sentence reads: "So the command refuses only on the two severity words the form gives, on `reopens:` and `recurs:` lines the record's reader returned, and on a row in one of two openings, and it places the block wherever it could not read one of them." Its sentence before it gives a wrong deny one repair: "A wrong deny holds one close until the orchestrator writes a row of the plan".

The code does the opposite for the plan. Where `frame/plan.md` exists and its *Judgments of the run* cannot be read, `close_blocks.py#_plan` returns a `Plan` with no rows and a reason (`close_blocks.py:229-237`). `chain_stop.py#judge` then refuses each `deferred` or `rejected` close of a bound finding with `ROW_UNREAD` (`chain_stop.py:181-186`). It does so even where a stop row stands above the row that stopped the reader. That case was run. In the replay copy `<scratch>/replay2`, the copy's plan held the stop row ``Which chain of findings stops the fixes: `round-3#1`, ...`` and, below it, one row with a cell missing. The `deferred #2056` block exited 1, and the line ended "the plan's *Judgments of the run* was not read: has a `Date | Judgment | Grounds | Judged against` table that stops at `| 2026-12-20 | a later row written with one cell short | g |` ...". S11 of `frame/design.md` asks for this deny, and `tests/skills/test_close_blocks.py#test_refuses_a_close_where_the_plans_section_is_not_read` pins it, so the code is right and the sentence is wrong. Here the repair is to fix the plan's table or heading, and writing a row repairs nothing. A reader who takes the sentence as written expects every unread input to let the close through. That reader does not weigh this deny when merging, and does not know the repair when the deny fires.

The other statements of the failure direction were listed with `git grep -n -F 'wherever it could not read' -- agentory/threads/1797759125-chain-stop-holds docs skills lib CONTRIBUTING.md` at the target. It prints `frame/plan.md:60` alone. That search uses the sentence's own words, so it is a sample. `changelog.md` says the command "refuses nothing" on a severity word, a restart row or a record of the directory it cannot read, and holds no claim about the plan, so it stands.

```markdown
So the command refuses only on the two severity words the form gives, on `reopens:` and `recurs:` lines the record's reader returned, and on a row in one of two openings. It places the block where it could not read a severity word or a record of the directory. A plan that is there but whose *Judgments of the run* it cannot read holds no stop row, so it refuses a `deferred` or `rejected` close of a bound finding, naming why the section was not read (S11). The repair there is the plan's heading or table, not a new row.
```

```aicd
verdict: fixed 758a1716f
answer: The paragraph's last sentence now reads as the round's paste-ready text gives it: the command places the block where it could not read a severity word or a record of the directory, and a plan that is there but whose *Judgments of the run* it cannot read holds no stop row, so a `deferred` or `rejected` close of a bound finding is refused, naming why the section was not read (S11), with the plan's heading or table as the repair. The finding's search `git grep -n -F 'wherever it could not read' -- agentory/threads/1797759125-chain-stop-holds docs skills lib CONTRIBUTING.md`, run again at `758a1716f`, prints no line. The decision stands as a correction row placed by `agentic correct` and committed in `11345fb59`. The same commit's second correction row answers the round's two nits: *Scope* item 1 and the third operation's `to` now say the command reads the records and the plan and hands them to `lib/chain_stop.py`, which reads no file, and `docs/running/what-a-script-gates.md` *The checks* holds the rewritten `to`. `bin/test tests/text tests/skills/test_close_blocks.py tests/lib/test_chain_stop.py -q` passed 820 at `758a1716f`, and `uvx ruff check .` and `bin/agentic rules --check` exited 0.
location: `agentory/threads/1797759125-chain-stop-holds/frame/plan.md`, `agentory/threads/1797759125-chain-stop-holds/frame/design.md`, `docs/running/what-a-script-gates.md`
```

## Confirmations

What matched: whether the change does what #2056 asks. Asked item 1 is the orchestrator's comment on the issue, which `gh issue view 2056 --json comments` shows holding G2 to G5 and the four probes (read). For asked items 2 and 3, `skills/code-review/orchestration.md:364-410` says that `agentic close` holds the stop. The same paragraph says that the stop binds a fix whoever makes it, the orchestrator's own fix and its edits outside a fix pass among them (read). For *Done when* item 2, `<clone>`'s `close_blocks.py` was replayed on #2053's records as its round 3 left them. A `fixed` block for `round-3#1` exited 1 and named the chain `round-1#1`, `round-2#1`, `round-3#1`. A `deferred #2056` block exited 1 and named the stop row's opening. After a stop row was added to the copy's plan, the `fixed` block still exited 1, and the `deferred` block exited 0 and was placed (executed, `## Probes` rows 1 to 4). For *Done when* item 3, `git grep -n "rung 2 or rung 3" -- docs` at the target prints no line (executed). `docs/running/the-run.md:27-33` now cites the paragraph in place of stating the home.

What matched: whether what worked before still works. The new read stands behind `if asked:` (`close_blocks.py:310`), so a closes file the command refuses before that point reads no other file. `chain_stop.judge` returns before it asks for the plan wherever no chain of three findings stands, or where the record is below the stop round (`chain_stop.py:153-154`). So a work item with no such chain meets the command as before the change. A `must` is never bound (`chain_stop.py:166-167`). The record is still replaced whole through `_replace`, and the new read writes nothing (read). The pull request check and the preflight read nothing new: `chain_check.py` is unchanged in the diff (executed, `git diff --stat 27cbc1432 75f6bc24f`).

What matched: whether the tests protect the change, with the seams the diff touches broken. The round broke three seams in `<clone>` with the `Edit` tool and restored each one after its run. The first dropped the refusals `_stop` returns from `place`, so the judgment no longer reached the command's exit code. The second handed the judgment the `Grounds` cell of each plan row in place of the `Judgment` cell, which is the seam into `settle.py#plan_rows`. The third left one record of the directory out of the rounds handed to the judgment, which is the seam into `chain_check.py#round_of`. Each break failed cases of `tests/skills/test_close_blocks.py`: 12, 5 and 14 cases (executed, `## Probes` rows 5 to 7). `agentic layout --pairs` names no pair in `tests/lib/test_chain_stop.py` or `tests/skills/test_close_blocks.py` (executed).

## Nits

| What differs | Location |
|---|---|
| *Scope* item 1 says `lib/chain_stop.py` "reads the chain through `lib/finding_chain.py` and the records through `chain_check.py`'s reader". The build's module reads no file. `close_blocks.py#_rounds` lists the directory and reads each record through `chain_check.py#round_of`, and `close_blocks.py#_plan` reads the plan through `skills/settle/scripts/settle.py#plan_rows`. Both hand what they read to `chain_stop.judge`. The judgment stays in its own module, the reads are the command's wiring, and no output changes. | `agentory/threads/1797759125-chain-stop-holds/frame/design.md` *Scope* |
| The third operation's `to` says the command reads the other `round-<N>.md` files, their lines, the severity word and the plan's `Judgment` cells "through `lib/chain_stop.py`". The build reads them in `close_blocks.py`, through `chain_check.py`'s round reader and `settle.py#plan_rows`, and does not name `plan_rows`. The same words stand in the `agentic close` row of `docs/running/what-a-script-gates.md` *The checks*, where the operation put them. The phase record names this departure, and no output changes. | `agentory/threads/1797759125-chain-stop-holds/frame/design.md` *Rule changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the target, labelled `unverified` (contract rule 2). The round ran only its breaks and probes. | `agentory/threads/1797759125-chain-stop-holds/gaps.md` *Not verified* | the orchestrator, by its broad run of the `Broad gate` key |
| The cases of `tests/skills/test_close_blocks.py` and `tests/lib/test_chain_stop.py` on Windows, including the listing case that compares a `PermissionError` line. The round ran on macOS. | `agentory/threads/1797759125-chain-stop-holds/gaps.md` *Not verified* | the pull request checks, the `windows-latest` legs of `.github/workflows/test.yml` |

## Probes

| Command | Result |
|---|---|
| `cd <scratch>/replay && python3 <clone>/skills/implement/scripts/close_blocks.py <item>/trail/rounds/round-3.md fixed.md` | exit 1; one line names `round-3#1`, the chain `round-1#1`, `round-2#1`, `round-3#1`, `deferred #<N>` and the reverting commit |
| `cd <scratch>/replay && python3 <clone>/skills/implement/scripts/close_blocks.py <item>/trail/rounds/round-3.md deferred.md`, with no stop row in the copy's plan | exit 1; one line names the opening `Which chain of findings stops the fixes:` and `round-3#1` |
| the `fixed.md` run again, after a row ``Which chain of findings stops the fixes: `round-3#1`, ...`` was appended to the copy's plan | exit 1, the same line as row 1 |
| the `deferred.md` run again, with that row standing | exit 0; `placed 1 close block`, and the record holds `verdict: deferred #2056` |
| `cd <scratch>/replay2 && python3 <clone>/skills/implement/scripts/close_blocks.py <item>/trail/rounds/round-3.md ../replay/deferred.md`, with the stop row and, below it, a row one cell short in the copy's plan | exit 1; the stop-row refusal, ending "the plan's *Judgments of the run* was not read: has a ... table that stops at ..." (finding 1) |
| `bin/test tests/skills/test_close_blocks.py -q` in `<clone>`, with `refusals += stopped` taken out of `close_blocks.py#place` | 12 failed, 42 passed; every failure is a `Test__stop` case that asserts a refusal |
| the same command, with `_plan` handing each row's `Grounds` cell in place of its `Judgment` cell | 5 failed, 49 passed: the two `once_the_stop_row_stands` cases, the restart-row case, the later-round case and the case of a row that opens like a stop row |
| the same command, with `_rounds` leaving `round-2.md` out of the rounds it lists | 14 failed, 40 passed |
| `bin/agentic layout --pairs` in `<clone>` | exit 0; no pair names `test_chain_stop.py`, `test_close_blocks.py` or `test_the_stop_at_a_chains_third_finding_holds.py` |
| `git grep -n "rung 2 or rung 3" -- docs` in `<clone>` | no line, exit 1 |
