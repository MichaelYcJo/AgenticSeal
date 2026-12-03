# Review round 1: 1796263783-the-settle-reads-earlier-roots-and-squash-routes

```iadd
target: d6828c098 against origin/release/next
```

The round reviewed the branch from the merge base `1ce7000ec` to `d6828c098`. It read the frame as folded at `d6828c098`, both phase records, `gaps.md` and `changelog.md` whole. No earlier round exists, so no fact is carried and each verdict below is this round's own. The probes and the real-path runs ran in a `git clone --no-local` of this repository at `d6828c098` and in a `git clone --no-local` of Owlery checked out detached at `33f57033`, both in the round's scratch directory.

## Findings

### 1. A commit that adds a file under a project's own `<top>/threads/<x>/` is read as a work item's commit, so the listing drops it

```iadd
severity: should
kind: unforeseen defect
location: `skills/settle/scripts/no_item_commits.py:45`, `skills/settle/scripts/no_item_commits.py:97-111`, `skills/settle/scripts/settle.py:1262`, `tests/skills/test_no_item_commits.py:123-135`
evidence: executed `bin/test tests/skills/test_tmp_threads_dir.py -q` (probe, two cases red); executed `git grep -n -F 're.escape(WORK_ITEMS)}/' d6828c098 -- skills lib` and `git grep -n -F 're.escape(_WORK_ITEMS)}/' d6828c098 -- skills lib`; read `skills/implement/SKILL.md:423`, `tests/skills/test_no_item_commits.py:111-121`
```

Why it matters: the section exists so that a settling session sees every released `direct` change a squash took. `ITEM_FILE_RE` at `skills/settle/scripts/no_item_commits.py:45` is `[^/]+/threads/[^/]+/.+`, so any file at any depth under a top-level directory's `threads/<x>/` counts as a work item's file. The `<x>` part takes any name. A project that keeps its own code at a path such as `src/threads/pool/worker.c` has each commit that adds a file there treated as a work item's commit. Such a commit leaves the listing without a line saying so, which is the failure #1732 reports for the grep. The same pattern drives `first_adding` (`no_item_commits.py:102-111`). On a first settle with no removing commit, the range then opens after the oldest such commit, and the commits made before the repository adopted the plugin are listed. The second bound of `frame/plan.md` *Alternatives considered* row 12 exists to stop that.

The probe `test_tmp_threads_dir.py` showed both in a real history:

- After a settle commit, a commit adding `src/threads/pool/worker.c` was not listed. Only the other `direct` commit was.
- With `src/threads/pool/worker.c` added before the first work item, `listing(..., None, ...)` listed the pre-plugin commit `pre-plugin: other` beside `direct`.

The case `Test_adds_an_item_file::test_accepts_a_file_inside_a_work_item_under_any_root_name` pins the breadth with `x/threads/1-a/f\ng.md`. It holds `<name>` free, and nothing holds `<id>` to a work item's id.

The frame does not foresee this. *Scope* item 4 and *Alternatives considered* row 8 say `<name>/threads/<id>/`, where `<id>` is a work item's id. Row 1's failure scenario weighs an unrelated directory only for the deletions, where the cost was "no row is printed for it". Phase 2 made the newest removing commit the listing's lower end, so the same class now costs more on that side too. A project's own `src/threads/x/frame/plan.md`, deleted after the last settle, matches `removed_plan_re` at `skills/settle/scripts/settle.py:1262`. Its commit becomes `removing[0]`, and every `direct` commit before it falls out of the range.

`skills/implement/SKILL.md:423` gives a work item's directory as `<unix-epoch-seconds>-<slug>`. Every id added under a `threads` directory in this repository's history and in Owlery's has that shape: a `git log --diff-filter=A --name-only` of each, filtered for an id not opening with digits and a dash, printed none. Holding `<id>` to that shape keeps every work item and drops a project directory such as `pool` or `posix`. This fix needs no fold, because the frame's `<id>` already names a work item's id. It narrows the class and does not close it: a project directory named like `1-x` under a top-level `threads/` still matches, and the grounds say so.

The listing of the class was made from the two regexes that read a path under `<name>/threads/` with `<name>` free, found by the two `git grep` commands on the `evidence:` line. It printed `settle.py:1262` and `no_item_commits.py:45`. That search is a sample under contract rules 12 and 19, since a regex spelt another way escapes it. The docstrings at `no_item_commits.py:11-13` and `settle.py:1257-1261` and the bullets of `skills/settle/SKILL.md` say `<id>`, and stay true once `<id>` is held to the shape.

