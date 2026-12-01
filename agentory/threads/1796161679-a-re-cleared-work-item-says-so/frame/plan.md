# Implementation Plan: 1796161679-a-re-cleared-work-item-says-so

## Technical context

The tree as read at `69e106d25`.

- `skills/verify/scripts/stamp.py`: the queue (`queue_for_written_inspection`, `already_queued`, `cleared_before`, `refused_here`), the values files (`write_values`, `read_values`, `claim`), and the `Stop` drawing (`drawings`, `admitted`, `fitted`). The three paths that return no line while the newest block reads `cleared`, and the head each one holds, are the first four facts of `frame/design.md` *Grounding*; the rung with no disc and the key an older copy leaves alone are the fifth.
- `docs/checks/the-stamp.md` *The stamp*: the rule and its limits, rewritten by `frame/design.md` *Rule changes*.
- `skills/code-review/gate-to-pull-request.md` *The stamp is drawn for you at the end of the turn in which the inspector's report arrives, and you never draw one*: the orchestrator's quote of the line.
- `tests/skills/test_stamp.py` and `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`: the cases of the queue and of the document's bold lead. The first holds `Test_already_queued`, `Test_cleared_before` and the local-mode and shared-mode cases of `--inspection` that Scope item 1 changes.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A line from `--inspection` on the three stamped paths, and a note without a disc at the next `Stop` where the newest head is another commit (Scope items 1 to 3) | The note shows a person a second block in the turn that quotes the first stamp's work item; a person who reads it as a second stamp is told otherwise by its text, which says the work item cleared again | chosen: the issue's two *Done when* items both hold, the stamp stays one disc, and the note rides the `Stop` hook's drawing that already has a rung with no disc and is read by the one party who sees stamps, the person |
| The line alone, no note | The line goes into the inspector's report and the orchestrator's quote is a judgment; a person sees the first stamp naming the first head, which is the result the issue reports as the second symptom | rejected: *Done when* item 2 asks what the stamp a person sees says, and a line the person may never be shown does not say it |
| A second full stamp, with its disc, at the newest head | A base merge and a re-clear draw a second disc in the same clone; the rule in `docs/checks/the-stamp.md` *The stamp* accepts a stamp missed over one drawn twice, so the person reads two discs as two verified work items | rejected: it replaces the structure the rule *once per work item* keeps, and its premise holds, checked: the document states the rule and the three keys that hold it, and the pinned cases `Test_already_queued` and the local-mode second `cleared` case read it |
| Rewrite the pending values file's head to the newest where it is still undrawn | `Stop` fires at the end of the turn in which the inspector's report arrives, so in both owlery cases the first stamp was drawn before the second `cleared`; the rewrite changes nothing the person sees | rejected |
| The note and the head's reading in `skills/verify/scripts/stamp.py`, beside `already_queued` and `cleared_before` | The file grows by a unit | chosen: the head is the judgment `already_queued` and `cleared_before` make, returned as a commit and not as a yes, and the note is drawn by `drawings` and `admitted`, which the file owns; no other subject is added |
| A module of its own for the stamped head and the note, moving `already_queued`, `cleared_before` and `refused_here` into it | The gate imports names from `stamp.py` (`cleared_names`, `ref_is_commit` and the panel's text rules) and `tests/skills/test_stamp.py` reaches the three by `stamp.`, so the move changes those readers for a boundary no reader breaks on | rejected: the head is the same subject the three units already answer for, and a new module would split one judgment from the units it extends |
| Widen the line to the no-branch and the gone-branch returns | Work item 1792363231's S14 pinned them silent, and a gone branch says nothing about whether a stamp was drawn | rejected: *Done when* item 1 reads *the work item stamped already*; `frame/questions.md` Q1 holds the widening for a person |
| The names of the units and the values the head's reading returns, the order in which the three paths are asked, the wording of the lines beyond the facts of H1, and the note's row labels | Nobody reads them but the build's own cases; H1 and H2 hold every fact another program or a person reads | left to the build: a rename or a reorder changes no line a person reads and no key `--stop` reads, so no other party breaks on either way |
| The key that marks a note, and whether the note is detected by that key or by a second field | `--stop` of this copy reads it and an older copy ignores it (S11) | left to the build: H2 states what the key means and who reads it, and an older copy ignores any key it does not know |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Scope items 1, 2, 4 and 5; H1 for the line without a note; S1 to S3, S5, S7, S9, S10 | `uvx --with-requirements tests/requirements.txt python3 -m pytest tests/skills/test_stamp.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q`, the one pytest suite of `tests/` the stamp's files fall in (its CI legs, Windows and `pytest-wide`, are the orchestrator's through the broad run, and `tests/e2e/teammate` reads no stamp file); for *Done when* item 1, one run on the real path: in a `git clone --no-local` of the repository under the scratch directory with a work item under `agentory/threads/`, run `python3 skills/verify/scripts/stamp.py --inspection <path>` as `agentic stamp --inspection` launches it, once over a first `cleared` and once over a second `cleared` at another commit, and read the second run's one line and its exit code; no agent is spawned and the platform is the build's | eed81a1a0 |
| 2 | H1 | Scope item 3; H2; S4, S6, S8, S11, S12 | the same pytest command as phase 1, and for *Done when* item 2 one run on the real path: the two runs of phase 1, then `python3 skills/verify/scripts/stamp.py --stop` with a `Stop` payload on stdin whose `cwd` is that clone, and read the `systemMessage` it prints; then a second `--stop` that prints nothing. No agent is spawned and the platform is the build's | |

## Overlap with the release

The items read on 2026-12-02 are #1709 and #1731, the two others of the release the spawn names. The first changes `skills/code-review/scripts/chain_check.py` (the issue's text), the second `skills/implement/orchestration.md`; this work changes `skills/verify/scripts/stamp.py`, `docs/checks/the-stamp.md`, `skills/code-review/gate-to-pull-request.md` and the stamp's two test files. None meets this work by a shared file, and this work reads `chain_check.py` through its `FIELDS` reader only, the reader #1709's lapse does not change by the issue's text. #1709 raises how often a work item is cleared again, which is the case this work answers, so either item merges first and neither waits for the other; where #1709's frame, which was a skeleton when read, later names `docs/checks/the-stamp.md`, that item's orchestrator reads this work's `## Rule changes` first.

## Operational impact

No migration, no new environment variable and no new dependency. A note is a values file with one key more; a plugin copy that does not know the key draws it as a stamp with its disc (S11). No work item of the milestone carries the version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the reading of the frame against the issue propose? 1 proposal; agree 1, agree with a change 0, reject 0. | The reading read the frame at `54a7abaea`. Its one proposal was a gap: Scope item 2 took the stamped head from any values file of the work item, which a note shares, so a third `cleared` could name a note's head as the stamped one; the framer's fold took it (`098e187da`, `ead60dd7d`). | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
