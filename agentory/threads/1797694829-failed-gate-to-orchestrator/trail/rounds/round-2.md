# Review round 2: 1797694829-failed-gate-to-orchestrator

```aicd
target: 07c57e1ab, fixes ee18ad6a1..07c57e1ab
```

This is a verifying round. Its target is the diff of round 1's fix pass, from round 1's target `ee18ad6a1` to `07c57e1ab`: the orchestrator's frame corrections in `2901d1d8a`, the fixes in `a91715ff3`, the three rewraps `d4fe80d6b`, `2ba75df8d` and `4fc46fdd9`, and the commit of round 1's record. The round read round 1's record first, then the issue (#2041) and `routing.md`, then the fix diff with the code it calls. That code is step 2, step 4, step 5 and the re-run rule of `agents/inspector.md`, the paragraph opening **On the broad run's exit 1 spawn nothing more.** of `skills/code-review/gate-to-pull-request.md`, and `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*. Only then did it read the work item's records whole at `07c57e1ab`.

The round carried these coordinates from round 1 and did not search for them again: where step 2, step 5 and the re-run rule stand in `agents/inspector.md`, and that `skills/code-review/scripts/pr_body.py:427` names the section the body copies. Every verdict below was reached at `07c57e1ab`. The range holds no merge of the base.

## Findings

### 1. The row of `gaps.md` for A8 gives its run to the orchestrator after the verdict, so the inspector withholds on the open row and no party can close it before the inspection

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797694829-failed-gate-to-orchestrator/gaps.md:9`, `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md`
evidence: read `agents/inspector.md:169-173`, `agents/inspector.md:181-193`, `skills/implement/before-the-preflight.md:14-26`; executed `bin/agentic pr-body <scratch>/item-copy --body <scratch>/body.md --base origin/release/next`, `<scratch>` being this round's scratch directory and `item-copy` a copy of the work item's directory holding a title-prefix row and a placeholder `pr.md`; executed `git grep -n -F "after the verdict" -- agentory/threads/1797694829-failed-gate-to-orchestrator/`
regression: round-1#3
```

Why it matters: the unit is the row of `gaps.md` `## Not verified` that `a91715ff3` added for A8, together with the correction row of `frame/plan.md` *Judgments of the run* that `2901d1d8a` added. Round 1's finding 3 and the correction row give A8's run to the orchestrator after the verdict. The fix pass wrote that placement into the row's `Who must answer` cell: "the orchestrator, when it writes the body after the verdict". The defect came from round 1's own paste-ready fix. That fix proposed both rows with the run placed after the verdict, and round 1 did not read them against step 4 of `agents/inspector.md`.

The inspector reads every open row of `## Not verified` at step 4. Under `agents/inspector.md:169-173`, a row that stands open is a `withheld` reason, except four kinds. The four kinds are a person's row that `frame/questions.md` holds, a promise that a later act first applies, the broad run's row and the pull request's checks row. The A8 row is none of them. It is not the second kind, because that kind needs "an act that runs only after the pull request merges". The body is written before the pull request opens, and `agents/inspector.md:192` withholds on a row "whose act a party could take before the pull request". `skills/implement/before-the-preflight.md:14-26` lists what the orchestrator takes before the preflight. A run a cell gives it is on that list, and the only rows left open through the inspection are the broad gate, a platform run the pull request's checks take, and a later act.

So an orchestrator that acts on the row leaves it open until after the verdict. The inspector then withholds on it. The body that would close the row is written only once `inspection.md` reads `cleared`, so the run waits on a verdict that the open row withholds. The loop costs at least one more inspection and a correction made after it.

The run can be taken before the preflight. On a copy of the work item's directory that held a title-prefix row and a placeholder `pr.md`, `agentic pr-body --body` exited 0. The body it wrote holds `## Operational impact` at its line 40, with the paragraph opening **What a failed gate cost, before and after.** at line 46. Both stand above the first `<details>` at line 62. The prefix row is one the orchestrator writes before the preflight in any case (round 1, finding 3). So the orchestrator can show A8 and close the row before the inspector reads it.

The search printed three places that state the run's placement after the verdict outside the round records: `frame/plan.md:36`, which is phase 1's *Verified by* cell; `frame/plan.md:71`, which is the correction row; and `gaps.md:9`. The search is a sample under contract rules 12 and 19, since a statement of the same placement in other words escapes it. The snippet below covers all three.

