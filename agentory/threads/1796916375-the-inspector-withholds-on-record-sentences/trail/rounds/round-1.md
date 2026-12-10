# Review round 1: 1796916375-the-inspector-withholds-on-record-sentences

```iadd
target: 37f5635a0 against release/next
```

The diff is read from the merge base `789eeec8f`, which is the tip of `origin/release/next`, so only this item's changes show. This is the first round, so it carries no fact from an earlier round. Every verdict below was reached at the target.

The chain check printed one notice on a test pin, at `frame/design.md:185`:

> a test pins text this operation takes out of `docs/running/the-broad-gate.md`: `tests/behaviour/test_the_inspector_inspects.py:906` holds "with nothing else running", and the `to` does not

That notice gives no finding. Line 906 is `for gone in ("with nothing else running", ...)`, an assertion that the words are absent from `skills/code-review/gate-to-pull-request.md` (`tests/behaviour/test_the_inspector_inspects.py:883-907`, read). It pins nothing of `docs/running/the-broad-gate.md`, so the settle's operation on that document breaks no case.

## Findings

### 1. A run after an earlier verdict reads the base's commits that a merge brings as fixes no round read

```iadd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:344`, `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/frame/design.md:146`, `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/changelog.md:5`
evidence: executed `git diff --ignore-submodules=none --stat 3c67ed044..37f5635a0`, `git log --oneline --no-merges 3c67ed044..37f5635a0` and the same with `^origin/release/next`; read `agents/inspector.md:330-362`, `skills/code-review/orchestration.md:551-590`, `agents/inspector.md` step 5
```

Why it matters: the rule *The inspection covers HEAD, and a re-run audits what came after* has the inspector read `git -C <root> diff --ignore-submodules=none <target>..HEAD` whole. It then reads "a commit that touches a path outside `agentory/threads/<item>/`" in that diff "as step 4 reads a close or a fix no round read" (`agents/inspector.md:344-349`). A two-dot diff and the plain log of `<target>..HEAD` include every commit that a merge of the base brings in. `skills/code-review/orchestration.md:551-590` spawns the inspector again after such a merge wherever its resolution changed a path. That run then starts in this rule, because `inspection.md` already holds a verdict block. The rule names the merge's resolution as a separate read, but it does not exclude the base's commits from "a commit". Step 4 reads a fix no round read "against the issue, the frame and the two judged clauses" and withholds where they do not hold. Another item's commit fails all three. So the inspector either withholds on work that each base commit's own pull request already inspected, or reads the base's whole diff before it sets it aside. That is the cost this issue cuts. Step 5's listing, `<named>..<audited> ^<base>` with `--no-merges`, already keeps the base out, and this rule does not.

I ran the case on this branch. Take `3c67ed044` as the earlier block's `target:`. Merge `b69b1492d` follows it. `git diff --stat 3c67ed044..37f5635a0` printed `28 files changed, 1999 insertions(+), 26 deletions(-)`, and most of those lines are #1943's. `git log --no-merges 3c67ed044..37f5635a0` listed 4 commits, and #1943's `789eeec8f` touches paths outside the work item. With `^origin/release/next` added, it listed this branch's 3 commits.

The same class reaches each statement of the reading. Two others stand: handover H2 in `frame/design.md:146` ("`git diff <the newest block's target>..HEAD` whole. Of that diff it reads a commit outside the records as step 4 reads a close or a fix no round read") and the changelog bullet at `changelog.md:5`, which the release note carries. `git grep -n -F 'a fix no round read'` over `agents/` `skills/` and the work item is a sample of the fact's wording. A statement in other words would escape it.

```markdown
- the branch's own commits since that block, listed with
  `git -C <root> log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^<base>`,
  `<target>` being the commit the newest block's `target:` line names. Read
  each one that touches a path outside `agentory/threads/<item>/` as step 4
  reads a close or a fix no round read. Read each sentence that
  `git -C <root> diff --ignore-submodules=none <target>..HEAD -- agentory/threads/<item>/`
  adds or rewrites in a record step 4 lists against HEAD, as step 4 reads
  one. Read the resolution of each merge of the base as this rule reads it
  above, and not the base's commits it brings, which each passed their own
  inspection. Then re-run the claims whose coordinates those commits touched.
```

