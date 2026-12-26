# Closing memo: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

## Not verified

```aicd
unverified: 1
item: the suite, the repository-wide lint and the typecheck on the branch's last tree
answerer: the broad run
state: closed
closure: ran `gh run watch 51788558409 --exit-status` at `84d08db6e9b9d15b57e63deae9743177230be8e6`
```

```aicd
unverified: 2
item: the cases phase 1 added or changed, on Windows
answerer: the pull request checks, `.github/workflows/test.yml`: the Windows shards of the job pytest
state: closed
closure: ran `gh run watch 51788558409 --exit-status` at `84d08db6e9b9d15b57e63deae9743177230be8e6`
```

```aicd
unverified: 3
item: promise 1: a dispatch without the input lists pytest-wide as skipped and broad gate as passed, and one with wide=true runs both of its legs
answerer: before the preflight: the orchestrator, by the three runs of phase 2 (frame/plan.md, The three runs), per skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path*
state: closed
closure: ran `gh run watch 51787875072 --exit-status` at `e047f04274a8671013040e838aec80e8bb01deb4`: exit 0; pytest-wide skipped and broad gate passed here and in run 51785238944, and both legs passed in run 51787060819
```

```aicd
unverified: 4
item: promise 2: a pull request into main and a push to main run both legs and fail broad gate on a skip; the act applies the promise first
answerer: a later act, phase 1: the tests run of the release pull request, read by the orchestrator that opens it
state: closed
closure: settle, answered: release pull request #2172 and the push to main after it started both legs, by the comment of 2026-12-25 on #2160; the refusal of a skip was not met there and is held by the cases of tests/github and tests/text alone
```

```aicd
unverified: 5
item: promise 3: in three consecutive dispatched runs, the job of Windows group 4 takes at most 60 s longer than the slowest of the other three groups
answerer: before the preflight: the orchestrator, by the three runs of phase 2 (frame/plan.md, The three runs), per skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path*
state: closed
closure: recorded in `frame/plan.md`: *Judgments of the run* holds each shard's seconds in the three runs
```

```aicd
unverified: 6
item: the case phase 2 changed, on Windows
answerer: the pull request checks, `.github/workflows/test.yml`: the Windows shards of the job pytest
state: closed
closure: ran `gh run watch 51788558409 --exit-status` at `84d08db6e9b9d15b57e63deae9743177230be8e6`
```

```aicd
unverified: 7
item: the case repaired after run 51785955854, on Windows
answerer: the pull request checks, `.github/workflows/test.yml`: the Windows shards of the job pytest
state: closed
closure: ran `gh run watch 51788558409 --exit-status` at `84d08db6e9b9d15b57e63deae9743177230be8e6`
```

## Not done

nothing
