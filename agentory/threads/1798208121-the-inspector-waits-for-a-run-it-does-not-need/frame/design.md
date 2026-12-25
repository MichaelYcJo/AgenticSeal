# Design: 1798208121-the-inspector-waits-for-a-run-it-does-not-need

The tree as read at `fbbe725fc`.

## Scope

The orchestrator waits on the dispatched run of the repository's CI before its runs on the real path and before each spawn of the inspector. This work moves that wait to the opening of the pull request. The dispatch stays, with its moments: once the build's last phase closes, again once each fix pass ends, and before a spawn whose commit no run covers. The results are S1 to S15 of *User scenarios & acceptance*, and the decisions are the `chosen` rows of `frame/plan.md` *Alternatives considered*.

In this file, a run **covers** a commit where it ran at that commit, or at an earlier one from which `git diff --name-only <run's commit> <commit>` lists only files under `agentory/threads/<work-item-id>/`. The **audited commit** is the one the inspector is spawned at.

In:

1. **The rule's one statement.** `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, from the paragraph opening **A dispatch of the repository's CI on the work item's branch reads a failing leg before the inspector's verdict.** to the section's end, is rewritten in place. It states when the run is read and that no spawn waits on it (S1 to S3), what the opening waits on (S4, S5), what each order of the two results leads to (S6 to S10), what becomes of the rows of `gaps.md` (S11, S12), the open pull request (S13) and the key that reads `local` (S14). The section's first paragraph, opening **The pull request opens ready, once the work item is cleared, and CI runs then.**, names the dispatched run as the opening's second condition. What a passing run is stays as it stands under a named check, and S14 gives it under `local`. How the jobs of a failed run are listed, and the one rerun stay as they stand, and what they held the inspector on they hold the opening on.
2. **The order of a ticket.** `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2: the sentence opening "Once the last round leaves no finding open" has the orchestrator read the dispatched run without waiting on it, and the sentence on the opening cites item 1's section for the run too.
3. **The preflight's file.** `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*: the sentence opening "Each spawn of the inspector waits on the dispatched run" says that no spawn does and cites item 1's section; the sentence on the pull request's checks row follows S11; and the sentence on an unattended session says that no call of the orchestrator waits on the gate or on the dispatched run while the inspector works.
4. **The rows.** `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*: the clause opening "unless a dispatched run of" follows S11, and the section states S12.
5. **The verdict's file.** `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back*: before a repair, the orchestrator reads the dispatched run as item 1's section gives, so that one repair answers both results (S8).
6. **The opening's file.** `skills/code-review/open-pull-request.md` *Orchestrator: the open pull request*: the first paragraph has the wait of S4 stand before `gh pr create`, with only S11's look for skipped cases between the two, and lets `pr.md` and the body be written before it. The paragraph opening **The stated limit** holds where no dispatched run is read before the pull request opens, and its sentence on the inspector's next spawn follows S13.
7. **The policy document.** `docs/running/the-run.md`, as `## Rule changes` states.
8. **The cases.** Each case that pins a sentence items 1 to 7 rewrite is rewritten with it, and new cases hold S1 to S14 by reading the files in the tree. *Statements of a rewritten fact* names the cases.

Out:

- **The dispatch, its moments and its legs.** The issue keeps the dispatch, and #2154 set the legs.
- **`agents/inspector.md`.** It names no dispatched run and leaves the CI check to `agentic pr-wait`, so an inspector working beside the run reads nothing it did not read before (`frame/grounding.md` F7).
- **The checks.** `skills/code-review/scripts/chain_check.py` keeps its list of closing records, and `gaps.md` does not join it (`frame/plan.md` A5).
- **A command that holds the opening.** `frame/grounding.md` *Alternatives dropped* gives the reason.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "The next work item run on it shows the inspector's spawn within a minute of the dispatch" | The dispatch was made at the build's close or at a fix pass's end, and a round, a run on the real path or the records' commit stands between it and the spawn | The spawn follows the preflight's exit 0 with no wait on the run, and may come more than a minute after the dispatch. Where the dispatch falls due at the spawn (S3), the two stand in one turn | The issue says the dispatch stays and only the wait changes. A dispatch held back until the spawn would end later and delay the opening. The reading takes the later of the dispatch and the preflight's exit 0 as its start |
| "The orchestrator's text spawns the inspector without waiting on the dispatched run" | An open row of `gaps.md` spelt `before the preflight` that only a dispatched run answers, such as a leg the pull request's own checks skip | The orchestrator waits on that run before the preflight, as on any run on the real path, and the spawn follows (S12) | The preflight refuses such a row while it stands open, and no later check answers it, so this wait decides something |
| "No pull request opens before the dispatched run at the inspected commit has passed" | The run cannot be read, or its rerun again holds a job no runner took | The pull request opens once the work item is cleared, the orchestrator names the run in its report, and `agentic pr-wait` reads the pull request's checks (S9, S10) | The inspector is not held on such a run today, because it names no defect of the work and may never pass |
| "No pull request opens before the dispatched run at the inspected commit has passed" | `Test runner` reads `local` or is absent, and a fix pass follows the one dispatch | The opening waits on that dispatch, which does not cover the audited commit (S14) | No dispatch is owed after a fix pass under that key today, and the orchestrator's broad run covers the audited commit |

