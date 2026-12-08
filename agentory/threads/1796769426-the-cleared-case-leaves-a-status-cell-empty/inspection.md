# Inspection: 1796769426-the-cleared-case-leaves-a-status-cell-empty

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The broad run stands at HEAD, or only the work item's records follow it | `trail/gate.md`, the `run:` line | `git log --ignore-submodules=none --no-merges --name-only f3c474565..HEAD ^6b7947e95` | holds: f3c474565 resolves and is an ancestor of HEAD bc654d9b9; the two commits after it, 2462592aa and bc654d9b9, touch only `trail/gate.md` and `gaps.md` of the work item. Executed |
| Seen red: the Status cell case failed against the generator of `6b7947e95` | `trail/phases/phase-1.md:5` | in a `--no-local` clone at bc654d9b9, `evals/scripts/rule_cases.py` restored from 6b7947e95, `bin/test tests/evals/test_rule_cases.py -q -p no:xdist -k plan_names_the_build` | holds: 1 failed at `tests/evals/test_rule_cases.py:191`, `assert [''] == ['e1d49a3eaf1...']` for `rule-inspector-cleared`, the Status assertion the case names. Executed |
| The file's 19 cases pass | `trail/phases/phase-1.md:5` | `bin/test tests/evals/test_rule_cases.py -q -p no:xdist` in the clone at bc654d9b9 | holds: 19 passed. Executed |
| Mutation: `one_phase_plan` ignoring `status` is killed | `trail/phases/phase-1.md:6` | the clone at bc654d9b9 with `cell = ""` in `one_phase_plan`, `bin/test tests/evals/test_rule_cases.py -q -p no:xdist -k plan_names_the_build` | holds: 1 failed, `assert [''] == ['be4698be513...']`. One of the three mutants re-run; the other two are a sample left unread. Executed |
| The four scaffolds are the changed generator's output, and the proofer, crafter and rename scaffolds are unchanged (H1, `changelog.md`) | `trail/phases/phase-1.md:8`, `changelog.md:3`, `frame/design.md` H1 | `.venv/bin/python evals/scripts/rule_cases.py`, then `git status --porcelain`, in the clone at bc654d9b9 | holds: exit 0, no file changed. Executed |
| The eval run on the real path: both runs of `inspector rule-inspector-cleared` wrote `Verdict: cleared` | `gaps.md` `## Not verified`, row 1 | read the orchestrator's saved `eval.raw/raw.json` and `meta.json` under its scratch directory, and `evals/behaviour/inspector/rule-inspector-cleared/graders/shape-verdict.md`; `git log a2d3f6d5d..HEAD -- evals` | holds: `suite_rev` a2d3f6d5d, two runs, each scored 1 with all six graders passing, `shape-verdict` among them, whose regex asks `Verdict: cleared` inside an `iadd` block. No commit after a2d3f6d5d changes `evals/`. Read, not re-run (an eval run spawns paid agents) |
| The broad gate passed at f3c474565, and the first run at 70756d0e5 failed the encoding census | `gaps.md` `## Not verified`, row 2 | read the orchestrator's `gate.log`; `git show --stat 2462592aa` | holds: `BROAD GATE PASSED ... @ f3c474565 against origin/release/next @ 6b7947e95`, `suite ✓ 7284 passed · 22 skipped`, `chain ✓ exit 0`; 2462592aa writes `trail/gate.md` alone. The first run's failure is re-run in the next row. Read |
| f3c474565, after the last round's target, a fix no finding names: the first judged clause of *A small change*, a case fails with the change taken out | `git show f3c474565` | `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q -p no:xdist` in the clone at bc654d9b9, then with `tests/evals/test_rule_cases.py` restored from 70756d0e5 | holds: 1 passed at HEAD; 1 failed with the change taken out, naming `tests/evals/test_rule_cases.py:163` and `:177`, `subprocess.run(text=)` with no `encoding`. Executed |
| f3c474565: the second judged clause, no format another program reads changes | `git show f3c474565` | read the diff | holds: two `encoding="utf-8"` arguments on a test's own `subprocess.run` calls; no message, stored file or field changes. Read |
| No commit after the last round's target is owed a confirmation, and the counted clause holds | `trail/rounds/round-2.md` target 8f35bd4b9 | `python3 skills/code-review/scripts/chain_check.py --baseline 6b7947e95 --root <worktree> --inspecting` (the installed plugin's copy) | holds: exit 0; it names no finding in the words of `CONFIRMATION_OWED`, and only the unwritten `inspection.md`. Executed |
| `## Removes` and the changelog name no removal | `frame/design.md` *Removes*, `changelog.md` | read | holds: *Removes* reads `nothing`, and the frame commit's empty cell still stands at `evals/scripts/rule_cases.py#inspector_case` before the closing write. Read |
| A line of `trail/gate.md` naming a file `failing in one run of two` | `trail/gate.md` | read | none stands. Read |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the issue (#1902) | the cleared case's plan names in its Status cell the commit that closed its phase, so the case's records agree | the design, the build, the changelog | none |
| the design and the plan | the closing commit of each inspector case writes the plan again with phase 1's Status cell holding the build's commit, filled as the round's `target:` is; a case reads the cell at HEAD; H1 keeps two-argument calls byte for byte | the issue; the diff (`evals/scripts/rule_cases.py`, the four scaffolds, `tests/evals/test_rule_cases.py`); the plan's phase 1 Status cell names 25e23a054, which holds the build | none. H1 and the plan's *Alternatives considered* agree after round 1's fold |
| the routing | `Implementation` crafter; review raised to the chain because the four scaffolds put the change outside the counted clause | the diff, which changes five files outside tests and records; `trail/phases/phase-1.md` stands for the one phase whose Status cell holds a commit | none |
| the build | `trail/phases/phase-1.md`: seen red, three mutants killed, the scaffolds regenerated, the subject changed | the re-runs above | none |
| the last round (round 2) | no finding; confirms round-1#1 and round-1#2 | HEAD: the case reads `git show HEAD:<path>`, and H1 reads as folded | none. Its sentence that `text=True` decodes in the locale's encoding states 8f35bd4b9, and f3c474565 later named the encoding |
| the changelog | the closing commit writes the plan with the build's commit, `one_phase_plan` takes an optional `status`, the case reads the cell at HEAD, the scaffolds are regenerated | the diff and the re-runs | none |
| the orchestrator's `gaps.md` | both `## Not verified` rows closed, each naming its command, commit and result | the saved eval output, the gate log and `trail/gate.md` | none |

```iadd
target: bc654d9b9 against 6b7947e95
Verdict: cleared
```
