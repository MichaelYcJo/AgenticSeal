# Implementation Plan: a failed broad gate reaches the orchestrator, not an inspection (#2041)

## Technical context

The tree as read at `4512b5580`.

- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* holds the start of the gate and the spawn, and what follows each exit of the gate. `frame/design.md` G1 and G8.
- `agents/inspector.md` *Order of work*, step 5, holds the wait, the reading of the gate's record and the verdict for a record with no run block. `frame/design.md` G1, G7 and G9.
- `docs/forms/the-inspection.md` *The inspection* states the spawn and the reading as policy. `frame/design.md` `## Rule changes`.
- The cases that pin these sentences stand in `tests/behaviour/test_the_inspector_inspects.py`. `frame/design.md` G6 and `## Removes`.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| **The side-by-side start and the wait stay. On a gate that records no run, the orchestrator stops the inspector's spawn (`frame/design.md` H2), and an inspector that reaches its reading first writes nothing and hands back (H1)** | The audit made beside the failed run is discarded, so the spawn after the repair audits whole (G9): each failed gate costs up to one whole audit more than today. A stop can leave a process the inspector started; contract rule 17 has it record each PID, and what a stopped spawn left is named in the orchestrator's report. A session where gates fail often pays more: 7 of 20 runs in the session of G3 | chosen. `skills/core/SKILL.md` *The first value: efficient development through the AICD process* names time as what verification buys, and this order adds no minute to any tail, against 5.7 to 13.2 minutes on every tail for the second row. Its price is about 0.83 million cache-read tokens a work item (`frame/design.md` G12), under a tenth of one inspector run. The race between the stop and the verdict has no loser: step 5 writes to `inspection.md` only after its read (G7), so an inspector the stop did not reach in time has written nothing either. The premise that keeps the side-by-side start is checked in G5: the gate's run and the audit overlap by the shorter of the two |
| The gate runs first, and the orchestrator spawns the inspector only on the gate's exit 0. This replaces the side-by-side start that #1925 chose and #1983 kept | Each tail grows by the shorter of the gate's run and the audit (G5). A gate that hangs holds the orchestrator alone | rejected. It spends no inspection on a failed gate and removes the wait, 6.0 % of the inspector's cache-read tokens (G4), and it is the simpler text. It pays for that in minutes on every tail, the 99 of 109 whose gate records its run among them, and the first row pays in tokens on the tails whose gate fails. The framer first chose this row, and the orchestrator's reading of the frame, which set the two costs per work item as G12 does, reversed it |
| The stop alone, with step 5 unchanged | The inspector's wait ends when the gate does, which is when the orchestrator learns of the failure, so the inspector can write `withheld reason: no broad run at HEAD` before the stop arrives | rejected: H1 closes that at the cost of one rewritten bullet |
| The process the inspector waits on is kept alive after a failure until the orchestrator has stopped the spawn | A session that ends before the stop leaves the process alive and the inspector polling it, each call paying its whole context | rejected |
| The text stays: the inspector spawned beside a failed gate withholds, and the verdict block carries its audit to the next run | Each failed gate still writes a `withheld` verdict that restates the gate's exit code, which the issue's first *Done when* item rules out | rejected. It is the cheapest side-by-side order in tokens (G9), and the owner's decision on #2033 takes what the gate answers out of the inspector's verdicts |
| The inspector reads `gate.exit` to tell a failed gate | `gate.exit` stands in the orchestrator's scratch directory, outside the inspector's three directories of contract rule 23, and #1983 kept every such path out of the spawn's prompt | rejected: the PID's end and a record with no run block say the same, from what the inspector already reads |
| An inspector that meets no run block writes its rows with no verdict block, and is resumed after the repair | `inspection.md` gains a state, rows with no block, that `chain_check.py`, the re-run rule and a resumed session each have to read | rejected. H1 writes nothing, so the file has no new state |
| The inspector stops reading the gate's record, and the broad gate arm of `chain_check.py` alone holds that a run stands at HEAD | The row *No inspection without the broad run* of `skills/core/SKILL.md` names step 5 as a holder. No independent party would read an `on-base:` line or a line naming a file `failing in one run of two` against the diff | rejected |
| **The orchestrator decides on `gate.exit` and never on the words of the inspector's hand-back** | An orchestrator that reads only the hand-back misses a gate that failed while the spawn was stopped | chosen: the exit code is the fact a script wrote, and the report is an agent's text |
| **The first *Done when* item's run on the real path is the orchestrator's, in a session whose plugin directory is a clone of the branch, over one tail whose gate fails** | The run costs a session and an inspector's spawn up to the stop | chosen. It shows either A1 or A2, whichever the timing gives, and the cases hold the other |
| That run is given to a later act, the tail of #2043, as the orchestrator's reading proposed | #2043's gate fails only by chance, so the later act may never show the promise. `skills/implement/framing.md`, the paragraph opening **A phase is verified by its suites, and each promise by a run on the real path**, says the first run of a party under the release is no later act where a session on a clone of the branch can make it, and names the withholds of #1918 and #1970 on such a row | rejected. The run is narrowed to one failing tail in the row above, since the passing tail is the order as it stands |
| **The wait's cost and why it stays stand in *Operational impact* below** | The section grows by figures a deployer does not act on | chosen. `agentic pr-body` copies the section above the fold (`frame/design.md` G11), a round reads it, and the issue's second *Done when* item asks the body to hold it |
| The wording of each sentence that *Scope* items 1 and 2 change, the words of H1's report, and the names and files of the cases of item 3 | The orchestrator decides on `gate.exit`, the inspector reads its own step, and the cases pin what they find | left to the build: no other person, program or later phase reads the wording beyond what H1 to H3 and `## Rule changes` fix |
| How the orchestrator stops a spawn under its harness | The stop is the harness's act, and its form differs by harness | left to the build: no other person, program or later phase breaks on the form, since H1 gives the same result where no stop is taken |
| Each further place outside the policy root that states, cites or pins what follows a failed gate beside the inspector, beyond those `frame/design.md` G6 and *Scope* items 1 to 3 name | The search of G6 is a sample, so a place in other words can stand | left to the build: the proofer reads what the build changed in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Where the broad gate fails beside the inspector, the orchestrator stops the inspection and answers the failure, and no verdict is written for that run. *Scope* items 1 to 3 and the operation of `## Rule changes`; H1, H2 and H3 | `bin/test <files> -q`, the files being each test file whose cases read a path the phase changes, those of `tests/behaviour` and `tests/text` among them, and the `Fast checks` key's command. First *Done when* item, a failed gate reaches the orchestrator: the cases of A1, A2 and A4 read the files in the tree and hold the rule; the run on the real path starts a session and its parties, so the orchestrator takes it: a session whose plugin directory is a clone of the branch takes one work item's tail whose `Broad gate` command exits non-zero, and after the gate's exit the work item's `inspection.md` holds no verdict block for that run and the transcript shows the spawn stopped (A1) or handed back with no verdict (A2). The row of `gaps.md` says which of the two the run showed, and the cases alone hold the other. Second *Done when* item, the body states the wait's cost or why it stays: the build runs `bin/agentic pr-body <item> --records` on the working tree, and its output holds the text of *Operational impact* (A8) | |