```markdown
`gaps.md` `## Not verified`, in place of the A8 row:

| A8: the pull request body that `agentic pr-body` composes holds the text of `frame/plan.md` *Operational impact* above the fold, shown before the preflight on a copy of the work item's directory under `<scratchpad>/<work-item-id>/` that holds the title-prefix row of *Judgments of the run* and a placeholder `pr.md`: `agentic pr-body <copy> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` exits 0, and its `## Operational impact` stands above the first `<details>` | the orchestrator, before the preflight (`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*) |

`frame/plan.md` *Phases*, phase 1, the *Verified by* cell, in place of its
last sentence:

Second *Done when* item, the body states the wait's cost or why it stays: the orchestrator, before the preflight, runs `agentic pr-body <copy> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` on a copy of the work item's directory that holds the title-prefix row and a placeholder `pr.md`, and the body holds the text of *Operational impact* above the fold (A8)

`frame/plan.md` *Judgments of the run*, a new correction row written by the
orchestrator:

| 2026-12-20 | Which frame statement this corrects: `frame/plan.md` *Judgments of the run*, the row that gives A8's run to the orchestrator after the verdict, and `frame/plan.md` *Phases*, phase 1, the *Verified by* cell's sentence on the second *Done when* item. An open row of `gaps.md` that gives the orchestrator a run after the verdict is a `withheld` reason at step 4 of `agents/inspector.md`, so A8's run is the orchestrator's before the preflight. On a copy of the work item's directory under `<scratchpad>/<work-item-id>/` that holds the title-prefix row and a placeholder `pr.md`, `agentic pr-body <copy> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` exits 0, and the body it writes holds the text of `frame/plan.md` *Operational impact* above the first `<details>`. | Round 2, finding 1, whose probe ran that command on such a copy at `07c57e1ab`. | `agents/inspector.md` *Order of work*, step 4; `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* |
```

```aicd
verdict: fixed 0a5528b63
answer: The orchestrator's correction row of `frame/plan.md` *Judgments of the run*, committed in `7fa771d0c`, gives A8's run to the orchestrator before the preflight, on a copy of the work item's directory with the title-prefix row and a placeholder `pr.md`, and the *Verified by* cell of phase 1 states it in place; `0a5528b63` rewrites the row of `gaps.md` `## Not verified` to that run and that answerer, as the finding's paste-ready fix gives it. The round's nit on *Operational impact* is corrected in place in `7fa771d0c`, with its own correction row. The fix touches the work item's records alone.
location: `agentory/threads/1797694829-failed-gate-to-orchestrator/gaps.md`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/gate-to-pull-request.md:306-314` now has the inspector beside the next run read `inspection.md` by its step 2. It audits as a first run where no verdict block stands, and takes the re-run rule where one stands. That keeps A5, and its sentence cites the rule whose exceptions apply. Read against `agents/inspector.md:62-65` and `agents/inspector.md:431-492`. The finding's search, `git grep -n -F "to read on from" -- agents skills docs tests`, re-run at `07c57e1ab`, printed no line. `git grep -n -i -E "as a first run|audits whole|whole audit|no verdict block to read" -- agents skills docs tests templates evals`, outside `docs/experiments`, printed only the re-run rule, its cases and the new sentence. The case at `tests/behaviour/test_the_inspector_inspects.py:1437-1446` was seen red by this round's own `agentic red` run (`## Probes`), failing on that assertion. The same claim in `frame/plan.md` *Operational impact* is left in the records alone and is a nit below.

```aicd
confirms: round-1#2
```
What holds: the fourth row of `frame/design.md` `## Removes` is gone, and the correction row of `frame/plan.md` *Judgments of the run* says the third row alone grounds the raise to three rounds, opening with the correction row's words. Read at `07c57e1ab`.

