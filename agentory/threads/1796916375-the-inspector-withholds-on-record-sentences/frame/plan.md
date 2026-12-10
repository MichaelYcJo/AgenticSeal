# Implementation Plan: the inspector is weighed against its record, and the path after a withheld verdict is cut (#1925)

## Technical context

The tree as read at `e01f5d52e`.

- `agents/inspector.md` *Order of work*, *Never* and *Rules*: the steps *Scope* items 1, 4 and 5 change (`frame/design.md` G2, G3, G5).
- `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them*: the list and the test *Scope* item 1 cites (G3).
- `skills/code-review/gate-to-pull-request.md`: the paragraph that starts the tail and the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.** (G1, G7).
- `skills/code-review/orchestration.md`, the rule opening **A nit obtains no fix pass, no round and no spawn** (G3).
- `skills/implement/orchestration.md` *A small change*, cited and unchanged.
- `skills/code-review/scripts/chain_check.py` and `lib/small_change.py`, read and unchanged: the records arm already passes a tail that is small by count (G1).
- `skills/verify/orchestration.md`, `templates/setup/config.md`, `skills/verify/scripts/broad_gate.py`: the sentences on what runs beside the gate (G4).
- `skills/core/SKILL.md` *Judgment is not licence to skip a party*: one `Held by` cell.
- `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_review_axes.py`, `evals/behaviour/inspector/`: the cases (G11).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| **Keep the inspector as a party of its own, and change what it compares and what follows a withheld verdict.** *Scope* items 1 to 6 | A sentence outside the outgoing records that the inspector no longer compares was one a later reader did act on: it stays wrong in a record until the settle removes the directory | chosen. The premise that keeps the step is that its withholds find defects no round found, and it was checked: 27 defects outside the records in 246 withheld verdicts, ten in product code, and four routes that left code unread (`frame/design.md` *The reading of Asked 1*). Nine of the 27 were cases that pin nothing, found by a re-run from a party that did not write the case. What the reading does not support is the 166 withholds on records, so the comparison that produced them goes |
| **Fold the inspection into the last round**: the last round's proofer re-runs the claims and reads the *Done when*, and the row *No pull request without a cleared inspection* names the last round's record | A work item routed straight to the pull request has no round, so its one reader is gone: four of Owlery's withholds raised such a route over a diff it had outgrown. A fix after the last round, small by count, goes to the inspector today; folded, each such fix owes a round again, which is the cost owlery#1133 showed. The party that reviewed the code would also confirm its own round's closes | rejected |
| **Remove the step**, and let scripts hold what they read exactly | The 27 defects and the run signal of owlery#1133 reach the base. None of them is a fact a script reads: each needed a claim re-run, the issue read against the tree, or a run's result read against the diff | rejected |
| **Keep the step as it stands** | Two thirds of its withholds keep costing a repair and a second inspection for no change outside the records, and a round and the inspector keep reading one difference two ways, as on owlery#1133 | rejected |
| **The inspector compares only the records that leave the work item, and reads every other record sentence as a claim to re-run** (`frame/design.md` H1) | A frame `chosen` row or a phase record's sentence that HEAD contradicts reaches the base's history unread by the last party. No script, settle or release note reads it, and the round has read it as a nit | chosen. None of the 27 catches came from comparing record sentences, and 198 of the 240 withheld verdicts that could be followed changed the records alone. The owner's direction of 2026-12-11, which the orchestrator's reading of this frame carried |
| The inspector holds every record of the proofer's list to the round's test, and lists each other difference as a nit in `inspection.md`, the frame as first drawn | The inspector still reads every record whole to sort a difference into a withhold or a nit, which is the reading whose catches numbered none, and the list of nits has no reader that acts on it | rejected |
| **A repair that is small by count goes to the inspector, by the text that routes it** (*Scope* item 3) | The inspector confirms a fix it asked for. It reads the fix against the two judged clauses, as it reads every small tail today, and a fix that fails one owes a round | chosen. The core's row and the check already give it (G1). The text sends it to a round only by leaving the case out |
| A repair after a withheld verdict always owes a verifying round | The 62 minutes of owlery#1133 again for each repair | rejected |
| **An inspection after an earlier verdict reads the reasons and the diff since** (H2) | What the first audit's sample missed stays missed, where today a second whole reading could meet it. Of the second withholds read, most named the repair's own sentence or the class of the first reason, which H2 still reads; a few named an older difference the first run had passed | chosen. A first verdict already tells the orchestrator to fix what it names and nothing else, and `docs/forms/the-inspection.md` *The inspection* already states that the audit samples. The diff since is read whole, so a repair is never unread |
| A second inspection reads everything again | 8.6 minutes on owlery#1133 for two reasons and an 18-line fix | rejected |
| **The gate and the inspector start together, and the inspector reads the gate's record once, before its verdict, waiting for nothing** (H3) | The gate ends after the inspector, and one more narrow run of the inspector reads the record alone. The gate fails, and the audit's reading of the code that the repair changes is spent. The inspector's runs load the machine while the suite runs, and a case fails in one run of two that would have passed alone | chosen. The invariant holds unchanged: no `cleared` is written without a run at the audited commit. With H2 a failed gate costs the reading of the repair's diff and not a second whole audit. The inspector's runs are narrow and write no file of the working tree (G5). The load is the risk no read settles, and `frame/questions.md` Q1 gives it to #1940 |
| The inspector waits for the gate's record | A failed run writes no run block (G4), so the wait needs a second signal and a bound, a timer no reader stands behind | rejected |
| The order stays gate, then inspector | The tail keeps the sum of both, about 14 minutes of owlery#1130's 64 | rejected |
| **The orchestrator runs `agentic unverified` before the tail** (*Scope* item 6) | The orchestrator closes a row to quiet the listing. The inspector still reads each closed row against what closed it | chosen. About 25 withheld verdicts named a row left open or closed in the wrong form, and that a row stands open is read exactly by a command that exists (G7) |
| A new arm of the gate refuses an open row | An honest open row, a person's or a later act's, is refused, which `skills/verify/scripts/unverified_check.py` names as the failure it avoids | rejected |
| **The inspector's change stands in `agents/inspector.md`, the file that answers for the inspection**, and no new module is added | The file grows | chosen. The work adds no subject: what the inspection compares, the narrow reading and the place of the gate's reading are each part of the inspection's own judgment |
| Where a case of *Scope* item 7 stands among the test files, and what the eval case's scaffold builds | | left to the build: no other person, program or later phase reads either. `tests/behaviour/test_evals_layout.py` holds an eval case to its layout |
| The wording of each sentence the build writes, outside the leads and the words the handovers state | | left to the build: the cases pin the sentences the acceptance rows name, and no other program reads the rest |
| Each further place outside `docs/` that states a sentence this work changes, beyond those G11 lists | | left to the build: the search of G11 is a sample. The reader is the proofer, who reads the phase's record `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing of this plan; #1939's H3 and H4, which stand on the release branch once #1939 has merged | The inspector compares with the tree and the issue only the records that leave the work item, reads every other record sentence as a claim to re-run, and the proofer's and the orchestrator's texts say the same. *Scope* items 1 and 2; H1 | `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_review_axes.py -q` and `bin/test tests/text tests/behaviour -q`. The promise that the definition is changed is held by the cases that read `agents/inspector.md` in the tree (A1 to A5). What the inspector does under it is A1's eval case, a run that spawns an agent, so the orchestrator takes it through `evals/scripts/noninferiority.py run` for the inspector, as `evals/README.md` gives the command, once phase 3 has added the case | |
| 2 | H1 | A repair after a withheld verdict that is small by count goes to the inspector with no round, a second inspection reads the first one's reasons and what changed since, and the orchestrator reads the open rows before the tail. *Scope* items 3, 4 and 6; H2 | `bin/test tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py -q` and `bin/test tests/text tests/behaviour -q`. A6 to A8 and A13 are cases that read the files in the tree | |
| 3 | H2 | The broad run and the inspection start together, the inspector reads the gate's record before its verdict, and the eval case of a record sentence that does not withhold stands. *Scope* items 5 and 7; H3, H4 | `bin/test tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_evals_layout.py -q` and `bin/test tests/text tests/behaviour -q`. A9 to A12 are cases that read the files in the tree. The tail as a run starts two parties, so the orchestrator takes it: this work item's own tail is run as H3 states, from the branch's tree | |

