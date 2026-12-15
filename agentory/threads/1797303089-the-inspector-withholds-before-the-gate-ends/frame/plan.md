# Implementation Plan: the inspector withholds before the gate ends (#1983)

## Technical context

The tree as read at `ead72190`.

- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: the paragraph that starts the gate and spawns the inspector side by side (`frame/design.md` G2, G7).
- `agents/inspector.md` *Order of work*, step 5: the reading of the gate's record (G2, G7).
- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call.**: the PID file, the exit-code file and the per-call wait the inspector takes (G3).
- `skills/verify/scripts/gate_file.py`: what a run that passes and a run that fails write to `trail/gate.md` (G4).
- `tests/behaviour/test_the_inspector_inspects.py`: the cases that pin the two texts (G7).
- `docs/forms/the-inspection.md` *The inspection* and `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator*: the policy sentences `## Rule changes` amends.

Structural assumptions, each a row of `frame/design.md` *Grounding*: a record alone cannot tell a running gate from a failed one (G4); an agent's shell can test a process it did not start (G5); the spawns that no gate runs beside name no PID (G6); the inspector's wait reads no file that #1982's contract rule 23 keeps from a shell command (G11).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| **The gate and the inspector still start together, and the inspector waits at step 5 for the gate's run to end, on the PID of the run, which the orchestrator reads from H1's PID file and names in the spawn (H2), before it reads `trail/gate.md` once** | A gate that hangs holds the inspector as long as it holds the orchestrator, until the orchestrator stops it; the PID is then gone, and the inspector reads the record and withholds. A gate that fails still spends the audit, as today | chosen. It answers Asked 2 and the issue's *Done when*. In four of the five side-by-side tails that hold times, the gate ended first, by 2.8 to 17.4 minutes (G1), and the wait keeps that overlap. In the fifth, #1969, the inspector would have waited under 6.3 minutes in place of a withheld verdict, a second spawn and 1.2 more minutes. The second signal and the bound that #1925 found missing now stand in `skills/verify/SKILL.md` (G3) |
| The orchestrator spawns the inspector only once the gate has passed, the order the four later items of milestone `release: 0.60.0` took | Each tail grows by the gate's whole run: 13.2, 5.9 and 5.7 minutes in the three owlery tails where the gate ran beside the inspector (G1). Of those three, the gate ended first in each, so the order would have saved no minute there | rejected. It removes the withheld verdict, and it spares the audit of a run that fails, whose repair the narrow re-run of `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* already reads. Weighed against keeping the side-by-side start, the premise that keeps it is checked in G1: the gate ended first in four of five |
| The text stays, and the orchestrator spawns the inspector again after each `withheld reason: no broad run at HEAD` given while the gate ran | The inspector still withholds while the run goes on, which the issue's *Done when* rules out, and each such tail pays a second spawn, 1.2 minutes on #1969 (G1) | rejected |
| The inspector waits until `trail/gate.md` holds a run block naming the audited commit, under a time limit | A failed run writes no run block (G4), so every failed gate holds the inspector until the limit, a number no reader stands behind. This is the ground on which #1925 rejected a wait (G3) | rejected |
| `agentic gate` writes its own mark of its end, through a new flag or a line in `trail/gate.md` for every end | A gate killed before its last act writes no mark, so the wait still needs the PID. A line for a failed run changes the record #1985 changes. The shell form of `skills/verify/SKILL.md` already gives both signals with no code | rejected |
| **Step 5 cites `skills/verify/SKILL.md`, the paragraph's opening, for the per-call bound and the next call, and states one departure: it waits on the PID alone, named as a number** | The inspector opens one more paragraph of a file it already cites. A later change to that paragraph's bound changes the inspector's wait with it | chosen: the bound has one home. The PID's absence marks the run's end, since H1's PID process lives until the exit code is written, so the exit-code file adds nothing the inspector needs, and reading it would be a shell read outside its three directories (`frame/design.md` G11) |
| The inspector opens H1's files with the `Read` tool between its shell waits, as contract rule 23 of #1982 allows | Each wait call is followed by a tool call that pays the inspector's context again, for a fact the PID's absence already gives | rejected |
| The orchestrator writes H1's files into the inspector's scratch directory | The orchestrator does not know the inspector's leaf, which rule 17 numbers `-2` and on where an earlier spawn's directory stands | rejected |
| The item that merges later widens contract rule 23's three directories to the work item's scratch root | A rule every agent is bound by grows for one read that a number in the prompt makes unneeded | rejected |
| Step 5 states the wait form in its own sentences | Two statements of one wait drift apart, and a later edit of one leaves the other standing (contract rule 19) | rejected |
| **H1's files carry fixed names, `gate.pid` and `gate.exit`, beside `gate.log` under `<scratchpad>/<work-item-id>/`** | A file left by an earlier run of the same work item reads as the new run's end, which H1 answers by removing `gate.exit` before the run (S6) | chosen: the orchestrator of a later session, the inspector and the tail's case find them by one spelling, and the work item's id keeps items of one session apart (S8) |
| Names that carry the audited commit, as `gate-<sha>.exit` | Each run leaves its pair behind, and a run taken again at the same commit after a stop still meets the earlier file | rejected |
| A new eval case under `evals/behaviour/inspector/` with a gate that outlasts the audit | An eval runs only when someone runs that suite, and each run costs a model's run. The run on the real path of phase 1 holds the promise before the pull request, and the step 5 case holds the sentence after it | rejected |
| The sentences of *Scope* items 1 and 2, and the command line that writes H1's files | The inspector reads only H2's prompt, and the tail's case pins them, so no other party breaks on how the sentences or the command are worded while H1 and H2 hold | left to the build: no other person, program or later phase reads the wording beyond what H1, H2 and the cases fix |
| Each further file outside the policy root that states, cites or pins a sentence *Scope* items 1 and 2 change, beyond those G7 names | The proofer reads the diff against *Scope* items 1 to 3 and stands on the build's account of the places it changed | left to the build: the proofer reads what the build took in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The orchestrator writes the gate's PID and exit code to two files and names the PID in the inspector's spawn, and the inspector waits for that process to end before it reads the gate's record, so it no longer withholds for a run still going. *Scope* items 1 to 4; H1 and H2 | `bin/test <files> -q`, where `<files>` are the test files of `tests/behaviour/` and `tests/text/` that read the texts *Scope* items 1, 2 and 4 change, those G7 names among them, which the build finds. The step 5 case is shown red with the wait's sentence deleted, and the tail's case with the sentence on the PID in the spawn deleted. `git grep --no-color --no-line-number -P 'wait\w* for nothing' -- . ':!agentory/threads'` prints no line (G8). The whole suite, `uv run --no-project tests/run_tests.py -q`, is the orchestrator's broad run (contract rule 2). The issue's *Done when* is a run on the real path that spawns an agent, so the orchestrator takes it: in a session whose plugin directory is a clone of this branch, in a fixture repository whose work item is ready for the inspector and whose `Broad gate` key runs a command that lasts longer than the inspector's audit and then passes, it starts the gate as H1 states and spawns the inspector as H2 states. It holds where the inspector's transcript shows a wait call before its read of `trail/gate.md`, the record's run block names the audited commit, and the verdict is not `withheld reason: no broad run at HEAD` | 35db3c21 |

