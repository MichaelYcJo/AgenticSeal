# Implementation Plan: 1796255375-two-values-files-of-one-moment

## Technical context

The tree as read at `630f5c594`.

- `skills/verify/scripts/stamp.py`, its section on a stamp's values, drawn by somebody else: the one writer of values files (`frame/design.md` *Grounding* G2, G4), the readers that order them by name (G3), and the queue that writes the stamp and the note through the writer (G4, G5).
- `tests/skills/test_stamp.py`: the issue's case in `Test_queue_for_written_inspection`, and the writer's cases in `Test_write_values` (G1, G8).
- `docs/checks/the-stamp.md` *The stamp*: the policy the fix brings the code to (*Grounding*, the first row of the clause table).
- `.github/workflows/test.yml`: the Windows leg and its `workflow_dispatch` trigger (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The writer, where it reads its moment from the clock, takes the clock's moment or one more than the highest moment standing in the clone's values directory, whichever is greater. It counts every pending or drawn file of any work item (`frame/design.md` *Scope* item 1). | Two writers at one instant can still tie (A5). | chosen: the issue's second *Asked* item holds, and this is a defect of the module, not of the case: the probe loses the note through the module's own clock read (G1). The writer is the one place that names a values file (G4), so the rule reaches both production writers, the stamp's and the note's, and no reader changes. The name form stays, so copies from v0.46.1 on still read every file (G6). It covers a clock that reads one value twice and a clock that steps back. Counting every work item's files keeps the draw order across work items equal to the write order too, which the policy's "oldest pending stamps" reads. |
| The same rule, counting only the work item's own files. | Two work items' files written in one clock step still draw in the order of their keys, and a stamp can wait a turn behind one queued after it, against the policy's "oldest pending stamps" (`docs/checks/the-stamp.md` *The stamp*). | rejected: it costs the same listing and leaves the draw order wrong. |
| Keep the module, and give the case distinct moments, through the writer's moment argument or a pause between writes. | The module still loses the note wherever the clock reads one value twice or steps back. The case would stop showing it, which the issue's second *Asked* item names as hiding the defect. | rejected: G1 shows the loss is the module's. |
| Replace the name form with one that carries a tie-breaker, such as `<moment>-<sequence>-<key>.json`. | Copies of the plugin from v0.46.1 on count a work item's files only by a name of three dash-separated parts (G6). An older copy sharing the clone would count no stamp for the work item and draw it again. | rejected: the premise that keeps the name form is checked in G6. |
| Order the readers by something other than the name, such as the file's modification time or a sequence written into the file. | Older copies keep ordering by name, so two orders stand in one clone. A modification time can be as coarse as the clock it would replace. Four readers change in place of one writer. | rejected: the fix in the writer reaches every reader with no change to them. |
| Raise a moment that the caller passes in the same way. | The cases that place files at chosen moments break, among them the one that writes an older moment after a newer one to show the listing is oldest first (G5). | rejected: no production caller passes a moment (G5), so a passed moment is a test's chosen age and is kept. |
| A passed moment is written as given (*Scope* item 1, A4). | None in production, where no caller passes one (G5). | chosen: the reason is the row above. |
| Serialise writers with a lock file or an exclusive create in the values directory. | The lock adds a file to a directory the `Stop` hook lists and older copies share, and it needs handling for a lock a crashed writer leaves. | rejected: no tie between concurrent writers is on record (A5). The lock would catch nothing on the day it is added (`skills/core/SKILL.md` *The rule a mechanism is kept against*). |
| Put the choice of the moment in a module of its own. | The writer names the file, and the moment is part of that name. A module of its own would hold one function that only the writer calls, and split the name form across two files. | rejected: the choice is the writer's own subject, so it stays in `skills/verify/scripts/stamp.py` beside the readers of the same name form. |
| The issue's case keeps its name and holds the clock itself, rather than becoming a parametrized case or a new case (*Scope* item 2). | A renamed or parametrized case gives the Windows leg's report and the issue's *Done when* a different case id to read. | chosen: the orchestrator and the inspector read A7 and the issue's *Done when* by that id. |
| How the case holds the module's clock at one value, and how it obtains a commit cleared again whose name sorts before the stamp's commit. | None: A1 states the result, red on every run before the fix and green after, whichever way the case gets there. | left to the build: no other person, program or later phase reads how the case holds the clock or picks the commit. |
| Each further place outside the policy root that states, cites or reads the writer's name order. The search of G4, and `git grep -n -i 'nanosecond\|oldest first\|name sort\|<ns>'` (executed at `630f5c594`), printed the places *Scope* item 1 rewrites or that hold as they stand: the listing's and the work item listing's "oldest first", the module's comment on the name `<ns>-<id>-<target sha>.json`, and two docstrings of `tests/skills/test_stamp.py`. | A further place the search did not print could state the old rule, that the time alone orders the names. | left to the build: the inspector reads each further place the build finds and rewrites in `trail/phases/phase-1.md` under `## What this phase found`. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `frame/design.md` *Scope* items 1 and 2, and H1 | The suites: `bin/test tests/skills/test_stamp.py tests/lib/test_optin.py -q` for the modules whose cases call the writer (G4), and `bin/test tests/text tests/behaviour -q` for the files that read the whole tree. Seen red (contract rule 15): with *Scope* item 1 reverted in the working tree and *Scope* item 2 in place, the case of A1 fails at its unpack of the notes, with `ValueError: not enough values to unpack (expected 1, got 0)`, on each of three runs. The cases of A2 and A3 each fail with the writer's new rule removed, at the line asserting the order. The issue's first *Done when* item, the case on a forced equal clock: `bin/test tests/skills/test_stamp.py -q -k test_a_stamps_file_named_for_the_commit_is_no_note_for_it` passes with *Scope* item 1 in place and fails without it, which is the case's own run with the module's clock held. The issue's second *Done when* item, the Windows leg's first-run pass (A7), needs a platform the build's machine lacks, so the orchestrator takes it: it pushes the branch, runs `gh workflow run test.yml --ref <branch>` with the branch the `Branch` row of `routing.md` names, and reads the first attempt of each `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` job of that run. The run passes where every such job passed on its first attempt; the group that ran the case of A1 is named with the run's id. Q1 of `frame/questions.md` holds it for a person. | |

## Overlap with the release

The spawn of 2026-12-03 names #1770, #1732, #1584 and #1546 as the release's other items. Read from their issue bodies that day, they change the workflow steps' printed values, the settle's reads of earlier records roots and squash merges, the pinned release of a repository's `hygiene.yml`, and the rolling flow-measurement issue. None of them changes `skills/verify/scripts/stamp.py`, `tests/skills/test_stamp.py` or `docs/checks/the-stamp.md`, and none adds a check that reads them, so none meets this work. On 2026-12-03, `git branch -a` and `git ls-remote --heads origin` showed no branch for any of the four. This item merges first by the order `routing.md` gives, since the case it fixes fails the Windows leg every later item runs.

## Operational impact

None for a deployer. No migration, environment variable or dependency is added. A values file this copy writes keeps the name form older copies read (H1), so a clone shared by an older and a newer copy draws every stamp once, as before. This pull request carries no version move: the release's move is a pull request of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