## User scenarios & acceptance *(mandatory)*

S1 to S13 are stated for a repository whose `Test runner` names a check and where a dispatch is owed today. S14 is the other key. Each row is held by a case that reads the named *Scope* items' files in the tree, and the last column names what else holds it.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The run is read, not waited on | Given the newest dispatched run; when the orchestrator is about to take its runs on the real path, and again when it is about to make the commit before the preflight, then it reads the run's state once with a command that does not wait. A run that has failed by then is answered as S7 or S9 gives, a defect's repair before any spawn. A run in progress holds neither act | Items 1 and 2 |
| S2 The spawn | Given a dispatched run in progress or passed that covers the audited commit; when the preflight exits 0, then the orchestrator spawns or resumes the inspector with no wait on the run | Items 1 and 3; the later act of `frame/plan.md` *Phases* |
| S3 No run covers the audited commit | Given a later commit changed another path, such as the orchestrator's own fix, a row of `agentory/follow-up.md` or a merge of the base; when the preflight exits 0 and no dispatched run covers the audited commit, then the orchestrator pushes, dispatches and spawns the inspector in the same turn, the dispatch first | Item 1 |
| S4 The opening | Given a newest verdict `cleared` that has not lapsed; when the dispatched run covering the audited commit has passed, in whichever order the two came, then the pull request opens. While that run is in progress, the orchestrator may write and commit `pr.md` and write the body, and waits on the run before `gh pr create`, with only S11's look for skipped cases between the two | Items 1, 2 and 6 |
| S5 A merge of the base after the verdict | Given a merge of the base that leaves the verdict standing (`skills/code-review/merge-of-the-base.md`); then it owes no dispatch, since the opening reads the run at the audited commit and the pull request's checks read the merged tree | Item 1 |
| S6 The run fails while the inspector works | Given a failure for a defect of the work and an inspector still running; then the orchestrator does not stop the inspector. It may list the jobs, read logs and make the one rerun, and it edits and commits nothing in the branch until the inspector has handed back | Items 1 and 5 |
| S7 The run fails for a defect, whatever the verdict | Given a failure for a defect of the work, before the spawn, beside the inspector or after `cleared`; then no pull request opens, and the failure takes a fix pass or a repair of its own as it does today. The row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* names the repair's reader, and the failure is a return of *Three returns and stop*. The orchestrator dispatches at the repair. The repair's commit lapses a `cleared` verdict, so the inspector is started again at the repaired commit by S2, and a `pr.md` already written is written again after the new verdict | Item 1 |
| S8 The verdict is not `cleared` | Given `withheld` or `undecided`; then no pull request opens, whatever the run gives. Before a repair the orchestrator reads the run's state once: a run that has failed for a defect is answered in the same repair, with one dispatch and one inspection after it, and a run in progress holds no repair. After a repair of the records alone the run still covers the new audited commit. After a repair outside them, where `Test runner` names a check, a new dispatch supersedes the run | Items 1 and 5 |
| S9 The run fails for no defect of the work | Given the listed jobs were taken by no runner, or the failure stands in a file the diff does not reach; then the one rerun is made as today, beside the inspector where it is working, and holds the opening and no spawn. Where the rerun's list again holds a job no runner took, the opening is not held on it and the report names the job. A second failure in a file the diff does not reach is read as S7 | Item 1 |
| S10 No run can be read | Given `gh` refuses the dispatch, a dispatch leaves no run that can be found, or, where `Test runner` names a check, the run lists no job of the key's name or lists it skipped; then neither the spawn nor the opening is held, the report says so, and `agentic pr-wait` stays the gate | Item 1 |
| S11 The rows of `gaps.md` | Given open rows spelt `the broad run` or `` the pull request checks, `<path>` ``. Where a run that covers HEAD has passed at the read before the preflight's commit, the orchestrator closes each row the run answered through `agentic close-row`, in that commit. Where it has not, the rows stay open through the inspection, the opening and the merge, and `agentic pr-wait` reads their answer. No commit closes a row of either kind on the dispatched run between the audited commit and the merge, unless a later repair owes a new preflight, whose commit takes this row again. A platform on which the run reached none of a row's cases becomes a person's row of `frame/questions.md` as today. The orchestrator looks for such cases where it closes the rows, and where the run passed later, once: directly after the wait of S4 and before `gh pr create`, over each row still open. A platform it finds there takes its row in a commit that is a repair of the records alone and owes the inspector again. Where the opening waits on no run, it takes no such look, as today, and once the pull request is open none is owed | Items 1, 3 and 4 |
| S12 A row only the dispatched run answers | Given an open row spelt `before the preflight` that a dispatched run alone answers; then the orchestrator waits on such a run that covers HEAD, dispatching it first where none does, and closes the row before the preflight | Items 1 and 4 |
| S13 The pull request is open | Given a repair pushed to an open pull request; when the preflight exits 0, then the inspector is started again with no wait on the pushed commit's checks. Once the verdict is `cleared`, and the inspection and the body's write are pushed, `agentic pr-wait <N>` reads the checks at HEAD, and its exit 1 names a failure the repair left. The orchestrator dispatches nothing for a repair; the dispatch S12 owes a row is made here too | Items 1 and 6 |
| S14 The key reads `local` or is absent | Given the work's risk is platform-specific and the workflow declares `workflow_dispatch`; then the orchestrator dispatches once the build's last phase closes, as today, and neither the broad run nor the spawn waits on the run. The opening waits on it, and it passes where it completed with the conclusion `success`, since no job bears the key's name. A leg that fails for a defect is answered by S6 to S8, with a new dispatch after its repair, on which the opening then waits | Item 1 |
| S15 Interruption, and more than one run | Given a session that resumes after a stop; then it finds the run by the branch, the event and the commit, reads the verdict from the newest block of `inspection.md`, and takes the row above that the two give. Where the pull request is not open and no dispatched run it finds covers the audited commit, it dispatches at HEAD where a dispatch is owed, and the opening waits on that run. A superseded run decides nothing, and each work item reads its own branch's run. An unattended session spawns the inspector in a foreground call and waits on the run for the opening only after the hand-back, while the wait S12 gives stands before the preflight; an attended one may watch the run in the background | Items 1, 3 and 7 |

