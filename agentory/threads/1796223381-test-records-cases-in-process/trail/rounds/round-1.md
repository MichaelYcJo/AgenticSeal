# Review round 1: 1796223381-test-records-cases-in-process

```iadd
target: c16bca35d against 9d407f185
```

This is the first round, so no earlier round's coordinate or verdict was carried; every fact below was established at the target. The branch's own commits, `8a037eb76` to `c16bca35d`, were read whole. Against the base the diff changes seven files, all under this work item's directory. The probe that phase 1 added (`0ce56f356`) was read as it stood, and its removal (`bdca2f769`) was read as an exact revert.

## Findings

### 1. The follow-up draft gives the records arm the check's `git` processes that other arms start, so the change it proposes, and the saving it sizes, do not reach the calls it counts

```iadd
severity: should
kind: unforeseen defect
location: `agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md:34`, `agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md:37`
evidence: executed `bin/test tests/skills/test_tmp_arms.py -q -rs --no-fold-skipped -p no:xdist` in the round's clone at `c16bca35d` (the probe in `## Probes`); read `skills/code-review/scripts/chain_check.py:584`, `skills/code-review/scripts/chain_check.py:1038`, `skills/code-review/scripts/chain_check.py:1042`, `skills/code-review/scripts/chain_check.py:1071`; executed `git grep -n -F 'records arm' -- agentory/threads/1796223381-test-records-cases-in-process`
```

Why it matters: the draft of H6 is what the repository owner reads to answer Q1 of `frame/questions.md`, and it is written "as the issue would carry it". An owner who opens it opens an issue scoped to one arm and sized at about 11.5 s, but that arm does not start the calls the issue counts.

What the draft claims: `phase-2.md:34` names `skills/code-review/scripts/chain_check.py` *records* as the function "which starts the check's `git`". `phase-2.md:37` proposes that "the records arm hands the 14 `diff-tree` calls to one `git diff-tree --stdin` and the `show` and `cat-file` reads to one `git cat-file --batch`". From that it estimates 19 processes left, 0.55 s a run and about 11.5 s a pass of the class.

What the code does:

- The probe in `## Probes` ran `chain.main` in process over the state of `test_accepts_a_small_pass_the_inspection_confirms` on macOS. It recorded the stack of each of the 38 `subprocess.run` calls, and the exit was 0.
- The records arm starts 19 of the 38. That includes the 7 calls of `lib/small_change.py` *read*. A 20th call is `round_records`, whose caller fell outside the probe's six-frame window; `chain_check.py:1635` calls it from `records`.
- `broad_gate`, called from `_checked`, starts 5. The branch's declaration reading starts 3, and `inspection` starts 1. `_checked`'s own reads (`toplevel`, `resolves`, `changed`, `merge_base`, `routing_trailers`, one `read_record`), `rule_changes_of` and `originals_of` start the rest.
- `touched` runs `git diff-tree` (`chain_check.py:1038`, `:1042`). The probe shows a call of it through `broad_gate > follows > touched`, outside the records arm.
- `read_record` runs `git show` (`chain_check.py:584`). The probe shows calls of it from `_checked`, `rule_changes_of`, `broad_gate` and `originals_of`, besides `records` and `confirmations`.

So batching inside the records arm reaches only part of the `diff-tree` and `show` calls. The draft's sum, "38 less 14 less 7 plus 2 = 19", subtracts every one of them, and its 0.55 s and 11.5 s rest on that sum.

The probe ran on macOS. The Windows line counts the same 38 processes over the same code, and the mix of verbs on Windows was not read, as `phase-2.md:36` says. The `git grep` on the evidence line printed `phase-2.md:37` among the draft's lines. Its other hits are in `frame/plan.md` D6 and L2, `frame/design.md` G11, *Out* and A3, and `phase-2.md:41`. Those are about the mutations and the sibling load, and they state no attribution of the check's `git` processes. The search is a sample under contract rules 12 and 19: `phase-2.md:34` states the same attribution in other words, and the fix below covers it too.

```markdown
- Where: `tests/skills/test_chain_check.py`, class `Test_records`, 19 cases; `skills/code-review/scripts/chain_check.py`, whose arms start the check's `git`; `tests/conftest.py` *commit_everything* and *git_out*, which start the build's.
```

