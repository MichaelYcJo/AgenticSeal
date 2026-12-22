# Phase 1: 1797917129-ci-runs-at-the-builds-close

## What this phase found

The frame held as HEAD holds it: `.github/workflows/test.yml` declares `workflow_dispatch` and defines the job `broad gate`, and `agentory/config.json` names that job in `Test runner`.

Choices taken from `left to the build` rows:

- A12 (wording): the rewritten paragraph became several paragraphs in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*. The `local` judgment keeps its own paragraph. The proofer and the inspector read it.
- A13 (a place F7 did not print): `templates/setup/config.md` *Test runner* said the plugin reads no workflow file, which the orchestrator's read of the file for the job's name contradicts. The sentence now says nothing the plugin reads in a workflow file tells whether the check runs the suite.

Gaps of the frame filled, each read by the proofer and the inspector:

- Row S11 names no key value. The paragraph on an open pull request (dispatch nothing, the inspector waits for `agentic pr-wait`) is written for a named check only, because row S7 keeps a `local` key's behaviour as it was.
- The frame says a job no runner took names no defect of the work, and does not say what follows a second time. Taken: the orchestrator names it in its report and does not hold the inspector on it, as for a run that cannot be read (A7).

`skills/implement/before-the-preflight.md` words the dispatched run's clause differently from `skills/code-review/gate-to-pull-request.md`, because the two sentences as first written failed `tests/text/test_no_passage_is_pasted_into_a_second_file.py`. `tests/text/test_the_rules_have_one_owner.py` is unchanged: its phrase on `gh workflow run` still stands.

Suites run: `bin/test` on the new file, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_the_memo_form_gives_the_closing_openings.py`, the paste test and `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, and the `Fast checks` command.

Seen red, the new cases against the text before this work:

```
agentic red --from fa29bea35 --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -q -p no:xdist" skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md skills/implement/orchestration.md skills/verify/orchestration.md
agentic red: red (exit 1 with the paths as fa29bea35 holds them, exit 0 at HEAD 474a7a310; 0 of 4 paths did not stand at fa29bea35, and 0 files of HEAD's were taken out; 0.7s)
```

Mutation claims, each seam being a citation or a pinned sentence: the owner's no-`gh run view --exit-status` guard and its `--ref` command, the citations of `gate-to-pull-request.md`, `skills/implement/orchestration.md` and `skills/verify/orchestration.md`, and the clause of `before-the-preflight.md` held by `tests/behaviour/test_the_inspector_inspects.py`.

```
agentic mutate skills/code-review/orchestration.md --replace 'The dispatch writes no' 'Or `gh run view <run> --exit-status`. The dispatch writes no' --replace '--ref <branch>` at HEAD: once' '` at HEAD: once' --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate skills/code-review/gate-to-pull-request.md --replace 'once the work item is cleared* gives it to wait on.' 'gives it to wait on.' --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist -k pull_requests_half"
1 failed, 9 deselected in 0.02s
agentic mutate skills/implement/orchestration.md --replace "At that phase's close, and after each fix pass," "Then" --replace 'waits on a dispatched run of the repository' 'reads a dispatched run of the repository' --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist -k order_of_a_ticket"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
agentic mutate skills/verify/orchestration.md --replace 'to a fix pass or to a repair of its own' 'to a fix pass' --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -x -q -p no:xdist -k counts_as_a_return"
1 failed, 9 deselected in 0.02s
agentic mutate skills/implement/before-the-preflight.md --replace 'answered it and closed its row before' 'closed its row before' --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist"
1 failed, 11 passed in 0.04s
```

Account of the search for each fact the work removed or changed. The facts: when the dispatch happens, the command a dispatched run's row closes on, when the run is read, the stated limit, what counts as a return, and what the plugin reads in a workflow file.

```
git grep -l -i -e dispatch -- . ':!agentory/threads'
git grep -l -i -e platform-specific -- . ':!agentory/threads'
git grep -l -i -e 'platform risk' -- . ':!agentory/threads'
git grep -l -i -e 'other platforms' -- . ':!agentory/threads'
git grep -l -i -e workflow_dispatch -- . ':!agentory/threads'
git grep -l -i -e 'gh run view' -- . ':!agentory/threads'
git grep -l -i -e exit-status -- . ':!agentory/threads'
git grep -l -i -e 'before the broad run' -- . ':!agentory/threads'
git grep -l -i -e 'stated limit' -- . ':!agentory/threads'
git grep -l -i -e 'Three returns' -- . ':!agentory/threads'
git grep -l -i -e 'no workflow file' -- . ':!agentory/threads'
git grep -l -i -e 'Test runner' -- . ':!agentory/threads'
```

Places printed and left standing:

- `skills/implement/SKILL.md`: `gh run view` there reads a run a record names, and "before the broad run" is the drain of the rows.
- `skills/implement/orchestration.md`, `skills/implement/before-the-preflight.md`, `skills/implement/bootstrap.md`, `agentory/README.md`, `templates/setup/agentory-README.md`: "before the broad run" is the drain of the rows.
- `agents/proofer.md`: "before the broad run" places the orchestrator's runs, not the dispatch.
- `docs/checks/the-stamp.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`: another mechanism's stated limit.
- `skills/code-review/gate-to-pull-request.md` "as the stated limit above says": it cites the body's write after the verdict, which still stands there.
- `skills/verify/orchestration.md` "counts the declared check's failure as well": still true beside the dispatched run.
- The other test files the searches printed: they pin or describe sentences and behaviour that stand.
- `lib/broad_gate_check.py`: says its own module reads no workflow file.
- `skills/implement/scripts/agentic.py`: "dispatch" is its subcommand dispatch.
- `.github/workflows/test.yml`, `tests/conftest.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/text/test_ci_gives_the_checks_what_they_need.py`, `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py`: they describe the workflow's trigger or a run read by hand.
- `README.md`, `README.ko.md`, `CONTRIBUTING.md`, `docs/running/the-broad-gate.md`, `docs/running/the-routing-declaration.md`, `docs/running/what-a-script-gates.md`, `docs/checks/the-pull-request-check.md`, `docs/forms/the-inspection.md`, `docs/releasing/branch-and-release.md`, and the other `Test runner` hits in skills, agents, templates, scripts and tests: they state what the broad gate's evidence is, which the dispatched run does not change.
