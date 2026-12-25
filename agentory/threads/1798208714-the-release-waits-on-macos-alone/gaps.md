# Closing memo: 1798208714-the-release-waits-on-macos-alone

## Not verified

```aicd
unverified: 1
item: S1 and S13 on GitHub's runners, the half of the issue's second Done-when item on the gate: the dispatched run of frame/plan.md *The runs before the pull request* with -f wide=true lists pytest (macos-latest, 3.12, 10) beside ubuntu 3.14, and broad gate does not wait for it
answerer: before the preflight: the orchestrator, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states
state: open
```

```aicd
unverified: 2
item: S3 on GitHub, the half of the issue's second Done-when item on the wait: the H3 commands of frame/plan.md *The runs before the pull request* against another open pull request into release/next hold until broad gate is listed and end at its result
answerer: before the preflight: the orchestrator, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states
state: open
```

```aicd
unverified: 3
item: The first release pull request opened after this work merges applies the promise first: broad gate passes with the macOS leg outside its needs, H3 ends without waiting on the leg, and the owner is told the leg's state before the merge, as frame/plan.md *What the release pull request shows* states
answerer: a later act, phase 1: that release pull request, read by the orchestrator that opens it
state: open
```

```aicd
unverified: 4
item: the broad gate: the full suite, the repository-wide lint and the typecheck (contract rule 2)
answerer: the broad run
state: open
```

```aicd
unverified: 5
item: the cases of tests/text, tests/behaviour and tests/github on Windows and ubuntu, run on the build's macOS machine alone
answerer: the pull request checks, `.github/workflows/test.yml`: the pytest jobs of this work item's pull request
state: open
```

## Not done

The ruleset table of `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* lists `lint` and `release` as required checks and not `broad gate`, while the paragraph under it names all three. This work changed no fact of that column, so it stands.
