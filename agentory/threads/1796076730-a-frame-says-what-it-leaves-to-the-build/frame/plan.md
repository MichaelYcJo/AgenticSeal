# Implementation Plan: a frame says what it leaves to the build, what each phase hands over, and what the plan stands on (#1712)

## Technical context

The tree as read at `109a2dfa7`.

The work builds on these files. What the plan needs to be true of them is design *Grounding* F5, F6, F8 and F9, and this section restates none of it.

- `agents/framer.md`: every framer spawn preloads it, so each sentence added is paid at every spawn. Its headings *Job*, *Order of work*, *Never* and *Rules* stay, and so does the guide's lead (design F10, *Data & interfaces* H4).
- `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`: a framer fills their placeholders, and their headings stay (design F10).
- `skills/implement/SKILL.md` *1. Read the documents that outrank the code first*: the crafter, the orchestrator that builds and the framer each read it (design F9).
- `agents/crafter.md` *Order of work*: step 10 is the one list of what a hand-back names.
- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* and *The frame is read against the issue at the spawn*, and `skills/implement/fold-and-reframe.md`: the orchestrator's and the framer's halves of a fold.
- `evals/scripts/rule_cases.py` and `evals/behaviour/framer/`: the generator and the cases it writes (design F8).

## Alternatives considered

A verdict opens with one of the three words of design *Data & interfaces* H3.

