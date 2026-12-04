# Review round 2: 1796353310-a-finding-chain-stops-the-fixes-at-its-third

```iadd
target: a130d7dd1, fixes 2bd5531f4..a130d7dd1
```

This is a verifying round. Its range runs from round 1's target to `a130d7dd1` and holds four commits, with no merge of the base:

- `63a47cb2a` commits round 1's record. Its only change since this round wrote it is the close block `a130d7dd1` appended.
- `b02e02dbf` is the framer's fold of S6 and *Scope* item 4.
- `23681e418` is the fix in `tests/skills/test_chain_check.py`.
- `a130d7dd1` holds the close block and the phase record's corrections.

The round worked in a fresh `git clone --no-local` at `a130d7dd1`. It carried two facts from round 1, coordinates and no verdicts. The first is that `chain_check.py#finding_of` drops a finding whose blocks it refused. The second is that `three_rounds` builds the entry-point records. Every verdict below was reached again at this target.

## Findings

## Confirmations

```iadd
confirms: round-1#1
```
What holds: S6's refused finding is now held by a case that can fail. `23681e418` applies round 1's paste-ready fix as written. `three_rounds` (`tests/skills/test_chain_check.py:6187`) gains the `refused` branch. Round 3's finding there carries `reopens: round-2#1` and a second finding block. `test_chain_notice_prints_no_notice_for_a_finding_the_reader_refused` (`tests/skills/test_chain_check.py:6486`) asserts that no notice prints and that the run exits 1.

Executed: the four `test_chain_notice_*` cases pass at the target. With `if errors:` in `finding_of` changed to `if errors and not finds:`, the mutant the close names, the new case fails. Its failing line is the notice `` `round-3#1` a chain of findings joined by reopens: or recurs: lines has reached its third finding: `round-1#1`, `round-2#1`, `round-3#1` ``, the guard it names, and the other three cases stay green. The file was restored afterwards.

The probe round 1's `evidence:` line ran was its second-block case. This round re-ran that case as the committed test, which builds the same record.

Read: the class the `answer:` claims. `lib/finding_chain.py#notices` has one caller, `records` at `skills/code-review/scripts/chain_check.py:1671`, and the reader hands it no refused finding. So the entry point is the one place where a refused finding could reach a chain. The fix replaced no mechanism and is not a race, and no finding carried a `recurs:` line. So *A close is confirmed only where the fix covered its class* owes no further list.

What matched: the fold `b02e02dbf`, a record a later step acts on, read against the target. S6's *Verifiable how* cell now names the module's cases for the `regression:` line and for a line naming no finding. These are `test_refuses_a_regression_line_as_a_join` and `test_refuses_a_reference_to_a_finding_no_record_holds` in `tests/lib/test_finding_chain.py`. It names the new entry-point case for the refused finding, and S2's entry-point case for the `confirms:` line. *Scope* item 4's two bullets name the same cases, and each one exists at the target. Read.

What matched: the new case against its group. The other entry-point cases cover the notice at three findings, its absence at two, and its absence without `--worktree`. A refused finding is a different input from all three, and `bin/agentic layout --check` exited 0. `uvx ruff check` and `uvx ruff format --check` pass on `tests/skills/test_chain_check.py`. Executed.

What matched: the corrections `a130d7dd1` made to `trail/phases/phase-1.md` lines 19 and 24. They now say what round 1 ran. The phase record is no record a later step acts on, so this is read for completeness alone. `gaps.md` is unchanged, and that agrees with the close, since it held neither sentence. Read.

The round leaves nothing open. What comes due next, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, is the orchestrator's: its runs on the real path, then its broad run, then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck at the target | `agentory/threads/1796353310-a-finding-chain-stops-the-fixes-at-its-third/gaps.md` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S7 on the real path | `skills/code-review/orchestration.md:272-299` | the orchestrator, at the next run that meets a chain, as the `gaps.md` row states |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py -q -p no:xdist -k chain_notice`, at the target | 4 passed |
| the same command, with `if errors:` in `chain_check.py#finding_of` changed to `if errors and not finds:` | 1 failed (`..._a_finding_the_reader_refused`), on the notice at `round-3.md:9` naming `round-1#1`, `round-2#1` and `round-3#1`; 3 passed |