The issue's first *Done when* item, the reading posted on #1925 and #1922, is the orchestrator's act with `frame/design.md` *The reading of Asked 1*. Its third, the benchmark, is #1940's, an act after the merge that the owner's run takes (`routing.md`).

## Overlap with the release

Read on 2026-12-11. The frames of #1939 and #1938 each stood committed on its own branch, and #1926's frame stood on its own branch in the release after this one (`frame/design.md` G8 to G10).

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1939, the fold | `agents/inspector.md` *Order of work* steps 2 and 4, where #1939 adds its H4 and this work rewrites what the steps open and compare. `agents/proofer.md`, the sentence on the inspector's withholding, and `skills/code-review/orchestration.md`, the rule opening **A nit obtains no fix pass, no round and no spawn**, which both rewrite. `skills/code-review/gate-to-pull-request.md`, where #1939 follows a lead it changes and this work rewrites two paragraphs. This work stands on #1939's H3 and H4, as `frame/design.md` *Data & interfaces* states under its table | #1939 | Its plan states the same order. H1 of this work lists the parts #1939's H3 names, so H3 has to stand first, and #1939's change to step 4 is a few sentences that this work's rewrite of the step takes in |
| #1938, the records | No file: #1938 changes neither `templates/records/sdd-inspection.md`, `agents/inspector.md` nor `skills/code-review/gate-to-pull-request.md`, and leaves what `inspection.md` holds and the order of the tail to this work. The two meet in what #1938's texts say of the inspector: its `## Rule changes` paragraph states `inspection.md`'s reader as the tree has it, and its handover H1 keeps the lines of a round record's `## Confirmations` that step 4 of the inspector reads for a close | this work | #1938's plan states the same order: its paragraph is read against the inspector as this work leaves it. Neither item states which commit holds `trail/gate.md` |
| #1926, the crafter, in the release after this one | `skills/agent-contract/SKILL.md` rule 15 and the `seen red` claim's form, which #1926 changes and the inspector's rule *A `seen red` is re-run against the code before the change* reads. This work changes neither | this work | The owner's order of 2026-12-11 (#1922). A script that re-runs a `seen red` claim stands on #1926's handovers and is out of this work's scope |

