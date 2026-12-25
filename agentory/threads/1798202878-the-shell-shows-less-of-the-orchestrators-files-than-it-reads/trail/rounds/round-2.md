# Review round 2: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

```aicd
target: 25643a5804b66f0c9c911f04be0d3509c9ae470e, fixes 8ed534962..25643a580
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/SKILL.md:20` sends a session orchestrating a review run to `skills/code-review/orchestration.md` and then to `skills/code-review/the-rounds.md` before round 1. The new case `test_a_session_asked_only_for_a_review_is_sent_to_both_files_before_round_1` went red with each path taken out. The sentence stands once in the tree, and H1 and R2 of `frame/design.md` say the same.

```aicd
confirms: round-1#2
```
What holds: `skills/implement/orchestration.md:149` opens `skills/verify/orchestration.md` *Measure the run, and feed the flow log* before the scratch directory is removed, and the opening lists the file at `skills/implement/orchestration.md:19`. The moment it gives, the work item's last segment having handed back, is the one that section gives for the end of a run. The new case went red with either citation taken out. H1 holds the row.

```aicd
confirms: round-1#3
```
What holds: `skills/implement/SKILL.md:22` opens *3. The SDD file set*, which gives the directory's name and `date +%s`, before the work item's directory is created, and the later row is gone. The three parts the row names measure 21,220 bytes together. H5 holds the same row.

```aicd
confirms: round-1#4
```
What holds: `skills/code-review/merge-of-the-base.md:136`, `skills/code-review/dispatch-and-opening.md:47` and `:76`, and `skills/verify/SKILL.md:223` and `:364` cite `skills/code-review/broad-run.md`, whose sections hold the text each sentence speaks of. I read again the remaining citations of `merge-of-the-base.md` in `skills/`, `docs/`, `agents/` and `lib/`: each is about the merge itself, its resolution, the read of the base's tip or a repository whose key names a check, and that file still holds those. `skills/verify/SKILL.md` is 29,693 bytes, under the bound.

```aicd
confirms: round-1#5
```
What holds: `docs/layout/the-record-layout.md:32` limits the rule to supporting files, asks the table of a `SKILL.md` past the size beside an `orchestration.md`, and holds any other `SKILL.md` to no size. The check reads that set, and its docstring and the first row of `## Rule changes` state it. The two files past the size that stand beside an `orchestration.md`, those of `skills/implement/` and `skills/code-review/`, hold the table.

What matched: the changelog's corrected sentence on which files were past the size, read against the old commit `17474b956`: the two `orchestration.md` files measured 46,593 and 49,799 bytes and `gate-to-pull-request.md` 41,651, while `skills/verify/orchestration.md` measured 26,299.

## Nits

| What differs | Location |
|---|---|
| The row of phase 4 says a check holds "every file a party opens whole"; the rule as the fix leaves it covers supporting files, and a `SKILL.md` past the size only for its table | `frame/plan.md:29` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, lint and typecheck at the target: `unverified`. The dispatched run 51796039701 was in progress at the target when this round read it | `gaps.md`, row 1 | the orchestrator |
| The cases on Windows and Linux, those of the fix pass among them | `gaps.md`, rows 2, 3, 4, 7 and 8 | the pull request checks |
| The orchestrator's runs on the real path, not taken yet | `gaps.md`, rows 5 and 6 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| each `git grep` and `wc -c` line under round 1's five findings, run again at the target | the old wording of findings 1, 3, 4 and 5 is gone; finding 2's search now prints `skills/implement/orchestration.md:20` and `:152`; the one line finding 4's search prints is the rewritten sentence |
| `bin/agentic mutate skills/code-review/SKILL.md`, each of the two paths of the review session's sentence taken out in turn, over `bin/test tests/text tests/behaviour -x -q -p no:randomly` | 2 mutants, 2 red |
| `bin/agentic mutate skills/implement/orchestration.md`, the citation of `skills/verify/orchestration.md` taken out of step 2 and out of the opening in turn, over the same cases | 2 mutants, 2 red |
| `bin/agentic mutate skills/implement/SKILL.md`, the moment of the first records' row put back to "once the framer hands the frame back", over the same cases | SURVIVED: no case holds the moment of a row of the table, which the check's docstring leaves to a reader |
| `bin/agentic mutate skills/code-review/dispatch-and-opening.md`, the new path of `broad-run.md` in the sentence on what a merge owes taken out, over the same cases | SURVIVED: no case holds which file that sentence names |
| `bin/agentic rules --check` | all 250 check lines in 89 rule files hold |
