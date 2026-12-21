# Closing memo: 1797828518-ci-is-the-broad-runs-evidence

## Not verified

| Item | Who must answer |
|---|---|
| The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 1 | the broad run |
| closed The dispatch of .github/workflows/test.yml on the pushed branch: that the broad gate job reports pass beside green legs and fail beside a red leg, read with gh run view | ran `gh run view 50742801300 --json jobs` at `169feaf57`: run 50742801300 on the branch: lint, seven pytest legs and broad gate success; run 50742861454 on a scratch branch holding one failing case at 169feaf57's tree: lint failed, four pytest legs failed, broad gate failure; the scratch branch was deleted after the read |
| agentic pr-wait on this work item's own pull request, which lists the broad gate check and no other open pull request can stand in for | the broad run: the orchestrator reads the `broad gate` check of this pull request with agentic pr-wait once the pull request opens |
| Scenario 3 on the real path: the release's version-move pull request into the release branch reports the broad gate check passed with the legs skipped | a later act, phase 1: the orchestrator of the release, once this work merges and the version moves |
| The cases of this phase on Windows, which the build's machine lacks | the pull request checks, `.github/workflows/test.yml` |
| The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 2 | the broad run: the orchestrator, through the broad gate check of this work item's own pull request, which agentic pr-wait reads now that agentory/config.json names it |
| closed Done when 2 on the real path: this work item's own inspection, spawned at HEAD with no PID and no broad run, writes a verdict that rests on no gate record, with the tree's agents/inspector.md named as its definition | recorded in `frame/plan.md`: phase 2's Verified by cell gives this run to the work item's own inspection, spawned after the preflight, and its inspection.md is the record the orchestrator reads; no row stays open for it, so no commit to gaps.md follows the verdict |
| Done when 3: the count of withhold grounds that name the broad run or its timing, against the 17 of 88 of #2064, after the release | a later act, phase 2: the owner runs the probe of #2064 again after the release, the act phase 2's Verified by cell gives it to |

## Not done

- An eval case of `evals/behaviour/inspector/` for the declared branch of step 5 of `agents/inspector.md`: such a case spawns an agent, which no cell of the plan gives to the build, so none is written, and the cases that exist run the recorded run as they did.
- A person's reading of `README.ko.md`: its new sentences follow the edition's wording and no Korean reader has read them.
