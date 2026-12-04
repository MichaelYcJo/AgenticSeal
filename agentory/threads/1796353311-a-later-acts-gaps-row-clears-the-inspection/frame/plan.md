# Implementation Plan: an open gaps row whose promise a later act first applies clears the inspection

## Technical context

The tree as read at `8e75883d5`.

The work changes text alone. The inspector's rule on open rows stands in `agents/inspector.md` *Order of work* step 4 (design G1). The texts that write, read or close a promise's row of `gaps.md` `## Not verified` are design G4's list: `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*, `templates/records/sdd-plan.md` *Phases*, `agents/crafter.md` *Order of work* step 7, `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, `skills/code-review/SKILL.md` and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*. No script refuses an open row at the pull request (design G6), and the settling session decides each open row after the release (design G7).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| 1. The inspector's step 4 names the new kind and what clears it, and each text of design G4's list states its own party's act on the cell (H1) and the row (H2) | A text outside G4's list that names the row's answerer keeps naming the orchestrator, and a builder writes the row by it; row 9 below leaves the search for such a text to the build, and the round reads the row against H2 | chosen: the inspector clears past a row only where the framer wrote H1 and the builder wrote H2, and today no text has either write them (design G3, G4) |
| 2. The inspector's step 4 alone, as the issue's *Done when* item 1 words it | The framer follows "two causes alone" (design G3) and gives the run to the orchestrator. The crafter's row then names the orchestrator and cites the orchestrator's section (design G4). The orchestrator cannot take the run before the pull request, and the inspector finds a cell that names no later act and withholds, as G2's would have by the words of design G1 | rejected |
| 3. Keep the structure: the inspector withholds on an open row unless an exception names it | An exception the next kind of row needs is added the same way, one paragraph at a time | chosen: the premise that keeps the withhold is that an open row is how the inspector sees a run the orchestrator could take and did not, which is why `tests/behaviour/test_the_inspector_inspects.py` holds it (its case on step 4's rows, read); a row of the new kind is the one open row no party of the run can close |
| 3a. Replace the structure: the inspector withholds on no open row, and the settle decides every row | An orchestrator that skipped a run it could take ships the promise `unverified`, and no party before the pull request names it | rejected |
| 4. The orchestrator closes the row before the pull request as deferred to the later act | A closed row reads as a run taken. `agentic settle` lists open rows alone (design G7), so the first application of the promise is never read | rejected |
| 5. The row moves out at the pull request, to an issue or to `agentory/follow-up.md` | `agentory/follow-up.md` holds items that wait on prerequisite work, not a check of a rule already shipped. An issue for every such promise is one nobody waits on, where the settle opens an issue only for a row something on record needs (design G7) | rejected |
| 6. A script reads the cell and the row and decides the kind | Whether a cell names a later act is a question of meaning, and G2's cell names it in words no grammar would hold (`skills/core/SKILL.md` *The first value: efficient development through the IADD process*) | rejected |
| 7. Where the kind is defined: `skills/implement/framing.md` holds what makes a promise this kind and what its cell holds, and the inspector's step 4 states its clearance in its own words | The two texts drift; each states only its own party's act, and H1 and H2 are the form both follow, which a round reads | chosen: `skills/implement/framing.md` opens by saying no party but the framer acts from it, so a citation of it from the inspector's step would send the inspector into a file cut for another party |
| 7a. The kind is defined in `agents/inspector.md` alone, and the framer's and the builder's texts cite it | The framer and the crafter open the inspector's definition at their own steps, and pay for the whole file on each spawn that does | rejected |
| 8. The issue's *Done when* item 1 is run by spawning an inspector over a work item that holds such a row | The promise is what a file states, so its run on the real path is a case that reads the file in the tree (`skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*); a spawn adds an agent's cost and an eval this repository keeps as a smoke run | rejected |
| 9. Each further place outside `docs/` that names the answerer of a promise's row, or the open rows the inspector lets stand, beyond design G4's list and *Scope* item 8 | — | left to the build: the proofer reads what the build took, in `trail/phases/phase-1.md` under `## What this phase found`, where the builder names each further place it found and what it changed there, since design G5 is a sample of G4's list |
| 10. The words of each sentence, and where it stands in its paragraph, within what H1 and H2 state | — | left to the build: H1 and H2 fix what each sentence holds, and its readers are agents that read the meaning |
| 11. Whether the texts of *Scope* items 2 to 7 also take a case | — | left to the build: the round reads what each text says either way, and no later phase and no program reads a case's presence |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | design *Scope* items 1 to 9; H1 and H2 | `bin/test tests/<file> -q` on each test module the phase changes, and `bin/test tests/text tests/behaviour -q` (`CONTRIBUTING.md` *What a contribution is asked for*); `uvx ruff check` and `uvx ruff format --check` on each Python file the phase changes. The issue's *Done when* item 1, on the real path: the case of *Scope* item 9, which reads `agents/inspector.md` in the tree, shown red with the new sentences of step 4 deleted. *Done when* item 2: the plugin's side is item 1's case, and the role bundle's side is MichaelYcJo/owlery#802, which no run of this work item takes | edcc96966 |

## Overlap with the release

The spawn names #1805, #1829 and #1831 as the release's other items. Read on 2026-12-04: #1805's and #1829's branches carried their `routing.md` alone, and #1831 had no branch.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1831 (orchestrator texts: a pushed commit is never amended, and a row naming a commit or a run is checked by command first) | Its issue asks for its rules "where a fix, a row or a close is written", which is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, and may be `agents/crafter.md` step 7 and `skills/implement/fix-pass.md`; this work changes all three (design *Scope* items 4, 5 and 7) | #1830, this work item | The orchestrator starts #1831 after #1829 and this work item merge (milestone `release: 0.51.0`, its description's *Order*, read 2026-12-04), so #1831's frame reads this item's sentences about the row in the release branch and states its own beside them. The two state different facts of one row, how a closed row names its run and which open row stands, so neither rewrites the other's |

#1805 changes `agentic pr-body`, which copies `gaps.md` and reads no form this work changes, and #1829 changes the signals table of `skills/code-review/orchestration.md`, which this work does not touch; neither meets this work.

## Operational impact

No migration, no environment variable and no dependency. This pull request carries no version move.

The inspector's verdict is a gate, so `CONTRIBUTING.md` *What a change to a gate must carry* asks for these:

- **Failure direction.** The change allows more: an open row of the new kind no longer withholds. A wrong allow clears a work item whose promise a party could have run before the pull request, because its cell gave the promise to a later act; the round reads the cell, and the inspector reads whether the act runs only after the merge. A wrong deny, the rule as it stands, withholds every work item whose promise only a later act applies, with no repair before the pull request, or is cleared against the definition's words, as Owlery's #545 was. The allow is the cheaper mistake.
- **Prompt budget.** No question to a person.
- **Platforms not tested.** None: the change is text and a case that reads text.
- **What it reads.** No script reads the cell or the row. The inspector reads both at step 4 and the proofer at each round, each for what they mean. `lib/gaps.py` reads the row as it reads any open row.
- **What it removes.** Nothing, as design `## Removes` states.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | What the reading of the frame at the spawn proposed: 1 proposal; 1 agree, 0 agree with a change, 0 reject. | The orchestrator read `frame/design.md` and `frame/plan.md` at `1796caacf` against the issue's *Done when*. *Scope* items 2 to 7 reach past the inspector's definition that *Done when* item 1 names, and *Alternatives considered* row 2 shows why the inspector's step alone would leave no framer or builder writing the cell and the row it clears on; *Done when* item 2's plugin side is this work and MichaelYcJo/owlery#802 holds Owlery's. The one proposal: *Overlap with the release* named #1831 as merging first, where the run starts #1831 after #1829 and this work item merge; the framer agreed and folded it at `407667be6`. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | The inspector's definition withholds on an open row whose promise only an act after the merge first applies, which no party of the run can close, so a correct work item is withheld or cleared against the definition's words; the change corrects that rule and the texts that write the row. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
