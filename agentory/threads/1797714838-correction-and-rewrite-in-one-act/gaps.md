# Closing memo: 1797714838-correction-and-rewrite-in-one-act

## Not verified

```aicd
unverified: 1
item: The full suite, the repository-wide lint and the typecheck over the work item's tree
answerer: the broad run: the orchestrator's one run once the build and any rounds have ended (contract rule 2)
state: closed
closure: settle, answered: the broad run `trail/gate.md` records, run 6b0d5d876 against 51f87be4b, and the checks of #2052 at `5d34e7218`, where lint and the pytest legs on ubuntu-latest and windows-latest passed
```

```aicd
unverified: 2
item: The cases of `tests/skills/test_correction.py`, and the other test files this phase changed, on Linux and on Windows; this phase ran them on macOS alone
answerer: the pull request checks, `.github/workflows/test.yml`: the run of this pull request's checks
state: closed
closure: settle, answered: the checks of #2052 at `5d34e7218`, where the pytest leg on ubuntu-latest and the four windows-latest legs passed
```

```aicd
unverified: 3
item: `tests/skills/test_correction.py` *test_refuses_a_coordinate_the_work_item_does_not_hold* on Windows, after its repair to take the correction file's name with `os.path.basename`; the run at `5fed3489c` failed it with `IndexError` at the split on `/`, and the repair ran on macOS alone
answerer: the pull request checks, `.github/workflows/test.yml`: the Windows legs of their run at the repair's commit
state: closed
closure: settle, answered: the checks of #2052 at `5d34e7218`, where the pytest leg on ubuntu-latest and the four windows-latest legs passed
```

## Not done

S14 ran the command over the 13 rows of `frame/design.md` G4's table and over the two rows G3 sorts apart, `11e1c187` ground 3 and `deb07791`, as the plan's *Verified by* cell asks. It did not run the command for the other grounds of G3's sorts. Their rows name a part the command does not compare, a scenario's row, a handover or the prefix row, or no correction row stands on them, so the count in `trail/phases/phase-1.md` reads them from G3 and does not execute them. `61a2ec3d`, whose row and rewrite reached the plan in one commit, is among them.
