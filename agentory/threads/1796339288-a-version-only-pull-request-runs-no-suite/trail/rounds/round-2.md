# Review round 2: 1796339288-a-version-only-pull-request-runs-no-suite

```iadd
target: 0e08b4835, fixes 6f32a59a8..0e08b4835
```

This is a verifying round. It answers the four findings of round 1, each closed `fixed 2eed31f65`, over the diff of the fix range `6f32a59a8..0e08b4835`: round 1's record (`358dba8ff`), the fix (`2eed31f65`) and the close blocks (`0e08b4835`). The range holds no merge of the base. The fix changes `CONTRIBUTING.md`, `tests/github/test_version_only.py`, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` and, of the work item's records, `gaps.md`. The round worked in a `git clone --no-local` of the worktree checked out at `0e08b4835`. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md` whole at the target, and the issue with `gh issue view 1822`. No `agentory/parity.json` is declared, and `agentory/config.json` names English for the record language and holds no `File length` key.

Carried from round 1, not re-established: the base `origin/release/next` and the merge base `f8d890656`, where the new job and the conditions stand in `.github/workflows/test.yml` (lines 42-75 and 264-266), and that `tests/text/test_ci_gives_the_checks_what_they_need.py` pins those conditions. Every verdict below is this round's own.

The round stayed inside the fix diff for the code it reviewed. To find what the fix's edits to `CONTRIBUTING.md` could break, it ran every test module that names that file. That run met a defect that phase 1 wrote and round 1 did not read, which finding 1 reports.

## Findings

### 1. A line of `CONTRIBUTING.md` *Running the checks* is 111 columns, and the suite's wrap case for that file fails

```iadd
severity: must
kind: unforeseen defect
location: `CONTRIBUTING.md:182`
evidence: executed `bin/test tests/behaviour/test_docs_line_wrap.py tests/skills/test_test_layout.py tests/test_censuses.py tests/behaviour/test_this_repository_passes_its_own_checks.py -q` at `0e08b4835` (1 failed, 378 passed: "CONTRIBUTING.md:182 is 111 columns (limit 88)"); `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` at `6f32a59a8` (1 failed, 53 passed, the same line at 180) and at `f8d890656` (54 passed); `git blame -L182,182 CONTRIBUTING.md` (`113f3d3aa`)
```

Why it matters: `tests/behaviour/test_docs_line_wrap.py` lists `CONTRIBUTING.md` among the files whose prose it holds to 88 columns. Line 182 reads "saves the union to the cache under a key starting `test-durations-`, and each Windows shard restores the newest", which is 111 columns. Phase 1's commit `113f3d3aa`, "wrap the rest of the sentences the version-only change rewrote", wrote that line while rewrapping the paragraph that *Scope* item 4 of `frame/design.md` rewrote ("Every `tests` run that runs the Windows leg measures it"). The case passes at the merge base and fails at round 1's target and at this round's target. The fix pass did not cause it: its two added lines at 27-28 only moved the long line from 180 to 182. Round 1 ran four modules, and none of them was the wrap case. The broad gate's `uv run --no-project tests/run_tests.py -q` runs the case, so the orchestrator's broad run refuses this tree.

The class is every line over the limit in a file the case covers that this branch changed. The case reports every such line in its file, and at the target the run over the whole module printed this one line alone, so the list is whole for the class.

The fix rewraps lines 181 to 183 and changes no word:

```markdown
run that is no pull request's, a push to `main` among them, the job also
saves the union to the cache under a key starting `test-durations-`, and
each Windows shard restores the newest such key before it divides.
`.gitignore` names `.test_durations`, so
a restored or downloaded copy is never committed. Where no cache matches,
```

The fix pass reads it red to green with `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist`.

```iadd
verdict: fixed 353c1c4fa
answer: The orchestrator applied the record's snippet as written: lines 181 to 183 of `CONTRIBUTING.md` are rewrapped and no word changed. `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` was red at 0e08b4835 as the record's evidence shows and gave 54 passed at 353c1c4fa. The class is whole: the record's run over the whole module printed this one line alone, and the fix touches no other file. No `regression:` or `reopens:` line, as the finding states it was not a fix pass's.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the rows of `gaps.md` `## Not verified` now name runs that can answer them. The *Done when* 1 row (`gaps.md:8`) no longer claims S11. A new row (`gaps.md:9`) sends S11 to the first `tests` run, after this item merges, of a pull request into the release branch that opened before the merge, which is the run S11's own cell in `frame/design.md` names. The `permissions` and `fetch-depth` row (`gaps.md:11`) names the run of *Done when* 1, the one real-path run whose payload counts one changed file, so the only one on which `version-only` (`test.yml:44`) runs. The diff rewords rows in place and adds one; no row left the memo. The row's phrase "the one run of the three" counts the *Done when* runs while the memo now holds four real-path rows. The row names its run outright, so its reader acts rightly, and the round opens no finding on the count. The finding was no race and no replaced mechanism, and its block holds no `recurs:` line, so the close owes none of the lists `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names. Read.

```iadd
confirms: round-1#2
```
What holds: `tests/github/test_version_only.py` now holds `Test_is_version_only` (line 75), `Test_changed_paths` (line 96) and `Test_main` (line 114), each with `test_accepts_` and `test_refuses_` cases, and its first line says "one class per public function". `bin/agentic layout --check` exits 0 and prints no line for `.github/scripts/version_only.py`, where round 1 printed three. `bin/agentic layout --pairs tests/github/test_version_only.py` prints 0 pairs, so no class owes a pair's reason in its docstring. The close's `answer:` reports a mutation run with 0 survivors. The round re-ran each of its three mutants by hand: the default base `HEAD` and the default base `HEAD^2` each fail `Test_main.test_accepts_the_first_parent_of_the_merge_ref_as_the_default_base`. Dropping `--no-renames` fails `Test_changed_paths.test_accepts_a_rename_as_both_its_paths` and `Test_main.test_refuses_a_rename_to_the_version_file`. Two class docstrings say less exactly what their cases hold. The docstring of `Test_main` (lines 115-117) speaks of "the refusing case", which differs by a base git cannot read, while the class holds six `test_refuses_` cases. The docstring of `Test_changed_paths` (lines 97-98) says its two cases differ by the base they name, while the accepting case is a rename. These are the docstrings of cases that the next person to edit the file reads, and no party reads them at a step, so the round opens no finding on them (`skills/code-review/SKILL.md` *The record*). Executed and read.

```iadd
confirms: round-1#3
```
What holds: `test_a_merge_ref_whose_branch_holds_more_is_no_skip` is gone from the tree (`git grep` prints it only in `round-1.md`). The docstring at `tests/github/test_version_only.py:18-21` names the classes, and lines 29-32 say that only the merge-ref case whose branch moves the version alone failed against a default base of `HEAD`, which the round's re-run of round 1's probe confirms: with the default set to `HEAD`, and again to `HEAD^2`, the one remaining merge-ref case fails. The sentence of `trail/phases/phase-1.md` that says "Two cases now merge a branch with `--no-ff` and run with no option", where one case does at the target, stays as it reads, and that is right. A fix pass writes no phase record (`skills/implement/fix-pass.md` *A fix pass appends close blocks and writes no phase record*). A phase record's account of the build is no record a later step acts on, so its wording grounds no finding (`skills/code-review/SKILL.md` *What a round does not review*). Round 1 already said the fix owed it nothing. Executed and read.

```iadd
confirms: round-1#4
```
What holds: `CONTRIBUTING.md:27-28` now reads "The one pull request into `release/next` that runs no suite is the maintainer's that moves the version alone (*Running the checks*)". That agrees with `test.yml`: `version-only` runs only on a pull request into a branch under `release/` whose payload counts one changed file (line 44), and `pytest` runs unless it reported a skip (line 75). It agrees with *Running the checks* at `CONTRIBUTING.md:144-156` too. A settle that moves the version together with other paths runs every leg, and the sentence's "alone" keeps that case out. The durations case is now named `test_the_durations_job_needs_pytest_and_runs_where_pytest_ran_unless_cancelled` (`tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py:214`). The finding's two commands, re-run at the target: `git grep -n "runs_unless_cancelled"` prints lines of `round-1.md` alone; `git grep -n -F "Every push to an open pull request into"` prints `CONTRIBUTING.md:25`, whose next sentences now state the one exception. A search in other words, `git grep -n -i -E "runs? the (whole )?suite|the suite runs|every pull request into .release"` outside the work items, printed no other line that says a pull request into a release branch always runs the suite. That search is a sample, since a statement in yet other words escapes it. No test pins the new sentence of `CONTRIBUTING.md`, and none is owed. The fact it states, which pull request runs no `pytest` leg, is pinned where it is decided, by the conditions `tests/text/test_ci_gives_the_checks_what_they_need.py:388` and `:444` hold. A case that held this sentence would pin its wording, which `docs/running/what-a-script-gates.md` *The checks* says goes. Executed and read.

What matched: the new and renamed cases of the fix diff, read against their groups. `Test_changed_paths.test_accepts_a_rename_as_both_its_paths` holds the rename away from the version file as two paths, which no other case holds: `Test_main.test_refuses_a_rename_from_the_version_file` answers `skip=false` with or without `--no-renames`, and the probe above shows the new case is the one that fails. `Test_changed_paths.test_refuses_a_base_git_cannot_read` is the one case of `changed_paths`' failure in its own class. Executed.

What matched: the frame against the issue. The issue's *Asked* and its three *Done when* items are S1, S2 and S4 of `frame/design.md`, and *Scope* item 2 asks the comment in `test.yml` that says why such a pull request runs no suite and which run reads its tree, which `test.yml:25-32` holds. The fix range changes no frame file. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub Actions runs `pytest` after a skipped or failed `needs:` job under `!cancelled()` (G7), whether the `pull_request` payload carries `changed_files` (G6), and each run of `gaps.md` `## Not verified` | `.github/workflows/test.yml:44`, `.github/workflows/test.yml:75`, `gaps.md:7-11` | The orchestrator, from the runs `gaps.md` names, as `frame/questions.md` Q1's default (a) times them |
| The broad gate at the target: the full suite, the repository-wide lint and the format check. The round ran the modules that name `CONTRIBUTING.md` and the modules the fix touched, and leaves the suite `unverified`. Finding 1 says the suite fails until it is fixed | the tree at `0e08b4835` | The orchestrator's broad run, after its runs on the real path, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* orders them |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_version_only.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/behaviour/test_every_run_step_runs_through_the_stop.py -q` at `0e08b4835` | exit 0; 49 passed, 1 skipped |
| `bin/test tests/github/test_version_only.py -q -p no:xdist` with `version_only.py`'s `--base` default edited to `HEAD` in the clone | exit 1; 1 failed (`Test_main::test_accepts_the_first_parent_of_the_merge_ref_as_the_default_base`), 17 passed |
| the same with the default edited to `HEAD^2` | exit 1; the same case failed, 17 passed |
| the same with the default restored and `--no-renames` removed | exit 1; 2 failed (`Test_changed_paths::test_accepts_a_rename_as_both_its_paths`, `Test_main::test_refuses_a_rename_to_the_version_file`), 16 passed; restored after, `git status --short` empty |
| `bin/agentic layout --check` and `bin/agentic layout --pairs tests/github/test_version_only.py` | exit 0, no line for `version_only.py`; 0 pairs |
| `bin/test $(cat modules.txt) -q`, the list being `git grep -l -F 'CONTRIBUTING' -- 'tests/*.py'` (29 modules) | exit 1; 1 failed, 1374 passed; the failure is finding 1's |
| `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` at `6f32a59a8` and at `f8d890656` | exit 1 at `6f32a59a8` (`CONTRIBUTING.md:180 is 111 columns`); exit 0 at `f8d890656`, 54 passed |
| `uvx ruff check` and `uvx ruff format --check` on the two test files the fix changed | exit 0 each |
