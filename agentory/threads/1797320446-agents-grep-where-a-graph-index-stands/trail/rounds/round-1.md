# Review round 1: 1797320446-agents-grep-where-a-graph-index-stands

```iadd
target: b71ebc71 against f0ad3b7a
```

In this record `<dir>` is `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands`, `<clone>` is this round's clone of the branch at `b71ebc71` in its scratch directory, and `<orch-scratch>` is the orchestrator's scratch directory for this work item. This is the first round, so no fact is carried from an earlier round; every fact below was read or run in this round.

## Findings

### 1. The reading that closes `#1554` says no run acted on the permission, and every case prompt named "the clone", while the measured condition named "the worktree your prompt names"

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/changelog.md:3`, `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/gaps.md:18`, `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/trail/phases/phase-2.md:13`
evidence: executed `python3 -c` over `<dir>/evals/with-proofer.json` printing, for each of the nine cases, whether `promptMarkdown` holds "clone is the current directory" (all nine: yes) and the word "worktree" (all nine: no); `git show 28e03510:agents/proofer.md | sed -n 38,52p`; `git grep -n -F -e 'no run acted on the sentence' -e 'given the permission H1 words' -e 'did not call it in 18 runs' -e 'Whether an index would save' -- <dir>` in `<clone>`; read `<orch-scratch>/with-proofer.raw/traces/017.jsonl:4-25`
```

Why it matters: the issue closes on this reading, through the `Closes #1554` line `pr.md` will carry, and the release note publishes `changelog.md`. A later measurement of the index starts from the closing memo's account of why the proofer did not call the command. That reader is told the proofer had the permission and chose not to use it. The run did not show that.

The measured sentence, H1 at `28e03510:agents/proofer.md:46-52`, opens with a condition: "Where the worktree your prompt names keeps a code-review-graph index at its top, which a clone you make does not carry, you may read it". Every one of the nine case prompts in the side file says "The clone is the current directory", and none names a worktree. Step 2 of the same definition calls that directory "the clone your prompt names". A proofer that reads H1 literally finds the condition false in all 18 runs: its prompt names no worktree. A proofer that reads it loosely finds it true. The side file cannot tell these two readings apart. The traces could, but only where the proofer wrote its reasoning down.

Trace `017.jsonl` (seeded-ea73e94f, run 2) shows the index was present and seen. At line 24 the proofer ran `git status --porcelain --ignored`, and line 25 printed `!! .code-review-graph/`. The proofer did not call the command in the lines this round read. So an index the proofer saw and did not call is shown once. Whether it skipped the index by choice or because the condition did not hold for it is not shown.

The three records state the outcome without this confound:

- `changelog.md:3`: "In none of the 18 proofer runs did the agent call the `code-review-graph` command, so no run acted on the sentence".
- `gaps.md:18`: "The with side shows the proofer did not call it in 18 runs under H1's sentence ... The sentence's wording, or a prompt that names the command, may change that". This names the wording in general and not the condition the prompts failed to meet.
- `phase-2.md:13`: "The proofer was given the permission H1 words and the index stood in each recorded scaffold".

Outcome B still follows from `frame/design.md` H5 as written: no with-side run called a read query, so outcome A's second clause fails. This finding asks that the records state what the run did not test. It does not ask for a different outcome. The `git grep` above is a search on the fact's words, so it is a sample: a statement of the same fact in other words escapes it. `pr.md`, which the orchestrator writes after the inspection, should carry the same sentence where it gives the reading.

```markdown
<!-- changelog.md:3, after "so no run acted on the sentence, and the run shows no saving and no lost finding to weigh." -->
Every case prompt named its directory as "the clone", while the sentence's condition named "the worktree your prompt names", so the run did not show whether the proofer read the condition as met.

<!-- gaps.md:18, replacing "The sentence's wording, or a prompt that names the command, may change that," -->
The case prompts name "the clone is the current directory" and no worktree, while H1's condition names "the worktree your prompt names", so the run did not show whether the proofer read the condition as met; that wording, a case prompt that names a worktree, or a prompt that names the command, may change the count,

<!-- trail/phases/phase-2.md:13, after "and in none of 18 runs did it call the command." -->
Each case prompt named its directory as "the clone" and no worktree, which H1's condition names, so the record cannot tell a proofer that declined the permission from one that read the condition as unmet.
```

```iadd
verdict: fixed 715892a7
answer: Applied the paste-ready sentences after reading each against the tree: the case prompts name "the clone is the current directory" and no worktree (read, the side file), so none states a count or a universal that a later change falsifies. The changelog, `gaps.md` *Not done* and the phase record's outcome line now say the run did not show whether the proofer read H1's condition as met. The orchestrator's correction row dated 2026-12-16 (`746df7ef`) has the pull request advance #1554 without closing it, so the `gaps.md` row that gave the close to the release workflow is marked closed with that row as its grounds, a new open row names the untested question and the owner of #1554 as its answerer, and the changelog and the phase record say the issue stays open and why. The phase record's last paragraph on closing #1554 and its outcome line were false of HEAD and are rewritten in place, since the outcome line was misleading at its own commit. Nits taken: the changelog now reads "to choose what to open" in place of "in place of a search by grep"; the phase record gives the narrow run (18 passed) and the `Fast checks` command, run as its four parts each exiting 0, whose combined last line was not captured. Nits left: the #2005 row of `frame/plan.md` and Q1 and Q2 of `frame/questions.md` are frame lines the pass does not write, named in the hand-back. Sample: `git grep -n -i "closes #1554\|closes the issue\|close-issues"` over the work item's directory prints the frame's design row 9, the plan's phase 2 cell and the correction row, which the 2026-12-16 correction row governs, and the closed `gaps.md` row. No unit added, no mutation owed, no broad gate run.
```

