# Closing memo: 1798208714-the-release-waits-on-macos-alone

## Not verified

```aicd
unverified: 1
item: S1 and S13 on GitHub's runners, the half of the issue's second Done-when item on the gate: the dispatched run of frame/plan.md *The runs before the pull request* with -f wide=true lists pytest (macos-latest, 3.12, 10) beside ubuntu 3.14, and broad gate does not wait for it
answerer: before the preflight: the orchestrator, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states
state: closed
closure: ran `gh run view 51800984837 --json status,jobs` at `5b96c6690709fd1a366f18f0e7b63653873f4845`: a dispatch with -f wide=true listed pytest (macos-latest, 3.12, 10) beside pytest (ubuntu-latest, 3.14, 5); broad gate was created at 14:43:40Z, the second the last needed leg ended, and passed at 14:44:00Z on 2026-12-25 while the macOS leg stood queued, and GitHub cancelled that leg with no runner at 14:53:35Z; no later commit changed the workflow
```

```aicd
unverified: 2
item: S3 on GitHub, the half of the issue's second Done-when item on the wait: the H3 commands of frame/plan.md *The runs before the pull request* against another open pull request into release/next hold until broad gate is listed and end at its result
answerer: before the preflight: the orchestrator, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states
state: closed
closure: ran `gh pr checks 2168 --required --watch` at `cc72c525a6d4ae058035214021df77f1687c8627`: on pull request #2168 into release/next, started six seconds after it opened, the loop held from 14:47:38Z until broad gate was listed at 14:52:36Z, the watch ended 13 seconds later with exit 0, and the read after it printed nothing with exit 0
```

```aicd
unverified: 3
item: The first release pull request opened after this work merges applies the promise first: broad gate passes with the macOS leg outside its needs, H3 ends without waiting on the leg, and the owner is told the leg's state before the merge, as frame/plan.md *What the release pull request shows* states
answerer: a later act, phase 1: that release pull request, read by the orchestrator that opens it
state: closed
closure: settle, answered: the comment of 2026-12-25 on #2160: the required checks of #2172 passed 4.3 minutes after it opened with the macOS leg still queued, and the owner was told so before the merge
```

```aicd
unverified: 4
item: the broad gate: the full suite, the repository-wide lint and the typecheck (contract rule 2)
answerer: the broad run
state: closed
closure: ran `gh run watch 51802176253 --exit-status` at `cc72c525a6d4ae058035214021df77f1687c8627`: the dispatched run of the tests workflow passed on every leg it holds
```

```aicd
unverified: 5
item: the cases of tests/text, tests/behaviour and tests/github on Windows and ubuntu, run on the build's macOS machine alone
answerer: the pull request checks, `.github/workflows/test.yml`: the pytest jobs of this work item's pull request
state: closed
closure: ran `gh run watch 51802176253 --exit-status` at `cc72c525a6d4ae058035214021df77f1687c8627`: the Ubuntu leg and the four Windows shards passed; of the changed test files the run lists one case as skipped on Windows, which needs a POSIX shell and which this work did not change
```

## Not done

The ruleset table of `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* lists `lint` and `release` as required checks and not `broad gate`, while the paragraph under it names all three. This work changed no fact of that column, so it stands.