The order is #1939, then this work, then #1938, which the orchestrator set on 2026-12-11.

## Operational impact

- **Failure direction.** The inspector allows more: it no longer compares a record sentence outside the outgoing records with another or with HEAD. A wrong allow leaves a wrong sentence in a work item's record until the settle removes the directory. A wrong deny, which this work removes, cost a repair and a second inspection each time, 166 times in the history read.
- **What the change takes out.** `frame/design.md` `## Removes` names each rule sentence that goes. The step that runs `agentic unverified` is what it adds, and it blocks nothing.
- **An orchestrator on an older release** runs the gate first and then the inspector. The changed inspector reads the record at its later step and clears as before.
- **No migration, environment variable or dependency.** `inspection.md` files of earlier releases read as before, since no script reads the heading of the table this work renames.
- **Platforms.** The change is text and its cases. No platform runs differently.
- The version does not move in this pull request.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
| 2026-12-11 | What did the reading of the frame against the issue propose? 3 proposals: 2 agree, 1 agree with a change, 0 reject | The orchestrator read the frame at `352b991ae` and sent, in one message to the framer that framed, the owner's direction that the inspector compares only the records that leave the work item, the release's merge order, and a parse of `## Rule changes`. The framer folded all three at `55bd7ff81`; its change kept the reading of `routing.md`'s rows against the diff, which caught four diffs past their route on Owlery | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-11 | Does `Implementation` stay `the session`? No: raised to `crafter`, one fresh crafter for each phase, spawned once #1939 has merged into the release branch | The orchestrator's context holds this release's three frames, their ledger and the release to come, which the owner asked to be finished through its tag overnight; this item rewrites the inspector's step 4 that #1939's H4 edits first | `skills/implement/orchestration.md` *Under agentic*; `skills/implement/merge-order.md` |
