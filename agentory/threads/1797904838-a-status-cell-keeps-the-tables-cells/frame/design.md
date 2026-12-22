# Design: a crafter's Status cell keeps the Phases table's cell count (#2101)

The tree as read at `884ccd5a0`.

## Scope

In:

1. A command, `agentic status-cell`, writes the Status cell of one phase's row of `frame/plan.md` *Phases*, as H1 states, with the results of the rows A1 to A9 of *User scenarios & acceptance*. It lives in a module of its own, `skills/implement/scripts/status_cell.py`, and `skills/implement/scripts/agentic.py`'s table of subcommands wires it in, as it wires `agentic open-row`.
2. `agents/crafter.md` *Order of work* step 8 has the crafter write its phase's Status cell with the command, before the commit that closes the phase. The crafter's *Job* lets it repair the row a refusal of the command names, as item 3 states; its other statements of the cell, in steps 6 and 8, keep their content.
3. `skills/implement/SKILL.md` *3. The SDD file set*, the paragraph opening **`plan.md`'s Phases table is the task list**, states that every party that writes a Status cell, the builder with the commit and the party that defers a phase with `deferred #N`, writes it with the command, and that where the command refuses the table, the party repairs the row the refusal names and runs the command again.
4. `docs/running/what-a-script-gates.md` *The checks* gains the command's row, as the row of `## Rule changes` states.

Out:

- The records arm's `phases` refusal at the preflight (`skills/verify/scripts/gate_records.py`) stays as it stands. It reads every row, so it still refuses a pipe that a hand edit of another cell adds. The framer writes those cells, the orchestrator rewrites them in place, and the crafter repairs the row a refusal of the command names, so no command can write their prose. The command reads the whole table before each write (A3), so such a row is refused at the next phase's close as well.
- A hook on edits of `frame/plan.md`, a check run by the crafter after a hand edit, a lenient reading of a six-cell row and a Status column moved out of the table are each weighed and dropped in `frame/grounding.md` *Alternatives dropped*.
- Who writes `changelog.md`, and who defers the last rows of *Phases*, is #2097's work. This work gives the party that writes a `deferred #N` cell its command and nothing more (`frame/plan.md` *Overlap with the release*).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 A phase closes | Given a plan whose *Phases* table the reader of `agentic path` reads, and phase `<N>`'s Status cell empty, when `agentic status-cell <item> --phase <N> --commit HEAD` runs, then it exits 0, the cell holds HEAD's commit, the row holds as many cells as the header, every other line of the file is byte for byte as it stood, and `agentic path` on the item reads phase `<N>` with that commit. | a case of the command's module; the run on the real path of `frame/plan.md` *Phases* phase 1 |
| A2 A phase is deferred | Given the same plan, when the command runs with `--deferred <issue>`, then the cell reads `deferred #<issue>` and the rest of A1 holds. | a case of the command's module |
| A3 An earlier row lost its shape | Given a plan whose table the reader refuses, as phase 1's row with six cells refused it in #2076's work item, when the command runs for any phase, then it exits 1, writes nothing, and its stderr holds the sentence the reader gives for the table, which names the row. | a case of the command's module; the refusal run of `frame/plan.md` *Phases* phase 1 |
| A4 The value does not resolve | Given `--commit <rev>` where git, asked in the work item's repository, reads `<rev>` as no commit, or warns that `<rev>` is ambiguous, or reads a commit that HEAD does not descend from, or given `--deferred` with a value that is not a positive whole number, when the command runs, then it exits 1 and writes nothing. | cases of the command's module |
| A5 The phase is not there | Given an item with no `frame/plan.md`, a plan with no `## Phases` section, a plan with two, or a table that holds no row for phase `<N>` or holds it twice, when the command runs, then it exits 1 and writes nothing. | cases of the command's module |
| A6 The cell already holds a value | Given a cell that holds the value given, the command exits 0 and leaves the file as it stood. Given a cell that holds another value, it writes the new one, exits 0, and its line names the value it replaced. | cases of the command's module |
| A7 A plan of an older form | Given a plan whose *Phases* header lacks the `Stands on` column, as plans of earlier releases do, the command writes the cell under the header's `Status` cell. | a case of the command's module |
| A8 Line ends | Given a plan whose lines end in CRLF, the file keeps CRLF on every line after the write. | a case of the command's module, which the Windows legs of `.github/workflows/test.yml` run on the pull request |
| A9 A run that stops | The command replaces the plan whole, through a file beside it, so a run that stops leaves the old text or the new text. It takes no lock: the phases of one work item close one after another, so no two parties write one plan at once. | read by the round |
| A10 The texts name the command | `agents/crafter.md` *Order of work* step 8 and the paragraph of *Scope* item 3 name `agentic status-cell` as the way a Status cell is written. | a case that reads both files in the tree |

## User flow

The work changes no flow a user follows: the command is a step of the builder and of the orchestrator, and a person's routing answers, approval and pull request stay as they were.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `agentic status-cell <item> --phase <N> --commit <rev>` and `agentic status-cell <item> --phase <N> --deferred <issue>`, with exactly one of `--commit` and `--deferred`. `<item>` is the work item's directory, and its repository is found as `agentic open-row` finds it (`skills/implement/scripts/open_row.py`, its docstring). The command reads `frame/plan.md`'s `## Phases` table through the reader of `agentic path` in `skills/code-review/scripts/run_path.py`, the reader the preflight's `phases` arm reads it through, and it writes only the cell under the header's `Status` cell in the row whose first cell is `<N>`. `--commit` writes the commit git resolves `<rev>` to, as 7 to 40 lowercase hexadecimal characters, the shape that reader takes for a commit. `--deferred` writes `deferred #<issue>`. Exit 0: the cell is written or already held the value, and stdout holds one line naming the phase, the value, and the value replaced where the cell held another. Exit 1: a refusal of A3, A4 or A5, with nothing written and each cause on its own stderr line. Exit 2: a file that cannot be read or written, a directory that is not one, or arguments argparse refuses, with nothing written. The command makes no commit. | the crafter at step 8 of `agents/crafter.md` *Order of work*; the orchestrator, where it defers a phase or repairs a cell; a person; `docs/running/what-a-script-gates.md` *The checks* |

## Rule changes

| Rule | Document |
|---|---|
| `agentic status-cell` writes a phase's Status cell from a commit or an issue through the reader of `agentic path`, and refuses, writing nothing, a table that reader refuses, a phase the table does not hold once, and a value that does not resolve. | `docs/running/what-a-script-gates.md`, the heading *The checks* |

## Removes

- nothing
  why: The command takes the hand edit out of the Status cell's write and adds a writer, not a gate. No mechanism can go in return. The records arm's `phases` refusal reads the cells that the framer and the orchestrator write by hand, which the command does not write. It also caught #2076's six-cell row at the preflight (`frame/grounding.md` *Facts* F1). The sentences of *Scope* items 2 and 3 are rewritten in place, and no sentence states the hand edit once they are.

Framed 2026-12-22 by framer, before the build.