| Approach | Failure scenario | Verdict |
|---|---|---|
| The decisions the build does not take again are the `chosen` rows of this table, and the choices left to it are rows of the same table under a third verdict | a builder looks for what is left to it under a heading that names alternatives | chosen: the table already holds each decision with its grounds and the alternatives dropped, so the decision is stated once, and the builder's rule names the table (design *Scope* items 2 and 11) |
| `frame/design.md` or `frame/plan.md` takes two new sections, one for the fixed decisions and one for the choices left | each decision stands twice, in its `chosen` row and in the new list, and a fold that changes one leaves the other | rejected: the issue asks that no section be added beside text on the same subject, and the work item of #1702 kept the templates' headings (design F10) |
| *Alternatives considered* keeps its heading | a reader of #1703's word "fixed decisions" finds no heading by that name | chosen. The premise that keeps it, checked: the orchestrator's exchange, the framer's fold and the cases that hold them cite the heading, and the guide's table maps the issue's two lists to the verdict words once (design *Scope* item 2) |
| The table is renamed for what it now holds | each text that sends a rejected proposal or a rejected decision to the table cites a heading that frames already committed do not have | rejected |
| A handover is a numbered row of *Data & interfaces*, and a phase cites it | the heading still reads as the code's interfaces to a framer | chosen: the section already holds each format that crosses a boundary, a handover widens that by the later phase as a reader, and the heading was weighed and kept (design F7) |
| The Phases table takes a `Stands on` column | each holder of the header as a new plan's form changes with it (design F5) | chosen: an empty cell of a later phase is seen by the framer that fills the template, by the orchestrator's read and by the builder, where a clause inside *Delivers* is not, and no script reads the table's columns (design F6) |
| A phase names what it stands on inside its *Delivers* cell, and the header stays | one cell holds what the phase builds and what it builds on, and a phase that names neither reads as a phase that stands on nothing | rejected |
| Each handover's row names the phases that deliver and read it, and the Phases table stays | the design states the plan's phases, so a fold that moves a phase changes both files | rejected |
| The builder's half stands in `skills/implement/SKILL.md`, at the lead "The frame is judged before it is built to", and `agents/crafter.md` step 10 names what the hand-back carries | a crafter reads the rule in one file and its hand-back's list in another | chosen: the orchestrator that builds is bound by that file and opens no crafter's definition, and the framer reads that section at step 3, so one paragraph reaches each party (design F9, G1) |
| The builder's half stands in `agents/crafter.md` whole | the orchestrator that builds a framer's frame fills a gap unnamed | rejected |
| The builder's half stands in `agents/framer.md`, beside the guide | no builder opens that file | rejected |
| A builder fills a gap and names it, and the framer's fold decides it before the next crafter spawns | a framer's answer that differs from what was built costs a phase that rebuilds the choice | chosen: the issue's fault is a gap filled unreported, #1703's body speaks of a silence "the build had to fill" (design F2), and the fold names the phase that rebuilds (design S8) |
| Where a framer's answer to a gap differs from what was built, the fold names the phase that rebuilds the choice in `frame/plan.md` *Phases*: in the *Delivers* cell of a phase not yet built, or in a row it adds | a fold after the last phase adds a row for one choice | chosen: the orchestrator reads the Phases table for which phase to spawn and the crafter it spawns reads its row there, so a rebuild named anywhere else is one neither meets (`skills/implement/SKILL.md` *3. The SDD file set*, the paragraph opening "`plan.md`'s Phases table is the task list"). Phase 1 filled this as a gap of the frame and built it so (`trail/phases/phase-1.md`), and the answer matches what it built, so no phase rebuilds |
| The fold names the rebuilding phase in the sentence that states the answer, in the `chosen` row or the handover | the orchestrator and the next crafter find the rebuild only by reading the whole frame again, and the Phases table shows no phase owing it | rejected |
| A builder stops the phase at a gap and hands back | each gap costs a framer's fold and a second crafter spawn for the same phase before any code of it is read | rejected |
| The orchestrator folds a gap in a commit of its own, writing what the builder took into the frame | the frame becomes an account of what was built, and the party that judges what the work should be never reads the choice | rejected, by design G3 |
| The shape is held by the forms, by the eval graders and by the orchestrator's read before the first build spawn | a frame that fills the forms with empty words passes all three | chosen: the template's column and verdict words make a missing part visible to each reader, the graders read the frame a framer wrote for a product-code ticket, and the read costs one exchange where a gap costs least (design *Scope* items 4, 9 and 13) |
| An arm of `chain_check.py` refuses a `Planning \| framer` work item whose plan has an empty `Stands on` cell or no `left to the build` row | it refuses each frame in flight when a repository takes the release, it holds presence and not meaning, and it has caught nothing on the day it is added | rejected, by design G2. A count of the gaps that rounds find under #1703 is the record that would reopen it |
| A hook on the framer's write of `frame/plan.md` | it fires on a skeleton written before the reading settles the table | rejected, by design G2 |
| A structural assumption is a *Grounding* row naming the file and what holds there, and the places where a coordinate names a unit stay | a reader of the row searches the file for the part it speaks of | chosen: a unit's name written before the build is the sentence #1702 measured going wrong, and the row is a claim about the commit the framer read (design *Scope* item 5) |
| An assumption's row names the unit, as a further place where a coordinate names one | a phase that renames the unit leaves a row that a builder judges false | rejected |
| A handover or a `chosen` row the build cannot keep is folded by the framer | a departure the orchestrator could have folded alone waits for a framer | chosen: a later phase or another reader stands on the sentence, so removing or narrowing it leaves that reader a gap (design S9) |
| The orchestrator folds every statement the build changed, a handover among them | the phase that stands on the handover finds it gone or narrowed, and guesses | rejected |
| Two phases: what a frame says, then how the build and the orchestrator read it | phase 2's texts name spellings phase 1 wrote, and a second crafter is spawned | chosen: the spellings are design *Data & interfaces* H1 to H4, and each phase leaves the tree with no sentence against another |
| One phase | one crafter rewrites the framer's definition, both templates, the builder's rule, the crafter's definition and the orchestrator's sections in one range, and a round reads them as one | rejected |
| The plans built as fixtures keep the four-column header | a reader of a scaffold takes the earlier form for the current one | chosen: nothing refuses the earlier form (design F6), and a scaffold changed is a suite changed for an agent this work does not touch (design F8) |
| The run on the real path frames #1705 in a scratch clone | the issue is closed or reframed by the time the run is taken | chosen: it changes a script of the plugin (design F11). Where it is no longer open, the orchestrator takes another open issue whose change is to a script and names it in the row of `gaps.md` |
| The frames the eval cases write stand as that run | each case is a fixture of one phase and one function, so no handover between phases is ever owed | rejected as the run for S3 and S5, kept as the suite's own run (S12) |
| The wording of each rewritten paragraph and placeholder, beyond the spellings of design *Data & interfaces* | no other program reads the words, and each case holds the citation or the spelling and not the sentence | left to the build |
| Whether the builder's rule is one paragraph under its lead or two, the second under a bold lead of its own | each citation in the tree names the first lead, which stays (H4) | left to the build |
| The columns of the handover table in the design template beside its number, and the wording of the line that says no choice is left | readers are agents, and the eval grader's pattern is the build's to write against the line it writes | left to the build |
| Which test modules hold the new cases, and the grader's name | the suite's commands in *Phases* run the tests' directories whole | left to the build |