```markdown
- The change proposed for the larger part, the check's `git`. Over this state on macOS, the records arm (`records`, with `lib/small_change.py` *read*) starts 19 or 20 of the check's 38 `git` processes, `broad_gate` 5, the declaration reading 3, `inspection` 1, and `_checked`'s own reads, `rule_changes_of` and `originals_of` the rest. `touched` (`git diff-tree`) and `read_record` (`git show`) are shared by several arms. So the issue proposes batching those shared readers for the whole run of `main`, such as one `git diff-tree --stdin` and one `git cat-file --batch` that serve every arm under `lib/gitcmd.py` *one_run*. It sizes the saving with a probe that counts the processes left after the change, and states no figure before that probe has run. This is a change to a gate (`skills/code-review/scripts/chain_check.py`), so the issue states that it must leave each refusal and each verdict as they stand, and names the cases of `Test_records` and `Test_main` as its check.
```

```iadd
verdict: fixed e6b214bac
answer: The finding holds, and the fix is the paste-ready one with the 'where' bullet and the proposal bullet both written, which covers `phase-2.md:34` and `:37`; the 38 minus 14 minus 7 plus 2 sum and its 0.55 s and 11.5 s are gone, and the draft states no figure before a probe has counted the processes left. I judged the proposal against the code the finding names: the round's probe attributes 19 or 20 of the 38 to the records arm and the rest to other arms, and `touched` and `read_record` are shared, so the draft proposes batching them for the whole run of `main`. `lib/gitcmd.py` *one_run* is a name the tree holds, and the draft only cites it. Class of the fact: `git grep -n -F 'records arm'` over the work item's directory outside `trail/rounds` prints `frame/design.md` G11, the *Out* item and A3, `frame/plan.md` D6 and L2, and `phase-2.md:37` and `:41`; the frame lines and `phase-2.md:41` speak of the arm's mutations and its sibling load and attribute no `git` process, and `phase-2.md:37` is the new text that attributes them correctly. The `evidence:` command printed `phase-2.md:37` among them and prints it still, for that reason. Sample: the attribution in other words, such as 'the arm starts', was read in `phase-2.md` whole and found only at `:34` and `:37`; the frame files were not searched by synonym.
```

### 2. The follow-up draft cites the frame by coordinates that name no work item and leave with the settle, and it gives H5's command only as a coordinate

```iadd
severity: should
kind: handover mismatch
location: `agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md:36`, `agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md:38`, `agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md:39`
evidence: read `agentory/threads/1796223381-test-records-cases-in-process/frame/design.md:73`, `docs/layout/the-record-layout.md:121`, `docs/layout/the-record-layout.md:129`; executed `git grep -n -F 'frame/design.md' -- agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md` and `git grep -n -F 'frame/plan.md' -- agentory/threads/1796223381-test-records-cases-in-process/trail/phases/phase-2.md`
```

Why it matters: H6 of `frame/design.md` asks the draft for "the run and the command of H5 that would show its saving". The draft at `phase-2.md:39` gives the run but not the command. In its place it gives "the command of H5 of `frame/design.md`".

The draft also cites "G5 of `frame/design.md`" at `:36` and "D8 of `frame/plan.md`" at `:38`. The draft is the body of an issue on the tracker, and in that body `frame/design.md` names no work item. The settle removes this work item's directory whole (`docs/layout/the-record-layout.md:121` to `:129`). After that, an issue opened from this draft points at a file that the tree does not hold. That same paragraph asks a document that still cites a record to write the path that a commit holds.

The two `git grep` searches printed `:36`, `:38`, `:39` and `:49` of `phase-2.md`. Line 49 is the phase's own account and no part of the draft, so the fix leaves it. The searches are a sample: a citation of the frame in other words escapes them.

The issue this work item answers shows the form the draft should take. #1792's body cites "`trail/phases/phase-2.md` of work item `1796199286-where-the-windows-seconds-of-two-modules-go`, merged in #1789". That gives the work item and the pull request, which outlive the settle through the pull request's link. The pull request of this work item has no number yet. So the fix names the work item and #1792, which the pull request will carry as `Part of #1792`, and it writes H5's command whole.

