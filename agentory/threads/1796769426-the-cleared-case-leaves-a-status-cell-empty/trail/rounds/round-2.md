# Review round 2: 1796769426-the-cleared-case-leaves-a-status-cell-empty

```iadd
target: 8f35bd4b9, fixes 98de3c2fc..8f35bd4b9
```

This is the verifying round after round 1's fix pass. It answers the two findings round 1 closed and reviews the fix diff `98de3c2fc..8f35bd4b9`. The range holds four commits and no merge: ccd6bdb6e folds H1, 5f2ccfcfb changes the Status cell case, 3643cf5aa commits round 1's record with its closes, and 8f35bd4b9 changes the mark at the foot of `frame/design.md`. The records a later step acts on were read whole at 8f35bd4b9: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md`.

Carried from round 1, not re-established: where the generator writes the inspector cases' closing commit (`evals/scripts/rule_cases.py#inspector_case`), and that the four scaffolds run in the order of `INSPECTOR_RUNS`, with the no-gate case the one whose HEAD is the closing commit. Every verdict below was reached again at 8f35bd4b9.

## Findings

None.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the case `test_an_inspector_cases_plan_names_the_build_in_its_status_cell` now reads phase 1's row from `git show HEAD:<path>` in the scaffold's directory (`tests/evals/test_rule_cases.py:177-188`). The fix pass claimed the paste-ready fix as written and a red on the mutant the finding named, and 5f2ccfcfb holds that change and nothing else. This round re-ran finding 1's `evidence: executed` line in a scratch clone at 8f35bd4b9. It moved the plan's `fill` in `evals/scripts/rule_cases.py:998` to after the closing commit. The case then failed on `rule-inspector-no-gate`, whose row at HEAD held `b0b0b0b`. With the case as 98de3c2fc held it, the same mutant passed. So the HEAD reading is what catches the mutant. The docstring at `tests/evals/test_rule_cases.py:143` and the changelog's "reads the cell at HEAD" are now true, as round 1 said they would be. Executed.

Whether the fix replaced a mechanism is this round's judgment, and it judges that the fix did not. The case still compares phase 1's last cell of the same file against the same commit. The fix chose which revision of that file it reads, the one *Scope* item 2 names ("at the clone's HEAD"), and that is a narrowing to the promise's own coordinate. The round still listed what the replaced line `plan.read_text(encoding="utf-8").splitlines()` handled. First, it read the plan's text as the working tree held it. That is the defect the finding named, and the fix drops it. Second, it decoded as UTF-8, where `text=True` now decodes in the locale's encoding. The text `one_phase_plan` and `INSPECTOR_PLAN_TAIL` write holds no character outside ASCII, and the inspector cases' `delivers` argument, '`shout("")` and its case', holds none either. So no input the case meets decodes otherwise (executed, the last row of *Probes*). Third, the row match on `| 1 |` and the cell split are unchanged lines. So the fix loses nothing the replaced line handled.

```iadd
confirms: round-1#2
```
What holds: `frame/design.md:37` at 8f35bd4b9 reads that each call of `one_phase_plan` that stood at `6b7947e95`, with two arguments, stays valid and returns byte for byte what it returned, and that a third argument for the Status cell is the build's to add. The code keeps it. `git grep -n "one_phase_plan(" -- evals tests` prints the definition `one_phase_plan(name, delivers, status="")` at `evals/scripts/rule_cases.py:142` and five calls. Four of them, at `297`, `401`, `504` and `959`, pass two arguments, and the one at `971` passes the build's placeholder for the closing commit. The empty default makes `cell` empty, so the row ends `| |` as it did at `6b7947e95`. `python3 evals/scripts/rule_cases.py` in the scratch clone at 8f35bd4b9 left `git status --porcelain` empty, so every committed scaffold matches. H1 and `frame/plan.md:17`, which leaves the argument to the build, now agree. The fold was the session's, as `frame/plan.md:38` records, and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives a handover's fold to the framer, which is the session here by the `Planning` row of `routing.md:7`. Commit ccd6bdb6e's body claims that the other sentences naming `one_phase_plan` state other facts. This round read each one it names, *Grounding*, *Scope* Out, *Technical context*, *Alternatives considered* and `changelog.md:3`, and found none that contradicts the new H1. Executed and read.