## Phases

Each phase's *Delivers* cell also names what it stands on, since this plan is written in the four-column form that the tree holds at `109a2dfa7`.

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 10, and the handovers H1 to H4. It stands on nothing | Each case of *Scope* item 10 red with the sentence or the spelling it holds removed, and green with it. `bin/test tests/<file> -q` on each test module the phase changes, and `bin/test tests/text tests/behaviour tests/evals -q`. `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changes. The phase promises no absence over the tree, so it has no search and no keep file. Runs on the real path: the issue's first *Done when* item says what `agents/framer.md` and the templates state, and the cases above run it, reading those files in the tree. The second and fourth items say what a framer then does, so their run spawns an agent and is the orchestrator's: a framer spawned from `agents/framer.md` and the templates at the branch's head frames #1705 in a scratch clone, nothing leaves the clone, and the orchestrator reads the frame against design S1 to S5. The eval harness is a suite this phase's change falls in, and its run spawns agents, so it is the orchestrator's too (design S12): `python3 evals/scripts/noninferiority.py run --agent framer --rev <the merge base with the release branch> --out agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/evals/baseline-framer.json`, the same command with `--rev HEAD` and `--out` naming `framer-new.json` beside it, then `python3 evals/scripts/noninferiority.py compare --agent framer --phase 1 --old <the first file> --new <the second> --out` naming `framer-phase-1.md` beside them. The baseline fails the header grader, which reads a header the merge base's definition does not write | `8559bad88` |
| 2 | design *Scope* items 11 to 14. It stands on H1 to H4 | Each case of *Scope* item 14 red with the sentence it holds removed, and green with it. `bin/test tests/<file> -q` on each test module the phase changes, and `bin/test tests/text tests/behaviour -q`. `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changes. The phase promises no absence over the tree. Runs on the real path: the issue's third *Done when* item says what `agents/crafter.md` states, and the cases above run it, reading that file and `skills/implement/SKILL.md` in the tree. The fifth item is a reader's judgment that no command takes: before the phase closes, the builder reads each file this work changed whole against design *Scope* items 1 to 5 and 11, names in its phase record each pair of sentences it rewrote for it, and labels the item `read`; the round reads the same files (design S13) | `0ef5f4b5a` |

The tests' directories fall in the suite `bin/test` runs. The framer cases fall in the eval harness's suite, whose commands row 1 gives.

## Overlap with the release

The spawn names #1702, #1681, #1672, #1682 and the pull request that carries the version move, and the issue orders this work after #1702. Each of the first four is merged in the commit this branch is cut from, `c5f5454fb` (executed, `git show --stat` on each merge and `git merge-base` on 2026-12-01). The pull request that carries the version move merged into the release branch at `2afb1ea03` (executed, `gh pr view 1713 --json state,mergeCommit,mergedAt`), and it changed `.claude-plugin/plugin.json` alone, which this work leaves. So no item of the release named to this work is open, none meets it, and no merge order is left to state.

## Operational impact

No migration, no environment variable and no dependency. A frame committed before the release that carries this work stays readable by every script (design S10). This pull request carries no version move: the release's version move is merged already (*Overlap with the release*).

The framer's eval suite changes (design *Scope* item 9), so a side recorded under the earlier suite compares with no side recorded after it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-01 | The issue's *Done when* says a gap of the frame is reported "which the orchestrator folds". The frame reads it as the orchestrator sending the gap to the framer as a decision, and the framer writing the fold (design *Scope* items 8 and 13), and the orchestrator takes that reading without a change to the frame | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives the framer the fold of each decision the orchestrator sends it, and #1703's body sends a silence the build had to fill "to the framer through a fold, not to the crafter" | the issue body of #1712, design G3 and F2 |
| 2026-12-01 | Phase 1's crafter filled a gap of the frame (where a fold names the phase that rebuilds a choice) and named it in its hand-back. The orchestrator sent it to the framer as a decision before phase 2, and the framer answered with a `chosen` row equal to what phase 1 built, so no phase rebuilds | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* sends a decision to the framer before the next crafter spawns, and design *Scope* item 13, which this work writes, names a gap among those decisions | the hand-back of phase 1, `trail/phases/phase-1.md` |
