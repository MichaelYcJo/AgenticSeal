# Closing memo: 1797828518-ci-is-the-broad-runs-evidence

## Not verified

```aicd
unverified: 1
item: The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 1
answerer: the broad run
state: closed
closure: settle, answered: the `broad gate` check of #2078 at `7b6aa6cc6` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

```aicd
unverified: 2
item: The dispatch of .github/workflows/test.yml on the pushed branch: that the broad gate job reports pass beside green legs and fail beside a red leg, read with gh run view
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: ran `gh run view 50742801300 --json jobs` at `169feaf57`: run 50742801300 on the branch: lint, seven pytest legs and broad gate success; run 50742861454 on a scratch branch holding one failing case at 169feaf57's tree: lint failed, four pytest legs failed, broad gate failure; the scratch branch was deleted after the read
```

```aicd
unverified: 3
item: agentic pr-wait on this work item's own pull request, which lists the broad gate check and no other open pull request can stand in for
answerer: the broad run: the orchestrator reads the `broad gate` check of this pull request with agentic pr-wait once the pull request opens
state: closed
closure: settle, answered: #2078's own checks list the `broad gate` check, which passed at `7b6aa6cc6`, so `agentic pr-wait` on that pull request had it to read
```

```aicd
unverified: 4
item: Scenario 3 on the real path: the release's version-move pull request into the release branch reports the broad gate check passed with the legs skipped
answerer: a later act, phase 1: the orchestrator of the release, once this work merges and the version moves
state: closed
closure: settle, answered: the version-move pull request #2093 into release/next at `67ee3df7b` reports `broad gate` and `version move only` passed with every pytest leg skipped, and #2102 at `82aef064f` the same
```

```aicd
unverified: 5
item: The cases of this phase on Windows, which the build's machine lacks
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: settle, answered: the checks of #2078 at `7b6aa6cc6`, where the pytest leg on ubuntu-latest and the four windows-latest legs passed
```

```aicd
unverified: 6
item: The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 2
answerer: the broad run: the orchestrator, through the broad gate check of this work item's own pull request, which agentic pr-wait reads now that agentory/config.json names it
state: closed
closure: settle, answered: the `broad gate` check of #2078 at `7b6aa6cc6` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

```aicd
unverified: 7
item: Done when 2 on the real path: this work item's own inspection, spawned at HEAD with no PID and no broad run, writes a verdict that rests on no gate record, with the tree's agents/inspector.md named as its definition
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: recorded in `frame/plan.md`: phase 2's Verified by cell gives this run to the work item's own inspection, spawned after the preflight, and its inspection.md is the record the orchestrator reads; no row stays open for it, so no commit to gaps.md follows the verdict
```

```aicd
unverified: 8
item: Done when 3: the count of withhold grounds that name the broad run or its timing, against the 17 of 88 of #2064, after the release
answerer: a later act, phase 2: the owner runs the probe of #2064 again after the release, the act phase 2's Verified by cell gives it to
state: closed
closure: settle, a measurement no record asks for: the re-run of `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py` after v0.66.0 would have said whether #2064's directions lowered the count of withhold grounds that name the broad run or its timing, the 17 of 88 (#2067 Done when 3) against #2064's table; #2064 to #2067 are closed, release 0.66.0 (PR #2080) was judged on its own figures, and no open issue, failed run, rule or design waits on the reading
```

## Not done

- An eval case of `evals/behaviour/inspector/` for the declared branch of step 5 of `agents/inspector.md`: such a case spawns an agent, which no cell of the plan gives to the build, so none is written, and the cases that exist run the recorded run as they did.
- A person's reading of `README.ko.md`: its new sentences follow the edition's wording and no Korean reader has read them.
