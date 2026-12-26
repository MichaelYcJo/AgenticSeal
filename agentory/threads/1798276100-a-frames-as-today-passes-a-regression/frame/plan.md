# Implementation Plan: a frame's "as today" passes a regression, and a left-out case is decided before the build

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. A failure row carries `at the base:` in its *Verifiable how* cell (H1, H2) | A framer writes a line that is true of other events | chosen: the cell is empty where the step is skipped, the round and the orchestrator already read it, and H2 asks for the events in their order with the failure coming once |
| D2. The round runs a failure row at the base and at the target and writes both results in one row of `## Probes` (H3) | Each such row costs a run | chosen: reading passed it (`frame/grounding.md` F3, F5). The cases go into one probe file |
| D3. The orchestrator reads that the evidence stands, before the build and after a finding round (H4) | One more read of a record it opens anyway | chosen: a gap that no party looks for is not visible |
| D4. The decision stands in a *Decision* cell of *Cases left out*, and a deferral that departs from an item is also written into the issue's item (H5, H6) | The cell and the item come apart | chosen: the crafter, the fix pass and the round read the cell, and the inspector and the owner read the item. Each says what its reader acts on. The inspector takes the exception as part of the item only where it is timed before the build's first commit |
| D9. The builder names each deferred case in `gaps.md` `## Not done`, with the home the *Decision* cell names (A12) | The row stands inside the fold of the pull request body and is not opened | chosen: it is the route the plugin has for what was deliberately left, and the exception in the issue closes with the issue |
| D5. Three bars on a deferral: a lost behaviour, a case the issue names, and the issue's harm outside a state the merged version cannot bring about (H6) | A case worth deferring is barred and costs a round | chosen: they keep what #2146 catches, and let the case of owlery#1767 be deferred (F7). Q1 of `frame/questions.md` puts the limits to the owner |
| D6. A decision is made only before the first build spawn (H6) | A case found later cannot be deferred this way | chosen: after a round raised a case, a deferral would close a `must` by the orchestrator's word |
| D10. A case decided as built goes to the framer that framed as a decision, in the reading's message or in one after its answer, and the framer rejects none (H6) | The framer finds that the case takes more than the row said, and the exchange goes on | chosen: the bound of one exchange keeps the orchestrator from overriding the framer's judgment, and here the owner gave the judgment to the orchestrator (#2176). The framer names the larger cost once, and the orchestrator decides once more. A row left `open` brings the case back after the build |
| D11. The grounds of the cases decided as built stand in a row of *Judgments of the run* apart from the reading's, whoever drew the frame (H6) | One more row in such a run | chosen: the run's table reads the reading's four numbers (`frame/grounding.md` F17), and one form serves both frames |
| D7. The bars stand in a section of their own in `skills/implement/frame-reading.md`, which a round opens only at a `deferred` cell, and a framer only where it asks whether a case may be deferred or handles one decided as built | A round has one more section to open | chosen: every other round pays nothing for them |
| D8. The measurement is two runs on one build, before round 1 (H8) | Two runs show no rate | chosen: the first compares with the kept round, and the second shows the deferral and is the second try at the regression |
| How the cases are cut and named, and the words of the rules in `docs/running/the-agent-set.md` and `docs/running/the-run.md` beyond what `## Rule changes` states | None | left to the build: no person, program or later phase reads the spelling, and H1 to H7 hold what a party acts on |
| Each further statement of R1 to R7 that the searches of `frame/design.md` do not match, outside the policy root | A sentence left standing says the old fact | left to the build: the proofer of the first round stands on it, and reads each such place in `trail/phases/phase-1.md` under `## What this phase found`, and for R6 and R7 the close of finding 6 in `trail/rounds/round-1.md` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A frame shows what the base does where it says a failure ends as today, and the round runs it at both commits. A case the frame leaves out is built or deferred before the build, and the round and the inspector read that decision. The commits of #2177 come before those of #2176. *Scope* items 1 to 8; H1, H2, H3, H4, H5, H6, H7; R1, R2, R3, R4, R5, R6, R7 | The suites: `bin/test tests/text tests/behaviour tests/evals tests/lib/test_fields.py tests/lib/test_gaps.py tests/skills/test_chain_check.py tests/skills/test_open_row.py tests/skills/test_gate_records.py -q`, and the command of the `Fast checks` key. Each new or changed case is shown red with `agentic red` against the commit before the change. #2177, first *Done when* item: the cases of A1 and A2 on the files in the tree. #2177, second and third: M and P of H8, the orchestrator's runs, because they spawn an agent. #2176, first: the case of A5, which runs `agentic section` on the template in the tree. #2176, second: the cases of A6, A7 and A12 on the files in the tree, and the orchestrator's own decision of run 2's rows. #2176, third: D and E of H8, the orchestrator's runs, because they spawn an agent. The build writes the rows of `gaps.md` for H8 as `before the preflight` | 38aa16f5b |

## Overlap with the release

The spawn names #2162 as the release's other work item, merged before this branch was cut. No open item meets this work.

## Operational impact

- No migration, no new environment variable, no new dependency and no new configuration key. A frame drawn before this work has no *Decision* cell and no `at the base:`, and a round judges its left-out cases as before and runs its failure rows.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: no gate, hook or script changes. An "as today" of a failure is raised more often, and a wrong finding there costs a judgment and at most a fix pass. A left-out case is raised less often, and a wrong deferral ships that case; the bars of H6 bound it, and the round still runs the case.
  - Prompt budget: no question is put to a person during a run.
  - Platforms: nothing here depends on one.
  - What it removes: `frame/design.md` `## Removes`.
  - What it reads: no script reads the new cells or the new row of `## Probes`. The orchestrator, the crafter and the proofer do, and the inspector reads the exception in the issue's item.
- The orchestrator edits a *Done when* item of an issue where it defers a case that departs from it. GitHub keeps the body's edit history.
- A deferred case may open an issue or a row of `agentory/follow-up.md` before the build, by the homes `docs/running/the-run.md` *The run* gives.
- The measurement spawns two proofers, at about USD 2 to 4 each, and a third only where run 1 misses the early number.
- Not shown before the release: that a framer fills the two new cells. Q2 of `frame/questions.md` holds that.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-26 | What did the reading of the frame at the spawn propose? 2 proposals: 1 agree, 1 agree with a change, 0 reject | The frame as the framer handed it back, before its first commit, which holds the fold. Both proposals speak of a deferral or a section that no text led its reader to | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-26 | Does the fix of round 1 owe the measurement of the changed proofer again? No | The fix takes out a contradiction between two sentences on a deferred case and a bar that a deferral met by its own exception. Run 2 of the measurement already read the deferral as the text now states it, so no sentence asks for another reading | `frame/design.md` *The measurement of the changed proofer*, **When** |
| 2026-12-26 | Which prefix the pull request's title takes: `fix:`. | A frame called a failure's result unchanged where the base ended otherwise, and the round passed it; the change corrects what each reads. The part of #2176 moves a decision to before the build and adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
