# Review round 4: 1797303090-the-gate-fails-on-format-after-a-hand-back

```iadd
target: 5daee92a, fixes 80c323ea..5daee92a
```

This round follows a merge of the base, so it reviews as `skills/code-review/merge-round.md` states. It read round 3's record first. Round 3 targets `80c323ea`, holds no finding and closed none, so no close is owed an answer here. The range `80c323ea..5daee92a` holds three commits of this branch and the merge `5daee92a`. The three branch commits are `6d8783b6`, `077a710e` and `1b8e5465`, and they change only the work item's records: round 3's record, the prefix row of `frame/plan.md`, the closed row of `gaps.md`, `inspection.md`, `pr.md` and `trail/gate.md`. The merge brings in `9d07cc0f` (#1987) and `a64479f1` (#1982) from the base, `a64479f1`. Its resolution changed one file, `docs/running/what-a-script-gates.md` *The checks*. This round reviewed none of the base's text. It held this work item's diff and its records against the merged tree. Stage 1 read issue #1981, the resolution and the work item's diff against the new base. Stage 2 read the correction rows of `frame/plan.md` *Judgments of the run* first, then `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and rounds 1 to 3, each whole at the target.

Facts carried from earlier rounds and not re-established here: no script reads the `Fast checks` key, `lib/config.py` keeps no list of allowed keys, and phase 1's `seen red` and the fix passes' mutation runs hold as rounds 1 to 3 read them. The merge changed none of the files those facts rest on. Every verdict below was reached at this round's target.

## Findings

## Confirmations

What matched: the merged tree still does what the issue asks. Outside the records and outside `docs/running/what-a-script-gates.md`, the lines that `git diff a64479f1 5daee92a` changes are the lines that `git diff ead72190 1b8e5465` changes, so every unit of the build stands as rounds 1 to 3 read it. In the resolved file the three rows this item writes stand whole, as its `## Rule changes` `to` values give them. Executed.

What matched: what worked before still works. The base's own changes stand in the merged tree as the base made them: outside the resolved file, the lines `git diff 1b8e5465 5daee92a` changes are the lines `git diff ead72190 a64479f1` changes. In the resolved file, the rows for `ruff`, `agentic rules --check` and `agentic layout --check` are this branch's, and the rows for `agentic unverified` and `agentic settle` are the base's. Against the merge base `ead72190`, each of those rows changed on one side alone. So the merge commit's account of its resolution holds. The base's contract rule 23 governs an agent's shell reads, and the builder's run of the key's command runs a program, which that rule does not count as a read. The base's naming of an open row whose first word looks like `closed` names nothing in this item's `gaps.md`. Executed and read.

What matched: the merge touches no seam of the seam row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. The resolution changes prose rows of a table that no case pins. The two rows it took from the base are #1987's text. The three it took from this branch hold no `check:` line. No break is owed. The last row of that table gives the broad gate's checks over a merged tree to the run that `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* names (`## Not judged`). Executed.

What matched: the row for #1987 of `frame/plan.md` *Overlap with the release* holds at the target. It says this item's operations are whole rows written again over the merged table, and the resolution does exactly that. Read at `docs/running/what-a-script-gates.md:100-104`.

## Nits

| What differs | Location |
|---|---|
| The prefix row's *Grounds* cell names `git diff --stat ead72190 HEAD` outside the records as the source of its list of thirteen files. At `5daee92a` that command also prints the base's files from #1987 and #1982, such as `lib/gaps.py` and `skills/implement/framing.md`, 23 files in all. The list of this item's own files and the `perf:` prefix still hold. A command that keeps giving the list after a merge of the base takes the base's tip in place of `ead72190`. | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/plan.md:79` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the `Broad gate` key's checks pass over the merged tree. The broad run at `077a710e` read the tree before the merge, and contract rule 2 gives these checks to the broad gate. The chain check also reads `inspection.md` as lapsed because the merge's resolution changed a file outside the closing records, so the inspector runs again after that run | the target | the orchestrator, by the broad run again or by the pull request's checks at HEAD, as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* gives it, and then the inspector |
| Whether this item merges before #1979, #1985 and #1983. `frame/plan.md` *Overlap with the release* orders each of them first, and its #1982 row says this item merges after them. None of the three is merged into the release branch at the target, so the merged tree holds none of their text. Where this item merges first, `skills/implement/merge-order.md` asks for a row of *Judgments of the run* in this plan. Where it waits, a later merge of the base and the round it owes are still to come | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/plan.md` *Overlap with the release* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `git show --remerge-diff --format=%B 5daee92a`, from `<root>` | one conflict, in `docs/running/what-a-script-gates.md` *The checks*. The resolution keeps the branch's three rows and the base's two rows and drops both conflict markers |
| `git diff ead72190 1b8e5465` and `git diff a64479f1 5daee92a`, each outside `agentory/threads` and `docs/running/what-a-script-gates.md` and filtered to added and removed lines, compared with `diff`; and the same for `git diff ead72190 a64479f1` against `git diff 1b8e5465 5daee92a` | no difference either time. In the resolved file, each side's changed rows against `ead72190` match the rows the merged file takes from that side |
| `git grep -n -F "through this repository's" -- tests`, and `git grep -n -F` on the base's new clause "looks like `closed` and is not it" over `tests`, from `<root>` | printed nothing each time: no case pins a row the resolution touched |
| `bin/agentic layout --check tests`, from `<root>` at `5daee92a` | exit 0; "200 files read, 0 refused, 83 declare no TARGET" |
| `bin/agentic rules --check`, from `<root>` at `5daee92a` | exit 0; "all 220 check lines in 74 rule files hold", and one line named as not read at `skills/agent-contract/SKILL.md:343`, rule 22's heading, which neither side changed |
| `bin/agentic unverified agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/gaps.md`, from `<root>` | exit 0; 2 open, 1 closed, and no row named as one whose first word looks like `closed` |
| `git diff --stat ead72190 5daee92a -- . ':!agentory/threads'`, from `<root>` | 23 files, the base's from #1987 and #1982 among them (the nit) |
| `git status --porcelain` in `<root>` before and after the runs above | printed nothing both times |
| `python3 skills/code-review/scripts/chain_check.py --baseline a64479f1 --root <root> --worktree`, before this record was written | exit 0. It names round 3's `target:` as behind HEAD after merge `5daee92a`, the verifying round this record is, and `inspection.md` as lapsed. It names no test pin or copy, and prints no `File length` line |
