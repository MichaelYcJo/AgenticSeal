# Review round 1: 1797469223-the-readers-take-the-aicd-spellings

```iadd
target: 836e5f1a against release/next
```

This round reviewed `76b971d2..836e5f1a` in a `git clone --no-local` of the repository at the branch's HEAD. It read issue #2017 through `gh issue view 2017` and `routing.md`, then the diff and the code it calls, before it opened any other record of the work item. No earlier round exists, so no fact was carried from one. `agentory/parity.json` is not declared.

How the readers were listed (contract rule 12). The list was built from what produces a reader, not from the frame's list. It came from four commands: `git grep -n -e 'Built-By' -e 'IADD-Routing' -e 'Seal-Routing'` over the code, `git grep -n -E 'Routing\b|trailers:'` over `hooks`, `lib`, `bin`, `skills/*/scripts` and `.github`, `git grep -n -i 'iadd'` over the code outside `tests/`, and `git grep -n -E 'OPENER|\.opens\b|walk\('`. The trailer readers are `chain_check.py#routing_trailers` and `no_item_commits.py#FORMAT`, and both now take `AICD-Routing`. Every block reader except two reaches the blocks through `lib/fields.py#read`. One exception is `checks_release.py#_last_run_block`, which now compares with `OPENERS`. The other is the eval graders' patterns in `evals/scripts/behaviour.py:83` and `evals/scripts/rule_cases.py:271` and `:1064`, which the owner's answer to Q2 leaves to step 2. Neither `IADD-Built-By` nor `AICD-Built-By` has a reader.

## Findings

### 1. The reader's openers are derived from the opener a command writes, so step 2's move of the writer takes `iadd` from the reader

```iadd
severity: should
kind: handover mismatch
location: `lib/fields.py:78`, `lib/fields.py:81`
evidence: read `lib/fields.py:76-82`, `lib/fields.py:47-49`, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/design.md` H2, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/plan.md` *Alternatives considered*, `tests/lib/test_fields.py` `Test_assemble::test_accepts_pairs_and_writes_the_block_the_reader_reads`
```

Why it matters: H2 says `lib/fields.py` states the opener it writes once, "apart from the openers its reader takes, so a change of what it writes is an edit of that one statement and takes nothing from the reader". The plan's `chosen` row gives the same reason: "the writer's move in the second step is one edit that takes nothing from the reader". H2 names #2017's second step as its reader. The build writes `INFOS = (INFO, "aicd")` at `lib/fields.py:81`, so the reader's list is built from the writer's statement `INFO = "iadd"` at `:78`. The edit H2 tells step 2 to make is `INFO = "aicd"`. That edit makes `INFOS` `("aicd", "aicd")`, so the reader stops taking `iadd`, and every record already written under `agentory/`, together with every record a project wrote under an older release, then reads as holding no block. The case `Test_assemble::test_accepts_pairs_and_writes_the_block_the_reader_reads` asserts `OPENERS == (FENCE + "iadd", FENCE + "aicd")`, so the suite would fail on that edit. But a step-2 builder who reads H2 and the comment at `:76-77` ("apart from the info strings and the lines the reader takes") finds that the code does not match what either says. Phase 1 claimed that `INFO`/`OPENER` and `INFOS`/`OPENERS` are two pairs, "H2 as stated". In the code, the second pair is computed from the first. The fix changes no behaviour at this commit, so no case can tell the two spellings apart. A fix pass shows it by reading `INFOS`.

```python
# The info string a command writes and the one line it opens a block with.
INFO = "iadd"
FENCE = "`" * 3
OPENER = FENCE + INFO
# The info strings and the lines the reader takes, stated apart from INFO, so
# that a move of what a command writes takes no spelling from the reader.
INFOS = ("iadd", "aicd")
OPENERS = tuple(FENCE + info for info in INFOS)
```

### 2. The policy's row for `agentic close` still says the command names only an `iadd` fence as not read

```iadd
severity: should
kind: decision changed
location: `docs/running/what-a-script-gates.md:119`, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/design.md`
evidence: executed `git grep -n -F 'info string is `iadd` and' -- . ':!agentory'` and `git grep -n -F 'is not the opener' -- . ':!agentory'` at 836e5f1a; read `skills/implement/scripts/close_blocks.py:43-44`, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/trail/phases/phase-1.md` *Gaps of the frame filled*
```

Why it matters: the plan's `chosen` row "Amend each text that states what a reader takes" gives this failure: a text sorted wrongly "leaves a sentence saying the check reads `IADD-Routing` alone". The build rewrote the docstring of `close_blocks.py` because it "states what a reader takes" (phase 1), and the docstring now reads: "A fence whose info string is `iadd` or `aicd` and whose line is neither opener is named on stderr as not read". The policy states the same fact in the *Unread* cell of the `agentic close` row of `docs/running/what-a-script-gates.md` *The checks*, at `:119`, and that cell keeps the old words: "names a fence whose info string is `iadd` and whose line is not the opener as not read". Its reader is the orchestrator at the preflight. That reader judges what a named line meant from this table (`docs/running/what-a-script-gates.md` *The checks*, the *Agent* column), and the table now leaves out the `aicd` fence that the command names. `frame/design.md` G10 sorted "`docs/running/what-a-script-gates.md`'s other rows" as rows that only name the form, so `## Rule changes` holds no operation for this row. Both searches above printed only `:119`. They search one wording and are a sample (contract rules 12 and 19): a statement of the fact in other words escapes them. The row is in the policy root, so the change is an operation of `## Rule changes` that the build writes into `docs/`, as `frame/design.md` *Grounding* states from `skills/implement/SKILL.md` *Document layout*. The orchestrator decides who writes the operation into the frame.

```
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: names a fence whose info string is `iadd` and whose line is not the opener as not read
  to: names a fence whose info string is `iadd` or `aicd` and whose line is neither opener as not read
```

## Confirmations

What matched: the change does what step 1 of #2017 asks, by the list of readers above, executed. A block opened with `aicd` is read as one opened with `iadd` (`lib/fields.py:502`, `skills/code-review/scripts/checks_release.py:226`). `AICD-Routing` is read beside `IADD-Routing` by the pull request's check (`skills/code-review/scripts/chain_check.py:2412`, `:2461`) and by the settle (`skills/settle/scripts/no_item_commits.py:51`). The eval graders wait for step 2 by the owner's answer to Q2, and `IADD-Built-By` has no reader.

What matched: what worked before still works, read and executed. A record in `iadd` passes through the same comparison, now a membership test. A commit under `IADD-Routing` is quoted with the key git prints, and that is the key the commit carries. The probe's second part found that git prints `Key: value` even where the repository sets `trailer.separators` to `:#` and the commit writes `IADD-Routing #<id>`, so the reader's `partition(":")` at `chain_check.py:2477` reads the value under that setting as `valueonly` did.

What matched: the tests protect the change, read. Each spelling has a case: `tests/lib/test_fields.py` for both openers, a mixed record and the near fences of `aicd`; `tests/skills/test_chain_check.py` for a round record, an inspection and each trailer scenario S9 to S13; `tests/skills/test_checks_release.py`; `tests/skills/test_close_blocks.py`; `tests/skills/test_no_item_commits.py`; and `tests/skills/test_settle.py`. No new case duplicates a pair that `bin/agentic layout --pairs tests` prints.

What matched: the diff touches no seam of the row in `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. No module is split, and no behaviour a case held is removed, moved or narrowed. The readers widen, and each case that pinned a message keeps its assertions with the key passed in. So the round broke no seam.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (full suite, repository-wide lint and typecheck) over 836e5f1a; this round ran none of it, and the suite stands `unverified` | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/gaps.md` `## Not verified` | the orchestrator |
| Q3 stands `open` with its default, the root's marker left to step 2's frame; whether it is closed as answered before the pull request | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/questions.md` Q3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `python3 <scratch>/test_tmp_aicd.py <scratch>/clone`, `<scratch>` being this round's scratch directory, run once from the clone's top | part 1: `gate_file.write_gate_file` over a `trail/gate.md` whose one run block opens with `aicd` appended nothing for the same run. For a new run it appended a block opened with `iadd`, and `lib/fields.py#read` then read both runs, `aaa1111 against bbb2222` and `ccc3333 against bbb2222`, with no refusal (S4). Part 2: with `trailer.separators` set to `:#`, `chain_check.routing_trailers` returned `IADD-Routing` / `1700000000-x` for a commit carrying `IADD-Routing #1700000000-x` and `AICD-Routing` / `1700000001-y` for the other, and git 2.54.0 printed both lines as `Key: value` |
| `bin/agentic layout --pairs tests` in the clone | exit 0; no pair it printed names a case this diff adds |
