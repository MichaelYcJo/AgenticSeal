# Review round 2: 1796769425-a-late-question-holds-no-agentic-run

```iadd
target: 4eb2d624b, fixes e5b2402bd..4eb2d624b
```

This round does two things. It answers the three closes of round 1, whose fixes are `896723787` and `0bb11c482` and the fold `5316de896`. It also gives phase 3 its first reading: the build `c40e1e37a`, the reflow `f14f08dab`, the Status commits `882950195` and `c44d1cfbd`, and the fold `909984036`. The range holds two merges of the base, `baed3772c` (#1875, #1862, #1902) and `4eb2d624b` (#1864). So the round read it as `skills/code-review/merge-round.md` states: the branch's own commits through `git log --no-merges -p e5b2402bd..4eb2d624b ^origin/release/next`, and each merge's resolution through `git show --remerge-diff`, which printed no path for either merge. The work item's diff and its records were then held against the merged tree.

Carried from round 1 as coordinates only: where H1 to H4, the `chosen` rows A1 to A20 and the two phases' code stand. The round did not re-review phase 1 and phase 2 code outside the fix diff, and it carries no verdict on them. Every verdict below was reached this round.

## Findings

### 1. The plan template still offers the commit at which another item was read, against phase 3's new checklist item

```iadd
severity: should
kind: frame gap
location: `templates/records/sdd-plan.md:27`, `skills/implement/framing.md:253-262`
evidence: executed `git grep -n -I -e "commit it was read at" -e "date or the commit" -e "or the commit it" -e "commit at which" -- . ':!agentory/threads'` and `grep -n -i "commit" templates/records/sdd-design.md templates/records/sdd-plan.md templates/records/sdd-questions.md`; read `templates/records/sdd-plan.md:25-27`, `skills/implement/framing.md:253-262`, `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:34`, `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:52`
```

Why it matters: phase 3 adds the item **A commit the work item's own branch does not hold.** to the framer's checklist at `skills/implement/framing.md:253-262`. A frame names such a commit only where a `main` or release ref holds it, and otherwise states the date of the read or cites the issue. The framer fills `frame/plan.md` *Overlap with the release* from the placeholder at `templates/records/sdd-plan.md:27`. That placeholder still says: "What another item has branched, framed or merged is stated with the date or the commit it was read at". For an item that has only branched or framed, the commit it was read at stands on that item's branch alone. That is the case the new item forbids. G19 at `frame/design.md:34` names *Overlap with the release* as where this frame's own branch-only commits stood bare. *Scope* item 13 at `frame/design.md:52` calls S17's sentence the prevention home of that problem. But the template the framer writes that section from offers the commit with no condition. A framer that follows the template names the commit, and no check catches it: `tests/text/test_a_cited_commit_outlives_the_squash.py` reads no commit named bare under `agentory/`.

The `git grep` printed this template line and the new item's line, and nothing else outside the work item's records. The `grep` over the three frame templates printed only `The tree as read at <commit>`, which names a commit the release ref holds, and this line. The search is a sample on its words, since a sentence that offers the commit in other words escapes it.

The frame places S17 in `skills/implement/framing.md` alone (*Scope* item 13, S17, A24). It neither decides nor leaves the template's placeholder. The build left the placeholder as it stood. The reader that breaks is a framer filling *Overlap with the release* from the template.

```text
The choice the frame leaves open: whether the placeholder of
`templates/records/sdd-plan.md` *Overlap with the release* keeps offering
"the commit it was read at" for what another item has branched or framed,
or carries the condition of the checklist item **A commit the work item's
own branch does not hold.**, by citing that item or by stating that only a
commit a `main` or release ref holds is named, and the date of the read
otherwise. Where the template changes, the frame also says which case pins
the placeholder's new sentence, since no case reads it now.
```

```iadd
verdict: fixed 1f8754276
answer: Built Scope item 14 and S18 as the fold 6e6bd6f27 states them, not from the finding's paste. The cell of `templates/records/sdd-plan.md` *Overlap with the release* now says another item's branch, framing or merge is stated with the date it was read at, as contract rule 19 states, and a commit is named beside the date only as the item **A commit the work item's own branch does not hold.** of `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words* allows; it keeps each other sentence. The case `test_the_plan_templates_overlap_cell_offers_a_commit_only_as_the_checklist_item_allows` in `tests/text/test_a_frame_names_what_the_build_fills.py` reads the cell, asserts the date sentence, the citation and that the old offer `or the commit it was read at` is absent, and finds the cited lead as an item of the checklist through `_item`. Seen red by restoring only the template from HEAD before the fix with the cases kept (contract rule 15 and 22): 1 failed, on `assert 'is stated with the date it was read at, as contract rule 19 states' in '<each other open work item ...'`, the guard it names. `git grep -n -I -e "or the commit it was read at" -e "a Verified by cell or a handover states" -- . ':!agentory/threads/*/trail'` after the last fix commit prints the frame's G20 and a judgment row of `plan.md`, which quote the old offer as what they replace, and the case's absence assertion; none states it as the template's text. The changelog fragment bullet and the `framing.md` process row now say the cell changes. Plan row 3's Status cell names 1f8754276, the commit that builds the item. Narrow set at 74e9f74eb: `bin/test tests/text tests/behaviour tests/skills -q` gave 4383 passed, 23 skipped, 1 warning (`skills/code-review/SKILL.md:397`, a file the branch does not change); ruff check and format --check clean on the test file. Account of the read: `bin/agentic range agentory/threads/1796769425-a-late-question-holds-no-agentic-run --from 4eb2d624b --out <scratch>/crafter-3/range3.txt --fix-pass` printed `range: 4eb2d624bf9f646f2bef757d4cb7c4febe258b78..74e9f74eb661551d3199db5fe83b06b8f934e5fa`, `bound: 40 lines; ...`, and the file is 482 lines; read lines 1 to 20 and 286 to 482, which hold the changelog, `framing.md`, template and test hunks and `gaps.md` and `changelog.md` whole; not read lines 21 to 285, the frame hunks of the fold and `round-2.md`, which the verifying round reads. No frame statement is contradicted by HEAD in what the builder writes. No mutant run: the fix changes text and a case. The part the `git grep` sample did not reach is a sentence that offers the commit in other words, which no search finds.
```

### 2. The new checklist item's way of finding a number skips the row where a longer limit is chosen

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/framing.md:242-252`, `tests/text/test_a_frame_names_what_the_build_fills.py:185-206`
evidence: executed `git grep -n -F "a *Verified by* cell or a handover states" -- .`; read `skills/implement/framing.md:184-195`, `skills/implement/framing.md:242-252`, `agents/framer.md:215-222`, `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:85`
```

Why it matters: S15 at `frame/design.md:85` holds the item to "where a frame sets a number from runs or measurements". The checklist's opening at `skills/implement/framing.md:184-195` has the first sentence of each item say what meeting the fact is and how the framer finds out. The build wrote the finding method as "found by reading each number that *Scope*, a *Verified by* cell or a handover states". The frame does not word the method, so the round judges it as the build's text. A framer that follows it reads three places and no other. The place a number like this is most often set is a row of *Alternatives considered*. `agents/framer.md:215-222`, the rule this item cites, says that a fix that is "a wait, a retry, a longer limit or a rerun has a row of *Alternatives considered*". It says that row is `chosen` only where the producer stands outside the repository. That is the timeout a host's limit bounds, set in a `chosen` row, which the method does not read. A *Delivers* cell of *Phases* is another place a number can stand.

The `git grep` printed the method's one line, `skills/implement/framing.md:245`. The changelog fragment and the case state no method, so the fix covers only the item and the case. The search is a sample on the method's words.

```markdown
- **A number set from runs, and the limits outside the repository.** Met
  where the frame sets a number from runs or measurements, such as a count
  of shards, a count of parallel jobs or a timeout, and found by reading
  each number the frame states, in *Scope*, a handover, a row of
  *Alternatives considered* and a cell of *Phases* among other places, and
  asking what it was set from. `## Grounding` names each limit outside the
  repository that bounds the number, such as a hosted runner's jobs at once
  or a service's quota, with the read that gave the limit, or labels the
  limit `unverified` and names who answers it. What stands outside the
  repository is stated by `agents/framer.md` *A fix of a symptom is framed
  only after what produces the symptom is named*, which this item cites and
  gives no definition of its own.
```

```python
# tests/text/test_a_frame_names_what_the_build_fills.py, in
# `test_a_number_set_from_runs_names_the_limits_outside_the_repository`,
# after the assertion on "sets a number from runs or measurements"
    assert "found by reading each number the frame states" in item
    assert "a row of *Alternatives considered*" in item
```

The item's lead stays on one line of the file, since `_item` counts `- **<lead>**` in the unflattened text. The two new assertions are shown red against the item as it stands at the target, as contract rule 15 states.

```iadd
verdict: fixed 1f8754276
answer: Applied the finding's item text as pasted, after reading it against the frame and the file: S15 words no finding method, the lead stays on one line, and the text holds no count or universal contract rule 19 refuses. The item now reads "found by reading each number the frame states, in *Scope*, a handover, a row of *Alternatives considered* and a cell of *Phases* among other places". The two assertions went into `test_a_number_set_from_runs_names_the_limits_outside_the_repository`. Seen red by restoring `skills/implement/framing.md` to HEAD with the cases kept: 2 failed together with finding 1's case restored too, the first on `assert 'found by reading each number the frame states' in 'Met where the frame sets a number ...'`, the guard it names. The changelog fragment bullet states the method. The narrow set, the read of the range and the `git grep` sample are in the answer to finding 1.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `Test__others::test_refuses_the_marked_session_where_the_root_is_under_the_common_git_directory` at `tests/hooks/test_ask_under_automation.py:538` runs both hooks' commands with the root under `.git/agentory` and none in the tree. It asserts that the refusal names the item, its branch and the linked worktree. `test_a_spawn_marks_where_the_root_is_under_the_common_git_directory` at `tests/hooks/test_spawn_marks_orchestrator.py:86` asserts the mark itself, which `marked` does not. The class is the two conditions S1's preamble names, the root in the tree and the root under the common git directory. Each hook now holds both by a case. Neither unit is a race and neither replaced a mechanism. Round 1's `evidence: executed` grep, run again at the target, prints both new fixtures. The cases ran green, executed. The `seen red` claim, a mutant reading only `<top>/agentory` in the spawn hook, is read and holds: with no mark, `_others` returns nothing, so `refused` meets an empty output.

```iadd
confirms: round-1#2
```
What holds: `_reason` at `hooks/ask-under-automation.py:286-297` now says that a call answers for the checked-out work item and, for a session that has spawned one of the plugin's agents, for a work item of another worktree whose `routing.md` the orchestrator answered. The pin `opened` at `tests/hooks/test_ask_under_automation.py:166` and the module docstring at `tests/hooks/test_ask_under_automation.py:14-17` say the same. The class is each statement that a call answers for no other worktree's work item. Round 1's `git grep -n -F "for no other worktree's"`, run again, printed nothing. A wider `git grep` on "no other worktree", "other worktree's", "answers for the work" and "answers for the worktree" printed `lib/routing.py:449`, `lib/session_mark.py:9`, `hooks/ask-under-automation.py:39-61` and the hook's sentence. Each of those states the session's reading beside the worktree's, so it holds. The changelog sentence at `changelog.md:3` states the new refusal text. The hook docstring's account of the commands the session's reading starts, at `hooks/ask-under-automation.py:116-122`, matches `lib/optin.py#repo_root` and `#git_common_dir`. All executed or read.

```iadd
confirms: round-1#3
```
What holds: the third `to` of `## Rule changes` at `frame/design.md:114` now says that a refusal made for another work item names each line of that `routing.md` that opens with `Answered`, holds `orchestrator` in any case and is not the answer line, and names nothing for an answer line written twice. `lib/routing.py#orchestrator_lines` at `lib/routing.py:146-165` puts a doubled exact line in `exact` and never in `near`. `lib/worktree_runs.py#other_runs` adds `near` to `unread` only where `exact != 1`. So a doubled line is read as no answer and is named nowhere. Round 1's `git grep -n -F "names such a line" -- .` now prints only round 1's own record. A search for "twice" beside "answer" or "orchestrator" over the README editions, `CONTRIBUTING.md`, `SECURITY.md`, `hooks/`, the two modules and `skills/implement/orchestration.md` printed nothing. Executed and read.

What matched: phase 3 builds S15 and S17 as items of the checklist at `skills/implement/framing.md:242-262`. S15's item cites `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named*, which #1875's merge put at `agents/framer.md:189`. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads that citation green at the target. S17's item names `git for-each-ref --format='%(refname)' --contains <commit>`. It speaks of a `main` or release ref, which agrees with `REACHING` in `tests/text/test_a_cited_commit_outlives_the_squash.py:50-55`. The two cases at `tests/text/test_a_frame_names_what_the_build_fills.py:185-229` each find their item by its lead. With the item absent, `_item`'s `body.count(marker) == 1` fails. So the `seen red` claim of `trail/phases/phase-3.md` holds by reading. Executed, 405 passed, and read.

What matched: the `left to the build` rows phase 3 used. The row at `frame/plan.md:52` lets S17 stand as an item of its own, and the build made it one. The fold's row at `frame/plan.md:53` leaves the lead to the build and says a lead does not wrap. That holds, since `_item` counts the marker in the unflattened section. `f14f08dab` reflows the item's lines and changes no word. The Judgments row at `frame/plan.md:97` quotes S15's lead as it stands at the target. Read.

What matched: the records phase 3 changed. `gaps.md` gains the row of a framer acting on the two items, which no `Verified by` cell gives to a later act, so it is disclosure the round does not weigh. The `## Not done` item that said phase 3 was not built left, since it is a `## Not done` prose item and not a `## Not verified` row, and phase 3 is built. `changelog.md` gains the bullet on the two items and the process rows for phases 2 and 3, and each matches the text at its coordinate. The plan's Status cell for phase 3 names `f14f08dab`, which HEAD descends from. Read.

What matched: this work's sentences beside the merged base. #1864 rewrote the **Planning** bullet, the table row *`crafter` building with no frame* and *What the answer writes* in `skills/implement/orchestration.md`, and a docstring of `lib/routing.py#parse`. This work's paragraph on the hook in *What the answer writes*, at `skills/implement/orchestration.md:578-586`, and its paragraph **After the batch, no question for the person holds an `agentic` run.**, at `skills/implement/orchestration.md:853-874`, stand in other paragraphs. Neither contradicts them. The paragraph **Work whose done is a person's eye is not routed through review rounds** still stands above it, at line 733. The answer line H2 reads is still spelt `Answered <date> by <who>, before the first edit.` at `templates/records/sdd-routing.md:13`. `tests/behaviour/test_waiver_decided_at_start.py` holds this work's S13 and S14 cases and #1864's cases, and all ran green. #1875's step 4 of *Order of work* in `skills/implement/framing.md` and #1862's new step 4 in `agents/proofer.md` change nothing this work states. Executed and read.

Three texts the round does not weigh as findings. The case `test_reads_nothing_where_git_cannot_list_the_worktrees` at `tests/hooks/test_ask_under_automation.py:712` is named for git listing no worktree, but its docstring and its body now hold a listed worktree whose directory is gone. The hook docstring at `hooks/ask-under-automation.py:116-122` leaves out the second `own_declarations` call that `_others` starts for a marked session, and the `repo_root` call that `lib/worktree_runs.py#other_runs` starts. The first row of `gaps.md` `## Not verified`, at `gaps.md:7`, reads "at that first spawn: it of a plugin agent it lists". That is garbled, but its reader can still tell the act and the party.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The harness firing the `Agent` entry and writing the mark in a real session, and the same session's late call then refused | `gaps.md` `## Not verified`, first row | the orchestrator of the run that loads the release carrying this work |
| A framer acting on the two checklist items of phase 3 | `gaps.md` `## Not verified`, the row on phase 3's items | the orchestrator, at the first frame it spawns under the release carrying this work |
| The new hooks, modules and cases on Linux and Windows | `.github/workflows/test.yml` | the pull request's CI |
| The suite over the whole tree, the repository-wide lint and the typecheck: `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, at the broad gate (contract rule 2) |

## Probes

| Command | Result |
|---|---|
| `bin/test` over `tests/text/test_a_frame_names_what_the_build_fills.py`, `tests/text/test_a_cited_commit_outlives_the_squash.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/hooks/test_ask_under_automation.py`, `tests/hooks/test_spawn_marks_orchestrator.py`, `tests/hooks/test_core_start.py`, `tests/lib/test_worktree_runs.py`, `tests/lib/test_session_mark.py`, `tests/lib/test_routing.py`, `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` with `-q`, in the worktree at `4eb2d624b` | exit 0, 405 passed, 1 warning: `skills/code-review/SKILL.md:397` read as a contract citation in a spelling the citation check does not read, a file this branch does not change |
| `uvx ruff check` and `uvx ruff format --check` over `hooks/ask-under-automation.py`, `tests/hooks/test_ask_under_automation.py`, `tests/hooks/test_spawn_marks_orchestrator.py`, `tests/text/test_a_frame_names_what_the_build_fills.py` | exit 0 for each |
| `git show --ignore-submodules=none --remerge-diff --format='== %h' baed3772c 4eb2d624b` | each merge printed its header line and no path |
