# Review round 2: 1797726828-closed-row-from-its-run

```aicd
target: 6b1421aef, fixes 3bf8dedaf..6b1421aef
```

This is the verifying round after round 1's fix pass. Its range runs from
`3bf8dedaf`, the commit that holds round 1's record, to `6b1421aef`: the
orchestrator's correction of H3 (`1f22a6879`), the fix pass's commits
(`6a69e211d`, `776362bea`, `35a581abb`, `ddfb30b84`, `36597b7fc`), its close
blocks (`58978949c`), and the orchestrator's edit of
`skills/implement/SKILL.md` (`6b1421aef`). `<scratch>` below is this round's
scratch directory, and `<clone>` is `<scratch>/clone`, a
`git clone --no-local` of the repository checked out at `6b1421aef`, where
every run of this round took place.

Carried from round 1, not established again: the coordinates of the two seams
round 1 broke, the call of `closings` in `gate_records.py#main` and the
`close-row` entry of `skills/implement/scripts/agentic.py#TOOLS`. The fix
range touches neither. Round 1's two `evidence: executed` probes were written
again from its `## Probes` rows and run at this round's target
(`## Probes`). The fix pass's `seen red` and `agentic mutate` claims were read
as claims and not run again.

The new branch of `close_row.py#refusals_before` refuses where `git status`
gives no answer for the other work tree (`close_row.py:385-386`). No case
reaches that line, and the mutation run the close of round-1#1 reports
does not name a break of it. The branch fails closed, so this round opens no
finding for it.

`trail/phases/phase-2.md` lists the command's refusals as the build stood at
`c8b4d93f0`. A phase record's account of the build is no record a later step
acts on (`skills/code-review/SKILL.md` *What a round does not review*), so
this round reads no finding or nit in it. The row of
`docs/running/what-a-script-gates.md` that the crafter named is finding 2.

## Findings

### 1. `agentic close-row` run from a clone that holds a commit of its own, or whose HEAD the run itself moves, still writes the checkout's HEAD as the commit the run read

```aicd
severity: should
kind: handover mismatch
location: `skills/implement/scripts/close_row.py:371-401`, `skills/implement/scripts/close_row.py:501-514`, `tests/skills/test_close_row.py`
evidence: executed `bin/test tests/skills/test_tmp_round2.py -q -p no:xdist -s` and `bin/test tests/skills/test_tmp_round2_after.py -q -p no:xdist -s` in `<clone>`; executed `git grep -n -F "repository holds" -- skills docs agents lib tests` in `<clone>`; read `skills/implement/scripts/close_row.py:377-401`, `skills/implement/scripts/close_row.py:501-514`, `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md:148`
reopens: round-1#1
recurs: round-1#1
```

Why the earlier close does not hold: round-1#1 was the cell naming the
checkout's HEAD "whatever commit the clone has checked out". The fix refuses
a run from another work tree only where that tree's HEAD is a commit the
checkout's repository holds (`close_row.py:379-383`, `git cat-file -e` run in
the checkout). A clone of the repository that has made a commit of its own
has a HEAD the checkout does not hold. A probe's commit, a patched file
committed, or a merge of the base all make such a HEAD. The branch then
reads the clone as another repository, A8's case, and lets the run through.
Both findings share the function `close_row.py#refusals_before`.

The probe `test_tmp_clone_with_a_commit_of_its_own` cloned the case's
repository, committed a file in the clone and ran the command from it with
`--scratch`. The command exited 0 and wrote
`` at `d4d553710f9867f20a12845b8f3a96078c47f888`: exit 0, in `<scratch>/clone` ``.
That commit is the checkout's HEAD. The run read the clone's
`759a9b1412ae3905a1e79904b5bcb15b4df067df`. The probe
`test_tmp_clone_that_merged_another_branch` gave the same result for a merge
commit made in the clone.

The correction row of H3 (`frame/plan.md:148`), which is the frame's
statement, says the command refuses where the run starts in "a work tree of
the work item's repository other than its checkout" and "that tree's HEAD is
not the checkout's HEAD". It keeps A8's case only for "a work tree of another
repository". A clone of the work item's repository with a commit of its own
falls under the first clause, and the build passes it. The docstring
(`close_row.py:22-26`), `skills/implement/before-the-preflight.md:65-68` and
the changelog fragment state the corrected H3, so they need no edit. The code
comment at `close_row.py:371-376` states the narrower test and does need one.