The fix pass also changes H2 and the changelog bullet to say the same thing. It must keep these two cases, which `tests/behaviour/test_the_inspector_inspects.py::test_a_run_after_a_verdict_reads_its_reasons_and_the_diff_since` pins: `<target>` comes from the newest block, and the read stays whole for the branch's own changes. The diff limited to the work item's directory keeps H2's reading of the repair's own sentences (A8).

```iadd
verdict: fixed bac3996fd
answer: The rule *The inspection covers HEAD, and a re-run audits what came after* of `agents/inspector.md` now lists the branch's own commits since the newest block's `target:` with `git -C <root> log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^<base>`, reads the records through `git -C <root> diff --ignore-submodules=none <target>..HEAD -- agentory/threads/<item>/`, reads each merge of the base by its resolution and none of the base's commits it brings, re-runs the claims those commits touched, and reads a confirmed close again where a listed commit touched it, as the folded H2 states; step 4's sentence on naming a close again says "the commits since that block". `changelog.md` line 5 and the second `### Process changes` row say the same; H2 at `frame/design.md:146` was the fold's. The replaced whole diff handled six kinds, listed from the replaced lines: the branch's own commits outside the records, kept by the listing and held by the new A7 case `test_a_run_after_a_verdict_reads_the_branchs_own_commits_and_no_base_commit` (seen red at `36610c0dd` on its first line, the listing); the sentences the range adds to an outgoing record, kept by the narrowed diff and held by `test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records`, which passed before the change; a merge's resolution, kept and held by the new case; a submodule pointer the branch moved, kept by the listing's flag, which the new case pins; a range of closing records alone, kept and held by `test_a_run_after_a_verdict_names_its_confirms_and_audits_after_none`; and the base's commits a merge brings, dropped, which is the defect. `agentic mutate agents/inspector.md` at `bac3996fd` with `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -x -p no:xdist -k 'run_after_a_verdict or step_4_compares or title_prefix'"` gave 8 mutants, 8 red, 0 SURVIVED, six of them on this fix: `^<base>` dropped, `--no-merges` dropped, the directory dropped from the diff, "none of the base's commits" made "each", "those commits touched" made "it touched", and step 4's "the commits since" made "the diff since". The bullet holds its two commands in a fenced block, since inline they passed the wrap limit of `tests/behaviour/test_docs_line_wrap.py`. `git grep -n -F 'a fix no round read' -- agents skills agentory/threads/1796916375-the-inspector-withholds-on-record-sentences` run again after the fix prints `changelog.md:5` and H2, which now state the listing; `frame/design.md:58`, which counts how catches were found; `frame/plan.md:35`, a `rejected` row on the whole diff; `trail/phases/phase-2.md:5` and `:55` and `round-1.md`, which state their own commits; and `skills/code-review/gate-to-pull-request.md:280`, the small repair's reader, which stays. In `trail/phases/phase-2.md` mutants 4 and 5 ("whole" dropped from the diff command, and "re-run the claims whose coordinates it touched") state the rule at `a525fa8d3`; HEAD holds the listing instead.
```

### 2. No party reads the title's prefix row before the merge any more, while `commit-pr-convention` says the inspector names a wrong prefix

```iadd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:90`, `skills/commit-pr-convention/SKILL.md:150`, `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/frame/design.md:145`, `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/changelog.md:3`
evidence: executed `git grep -n -i prefix -- agents/inspector.md` (prints nothing); read `skills/implement/orchestration.md:74-77`, `agents/inspector.md:62-79`, `agents/inspector.md:90-115`, `skills/commit-pr-convention/SKILL.md:150-154`, `docs/forms/the-inspection.md:26`
```

