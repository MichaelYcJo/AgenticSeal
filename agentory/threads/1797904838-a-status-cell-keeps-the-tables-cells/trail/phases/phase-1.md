# Phase 1: 1797904838-a-status-cell-keeps-the-tables-cells

## What this phase found

The frame held: the reader of `agentic path`, `open_row.py`'s repository lookup and the two texts stood as *Data & interfaces* and *Scope* give them.

**Departure.** `frame/design.md` *Scope* item 2 says the crafter's other statements of the cell keep their content, among them *Job*. `agents/crafter.md` *Job* now also gives the crafter the row a refusal of `agentic status-cell` names, repaired to the table's shape. *Scope* item 3 has the party that writes the cell repair that row, and *Job* says a write it does not name is not made, so the two would have contradicted each other. Judged against `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/frame/design.md` *Scope* item 3 and the owner's rule of 2026-12-21 that the tree holds no two sentences saying different things.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The length written for a commit: `git rev-parse --short=9`, which git lengthens where the prefix is shared. Existing Status cells are mostly 9 characters.
- The order of causes: the phase and the table first, then the value, each on its own stderr line.
- Further places outside the policy root that state how a Status cell is written: step 8 of `agents/crafter.md`, the task-list paragraph of `skills/implement/SKILL.md`, and `skills/implement/decisions-after-the-frame.md` on the Status cell of a rewritten row, which this search missed and round 1's finding 1 brought to the command at d794d9fc9. Searched at `6cf7486cb` with `git grep -n -i 'status cell\|Status column\|fills its cell\|fills it with\|status_cell\|`Status`' -- agents skills docs lib templates hooks CONTRIBUTING.md README*.md`, and `git grep -n 'deferred #' -- agents skills docs templates`. The other lines read the cell, name the commit it holds, or state another file's `Status` column.

**Choices the frame did not name**, read by the round.

- A cell that already holds the commit, at another length, counts as holding the value (A6) and the file is left as it stands.
- A revision is read as more than one commit where git warns that the name is ambiguous. git takes the first of a branch and a tag of one name and exits 0, so the command turns the warning on (`core.warnAmbiguousRefs`) and asks git in the `C` locale.
- `--deferred` asks git nothing, so it writes in a work item no repository holds.
- The command takes the repository lookup, the read and the whole-file replace from `open_row.py`.

**Runs on the real path.**

- A1, `executed`: `bin/agentic status-cell agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells --phase 1 --commit HEAD` at `6cf7486cb` exited 0 and printed `agentic status-cell: phase 1's Status cell reads 6cf7486cb`. `bin/agentic path` on the item then exited 0 with no sentence on the plan, and `run_path.py`'s plan reader gave `{1: '6cf7486cb'}` with no note.
- A3, `executed`: in a clone under the scratch directory, `frame/plan.md` of `agentory/threads/1797893129-the-parity-set-goes/` as `7f597e5cc` holds it (phase 1's row of six cells), `bin/agentic status-cell <that item> --phase 2 --commit HEAD` exited 1, its line quoted phase 1's row, and `cmp` showed the file unchanged.
- A10, `executed`: `agentic red --from 1f043a5c7 --tests "bin/test tests/text/test_a_status_cell_is_written_by_the_command.py -q -p no:xdist" agents/crafter.md skills/implement/SKILL.md` ended `agentic red: red (exit 1 with the paths as 1f043a5c7 holds them, exit 0 at HEAD b52e5b6a6; 0 of 2 paths did not stand at 1f043a5c7, and 0 files of HEAD's were taken out; 0.9s)`.

**Mutation claims of the units** of `skills/implement/scripts/status_cell.py`. The first run's two survivors, the `C` locale and the `merge-base` exit other than 0 and 1, are held by the two cases of `Test_resolved`, and the second run shows both red. `<scratch>` is the phase's scratch directory.

```
agentic mutate skills/implement/scripts/status_cell.py <21 --replace pairs: the warnAmbiguousRefs setting, the ambiguity check, the ^{commit} suffix, the locale, the merge-base exit, the descent check, the abbreviation, the refused table's sentence, the phase match, the held-once count, the row's line index, the open closing pipe, the line end, the issue number, the missing plan, the prefix compare, the held value, the replaced value, the unreadable plan, the failed write, the directory check> --tests "bin/test tests/skills/test_status_cell.py -q -x -p no:xdist" --out <scratch>/mutants
  agentic mutate: 21 mutants, 19 red, 2 SURVIVED, 0 with no verdict (140.0s)
agentic mutate skills/implement/scripts/status_cell.py --replace 'env={"LC_ALL": "C"}' 'env={"LC_ALL": "xx"}' --replace 'if done is None or done.returncode not in (0, 1):' 'if done is None:' --tests "bin/test tests/skills/test_status_cell.py -q -x -p no:xdist"
  agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (20.5s)
```

**Seams broken**, all red: the call into the reader of `agentic path` for the header (`tests/skills/test_status_cell.py`, "accepts a plan of an older header"), the repository lookup of `open_row.py#top_of` ("accepts a work item under the common git directory"), its whole-file replace and its read, the split of a row at the pipes `lib/tables.py#CELL_PIPE` splits at ("refuses to split a cell at an escaped pipe"), and `agentic.py#TOOLS`' entry (`tests/skills/test_agentic.py`, "accepts each tool and hands its script every argument").

```
agentic mutate skills/implement/scripts/status_cell.py --replace 'header = RUN_PATH._phase_header(text)' 'header = RUN_PATH.PLAN_PHASES_HEADER' --replace 'top, why = OPEN_ROW.top_of(args.item, os.getcwd())' 'top, why = OPEN_ROW.CLOSE.top_of(args.item)' --replace 'OPEN_ROW._replace(plan, "".join(lines))' 'open(plan, "w").write("".join(lines))' --replace 'text, why = OPEN_ROW._read(plan)' 'text, why = open(plan, encoding="utf-8").read(), ""' --tests "bin/test tests/skills/test_status_cell.py -q -x -p no:xdist"
  agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (23.5s)
agentic mutate skills/implement/scripts/agentic.py --replace '"skills/implement/scripts/status_cell.py",' '"skills/implement/scripts/open_row.py",' --tests "bin/test tests/skills/test_agentic.py -q -x -p no:xdist -k tool"
  red: the cases failed against the mutation (exit 1) (0.9s)
agentic mutate skills/implement/scripts/status_cell.py --replace 'TABLES.CELL_PIPE.finditer(body, opening.end())' 'TABLES.CELL_PIPE.finditer(body.replace(chr(92), " "), opening.end())' --tests "bin/test tests/skills/test_status_cell.py -q -x -p no:xdist -k rewritten"
  red: the cases failed against the mutation (exit 1) (0.4s)
```
