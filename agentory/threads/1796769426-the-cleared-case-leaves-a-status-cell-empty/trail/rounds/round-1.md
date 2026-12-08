# Review round 1: 1796769426-the-cleared-case-leaves-a-status-cell-empty

```iadd
target: 98de3c2fc against release/next
```

The round reviewed the whole range `6b7947e95..98de3c2fc`, the commit the branch was cut from to HEAD. Stage 1 held the build to `frame/design.md` *Scope* items 1 and 2, the rows S1 to S3, the handover H1 and the `chosen` row of `frame/plan.md` *Alternatives considered*. Stage 2 read the generator change, the new case and the four regenerated scaffolds. This is the first round, so no fact was carried from an earlier one, and every coordinate below was opened at the target.

## Findings

### 1. The new case reads the plan from the working tree, so a plan filled after the closing commit passes it while HEAD holds the placeholder

```iadd
severity: should
kind: promise not shown
location: `tests/evals/test_rule_cases.py:176-182`, `tests/evals/test_rule_cases.py:143`, `agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty/changelog.md:3`
evidence: executed `bin/test tests/evals/test_tmp_status_at_head.py tests/evals/test_rule_cases.py -q -s -p no:xdist -k "tmp_head or plan_names_the_build or no_pr_md"` in a scratch clone at 98de3c2fc with the generator's plan `fill` moved after the closing commit; read `tests/evals/test_rule_cases.py:141-182`, `frame/design.md:21`
```

Why it matters: `frame/design.md` *Scope* item 2 promises a case that asserts phase 1's Status cell "at the clone's HEAD", and S1 reads the cell "when a reader opens `frame/plan.md` at HEAD". The inspector under eval reads the committed records, so the commit is what the promise is about. The case at `tests/evals/test_rule_cases.py:176-179` opens the file in the working tree with `plan.read_text(...)` and never asks git what HEAD holds. Its docstring at line 143 and the changelog's sentence "reads the cell at HEAD" both claim the HEAD reading.

The probe moved `fill(f"{folder}/frame/plan.md", built)` in `evals/scripts/rule_cases.py:998` to after the closing `git add -A` and commit. The scaffold of `rule-inspector-no-gate` then left the working tree's row reading the build's commit and HEAD's row reading `b0b0b0b`. The new case and `test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body` both passed on that mutant (3 passed). So the commit-against-tree half of the promise has no case that can fail. In the cleared, false-red and stale-gate cases a later `git add -A` sweeps the filled plan into the gate commit, which hides the same mutant differently: the plan at the commit `trail/gate.md` names would still hold the placeholder.

The code at the target keeps the promise: the fill stands before the commit at `evals/scripts/rule_cases.py:998-1001`, and the case went red against the generator of `6b7947e95` (see *Probes*). The defect is the guard, not the fixture.

The fix reads the plan from HEAD. The relative path is the one the glob found, and the case's subprocess already runs in the scaffold's directory, so no OS boundary changes beyond the existing `cwd`.

```python
            plan = next(where.glob("agentory/threads/*/frame/plan.md"))
            at_head = subprocess.run(
                ["git", "show", f"HEAD:{plan.relative_to(where).as_posix()}"],
                cwd=str(where),
                capture_output=True,
                text=True,
                check=True,
            ).stdout
            rows = [
                [cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in at_head.splitlines()
                if re.match(r"\| 1 \|", line)
            ]
            assert [row[-1] for row in rows] == [build[0]], (name, rows)
```

With that change the docstring at line 143 and the changelog's "reads the cell at HEAD" become true, and neither needs another edit.

