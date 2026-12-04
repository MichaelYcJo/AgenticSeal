# Review round 3: 1796339293-every-committed-screenshot-has-its-link

```iadd
target: 8792a0fcd, fixes 193f36450..8792a0fcd
```

This is a verifying round over the commits after round 2's target,
`193f36450`, read in a `git clone --no-local` of the branch worktree. The
range holds `36114fb19`, a merge of the base `6d16eb692`, so the round
reviewed as `skills/code-review/merge-round.md` states. The branch's own
commits, which `git log --ignore-submodules=none --no-merges -p
193f36450..8792a0fcd ^6d16eb692` prints, are `97d5e70d7` (round 2's
record), `1f97edf70` (`README.ko.md` and its pin in
`tests/text/test_the_rules_have_one_owner.py`), `996b2a15d` (round 2's
close), `5d19746d9` (`pr.md`), `0c2b14585` (`trail/gate.md`), `abff2be61`
(`inspection.md`), `4bb258c13` and `8792a0fcd` (both
`tests/lib/test_screenshots.py`). The merge's resolution is empty:
`git show --remerge-diff --ignore-submodules=none --name-only 36114fb19`
printed no path. Of the text the merge brought in, the round read the
paragraphs of `CONTRIBUTING.md` and the jobs of `.github/workflows/test.yml`
that #1822 changed. They matter here because `gaps.md` `## Not verified`
row 2 hands this work's Windows run to the pull request's CI legs. They add
a `version-only` job that skips the suite only on a pull request that moves
the version alone, so this pull request's legs still run. The merged tree
contradicts nothing in this work item's records.

The round read `routing.md`, `frame/design.md`, `frame/plan.md`,
`frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`,
`trail/rounds/round-1.md` and `trail/rounds/round-2.md` whole at the
target, and `pr.md` and `inspection.md`. Carried from earlier rounds and
not established again, since no commit of the range changes the units they
describe: Owlery's link grammar (G7), the fetch of a blob at a squashed
commit (G15), the #518 and #537 runs on the real path, and H1 to H5 as
built in `lib/screenshots.py` and `pr_body.py`. Re-established here: which
mutants of `lib/screenshots.py` the five rewritten cases fail against, the
pin of round 2's finding, why the Windows leg failed at `4bb258c13`, and
whether `8792a0fcd` removes that cause.

The account of the two test commits was read as claims. `4bb258c13`'s
message claims the cases put the names into git's index "so `ls-tree` and
`git log` read the same names on every platform". The Windows leg of run
47236497699, at `4bb258c13`, contradicted that. The same five cases failed
there with `CalledProcessError` at `git ... update-index --add --cacheinfo`,
and groups 2 to 4 and the ubuntu leg passed. `8792a0fcd`, which the
orchestrator made after that run, claims Git for Windows refuses such a
name into the index while `core.protectNTFS` is on. The round reached the
same cause independently in git's source before it read that commit (see
*Confirmations*), and the commit removes it. Its Windows result is not in
yet, so it stands in *Not judged*. The claim that the assertions are
unchanged holds: the two commits change only the lines that build each
case's repository, `run`, which gains `stdin`, and the new helpers.

## Findings

None at the target.

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `README.ko.md:316-318` now says the inspector checks that the
body is "`pr.md`, 기록의 원문, 그리고 작업 항목이 커밋한 스크린샷마다 하나씩
단 링크 그대로인지", which is the record's snippet as written. The rest of
line 318 stands as it was. The pin at
`tests/text/test_the_rules_have_one_owner.py:2373` reads the new words.
With the old sentence put back in the clone, the case failed at that
assertion. At the target it passes. `git grep -n -E "기록의 원문|records'
own text|records' text" -- README.md README.ko.md` prints `README.md:315`
and `README.ko.md:316`, and both state the links, so the READMEs hold no
third statement of the old sentence. The fix changes README prose and one
test's expected words, and no format another program reads. Executed and
read.

