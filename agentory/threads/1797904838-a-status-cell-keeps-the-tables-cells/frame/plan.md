# Implementation Plan: 1797904838-a-status-cell-keeps-the-tables-cells

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A command writes the Status cell (H1), and the builder types no pipe of the row | A builder that edits the cell by hand all the same still leaves a row of six cells, and the next write of the command or the preflight refuses it. | chosen: the fault is the hand edit (`frame/grounding.md` *Facts* F1), and the command takes it out. A refusal after the edit, or a hook that reads the table after each edit, still leaves a hand repair, and neither catches a commit written into another cell (F2). Both are weighed in `frame/grounding.md` *Alternatives dropped*. |
| The Status column stays in the *Phases* table | A cell that a party edits by hand in another way still reaches the preflight before anything refuses it. | chosen: the premise that keeps the column is that every reader reads the cell exactly, by the header's index of `Status`, through one reader (F5, F6), and that the fault lies in how the cell is written (F1). Both were checked in the tree. |
| The command reads the table through the reader of `agentic path`, the reader of the preflight's `phases` arm, and refuses whatever that reader refuses (A3) | A builder meets at its phase's close a refusal for a row another party broke, and repairs that row before its own cell is written. | chosen: a table the command writes into is one the preflight reads, and a row an earlier hand edit broke is refused at the next phase's close and not after the last one. |
| The command writes the working tree and makes no commit | A builder that forgets the commit leaves the cell uncommitted, and the preflight's `status` arm reads the committed tree. | chosen: the phase's records reach the branch in one commit (`skills/implement/SKILL.md` *3. The SDD file set*), and the cell is one of them. |
| A filled cell is written over, and the command's line names the value it replaced (A6) | A builder that names the wrong phase overwrites another phase's commit, and only the printed line shows it. | chosen: a builder may correct its own cell (`skills/implement/SKILL.md` *A statement HEAD contradicts is fixed where the builder writes it*), and a refusal would send that correction back to a hand edit. |
| One command writes both values the cell takes, a commit and `deferred #N` | The party that defers a phase types a command where it used to type a cell. | chosen: a cell either value fills is the same row's last cell, and one writer leaves no value of the cell to be spelt by hand. |
| This work item's own phase 1 cell is written through the tree's `bin/agentic`, as *Phases* phase 1 states | A command typed without `bin/` reaches the plugin's installed release, which holds `status-cell` only once a release carries this work. | chosen: the tree's command is the one this work builds, and the write of this item's own cell with it is the run on the real path of A1. |
| How many hexadecimal characters the command writes for a commit | | left to the build: every reader of the cell takes 7 to 40 characters (F6), so neither length breaks one. |
| The order in which the command checks and prints the causes of a refusal when several hold | | left to the build: no program reads their order, and each cause stands on its own stderr line. |
| Each further place outside the policy root that states how a Status cell is written, which the search of F9 did not print | | left to the build: the proofer and the inspector stand on the list the phase made, and read it in `trail/phases/phase-1.md` under `## What this phase found`. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A command writes a phase's Status cell from a commit or an issue and refuses a table its reader refuses, and the crafter's step and the task-list paragraph name it. *Scope* items 1 to 4 and the row of `## Rule changes`. Delivers H1. | `bin/test <each test file the phase adds or changes> -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` command of `agentory/config.json` at the phase's close. For the issue's first *Done when* item, three runs on the real path. First, after the phase's last commit of code and before the commit that closes it, the crafter writes this work item's own phase 1 cell with `bin/agentic status-cell agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells --phase 1 --commit HEAD` from the branch's tree, and `bin/agentic path agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells` then reads phase 1 with that commit and prints no sentence on the plan (A1). Second, in a clone in the crafter's scratch directory, with `frame/plan.md` of `agentory/threads/1797893129-the-parity-set-goes/` written as the PR #2098 commit titled `docs: #2076's phase 1 record` holds it, found with `gh pr view 2098 --json commits`, `bin/agentic status-cell` for phase 2 of that item exits 1, leaves the file as it stood and names phase 1's row (A3). Third, a case that reads `agents/crafter.md` and `skills/implement/SKILL.md` in the tree for the command at the places of *Scope* items 2 and 3 (A10). A8's case on Windows needs a platform the build's machine lacks, so the orchestrator takes it on the Windows legs of `.github/workflows/test.yml` on the pull request. | 6cf7486cb |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2097, who writes `changelog.md` where the last phases are deferred; its branch held its `routing.md` alone on 2026-12-22 (`frame/grounding.md` *Facts* F12) | `agents/crafter.md` *Order of work*: #2097's issue asks for each statement of the fragment's writer to agree, and step 6 states the last phase's writer, while this work changes step 8. `skills/implement/SKILL.md` *3. The SDD file set*: the deferral of the last rows that #2097's issue names fills their cells with `deferred #N`, and this work states there that the command writes that value | #2097 | #2097's issue asks for a sentence and the agreement of the others, so its change is text alone and likely the smaller diff, and likelier to clear first. This work then merges the base, and its search for each fact it changes reaches each sentence on writing a `deferred #N` cell that #2097 wrote, which this work makes name the command. |

## Operational impact

- A new subcommand, `agentic status-cell`. No migration, environment variable or dependency. A plan written before this change is read and written as it stands (`frame/design.md` A7).
- Failure direction: the command blocks more, at the phase's close. It refuses a table that the preflight's `phases` arm refuses through the same reader, so it blocks no table the preflight would pass. A wrong deny stops the builder until it repairs the row the refusal names, which costs less than the same refusal at the preflight after the last phase. The preflight still reads the table, so no allow is added.
- Prompt budget: none. The command puts no question to a person.
- Platforms not tested: the build's machine runs macOS. The Windows legs of `.github/workflows/test.yml` run the line-end case on the pull request, and its Ubuntu legs run the suite.
- What it reads: the `## Phases` table of `frame/plan.md` through the reader of `agentic path`, and the commit through git. It names no line as not read: a table that reader does not read whole is refused. Which commit closed the phase is the builder's judgment, and the command only checks that HEAD descends from it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against #2101 propose? 0 proposals. | The orchestrator read the frame at `c2ea988d4` against the issue's *Done when* 1: the command writes the Status cell, so the row keeps the table's cell count, and A3 refuses a broken table at the next phase's close rather than at the preflight; A10 holds the text that tells the crafter to fill the cell. The two instances of the 0.68.0 run, #2076's six-cell row among them, are A3's case, and the Owlery case of a commit in the `Verified by` cell is answered by the command writing only the Status cell. No fact of the checklist stood unstated. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
