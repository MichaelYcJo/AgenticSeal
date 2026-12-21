# Closing memo: 1797828518-ci-is-the-broad-runs-evidence

## Not verified

| Item | Who must answer |
|---|---|
| The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 1 | the broad run |
| The dispatch of .github/workflows/test.yml on the pushed branch: that the broad gate job reports pass beside green legs and fail beside a red leg, read with gh run view | before the preflight: the orchestrator dispatches the workflow on the pushed branch and reads the run, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states |
| agentic pr-wait on this work item's own pull request, which lists the broad gate check and no other open pull request can stand in for | before the preflight: the orchestrator takes the run once the pull request opens, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states |
| Scenario 3 on the real path: the release's version-move pull request into the release branch reports the broad gate check passed with the legs skipped | a later act, phase 1: the orchestrator of the release, once this work merges and the version moves |
| The cases of this phase on Windows, which the build's machine lacks | the pull request checks, `.github/workflows/test.yml` |

## Not done

- `skills/implement/bootstrap.md`, the setup's own text, which would write `local` as the key's default into a new repository's `config.json`: phase 1's *Scope* holds no such file, so the orchestrator places it.
- The documents of `frame/design.md` *Scope* items 8 to 12, the inspector, the orchestrator's texts, the core's invariant and this repository's own declaration: phase 2's.
