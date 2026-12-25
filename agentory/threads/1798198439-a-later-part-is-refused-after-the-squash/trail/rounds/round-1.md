# Review round 1: 1798198439-a-later-part-is-refused-after-the-squash

```aicd
target: a572ee845afd37a4f1093af85a2e0c3ae9977dae against 7d05d32adadfd18e4e5141c55e60ec5544fa40b1
```

## Findings

### 1. The method warns of a missing `fixed` commit and not of a missing `target:`, so the inspector's diff of a later part ends in a git error

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/merged-in-parts.md:52`, `agentory/threads/1798198439-a-later-part-is-refused-after-the-squash/frame/design.md:79`
evidence: executed `git diff <target of the last record>..HEAD -- <item>` in a clone of a later part that lacks the earlier commits (exit 128, `## Probes`); executed `git grep -n -F "<the last record's target>" -- agents skills docs`; read `agents/inspector.md:173`
```

Why it matters: item 5 tells the orchestrator what the inspector's spawn prompt has to say, because git may hold none of the earlier branch's commits. It names only the commit an earlier close names. The commit on the last earlier record's `target:` line is missing in the same clone for the same reason.

A later part with no round of its own keeps that record as its last. Where a finding of it was fixed in the records alone, `agents/inspector.md:173` has the inspector run `git diff <the last record's target>..HEAD` over the work item's directory and read `changelog.md` by what it prints. In a clone that lacks the commit, git answers "Invalid revision range" and exits 128. No text says what to read in its place, although `lib/earlier_part.py#held_target` has already chosen the commit the check reads from.

The search printed the two lines of `agents/inspector.md` that state the command, and no line that covers a missing commit. It is a sample, since another text may state the same read in other words. The inspector's definition can stay as it is, because the spawn prompt carries what is particular to a later part. Item 5 of the frame's *What the file of a later part states* carries the same sentence and follows the fix.

The replacement below keeps the sentence that `tests/text/test_a_work_item_merged_in_parts_has_a_method.py` pins. The new sentence needs a pin of its own in `STATEMENTS` there.

```markdown
5. **Write in the spawn prompt of the first round, and of the inspector,** that git may
   hold no commit an earlier close names, so such a fix is read in the tree at HEAD.
   Write there too that git may not hold the commit the last earlier record's `target:`
   names. Where it does not, a diff from that `target:` is taken from the commit that
   `git merge-base --all HEAD <base>` prints and that holds the record.
```

```aicd
verdict: fixed e75245e23556117952236ecd42134a1034bbf8f0
answer: item 5 of the method now says that git may lack the commit of the last earlier `target:` and what a diff starts from there, and the frame's item 5 says the same. A case pins the sentence, and it was seen red with the sentence's end taken out.
```

## Confirmations

What matched: the change does what the issue asks. A later part is taken after a squash and after a rebase, in a clone without the earlier commits, with the base merged in cleanly, when it was cut before the earlier merge or from the middle of the earlier branch, and after a merge commit (`## Probes`, and the cases of `tests/skills/test_chain_check.py#Test_held_close`). A close is refused where the base does not hold its number, commit or paths, where only the base's tip holds the record, and where the base took the record out (`lib/earlier_part.py:77`). The method stands in `skills/implement/merged-in-parts.md`, and `skills/implement/orchestration.md:517` sends the orchestrator there.

What matched: what worked before still works. A commit HEAD descends from is judged as at the base, because `held_close` and the reading of `since` in `skills/code-review/scripts/chain_check.py` both ask that first. A merge of the base resolved by hand still owes a verifying round on a later part. `Closings.commit` holds nothing by default, so `agentic close-row` answers as before.

What matched: the tests protect the change in the cases above that the diff treats apart: the squash, the rebase, the clone, each compared value of a close and of a closed row, several shared commits, and a git that fails. The seams are the calls into `lib/earlier_part.py` from the two scripts and the base handed on by `gate_records.py#main`. The build's mutation claims name each of them and run the modules on both sides, so this round broke none again.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: `unverified` | the target | the orchestrator, from the CI run of the target |

## Probes

Each row is a case of one probe file, `tests/skills/test_tmp_later_part.py`, written in the round's clone over the fixtures of `tests/skills/test_chain_check.py` and run once with `bin/test tests/skills/test_tmp_later_part.py -q -s -p no:xdist`. The run gave 9 passed.

| Command | Result |
|---|---|
| `chain_check.py --baseline main` on a small later part that merged a moved base cleanly, after a squash and after a rebase | exit 0 in both; the 300 lines the base brought are not counted |
| the same on a later part whose merge of the base was resolved by hand in `f.txt` | exit 1, the last record refused with "a verifying round is owed" |
| the same on a later part cut before the earlier merge, with the base merged in after it | exit 0 |
| the same on a later part cut from the middle of the earlier branch, so HEAD holds the `fixed` commit and not the last `target:` | exit 0 |
| the same on a later part after a merge commit | exit 0 |
| the same where the work item's directory was renamed between the parts, a case the frame leaves out | exit 1, the close and the `target:` refused. The check reads the old directory as settled and the new one as another work item, whose record the base does not hold, so the issue's second clause covers the refusal |
| `run_path.py <item>` on a later part with 100 lines of code and no inspection of its own, a case the frame leaves out | exit 0; the drawing ends at the earlier inspection, and stderr says no step to come is drawn because HEAD does not descend from the inspected commit |
| `git diff <target of the last record>..HEAD -- <item>` in a clone of a later part that lacks the earlier commits | exit 128, "Invalid revision range" |
