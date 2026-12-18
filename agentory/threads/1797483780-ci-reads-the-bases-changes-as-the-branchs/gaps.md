# Closing memo: 1797483780-ci-reads-the-bases-changes-as-the-branchs

## Not verified

| Item | Who must answer |
|---|---|
| closed Row S5 on the real path, `frame/questions.md` Q2: the `hygiene` run of this work item's own pull request checks out the pull request's head commit, its checkout printing `HEAD is now at` that commit with no `Merge` subject, and its chain step runs against `origin/<base>` with no line saying the base does not resolve. The cases hold the workflow text and the check at the commit that text names, not GitHub's runner | answered by run 49988880113 of the `hygiene` workflow on pull request #2021's `pull_request` event: its `release` job's checkout printed `HEAD is now at 72240b00 fix: the pull request body's first part for #2013`, the head and no `Merge` subject, and its chain step ran `chain_check.py --baseline "origin/release/next"`, printed `chain-check: judged as a ready pull request` and no line saying the base does not resolve, and passed (`gh run view --job 154087446396 --log`, read 2026-12-18) |
| closed Row S7, `frame/questions.md` Q1: a pull request from a fork checks out its head commit by its hash | a measurement no record asks for, closed by the settle of 0.61.1 to 0.63.1: no pull request from a fork has run the check, and no open issue, failed run or rule of another work item rests on it. Its answer would have decided whether the checkout step of `templates/setup/hygiene.yml` needs more than `ref: ${{ github.event.pull_request.head.sha }}` for a fork's head; nothing is opened |
| closed The later act applies the template's checkout first: a repository's `agentic pr-checks install` from a release that carries this work, and that repository's first pull request after it, checks out the head | a measurement no record asks for, closed by the settle of 0.61.1 to 0.63.1: no open issue, failed run or rule of another work item rests on another repository's first pull request after its install. Its answer would have decided whether the template's checkout, the same `ref:` line as `.github/workflows/hygiene.yml`'s that run 49988880113 showed checking out the head, behaves alike once installed; nothing is opened |
| closed The suite over the whole tree, and the repository-wide lint and typecheck | answered by the run block of `trail/gate.md`, `run: 47c16e18 against 4a14bf82`, written only for a run that passed, with no `on-base:` and no `on-base-by-hand:` line, the inspection `cleared` at `47c16e18`, and pull request #2021's `lint` and `pytest` checks, which passed |
| closed The new cases on Linux and Windows: every run of this phase was on one macOS machine | answered by the checks of pull request #2021 at its head `72240b00`: the `pytest` legs `ubuntu-latest` 3.12 and the four `windows-latest` 3.12 shards passed (`gh pr checks 2021`, read 2026-12-18) |

## Not done

- No case runs GitHub's runner: the run on the real path is row S5's, read from this work item's own pull request.
- No case of an older copy of the workflow is added: the cases already in the suite that run the check at GitHub's merge stay, with their docstrings rewritten (`frame/design.md` *Scope* item 4, G8).
- The build ran no search wider than G12's for a sentence that states the checkout in other words (`trail/phases/phase-1.md`).