```python
# skills/settle/scripts/no_item_commits.py:43-45
# A path of a file inside a work item's directory, `<id>` being
# `<unix-epoch-seconds>-<slug>` (`skills/implement/SKILL.md`), under a records
# root of any name; a path with a newline in it is read the same way.
ITEM_FILE_RE = re.compile(
    rf"[^/]+/{re.escape(_WORK_ITEMS)}/[0-9]+-[^/]+/.+", re.DOTALL
)

# skills/settle/scripts/settle.py, removed_plan_re
    return re.compile(
        rf"[^/]+/{re.escape(WORK_ITEMS)}/([0-9]+-[^/]+)/{re.escape(PLAN)}"
    )

# tests/skills/test_no_item_commits.py, the refusals of Test_adds_an_item_file
            "src/threads/pool/worker.c",
```

The fix pass also owes a `tests/skills/test_settle.py` case for the deletions' side: a deleted `src/threads/pool/frame/plan.md` that is no removing commit. The case is seen red with the id shape taken back out of `removed_plan_re`. Any existing case whose fixture puts a work item under an id that does not open with digits and a dash is read against the new pattern.

```iadd
verdict: fixed 45e5bbc03
answer: Applied the paste-ready fix in the fix pass's own reading: `[0-9]+-[^/]+` in `ITEM_FILE_RE` and in `removed_plan_re`, each the literal, since a shared name would be a unit the frame does not hold. The class was listed by `git grep -n -F 're.escape(WORK_ITEMS)}/' HEAD -- skills lib` and `git grep -n -F 're.escape(_WORK_ITEMS)}/' HEAD -- skills lib`, which print `skills/settle/scripts/settle.py:1264` and `skills/settle/scripts/no_item_commits.py:48`, both fixed; a regex spelt another way escapes that search, so it is a sample, and the part it did not reach is `CITATION_RE` at `skills/settle/scripts/settle.py:1796`, which already holds `\d{6,}`, and the globs of `skills/settle/scripts/rule_changes.py#pending` and `lib/` readers, which run under a marked root's own `threads/` and read no free first directory. Cases: `Test_adds_an_item_file` gained the refusal `src/threads/pool/worker.c`, `Test_first_adding::test_refuses_a_projects_own_threads_directory_as_the_first_item` holds the range of a first settle, and `Test_report::test_a_projects_own_threads_directory_is_no_removed_work_item` in `tests/skills/test_settle.py` holds the deletions' side; all three were red against the code before the fix (executed: `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q` with `skills/` stashed, 3 failed, 231 passed) and pass after (234 passed). No fixture of either file used an id outside the shape. No mutation run was made: the change narrows a literal pattern, and each narrowing is held by the refusals named. Where it stops: a project directory named like `1-x` under a top-level `threads/` still reads as a work item, as the finding said. `frame/plan.md` *Alternatives considered* row 1's risk cell, which describes the regex's reach as any `<id>`, and the `<id>` of `frame/design.md` *Scope* item 4 stand to be read as a work item's id by the frame's owner; the pass edits no frame file. A fix no finding names, in the same commits, is the Windows leg of run 47022415623: `test_refuses_a_path_that_opens_like_a_commit_header` now skips where the machine cannot hold the path, recorded in `gaps.md` `## Not done`, and the changelog fragment gained one sentence. The read of the range: at commit 45e5bbc03, `bin/agentic range --from d6828c098 --out <scratch>/range2.txt --fix-pass agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes` printed `wrote: ... 446 lines` and `bytes: 51051 in the file, 46150 in its hunks, 4691 in its records`; the pass read the hunks of `skills/settle/scripts/no_item_commits.py` and `skills/settle/scripts/settle.py` and `gaps.md` whole at HEAD, and the pass did not read the hunks of the test files and of the orchestrator's two record commits line by line after the commit that made them; it read those by `git diff --stat` and `git grep -n -E '/Users/' -- agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes`, which printed nothing.
```

## Confirmations

What matched: H1 of `frame/design.md` *Data & interfaces*. `removing_commits(root, ref, present)` at `skills/settle/scripts/settle.py:1309-1317` returns full hashes, newest first, before the window. It returns `[]` where nothing was removed and raises `RuntimeError` with what git said, read and executed by `test_removing_commits_lists_each_newest_first_and_none_where_none_removed`. The handover says the reading of removed plans takes its removing commits from it. `earlier_judgments` calls `deleted_plans` and `removed_by` (`settle.py:1386-1391`), which are the two calls `removing_commits`' body makes and nothing more, so the two cannot differ at this target. The round reads that as the handover's meaning kept. A later edit that filters inside `removing_commits` alone would split them. Phase 1 claimed this same composition, and the code shows it.

What matched: *Scope* items 1 and 2 and rows S1 to S7. `removed_plan_re` frees the first directory. `deleted_plans` reads each work item once, by id, at its newest deletion. `adding_plans` keys the oldest add by id (`settle.py:1255-1347`, read). The phase 1 cases ran green (executed: `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q`, 231 passed). The rows S5 and S7 cases of `8e07c2625` stand, changed only where `adding_commits` became `adding_plans` in a monkeypatch and in two docstrings.

What matched: phase 1's runs on the real path. Executed at `d6828c098`: `bin/agentic settle --all-earlier --released-at HEAD` at the clone's top exits 0 and prints 555 lines holding `^:seal/threads/` and none holding `^:iadd/threads/`. In the Owlery clone at `33f57033`, the same command exits 0 and prints 252 such lines. Both match the counts phase 1 claimed.

What matched: *Scope* items 4 to 6 and rows S8 to S17, apart from finding 1. The listing reads `--no-merges --no-renames --name-status` with no `--diff-filter`, keeps only status `A`, and reads trailers through `%(trailers:key=IADD-Routing,key=Seal-Routing,unfold,separator=%x1e)`. `carried` follows S10's rule on mixed trailers (`no_item_commits.py:61-155`, read). `no_item_listing` prints the opening line only with a listed commit and always prints the no-start line, as the fold of S13, S16 and rows 19 to 21 states (`settle.py:1449-1473`, read). Local mode is skipped at `settle.py:1648`. The narrow runs of phase 2's *Verified by* cell passed (executed: the two `bin/test` commands, 231 and 39 passed, and `bin/agentic layout --check` exited 0 with 0 refused).

What matched: phase 2's runs on the real path. Executed at `d6828c098`: `bin/agentic settle --released-at HEAD` at the clone's top exits 0 and the section prints nine lines, `0a3c5fa2` first, with `d7b7d9c9` carrying `IADD-Routing: no work item`. In the Owlery clone at `33f57033` it prints `0c559d50`, `d475473f`, `84985880` and `18282b4f` and no other line, with and without `--all-earlier`. Afterwards the clone's `git status --short` printed nothing.

What matched: phase 2 claimed it showed each new case of `no_item_commits.py` red by `agentic mutate` and not against an absent module. Contract rule 15 accepts a case shown red with only its guard removed. Two parts of that claim were left unmapped to a case, and this round re-ran them. A wider `ITEM_FILE_RE` (`threads[^/]*/` and a trailing `.*`) turned the `agentory/threads/1-a/` and `agentory/threadsx/1-a/routing.md` refusals red. A `log_of` that tests for a header before it consumes a path turned `test_refuses_a_path_that_opens_like_a_commit_header` red (executed, *Probes*). The two survivors `gaps.md` `## Not done` calls equivalent read as equivalent. With `[^/]*`, the pattern differs only on a path that opens with `/`, and git lists none. A looser header pattern meets only status fields and the empty field between commits, and neither opens with U+0001, because a path field is consumed before any header test.

