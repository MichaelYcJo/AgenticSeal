# Inspection: 1798208121-the-inspector-waits-for-a-run-it-does-not-need

`<paths>` is the list of seven documents the phase record's `agentic red` command names, and `<cases>` is `bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`. Each command ran in a clone at the audited commit, and each `<text>` was replaced by `REMOVED`.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new and rewritten cases are red against the text before the change | `trail/phases/phase-1.md` *What this phase found*, **Seen red.** | `bin/agentic red --from fbbe725fc --tests "bin/test <the four changed test files> -q -p no:xdist" <paths>` | holds: 24 failed and 106 passed with the documents of the base, exit 0 at the audited commit |
| Each guard of the dispatch and opening is red when broken alone, the sentences round 1's fixes added among them | `trail/phases/phase-1.md` **Seen red.**, `trail/rounds/round-1.md` finding 2, `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate skills/code-review/dispatch-and-opening.md --replace <text> REMOVED --tests '<cases>'` for: `which does not wait`, `turn, the dispatch first`, `in whichever order the two came`, `stops no inspector.**`, `whatever the verdict, whether`, `rows stay open through the inspection`, `Neither the broad run nor the spawn waits on that run`, `dispatched run passes here`, `Where no dispatch was made`, `commit, it dispatches at HEAD`, `over each row still open` | holds: 11 mutants, 11 red |
| The same for the preflight's file | `trail/phases/phase-1.md` **Seen red.**, `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate skills/code-review/preflight.md` for `No spawn of the inspector waits on the` and `HEAD had passed at the read`, with `<cases>` | holds: 2 mutants, 2 red |
| The same for the order of a ticket | `trail/phases/phase-1.md` **Seen red.** | `bin/agentic mutate skills/implement/orchestration.md` for `waiting on it` and `the dispatched run's pass`, with `<cases>` | holds: 2 mutants, 2 red |
| The same for the opening's file | `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate skills/code-review/open-pull-request.md` for `followed only by the look`, with `<cases>` | holds: red on `test_the_pull_request_opens_on_a_cleared_verdict_and_a_passed_run` |
| The dispatched run passed on every leg it holds, and skipped no case of the four changed test files | `gaps.md` `## Not verified`, rows 3 and 4 | `gh run view 51801029286 --json status,conclusion,headSha,event,jobs`, and `gh run view 51801029286 --log` searched for `SKIPPED` | holds: `success` at `e4f531a8b`, the job `broad gate` `success`, and no `SKIPPED` line names one of the four files |
| The wait before the spawn and the wait on an open pull request's own run are gone, with the two assertions on them | `frame/design.md` `## Removes` | `git grep -n -i` for `gates each spawn`, `waited on before`, `waits before the spawn`, `holds the inspector`, `event pull_request`, `dispatched run`, `gh run watch` and `test_the_run_is_waited_on`, outside `agentory/threads` and `docs/experiments`, a sample | holds: no sentence states either wait; `skills/code-review/scripts/pr_wait.py:57` is the listing of `agentic pr-wait` itself |

The cases read files and drive no window and no process, and the clone's `git status --porcelain` printed nothing before and after the runs.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Direction: after the last round CI is dispatched and the inspector is spawned beside it | `skills/code-review/dispatch-and-opening.md`, **No spawn of the inspector waits on the run.** and **A dispatched run covers the commit it ran at**; `skills/code-review/preflight.md`; `skills/implement/orchestration.md` step 2 | holds |
| Direction: the dispatch stays | `skills/code-review/dispatch-and-opening.md`, **Where `Test runner` names a check, files decide whether to dispatch** | holds: the paragraph is unchanged |
| Direction: a run that fails on a defect goes to its repair, and the inspector reads the repair as any commit after its verdict | the same file, **Every other failure of the run** and **A failure read while the inspector works stops no inspector.** | holds |
| *Done when* 1: the text spawns the inspector without waiting, and says what each order of the two results leads to, a failed run after `cleared` among them | the same file, the paragraphs on the spawn, the opening, a failure, a failure beside the inspector and a verdict of `withheld` or `undecided`; `skills/code-review/after-the-inspection.md` | holds: a failure after `cleared` opens no pull request, its repair lapses the verdict, and the inspector is started again |
| *Done when* 2: no pull request opens before the dispatched run at the inspected commit has passed, where a dispatch is owed today | the same file, **The pull request opens once the work item is cleared and the run the opening reads has passed**; `skills/code-review/open-pull-request.md`, its first paragraph | holds: the run covers the audited commit, or a commit only the work item's records separate from it. The opening is unheld only where the base's text already let the work go on without a pass: no run can be read, or a job again gets no runner |
| *Done when* 3: the next work item run on it shows the spawn within a minute of the dispatch | `skills/code-review/dispatch-and-opening.md`, the dispatch and the spawn in the same turn; `gaps.md` row 2 | holds as far as a diff can deliver it: the measurement is the next run's, and the open row names that run's orchestrator |
| Built after #2155, whose files it edits | the base `fbbe725fc`, which holds `skills/code-review/dispatch-and-opening.md` and the other files the diff edits | holds |

`changelog.md` was read against HEAD and the issue, and each sentence holds.

## Notes

No note.

```aicd
target: 4434706b0692abb729bf6216aa6a6f191c7395c2 against fbbe725fc69be986b9405e32aa3031bff1d22781
Verdict: cleared
```