```markdown
- The processes: the 38 are 14 `diff-tree`, 6 `show`, 5 `rev-parse`, 4 `merge-base`, 3 `ls-tree`, 3 `rev-list`, 1 `diff`, 1 `cat-file` and 1 `log` (G5 of `frame/design.md` of work item `1796223381-test-records-cases-in-process`, in the pull request that is `Part of #1792`, counted on macOS; the Windows line's 38 equals that count, and the mix on Windows was not read).
```

```markdown
- The smaller part, the build: 14 `git` processes of the state through `small_pass` and `confirming`; building it through `imported` is the alternative that D8 of `frame/plan.md` of the same work item left open, and its saving is the build's 0.684 s less what `imported` costs, which no run has read.
- What shows the saving: over `.test_durations` as `gh run download <run id> -n test-durations -D <dir>` writes it, for a `workflow_dispatch` run of `tests` at the change's commit, `python3 -I -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); p='tests/skills/test_chain_check.py::Test_records::'; k=(p+'test_accepts_a_small_pass_the_inspection_confirms',p+'test_refuses_a_commit_after_the_last_record_where_the_tail_is_not_small'); e={n:v for n,v in d.items() if n.startswith(p)}; s=sum(e.values()); t=sum(e.get(n,0) for n in k); print(len(e),'%.2f'%s,'%.2f'%(s-t),'%.2f'%t)" <dir>/.test_durations` prints the entries, their sum, the sum without the two cases and the two cases' sum. Set it beside this union's `19 62.31 54.30 8.02` and the three earlier sums of 81.0 s, 83.8 s and 87.6 s. A saving under the spread of those runs is not shown by the command, so the issue asks for the probe's line beside it.
```

```iadd
verdict: fixed e6b214bac
answer: The finding holds, and the fix is the paste-ready one in its own words in two places. The 'processes' and 'smaller part' bullets name work item `1796223381-test-records-cases-in-process` and say 'answering #1792' and 'of the same work item', and the last bullet writes H5's command whole. I did not write the paste-ready text 'in the pull request that is `Part of #1792`', since the pull request does not exist and the sentence predicts a state outside the branch, which contract rule 19 refuses; #1792 is an issue that stands now. After the settle the draft's citations still lead nowhere by path, but they name the work item whose commits the history holds, as #1792's own body cites an earlier work item. The `evidence:` commands were run again after the fix: `git grep -n -F 'frame/design.md'` over `phase-2.md` prints `:36` alone, and `git grep -n -F 'frame/plan.md'` prints `:38` and `:49`. `:36` and `:38` now name the work item. `:49` is the phase's own account of what the pull request reads, no part of the draft, and the settle removes it with the record. Sample: a frame citation in other words escapes both commands, and the draft was read whole for one after the fix.
```

## Confirmations

What matched: the branch changes no file outside the work item's directory. `git diff --name-only 9d407f185...c16bca35d -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` printed nothing and exited 0, and the same command over `8a037eb76 c16bca35d`, phase 2's form, printed nothing (executed). So `tests/skills/test_chain_check.py` stands at the base's bytes, which A8 asks for.

What matched: the probe has left the tree (A6). `git grep -n -e records-split -e test_times_one_records_case_in_three_parts c16bca35d -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` printed nothing and exited 1 (executed). `git show bdca2f769` removes exactly the 98 lines that `0ce56f356` added (read).

What matched: the close of H2 in `gaps.md` holds against the run. `gh run view 46913564942` gives `workflow_dispatch` on this branch at `a4fc04f16`, attempt 1, conclusion `success`, with every job green and `release-report` skipped (executed). The Windows job `pytest (windows-latest, 3.12, --splits 4 --group 3, ...)` printed a `records-split` object that is equal, parsed as JSON, to the one `gaps.md` quotes (executed, `gh run view --log` and a `python3 -I` comparison). In each repetition every exit is 0 and both counts are 38, so the line is a reading by A7. `gh run download 46913564942 -n test-durations` and H5's command printed `19 62.31 54.30 8.02`, the four numbers of the close (executed).

What matched: A1's arithmetic in `trail/phases/phase-2.md`. The difference of the two medians is 0.0858 s, recomputed from the line (executed). The medians of `process_s`, `inproc_s`, `inproc_git_s` and `build_s` are 1.177, 1.091, 1.087 and 0.684 (read against the quoted repetitions). Each of the five per-repetition differences and the products 19 x 0.086 = 1.63 s, 19 x 0.113 = 2.14 s and 66.4 / 1.63, about 40, check out. The predicted saving is below D5's 6.60 s on every reading the phase gives, so phase 2 took the branch of *Scope* item 7 as D5 states, converted no case and changed no docstring.

What matched: H6 holds every part the row names except the command, which finding 2 takes up. It has a title with the prefix of the pull request that would close it, the module and the class, each part of A1's median case in seconds, the two counts of `git` processes, a change proposed for the larger part, and the run.

What matched: the fold `56b36a068` writes into H1 and A7 the traced run's exit code, which phase 1's build added as `process_traced_exit` (read, `git show 56b36a068`). Row 2 of `frame/plan.md` *Judgments of the run* records the fold and its grounds. Nothing else in the frame changed in that commit.

What matched: the work item has no `changelog.md`, and that is no defect. `docs/layout/the-record-layout.md` gives the fragment as "this work item's entry in the next release's notes", and the base receives nothing outside this work item's records, so no user meets a change. `skills/code-review/scripts/pr_body.py:833` and `:834` write "`changelog.md` is not in this work item." under `## What changed` where the file is absent, so the pull request body says so rather than refusing. `skills/settle/scripts/settle.py`'s `notes` (read at `:681` and `:682`) reads a directory with no fragment as one with no note to read, and removes it with its reason named. `CONTRIBUTING.md:67` says no CI step reads a fragment. The closest rule, `docs/layout/the-record-layout.md` *A commit after the build brings its changelog fragment along*, has a commit that changes nothing a release note states owe the fragment nothing. *Operational impact* states the `Part of #1792` the pull request will carry, and A8 states it too (read).