## Overlap with the release

Read on 2026-12-20: #2042's branch, `feat/2042-preflight-refuses-record-faults`, held no commit of its own and its frame was not committed, so its issue is what was read. #2043 was open, and the spawn's prompt says its work has not begun.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2042 | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, where this item rewrites what follows a failed gate and #2042 may state what the preflight now refuses | #2041 | This item changes no script, so its rounds are likelier to end first, and the two change different paragraphs of the section |
| #2043 | `agents/inspector.md`: this item changes step 5 as *Scope* item 2 states, and #2043 rewrites the definition and removes what this item and #2042 leave dead | #2041 | #2043's issue orders it after both. It reads H1 to H3 as this item leaves them |

## Operational impact

**A failed broad gate no longer ends in a verdict.** The gate and the inspector still start together. Where the gate records no run, the orchestrator stops the inspector and answers the failure, an inspector that reaches its reading of the record first writes nothing, and the inspector is spawned again beside the gate's next run.

**What a failed gate cost, before and after.** Before, the inspector audited beside the failing run, wrote `withheld reason: no broad run at HEAD`, and ran again after the repair over what changed. Ten of the 109 work items read since `v0.60.0` hold such a verdict, and 7 of the 34 verdicts of the one session whose transcripts stand, Owlery's of 2026-12-19 (`frame/design.md` G3). After, no verdict is written, and the audit made beside the failed run is discarded: the spawn after the repair audits whole. On that session's average an audit is 9.0 million cache-read tokens, 271,513 cache-write tokens and 43,516 output tokens, so the change costs at most about 0.83 million cache-read tokens a work item at 10 failed gates in 109, and more where gates fail more often.

**The inspector's wait on the gate stays, and what it costs.** In that session's 20 inspector runs, 71 shell calls waited 187.9 minutes on the gate, and the turns that issued them took 10,861,973 of the inspector's 180,227,419 cache-read tokens (6.0 %), 47,702 of its 5,430,253 cache-write tokens and 22,975 of its 870,321 output tokens (G4). The wait stays because it is what lets the audit run while the gate does. A spawn after the gate's end would remove it and add the shorter of the gate's run and the audit to every tail: 5.7 to 13.2 minutes in the three Owlery tails #1983 timed, and 13.1 to 82.4 minutes in five tails of the session above, which ran several gates at once (G5). `skills/core/SKILL.md` *The first value: efficient development through the AICD process* names time as what verification buys, and the wait's tokens are the smaller cost.

**Failure direction.** No gate blocks more or allows more. The gate, the preflight and the pull request's check read what they read before, and no `cleared` is written without a run at the audited commit.

**Prompt budget.** The change puts no question in front of a person.

**Platforms.** The change is to text. How the orchestrator stops a spawn is its harness's, and no run on Windows was taken for this work.

**An orchestrator and an inspector of different releases.** An inspector of an earlier release still writes `no broad run at HEAD` beside a failed gate, and the orchestrator commits and answers that block as before.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
