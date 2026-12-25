# Design: the settle's dry run counts what earlier settles removed

The tree as read at `7d05d32ad`.

## Scope

In:

1. **The dry run prints counts in place of rows.** The section *the judgments earlier settles removed* prints one line for each document judged against, with its count of rows in each release (H1, S1 to S5). Which plans it reads stays: those of the two newest removing commits, and every removing commit's under `--all-earlier`.
2. **A new flag, `--earlier-rows [DOCUMENT]`, prints the rows** (H2, S6 to S10).
3. **The line that counts the older removing commits** names no whole command any more, since two commands print it now (H3).
4. **The counting lives in a module of its own**, `skills/settle/scripts/earlier_counts.py`, with its test file `tests/skills/test_earlier_counts.py`. It reads which documents a `Judged against` cell names, counts the rows by document and release, orders the lines and picks the rows of a named document. It starts no `git` and reads no file. `skills/settle/scripts/settle.py` keeps the reading of the history, the flags and the writing of both sections.
5. **`skills/settle/SKILL.md` *What the dry run shows* keeps what the settling session acts on**, and its edge cases move to the docstring of `skills/settle/scripts/settle.py`, by the table *What stays and what moves* below.
6. **Step 5 of `skills/settle/SKILL.md` *The settling session's procedure* says when the rows are printed** (S11). The command list near the head of that file, the usage text at the head of the script's docstring and the flags' help text name the new flag, and say that `--all-earlier` widens what is read and prints no row by itself.
7. **The policy documents** of `## Rule changes`.

Out: the other sections of the dry run. They print 52,112 bytes for the issue's work items (`frame/grounding.md` F1), so the issue's limit of 60 KB holds without a change to them.

### What stays and what moves

Item 5 by bullet of *What the dry run shows*. A fact of the last column that the docstring already states is taken out of the skill and not written a second time. A fact it does not state is added to it, beside the paragraph on the same section. The bullets the table does not name stay as they are: *The work items to read whole*, *Every open row* and *What `--apply` removes*, with the closing paragraph of the section.

