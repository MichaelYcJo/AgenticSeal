# Closing memo: 1797823018-the-inspector-judges-the-change

## Not verified

| Item | Who must answer |
|---|---|
| The full suite, the repository-wide lint and the typecheck over the tree at the phase's last commit | the broad run: the orchestrator's broad run takes it, as contract rule 2 gives it |
| The cases of Test_frames and the case of Test_main on a crafter route with no frame, in tests/skills/test_gate_records.py, on Windows | the pull request checks, `.github/workflows/test.yml`: the job windows-latest of this work item's own pull request |

## Not done

The two places that still say the inspector reads a crafter route with no
frame stay as they stand: step 4 of `agents/inspector.md` and the clause of
the `lib/routing.py#parse` docstring. They are phase 2's, by
`frame/plan.md` *Phases* and `frame/design.md` `## Removes`, so until
phase 2 removes them the inspector and the records arm both read the
combination.
