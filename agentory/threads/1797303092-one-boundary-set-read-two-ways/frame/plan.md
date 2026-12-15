# Implementation Plan: two crafters read one phase's boundary set two ways (#1979)

## Technical context

The tree as read at `ead72190`.

- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*: the *Phase boundary* row and the paragraph under the table that opens **The plan's last phase and a fix pass run the files they changed**. The work assumes that the row is the one home of the set and that both crafters read it as it stands (`frame/design.md` G1, G2).
- The cases in `tests/text/test_broad_gate_rule.py` that pin the section's phrases (`frame/design.md` G10).
- `agents/crafter.md` step 7 and `skills/implement/SKILL.md`, the paragraph opening **Find the runner, and type the narrow form.** Both cite the row and stay as they stand (`frame/design.md` G10).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| State in *Scope: cheap and often, broad and once* that, for the plan's last phase, the plan row's cases are the cases and files it names by name. A class it names gives the set only the members the row would keep there anyway (`frame/design.md` *Scope* item 1). | A framer who wants a file of the class run at the last phase has to name the file by name. A frame that names only the class gets the class run once, in the broad run. | chosen: the section is the set's one home (G1), and this is the reading the texts mean (G6). On the frame of G3 it gives A2's set, and the broad run runs the rest after the last phase as the paragraph under the table states. The premise that keeps the last phase's narrowing, that the broad run runs each file the narrowing leaves wherever the `Broad gate` key's command runs its suite, was checked: Owlery's gate runs both suites the class falls in (G7), and this repository's `Broad gate` runs the whole suite (G11). |
| Write S6's reading into the section: a class the plan row names stays in the last phase's set. | On the frame of G3 every run takes the 151 files at the phase, and the broad run takes them again. That repeats the extra cost of G8 on every frame that names the class (G9), and it undoes #1926's decision (G6). | rejected |
| Replace the structure: drop the last phase's narrowing, so every phase runs the wide set. | The same double run as the row above, on every plan's last phase, whether or not its frame names the class. | rejected: the premise that keeps the narrowing holds (the `chosen` row). |
| Replace the structure: the plan row names no case of the set, so the set is the section's alone. | A frame loses the runs it names of files that read no changed path. On the frame of G3, `word-tries.test.ts` and `chain-routing.test.ts` are such files, and A2 ran them only because the frame named them (G4). | rejected |
| Change the framer's texts only, so that a *Verified by* cell names no class. | The frame of the *Done when* run already names the class (G3), and `skills/implement/framing.md` already leaves the files to the build (G9). A builder given that frame would still have two readings. | rejected |
| State the reading in `agents/crafter.md` step 7. | The set would be stated in a second place beside the section. A session that builds a phase itself reads the section through `skills/implement/SKILL.md` and never reads `agents/crafter.md`, so the two places could drift apart. | rejected |
| A script that derives the set from the plan row. | Whether a cell names a file or a class is a question of meaning, which `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps away from scripts. The listing command that names the class is the user's repository's own, as Owlery's is, and the plugin has none. | rejected |
| Whether *Scope* item 1 stands in the row's clause for the last phase or in the paragraph under the table that opens **The plan's last phase and a fix pass run the files they changed**. | | left to the build: no reader breaks either way. `agents/crafter.md` step 7 sends a builder to the whole section, which step 5 has it open, and the case of *Scope* item 2 reads the section. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A builder of a plan's last phase gets one test set when the frame names the files that read the changed paths as a class: it runs what the frame names by name and the files it changed, and leaves the class to the broad run. *Scope* items 1 and 2; no handover. | `uv run --no-project tests/run_tests.py -q` over the test files the phase changed; `uvx ruff check` and `uvx ruff format --check` over the Python files the phase changed. For the issue's first *Done when* item, the builder's texts giving one reading: the case of *Scope* item 2, which reads `skills/verify/SKILL.md` in the tree. For the second item, a run of the same frame taking that reading: one measured crafter run on the frame of owlery#1044's first part, the Owlery work item and frame commit of `frame/design.md` G3. The run builds phase 1 through the harness of `docs/experiments/2026-12-10-iadd-against-vanilla/`, with `run.sh` and `prompt-crA2.txt`, and the plugin directory is a clone of this branch at the phase's commit. It writes into a scratch directory that no earlier run wrote (#1980). It spawns an agent, so the orchestrator takes it after the build, as the owner answered in the batch (`routing.md`). The orchestrator then records on #1979 which set the crafter ran and from which text, read from its transcript and phase record against row 1 of `frame/design.md` *User scenarios & acceptance*. | 5cd9dd34 |

## Overlap with the release

The other items' branches held no committed frame when `git worktree list` was read on 2026-12-15, so each row below rests on the item's issue.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1981 | `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*. The issue asks which of the gate's fast checks a crafter's hand-back runs over the tree, and that section's table states what the hand-back runs in its *Handoff to review* row. `tests/text/test_broad_gate_rule.py` pins that section too. | #1979 | This work's diff is one sentence and its pin, so it is likelier to be cleared first. #1981 then merges the release branch, and its rounds read both changes to the section together. |
| #1985 | `tests/text/test_broad_gate_rule.py`, which pins the one broad run across the documents. The issue asks what the broad run's record states for a case that fails at the base too, so its build is likely to change that file's cases. | #1979 | This work's diff is the smaller of the two. The later item merges the release branch, and its rounds read the pins of both items together. |
| #1983 | `tests/text/test_broad_gate_rule.py`, whose first case pins where the broad gate's timing is stated. The issue asks whether the inspector waits for the gate's record or starts after the gate, so its build is likely to change that timing and its pin. | #1979 | The same grounds as #1985. |

The items #1978, #1980, #1982, #1986 and #1987 were read and do not meet this work's files. #1980 changes the harness that phase 1's measured run starts, and that run's cell asks for the isolation #1980's issue asks for, whichever item merges first.

## Operational impact

There is no migration, environment variable, new dependency or compatibility break. A builder of a plan's last phase whose frame names the files that read the changed paths as a class no longer runs that class at the phase. The broad run runs it, as it already did. The work adds no gate, check, hook or question to a person.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1979 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15, committed with this row. Asked 1 is answered in design G4 and G5 from both transcripts, Asked 2 in G6; the first *Done when* item is *Scope* item 2's case reading `skills/verify/SKILL.md`, and the second is phase 1's measured crafter run on owlery#1044's first-part frame, which `routing.md` gives to the orchestrator after the build by the owner's answer. `## Removes` holds the no-change block, so the route's one review stands. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