Why it matters: the orchestrator writes the row of `frame/plan.md` *Judgments of the run* that grounds the pull request's title prefix after the last round, just before `agentic gate --preflight` (`skills/implement/orchestration.md:74-77`). So no round reads it. Before this change the inspector's step 2 read `frame/plan.md` whole and step 4 set the parties against each other. `skills/commit-pr-convention/SKILL.md:150-154` relies on that: "`agents/inspector.md` step 2 reads that row with the plan, so a prefix the change does not bear out is a disagreement the inspector can name". At the target, step 2 reads only the correction rows of *Judgments of the run* (`agents/inspector.md:68-69`). Step 4's list of outgoing records leaves the prefix row out (`agents/inspector.md:90-97`). Step 4 also tells the inspector to "Compare none of them with another or with HEAD" for every other record sentence (`agents/inspector.md:111-112`). So a `fix:` prefix on an agent's redefinition now reaches the base unread by any party, and the prefix sets the release's version step. Yet the row meets H1's own test: `agentic pr-body` quotes its `Judgment` and `Grounds` cells into the body (`docs/forms/the-inspection.md:26`), and a person reads them after the verdict. H1 (`frame/design.md:145`) and the changelog's list (`changelog.md:3`) leave the row out in the same way. `git grep -n -i prefix -- agents/inspector.md` prints nothing, so no other sentence of the definition reads it.

The fix that keeps the behaviour adds the row to the list, in the step, in H1 and in the changelog list. It also adds the row as a member to `test_step_4_compares_only_the_outgoing_records`. In `agents/inspector.md` step 4:

```markdown
   records are the records of the work item that a script, the settle or
   a person outside the run reads after your verdict: of
   `frame/design.md`, `## Rule changes`, `## Removes` and its pact anchor
   table; of `frame/plan.md`, the rows of *Phases* and *Operational
   impact*, and the row of *Judgments of the run* that grounds the title's
   prefix, which `agentic pr-body` quotes in the body; the rows of
   `frame/questions.md`; a keep file of the frame;
```

Step 2 then reads that row with the correction rows. If the owner prefers to leave the prefix unread, then `skills/commit-pr-convention/SKILL.md:150-154` must say that no party reads the row, and `## Removes` must gain a row for the reading. The owner should choose, because the prefix decides the version.

```iadd
verdict: fixed bac3996fd
answer: Step 4 of `agents/inspector.md` lists the row of `frame/plan.md` *Judgments of the run* that grounds the pull request title's prefix among the records that leave the work item, "which the pull request body quotes and no round reads", as the folded H1 states. The step names the body and not `agentic pr-body`, since `test_the_inspector_reads_no_body_and_withholds_on_none` holds the definition to naming that command nowhere, which the first wording failed. Step 2 reads the row with the other records step 4 lists. `skills/commit-pr-convention/SKILL.md` lines 150 to 154 now say that step 4 reads the row among the records that leave the work item, so a prefix the change does not bear out is a `withheld` reason. `changelog.md` line 3 lists the row. The cases are `test_step_4_compares_only_the_outgoing_records`, which gains the row as a member, and `test_the_title_prefix_row_is_read_as_a_record_that_leaves`, both seen red at `36610c0dd`. `agentic mutate` at `bac3996fd` turned red on "grounds the pull" made "names the pull" and on the body's clause dropped (the run named under finding 1), and on `skills/commit-pr-convention/SKILL.md` with "step 4 reads that" made "step 2 reads that" under `-k title_prefix`. `git grep -n -i "step 2 reads that row\|prefix row" -- agents skills ':!skills/*/scripts'` prints no line that gives the row to step 2.
```

### 3. The chain check's messages still tell the orchestrator to run the gate before it spawns the inspector

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:2053`, `skills/code-review/scripts/chain_check.py:2136`, `skills/code-review/scripts/chain_check.py:1768`, `skills/code-review/scripts/chain_check.py:2751`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <worktree> --worktree` at the target, and `git grep -n -i -E "after the gate's run|after the (orchestrator's )?broad run|before it spawns the inspector, and|inspector writes (it|them) after" -- '*.py'`
```

Why it matters: the diff makes the broad run and the inspector start together (`skills/code-review/gate-to-pull-request.md:131-144`), and `## Removes` takes out "the order gate, commit, then spawn". The check's own messages still state the old order. The preflight and the pull request's check print both of them while the work item has no gate record and no inspection, which is the state of every work item at its first preflight. I ran the check at the target and it printed:

- `trail/gate.md:0  git carries no gate record: the orchestrator runs `agentic gate --base <base> --record <item>` before it spawns the inspector, and the run writes it on a green run` (`chain_check.py:2053-2055`)
- `inspection.md:0  the work item is not cleared: git carries no inspection file; the inspector writes it from `templates/records/sdd-inspection.md` after the orchestrator's broad run` (`chain_check.py:2136-2138`)