```aicd
confirms: round-1#4
```
What holds: step 4 at `agents/inspector.md:201-204` now gives the hand-back where the gate's PID was named, and the verdict `no broad run at HEAD` where none was. That matches the bullets of step 5 at `agents/inspector.md:349-362`. The docstring at `tests/behaviour/test_the_inspector_inspects.py:613-620` states both cases. The assertion at `tests/behaviour/test_the_inspector_inspects.py:476-481` was seen red in this round's `agentic red` run, failing on that string. The finding's search, re-run at `07c57e1ab`, printed only `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:92`, which states the verdict for a spawn with no PID and holds. This round also read step 3's sentence at `agents/inspector.md:91-93`, which gives the row of `## Claims re-run` where step 5 finds no run. It holds, since with the PID named step 5 writes no row at all. The close leaves the last bullet of `trail/phases/phase-1.md` standing, and that holds under `skills/implement/fix-pass.md` *The close blocks, last*. A phase record states its phase at the commit its Status cell names, `b1105cd57`. A sentence of it that a fix makes false of HEAD stays, and the close's `answer:` names that sentence and what HEAD holds, which this one does. Part of the bullet, that the step 4 sentences "reach only a spawn with no PID", is what round 1's finding 4 found false of `b1105cd57` itself. For such a sentence that section says a repair "may" correct it, so leaving it is allowed either way. A phase record is also no record a later step acts on, so the bullet grounds no nit.

What matched: whether the change does what the issue asks. The fix diff leaves the answer of round 1 in place: beside a named PID, step 5 writes nothing and hands back, and step 4 now says the same (`agents/inspector.md:201-204`, `agents/inspector.md:349-357`), read.

What matched: whether what worked before still works. A spawn with no PID keeps `Verdict: withheld reason: no broad run at HEAD` at step 4 and at step 5 (`agents/inspector.md:203-204`, `agents/inspector.md:358-362`). The orchestrator's answer to an earlier release's block is unchanged (`skills/code-review/gate-to-pull-request.md:282-285`). Read.

What matched: whether the tests protect the change. The fix diff touches no seam. It narrows no assertion, since the replaced string of step 4's case stands inside the new one. No case at `ee18ad6a1` pinned the sentences it replaced: `git grep -n -F -e "to read on from" -e "audits as a first run does, since" -e "that step's" ee18ad6a1 -- tests evals` printed only an unrelated docstring of `tests/github/test_release_completeness_check.py`. Both added assertions failed with the two paths as `ee18ad6a1` holds them (`## Probes`). Executed.

The build hands the broad gate over as `unverified`, with the orchestrator named in `gaps.md` `## Not verified`, and that label is honest. The round leaves finding 1 open. Once it is closed, the order of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* comes due: the orchestrator's runs on the real path, then its broad run, then the inspector's spawn.

## Nits

| What differs | Location |
|---|---|
| The paragraph says "the spawn after the repair audits whole". Where `inspection.md` already holds a verdict block, that spawn takes the re-run rule (round 1, finding 1). The correction row on G9 names G9 and the first row of *Alternatives considered*, and does not name this paragraph. `agentic pr-body` copies the section into the body as it stands, which this round's probe body shows at its line 46, so a correction row alone does not reach the body's sentence. The figure is written as "at most", an upper bound, so no reader acts wrongly on it. | `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md` *Operational impact*, the paragraph opening **What a failed gate cost, before and after.** |

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `bin/agentic red --from ee18ad6a1 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:randomly -k 'failed_gate_reaches or broad_gate_to_the_broad_run'" agents/inspector.md skills/code-review/gate-to-pull-request.md` | exit 0, `agentic red: red (exit 1 with the paths as ee18ad6a1 holds them, exit 0 at HEAD 07c57e1ab; ...)`. `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` failed on the string "with the gate's PID named you hand back with nothing written, ...", and `test_a_failed_gate_reaches_the_orchestrator_and_no_verdict` failed on the string "where it holds one, as an earlier inspection of the work item ...". `git status --porcelain` printed nothing after it |
| `bin/agentic pr-body <scratch>/item-copy --body <scratch>/body.md --base origin/release/next`, the copy holding a title-prefix row and a placeholder `pr.md` that this round added | exit 0; the body holds `## Operational impact` at line 40, the paragraph opening **What a failed gate cost, before and after.** at line 46, and the first `<details>` at line 62 |
| `git grep -n -F "to read on from" -- agents skills docs tests` (round 1, finding 1) | no line |
| `git grep -n -i -E "failed or was stopped\|keeps the verdict\|keeps its verdict\|that step's .no broad run" -- agents skills docs tests` (round 1, finding 4) | one line, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:92` |
| `git grep -n -F "after the verdict" -- agentory/threads/1797694829-failed-gate-to-orchestrator/` | `frame/plan.md:36`, `frame/plan.md:71`, `gaps.md:9`, and lines of `trail/rounds/round-1.md` |
