# Review round 1: 1797303095-pr-merge-refuses-the-version-pull-request

```iadd
target: 4491546e against release/next
```

The range reviewed is `ead72190..4491546e`. This is the first round, so no fact is carried from an earlier one, and every verdict below was reached at the target. In this record, `<clone>` is a `git clone --no-local` of the branch's worktree in the round's scratch directory, checked out at `4491546e`.

The chain check printed one notice at a line of `frame/design.md`, and the round weighed it as no finding. The notice reads: "this `to` repeats a passage of `skills/implement/routing-question.md`: 1 of its runs of 15 words stand there, one of them "row of frame/questions.md waits on the person's look at the result ( section-citation ), and"". The run stands in the `from` of the same operation (`frame/design.md:99-101`) up to its closing parenthesis, so the change adds only the word "and" to it. Both files state the condition and cite its home, `skills/implement/orchestration.md` *Under agentic*, and neither keeps a passage the other copies.

## Findings

### 1. The frame and the command's docstring say the one-file bound refuses a change taken `direct`, and a one-file change no work item carries passes it

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797303095-pr-merge-refuses-the-version-pull-request/frame/design.md:59`, `skills/code-review/scripts/pr_merge.py:109-111`
evidence: executed `bin/test tests/skills/test_tmp_version_bound.py -q -p no:xdist -s` in `<clone>` (case `test_tmp_one_code_file_no_work_item_carries_is_granted`), and `git grep -n -F 'direct' 4491546e -- skills/code-review/scripts/pr_merge.py agentory/threads/1797303095-pr-merge-refuses-the-version-pull-request/frame`; read `skills/code-review/scripts/pr_merge.py:301-316`
```

Why it matters: `frame/design.md:59`, the first out-of-scope bullet, says of a pull request no work item carries that is not the version move, "such as a change the orchestrator takes `direct` for": "The bound of H1 refuses it, and its merge stays the person's." The docstring of `skills/code-review/scripts/pr_merge.py:109-111` says "The one-file bound keeps the grant to the version move and not to code taken `direct`". `pr_merge.py#_bound` (`:301-316`) reads only the count of the files GitHub lists and whether the one path opens with `agentory/`. The answer `direct` of `skills/implement/routing-question.md` question 1 writes no `routing.md`, and its commits carry `IADD-Routing: no work item`, as the version move's do. So a direct change of one file outside the records root takes this path and passes the bound. The probe served `skills/code-review/scripts/pr_merge.py` as the pull request's one file on the fixture `released` builds. `reads` returned no refusal, and so the command would merge it.

The orchestrator acts on the design's sentence. Reading it, it would run `agentic pr-merge` on such a pull request in the belief that the command refuses it, and the command merges it into the release branch with no inspector having read it. `frame/plan.md:54` (*Operational impact*, **Failure direction**) and `:56` (**What it reads**) already say the right thing: a wrong allow lets in a one-file change, and whether the pull request is the version move is the orchestrator's judgment. `docs/running/what-a-script-gates.md` *The checks* gives that judgment to the orchestrator in the `Agent` cell of the `agentic pr-merge` row. The code holds to H1, so the fix is to the two sentences that claim more than H1 reads. The search printed the two sentences above. It also printed `frame/plan.md:25`, a `rejected` row that no later step acts on, and `:54`, which is right. The search is a sample, since a sentence that says the same in other words escapes it.

```text
skills/code-review/scripts/pr_merge.py, the bullet "A pull request no work item
carries is the version's, by its bound", in place of the sentence opening
"The one-file bound keeps the grant":

  The one-file bound keeps the grant from a pull request of more than one
  file, such as the settle's, and its records-root clause keeps the one
  file from being a `Merge` row the delegation read takes. A change of one
  file outside the records root that no work item carries passes the bound
  whatever it changes, a change taken `direct` among them: whether such a
  pull request is the version move is the orchestrator's judgment
  (`docs/running/what-a-script-gates.md` *The checks*).

frame/design.md *Scope*, out of scope, first bullet, as the statement of a
correction row in frame/plan.md *Judgments of the run*:

  A pull request no work item carries that is not the version move, such as
  a change the orchestrator takes `direct` for. The bound of H1 refuses it
  where it changes more than one file or a file under the records root, and
  its merge stays the person's. A one-file change outside the records root
  passes the bound, and the rule of `docs/running/the-run.md` *The run*,
  which delegates the version's pull request alone, with the orchestrator's
  judgment of what the pull request is, keeps the command off it
  (`frame/plan.md` *Operational impact*).
```