| Bullet | Stays in the skill | Moves to the docstring |
|---|---|---|
| *Each group* | the work items whose commits changed one section of the policy root, or a section holding it, in merge order; that the group opens with each place's lines in the working tree and lists each work item with its design's path; that `unordered` marks two work items for the session to order by content | how a work item's commits are found in shared and in local mode; how a changed line finds its heading; a document added or deleted, and a line above the first heading; the `.ko.md` edition; a work item in two groups; how a work item's place in the order is read; the section only a merge's own resolution changed |
| *The files named like a record and not read* | which files it names, with the record each is named like; that no row in them is counted and none keeps its directory; that what they hold is the session's to judge | that only the exact name is read; when the section is printed |
| *The judgments* | every row, grouped by the `Judged against` cell, with each work item's round count; that a heading or a table it could not read is named as not read | how a near heading is told; the plan with no such section; the `trail/rounds` that is a link or cannot be listed |
| *The judgments earlier settles removed* | rewritten to state H1 to H3: the counts, the two newest removing commits, `--all-earlier`, `--earlier-rows`, and that a count on one document is no recurrence, since whether two rows are one kind is the session's judgment (step 5) | the root's name in the history; the older layouts; at which commit a plan is read once; which commit is no removing commit; the plan git holds no text for, and the path with a newline; how the release and the removing commit are found; the `git` that fails; when the section is printed; the two limits, a shallow clone and a plan only a merge's own resolution deleted |
| *The commits that add no work item* | the commits since the newest removing commit that add no file of a work item and carry no `IADD-Routing`, `AICD-Routing` or `Seal-Routing` trailer naming one; that a squash merge drops the trailer, so a `direct` change stands here; that a settle's commit and a commit that moves the version stand here too, so the session reads each line | where the range opens when no commit removed a plan; the commits of a branch merged without squashing; the `git` that fails; when the section is printed; the file only a merge's own resolution added; the order of the lines and what a line holds |
| *The named directories* | that it is printed only with `--from`; one line for each document git lists there, ignored files left out, with its path, the commit that added it, the commit that last changed it and whether the working tree changed it; that no line is a proposal, with the citation the bullet holds | the count of documents each directory's heading gives and the commits' dates; how the two commits are read (one log, renames, a merge's own change, a deletion); the file no commit adds; the order of the lines; the file two directories hold; the root holding no work item |

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "one line for each document judged against" | a cell that names its document in words and not as a backticked `.md` path, such as `contract rule 22` or `the same` | its rows are counted on the line `no document named`, and `--earlier-rows` with no value prints them | reading a document out of words is a guess, and 11 of the 173 rows are such rows (`frame/grounding.md` F2) |
| "The counts still show the document it recurs on" | a rule that moved from one file to another between two releases, as *The frame is read against the issue at the spawn* did | the rows stand on two lines, one for each file | the script matches no document to another; step 5 has the session print the rows of the file the rule stood in before (S11) |
| "The rows can still be printed" | a root that holds no work item any more, right after a complete settle | the line that says the root is settled, and no row, as `--all-earlier` gives there today | the settling session reads the rows before `--apply` removes the directories |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the counts | Given removed plans in the history, when a person runs `agentic settle`, then the section holds H1's lines and no row's text: no judgment, no grounds, no coordinate | `tests/skills/test_settle.py` |
| S2 the size | Given a history whose removed plans gain rows on the same documents in the same releases, when the dry run is run before and after, then the section has the same number of lines | `tests/skills/test_settle.py` |
| S3 the size here | Given this repository, when `agentic settle --released-at 7d05d32ad` is run, then it prints less than 60,000 bytes | the run in phase 1 |
| S4 what could not be read | Given a removed plan that cannot be read, or a `git` that fails, when the dry run or `--earlier-rows` is run, then each is named as not read in the words of today, and the exit code is 0 | `tests/skills/test_settle.py` |
| S5 every release | Given more removing commits than two, when `agentic settle --all-earlier` is run, then the lines count the rows of every removing commit's plans, and neither a row nor H3's line is printed | `tests/skills/test_settle.py` |
| S6 the rows of one document | Given the counts name a document, when `agentic settle --earlier-rows <document>` is run with the path as the line spells it, then the output is the section alone, with each row whose cell names that document, in the form of the rows today | `tests/skills/test_settle.py` |
| S7 every row | Given the same history, when `agentic settle --earlier-rows` is run with no value, then the output is the section alone with every row read, those whose cell names no document among them | `tests/skills/test_settle.py` |
| S8 a document no row names | Given a value that no cell names, when it is run, then one line says that no row names it, and the exit code is 0 | `tests/skills/test_settle.py` |
| S9 the older rows | Given more removing commits than two, when `--earlier-rows` is given without `--all-earlier`, then the rows are those of the two newest and H3's line ends the section; with it, the rows are those of every removing commit and the line is not printed | `tests/skills/test_settle.py` |
| S10 a flag that would do nothing | Given `--earlier-rows` beside `--apply` or beside `--from`, when it is run, then the exit code is 2, one sentence says why, nothing is read and nothing is removed | `tests/skills/test_settle.py` |
| S11 when the session prints the rows | Given a settling session at step 5, when it has read the counts and then *The judgments*, then the step tells it to print the earlier rows for each kind of judgment there whose section it rewrites, or would rewrite if the kind also stood in an earlier release; to give the document that kind stands on, where the counts list it, and the file the rule stood in before, where it moved; to run the command with no value where the kind's earlier rows may name no document; and to add `--all-earlier` where the kind may have come before the two newest removing commits | a case in `tests/text/test_settle_reads_before_it_removes.py` that reads step 5; the next settle is the first act under it |
| S12 local mode | Given a root under the git directory, when the dry run or `--earlier-rows` is run, then the section reads the repository's history as it does today, and what refuses the dry run there refuses `--earlier-rows` with the same exit code | `tests/skills/test_settle.py` |

## User flow

The work changes no flow a user follows: the person's part in a settle, the two questions and the pull request, stays as it is.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The counts. Under a heading that ends in `:`, first the lines of what was not read, as today; then one line for each document, four spaces, the path, two spaces, the total, `: ` and the releases: `    skills/core/SKILL.md  5 rows: v0.67.0 1, v0.66.0 3, v0.62.0 1`. A document is a backticked span of the `Judged against` cell with no white space whose path ends in `.md` once a part from `#`, `::` or `:<line>` on is dropped. A cell that names one document twice counts its row once for it, and a cell that names two counts its row on both lines. Rows whose cell names none stand on one last line, `no document named` in the path's place, printed only where there is such a row. The release is the lowest `vX.Y.Z` tag that holds the commit adding the plan; rows with no such tag are counted as `no release tag`. On a line the releases run from the newest version to the oldest, compared as numbers, with `no release tag` last. The lines run from the document with the most releases to the one with the fewest, `no release tag` counted as none, then by total from high to low, then by path. The heading says which plans were read, that a row naming two documents is counted on both lines, that a count is no recurrence and the settling session judges the kind, and that `agentic settle --earlier-rows <document>` prints the rows. The section is printed where it holds a count, a line not read or H3's line, as today | the settling session; phase 2 |
| H2 | `agentic settle --earlier-rows [DOCUMENT]`, repeatable, `DOCUMENT` spelt as H1's line prints it and compared exactly. The output is this section alone: its heading, the lines of what was not read, the rows grouped by the cell as written, in today's form and order, and H3's line. With several values it prints a row that names any of them, once. With no value, alone or beside other values, it prints every row. A value no row names has one line that says so and names it, and where no value is given and no row was read, one line says that. `--all-earlier` beside it widens which plans are read. Beside `--apply` or `--from` it is refused with exit 2 before anything is read. Its other exit codes are the dry run's | the settling session; phase 2 |
| H3 | The last line of the section, where older removing commits were not read: ``<n> older commit(s) removed plans this section did not read; the same command with `--all-earlier` reads them``, `commit` or `commits` by the count as today | the settling session |

## Rule changes

| Rule | Document |
|---|---|
| The settle's dry run prints, of the judgments earlier settles removed, the count of rows for each document judged against in each release, and its rows are printed on request. | `docs/running/the-run.md`, the heading *The run* |
| `agentic settle` counts the rows of the plans the two newest removing commits deleted, or of every removed plan under `--all-earlier`, and prints the rows under `--earlier-rows`. | `docs/running/what-a-script-gates.md`, the heading *The checks* |
| Before `agentic settle --apply`, the settling session reads *The judgments* and the counts of *The judgments earlier settles removed*, and prints the earlier rows where step 5 of the settling session's procedure says so. | `docs/releasing/release-checklist.md`, the heading *Settle what earlier releases left behind* |

## Statements of a rewritten fact

### R1 what the dry run prints of the plans earlier settles removed

*Scope* items 1 to 3 and 6 change it.

```
git grep -n -E 'all-earlier|two newest|earlier settles|EARLIER_WINDOW' -- ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* "Before `agentic settle --apply`, the settling session reads the dry", the whole paragraph | rewritten |
| `docs/running/the-run.md` *The run* "The settle's dry run prints the judgment rows of the released work items and, beside them, rows earlier settles removed" | rewritten |
| `docs/running/what-a-script-gates.md` *The checks* the row opening "`agentic settle`, `skills/settle/scripts/changed_sections.py`" | rewritten |
| `skills/settle/SKILL.md` the command list, "agentic settle --all-earlier    the dry run, with the judgments of the plans" | rewritten |
| `skills/settle/SKILL.md` *What the dry run shows* "The judgments earlier settles removed: every row of the" | rewritten |
| `skills/settle/SKILL.md` *What the dry run shows* "The section is printed where it lists a commit or says one of those lines, with `--all-earlier` as without it" | removed, the row of `## Removes` for that section |
| `skills/settle/SKILL.md` *The settling session's procedure* step 5, "Then read *The judgments* and *The judgments earlier settles removed*" and "*The judgments earlier settles removed* holds the plans the two newest removing commits deleted" | rewritten |
| `skills/settle/local-mode.md` *In local mode* "The judgments earlier settles removed. `--apply` removes a local directory" | rewritten: it says that the section is not printed where the history holds no removed plan, and `--earlier-rows` prints the section's heading there, so it names the run that prints none |
| `skills/settle/scripts/settle.py` the docstring, the usage lines and the paragraph "After them come the rows of the `frame/plan.md` files" | rewritten |
| `skills/settle/scripts/settle.py` the docstring, "It is printed where it lists a commit or says why it lists none, with `--all-earlier` as without it" | stands, since the section of the commits that add no work item does not change; under `--earlier-rows` it is not printed, which the paragraph on that flag says |
| `skills/settle/scripts/settle.py` the docstring, "and `--all-earlier` beside `--apply`, which prints none of what it widens" | rewritten, to name the two refusals of `--earlier-rows` beside it |
| `skills/settle/scripts/settle.py` the comment and the heading opening "the judgments earlier settles removed: the rows of each" | rewritten |
| `skills/settle/scripts/settle.py` the comment opening "How many removing commits the default dry run reads", with its constant | stands, since the window does not change |
| `skills/settle/scripts/settle.py` the older commits' line, "`agentic settle --all-earlier` reads them" | rewritten to H3 |
| `skills/settle/scripts/settle.py` the refusal "settle: --all-earlier and --apply cannot be given together" and its comment | stands |
| `skills/settle/scripts/settle.py` the docstrings of the readers of the plans and of the survey, "the plans earlier settles removed", "EVERY is `--all-earlier`" | stands, since which plans are read does not change |
| `skills/settle/scripts/settle.py` the docstring of the report, "the judgments earlier settles removed, the commits that add no work item" | rewritten, to say the counts |
| `skills/settle/scripts/settle.py` the help text of `--all-earlier` | rewritten |
| `tests/skills/test_settle.py` each case that reads a printed row of the section, the cases on `--all-earlier` and on the older commits' line among them | rewritten: a case about a row, its coordinate or its order reads it under `--earlier-rows` and keeps what it asserts, and a case about the older commits' line takes H3's words |
| `tests/skills/test_settle.py` the case that pins the headings, "The script matches no row to another" | rewritten to the headings of H1 and H2 |
| `tests/skills/test_settle.py` the helper that runs the survey and the report at a ref, whose docstring names `--all-earlier` among its arguments | rewritten, to take `--earlier-rows` too |
| `tests/skills/test_settle.py` the comment that lists the case holding each reader's real run, and the docstring of the helper that cuts the section out of the output | stands |
| `tests/skills/test_settle.py` the refusal of `--all-earlier` beside `--apply`, and the cases on the commits that add no work item under `--all-earlier` | stands |

### R2 where the edge cases of the dry run's sections are stated

*Scope* item 5 changes it.

```
git grep -n 'What the dry run shows' -- ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/settle/SKILL.md` *What the dry run shows*, the heading | stands, since the section keeps its name |
| `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* "(`skills/settle/SKILL.md` *What the dry run shows*)" | stands, since the section still says how far back the counts reach |
| `docs/running/the-run.md` *The run* "as far back as `skills/settle/SKILL.md` *What the dry run shows* states" | stands, for the same reason |
| `skills/code-review/merge-round.md` "which lists only the sections the released work items' commits changed" | stands, since the section still says so |
| `skills/settle/named-directories.md` "Each of its lines is what git answers about one file" | stands, since the section still says what a line holds |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the edge cases named in the last column of *What stays and what moves* | `skills/settle/SKILL.md` *What the dry run shows* | the docstring of `skills/settle/scripts/settle.py`, where only a person who changes the script opens them |
| the rows of the removed plans in the default dry run | `skills/settle/scripts/settle.py#report` | the output of `--earlier-rows` (H2) |

Framed 2026-12-25 by framer, before the build.