What matched: why the Windows leg failed at `4bb258c13`, and that
`8792a0fcd` removes that cause. Read in git's source at `v2.47.0`:
`update-index --cacheinfo` calls `add_cacheinfo`. That function refuses a
path `verify_path` rejects (`builtin/update-index.c:427-428`), and the
command then dies (`:831`). On a Windows build, `verify_path` calls
`is_valid_win32_path` (`read-cache.c:984`, `compat/mingw.h:493`). That
function returns 0 for a segment holding `:`, `<`, `>`, `"`, `|`, `?`,
`*` or a control character, and for a reserved name, unless
`protect_ntfs` is off (`compat/mingw.c:2863-2985`, the test at
`:2868-2869`). `protect_ntfs` defaults to 1 (`environment.c:97-100`), and
`core.protectntfs` sets it (`config.c:1665-1667`). On macOS and Linux,
`is_valid_path` is 1 (`git-compat-util.h:530-531`), which is why the runs
there passed. `8792a0fcd` has `track` run `git config core.protectNTFS
false` in the case's repository before `hash-object` and `update-index`.
That setting turns the check off for every git command in that throwaway
repository. The code under test runs only `ls-tree` and `git log`, and
neither calls `verify_path`, so the setting changes nothing it reads. The
new docstring states the cause as the source does. Whether `git commit` on
Windows accepts an index holding such a name with no file on disk is for
the next Windows leg to answer. Reading git's source, `git commit`
refreshes the index quietly and writes the tree from it without
`verify_path`. Read; and at `8792a0fcd` on macOS, the file passes (51
passed), executed.

What matched: on macOS, the five rewritten cases still hold their facts
and fail against the mutants they are written for. Each mutant was applied
alone with the `Edit` tool, and the file was restored after its run.
`Test_newest.test_refuses_to_read_a_path_as_a_pattern` fails alone with
`--literal-pathspecs` dropped from `newest`. It does so at `4bb258c13` and
again at `8792a0fcd`, so the new config line masks nothing.
`Test_links.test_accepts_one_line_for_each_file_in_the_form_owlery_reads`
fails alone with the link's path left unencoded. That case and
`Test_listed.test_accepts_a_path_with_a_space_a_bracket_and_a_name_outside_ascii`
fail together, and no other case fails, with `listed` decoding git's paths
as Latin-1 instead of UTF-8.
`Test_listed.test_refuses_to_read_the_items_directory_as_a_pattern` fails
alone against a `listed` that reads the whole tree and keeps the entries
`fnmatch` matches to `<item>/screenshots/*`. That mutant reads the item's
directory as a pattern. `Test_listed.test_refuses_to_read_a_path_as_a_pattern`
pins the listing of `a*.png` beside `a1.png` in git's order, as it did
before the rewrite. Executed.

What matched: the cases read the repository as the code sees it on a real
checkout, and they are no weaker. `listed` reads `git ls-tree -r -z HEAD`
and `newest` reads `git log`. Neither reads the disk on the path that
gives a listing (`lib/screenshots.py:93-109`, `:117-120`). The disk is read
only by `os.path.isdir(shots)`, where git cannot list, and that path gives
an empty list. Every rewritten case expects a list that holds entries, so
it fails on that path whatever stands on disk. A tree entry with no file
on disk is also the shape of a real Windows checkout of such a repository,
since git there refuses to write the file. The rewrite makes the cases
stronger against a listing read from the disk: the earlier cases passed
against one because the files stood there. In the item-directory case the
directory `x*` no longer exists on disk. `_top` takes the realpath of a
path that does not exist, which normalizes the path without raising.
`commit_staged` commits the index alone, and no rewritten case calls
`commit`, whose `add -A` would stage the removal. Read, and executed
through the mutants above.

What matched: no other name the file or the module writes is one Windows
refuses. The list was made from what produces the defect: every call of
`write`, `shot`, `track`, `symlink_or_skip`, `write_text` and `mkdir` in
`tests/lib/test_screenshots.py`, as a `grep -n -E` over the file printed
them. Only the five cases above hold `?` or `*`. No other name holds `<`,
`>`, `:`, `"`, `|`, a control character, a trailing space or period, or a
reserved name such as `CON`, `NUL` or `LPT1`. `lib/screenshots.py` writes
no file. The Windows legs of runs 47235652778 and 47236497699 agree:
groups 2 to 4 passed in each, and group 1 failed on these five cases
alone. Executed and read.

