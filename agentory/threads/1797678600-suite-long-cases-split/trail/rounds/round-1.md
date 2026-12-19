# Review round 1: 1797678600-suite-long-cases-split

```aicd
target: 94b778b6e against 111cd3fa6
```

This is the first round of the work item, so no fact was carried from an earlier round. The work item has no `frame/design.md`, so stage 2 held the build to the records it has, and each finding takes the kind `unforeseen defect` or `acted-on record`. In this record, `<clone>` is a `git clone --no-local` of the repository checked out at `94b778b6e` in this round's scratch directory, with the worktree's `.venv` copied in as contract rule 22 states. The phase record was judged as `94b778b6e` holds it. The branch's commit `4498b12e9` and the uncommitted edit to `trail/phases/phase-1.md` in the worktree came after this round's target, and this round reviewed neither, beyond what finding 2 says of `4498b12e9`.

## Findings

### 1. An abbreviation that names a commit and another object alike is read as the commit, where `merge-base --is-ancestor` refuses it as ambiguous

```aicd
severity: should
kind: unforeseen defect
location: `lib/record_history.py:123`, `tests/lib/test_record_history.py:230`
evidence: executed `uv run --no-project tests/run_tests.py tests/lib/test_tmp_ancestry_probe.py -p no:xdist -q -s` in `<clone>`, and `git grep -n -F -e 'is-ancestor' -e 'as `_holds`' 94b778b6e -- lib/record_history.py tests/lib/test_record_history.py agentory/threads/1797678600-suite-long-cases-split`
```

Why it matters: the issue asks that the module answer each pair "with the answers `merge-base --is-ancestor` gives", and `_ancestry`'s docstring (`lib/record_history.py:140`) says each pair is "answered as `_holds` answers it". `_commits` (`lib/record_history.py:123`) resolves each name as `<name>^{commit}`. git reads the `^{commit}` peel as a hint that the name is a commit, so an abbreviation shared by a commit and a blob or a tree resolves to the commit. `git merge-base --is-ancestor` resolves the name with no such hint, and it refuses the name as ambiguous. The probe built a repository whose first commit shares its first four hex digits with a blob. `git merge-base --is-ancestor <prefix> HEAD` exited 128 with `short object ID 5fe8 is ambiguous`, and `_holds` answered false. `_ancestry` answered true, and `unheld(top, [<prefix>])` returned None where the module at `111cd3fa6` returned 0. So `agentic path` and `agentic pr-body` now read such a record's commit as held by HEAD, while `skills/code-review/scripts/chain_check.py:1709`, which still calls `gitcmd.is_ancestor`, reads the same commit as not held. A short name that one object took when the record was written can become ambiguous later, when a new object takes the same prefix. Two commits sharing a prefix still resolve to none in both readings, and the probe found no other difference: over a criss-cross history with two merge bases, an annotated tag, a branch name, `HEAD~1`, a seven-digit abbreviation, an orphan commit and a name that resolves to nothing, no pair differed.

The `^{}` peel peels a tag as `merge-base` peels it and gives git no hint about the kind of object. With it, the probe and every case of `tests/lib/test_record_history.py` passed in `<clone>` (23 passed). The search on `evidence:` printed the statements of the equivalence: `lib/record_history.py:140`, `:152` and `:154`, the docstrings of the two cases at `tests/lib/test_record_history.py:232` and `:242`, and the `changelog.md` entry's words "as `merge-base --is-ancestor` would". The fix below makes each of them true, so none of them changes. The search is a sample under contract rules 12 and 19, since a statement of the fact in other words escapes it. No case builds an ambiguous abbreviation, so the case below is owed at `tests/lib/test_record_history.py`, in `Test__ancestry`.

```python
# lib/record_history.py, `_commits`: resolve each name as `merge-base` does
def _commits(top, names):
    """`{name: commit}` for each of NAMES, the full id of the commit git
    resolves it to in TOP, or None where it resolves to none, read in one
    `git cat-file --batch-check`; None where git gave no answer. A name is
    peeled with `^{}`, which hints no kind of object, so an abbreviation git
    reads as ambiguous resolves to none, as `merge-base --is-ancestor`
    refuses it, and a tag of a commit resolves to the commit."""
    given = "".join(f"{name}^{{}}\n" for name in names).encode("utf-8")
    # ...the rest of the function as it stands
```

