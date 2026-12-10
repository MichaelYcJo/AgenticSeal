# Implementation Plan: a crafter given a frame costs 2.3 times a vanilla session given the same frame (#1926)

## Technical context

The tree as read at `e01f5d52e`.

- `agents/crafter.md` *Order of work*, the steps the reading of `frame/design.md` *The reading of Asked 1* sorts the calls by.
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* and *3. The SDD file set*, and `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, which takes what leaves the first (design G3, G7).
- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, and `skills/agent-contract/SKILL.md` rules 15 and 22.
- `skills/implement/scripts/range_read.py` and its cases (design G3), and `skills/implement/scripts/agentic.py`, the table of commands a new one is added to (design G5).
- `skills/verify/scripts/mutation_check.py`, whose reading of a `--tests` line H1 follows (design G5).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A phase's builder makes no closing read of its range, and a fix pass keeps its read | A statement of the phase's diff or records that HEAD contradicts reaches the round. The round reads the diff and each record whole in its own context, and since 0.56.0 writes a difference that stands in the records alone as a nit | chosen: the reads of R1, R2, E3 and E5 cost 6% to 12% of a run each, those of R1, E3 and E5 passed the context's ceiling, and together they caught one comment, two sentences of `changelog.md` and one of `gaps.md` (design *The reading of Asked 1*). The premise that keeps the fix pass's read is the catch record of design G3, which is of fix passes, checked there |
| Keep the closing read for a phase as it stands | Every phase pays the read, and a crafter whose context is compacted in the middle of it writes its records and hand-back from a summary of its own build | rejected |
| Keep the read for a phase and print it as a fix pass's, without the four frame records | In R1 the hunks were 109,750 of the file's 159,062 bytes, so the read still passes the ceiling at a context of 311k | rejected |
| Remove the read for a fix pass too | A fix's other statements stand in the fixing party's own diff, where 35 of 37 `regression:` findings were found (design G3), and no fix pass was measured here | rejected |
| `agentic range` prints one form and takes no `--fix-pass` | A text that still types the flag gets exit 2. The plugin ships its texts and its script together, and design G7 lists each text that types it | chosen: a form no party runs is a path no run exercises, and a flag that selects the only form says nothing |
| Keep both forms of `agentic range` | The six-record form stays with its cases and no caller | rejected |
| A command, `agentic red`, restores paths to a commit in the worktree and runs the cases, refusing any path with an uncommitted change | A run that is killed leaves the paths as the commit held them. HEAD holds every byte the run replaced, since it refused uncommitted paths, and the next start prints the command that restores them (design A5) | chosen: the question is an exit code, the hand sequence of contract rule 22 failed in R1 on an unsplit variable and ran the case at HEAD, and the case-first run showed a missing module. A new subject, so it stands in a module of its own (design *Scope* item 1) |
| Keep the case-first sequence and the run by hand | The red is whatever the first run printed, a missing import among it, and the inspector re-runs a prose claim | rejected |
| Add the revert to `agentic mutate` as a kind of mutant | `agentic mutate` answers one file and one literal replacement under a copy and a lock. A fix spans several paths, so the command would hold two models under one name | rejected |
| Run the revert in a clone under the scratch directory | The clone holds no installed dependency, and contract rule 22's copy of them is the judgment the command would have to make for every runner | rejected |
| The plan's last phase runs its own test files, and the test files that read a changed path wait for the broad run | A file outside the narrowed set that the phase broke fails at the broad run, after the rounds, and its fix owes a round by `skills/core/SKILL.md`'s invariant *No fix that no round reads* and a second broad run, which #1938 measured at 8 and 7 minutes on owlery#1130 | chosen: the wide set cost 5% to 20% of a run and 5 to 11 minutes in each run, and the four runs of it that ended showed no failure the change made (design G12), so each work item saves those minutes and a work item that fails so at the broad run pays about 15. The broad run reads the same files once the rounds end. A phase a later phase builds on keeps the wide set, because its next builder starts on that tree before any broad run. The re-measurement runs the files left out and reopens this row where one fails by the change (design *What reading reopens the design*) |
| Keep the wide set at every phase boundary | Each item runs most of its suite twice, once in the builder's context | rejected |
| Leave the wide set to the broad run at every phase | A later phase builds on a tree nobody ran, and a break of phase 1 is found after the last phase | rejected |
| A suite is run to its exit code in one call, or waited on by one command | A suite longer than the harness's longest foreground call cannot be one call, so the text names the one wait for that case | chosen: 20 of R1's calls polled runs, each paying the whole context again |
| The phase record holds what a reader in another context acts on, and a command's line for a `seen red` or a mutation claim | A fact a later reader wanted and no reader was named for is not written. The diff, the commit messages and the commands' lines hold what the build did | chosen: the records cost 6% to 8% of a run, and #1922 found the inspector withholding on a record's sentence about a run |
| Write a phase record only where the build departs from the plan | `skills/code-review/scripts/run_path.py` and the inspector read a phase with no record as a step that left none, so the rule would need their change in the same work, which is #1925's and #1938's | rejected |
| Commit a phase's records in the commit of the work they record | The phase record holds the result of the boundary set, which runs on the last commit of code, and the Status cell names that commit, so the builder would hold the code uncommitted through the set or name a commit the record is not in. It would save one call of 0.03M to 0.04M a phase (design G10) | rejected |
| The crafter reads the frame without *Grounding*, *Technical context* and the rejected rows | The *Scope*, the handovers and the phases cite rows of *Grounding* by number, so the crafter opens the section again row by row or builds without the row. It would save 2.4% to 3.9% of a run's weight, and no call and no minute (design G11) | rejected: left on #1938, where the framer's citations and the three readers change together |
| The crafter reads a *Judgments of the run* row as a correction of the frame sentence it names, as #1926's comment of 2026-12-10T14:48Z offers this run | The proofer and the inspector still read the frame's old sentence, so the round reads the crafter's build as a departure, which is the defect owlery#1133 showed between two readers | rejected: left on #1939 |
| Reopen the design where the changed crafter's weight is above A1's | A1 ran under an older plugin on another machine, and a crafter at 4.5M would be worse than each run this machine measured and reopen nothing | rejected: the readings stand against E3 and E5, in weight and in minutes (design *What reading reopens the design*) |
| Name in `agents/crafter.md` the two sections of `skills/verify/SKILL.md` a build opens | A build needs another section of that file and does not open it. The steps that send the crafter to the file name these two and no other | chosen: the file is 21.6 kB and R1 printed it whole |
| Split `skills/implement/SKILL.md` into a file for the builder | Each text and case that cites a moved section by its heading is re-pointed, for a file whose parts a build mostly acts on | rejected |
| Keep `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* under its heading | The heading says test-first over a rule that no longer orders the two | chosen: texts and cases across the tree cite the section by that heading, and the rule it still states is that each rule names its test |
| Keep mutation as it stands | A unit costs a call and up to four minutes | chosen: it costs 2% to 6% and has a catch record in R1 and in #1922's blind reviews |
| Drop mutation where the diff adds a pure module | Nothing shows that a case of the new module can fail, since `agentic red` refuses where nothing stood before | rejected |
| The units inside `skills/verify/scripts/revert_check.py`, and whether it shares code with `skills/verify/scripts/mutation_check.py` | none | left to the build: H1 states every result a caller sees, and no other program imports the module |
| Each further place outside the policy root that states a rule this work changes and that design G7's search did not print | A sentence that still tells a phase's builder to read its range | left to the build: the reader is the round that follows the phase, which reads what the build took in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A command shows a new case red against the code before a change, and the builder's rule names it in place of the case-first sequence. Design *Scope* item 1; H1. | `bin/test tests/<file> -q` on each module the phase touched, and `bin/test tests/text tests/behaviour -q`. On the real path: `bin/agentic red` run by the builder in a clone of this repository under its scratch directory, over a commit of this repository's history that changed a source path and added a case for it, read for `agentic red: red` and exit 0. The builder picks the commit and names it in the phase record. | |
| 2 | nothing | A phase closes without the builder's read of its range, and the read stays a fix pass's. Design *Scope* item 2; H2, H4. | `bin/test tests/skills/test_range_read.py tests/skills/test_agentic.py -q`, `bin/test tests/<file> -q` on each other module the phase touched, and `bin/test tests/text tests/behaviour -q`. On the real path: `bin/agentic range <this work item's directory> --from <the commit before the phase> --out <a file under the scratch directory>` run by the builder, read for the two records whole and the four named. | |
| 3 | H1 | The last phase of a plan runs its own test files and waits on a suite in one call, a phase record holds what another context acts on, and the crafter opens two sections of the verify skill. Design *Scope* items 3, 4 and 5; H3. `changelog.md`. | `bin/test tests/<file> -q` on each module the phase touched, and `bin/test tests/text tests/behaviour -q`. The second *Done when* item of #1926, that the crafter's texts change, is held by the cases of design rows A7 and A9 to A12, each reading its file in the tree. The first item, the reading posted on #1926, is the orchestrator's act, since no agent posts. The third item is design row A13, the run of `frame/design.md` *The run of the re-measurement*: it spawns an agent, so the orchestrator takes it once the review rounds end and before the preflight. | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1925, which held no branch and no frame on 2026-12-10 (`git branch -a` lists none for it) | `agents/inspector.md` *Order of work* step 3 and its rule opening **A `seen red` is re-run against the code before the change** read the claims this work reshapes: H1 gives the command a script can re-run, and H3 the two lines a phase record holds for it. This work edits neither place. `docs/running/what-a-script-gates.md` *The checks* takes this work's two operations, and #1925 adds to the same table where it moves a reading to a script. The invariants of `skills/core/SKILL.md` are left as they stand; whether the inspector's sample of `seen red` claims becomes a script's run is #1925's decision and stands on H1 and H3 | #1926 | The owner ordered it so in the batch of 2026-12-10, and #1925 reads the forms this work writes |

## Operational impact

- **A new command.** `agentic red` (design H1). It adds no dependency.
- **A compatibility break.** `agentic range` no longer takes `--fix-pass` (design H2). The plugin's own texts are the callers, and they change in the same phase.
- **What `CONTRIBUTING.md` *What a change to a gate must carry* asks.** The failure direction of `agentic red` is in design H1. It puts no question to a person. It reads git and writes files of the worktree; the build's machine is macOS, and Linux and Windows are the pull request's CI legs. What it removes is design `## Removes`.
- **The version.** This work moves none; it moves at the release, as `docs/releasing/branch-and-release.md` states.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-11 | What did the reading of the frame against the issue propose? 6 proposals: 2 agree, 4 agree with a change, 0 reject | The reading read the frame at `f7ef8ccfb`; the framer that framed could not be resumed, so a fresh framer answered in its place and folded the answers at `82e9b275c` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