## Confirmations

What matched: whether the change does what the issue asks. The issue's second *Done when* item, "The run shows no saving, or a lost finding", has "nothing in the tree changes", and in `<clone>`, `git diff --quiet f0ad3b7a HEAD -- ':!<dir>'` exited 0 (executed). The side file's preload hash for `agents/proofer.md` (`edb08fbe…`) equals `git show 28e03510:agents/proofer.md | shasum -a 256` and differs from the hash at `f0ad3b7a` (`fdc9fe1f…`), so the run measured the sentence (executed). The side reads `partial` false and no run `error`, 18 runs of 9 cases (read, `<dir>/evals/with-proofer.json`). With no call of the command, the issue's first *Done when* item, a saving through reading the index, cannot stand. Finding 1 is about what the records say of that reading, not about the outcome.

What matched: whether what worked before still works. No file outside `<dir>` differs from `f0ad3b7a`. `git diff --quiet f0ad3b7a 979e3773 -- agents/proofer.md evals/behaviour/proofer` exited 0, so the revert commit alone restores the definition and the eight scaffolds byte for byte. `git diff --quiet f0ad3b7a HEAD -- evals/behaviour/proofer` exited 0, so baselines recorded at the suite's tree keep pairing (executed, in `<clone>`).

What matched: whether the tests protect the change. The diff from `f0ad3b7a` to `b71ebc71` changes only `<dir>`, which no test imports or runs, so it touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, and no break is owed (executed, `git diff --name-status f0ad3b7a..HEAD`).

The suite's label is honest: no record claims the full suite passed. Phase 1 reports its narrow set as the narrow set (`trail/phases/phase-1.md:24-27`), and the broad run is the orchestrator's to take.

## Nits

| What differs | Location |
|---|---|
| The changelog says the issue asked about a sentence letting the agents read an index "in place of a search by `grep`". The measured sentence, H1, lets the proofer read the index "to choose what to open", with each finding standing on source it opened. `frame/plan.md:40` rejects reading the index in place of `grep` and `git`. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/changelog.md:3` |
| The plan's *Verified by* cell for phase 2 names a narrow test run and the `Fast checks` key's command. `trail/phases/phase-2.md` shows the result of neither, only the two `git diff --quiet` checks. No file outside `<dir>` differs from the base, so no reader acts wrongly on the gap. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/trail/phases/phase-2.md:51` |
| The #2005 row says the rows of this item that step 4 of the inspector reads are "the broad run's and the paid run's". At the target, `gaps.md` holds no broad run's row. Its one open row is the later act, the release workflow closing #1554. The merge order the row names does not turn on the difference. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/frame/plan.md:57` |
| Q1, the bar for a saving, and Q2, a second run where the first gives no reading, both stand `open`, so `agentic pr-body` quotes them for the owner to overturn. At the target, neither answer can change the outcome. Q1's bar is moot because outcome A already fails on its second clause, and Q2's condition, no reading, did not arise. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/frame/questions.md:14-15` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| H4's counts over all 18 traces: 0 runs with a call that got the index's answer, 0 with `No graph found` or command not found, 18 with no call. Each trace is about 50k tokens per 40 lines, and the prompt allows reading the traces only with the `Read` tool, which cannot search. This round read `017.jsonl` lines 1-28 and `000.jsonl` lines 1-3 and found no call of the command there. The rest is a claim this round did not re-derive. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/gaps.md:7` | the orchestrator |
| Whether the eval records a failed scaffold as a run `error`. `gaps.md:9` and `changelog.md:3` infer that every index build exited 0 from no run carrying an `error`. The scaffold reached the command at least once: `017.jsonl:25` shows `.code-review-graph/` at the clone's top. | `agentory/threads/1797320446-agents-grep-where-a-graph-index-stands/gaps.md:9` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `git diff --quiet f0ad3b7a HEAD -- ':!<dir>'`, `git diff --quiet f0ad3b7a HEAD -- evals/behaviour/proofer` and `git diff --quiet f0ad3b7a 979e3773 -- agents/proofer.md evals/behaviour/proofer`, in `<clone>` | each exited 0 |
| `git diff --name-only f0ad3b7a 28e03510 -- . ':!agentory' ':!evals/behaviour'`, in `<clone>` | printed `agents/proofer.md` alone, as `frame/design.md` H3 step 2 asks |
| `git show <commit>:agents/proofer.md \| shasum -a 256` at `28e03510` and at `f0ad3b7a` | `edb08fbe…` at `28e03510`, equal to the side file's preload hash; `fdc9fe1f…` at `f0ad3b7a` |
| `python3 -c` summing each case's input, cache creation and cache read tokens over both runs, the truth graders' passes, the tool calls and the cost from `<dir>/evals/with-proofer.json` | every per-case figure of `trail/phases/phase-2.md:28-36` matched, and the side's total of 56058184 tokens, 783 tool calls, 31.8634284 USD and 1 case passed of 9 matched `trail/phases/phase-2.md:38` |
| `python3 -c` printing, for each case's `promptMarkdown`, whether it holds "clone is the current directory" and "worktree" | all nine hold the first; none holds the second |