```python
# tests/lib/test_record_history.py: `import hashlib` and `import itertools`
# at the top of the module, and this case in `Test__ancestry`
    def test_refuses_an_abbreviation_merge_base_reads_as_ambiguous(self, tmp_path):
        """#2034: an abbreviation that a commit and a blob share is held by
        nothing, as `git merge-base --is-ancestor` refuses it, and is not
        read as the commit."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "a\n")
        first = commit(repo, "first")
        write(repo, "a.txt", "b\n")
        head = commit(repo, "second")
        prefix = first[:4]
        for number in itertools.count():
            data = f"{number}\n".encode()
            found = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            if found.startswith(prefix):
                break
        write(repo, "blob.txt", data.decode())
        git(repo, "hash-object", "-w", "blob.txt")
        assert not HISTORY._holds(str(repo), prefix, head)
        assert not HISTORY._ancestry(str(repo), [prefix, head])(prefix, head)
        assert HISTORY.unheld(str(repo), [prefix]) == 0
```

```aicd
verdict: fixed ca6894cb1
answer: The orchestrator's own pass, `Implementation` being `the session`. `_commits` (`lib/record_history.py:119`) peels each name with `^{}`, as the finding's paste-ready fix gives, read against the issue's words "with the answers `merge-base --is-ancestor` gives" and `_ancestry`'s docstring; its docstring says why. The case `Test__ancestry::test_refuses_an_abbreviation_merge_base_reads_as_ambiguous` builds a blob sharing the first commit's four-digit prefix: with the fix `tests/lib/test_record_history.py` gives 21 passed, and with `^{commit}` restored the case fails alone (1 failed, 20 passed, executed). The `evidence:` search, run again at `ca6894cb1`, prints `lib/record_history.py:124`, `:143`, `:155`, `:157`, the three cases' docstrings at `tests/lib/test_record_history.py:235`, `:245`, `:261`, the `changelog.md` entry, a row of `frame/plan.md` *Judgments of the run* and two sentences of `trail/phases/phase-1.md`; each states the equivalence the fix makes true, so none changes. The round's confirmation that one reading takes two commands where one name or none resolves made "three" an upper bound: `_ancestry`'s docstring, `gaps.md` *Scope confirmation* and the `changelog.md` entry now say "at most three". The nit on `routing.md` *Why this way* is taken in the same commit: the sentence no longer states which item is framed or the merge order, and keeps why this item is built first.
```

### 2. The suite fails at the target: the reader of the suite's git listings still names the census case, whose listing moved to `swept`

```aicd
severity: must
kind: unforeseen defect
location: `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py:66`, `tests/behaviour/test_every_tracked_file_meets_every_census.py:32-36`
evidence: executed `uv run --no-project tests/run_tests.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -p no:xdist -q` in `<clone>`, and `git grep -n -F 'test_every_file_no_module_file_declares_meets_every_census' 94b778b6e`
```

Why it matters: `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py` names each scope of the suite that lists paths from git, keyed by file and scope, and fails on a scope it does not name or a named scope that lists nothing. The diff moved the census sweep's `git ls-files` call out of `test_every_file_no_module_file_declares_meets_every_census` into the new module-level function `swept` (`tests/behaviour/test_every_tracked_file_meets_every_census.py:36`), and left the key at `:66` naming the case. At `94b778b6e` four of its cases failed and five passed. `test_no_scope_in_the_suite_lists_paths_from_git_without_a_guard` named `#swept` as unaccounted for. `test_the_reader_finds_the_helpers_this_work_guarded` said the census case "is no longer read as deriving a path list from git". `test_a_test_module_the_tree_deleted_is_not_a_scope_somebody_removed` and `test_an_unguarded_scope_is_named_although_a_module_is_mid_edit` failed too. So the broad gate fails at the target. The search on `evidence:` lists every place that names the case by its function name, and only this key keys on it. `swept` still applies `on_disk`, so the key moves to `swept` and its comment holds as it reads. The branch's commit `4498b12e9`, made after this round's target, changes the key exactly so. This round did not review that commit, and a close naming it is the fix pass's.

```python
    # #942's sweep of every census over each tracked file no module file
    # declares. It judges what it finds, so it skips the missing half.
    "tests/behaviour/test_every_tracked_file_meets_every_census.py#swept": 1,
```