## Overlap with the release

Each other work item was read from its issue with `gh issue view <N> --json title,body,comments` on 2026-12-15. No frame of theirs was committed then: each branch's tip was the base this work item was cut from.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1985, what the broad run's record states for a case that fails at the audited commit and at the base | Both change step 5 of `agents/inspector.md` and the paragraph of `skills/code-review/gate-to-pull-request.md` that starts the gate and spawns the inspector. Where #1985's `## Rule changes` names *The inspection* of `docs/forms/the-inspection.md` or *One act, one owner, and the owner is the orchestrator* of `docs/running/the-broad-gate.md`, both write one section | #1985 | The milestone's description orders #1985 first. This item's change in each place is a sentence and the cases that pin it, so its rounds read #1985's step 5 beside the wait once the release branch is merged into this branch. Where both write one section of `docs/`, the later merge keeps what each `to` adds (`skills/implement/SKILL.md` *Document layout*) |
| #1982, an agent's read of its own saved output outside the repository | Its contract rule 23 bounds an agent's shell reads to its worktree, its clone and its scratch directory (`frame/design.md` G11). This work adds a shell wait to the inspector's step 5, which rule 23 reads. The two change no file in common | #1982 | Either order holds, and the order moves nothing either reads: the inspector's wait names a PID and no path, and it opens no file of H1, so rule 23 holds over it in either merge order (`frame/design.md` *Scope* item 2, H2, G11) |

#1981, #1979, #1978, #1980, #1986 and #1987 were read the same way. Their issues name the crafter's hand-back and the gate's fast checks, the builder's boundary set, two cases of `tests/skills/test_mutation_check.py`, the measurement scripts under `docs/experiments/`, `skills/code-review/scripts/pr_merge.py`, and `lib/gaps.py`. None changes a file this work changes or reads the inspector's wait, so none meets this work.

## Operational impact

The work changes the text of a skill, an agent definition and two policy documents, and the cases that pin them. It adds no dependency, no environment variable and no migration, and it does not carry the release's version move.

- **Failure direction.** The inspector waits more and clears nothing more: `cleared` still needs a run block at the audited commit. A wrong wait costs the inspector's idle minutes up to the gate's end. A gate that hangs holds the inspector until the orchestrator stops it.
- **Prompt budget.** None. The inspector reads no file outside its worktree, its clone and its scratch directory: its wait names the gate's PID as a number (`frame/design.md` G11).
- **Platforms not tested.** The wait is the POSIX shell form of `skills/verify/SKILL.md`, `kill -0` and `[ -f <file> ]`. A session whose shell is PowerShell on Windows was not tested.
- **What a gate reads.** No gate or check changes. `chain_check.py` reads `trail/gate.md` and `inspection.md` as before.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1983 propose? 1 proposal; 0 agree, 1 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15; the framer folded its answer before the frame's first commit, so frame and fold ride in one commit with this row. The proposal: state how the inspector's reads of H1's files stand under #1982's contract rule 23 (read at `cc7acde2` on #1982's branch) in either merge order. The framer changed the wait so the inspector opens neither file: the orchestrator hands it the gate's PID in the spawn, and step 5 waits on that PID alone (H2, design G11), with three new rejected rows in *Alternatives considered*. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-15 | Is the route raised against `## Removes`? Raised to the default of three. | The row opening "The assertions `\"wait for nothing\" in step`" narrows the existing case `tests/behaviour/test_the_inspector_inspects.py#test_step_5_reads_the_gate_record_and_runs_nothing`. | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** |
