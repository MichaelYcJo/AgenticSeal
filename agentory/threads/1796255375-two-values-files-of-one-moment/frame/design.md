# Design: 1796255375-two-values-files-of-one-moment

## Grounding

The tree as read at `630f5c594`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/checks/the-stamp.md` *The stamp* | The policy draws "the oldest pending stamps" first and counts a values file already named for the work item as its stamp. Oldest means first written, so a name order that differs from the write order breaks the policy as it stands. The fix brings the code to the policy, and `## Rule changes` holds the no-change block. |
| `skills/implement/orchestration.md` *A small change* | The route has no review round on the grounds that the change is small. *Scope* keeps it to one file outside the tests and keeps the name form, so each of the three clauses still holds (G8). |
| `CONTRIBUTING.md` *What a contribution is asked for* and *The test layout* | The phase's *Verified by* cell: `bin/test tests/<file> -q` for each module the change touched, and `bin/test tests/text tests/behaviour -q` for the files that read the whole tree. |

- **G1, executed: the issue's failure is two values files of one work item that share a moment, read in the wrong order.** The probe ran in a `git clone --no-local` of `630f5c594` under the framer's scratch directory. It was a file `tests/skills/test_tmp_equal_clock.py` that imports the case's helpers from `tests/skills/test_stamp.py`, repeats the case's steps 12 times for each clock, and records the result without asserting. The command was `uv run --no-project --with pytest --with markdown-it-py==4.2.0 --with cmarkgfm==2025.10.22 --with PyYAML==6.0.3 python -m pytest tests/skills/test_tmp_equal_clock.py -q -p no:cacheprovider`, and the clock was held by replacing the module's `time` with one whose `time_ns` returns a set value. The results:

  | Module clock | Runs where the commit cleared again sorts before the stamp's commit | Runs where it sorts after |
  |---|---|---|
  | real | 9 of 9 queued the note | 3 of 3 queued the note |
  | one value for every write | 9 of 9 queued no note and printed the "same commit" line | 3 of 3 queued the note |
  | a value that steps back 1000 ns at each read | 7 of 7 queued no note | 5 of 5 queued no note |

  On one clock value the stamp's file and the plain file are named `<moment>-<id>-<commit>.json` with one moment, so the name sort falls to the commit hash. Where the plain file sorts first, the module reads it as the stamp, finds the stamp at the commit cleared again, and queues no note. Where the plain file sorts second, the note takes the plain file's name and replaces it, and the note survives. That is the comment of 2026-12-02 on the issue, reproduced here. On a clock that steps back the plain file sorts first in every run, whatever the hashes say.
