# Review round 2: 1797678600-suite-long-cases-split

```aicd
target: 79935227a, fixes 94b778b6e..79935227a
```

This is a verifying round. It reviewed the diff of the last fixes, `94b778b6e..79935227a`: commits `4498b12e9` and `ca6894cb1`, and the record commit `79935227a`. The spawn prompt named the target as `79935227a against 111cd3fa6`. This record writes the form `agents/proofer.md` *A verifying round answers the closed findings* gives a verifying round, and the reviewed commit is the same. Code outside the fix diff was not reviewed again, and no verdict of round 1 on it was carried. Round 1's coordinates were carried: the probe file it names in its `## Probes`, written again from that file, and where `_ancestry`, `_commits` and the reader of the suite's git listings stand. In this record, `<clone>` is a `git clone --no-local` of the repository, checked out at `79935227a` in this round's scratch directory, with the worktree's `.venv` copied in as contract rule 22 states. No file of that `.venv` names the worktree's path. The work item has no `frame/design.md` and no `frame/questions.md`.

## Findings

This round found no defect.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `_commits` (`lib/record_history.py:126`) sends each name to `cat-file --batch-check` as `<name>^{}`. That peel gives git no hint about the kind of object, so an abbreviation that a commit shares with another object resolves to none, as `merge-base --is-ancestor` refuses it. Finding 1's `evidence:` probe was run again in `<clone>` (executed). `merge-base --is-ancestor` exited 128 with `short object ID cda2 is ambiguous`, and `_holds` and `_ancestry` both answered false, with `unheld` 0. A second probe compared `_ancestry` with `_holds` on every pair over names this fix decides, and no pair differed (executed). The names were an abbreviation that a commit shares with a blob, with a tree and with an annotated tag object; the full id of a tree and of a blob; an annotated tag of a tree; a tag of a tag of a commit; a lightweight tag of a blob; and an abbreviation shared with a blob under `core.disambiguate=commit`, which both readings resolve to the commit. The new case `Test__ancestry::test_refuses_an_abbreviation_merge_base_reads_as_ambiguous` (`tests/lib/test_record_history.py:259`) fails with `^{commit}` restored. It fails at its second assertion, the line of `_ancestry` (executed, `## Probes`). This round judged that the fix replaces no mechanism, as `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* defines one. The unit still decides from one `cat-file --batch-check` and the same type check of its output. Only the peel that git applies to each name changed. So the close owed no list of what the replaced code handled. The probe walked the kinds of name that list would hold. The finding is no race and holds no `recurs:` line, and the close names no mutation run of the fix. The edited statements, "at most three" in `_ancestry`'s docstring (`lib/record_history.py:147`), in `gaps.md` *Scope confirmation* and in the `changelog.md` entry, hold at the target.

```aicd
confirms: round-1#2
```
What holds: the key at `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py:66` names `tests/behaviour/test_every_tracked_file_meets_every_census.py#swept`, the scope that lists the tracked files. The file gave 9 passed in `<clone>` at the target (executed). Finding 2's `evidence:` search, `git grep -n -F 'test_every_file_no_module_file_declares_meets_every_census' 79935227a`, prints the case's definition at `tests/behaviour/test_every_tracked_file_meets_every_census.py:62` and lines of round 1's record, and no key (executed). The class is the reader's own: `test_no_scope_in_the_suite_lists_paths_from_git_without_a_guard` lists every scope of the suite that derives a path list from git. With `on_disk` taken out of `swept`, that case failed and named `#swept` (executed, `## Probes`).

What matched: the fix diff does what the issue's second item asks of it. The one reading now answers each pair "with the answers `merge-base --is-ancestor` gives", including an ambiguous abbreviation, which it did not do at `94b778b6e`. Both probes ran in `<clone>` (executed, `## Probes`).

What matched: what worked before the fixes still works. No pair differed between `_ancestry` and `_holds` over round 1's criss-cross history with two merge bases, its annotated tag, branch, `HEAD~1`, seven-digit abbreviation, orphan commit and unresolved name. Where no name resolves, the reading still asks `cat-file --batch-check` and `rev-list --parents` and answers each pair false (executed).