The same class has a second path, out of the run. The fix reads the other
tree's HEAD before the run only. `main` reads `head(top)` after the run
(`close_row.py:508-512`), so a run that moves the HEAD of the checkout is
refused (S10). A run that moves the HEAD of the clone it starts in is not.
The probe `test_tmp_run_moves_the_clones_head` ran
`git ... commit -q --allow-empty -m 'moved by the run'` from a clone at the
checkout's HEAD. The command exited 0, and the cell names
`6c57de183949d42fef2c964c314953cd33e8ce2a`, the commit the clone stood at
before the run. The clone stood at `065f4ee9c4d7a51de045741f11184a06d81dc603`
after it. H1 has the cell name the commit "whose tree the run read", and S10
refuses the same run where it starts in the checkout.

The search above printed `close_row.py:372` as the one statement of the
narrower test outside the round records. It is a search on words, so it is a
sample: the docstring's *After the run* paragraph (`close_row.py:50-52`) and
`skills/implement/before-the-preflight.md:70-71` ("the checkout's HEAD names
the commit it named before the run") state the after-the-run check in other
words, and the fix pass owes each of them the other tree's HEAD. The fix
below covers the code and the comment. With the snippet applied through
`Edit` in `<clone>`, both probes of a clone with a commit of its own were
refused and the 55 cases of `tests/skills/test_close_row.py` passed
(`## Probes`). The after-the-run part was not run.

```python
# skills/implement/scripts/close_row.py, refusals_before, in place of lines 371-401.
    # The work tree the run starts in, where it is another than the
    # checkout's and a work tree of the work item's repository: its HEAD is
    # a commit the checkout's repository holds, as a clone behind or at HEAD
    # has, or it holds the checkout's HEAD, as a clone with a commit or a
    # merge of its own does. The cell names the checkout's HEAD, so that
    # tree's HEAD is the same and its tree holds no change. A work tree of
    # another repository, which holds neither, or one whose HEAD names no
    # commit, is left to the cell's words (`frame/plan.md` A8).
    checked = None
    other, _why = top_of(cwd)
    if other is not None and os.path.realpath(other) != os.path.realpath(top):
        there, _why = head(other)
        held = None
        if there is not None:
            held, _why = _git(top, "cat-file", "-e", f"{there}^{{commit}}")
            if held is None and commit is not None:
                held, _why = _git(other, "cat-file", "-e", f"{commit}^{{commit}}")
        if held is not None:
            checked = other
            dirty, why = outside(other, None)
            # ... the three refusals of lines 385-401, unchanged ...

# The plan's last line of refusals_before:
    return [], (top, commit, row, after, checked)

# main, in place of lines 501 and 507-514:
    top, before, row, after, checked = plan
    # ...
    else:
        now, why = head(top)
        there, there_why = head(checked) if checked is not None else (before, "")
        if now is None:
            said = HEAD_AFTER.format(why=why)
        elif now != before:
            said = MOVED.format(before=before, after=now)
        elif there is None:
            said = HEAD_AFTER.format(why=there_why)
        elif there != before:
            said = MOVED.format(before=before, after=there)
        else:
            said = None
```

Precondition: a `git clone --no-local` of the repository holds every commit
the repository held when it was cloned, so a clone made at or after the
checkout's HEAD answers `cat-file -e` for it. A clone made before that HEAD
holds a HEAD the checkout holds, which the first test already answers. A
clone of another repository holds neither, and keeps A8's case. The cases
for `tests/skills/test_close_row.py#Test_main`: a member `ahead` of the case
opening "test_refuses_a_run_from_a_clone_whose_head_or_tree_is_not_the_checkouts",
a clone that commits a file of its own, refused with the line naming both
commits; and a case where the command commits in the clone it runs from,
exit 1, the memo unchanged, and the line naming the clone's two commits.

```aicd
verdict: fixed ea5301480
answer: Built to the correction row of H3 that `e30cd12bc` placed, not to the round's paste-ready fix, whose second `cat-file -e` keeps the test of which repository a tree belongs to that the correction drops. In `close_row.py#refusals_before` (`e94d03235`), the branch now reads every git work tree the working directory stands in other than the checkout, with no `cat-file`: a HEAD that names no commit, a HEAD other than the checkout's, a change in that tree, and a tree git gives no status of each refuse before the run; the plan carries that tree, and `main` reads its HEAD again after the run, refusing where it names no commit or another commit than before. This replaces the branch's comparison, so the list of what the replaced lines handled, read from them: a tree whose HEAD the checkout holds, kept, held by the members `behind` and `changed` of the case opening "test_refuses_a_run_from_a_clone_whose_head_or_tree_is_not_the_checkouts" and by "test_accepts_a_run_from_a_clone_at_the_checkouts_head"; such a tree git gives no status of, kept, held by the new "test_refuses_a_run_from_a_work_tree_git_gives_no_status_of", green before the change and red under `agentic mutate` with its `dirty is None` branch taken out; a working directory in the checkout or below its top, kept, held by "test_accepts_a_run_that_exits_0_and_closes_its_row_as_h3_gives_it" and "test_writes_a_directory_below_the_top_after_in"; one in no work tree, kept, held by "test_writes_the_repository_and_the_scratch_directory_as_their_marks"; and a tree whose HEAD the checkout does not hold or that names no commit, let through, dropped by the correction row, the finding's defect, now refused by the members `ahead` and `merged` and by "test_refuses_a_run_from_a_work_tree_of_another_repository" and "test_refuses_a_run_from_a_work_tree_whose_head_names_no_commit", which were acceptances before. The finding's `recurs:` line owes the class of `refusals_before` and the after-run read of `main`; the paths into and out of them, each with its case in `tests/skills/test_close_row.py#Test_main` unless named otherwise: the memo's reader refusing ("test_refuses_a_memo_its_reader_refuses"); no row or two ("test_refuses_a_text_no_open_row_or_more_than_one_holds"); no repository ("test_refuses_a_work_item_in_no_repository"); local mode, through ("test_accepts_a_work_item_under_the_common_git_directory_in_local_mode") and refused ("test_refuses_any_change_of_the_tree_in_local_mode"); the checkout's status not given (the new "test_refuses_a_checkout_git_gives_no_status_of", red under `agentic mutate` with its branch taken out); a change outside the work item ("test_refuses_a_tree_changed_outside_the_work_items_directory") and inside it ("test_accepts_a_change_inside_the_work_items_directory"); the checkout's HEAD naming no commit, from the checkout ("test_refuses_a_repository_whose_head_names_no_commit") and from another tree (the new "test_refuses_a_repository_whose_head_names_no_commit_from_another_tree_once"); a working directory outside both ("test_refuses_a_working_directory_outside_the_repository_and_scratch"); the other tree's five paths above; a cell that cannot hold the command ("test_refuses_a_command_a_cell_cannot_hold"); a path of this machine ("test_refuses_a_row_that_would_name_a_worktree_of_the_repository", "test_refuses_a_row_that_would_name_the_home_directory"); the read-back ("test_refuses_a_command_whose_row_does_not_read_back"); and after the run, a command that does not start ("test_refuses_a_command_that_does_not_start"), exits non-zero ("test_refuses_a_command_that_exits_non_zero"), moves the checkout's HEAD ("test_refuses_a_run_that_moves_head") or takes it away ("test_refuses_a_run_after_which_head_names_no_commit"), moves the other tree's HEAD (the new "test_refuses_a_run_that_moves_the_head_of_the_work_tree_it_starts_in") or takes it away (the new "test_refuses_a_run_after_which_the_work_tree_it_starts_in_names_no_commit"), a write that fails ("test_refuses_a_write_that_fails_with_exit_2"), and the row closed. The six cases the correction turns or adds were seen red with `bin/agentic red --from 00b1c92dd --tests "bin/test tests/skills/test_close_row.py -q -p no:xdist -k '...'" skills/implement/scripts/close_row.py` (agentic red: red, 6 failed). `bin/agentic mutate` over twelve breaks of the new branch and the after-run read gave 11 red and `elif commit is not None and there != commit:` narrowed to `elif there != commit:` SURVIVED; the case opening "test_refuses_a_repository_whose_head_names_no_commit_from_another_tree_once" (`1911b992d`) turns it red, failing on its second line naming `None` as the work item's HEAD, so no mutant survives. The texts the finding lists: the comment at the branch, the docstring's *Before the run* and *After the run*, and `skills/implement/before-the-preflight.md` now state any other git work tree, its HEAD before and after the run, and a run in another repository's tree written by hand as `ran`; `changelog.md` and its first *Process changes* row follow (`ea5301480`); the third row of `gaps.md` names the compare of the two tops among what the platforms decide. `docs/running/what-a-script-gates.md` stands as the orchestrator wrote it. The finding's search `git grep -n -F "repository holds" -- skills docs agents lib tests`, run again at `ea5301480`, prints no line of `close_row.py` or of its cases, only sentences about other facts in `skills/config`, `skills/core`, `skills/implement/SKILL.md:87`, `payload_meter.py` and other test files; `git grep -n "cat-file" -- skills/implement/scripts/close_row.py tests/skills/test_close_row.py` prints none. No sentence of `trail/phases/phase-2.md` is made false: it lists the refusals as they stood at `c8b4d93f0`. On the real path, in a `git clone --no-local` of the branch at `e9cde74be` under the fix pass's scratch directory: S8 closed its probe row in H3's form and the records arm then refused only the open row left; S10 exited 1 with `git diff` the same before and after; a second clone with an empty commit of its own exited 1 naming both commits; and a run of `git commit --allow-empty` from a clone at HEAD exited 1 naming the clone's two commits.
location: `skills/implement/before-the-preflight.md`, `agentory/threads/1797726828-closed-row-from-its-run/changelog.md`, `agentory/threads/1797726828-closed-row-from-its-run/gaps.md`
```

### 2. The `agentic close-row` row of `docs/running/what-a-script-gates.md`, and the sixth operation's `to` it is written from, no longer say what the command reads and refuses

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797726828-closed-row-from-its-run/frame/design.md:310`, `docs/running/what-a-script-gates.md:124`
evidence: executed `git grep -n -F "of the work item's checkout, and the commit HEAD names before and after the run" -- .` and `git grep -n -F "a tree not clean outside the work item's directory" -- .` in `<clone>`; read `docs/running/what-a-script-gates.md:3-5`, `docs/running/what-a-script-gates.md:94`, `skills/implement/scripts/close_row.py:377-401`
```

Why it matters: the document opens by saying every check that gates "is
listed here with what it reads, what it does with what it did not read"
(`what-a-script-gates.md:3-5`). After the fix, the row's `Reads` cell
still names only the checkout's `git status --porcelain` and the commit HEAD
names before and after the run. The command now also reads the HEAD and the
status of the work tree the run starts in, and asks the checkout whether it
holds that HEAD (`close_row.py:377-401`). The `Unread` cell lists the
refusals before the run without the new one. A person or a proofer who opens
the row to learn whether `agentic close-row` guards a run from a stale clone
reads that it does not.

The row is the `to` of the sixth operation of `## Rule changes`, and the
records arm reads that `to` against the document. So the fix pass cannot
change the row alone. The orchestrator first places a correction row on that
operation's `to`, and the build then writes the document's row to match it,
in the same act. The two searches printed only `frame/design.md:310` and
`what-a-script-gates.md:124`. They are searches on words, so they are a
sample. Round 1 already read that the row's `Unread` cell leaves out S9's
working-directory refusal, git naming no commit at HEAD, and the read-back.
The fix below adds them too, so the row lists every refusal of S9 and H3. If
finding 1's fix adds the check of the other tree's HEAD after the run,
"a HEAD the run moved" in the row covers it.

```text
| `agentic close-row` (`skills/implement/scripts/close_row.py`) | the orchestrator, for each run it closes a row of `gaps.md` `## Not verified` on, before the preflight | the memo through `lib/gaps.py`, for the one open row whose Item cell holds the text it is given; `git status --porcelain` of the work item's checkout, and the commit HEAD names before and after the run; where the run starts in another work tree of the work item's repository, such as a clone under `--scratch`, that tree's HEAD and its `git status --porcelain`; the exit code of the command it runs | refuses at exit 1, leaving the memo as it stood: before the run, a text that no open row or more than one holds, a memo its reader refuses, a tree not clean outside the work item's directory, a HEAD that names no commit, a working directory outside both the repository and the directory `--scratch` names, a run that starts in another work tree of the repository whose HEAD is not the checkout's or whose tree holds a change, a command whose text the cell cannot hold, a cell that would name a path of this machine, and a row the memo's reader does not return as written; after it, a command that exits non-zero and a HEAD the run moved. It writes the row's `closed` mark and the opening `` ran `<command>` at `<commit>` `` from what it ran and read | what the run showed of the item, which the orchestrator writes after the opening's colon, and whether that says more than the run showed: the inspector at step 4 of `agents/inspector.md` *Order of work* |
```

```aicd
verdict: fixed e30cd12bc
answer: The orchestrator placed a correction row on the sixth operation's `to` through `bin/agentic correct` and wrote the same row into `docs/running/what-a-script-gates.md` *The checks* in the same commit; the row follows the rule of the correction on H3 placed beside it, which the fix of round-2#1 builds: any other git work tree, its HEAD before and after the run and its status, and every refusal of S9, S10 and H3.
```

## Confirmations

```aicd
confirms: round-1#2
```
What holds: `gate_records.py#Closings.record` (`gate_records.py:513-522`)
now refuses `` recorded in `GAPS.md` `` where the file system folds case.
Round 1's probe, written again, ran at `6b1421aef` on macOS: `GAPS.md` is a
file under the work item, and `closings` returned the refusal "`GAPS.md` is
the memo's own path" (executed, `## Probes`). The fix adds a condition and
replaces no mechanism. The two inputs the replaced lines handled stay held: a
path through `..` or a link by `realpath`, which the member `frame/../gaps.md`
of the case opening "test_refuses_a_record_that_does_not_stand" holds, and a
case on Windows by `normcase` (read). `os.path.samefile` runs only after both
`isfile` checks, and it compares the file system's own identity, so a hard
link to the memo is also refused (read). The case opening
"test_refuses_the_memo_named_in_another_case" asserts the refusal on a file
system of either kind (read), and its `seen red` claim on macOS was read as a
claim.

What matched: whether what worked before still works. The new branch of
`refusals_before` runs only where `git rev-parse --show-toplevel` from the
working directory names another top than the checkout's (`close_row.py:377-378`).
A run from the checkout or from a directory of `--scratch` that is no work
tree reaches none of it, and the case of S12 that runs from such a directory
is unchanged (`tests/skills/test_close_row.py:248-267`, read). The
orchestrator's edit at `6b1421aef` cites `docs/running/the-broad-gate.md`
*What the gate runs* (`the-broad-gate.md:236-253`), which states the arm's
refusals of a closed row that the removed sentence listed: one commit that is
HEAD or that HEAD descends from, and a file other than the memo under the work
item's directory (read).

What matched: whether the tests protect the change. Round 1's stale-clone
probe, written again, now exits 1 with the line naming both commits
(executed). The four cases the fix pass added each reach a branch of the new
code that no other case of `Test_main` reaches: the stale and the changed
clone, a clean clone at HEAD, another repository, and a HEAD that names no
commit (read). The fix range touches no seam of
`skills/verify/SKILL.md` *The narrow command still has to be able to fail*.
It wires in no unit moved out of a split module, and it removes, moves or
narrows no behaviour a case held: both test files only gain cases, and no
case pinned the list the orchestrator took out of `skills/implement/SKILL.md`
(executed, `git diff 3bf8dedaf 6b1421aef --stat -- tests` and
`git grep` over `tests/text` and `tests/behaviour`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit. The memo labels them for the broad run, and that label is honest | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the orchestrator, by the broad run |
| The fix pass's cases on Linux and Windows: "test_refuses_the_memo_named_in_another_case" where the file system does not fold case, the member `\etc\hosts`, and the four new cases of `Test_main`, whose compare of two tops through `os.path.realpath` turns on how each platform spells a path | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml`, read by `agentic pr-wait` |
| The issue's second *Done when* item, the count in the pull request body; *Operational impact* holds it, and the body's first part is written after the verdict | `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md` *Operational impact* | the orchestrator, then the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2.py -q -p no:xdist -s` in `<clone>`, two probes with no assertion, the runner's first call there, which built the clone's virtual environment | 2 passed. A clone that committed a file of its own, and one that merged a branch of its own, each ran `close-row` to exit 0, the command run once, and a cell naming the checkout's HEAD `d4d553710f98…` while the clone stood at `759a9b1412ae…` and at a merge commit |
| Finding 1's `cat-file` addition applied to `close_row.py` through `Edit`, an assertion of exit 1 and no run added to both probes, then `bin/test tests/skills/test_tmp_round2.py tests/skills/test_close_row.py -q -p no:xdist`, then the file restored and `git status --porcelain` showing only the probe files | 57 passed: both probes refused, and every case of `test_close_row.py` passed with the addition |
| `bin/test tests/skills/test_tmp_round2_rerun.py -q -p no:xdist -s` in `<clone>`, round 1's two executed probes written again from its rows | 2 passed. A run from a scratch clone one commit behind exited 1 with "whose HEAD names `8b7a81c…` while the work item's HEAD names `bd39bef…`" and the memo unchanged. `` recorded in `GAPS.md` `` gave the refusal "`GAPS.md` is the memo's own path", with `GAPS.md` a file on macOS |
| `bin/test tests/skills/test_tmp_round2_after.py -q -p no:xdist -s` in `<clone>`, a run of `git ... commit --allow-empty` from a clone at the checkout's HEAD | 1 passed with no assertion: exit 0, the cell naming `6c57de18…`, the clone's HEAD before the run, while the clone stood at `065f4ee9…` after it |