- **G2, read: the module has one writer of values files, and it takes its moment from the wall clock unless its caller passes one.** `skills/verify/scripts/stamp.py` names each values file `<moment>-<key>.json`, with the moment in nanoseconds from `time.time_ns()`, writes it under a hidden `.<name>.tmp` and renames it into place with `os.replace`. A rename onto a name that stands replaces that file.
- **G3, read: every reader orders values files by their names alone.** In `skills/verify/scripts/stamp.py` the undrawn files are listed in name order, oldest first, and the `Stop` hook draws them in that order, as many as one message holds. A work item's files, pending or drawn, are listed in name order, and the work item's stamp is read as the first of them that is not a note. The sort is a string sort.
- **G4, executed: the writer is the one place that names a values file, and the two production writers both go through it.** `git grep -n 'write_values\|values_dir\|VALUES_DIR\|agentic-stamp'` over the tree, outside `agentory/threads/`, prints no writer outside `skills/verify/scripts/stamp.py`. In that file the stamp's writer and the note's writer each call the one writer. The draw's claim renames `<name>.json` to `<name>.drawn.json` and keeps the moment. `README.md`, `README.ko.md`, `docs/checks/the-stamp.md` and the cases of `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` name the directory and no file in it. `tests/skills/test_stamp.py` and `tests/lib/test_optin.py` call the writer directly. `tests/skills/test_broad_gate.py` asserts that the directory does not exist after a gate run. Other names in the directory come from outside this copy: an older gate's `<moment>-<tree>.json`, a per-session subdirectory an earlier release made, and anything a person or an older copy of the plugin leaves there.
- **G5, read: no production caller passes a moment.** `agentic stamp --inspection`, as `skills/verify/scripts/stamp.py` parses it, queues without one, and nothing in the tree passes one to the queue. The cases pass moments to place files at chosen ages. One case of `tests/skills/test_stamp.py` writes an older moment after a newer one, to show that the undrawn files are listed oldest first whatever order the directory lists them in.
- **G6, executed: copies of the plugin from v0.46.1 on count a work item's files only by a name of three dash-separated parts.** `git show "v0.46.1:skills/verify/scripts/stamp.py"` and the same at `v0.49.0`, each piped to `grep -n -F 'len(name.split("-")) == 3'`, print the match in both. At `v0.40.0` the match is absent and the clock read stands as it does now. A copy installed in another session can share the clone's values directory, so a name with a fourth part would be a file that copy never counts.
- **G7, read: the moments the clock gives order correctly as strings.** `time.time_ns()` has 19 digits from 2001-09-09 to 2286, so a string sort of two clock moments is their numeric order. The cases' small explicit moments sort among themselves in the cases that write them. Nothing in this work changes that, and the string sort stays as it stands (*Scope*, out).
- **G8, read: the checks that read the whole tree add nothing this change can fail by size.** The censuses of `tests/censuses.py` run over every tracked `.py`: an encoding on each `open`, a path joined one part at a time, and the others `CONTRIBUTING.md` lists. `CONTRIBUTING.md` *The test layout* gives the writer's cases the class `Test_write_values` of `tests/skills/test_stamp.py`, which exists. `ruff check` and `ruff format --check` run in the `lint` job of `.github/workflows/test.yml`. `grep -rn 'max_lines\|MAX_LINES\|line ceiling\|too long' tests/behaviour/*.py` (executed) prints nothing, so no check holds a line limit on `stamp.py` or `test_stamp.py`.
- **G9, read: the Windows leg the issue names runs Python 3.12 in four groups.** `.github/workflows/test.yml` runs the job `pytest` on `windows-latest` at `"3.12"` in four groups, and takes `workflow_dispatch`. That the Windows clock at 3.12 returns one value for two writes in a row is nobody's finding: neither the comment of 2026-12-02 nor this frame ran on Windows. No decision stands on it, because the cases of *Scope* item 2 hold the clock themselves.

## Scope

1. **`skills/verify/scripts/stamp.py`, the values-file writer.** Where the writer reads its moment from the clock, it takes a moment later than every values file already standing in the clone's values directory. That covers each file whose name ends in `.json`, is not hidden, and leads with a decimal moment, pending or drawn, of any work item, an older gate's `<moment>-<tree>.json` among them. Where the clock already reads later than all of them, the moment is the clock's. Where the caller passes a moment, the writer uses it as given. The name form stays `<moment>-<key>.json` (H1). Where the directory cannot be listed, the write fails with `OSError`, as it does where the file cannot be written. The writer's docstring states this rule in place of its sentence that the time in nanoseconds makes a name sort oldest first. The results are A1 to A6.
2. **`tests/skills/test_stamp.py`.** The issue's case keeps its name and holds the module's clock at one value for every write it makes, the stamp's and the note's included. It uses a commit cleared again whose name sorts before the stamp's commit, so the case fails before the fix on every run and not only on the runs whose hashes sort that way (A1). The writer's cases hold A2 to A4.

Out of scope:

