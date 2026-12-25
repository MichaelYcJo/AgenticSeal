# Review round 2: 1798208121-the-inspector-waits-for-a-run-it-does-not-need

```aicd
target: e4f531a8bf1fe98bba5b4be4903da35ff487bff2, fixes 470982a30..e4f531a8b
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/dispatch-and-opening.md:249` limits the missing job to a `Test runner` that names a check, so under `local` the opening waits on the platform run, as the last paragraph of the section says. The search of round 1 prints lines 93, 156 and 249, and each stands under a named check. The section's first paragraph, its paragraph on a pass and the paragraph on `local` now state the same exceptions.

```aicd
confirms: round-1#2
```
What holds: the pass under `local`, the opening with no dispatch, the run the opening reads under `local` and the missing second dispatch after a fix pass are each held by a case. Each was broken again and was red.

```aicd
confirms: round-1#3
```
What holds: a row closes only on a run that covers HEAD, in the section, in `skills/code-review/preflight.md:54` and in `skills/implement/before-the-preflight.md:25`. A row that a dispatched run alone answers waits on a run that covers HEAD, dispatched first where none does, in the section and in `skills/implement/before-the-preflight.md:50`. The other two lines round 1's search prints concern the spawn's wait. The definition of covering now speaks of any commit, so it fits HEAD.

```aicd
confirms: round-1#4
```
What holds: a resumed session that finds no run covering the audited commit dispatches at HEAD, and the opening waits on that run (`skills/code-review/dispatch-and-opening.md:133`). The opening's lead names the run it reads, so an older passed run of other code satisfies nothing. A run at HEAD covers the audited commit where the records alone separate the two. Where a clean merge of the base stands between them, the sentence names the run to wait on, and that run reads the merged tree.

```aicd
confirms: round-1#5
```
What holds: S11 of `frame/design.md` decides the look, and the section states it as decided: once, directly after the wait, over each row still open, none where the opening waits on no run and none once the pull request is open. `skills/code-review/open-pull-request.md:17` gives the look the same place.

```aicd
confirms: round-1#6
```
What holds: `skills/code-review/open-pull-request.md:19` names the run of `agentic pr-body`, and a case was red with the words replaced. The old sentence stands nowhere in `skills`, `docs` or `tests`.

What matched: whether the change does what the issue asks. The whole section was read again as one procedure. Under a named check, the run was taken as in progress, passed, failed for a defect, failed in a file the diff does not reach, taken by no runner once and twice, unreadable, superseded and not covering the audited commit. Each was set against an inspector not yet spawned, working, `cleared`, `withheld` and `undecided`, in one session and in a resumed one. Under `local` or an absent key the same was read with the one dispatch, none, and the dispatch after a defect's repair. Each pair has one next act. The pull request opens only on a pass of the run the opening reads, or where the text names why that run holds nothing.

What matched: whether what worked before still works. The reflowed text of `skills/code-review/preflight.md` and `skills/implement/before-the-preflight.md` changes no words beyond the coverage condition and the dispatch owed where no run covers HEAD. The wait of an unattended session no longer excludes the wait a row owes before the preflight, and an open pull request still allows the dispatch that row needs.

What matched: whether the tests protect the change, by the breaks under `## Probes`. Three replaced phrases survived: `skills/code-review/dispatch-and-opening.md:13`, `skills/code-review/dispatch-and-opening.md:136` and `skills/code-review/dispatch-and-opening.md:271`. Each repeats, or points to, a condition that another sentence states and a case holds, so no behaviour is left without a case.

## Nits

| What differs | Location |
|---|---|
| S4 has the wait stand directly before `gh pr create`, where S11 and the text now put the look for skipped cases between the two. *Scope* item 6 and A2 of `frame/plan.md` say the same as S4 | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/frame/design.md` *User scenarios & acceptance* |
| *Scope* item 1 and a row of R1 say that what a passing run is stays as it stands, where the text now limits the job of the key's name to a named check | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/frame/design.md` *R1 The dispatched run is waited on before the runs on the real path and before each spawn of the inspector* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a session given the six states names the act the text gives | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator, before the preflight |
| Whether the next work item's spawn comes under a minute after the later of the dispatch and the preflight's exit 0 | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator of that run |
| The full suite, `unverified`, and the dispatched run on the target, not read by this round | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator |

## Probes

Each command ends with the `--tests` command of finding 2 of round 1, and each `<text>` was replaced by `REMOVED`.

| Command | Result |
|---|---|
| `bin/agentic mutate skills/code-review/dispatch-and-opening.md`, `--replace <text> REMOVED` for each of: `dispatched run passes here`, `Where no dispatch was made`, `dispatch after a fix pass`, `` reads `local` or is absent the newest dispatched run ``, `and, under a named check, lists`, `` where `Test runner` names a check, the run lists ``, `commit, it dispatches at HEAD`, `` under `local` a run it finds owes no second dispatch ``, `a dispatch leaves no run`, `over each row still open`, `it takes no such look`, `dispatching it first where`, `except where a paragraph above leaves it unheld`, `except where they leave the opening unheld`, `while the wait for a row` | 15 mutants: 12 red; the eighth, thirteenth and fourteenth survived |
| `bin/agentic mutate skills/code-review/open-pull-request.md`, for `` The run of `agentic pr-body` writes `` and `followed only by the look` | 2 mutants, 2 red |
| `bin/agentic mutate skills/implement/before-the-preflight.md`, for `that covers HEAD passed` and `dispatches one where none does` | 2 mutants, 2 red |
| `bin/agentic mutate skills/code-review/preflight.md`, for `HEAD had passed at the read` | red, on `test_the_rows_close_before_the_preflight_only_where_the_run_has_passed` |