What matched: the tests protect the seams the fix diff touches. One seam is the name `_commits` hands git, and one break of it ran: `^{}` turned back to `^{commit}`. The other seam is the key the reader of the suite's git listings holds for `swept`, broken by taking `on_disk` out of `swept`. A case failed on each break (executed, `## Probes`). The new case is the only case of `Test__ancestry` that builds an ambiguous abbreviation, and `agentic layout --pairs` names no pair for `tests/lib/test_record_history.py` (executed).

A gap that no frame fact names: since the peel no longer limits `cat-file`'s answer to commits, the check `fields[1] == "commit"` (`lib/record_history.py:136`) is now what keeps a name of a tree or a blob out of the reading. With that check removed, every case of `tests/lib/test_record_history.py` and the round's probe still passed (executed). By reading, a non-commit id reaches `merge-base --octopus` or `rev-list`. A refusal there sends every pair to `_holds`, so the answers stay the same, and only the count of git commands for such a name grows. No record names a tree or a blob as its commit.

## Nits

| What differs | Location |
|---|---|
| The rewritten sentence still states how another work item of the release is routed: "#2033, a measurement routed `direct`". That is a state outside this branch, which contract rule 19 asks to be named by role, or read through the file that holds it where a reader needs it. | `agentory/threads/1797678600-suite-long-cases-split/routing.md` *Why this way* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at the commit the inspection reads. This round ran the narrow files its probes and breaks name and no suite, so the suite stays `unverified`. | `agentory/threads/1797678600-suite-long-cases-split/gaps.md` *Not verified* | the orchestrator |
| The suite's real, user and sys time and its slowest-30 table before and after the change on one machine, which the issue's *Done when* asks of the pull request body. This includes the issue's third item: whether the other cases over 15 s spend their time on the same cause, which `gaps.md` *Scope confirmation* says none does. This round measured no time. | `agentory/threads/1797678600-suite-long-cases-split/gaps.md` *Not verified* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `uv run --no-project tests/run_tests.py tests/lib/test_tmp_ancestry_probe.py tests/lib/test_tmp_peel_probe.py -p no:xdist -q -s` in `<clone>` at `79935227a`. The first file is round 1's probe, written again. The second compares `_ancestry` with `_holds` on every pair over the names of the first confirmation. | 6 passed. Round 1's ambiguous case: `merge-base --is-ancestor` exit 128 (`short object ID cda2 is ambiguous`), `_holds` false, `_ancestry` false, `unheld` 0. With no name resolving: `cat-file --batch-check` exit 0, `rev-list --parents` exit 129. The second file printed no differing pair for each of its three cases, and `unheld` None under `core.disambiguate=commit` |
| `uv run --no-project tests/run_tests.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -p no:xdist -q` in `<clone>` at `79935227a` | 9 passed |
| The same, with `swept` in `tests/behaviour/test_every_tracked_file_meets_every_census.py` listing the files without `on_disk`, edited in `<clone>` and restored after | 1 failed, 8 passed: `test_no_scope_in_the_suite_lists_paths_from_git_without_a_guard`, "`#swept` derives a path list and no longer applies `on_disk`" |
| `uv run --no-project tests/run_tests.py tests/lib/test_record_history.py -p no:xdist -q` in `<clone>`, with `_commits` sending `^{commit}` in place of `^{}`, edited and restored after | 1 failed, 20 passed: `Test__ancestry::test_refuses_an_abbreviation_merge_base_reads_as_ambiguous`, at its assertion on `_ancestry` |
| `uv run --no-project tests/run_tests.py tests/lib/test_record_history.py tests/lib/test_tmp_peel_probe.py -p no:xdist -q -s` in `<clone>`, with `and fields[1] == "commit"` taken out of `_commits`, edited and restored after | 24 passed: no case failed, and no pair differed |
