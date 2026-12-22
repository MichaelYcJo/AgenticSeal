# Design: 1797917129-ci-runs-at-the-builds-close

The tree as read at `23f3c6bc738e91f985d615bf2d114e028e901f5e`.

## Scope

Where `agentory/config.json` names a check in `Test runner`, the suite runs whole for the first time on the pull request, after the inspector has cleared (`frame/grounding.md` F1). This work has the orchestrator dispatch that check's workflow on the work item's branch at the build's close and after each fix pass, and read its result before the runs on the real path and before every spawn of the inspector. The dispatch turns on facts read from files, and the judgment of a platform risk stays only where the key reads `local`. The results are rows S1 to S13 of *User scenarios & acceptance*, and the decisions behind them are the `chosen` rows of `frame/plan.md` *Alternatives considered*.

In:

1. **The rule's one statement.** `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **Where the work's risk is platform-specific, run the other platforms before the broad run.**, is rewritten in place. It states the dispatch on the facts of A1 of `frame/plan.md`, its moments (A3), the result it reads and the command that waits on it (A4), where a failure goes (A5), the open pull request (A6), a dispatch or a read that cannot be made (A7), a run superseded by a newer dispatch (A8), and the record it writes (A9). It keeps, for a key that reads `local`, the judgment of a platform risk with its dispatch before the broad run (A2). It keeps what both cases share once: nothing is pushed under `stop before the pull request`, a dispatched run has no merge commit and starts no `hygiene` workflow, and each `gaps.md` row the run answered closes through `agentic close-row` on the command that read the run's result. That command is one that waits for the run to complete, `gh run watch <run> --exit-status`, in place of `gh run view <run> --exit-status`, which exits 0 on a run still in progress (F4).
2. **The order of a ticket meets the rule at its moments.** `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2, cites item 1's paragraph where the proofer's rounds follow the build's last phase, and again where the orchestrator takes its runs on the real path. It states none of the paragraph's conditions.
3. **The pull request's half cites the rule and narrows its stated limit.** `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*:
   - The paragraph opening **The stated limit: a defect that only one platform shows** states the limit only for the cases in which no dispatched run is read before the inspector, by citing item 1's paragraph for which those are. Its repair path cites item 1's paragraph for the inspector's next spawn on an open pull request (A6).
   - The sentence "unless the dispatched run of `skills/code-review/orchestration.md` before the broad run answered it and closed its row" names the dispatched run as read before the inspector's spawn.
   - The paragraph opening **Run `agentic pr-body <item> --records` on the working tree** cites item 1's paragraph for the dispatched run the inspector's spawn waits on, and states none of its conditions.
4. **The runs on the real path name the dispatched run's place.** `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*: the clause "unless a dispatched run of `skills/code-review/orchestration.md` before the broad run answered it and closed its row" names the run as read before the inspector's spawn.
5. **A failure of the dispatched run is a return.** `skills/verify/orchestration.md` *The broad gate*, the paragraph opening **Three returns and stop.**: a failure of the dispatched run that sends the work to a fix pass counts as a return, beside a failure of the check `Test runner` names on the pull request (A5).
6. **The cases.** The pins that read the sentences items 1, 3 and 4 rewrite are rewritten with them: `tests/behaviour/test_the_inspector_inspects.py`, its two phrases "before the broad run answered it"; `tests/text/test_the_rules_have_one_owner.py`, `test_the_owner_names_the_dispatch_command`, whose phrase "runs `gh workflow run <that workflow> --ref <branch>`" item 1 may keep or rewrite; `tests/text/test_the_memo_form_gives_the_closing_openings.py`, whose phrase on `agentic close-row` item 1 keeps. New cases read the files of items 1, 2, 3 and 5 in the tree and hold rows S1 to S10 and S12 of *User scenarios & acceptance*.

Out:

- **`Fast checks`.** `agentory/config.json` keeps its `Fast checks` command without `tests/text/test_no_passage_is_pasted_into_a_second_file.py`. The owner answered so in the batch of 2026-12-22 and left that test's catch to this dispatch (`routing.md` *Why this way*). The dispatch after each fix pass is where #2097's paste would have been caught (`frame/grounding.md` F1).
- **`agentic pr-wait` and the core's invariants.** `agentic pr-wait` stays the gate at the pull request (the issue's *Asked* 3). The dispatched run is no evidence of the broad gate, and the table of `skills/core/SKILL.md` *Judgment is not licence to skip a party* does not change. A dispatched run has no merge commit, and commits that change only the work item's records follow it (F3).
- **A new command or script.** The orchestrator reads the workflow file and types `gh` commands (A4).
- **`.github/workflows/test.yml`.** A dispatch runs every leg the workflow gives it (A10).
- **The documents of the policy root.** None states the dispatch. `docs/running/the-run.md` *The run* already names a workflow run on the work item's branch among the run's own acts, and `docs/running/the-broad-gate.md` still holds, since the dispatched run is no broad gate evidence (F6, F7).
- **The agents.** No definition changes: the crafter writes its rows for a platform's cases as it does, and the inspector reads no dispatched run.
- **The issue's *Done when* 2.** It is a reading over the milestone after the release that carries this work, a later act, which `frame/plan.md` *Phases* names.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The build's close | Given `Test runner` names a check, exactly one file under `.github/workflows/` defines a job of that name, that file declares `workflow_dispatch`, and `routing.md` reads `Destination` `open the pull request`; when the build's last phase closes, then the orchestrator pushes the work item's branch and dispatches that workflow on it, at HEAD | A case reading `skills/code-review/orchestration.md` in the tree; the orchestrator's run of phase 1's *Verified by* cell |
| S2 Each fix pass | Given S1's facts; when a fix pass hands back, whether a verifying round follows it or not, then the orchestrator pushes and dispatches again at the HEAD the pass left | A case reading the same file |
| S3 The read before the runs on the real path | Given S1's facts; when the last round leaves no finding open, or the build's last phase has closed where no round runs, then the orchestrator waits on the newest dispatched run with a command whose exit code says whether the run passed once it completed, before it takes the runs on the real path | A case reading `skills/code-review/orchestration.md` and step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S4 The inspector's spawn | Given S1's facts; when the orchestrator is about to spawn the inspector, then the newest dispatched run passed at HEAD or at a commit that only commits changing files under `agentory/threads/<work-item-id>/` follow. Where a later commit changes another path, such as the orchestrator's own fix of a `should`, a row committed to `agentory/follow-up.md` or a merge of the base, the orchestrator dispatches again and waits before the spawn | A case reading `skills/code-review/orchestration.md` and `skills/code-review/gate-to-pull-request.md` |
| S5 What passes | A dispatched run passes where it completed with the conclusion `success` and lists a job of the key's name that concluded `success`. A run that fails is read as the row of exit 1 of the table in `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* reads a failed check: its failed jobs' logs are read, a failure in a file the diff does not reach is rerun once with `gh run rerun <run> --failed`, and a job no runner took names no defect of the work | A case reading `skills/code-review/orchestration.md` |
| S6 A failure | Given a dispatched run failed for a defect of the work; then the failure goes to a fix pass before any inspection: the fix pass of the round in progress where that pass is still to be spawned, otherwise a repair of its own. The repair takes no close block, a round reads it unless the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it to the inspector, and S2 dispatches again after it. The failure is a return of *Three returns and stop* | Cases reading `skills/code-review/orchestration.md` and `skills/verify/orchestration.md` |
| S7 The key reads `local` | Given `Test runner` reads `local` or is absent; then the orchestrator dispatches only where it judges the work's risk platform-specific, before the broad run, as the paragraph did before this work | A case reading `skills/code-review/orchestration.md` |
| S8 No workflow to dispatch | Given `Test runner` names a check and no file under `.github/workflows/` defines a job of that name, more than one does, or the file that does declares no `workflow_dispatch`; then the orchestrator dispatches nothing, names that in its report, and the pull request's checks are the first full run | A case reading `skills/code-review/orchestration.md` |
| S9 The branch comes back | Given `routing.md` reads `Destination` `stop before the pull request`; then the orchestrator pushes nothing and dispatches nothing, whatever the key reads | A case reading `skills/code-review/orchestration.md` |
| S10 GitHub does not answer | Given S1's facts; when `gh` refuses the dispatch, no run of the branch at HEAD can be found, or the run lists no job of the key's name or lists it skipped; then the orchestrator says so in its report and spawns the inspector without holding it on that run, and `agentic pr-wait` stays the gate | A case reading `skills/code-review/orchestration.md` |
| S11 The pull request is open | Given `Test runner` names a check, the pull request has opened and a repair is pushed to it; then the orchestrator dispatches nothing, since the push starts the pull request's own checks, and the inspector's next spawn waits for the pushed commit's run of the workflow that defines the `Test runner` job to pass, since `agentic pr-wait` also reads the check that holds a `cleared` verdict lapsed until the inspector clears again; `agentic pr-wait <N>` runs once the inspection and the body's write are pushed | A case reading `skills/code-review/orchestration.md` and `skills/code-review/gate-to-pull-request.md` |
| S12 A row closes on a run that completed | A `gaps.md` row the dispatched run answered, a row of the pull request's checks among them, closes through `agentic close-row` on `gh run watch <run> --exit-status`, which waits for the run to complete; no text names `gh run view <run> --exit-status` as that command | A case reading `skills/code-review/orchestration.md` |
| S13 Concurrent runs and interruption | Two work items of one run dispatch on their own branches, and each reads only its own branch's run at its HEAD. A run superseded by a newer dispatch on the same branch is left to finish and decides nothing. An orchestrator that resumes after a stop finds the branch's dispatched run at HEAD by its branch, its event and its commit, and dispatches again where none stands | A case reading `skills/code-review/orchestration.md` |

## User flow

The work changes no flow a user follows: the person still answers the batch and receives the pull request, and the dispatch is a step of the run between the build and the inspector.

## Data & interfaces

The work has no handover: its one phase writes every text and case it changes, and no later phase, program or person reads a format the build leaves.

## Rule changes

The work changes no document of the policy root. The rule it changes stands in the plugin's skill files that *Scope* items 1 to 5 name, and `skills/settle/rule-changes.md` *Rule changes* gives the table to documents of the policy root alone.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The judgment of a platform risk as the condition of the early dispatch where `Test runner` names a check | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **Where the work's risk is platform-specific, run the other platforms before the broad run.** | The facts of `frame/plan.md` A1 decide the dispatch there, in the paragraph *Scope* item 1 rewrites. In the runs of `release: 0.68.0` and `release: 0.68.1`, the first under a named check, the judgment made no dispatch and three of six items failed CI after `cleared` (F1). The judgment stays where the key reads `local`, where its dispatches caught failures before the pull request (F5) |
| `gh run view <run> --exit-status` as the command a dispatched run's row closes on | The same paragraph | `gh run watch <run> --exit-status` takes its place, since the first exits 0 on a run still in progress (F4) |

Nothing else can go. `agentic pr-wait` stays the gate, because the dispatched run reads no merge commit and commits of the work item's records follow it (F3), and the issue's *Asked* 3 keeps it.

Framed 2026-12-22 by framer, before the build.