```iadd
verdict: fixed 5f2ccfcfbcacff38f08a11a52a485c4d55c03f8a
answer: The case now reads the plan through `git show HEAD:<path>` in the scaffold's directory, the paste-ready fix as written (read against the case's loop and its `cwd`; the docstring and the changelog's "reads the cell at HEAD" are true as they stand, so neither changed). Shown red by contract rule 15 on the mutant the finding names: `bin/agentic mutate evals/scripts/rule_cases.py` with one `--replace` taking the plan's `fill` out from before the closing commit and putting it after it, `--tests "bin/test tests/evals/test_rule_cases.py -x -p no:xdist -k plan_names_the_build"`, failed at `tests/evals/test_rule_cases.py:189` (the Status assertion, the placeholder at HEAD); the first try, two `--replace` pairs, was one mutant each and showed the add-after alone equivalent, so the move is one pair. The file's 19 cases and `bin/test tests/evals tests/behaviour/test_the_inspector_inspects.py tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -q` (229 passed) are green. No mutant of the fix survives. Phase 1's record states the three mutants of the phase and stands as it reads of its commit. The account of the read of the range, HEAD 5f2ccfcfb: `bin/agentic range agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty --from 98de3c2fc --out <scratch>/range-fix.txt --fix-pass` printed 105 lines and I read lines 1 to 105; the one hunk cut at the bound, the test's, I read whole through the printed unit; `routing.md`, `frame/questions.md` and the frame files' unchanged lines were not printed, so I read them by their hunks only. Statements left standing: none contradicted. `gaps.md` and `changelog.md` read whole, and both still say what HEAD holds.
```

### 2. Handover H1 says `one_phase_plan`'s signature stays as it is, and the build gave it a third argument the plan allowed

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty/frame/design.md:37`
evidence: read `frame/design.md:37`, `frame/plan.md:17`, `evals/scripts/rule_cases.py:142-153`; executed `python3 evals/scripts/rule_cases.py` in a scratch clone at 98de3c2fc, then `git status --porcelain`, which printed nothing; executed `git grep -n -F "signature" -- agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty`
```

Why it matters: H1 reads "`one_phase_plan`'s signature and what it returns for its other callers stay as they are." At the target the function is `one_phase_plan(name, delivers, status="")` (`evals/scripts/rule_cases.py:142`). `frame/plan.md:17` leaves to the build "whether `one_phase_plan` takes an argument for the cell", and the build took that option. So a frame sentence that says what the work does is contradicted by HEAD on its plain reading, and the design and the plan disagree on one fact. `agents/inspector.md` step 4 withholds on either. H1's intent holds: the proofer, crafter and rename cases call the function with two arguments, and regenerating every scaffold at the target left the tree unchanged, so its output for them is byte for byte what it was. The only reading that clears H1 takes "signature for its other callers" to mean the call they make, which is the second reading the inspector should not have to choose.

The search for "signature" in the work item's records printed only `frame/design.md:37`. That search is a sample: a sentence stating the same fact in other words would escape it. The phase record cites H1 for the byte-for-byte output (`trail/phases/phase-1.md:7`) and states the argument correctly, so it needs no change.

```markdown
H1. Each call of `one_phase_plan` that stood at `6b7947e95`, with two arguments, stays valid and returns byte for byte what it returned; a third argument for the Status cell, defaulting to empty, is the build's to add.
```

```iadd
verdict: fixed ccd6bdb6e
answer: The orchestrator, who framed the item, folded H1 in ccd6bdb6e to the paste-ready sentence's meaning (read: `git show ccd6bdb6e` and the hunk of the range file, `frame/design.md:37` at HEAD now says a call with two arguments stays valid and a third argument for the Status cell is the build's to add). The build's code takes it as it stands, so no code changed for this finding; the phase record's `trail/phases/phase-1.md:7` states the argument correctly.
location: `agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty/frame/design.md`
```

## Confirmations

What matched: *Scope* item 1 and the `chosen` row of `frame/plan.md:13`. The closing commit of each inspector case writes the plan again from `one_phase_plan(..., BUILD_SHA)` plus `INSPECTOR_PLAN_TAIL` (`evals/scripts/rule_cases.py:970-976`, `996`), and `fill` puts `$build` into the cell (`998`) as it does for the round record (`997`). The frame commit still writes the empty cell (`960-962`, `983`), as `## Removes` says. Read.