- **The readers.** The functions that list, count and match values files stay as they are. After *Scope* item 1 their name order is the write order for every write this copy makes in sequence. A reader ordering by anything but the name would disagree with older copies sharing the clone (G6).
- **Two writers at one instant.** Two processes writing values files in one clone at one clock value, each listing the directory before the other renames, can still take one moment (A5). No such tie is on record. The lock that would prevent it is weighed in `frame/plan.md` *Alternatives considered*.
- **Older copies of the plugin.** A copy from before this work reads the clock alone, and this work cannot reach what it writes. Its files count for the moment this copy takes.
- **The string sort of names.** It orders the clock's moments correctly (G7), and changing it would change what older copies read.
- **The queue's own `now` parameter, which no caller passes (G5).** The issue does not touch it, and removing it changes no result.
- **The Windows clock's resolution (G9).** The fix holds on any clock, so no case measures it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 The issue's case on one clock value | Given a stamp queued at commit A, a plain values file of the work item that is not a note and is named for commit B, written next, where B's name sorts before A's, and an inspection clearing B, with the module's clock reading one value for every write, when the inspection is queued, then one note for B is queued and the line is the "cleared again" line naming A and B. Before the fix the same steps queue no note, on every run. | `tests/skills/test_stamp.py`'s case `test_a_stamps_file_named_for_the_commit_is_no_note_for_it`, seen red against the code before *Scope* item 1 |
| A2 Two writes on one clock value | Given the module's clock held at one value, when two values files are written in turn, under one key or two, then both stand and the second's name sorts after the first's. | a case of `Test_write_values` |
| A3 A clock that reads earlier than a standing file | Given a values file standing in the directory, pending or drawn, of any work item, whose moment is later than the clock, when a file is written with the clock's moment, then its name sorts after that file's. Names that are hidden, that do not end in `.json`, or that lead with no decimal moment count for nothing. A directory that does not exist yet is made, and the clock's moment is used. | a case of `Test_write_values` |
| A4 A moment passed by the caller | Given a standing file with a later moment, when a file is written with a moment its caller passes, then the name carries that moment unchanged, even where it sorts before the standing file. | the cases of `Test_write_values` and `Test_pending` as they stand, which pass moments and assert names and order |
| A5 Two writers at one instant | Given two processes writing values files in one clone at one clock value, each listing the directory before the other renames, then both can take one moment: two keys then sort by key, and under one key the later rename replaces the earlier file. This is accepted, as `frame/plan.md` *Alternatives considered* states. | no case: a stated limit |
| A6 Older copies | Given a values file this copy writes, when a copy of the plugin from v0.46.1 on lists the clone's values directory, then it counts and draws the file as before, since the name keeps its three dash-separated parts and its decimal moment (H1). | the existing case of `Test_write_values` that asserts the name `7-9-abc.json`, and G6 |
| A7 The Windows leg | Given the branch with the fix, when the `tests` workflow runs, then each `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` job passes on its first attempt, the case of A1 among them. | the orchestrator's dispatch of `tests` on the pushed branch (`frame/plan.md` *Phases*), recorded in the row of `gaps.md` `## Not verified` that the orchestrator closes |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | A values file's name is `<moment>-<key>.json` while pending and `<moment>-<key>.drawn.json` once drawn. `<moment>` is a decimal count of nanoseconds since the epoch, with no sign and no separator. `<key>` is `<id>-<target>` for a stamp or a note, or the tree's base name where no key is given. A moment read from the clock is greater than the moment of every values file standing in the directory when the file is written (*Scope* item 1), so for the writes of this copy in sequence, the name order is the write order. | this copy's `--stop`, `--from` and `--inspection`, and every copy of the plugin from v0.46.1 on that shares the clone's values directory |

## Rule changes

- nothing
  why: `docs/checks/the-stamp.md` *The stamp* already draws the oldest pending stamps first and counts a values file already named for the work item as its stamp, and oldest means first written. This work makes the name order the write order where the clock reads one value twice or steps back, so the code meets that text and no sentence of it changes (G3).

## Removes

- nothing
  why: The work adds no gate, check, hook, mark or line grammar. It changes the moment the one writer takes, and the writer's docstring sentence on name order is rewritten in place (*Scope* item 1). The readers that order the names stay, since older copies read the same names (G6), so nothing else can go.

Framed 2026-12-03 by framer, before the build.