What matched: `run`'s new `stdin` passes `input=None` to every other
call, which is `subprocess.run`'s default. `uvx ruff check`, `uvx ruff
format --check` and `bin/agentic layout --check` pass on the file at the
target. Executed.

What comes due after this round: the pull request's next Windows group 1
leg, then the orchestrator's broad run, then the inspector's spawn. The
hygiene run 47236497716 at `4bb258c13` refuses the gate run and the
inspection as behind HEAD, and it refuses the body's inspection mark.
The cause is that a commit after both touched a path outside the records.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the five cases pass on Windows at `8792a0fcd`, including `git commit` on an index holding a `?` or `*` name with no file on disk | `tests/lib/test_screenshots.py:43-53` | the orchestrator, reading the pull request's `pytest (windows-latest, ...)` group 1 leg |
| The broad gate at the new HEAD: the full suite, the repository-wide lint and the format check | `gaps.md` `## Not verified`, row 1 | the orchestrator, by `agentic gate` |
| The inspection at the new HEAD, which `4bb258c13` lapsed | `inspection.md` | the inspector, spawned by the orchestrator after the broad run |
| Whether GitHub renders each `../blob/<commit>/<path>?raw=true` link as an image in the pull request body | `lib/screenshots.py:45` | the person reading the pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_screenshots.py -q` in the clone, at `4bb258c13` and at `8792a0fcd` | 51 passed at each |
| the same, `-p no:xdist`, with `--literal-pathspecs` dropped from `newest`, at `4bb258c13` and at `8792a0fcd` | 1 failed at each: `Test_newest::test_refuses_to_read_a_path_as_a_pattern` |
| the same at `4bb258c13` with `listed` decoding paths as Latin-1 | 2 failed: `Test_listed::test_accepts_a_path_with_a_space_a_bracket_and_a_name_outside_ascii`, `Test_links::test_accepts_one_line_for_each_file_in_the_form_owlery_reads` |
| the same at `4bb258c13` with the link's path left unencoded in `links` | 1 failed: `Test_links::test_accepts_one_line_for_each_file_in_the_form_owlery_reads` |
| the same at `4bb258c13` with `listed` reading the whole tree and keeping what `fnmatch` matches to `<item>/screenshots/*` | 1 failed: `Test_listed::test_refuses_to_read_the_items_directory_as_a_pattern` |
| the same at `4bb258c13` with `ls-tree`'s pathspec written as `:(glob)<item>/screenshots/**` | 12 failed, every case that expects entries; it shows nothing about the item-directory case, so the `fnmatch` mutant above replaced it |
| `bin/test tests/text/test_the_rules_have_one_owner.py -k test_the_readmes_do_not_have_the_proofer_read_pr_md`, at the target, then with `README.ko.md`'s old sentence put back | 1 passed; then 1 failed at the assertion on "본문이 `pr.md`, 기록의 원문, 그리고" |
| `git show --remerge-diff --ignore-submodules=none --name-only 36114fb19` | no path |
| `gh run view 47235652778 --log-failed` (the run before `4bb258c13`) | Windows group 1: 5 failed, 3068 passed, 33 skipped; the five cases fail with `OSError` on the disk write |
| `gh api repos/MichaelYcJo/AgenticSeal/actions/jobs/144716938258/logs` (run 47236497699, at `4bb258c13`) | the same five cases fail with `CalledProcessError` at `git ... update-index --add --cacheinfo`; groups 2 to 4 and the ubuntu leg pass |
| `uvx ruff check` and `uvx ruff format --check` on `tests/lib/test_screenshots.py` at `8792a0fcd`; `bin/agentic layout --check tests/lib/test_screenshots.py` | all checks passed; 1 file already formatted; 1 file read, 0 refused |