What matched: commit 8f35bd4b9 changes the mark at `frame/design.md:49` from `by the orchestrator` to `by the session`. `skills/implement/SKILL.md`, the paragraph opening **`frame/design.md` ends with its frame's mark**, asks for the `Planning` row's answer, and `routing.md:7` answers `the session`. Read.

What matched, against the commit's own account: 8f35bd4b9's body claims that its search printed nothing besides the mark. This round ran the search the body names, `grep -rn -i -e 'by the orchestrator, before' -e 'Framed '` over the work item, at 8f35bd4b9. It printed three lines besides the mark, and each states another fact. `routing.md:13`, `Answered 2026-12-09 by the orchestrator, before the first edit.`, is the line `skills/implement/orchestration.md` *Where the choice is written* gives for who answered the routing, not who framed. `frame/plan.md:38` says "(the session framed this item)", which agrees with the new mark. `trail/rounds/round-1.md:71`, in finding 2's `answer:`, says "The orchestrator, who framed the item". That names the same party, the orchestrating session, in a close's account that no later step acts on. So the body's claim is false and nothing on the branch stands on it. The defect is in the commit message alone, which is no record a later step acts on, so it grounds no finding. Executed.

What matched: the fix diff left `gaps.md` untouched, so no row of `## Not verified` left it. Both rows still name the orchestrator: the eval run of `inspector rule-inspector-cleared` on the real path, and the broad gate. `changelog.md` still says what HEAD holds. Read.

What matched: the `## Not judged` rows of round 1 stand as they were. No fix commit changed the generator, so the eval run and the broad gate they name are still owed by the same party. Read.

This round leaves nothing open. What comes due is the orchestrator's: first its run on the real path, which is the eval run of `inspector rule-inspector-cleared` that `gaps.md` names, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and after both the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at 8f35bd4b9; this round ran only `tests/evals/test_rule_cases.py`, and the suite stays `unverified` | the target | the orchestrator |
| An eval run of `inspector rule-inspector-cleared` on the real path, whether the inspector now clears it | `gaps.md` `## Not verified`, row 1 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_rule_cases.py -q` in a scratch clone at 8f35bd4b9 | 19 passed |
| `bin/test tests/evals/test_rule_cases.py -q -p no:xdist -k "plan_names_the_build or no_pr_md"` in the scratch clone with the plan's `fill` at `evals/scripts/rule_cases.py:998` moved after the closing commit | 1 failed, 1 passed; the Status case failed on `rule-inspector-no-gate`, `assert ['b0b0b0b'] == ['8f9ed3ea539...08c5053fe1b7']` |
| `bin/test tests/evals/test_rule_cases.py -q -p no:xdist -k plan_names_the_build` in the scratch clone on the same mutant, with the test file restored from 98de3c2fc | 1 passed, so the tree-reading case let the mutant through |
| `python3 evals/scripts/rule_cases.py`, then `git status --porcelain`, in the scratch clone at 8f35bd4b9 | exit 0, no file changed |
| `grep -rn -i -e 'by the orchestrator, before' -e 'Framed '` over the work item's directory at 8f35bd4b9 | four lines: `routing.md:13`, `trail/rounds/round-1.md:71`, `frame/plan.md:38` and `frame/design.md:49` |
| `python3 -I -c` importing `evals/scripts/rule_cases.py` in the scratch clone and listing the characters above code point 127 in `one_phase_plan('x', 'y', 'z')` and in `INSPECTOR_PLAN_TAIL` | none in either |