## User flow

The work changes no flow a user follows: the person answers the same batch and receives the same pull request, sooner.

## Data & interfaces

The work has no handover: its one phase writes each text and each case it changes, and no later phase or other program reads a format it leaves.

## Rule changes

| Rule | Document |
|---|---|
| Where nobody attends the session, waiting on a dispatched run of the repository's CI is, like the gate's run, no step of the run's own that would put the inspector's spawn in the background | `docs/running/the-run.md`, the heading *The handoff*, the paragraph opening **Where nobody attends the session, the orchestrator spawns each of the plugin's agents** |

## Statements of a rewritten fact

### R1 The dispatched run is waited on before the runs on the real path and before each spawn of the inspector

*Scope* items 1, 2, 3 and 6 change the fact.

```
git grep -n -i -E 'dispatched run|dispatched before the inspector|the inspector on it|the inspector until|inspector is not held|inspector.s next spawn waits|holds no inspector|reads the result before' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
git grep -n -i -E "before any inspection|failing leg before|that run's result|repaired before the$|and waits before" -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, "**The newest dispatched run is waited on before the runs on the real path," to the paragraph's end | rewritten |
| the same section, "**A dispatch of the repository's CI on the work item's branch reads a failing leg before the inspector's verdict.**" | rewritten |
| the same section, "goes to a fix pass before any inspection" | rewritten, by S7 |
| the same section, "and reads that run's result before it takes the broad run", and the sentence after it on a failing leg | rewritten, by S14 |
| the same section, "A dispatched run cannot have a pull request's merge commit" | stands, since what a dispatched run lacks does not change |
| the same section, "**A dispatched run passes where it completed with the conclusion `success`" | rewritten: the condition on the key's job reads only where `Test runner` names a check, and S14 gives a pass under `local` |
| the same section, "and holds the inspector until that wait ends" | rewritten |
| the same section, "names the job in its report, and does not hold the inspector on it", and "it names the job in its report and does not hold the inspector on it" | rewritten |
| the same section, "The inspector's next spawn waits for the run of the workflow", to "the inspector is not held on it. The spawn does not wait for `agentic pr-wait <N>` to exit 0" | removed, `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared* |
| `skills/code-review/open-pull-request.md` *Orchestrator: the open pull request*, "**The stated limit: a defect that only one platform shows is found when the pull request opens," and "the inspector's next spawn waits as that section of" | rewritten |
| `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*, "Each spawn of the inspector waits on the dispatched run" | rewritten |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, "the orchestrator waits on a dispatched run of the repository's CI" | rewritten |
| `skills/verify/orchestration.md` *The broad gate*, "a failure of the dispatched run that" | stands, since the failure still goes to a fix pass or to a repair of its own and still counts |
| `tests/text/test_ci_is_dispatched_before_the_inspector.py`, the docstring's "reads the result before the inspector", and each case that asserts a sentence this table rewrites or removes | rewritten |
| the same file, "a failure of the dispatched run that {CITED} sends to a fix pass" | stands, with the sentence of `skills/verify/orchestration.md` it reads |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "**The newest dispatched run is waited on before the runs on the real" | rewritten |
| the same file, "**A dispatched run passes where it completed" | stands, with the lead it names |

### R2 A row the dispatched run answers is closed before the inspector's spawn

*Scope* items 1, 3 and 4 change the fact by S11.

```
git grep -n -i -E 'closed its row|answered it and|closes through .agentic|row the run answered|closes a row on' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, "each `gaps.md` row the run answered closes through `agentic close-row`" | rewritten |
| `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*, "unless the dispatched run of `skills/code-review/dispatch-and-opening.md`, read before the inspector's spawn" | rewritten |
| `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*, "unless a dispatched run of `skills/code-review/dispatch-and-opening.md` answered it and closed its row" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, the two asserted phrases on the dispatched run | rewritten |
| `tests/text/test_the_memo_form_gives_the_closing_openings.py`, "each `gaps.md` row the run answered closes through `agentic close-row`" | rewritten, where the sentence it reads is |
| the same file, "The orchestrator takes each run it closes a row on through" and the docstring above it | stands, since a row still closes through the command |
| `tests/skills/test_close_row.py`, the lines on `--taken-at` and `--record` | stands, since the command does not change |