The orchestrator reads these lines at the step where it starts the tail. Each one tells it to do the opposite of the step it is following. Contract rule 14 treats a message as text a person or agent acts on. Phase 3's search for the old order (`gaps.md` `## Not done`, third bullet) ran on other wordings and did not reach "before it spawns" or "after the orchestrator's broad run". The `git grep` above also prints the docstring of `records` at `chain_check.py:1768` ("since the inspector writes them after the gate's run") and the comment at `chain_check.py:2751`, which state the same order. The search is a sample under contract rules 12 and 19. `skills/verify/scripts/broad_gate.py:73` and `:211` and `skills/code-review/scripts/pr_body.py:13` say the preflight and `agentic pr-body --records` come before the spawn. Those sentences are still true, so they stay.

```python
                "git carries no gate record: the orchestrator starts "
                "`agentic gate --base <base> --record <item>` beside the "
                "inspector's spawn, and the run writes it on a green run",
```

```python
                f"{NOT_CLEARED}: git carries no inspection file; the inspector "
                "writes it from `templates/records/sdd-inspection.md`, spawned "
                "beside the orchestrator's broad run",
```

The docstring at `chain_check.py:1768` and the comment at `:2751` change the same way: "since the inspector writes them beside the gate's run". The fix pass pins the two messages in `tests/skills/test_chain_check.py`, where the cases on an absent gate record and an absent inspection stand, as contract rule 14 asks.

```iadd
verdict: fixed bac3996fd
answer: `skills/code-review/scripts/chain_check.py` now says "the orchestrator starts `agentic gate --base <base> --record <item>` beside the inspector's spawn" where git carries no gate record, and that the inspector writes `inspection.md` "spawned beside the orchestrator's broad run" where git carries none; the docstring of `records` and the comment at the `--inspecting` notice say "beside the gate's run". `tests/skills/test_chain_check.py::test_an_absent_gate_record_and_inspection_name_the_tail_as_it_runs` pins both messages whole, seen red at `36610c0dd` on the gate's message; the two cases that read "git carries no inspection file" still pass unchanged. `agentic mutate skills/code-review/scripts/chain_check.py` at `bac3996fd` with `--tests "bin/test tests/skills/test_chain_check.py -q -x -p no:xdist -k absent_gate_record_and_inspection"`: 3 mutants, 3 red, 0 SURVIVED. The finding's `git grep -n -i -E "after the gate's run|after the (orchestrator's )?broad run|before it spawns the inspector, and|inspector writes (it|them) after" -- '*.py'` run again prints only `evals/scripts/rule_cases.py:1042`, a fixture's commit subject for a code commit after its recorded run, which stays. The narrow set: `bin/test tests/text tests/behaviour tests/skills/test_chain_check.py tests/skills/test_broad_gate.py tests/skills/test_pr_body.py tests/lib/test_core.py -q` gave `1891 passed, 23 skipped`, exit 0, at `fbd8271b7`; the broad gate is the orchestrator's and unverified here. The read of the range, at `fbd8271b7`: `agentic range agentory/threads/1796916375-the-inspector-withholds-on-record-sentences --from 37f5635a0 --out /private/tmp/claude-501/s/718953486228/scratchpad/1796916375-the-inspector-withholds-on-record-sentences/fix-1/range.txt --fix-pass` printed `agentic range: 37f5635a07aa87162dd111e523d4a852ee98c981..fbd8271b701bb73a194637f423cdaa600ad9c227`, `wrote: …/fix-1/range.txt, 1221 lines`, `bytes: 156951 in the file, 144214 in its hunks, 12527 in its records`, `bound: 40 lines, printed hunks cut at it: 7`, and the four `not printed whole` lines for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`; the read reached line 1221. Lines 1–104 were read whole; lines 104–346 (the plan, `gaps.md` and round 1 hunks) were read as the changed lines `grep -n "^[-+]"` printed of them, cut at 260 columns, with the round record read whole beforehand by `cat`; lines 347–1221 were read as the lines `grep -n "^[-+@=]"` printed, cut at 200 columns, and `sed -n 825,838p` whole, every one of those lines being this pass's own or the fold's. No statement HEAD contradicts was found in a file the pass writes. Two `gaps.md` rows were rewritten at `fbd8271b7` as the fold names: the tail's real-path row is a later act first applied by the first run under a release that carries this work, whose orchestrator answers it, and the `## Not done` item says H4 names step 5. The searches above are samples: a sentence stating the old reading or order in other words escapes them.
```

## Confirmations

What matched: whether the change does what the issue asks. Asked 1's reading is posted on #1925 (comment of 2026-12-10T15:42) and on #1922 (comment of 2026-12-10T15:17), both read with `gh`. Asked 3 and 5 stand in `agents/inspector.md:90-115`, which reads only the outgoing records against HEAD and the issue and holds them to the proofer's test, and in `agents/proofer.md:181-185`. Asked 4 stands in `skills/code-review/gate-to-pull-request.md:131-144`, where the gate starts in the background with the inspector spawned at the same commit, and in `agents/inspector.md` step 5, which reads the gate's record once before the verdict. Asked 2 stands in `skills/code-review/gate-to-pull-request.md:117-125`, where `agentic unverified` runs before the preflight. The tail after a withheld verdict is cut in `skills/code-review/gate-to-pull-request.md:257-293`, where a repair small by count goes to the inspector, matching what `skills/code-review/scripts/chain_check.py:1756-1770` already passes. Read, apart from finding 2 on a reading that was dropped.

What matched: whether what worked before still works. `bin/test` over the seven modules the diff changes or that read a changed path (`tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_review_axes.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/evals/test_rule_cases.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, `tests/lib/test_core.py`) gave `260 passed` in the clone at the target. `python3 evals/scripts/rule_cases.py --out` regenerated the inspector cases, and `diff -r` against `evals/behaviour/inspector` exited 0. `agentic pr-body --records`, which now runs before `trail/gate.md` exists on a first tail, writes the absent-record lines and refuses nothing for that file (`skills/code-review/scripts/pr_body.py:1184-1194`, read). Executed, apart from findings 1 and 2.