What matched: the records still pass the checks that read a work item's directory. `bin/test tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_release_hygiene.py -q` in the round's clone at `c16bca35d` printed `59 passed` and exited 0 (executed). Phase 2's suite claim, `1378 passed, 16 skipped`, was read and not re-run, since the narrow file it covers is at the base's bytes.

Gaps in cases that hold no fact the frame states: none, since the branch adds no case.

## Not judged

| What | Location | Who answers |
|---|---|---|
| What becomes of #1792 once this merges as `Part of #1792`. On 2026-12-03 `gh issue view 1792` printed it open in the release's milestone. `.github/scripts/close_issues_on_release.py` closes only the issues that a merged pull request's keyword names, so a `Part of` line leaves #1792 open after the release. `docs/releasing/release-checklist.md` *The release's milestone is closed* has the release check print a release milestone that stays open, and `docs/releasing/issues-and-milestones.md:117` names an issue left under `Left to a later release:` with why. No record of this work item says whether #1792 is closed as answered by its step 1, moved to a later release, or replaced by H6 where Q1 opens it. Q1's two options leave #1792 open in both. | `frame/plan.md` *Operational impact*; `frame/questions.md` Q1 | the orchestrator, and the person through Q1 |
| The prefix of the pull request's title, whose row of `frame/plan.md` *Judgments of the run* is not yet written. The base receives this work item's records alone, and the table of `skills/commit-pr-convention/SKILL.md` gives that `chore:`, where the issue, the branch and the milestone's `Number:` paragraph read `perf:`. | `frame/plan.md` *Judgments of the run* | the orchestrator, and the inspector at step 4 |
| The full suite, the repository-wide lint and the typecheck. Contract rule 2 gives the broad gate to the orchestrator, so this round's runs stayed narrow and the suite is `unverified`. | the work item at HEAD | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_arms.py -q -rs --no-fold-skipped -p no:xdist`, first attempt, in the round's clone at `c16bca35d` | The probe's star import of `test_chain_check` collected that module's classes, and its own case errored at setup for want of `_branch_template`. That attempt settled nothing, and the probe's imports were then named one by one. |
| the same command, with `_branch_template`, `branch`, `ready`, `check`, `small_pass` and `confirming` imported by name | It built the state of `test_accepts_a_small_pass_the_inspection_confirms`, wrapped `subprocess.run` and called `chain.main` once through the module's `check`. The run exited 0 and made 38 calls. By the stack of each call: `records` 19, `round_records` 1 with its caller cut off, `broad_gate` 5 called from `_checked`, `declared_for_this_branch` 3, `inspection` 1, and 9 more from `_checked`'s own reads, `rule_changes_of` and `originals_of`. `broad_gate > follows > touched` and `_checked > read_record` are among them. The verb column of the probe printed the `-C` path instead of the verb, so the verbs were read from the code at `chain_check.py:584` and `:1042`. |
