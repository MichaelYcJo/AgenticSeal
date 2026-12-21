# Review round 2: 1797828518-ci-is-the-broad-runs-evidence

```aicd
target: 169feaf57, fixes 09f5eacc3..3fab82a61
```

This round verifies the fix pass over round 1, the commits `fde8d59a0`, `6ea886f12` and `3fab82a61`. It read round 1's closes first and reviewed only the fix diff. It carried round 1's coordinates and re-ran the preflight its findings 1 and 2 rest on. It graded by the rules at the release branch's HEAD.

## Findings

### 1. The inspection's memo row is now `a later act, phase 2`, a kind for acts after the merge, and its close after the verdict would lapse the inspection

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/gaps.md:13`
evidence: read `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/gaps.md:13`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/plan.md:46`, `skills/implement/framing.md:171-195`, `skills/implement/before-the-preflight.md:26-30`, `skills/code-review/scripts/chain_check.py:411`
reopens: round-1#2
```

Why it matters: round 1's close holds for the preflight, which no longer refuses this row. It does not hold for the row's kind. `skills/implement/framing.md:171-195` defines a later act as one that runs only after the pull request merges. It also says the work item's own pull request is not a later act. This row's own text has the orchestrator spawn the inspection after the preflight, before the pull request opens, and phase 2's cell gives the run to that inspection, not to a later act. The close's answer says the orchestrator closes the row from `inspection.md`. A row of this kind stays open, and the orchestrator closes none of it (`before-the-preflight.md:26-30`). Closing it after the verdict edits `gaps.md`, which is not a closing record (`chain_check.py:411`), so the inspection lapses. That is the class of round 1's finding 3. Left open, the row tells the settle and the release's readers that an act after the merge is still owed.

The run needs no memo row. It is the inspection the order takes anyway, and `inspection.md` is its record.

```text
gaps.md:13 is closed `recorded in frame/plan.md` before the preflight, through
`agentic close-row <item> --row "Done when 2 on the real path" --record frame/plan.md`,
and no row is opened again: phase 2's cell already gives the run to the inspection the
order spawns after the preflight, whose `inspection.md` the orchestrator reads.
```

```aicd
verdict: fixed 05a2f98c1
answer: The orchestrator made the fix the record gives, in the work item's records alone: `gaps.md`'s row for this work item's own inspection is closed on `frame/plan.md`, whose phase 2 cell gives the run to the inspection itself, and no new row opens, so nothing is committed to `gaps.md` after the verdict. The fix touched the records alone, which the inspector reads.
location: `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/gaps.md`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the records arm of `agentic gate --preflight --base 952dcb9ba`, run again at `169feaf57` in `<clone>`, names no line of `frame/design.md`. Each `to` is the text its document holds.

```aicd
confirms: round-1#3
```
What holds: `skills/code-review/gate-to-pull-request.md:228` leaves the broad run's row open, "as the pull request's checks row stays open", and closes nothing after the verdict. `tests/text/test_a_declaring_repository_takes_no_broad_run.py:140` pins the sentence (read).

```aicd
confirms: round-1#4
```
What holds: `agents/inspector.md:230-232` now says a key that will not read is refused before the preflight's commit, by the orchestrator's run over the records, and not by the preflight. The run over the records is `agentic pr-body --records`. The departure from round 1's text holds: `tests/behaviour/test_the_inspector_inspects.py:698-711` forbids the name `agentic pr-body` in the inspector's definition. A case pins the sentence (read).

```aicd
confirms: round-1#5
```
What holds: the merge case pins the paragraph's sentence alone, and the README case pins one sentence of each edition with no count (read, `tests/text/test_a_declaring_repository_takes_no_broad_run.py:149-159`, `:243-256`).

```aicd
confirms: round-1#6
```
What holds: `chain_check.py --baseline 952dcb9ba --root <clone>` at `169feaf57` prints "spawned after the preflight", and `tests/skills/test_chain_check.py:3568` pins it (executed).

```aicd
confirms: round-1#2
```
What holds: for `gaps.md:9`, the kind `the broad run` holds. `agentic pr-wait` answers it once the pull request opens, the same way phase 2's broad run row is answered, and `frame/plan.md:45` says so. The preflight no longer names the row (executed). Finding 1 above reopens the close for the row at `gaps.md:13`.

What matched: the fix diff touches no seam between units. It changes one message string with its case, three sentences with their pins, and records.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `bin/agentic gate --preflight --base 952dcb9ba --root <clone> --keep-output <scratch>/pre2` at `169feaf57` | exit 1; records arm names `gaps.md:8` alone, the dispatched run's row, and no line of `frame/design.md` |
| `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <clone>` at `169feaf57` | the inspection arm's line ends "spawned after the preflight" |