What matched: whether the tests protect the change. The diff narrows one case: `test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` now pins the repair after a failing broad run only by its sentence that sends the repair to the repair path. Breaking that sentence in the clone failed it, and it also failed `test_a_record_with_no_run_yet_is_read_again_after_the_gate` (*Probes*). The other moved cases find the same text by a new lead, and a move owes no break. Executed.

## Nits

| What differs | Location |
|---|---|
| The second row of `## Not verified` and phase 3's *Verified by* cell give the tail on the real path to the orchestrator, "by running this work item's own tail as H3 states". The run's last *Judgments of the run* row makes the same run a later act, first taken by the next release's run. The fold the orchestrator names in that row rewrites both. | `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/gaps.md:6` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate. The suite, the lint and the format check are `unverified` in this round, which ran seven modules only | `agentory/config.json` `Broad gate` | the orchestrator, by its broad run |
| The eval run of A1, which spawns the inspector, and the side-by-side tail on the real path (A9 to A12) | `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/gaps.md` `## Not verified` | the orchestrator, as the open rows and the plan's *Judgments of the run* give them |
| Whether the inspector's re-runs and its `inspection.md`, where its clone is the branch worktree, make the suite fail more often beside the gate | `frame/questions.md` Q1 | the measurement of #1940 |
| The cases on Linux and Windows | `gaps.md` `## Not verified`, third row | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py tests/evals/test_rule_cases.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/lib/test_core.py -q`, in a `git clone --no-local` at the target | `260 passed`, exit 0 |
| The sentence of `skills/code-review/gate-to-pull-request.md:239-243` that sends a repair after a failed gate to the repair path, replaced through `Edit` with "Run the broad gate again after the repair.", then `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py -q -p no:xdist`, and the file restored | `2 failed, 140 passed`: `test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` and `test_a_record_with_no_run_yet_is_read_again_after_the_gate` |
| `python3 evals/scripts/rule_cases.py --out <scratch>/gen`, then `diff -r <scratch>/gen/inspector evals/behaviour/inspector` | exit 0 and exit 0: the committed cases are what the generator writes |
| `git diff --ignore-submodules=none --stat 3c67ed044..37f5635a0`; `git log --oneline --no-merges 3c67ed044..37f5635a0`, with and without `^origin/release/next` | `28 files changed, 1999 insertions(+), 26 deletions(-)`; 4 commits, #1943's `789eeec8f` among them; 3 commits with the base left out (finding 1) |