```iadd
verdict: fixed e0aa7a5c
answer: Took the paste-ready docstring text in my own wording. The bullet of `skills/code-review/scripts/pr_merge.py` now says the one-file bound keeps the grant from a pull request of more than one file and its records-root clause keeps the file from being a `Merge` row, that a one-file change outside the records root passes the bound whatever it changes, a change taken `direct` among them, and that whether it is the version move is the orchestrator's judgment (`docs/running/what-a-script-gates.md` *The checks*). The frame half is closed by the correction row at 1ab5f490. Re-ran the finding's `git grep -F direct` at HEAD: the docstring prints only the corrected sentence at line 114, and the frame prints design.md:59 (the corrected bullet), plan.md:25 (a rejected row no step acts on), plan.md:54 (already right) and plan.md:67 (the correction row), with design.md lines 16, 17, 23, 37, 133 and 138 unrelated uses of the word. No case holds a docstring, so none is added; the sentence is the fix and its red is its absence. Sample: the search finds the word `direct`, and a sentence saying the same in other words escapes it.
```

### 2. On a work item's branch that no `routing.md` names, the refusal now says no work item delegated the merge, and it no longer names the missing declaration

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/pr_merge.py:305-309`, `tests/skills/test_pr_merge.py:571-597`, `tests/skills/test_pr_merge.py:880-890`
evidence: executed `bin/test tests/skills/test_tmp_version_bound.py -q -p no:xdist -s` in `<clone>` (case `test_tmp_detached_work_item_checkout_is_told`), and `git grep -n -F 'no work item delegated its merge' 4491546e -- skills tests docs`; read `lib/routing.py:448-488`
```

Why it matters: before this change, a pull request whose checked-out branch no `routing.md` names was refused with `no routing.md names the branch checked out here, so no work item delegated the merge`. That line told the orchestrator what to repair. `lib/routing.py#own_declarations` returns none in three cases: where HEAD names no branch, as on a detached checkout of the right commit; where the work item's `Branch` row names another branch; and where git fails. Each of these now takes the version path. A work item's pull request changes several files, so `_bound` gives the one refusal `the pull request changes <n> files, not one, so it is no version move alone, and no work item delegated its merge`. The probe checked out a delegated work item's commit detached, with GitHub listing two files. `reads` returned that line alone: the work item's own `routing.md`, which reads `Merge` `the orchestrator`, is among the declarations the release brought, so nothing else refuses. Read 3 does not catch it, since HEAD is the pull request's head.

The line is false where a work item did delegate the merge, and it names neither the branch nor the declaration. An orchestrator acting on it concludes that the person kept the merge and hands the pull request over, when the repair is to check out the work item's branch. `frame/design.md` `## Removes`, the first row, removed the old line on the grounds that the refusals of S2 to S7 "say why a merge was not delegated". For a work item's branch, the refusal that fires is S5's, and it says something else. The narrowed case (`tests/skills/test_pr_merge.py:571-597`) pins that line, and its docstring says "The refusal that said no declaration names the branch is gone". The search printed the line at `pr_merge.py:308` and in the cases at `test_pr_merge.py:593`, `:884` and `:889`. It also printed `:314` and `:895`, the records-root line, which is no part of this fix: a work item's pull request never changes one file alone. The search is a sample.

```python
# skills/code-review/scripts/pr_merge.py, _bound
    if len(paths) != 1:
        return [
            "no routing.md names the branch checked out here, and the pull "
            f"request changes {len(paths)} files, not one, so it is no version "
            "move alone, and no delegation of its merge was read"
        ]
```

