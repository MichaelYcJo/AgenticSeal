# Review round 2: 1796916375-the-inspector-withholds-on-record-sentences

```iadd
target: 391a8e262, fixes 37f5635a0..391a8e262
```

This is a verifying round. It reads the three closes of round 1 against HEAD and the range `37f5635a0..391a8e262`. The range holds no merge of the base (`git log --merges 37f5635a0..HEAD` prints nothing), so it brings no base commit to set aside. The code the range changes is `bac3996fd` alone: `agents/inspector.md`, `skills/code-review/scripts/chain_check.py`, `skills/commit-pr-convention/SKILL.md` and the two test modules. The other commits change only the work item's records: the routing of the findings, the frame fold `36610c0dd`, the `gaps.md` rows of `fbd8271b7` and the close blocks.

Carried from round 1, not established again: its coordinates for where the re-run rule, step 2 and step 4 stand in `agents/inspector.md`, and the base `789eeec8f`, which is still the tip of `origin/release/next`. Round 1 read the work item's records whole at `37f5635a0`. This round read the range's changes to `frame/design.md`, `frame/plan.md`, `gaps.md` and `changelog.md`, and H1, H2, `gaps.md` and `changelog.md` whole at HEAD. It did not read the phase records again. Every verdict below was reached at the target.

The chain check printed the notice of round 1 again on a test pin, now at `frame/design.md:186`:

> a test pins text this operation takes out of `docs/running/the-broad-gate.md`: `tests/behaviour/test_the_inspector_inspects.py:959` holds "with nothing else running", and the `to` does not

That notice gives no finding. Line 959 is in `test_the_gate_and_the_inspector_start_together`, which reads `skills/code-review/gate-to-pull-request.md` (`tests/behaviour/test_the_inspector_inspects.py:925-960`, read). It asserts that the words are absent there. It pins nothing of `docs/running/the-broad-gate.md`.

## Findings

### 1. No case holds which diff a run after a verdict reads the records through, or that it reads each sentence that diff adds

```iadd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_the_inspector_inspects.py:767-779`, `agents/inspector.md:351`
evidence: executed the break of `agents/inspector.md:351` named under `## Probes`, then `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text -q -p no:xdist` in a `git clone --no-local` at the target; read `git show bac3996fd -- tests/behaviour/test_the_inspector_inspects.py`
regression: round-1#1
```

Why it matters: the unit is the case `test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records`, which `bac3996fd` narrowed. Before the fix it asserted "each sentence it adds or rewrites in a record step 4 lists against HEAD as step 4 reads one". In that sentence "it" was the whole diff. The fix rewrote the rule so that `agents/inspector.md:351-352` reads "Read each sentence that the second command adds or rewrites in a record step 4 lists against HEAD as step 4 reads one". It then cut the assertion to begin at "adds or rewrites". So the case no longer pins "each sentence", and it does not pin which of the two commands the records are read through. Design H2 says the run "reads against HEAD each sentence that `git diff <target>..HEAD`, narrowed to the work item's directory, adds or rewrites in a record H1 lists". The fix kept that reading, but it dropped from the case the words that held the reading. The close of round 1's finding 1 claims that this case holds the kept item "the sentences the range adds to an outgoing record". At HEAD the case does not hold it.

I broke the sentence in the clone. "Read each sentence that the second command adds" became "Read no sentence that the first command adds". The inspector cases and `tests/text` then gave `513 passed`, and no case failed. With that text, a run after a verdict would read none of the records the repair wrote. That is row A8's reading: a repair's own sentence that withholds there. `test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit` pins the second command's words, but it does not pin the sentence that sends the records to that command. Each word the break changed lies outside the string the case asserts, so either change alone also passes.

The fix restores the assertion to the whole sentence:

```python
        assert (
            "Read each sentence that the second command adds or rewrites in a "
            "record step 4 lists against HEAD as step 4 reads one"
        ) in rule, rule
