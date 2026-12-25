# Phase 1: 1798208121-the-inspector-waits-for-a-run-it-does-not-need

## What this phase found

**Gaps of the frame, filled.** The reader of each is the proofer and the inspector.

- S14 does not say what a passing dispatched run is where `Test runner` reads `local`, since no job bears the key's name there. Taken: the run completed with the conclusion `success` (`skills/code-review/dispatch-and-opening.md`, the paragraph on the key `local`).
- S8 says S7's dispatch supersedes the run after a repair outside the records. S7's dispatch belongs to a failed run, and a `withheld` repair may follow a run that did not fail. Taken: the text says a new dispatch supersedes the run, and only under a named check, since S14 has no dispatch after a fix pass under `local`.
- S4 states the opening waits on the run that covers the audited commit, and *Cases left out* has it wait on a run that does not cover it under `local`, or on none where none was dispatched or can be read. Taken: the opening's paragraph names both exceptions, judged against `skills/writing-style/SKILL.md` on one reading.

**Choices from `left to the build`.** A11: the command that reads a run without waiting is `gh run view <run> --json status,conclusion,jobs`. The section's paragraphs were cut by scenario, with the leads `tests/text/test_a_moved_rule_leaves_its_definition.py` lists. `skills/implement/before-the-preflight.md` words the passed-run condition apart from `skills/code-review/preflight.md`, since `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the same words in both. A12: the searches below found no statement outside the frame's table that still states the old fact.

**The frame holds** as read: no path, row or handover of it was found false of the tree.

**The narrow set.** `bin/test tests/text tests/behaviour -q` and the `Fast checks` command were run at the close. `tests/behaviour/test_chain_hooks_hardening.py#test_every_spec_directory_that_reached_the_ladder_has_an_overview` needs `gaps.md`, which this phase's records commit adds.

**Seen red.** The new and rewritten cases were seen red against the text before the change:

```
bin/agentic red --from 0aa78dc6e --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist" docs/running/the-run.md skills/code-review/after-the-inspection.md skills/code-review/dispatch-and-opening.md skills/code-review/open-pull-request.md skills/code-review/preflight.md skills/implement/before-the-preflight.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as 0aa78dc6e holds them, exit 0 at HEAD 4e78085b5; 0 of 7 paths did not stand at 0aa78dc6e, and 0 files of HEAD's were taken out; 1.0s)
```

Many of those cases fail there on a lead the old text does not hold, so each guard was also broken alone. The seams broken are the sentences the cases read: the owner section of the dispatch and opening, the preflight's file, the verdict's file, the opening's file, the file of the runs on the real path, the order of a ticket and `docs/running/the-run.md`. Each break was seen red:

```
bin/agentic mutate skills/code-review/dispatch-and-opening.md --replace 'which does not wait' REMOVED --replace 'wait on the run' REMOVED --replace 'in the same turn, the dispatch first' REMOVED --replace 'owes no dispatch, since the opening' REMOVED --replace 'in whichever order the two came' REMOVED --replace 'run only after the hand-back' REMOVED --replace 'stops no inspector.**' REMOVED --replace 'opens no pull request, whatever the verdict' REMOVED --replace 'a run in progress' REMOVED --replace 'the rows stay open through the inspection' REMOVED --replace 'closes the row before the preflight' REMOVED --replace 'neither the spawn nor the opening is held,' REMOVED --replace 'with no wait on the pushed commit'"'"'s' REMOVED --replace 'Neither the broad run nor the spawn waits on that run' REMOVED --replace 'A rerun holds the opening and no spawn' REMOVED --replace 'is the opening'"'"'s second condition' REMOVED --replace 'covers the audited commit, except' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
agentic mutate: 17 mutants, 17 red, 0 SURVIVED, 0 with no verdict (7.6s)
```

```
bin/agentic mutate skills/code-review/preflight.md --replace 'No spawn of the inspector waits on the' REMOVED --replace 'the dispatched run' REMOVED --replace 'the read before the preflight'"'"'s commit' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

```
bin/agentic mutate skills/code-review/after-the-inspection.md --replace 'so that one repair answers' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
red: the cases failed against the mutation (exit 1) (0.6s)
```

```
bin/agentic mutate skills/code-review/open-pull-request.md --replace 'directly before `gh pr create`' REMOVED --replace 'is started again with no wait on the pushed commit'"'"'s checks' REMOVED --replace 'before the pull request opens.**' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.2s)
```

```
bin/agentic mutate skills/implement/before-the-preflight.md --replace 'so that this commit' REMOVED --replace 'and closes the row' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

```
bin/agentic mutate skills/implement/orchestration.md --replace 'waiting on it' REMOVED --replace 'the dispatched run'"'"'s pass' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.9s)
```

```
bin/agentic mutate docs/running/the-run.md --replace 'and nor is a wait on a dispatched run of the repository'"'"'s CI' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'
red: the cases failed against the mutation (exit 1) (0.6s)
```

**The account of the search.** The change altered these facts: when the dispatched run is waited on, when its rows close, which waits an unattended spawn makes room for, what the opening waits on, and what an open pull request's next spawn waits on.

```
git grep -n -i -E 'dispatched run|dispatched before the inspector|the inspector on it|the inspector until|inspector is not held|inspector.s next spawn waits|holds no inspector|reads the result before' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -i -E "before any inspection|failing leg before|that run's result|repaired before the$|and waits before" -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -i -E 'closed its row|answered it and|closes through .agentic|row the run answered|closes a row on' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -E 'is no such step|waits on the gate' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -i -E 'event pull_request|waits? for (the|a) (run|ci)|holds? the inspector|CI (run|before)|gates? each spawn' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -i -E 'the pull request opens|and open the pull request|opens ready' -- skills/code-review skills/implement docs/running docs/forms README.md CONTRIBUTING.md
git grep -n -E 'gh pr create' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
```

Places the searches print that are left standing, beyond those the frame's tables give as `stands`:

- `skills/verify/orchestration.md`: stands by the frame's R1 row.
- `CONTRIBUTING.md`, the lines on what CI runs and on a case under a CI run: they describe this repository's CI jobs, not the orchestrator's wait.
- `README.md`, the row of the pull-request checks: the workflow `agentic pr-checks install` writes.
- `agents/inspector.md`, the wait for the gate's run: the inspector's wait for the gate record, which is no dispatched run.
- `docs/running/the-broad-gate.md`: the gate's run and timings beside CI.
- `skills/code-review/pr-first-part.md`: a CI run as a figure the first part may print.
- `skills/code-review/scripts/pr_wait.py`: `agentic pr-wait`'s own listing of the pull request's runs and its wait.
- `skills/implement/SKILL.md`, `skills/implement/scripts/agentic.py`, `skills/verify/scripts/gate_copy.py`, `skills/verify/scripts/pact_check.py`, `skills/verify/scripts/session_cost.py`: what CI runs, not a wait.
- `skills/code-review/scripts/pr_body.py` and `docs/releasing/release-checklist.md`: name `gh pr create` for a body's length and for a release pull request, neither giving the opening's condition.
- `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_mutation_check.py`, `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, `tests/text/test_broad_gate_rule.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_chain_hooks_hardening.py`: cases on the gate, on CI or on naming `gh pr create`, none on the wait that moved.