```python
# tests/skills/test_pr_merge.py: the expected line at :590-594, and the
# "none" and "two" parameters at :882-890, each become
                "no routing.md names the branch checked out here, and the pull "
                "request changes 2 files, not one, so it is no version move "
                "alone, and no delegation of its merge was read"
# (with "0 files" for the "none" parameter). The case's docstring at
# :574-578 says that the refusal names the missing declaration beside the
# count, in place of "The refusal that said no declaration names the
# branch is gone."
```

The fix keeps every refusal the replaced line gave and changes its words only. `frame/design.md` `## Removes`, the first row, then removes a line that the bound's refusal still opens with. The orchestrator corrects that row with a correction row, as for the bullet of finding 1.

```iadd
verdict: fixed e0aa7a5c
answer: Took the paste-ready lines. `pr_merge.py#_bound` now opens its refusal of a count other than one with `no routing.md names the branch checked out here, and the pull request changes <n> files, not one, so it is no version move alone, and no delegation of its merge was read`, so the orchestrator reads that the repair may be to check out the work item's branch. The narrowed case's docstring says the refusal names the missing declaration beside the count, and its expected line and the `none` and `two` parameters of the bound case carry the new text. The class of the defect is every refusal a work item's branch can reach on this path: own_declarations gives none on a detached HEAD, on a `Branch` row naming another branch, and where git fails, and each of those reaches `_bound` first; the records-root refusal is reached only by a one-file pull request, which a work item's never is, so its words stand. Moving the cases to satisfy `agentic layout --check tests`, which refused two classes the build had named after no unit of `pr_merge.py` (a defect of the build, not of the finding), the version cases now stand in `Test_reads` and the two text cases in the new file named on this block's location line. Shown red: `agentic mutate` of `_bound`'s new opening back to the old words failed `test_refuses_a_branch_no_declaration_names_where_the_bound_fails`, and the first run of that mutation, before the S9 case was updated, failed `test_names_each_refusal_together_and_waits_on_nothing`, which read the old first word and now reads `no`. Re-ran the finding's `git grep -F 'no work item delegated its merge'` at HEAD: it prints only the records-root line at `pr_merge.py:321` and `test_pr_merge.py:893`, which stand as the finding says. Mutation of the two text cases, each with its sentence removed from `skills/implement/routing-question.md` and `skills/implement/merge-order.md`, went red.
location: `tests/text/test_the_version_pull_request_is_delegated_in_the_texts.py`
```

### 3. The command's docstring credits read 3 with what read 8 checks

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/pr_merge.py:114-115`
evidence: read `skills/code-review/scripts/pr_merge.py:38`, `skills/code-review/scripts/pr_merge.py:54-55`, `skills/code-review/scripts/pr_merge.py:497-506`; executed `git grep -n -F 'read 3' 4491546e -- skills/code-review/scripts/pr_merge.py`
```

Why it matters: the docstring says "The declarations are read at HEAD, where read 3 has the head hold the base's tip, so every declaration of the base is among them". Read 3 (`:38`) checks that this checkout's HEAD is `headRefOid`. Read 8 (`:54-55`) is GitHub's compare of the base with HEAD, and `reads` makes it at `:504` after the declarations are read at `:498`. `frame/plan.md` *Alternatives considered*, the rejected row on reading at `origin/<base>`, states it rightly: "read 8 confirms that the head holds the base's tip". This sentence is the only ground in the file for why reading the declarations at HEAD misses no `the person` row of the base. A builder who checks it against read 3 finds the claim does not hold there, and would add a fetch or a read the command already makes.

```text
skills/code-review/scripts/pr_merge.py, the last sentence of the bullet "A
pull request no work item carries is the version's, by its bound":

  The declarations are read at HEAD before the checks, and read 8 then
  refuses a head that does not hold the base's tip, so no merge is made
  unless every declaration of the base was among them.
