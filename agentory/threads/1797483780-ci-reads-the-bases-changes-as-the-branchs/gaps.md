# Closing memo: 1797483780-ci-reads-the-bases-changes-as-the-branchs

## Not verified

| Item | Who must answer |
|---|---|
| Row S5 on the real path, `frame/questions.md` Q2: the `hygiene` run of this work item's own pull request checks out the pull request's head commit, its checkout printing `HEAD is now at` that commit with no `Merge` subject, and its chain step runs against `origin/<base>` with no line saying the base does not resolve. The cases hold the workflow text and the check at the commit that text names, not GitHub's runner | the orchestrator, through `agentic pr-wait` and the `release` job's log once the pull request opens, as Q2's default; a person answers Q2 |
| Row S7, `frame/questions.md` Q1: a pull request from a fork checks out its head commit by its hash | a person |
| The later act applies the template's checkout first: a repository's `agentic pr-checks install` from a release that carries this work, and that repository's first pull request after it, checks out the head | that repository's owner, at that pull request |
| The suite over the whole tree, and the repository-wide lint and typecheck | the orchestrator's broad run |
| The new cases on Linux and Windows: every run of this phase was on one macOS machine | the pull request's checks (`.github/workflows/test.yml`, which runs on `pull_request`) |

## Not done

- No case runs GitHub's runner: the run on the real path is row S5's, read from this work item's own pull request.
- No case of an older copy of the workflow is added: the cases already in the suite that run the check at GitHub's merge stay, with their docstrings rewritten (`frame/design.md` *Scope* item 4, G8).
- The build ran no search wider than G12's for a sentence that states the checkout in other words (`trail/phases/phase-1.md`).
