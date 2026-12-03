# Closing memo: 1796257577-a-printed-value-carries-no-workflow-command

## Not verified

| Item | Who must answer |
|---|---|
| closed S14: that GitHub's hosted runner leaves a command inside the stop unread, and shows a queued `%25` as `%`. The probe job `stop-probe` of `.github/workflows/test.yml` is committed and has not run: it needs the branch pushed and `gh workflow run test.yml --ref <this branch>`, then the annotations of its check run read against S14 | the orchestrator, who takes the run and closes the row (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*); answered by the orchestrator: `gh workflow run test.yml --ref fix/1770-a-printed-value-can-carry-a-workflow-command-after-a-line-break`, run 47008335915 at `883474c25`, job `stop-probe` (143919373011), read with `gh api repos/:owner/:repo/check-runs/143919373011/annotations` on 2026-12-03. The job shows the four control warnings, the first and the second spelling each on stdout and on stderr outside the stop, and the notice `queued, 100% shown as a percent sign`, and no annotation from a line printed inside the stop, as S14 states; the job's one other annotation is the runner's own warning that Node.js 20 actions run on Node.js 24. The same run failed `tests/lib/test_stop_commands.py::Test_main::test_accepts_an_inner_wrapper_that_stops_nothing_and_queues_outward` on `pytest (windows-latest, 3.12, --splits 4 --group 2, ...)` with `ModuleNotFoundError: No module named 'console'` after `SyntaxWarning: invalid escape sequence`, which a fix pass answers |
| The wrapper on the Windows legs, run as `python lib/stop_commands.py`. Phase 1 wraps no step, so no leg runs it before phase 2 | the orchestrator, at the pull request's `tests` run after phase 2 |
| The full suite, the repository-wide lint and format, and the typecheck, at HEAD | the orchestrator, at the broad gate (contract rule 2) |

## Not done

Nothing is within reach and left. Phase 1's choices and its one gap of the frame are in `trail/phases/phase-1.md` under `## What this phase found`. *Scope* item 9 and the removal it names wait for phase 2, where the plan puts them.