```aicd
verdict: fixed 4498b12e9
answer: The orchestrator's own pass. Commit `4498b12e9`, made after this round's target, moves the key at `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py:66` to `tests/behaviour/test_every_tracked_file_meets_every_census.py#swept`, the paste-ready fix's line; the file then gave 9 passed (executed, `.venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py`). The `evidence:` search, run again at `ca6894cb1`, prints the case's definition alone and no key naming it.
```

## Confirmations

What matched: the change does what the issue's first two items ask, read in the diff of `111cd3fa6..94b778b6e`. The census sweep is a case per swept file (`tests/behaviour/test_every_tracked_file_meets_every_census.py:61-66`), and the guard case fails where `git ls-files` lists nothing or where every listed file is declared (`:54-58`). Every tracked file on disk that no module file declares is still judged, the set the case at `111cd3fa6` judged. `lib/record_history.py#_ancestry` answers `ordered`, `follows`, `latest` and `unheld` from `cat-file --batch-check`, `merge-base --octopus` and `rev-list --parents`, at most three commands whatever the number of names. The case at `tests/lib/test_record_history.py:178` holds the count at three for nine names, and against the module at `111cd3fa6` it counts seventy-two calls of `gitcmd.git`, so it fails there (read).

What matched: the seams the diff touches hold under breaks this round ran in `<clone>`. The census guard failed with the listing emptied. `Test_unheld::test_refuses_a_commit_git_gave_no_answer_about`, whose injection point moved from `gitcmd.is_ancestor` to `gitcmd.git`, failed with the `except gitcmd.Failed` of `_holds` taken out, and again with that of `_ancestry` taken out (executed, `## Probes`).

The build's claims in `trail/phases/phase-1.md` were read against the code, and the mutants it names break the units it says they break. Two statements differ from what the round found without misleading a reader. `gaps.md` *Scope confirmation* says the reading takes three git commands, and `_ancestry`'s docstring says "Three commands read it". Where one name or no name resolves, the reading takes two: `cat-file --batch-check` and `rev-list --parents`. Where no name resolves, that `rev-list --parents` runs with no revision and exits 129, and the code reads no answer from it (probe). Each answer stays right, and the count is an upper bound.

## Nits

| What differs | Location |
|---|---|
| The sentence states which of the release's other items has been framed, and the order in which the release's items merge. Both are states outside the work item's branch, which contract rule 19 asks to be named by role, or read through the command that reads them when a reader needs the value. | `agentory/threads/1797678600-suite-long-cases-split/routing.md` *Why this way* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at the commit the inspection reads. Finding 2 names one file it fails at this round's target. | `agentory/threads/1797678600-suite-long-cases-split/gaps.md` *Not verified* | the orchestrator |
| The suite's real, user and sys time and its slowest-30 table before and after the change on one machine, which the issue's *Done when* asks of the pull request body, and with them the issue's third item: whether the other cases over 15 s spend their time in the same cause. This round measured no time. | `agentory/threads/1797678600-suite-long-cases-split/gaps.md` *Not verified* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `uv run --no-project tests/run_tests.py tests/lib/test_tmp_ancestry_probe.py -p no:xdist -q -s` in `<clone>` at `94b778b6e`, the probe comparing `_ancestry` with `_holds` on every pair of the names it built | 1 failed, 2 passed. No pair differed over a criss-cross history with two merge bases, an annotated tag, a branch, `HEAD~1`, a seven-digit abbreviation, an orphan commit and an unresolved name. The abbreviation `5fe8`, shared by a commit and a blob: `merge-base --is-ancestor` exited 128 (`short object ID 5fe8 is ambiguous`), `_holds` false, `_ancestry` true, `unheld` None. With no name resolving, the commands were `cat-file --batch-check` (exit 0) and `rev-list --parents` (exit 129) |
| The same probe with `tests/lib/test_record_history.py`, with `_commits` sending `^{}` in place of `^{commit}`, edited in `<clone>` and restored after | 23 passed |
| `uv run --no-project tests/run_tests.py tests/behaviour/test_every_tracked_file_meets_every_census.py -p no:xdist -q -rs` in `<clone>`, with `TRACKED, SWEPT = swept()` replaced by `TRACKED, SWEPT = [], []` and restored after | 1 failed, `test_git_lists_the_tracked_files_the_sweep_judges` at its first assertion; 1 skipped, the per-file case with an empty parameter set |
| `uv run --no-project tests/run_tests.py tests/lib/test_record_history.py -p no:xdist -q` in `<clone>`, with the `except gitcmd.Failed` of `_holds` made to catch nothing, restored after | 1 failed, `Test_unheld::test_refuses_a_commit_git_gave_no_answer_about`; 19 passed |
| The same, with the `except gitcmd.Failed` of `_ancestry` made to catch nothing, restored after | 1 failed, `Test_unheld::test_refuses_a_commit_git_gave_no_answer_about`; 19 passed |
| `uv run --no-project tests/run_tests.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -p no:xdist -q` in `<clone>` at `94b778b6e` | 4 failed, 5 passed, as finding 2 names them |
| `bin/agentic layout --check tests` in `<clone>` at `94b778b6e` | exit 0: 208 files read, 0 refused |
