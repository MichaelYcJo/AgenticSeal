# Closing memo: 1797917129-ci-runs-at-the-builds-close

## Not verified

```aicd
unverified: 1
item: phase 1's run on the real path: the orchestrator follows the dispatch paragraphs as the branch writes them, pushes, dispatches test.yml and waits on the run
answerer: before the preflight: the orchestrator, per skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path*
state: closed
closure: ran `gh run watch 50987247481 --exit-status` at `f10050782`: the orchestrator pushed, dispatched test.yml with gh workflow run, found run 50987247481 at the pushed HEAD with gh run list eight seconds later, and gh run watch --exit-status exited 0 with every job of the run passed
```

```aicd
unverified: 2
item: the full suite, the repository-wide lint and the typecheck
answerer: the broad run: the orchestrator
state: closed
closure: ran `gh run view 50987247481 --exit-status` at `f10050782`: the dispatched run of test.yml at the pushed HEAD, whose lint, pytest legs and broad gate job all passed
```

```aicd
unverified: 3
item: tests/text/test_ci_is_dispatched_before_the_inspector.py and the edited pins on Windows
answerer: the pull request checks, `.github/workflows/test.yml`: the job pytest
state: closed
closure: settle, answered: the ubuntu and Windows legs of pull request #2126 passed at its head
```

```aicd
unverified: 4
item: issue #2116 Done when 2: the reading over the next milestone, which this act applies first
answerer: a later act, phase 1: the orchestrator of that milestone's run, reading inspections a CI failure caused after cleared, minutes from open to merge, and CI minutes
state: closed
closure: settle, answered: the reading of 2026-12-26 on #2116, https://github.com/MichaelYcJo/AgenticSeal/issues/2116#issuecomment-8090829023: no inspection repeated for a CI failure in 17 work items; CI minutes not read, and nothing on record waits on them
```

## Not done

nothing