```

```iadd
verdict: fixed e0aa7a5c
answer: Took the paste-ready sentence in my own wording: the docstring now says the declarations are read at HEAD before the checks, and read 8 then refuses a head that does not hold the base's tip, so no merge is made unless every declaration of the base was among them. `git grep -F 'read 3' HEAD -- skills/code-review/scripts/pr_merge.py` prints none now. The claim is a docstring sentence no case holds; reads 8's own cases hold the refusal it names.
```

## Confirmations

What matched: whether the change does what #1986 asks. The issue's *Done when* asks that the version's pull request merge through a command that reads its base, its head and its CI. `reads` (`skills/code-review/scripts/pr_merge.py:459-522`) takes a branch no declaration names through reads 1 to 4, the bound and the release's delegation, and then reads 7 to 9 as before. `Test_the_version_pull_request.test_merges_the_version_move_through_main` runs it to the merge call. Asked 1 and 2 are answered by the release's `Merge` rows and by keeping reads 1 to 4 and 7 to 9. Asked 3 is answered by keeping the version's pull request of its own. Read.

What matched: whether what worked before still works. A branch that one `routing.md` names still takes `_delegation` and `_inspection` as before (`:490-495`), and `_delegation` keeps its lines for one declaration and for two. The case `test_reads_a_work_items_branch_as_it_did` asserts that no file list is asked. The one line that changed for a branch no declaration names is finding 2. Read, and executed through the breaks under `## Probes`.

What matched: whether the tests protect the change at the seams the diff touches. Removing the call of `_bound` from `reads` made 7 cases fail, and removing the call of `_release_delegation` made 6 fail. Putting `origin/<default>`'s tip in place of the merge base in `_release_delegation` failed no case. In this repository's history the two give the same declarations: HEAD minus the merge base and HEAD minus `origin/main` list the same one `routing.md` at the target. The release branch merges into `main` as a merge commit (`frame/design.md` *Grounding*), so a release in that history gives no case a difference to hold. Executed.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite beyond `tests/skills/test_pr_merge.py`, the repository-wide lint and the typecheck: `unverified`, since no agent runs them (contract rule 2) | the whole tree at `4491546e` | the orchestrator, at the broad run |
| The run on the real path, the first merge of a version's pull request through `bin/agentic pr-merge <N>` after this work item merges. `gaps.md` names that act and its party as the phase's *Verified by* cell does, so the open row is no finding | `agentory/threads/1797303095-pr-merge-refuses-the-version-pull-request/gaps.md` | the orchestrator of the run that opens that pull request |
| Which 12 replacements the build's mutation claim ran. The phase record writes them as `--replace <12 pairs>`, so the claim cannot be run again. The round's own breaks under `## Probes` covered the two calls `reads` adds and the merge base | `agentory/threads/1797303095-pr-merge-refuses-the-version-pull-request/trail/phases/phase-1.md` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_merge.py -q -p no:xdist` in `<clone>` at `4491546e`, unchanged, the baseline the breaks are read against | 59 passed |
| The same command, with `refused.extend(_bound(number))` taken out of `reads` (`skills/code-review/scripts/pr_merge.py:497`), restored after | 7 failed: the narrowed case in `Test_reads`, and six in `Test_the_version_pull_request` (the accept, the three `bound_does_not_hold` parameters, the unreadable file list, and the refusals named together) |
| The same command, with `refused.extend(_release_delegation(top, default))` taken out of `reads` (`:498`), restored after | 6 failed: each declaration that did not delegate, no declaration brought, a declaration that will not parse, the two exit-2 cases for the default branch, and the refusals named together |
| The same command, with `_declared(top, fork)` replaced by `_declared(top, ref)` in `_release_delegation` (`:352`), restored after | no case failed; see the third `What matched:` line |
| `bin/test tests/skills/test_tmp_version_bound.py -q -p no:xdist -s` in `<clone>`, one probe file of two cases, run once | passed. `test_tmp_one_code_file_no_work_item_carries_is_granted`: a pull request whose one file is `skills/code-review/scripts/pr_merge.py` got no refusal (finding 1). `test_tmp_detached_work_item_checkout_is_told`: a detached checkout of a delegated work item's commit got the bound's one line only (finding 2). The file imports `Test_the_version_pull_request`, so pytest also collected and passed that class's 14 cases |