### R3 The gate's run is the one wait an unattended spawn of the inspector does not make room for

*Scope* items 3 and 7 change the fact.

```
git grep -n -E 'is no such step|waits on the gate' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `docs/running/the-run.md` *The handoff*, "The gate's run is no such step." | rewritten |
| `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*, "no call of the orchestrator waits on the gate meanwhile" | rewritten |
| `tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py`, "The gate's run is no such step." and "no call of the orchestrator waits on the gate meanwhile" | rewritten |
| `tests/behaviour/test_every_run_step_runs_through_the_stop.py`, "A step that is no such step carries" | stands, since it speaks of a workflow's step |

### R4 The pull request opens once a `cleared` inspection is committed, with no further condition

*Scope* items 1, 2 and 6 change the fact by S4.

```
git grep -n -i -E 'the pull request opens|and open the pull request|opens ready' -- skills/code-review skills/implement docs/running docs/forms README.md CONTRIBUTING.md
git grep -n -E 'gh pr create' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md tests evals ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, "**The pull request opens ready, once the work item is cleared, and CI runs then.**" | rewritten; the heading stands, since other files cite it and the verdict is still a condition |
| `skills/code-review/open-pull-request.md` *Orchestrator: the open pull request*, "and open the pull request with it" | rewritten |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, "and the pull request opens" | rewritten |
| `README.md`, "then the pull request opens" and the row naming `gh pr create`; `README.ko.md`, the same row | stands, since the verdict still comes first and the row already names a workflow run the plugin may start |
| `CONTRIBUTING.md` *What a contribution is asked for* and the paragraph above it, on when a contributor opens a pull request | stands, since it cites the section for a maintainer's order |
| each other line the searches print, which cites the section's heading, names a later act "before the pull request opens" or "once the pull request opens", or names the command | stands, since none gives the condition of the opening |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The rule that the dispatched run has passed before the inspector is spawned, and is waited on before the runs on the real path | `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **The newest dispatched run is waited on before the runs on the real path, and gates each spawn of the inspector.** | The same section, as the condition of the opening (S4) |
| The wait of the inspector's next spawn on an open pull request's own run, with the `gh run list --commit <HEAD> --event pull_request` that finds the run | The same section, the paragraph opening **Where no run can be read, and once the pull request is open, no dispatched run holds the inspector.** | `agentic pr-wait <N>` reads every check at HEAD after the verdict, so the earlier wait decides nothing (S13) |
| The assertion that the run has passed before the spawn | `tests/text/test_ci_is_dispatched_before_the_inspector.py#test_the_run_is_waited_on_and_has_passed_before_the_inspector` | The behaviour it held goes. What it held of a resumed session, a superseded run and a branch's own run is asserted by the case of S15 |
| The assertions on the wait for an open pull request's run | `tests/text/test_ci_is_dispatched_before_the_inspector.py#test_a_run_that_cannot_be_read_holds_nothing_and_an_open_pull_request_dispatches_none` | The behaviour goes. The case of S10 and S13 holds the rest of what it asserted |

Framed 2026-12-25 by framer, before the build.