What matched: the four regenerated scaffolds are the generator's output. `python3 evals/scripts/rule_cases.py` in a scratch clone at the target left `git status --porcelain` empty, so every committed scaffold, the proofer, crafter and rename ones included, matches the changed generator. Executed.

What matched: S1 and S2, and the build's `seen red` claim. The new case passes at the target (`bin/test tests/evals/test_rule_cases.py -q`, 19 passed), and run against the generator of `6b7947e95` it failed on `assert [''] == ['8b1d40bc8af...']`, the empty cell, the line of the guard it names. Executed.

What matched: S3. `test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body` is unchanged and passes, and `scaffold_files` applies the second heredoc and the plan's `sed`, so a plan that kept `b0b0b0b` would fail it. Executed and read.

What matched: the build's mutation claim of three mutants killed (`trail/phases/phase-1.md:6`). Each of the three leaves the cell empty or holding `b0b0b0b` in every case, which the case's last assertion refuses. Read, not run again; finding 1 names a fourth mutant, the fill after the commit, that survives.

What matched: the frame's choice of the build's commit over the closing commit for the cell. `skills/implement/SKILL.md` *Document layout* says a closed phase's cell names "the commit that closed it". A commit cannot name its own hash, and this work item's own plan names its build commit `25e23a054` the same way. The fixture follows that practice. Read.

What matched: the fold of 98de3c2fc. `routing.md` raised the Review row to the review chain, and its *Why this way* bullet names the regenerated scaffolds that the diff holds. *Scope* item 1 names them, the *Grounding* row that held the change to one file is gone, and the *Judgments of the run* row records the raise against *A small change*. The claim in the orchestrator's hand-over and in the crafter's phase record that the scaffolds were a gap of the frame holds against `git diff --stat 6b7947e95..98de3c2fc`. Read.

What matched: the closing commit's subject changed to `docs: the phase record, round 1, the changelog and the plan status`. `git grep -n "the phase record, round 1"` finds no grader, test or record that reads the old subject, so no reader breaks on the builder's choice. Executed.

The new case was read against its group. It runs the scaffolds under bash as the neighbouring #1888 case does, but it asserts a fact no case held before, the Status cell. `agentic layout --pairs` prints no pair for `tests/evals/test_rule_cases.py`. Executed.

The axes of concurrency, security and authorization have nothing to read here. The change is a fixture generator and a test that run in a temporary directory, and the one value substituted into `sed` is a commit hash from `git rev-parse`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the target; this round ran only `tests/evals/test_rule_cases.py`, and the suite stays `unverified` | the target | the orchestrator |
| An eval run of `inspector rule-inspector-cleared` on the real path, whether the inspector now clears it | `gaps.md` `## Not verified`, row 1 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_rule_cases.py -q` in the worktree at 98de3c2fc | 19 passed |
| `python3 evals/scripts/rule_cases.py` then `git status --porcelain` in a scratch clone at 98de3c2fc | exit 0, no file changed |
| `bin/test tests/evals/test_rule_cases.py -q -p no:xdist -k plan_names_the_build` in the scratch clone with `evals/scripts/rule_cases.py` restored from 6b7947e95 | 1 failed, `assert [''] == ['8b1d40bc8af...832b2a74225e']` |
| `bin/test tests/evals/test_tmp_status_at_head.py tests/evals/test_rule_cases.py -q -s -p no:xdist -k "tmp_head or plan_names_the_build or no_pr_md"` in the scratch clone with the plan's `fill` moved after the closing commit; the probe ran the no-gate scaffold and read the row from the tree and from `git show HEAD:` | 3 passed; tree row held the build's commit, HEAD row held `b0b0b0b` |
| `bin/agentic layout --pairs` in the worktree | exit 0, no pair names `tests/evals/test_rule_cases.py` |