```

The case's docstring then names the second command, the diff narrowed to the work item's directory, as where the sentences come from.

```iadd
verdict: fixed 2e2f07f86
answer: `test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records` asserts the whole sentence again, "Read each sentence that the second command adds or rewrites in a record step 4 lists against HEAD as step 4 reads one", as the round's paste-ready fix gives it, and also asserts that the diff narrowed to `agentory/threads/<item>/` stands after the listing of the branch's own commits, so "the second command" resolves to that diff; its docstring names that command as where the sentences come from. Seen red on the round's own break: `agentic mutate agents/inspector.md` at `2e2f07f86` with `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -x -p no:xdist -k repair_wrote_in_the_records"` gave 4 mutants, 4 red, 0 SURVIVED: "Read each sentence that the second command adds" made "Read no sentence that the first command adds" (the round's probe, which passed against the case before the fix), "the second command" made "the first command", "each sentence" made "no sentence", and the two commands of the block swapped. `bin/test tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_docs_line_wrap.py -q` gave `91 passed`, exit 0; the broad gate is the orchestrator's and unverified here. Round 1's close of finding 1 named this case for the kept item "the sentences the range adds to an outgoing record"; at `2e2f07f86` the case holds it. The read of the range, at `2e2f07f86`: `agentic range agentory/threads/1796916375-the-inspector-withholds-on-record-sentences --from 391a8e262 --out /private/tmp/claude-501/s/718953486228/scratchpad/1796916375-the-inspector-withholds-on-record-sentences/fix-2/range.txt --fix-pass` printed `agentic range: 391a8e2626b1227ac88e5ea7a99b5425b3d16eab..2e2f07f8609d7ffa065b9bdd4e909b111e9b2985`, `wrote: …/fix-2/range.txt, 258 lines`, `bytes: 36013 in the file, 23164 in its hunks, 12639 in its records`, `bound: 40 lines, printed hunks cut at it: 1`, and the four `not printed whole` lines for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`; `sed -n 1,14p` and `sed -n 111,258p`, cut at 700 and 300 columns, printed the `gaps.md` hunk, the case's hunk and the two records whole, and lines 15–110, the round 2 record's hunk, were read in place by `awk '/^## Findings/,/^## Confirmations/'` on the record, its finding and its paste-ready fix; the read reached line 258. No statement HEAD contradicts was found in a file the pass writes.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the rule *The inspection covers HEAD, and a re-run audits what came after* (`agents/inspector.md:347-362`) now lists the branch's own commits with `git -C <root> log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^<base>`. It reads the records through a diff narrowed to `agentory/threads/<item>/`, and reads a merge by its resolution and none of the base's commits. For the resolution, "as this rule reads it above" leads to `skills/code-review/orchestration.md:551-560`, whose command is `git show --remerge-diff`, so neither of the rule's two commands has to show a merge. I ran the listing on round 1's own case, `3c67ed044..37f5635a0 ^origin/release/next`. It printed this branch's three commits and not #1943's `789eeec8f`, and the command exits 0 with the flag `--ignore-submodules=none` on `git log`. Step 4 (`agents/inspector.md:207-209`) says "the commits since that block". H2 (`frame/design.md:146`) and `changelog.md` line 5 say the same. `git grep -n -E "target>\.\.HEAD|fix no round read"` over `agents`, `skills`, `docs`, `templates`, `lib` and `evals/scripts` printed only the two new commands, the records-only diff of the small repair at `agents/inspector.md:188`, and `skills/code-review/gate-to-pull-request.md:280`, which cites the rule's "fix no round read" and still holds. That search is a sample. The close's list of the six kinds the replaced diff handled holds against the diff, except the records item, which finding 1 above names. The new case `test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit` failed against `agents/inspector.md` at `36610c0dd` (*Probes*). Executed.

```iadd
confirms: round-1#2
```
What holds: step 4 (`agents/inspector.md:94-97`) lists the row of *Judgments of the run* that grounds the title's prefix among the outgoing records. Step 2 (`agents/inspector.md:69-71`) reads whole "the outgoing records step 4 lists", so step 2 reads the row too, as the close says. `skills/commit-pr-convention/SKILL.md:150-154` now cites step 4. H1 (`frame/design.md:145`) and `changelog.md` line 3 list the row. `skills/implement/orchestration.md:74-77` still has the row written and committed before the preflight, which comes before the spawn. A search for other statements that give the row to step 2 printed none in `agents`, `skills`, `docs`, `templates` or `CONTRIBUTING.md`, and that search is a sample. `test_step_4_compares_only_the_outgoing_records` and `test_the_title_prefix_row_is_read_as_a_record_that_leaves` both failed against the texts at `36610c0dd` (*Probes*). Executed.

```iadd
confirms: round-1#3
```
What holds: the two messages at `skills/code-review/scripts/chain_check.py:2053-2055` and `:2136-2138`, the docstring at `:1768` and the comment at `:2751` now put the gate beside the inspector's spawn. `test_an_absent_gate_record_and_inspection_name_the_tail_as_it_runs` pins both messages whole, and it failed against `chain_check.py` at `36610c0dd` (*Probes*). `git grep -n -i -E "before it spawns the inspector, and|after the orchestrator's broad run|after the gate's run|writes it on a green run|spawned beside the orchestrator|beside the inspector's spawn"`, run outside the work item's records, printed the new message, its case, and `bin/test:24`, `tests/run_tests.py:42` and `skills/verify/orchestration.md:5`, which already state the new order. No statement of the old order was printed. That search is a sample. Executed.

What matched: whether the change still does what the issue asks after the fixes. The fix pass changed no reading that Asked 3, 4 or 5 rests on. It narrows what a run after a verdict reads to the branch's own commits, which serves Asked 3's cut of the path after a withhold. Read.

What matched: whether what worked before still works. In the clone at the target, `bin/test tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py tests/text/test_review_axes.py -q` gave `443 passed`, exit 0. Executed.

What matched: whether the tests protect the change. The fix splits no module. It narrows two cases: `test_a_run_after_a_verdict_reads_its_reasons_and_the_diff_since`, whose dropped facts the new case pins, and `test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records`, whose break finding 1 names. Executed.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate. The suite, the lint and the format check are `unverified` in this round, which ran three modules only | `agentory/config.json` `Broad gate` | the orchestrator, by its broad run |
| The eval run of A1, which spawns the inspector | `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/gaps.md` `## Not verified`, first row | the orchestrator, as phase 1's *Verified by* cell gives it |
| The tail on the real path, rows A9 to A12, which the row and phase 3's cell now give to the first run under a release that carries this work, so the open row is no finding | `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/gaps.md` `## Not verified`, second row | the orchestrator of that run |
| The cases on Linux and Windows | `gaps.md` `## Not verified`, third row | the pull request's CI |
| The fix pass's `agentic mutate` runs, which this round did not run again. It ran again only the `seen red` claims | the answers of round 1's findings 1 to 3 | the inspector, by its sample at step 3 |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py tests/text/test_review_axes.py -q`, in a `git clone --no-local` at the target | `443 passed`, exit 0 |
| In the clone, `git checkout 36610c0dd -- agents/inspector.md skills/code-review/scripts/chain_check.py skills/commit-pr-convention/SKILL.md`, then `bin/test tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py -q -p no:xdist -k "title_prefix or branchs_own_commits or absent_gate_record_and_inspection or outgoing_records or reads_its_reasons or names_its_confirms"`, then the files restored from HEAD | the fix's cases fail: `test_step_4_compares_only_the_outgoing_records`, `test_a_run_after_a_verdict_reads_its_reasons_and_the_diff_since`, `test_the_title_prefix_row_is_read_as_a_record_that_leaves`, `test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit`, `test_a_run_after_a_verdict_names_its_confirms_and_audits_after_none`, and the chain check's case on its gate message |
| `agents/inspector.md:351` "Read each sentence that the second command adds" made "Read no sentence that the first command adds" through `Edit` in the clone, then `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text -q -p no:xdist`, and the file restored | `513 passed`: no case fails (finding 1) |
| `git log --ignore-submodules=none --no-merges --name-only --oneline 3c67ed044..37f5635a0 ^origin/release/next` | exit 0. It lists `37f5635a0`, `c1da9cc18` and `9ffaa021d`, and no commit of #1943 |