What matched: S16's clause that `--apply` and `--draft` print none of the section has no case. Phase 2 removed its case in `4f31d3b3a` because no guard stands that removing would turn it red, as contract rule 15 has it. `apply` and `draft` (`settle.py:2074`, `settle.py:1997`) read no `no_item`, and `report` is the section's one writer (`settle.py:1963-1970`, read). The promise is kept by structure, and a case written for it would pin nothing, so the round opens no finding.

What matched: the orchestrator handed the round S13's *Verifiable how* cell, which names only `tests/skills/test_no_item_commits.py`. That file holds S13's range cases, `test_accepts_a_ref_with_no_removing_commit` and `test_refuses_a_ref_with_no_commit_to_start_from`. The printed lines are held by S13-labelled cases of `tests/skills/test_settle.py`. The cell is incomplete and not contradicted: a reader who opens the named file finds S13's cases there. So it is no `acted-on record` finding.

What matched: `## Rule changes` holds one `change` on `docs/running/what-a-script-gates.md` *The checks*. Its `from` stands at that file's line 102 (executed: `grep -n -F` of the `from` text). The diff edits no file under `docs/` (executed: `git diff --stat 1ce7000ec..HEAD`). `chain_check.py --worktree` printed no notice at `frame/design.md`. The `to` says "add no file under a records root's `threads/`". After finding 1's fix the code reads the work item's id under any top-level name, and the summary still serves the row's reader, so it is no finding.

What matched: both rows of `frame/design.md` `## Removes`. Step 5 of `skills/settle/SKILL.md` no longer has the two `git log --grep` instructions on the trailer, and it keeps the `--grep` on a short hash. Executed: `test_step_5_sends_the_session_to_the_section_for_the_released_routes`, inside the 39 passed. `## Removes` and *Operational impact* were also read against `CONTRIBUTING.md` *What a change to a gate must carry* and `.github/PULL_REQUEST_TEMPLATE.md`. The dry run gates nothing and puts no question to a person, and *Operational impact* says no check reads it. So the prompt budget and failure direction that bullet asks of a gate change are not owed here.

What matched: *Scope* item 4's placement. The listing's logic stands in `skills/settle/scripts/no_item_commits.py`. `settle.py#no_item_listing` passes in `removing_commits`' first hash and picks which of the section's lines to print, which is the wiring *Scope* item 5 gives `settle.py`.

What matched: `no_item_listing` calls `removing_commits` again. Phase 2 claims `lib/gitcmd.py#one_run` answers the repeated `git log` once. `gitcmd.git` keys its answers by root and arguments inside a run (`lib/gitcmd.py:271-310`, read), and `main` enters `one_run` at `settle.py:2219-2220`.

The new tests were read against their groups. The `tests/skills/test_settle.py` cases for S8, S10 and S13 to S16 hold the printed section and the wiring to `removing_commits`, and the `Test_listing` cases hold the range. Neither group repeats what the other covers.

The `first_adding` log is unfiltered over the whole ref. On this repository's 674 non-merge commits it printed 1982678 bytes in 0.06 seconds, against 749278 bytes for a `--diff-filter=A --name-only` form (executed). `first_adding` needs no commit that adds nothing, so a filtered log would serve it. It runs only on a settle with no removing commit, and the cost is weighed here and is no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over HEAD: the full suite, the repository-wide lint and the format check. The suite is `unverified` in this round. | `agentory/config.json` `Broad gate` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The `tests` run 47022415623, dispatched at `fb4284abd`, on Linux and Windows | the run | the orchestrator |
| Whether every git the plugin supports, from 2.30, reads `%(trailers:key=...,key=...,unfold,separator=...)` and `%cs` as this machine's 2.50.1 does. A git that printed the placeholder literally would make `carried` read every commit as naming a work item and list none. | `skills/settle/scripts/no_item_commits.py:53-57` | the orchestrator, from the CI runs' git versions |

When the finding above is closed, what comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_threads_dir.py -q`, in the clone at `d6828c098` | two cases red. A commit adding `src/threads/pool/worker.c` after the settle commit is not listed. With that file added before the first work item, `pre-plugin: other` is listed beside `direct`. |
| `bin/test tests/skills/test_no_item_commits.py -q -k Test_adds_an_item_file`, with `ITEM_FILE_RE` widened to `threads[^/]*/[^/]+/.*` | 2 failed, 8 passed: the refusals of `agentory/threads/1-a/` and `agentory/threadsx/1-a/routing.md` are red. The module was put back after the run. |
| `bin/test tests/skills/test_no_item_commits.py -q -k Test_log_of`, with `log_of` testing for a header before it consumes a path | 1 failed, 2 passed: `test_refuses_a_path_that_opens_like_a_commit_header` is red. The module was put back after the run. |
| `bin/agentic settle --released-at HEAD` and `--all-earlier --released-at HEAD`, at the clone's top and in the Owlery clone at `33f57033` | all four exit 0, with the lines and counts *Confirmations* gives |
