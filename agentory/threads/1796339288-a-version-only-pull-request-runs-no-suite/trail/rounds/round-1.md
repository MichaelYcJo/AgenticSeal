# Review round 1: 1796339288-a-version-only-pull-request-runs-no-suite

```iadd
target: 6f32a59a8 against origin/release/next
```

The round reviewed the whole branch against `origin/release/next` at `f8d890656`, its merge base: routing (`3a52c5710`), the frame (`b4047db0c`), the orchestrator's reading row (`973500781`), phase 1 (`c99030fb4..113f3d3aa`) and its records (`6f32a59a8`). It worked in a `git clone --no-local` of the branch at `6f32a59a8`. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. No `agentory/parity.json` is declared, and `agentory/config.json` names English for the record language.

## Findings

### 1. Two rows of `gaps.md` send the orchestrator to a run that cannot answer them

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796339288-a-version-only-pull-request-runs-no-suite/gaps.md:8`, `agentory/threads/1796339288-a-version-only-pull-request-runs-no-suite/gaps.md:10`
evidence: read `.github/workflows/test.yml:42-56`, `agentory/threads/1796339288-a-version-only-pull-request-runs-no-suite/gaps.md:7-10`, `agentory/threads/1796339288-a-version-only-pull-request-runs-no-suite/frame/design.md:59`; executed `git diff --stat f8d890656..6f32a59a8` (14 paths)
```

Why it matters: the orchestrator closes each row of `## Not verified` from the run the row names (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*). Two rows name the wrong run.

- Row 4 (`gaps.md:10`) asks the orchestrator to read the `version-only` job's `permissions: contents: read` and `fetch-depth: 2` on a runner "from the run of *Done when* 2". That run is this item's own pull request. Row 1 (`gaps.md:7`) says the job is skipped there by its condition, and `test.yml:44` confirms it: the job runs only where the payload counts one changed file, and this pull request changes 14 paths. A skipped job checks nothing out and reads no token, so that run shows neither value. Of the three runs the rows name, only *Done when* 1, the version-move pull request, runs the job. An orchestrator acting on row 4 either closes it on a run that proved nothing, or finds it cannot close it and has no other run named.
- Row 2 (`gaps.md:8`) says the version-move pull request "also answers" *User scenarios & acceptance* S11. S11 (`frame/design.md:59`) is about a pull request into a release branch that opened before this work merged. The version-move pull request opens at the end of the release, after this item merges, so its run is no such run. An orchestrator acting on row 2 closes S11 without reading it. S11's own cell says "the orchestrator reads it on the next run of any such pull request". The pull requests of the release's other work items that are open when this item merges are such pull requests.

The fix rewords both rows in place and adds a row for S11, so no row leaves the memo.

```markdown
| *Done when* 1 on the real path: the release's version-move pull request into the release branch runs `lint`, `release` and `version-only`, and no `pytest` leg, no `durations` job and no failed job. Also answers `frame/design.md` G6, that the `pull_request` payload carries `changed_files`. | The orchestrator, same section |
| *User scenarios & acceptance* S11 on the real path: the first `tests` run, after this item merges, of a pull request into the release branch that opened before the merge lists the `version-only` job, skipped by its condition where the payload counts more than one changed file. Read with `gh pr checks <number>`. | The orchestrator, same section |
| The `version-only` job's `permissions: contents: read` and `fetch-depth: 2` on a runner: the cases drive the script over a local repository, and no case runs `actions/checkout` or a runner. | The orchestrator, from the run of *Done when* 1, the one run of the three on which `version-only` runs |
```

```iadd
verdict: fixed 2eed31f65
answer: Reworded the S11 mention out of the *Done when* 1 row, added the S11 row naming the first run after the merge of a pull request that opened before it, and pointed the `permissions` and `fetch-depth` row at the run of *Done when* 1, as the finding's rows read. `git grep -n -F "and S11" -- agentory/threads/1796339288-a-version-only-pull-request-runs-no-suite/gaps.md` prints none. `frame/design.md` S11 is unchanged. `trail/phases/phase-1.md` says its `gaps.md` rows name each run, and still reads true of what its rows named at the Status commit except that its last paragraph's reference to the rows is general; no sentence of it names the two reworded rows.
```

### 2. The new test file holds no class, while the test layout asks one class per public function, each with an accepting and a refusing case

```iadd
severity: should
kind: unforeseen defect
location: `tests/github/test_version_only.py:1`, `tests/github/test_version_only.py:72-196`
evidence: executed `bin/agentic layout --check` at `6f32a59a8` (exit 0; it printed `report: .github/scripts/version_only.py: function changed_paths has no class Test_changed_paths`, and the same line for `is_version_only` and `main`) and `grep -c '^class Test_' tests/github/*.py` (every other file under `tests/github/` holds one or more classes; `test_version_only.py` holds none); read `CONTRIBUTING.md:226-258`, `skills/verify/scripts/test_layout.py:28-45`
```

Why it matters: `CONTRIBUTING.md` *The test layout* (lines 238 to 242) says a file that declares `TARGET` "holds one class per public top-level function of the module, `Test_<name>`", and each class holds a `test_accepts_<what>` case and a `test_refuses_<what>` case. `tests/github/test_version_only.py` declares `TARGET = ".github/scripts/version_only.py"` and holds eleven module-level case functions and no class. Its own first line says "one class per function", which is not what the file does. `bin/agentic layout --check` refuses a class that lacks the pair, and only reports a function with no class (`skills/verify/scripts/test_layout.py:43-45`). So a file with no class escapes the refusal that a file with classes would meet. The next person to edit the module reads the classes and the pairs `bin/agentic layout --pairs` names in them, as the same section asks, and this file gives them neither. The other files of `tests/github/` follow the layout, so this file is the one that breaks it.

The layout's choice was the build's (`frame/plan.md` *Phases* names `bin/agentic layout --check` for the new file), so this finding stands on the repository's convention and on no frame sentence.

The fix sorts the cases into the three classes. The skeleton below shows the two classes whose cases call the function directly. `Test_main` takes the existing `drive(...)` cases: each case that reads the list and exits 0 becomes a `test_accepts_<what>` case, and the S6 case becomes `test_refuses_a_list_git_cannot_read`. After the move, `bin/agentic layout --pairs` is read for each class, and each pair it prints gets its reason in the class's docstring, as the section asks.

```python
class Test_is_version_only:
    """The judgment on a list, with no repository. Its cases differ by the
    list they pass."""

    def test_accepts_the_list_of_the_version_file_alone(self):
        assert vo.is_version_only([VERSION_FILE]) is True

    @pytest.mark.parametrize(
        "paths",
        [
            [],
            ["a.txt"],
            [VERSION_FILE, "a.txt"],
            [VERSION_FILE, VERSION_FILE],
            [VERSION_FILE.upper()],
        ],
    )
    def test_refuses_every_other_list(self, paths):
        assert vo.is_version_only(paths) is False


class Test_changed_paths:
    """The list of a diff in a real repository. Its cases differ by the base
    they name: a commit the repository holds, and a name it does not."""

    def test_accepts_a_rename_as_both_its_paths(self, tmp_path):
        repo, base = base_repo(tmp_path)
        git(repo, "mv", VERSION_FILE, "moved.json")
        commit_everything(repo, "rename away")
        assert sorted(vo.changed_paths(str(repo), base, "HEAD")) == sorted(
            [VERSION_FILE, "moved.json"]
        )

    def test_refuses_a_base_git_cannot_read(self, tmp_path):
        repo, _ = base_repo(tmp_path)
        # `vo.gitcmd` is the module the script loaded, so its `Failed` is the
        # class the script raises.
        with pytest.raises(vo.gitcmd.Failed):
            vo.changed_paths(str(repo), "no-such-ref", "HEAD")
```

```iadd
verdict: fixed 2eed31f65
answer: Sorted the cases into `Test_is_version_only`, `Test_changed_paths` and `Test_main`, each with `test_accepts_` and `test_refuses_` cases and a docstring naming the input its pair differs by. The finding's skeleton was applied as written for the first two classes, and `Test_main` takes the old `drive(...)` cases. `bin/agentic layout --check` reports no refusal and no `report:` line for the file. `bin/agentic layout --pairs tests/github/test_version_only.py` prints 0 pairs. The module-level `merged` helper was folded into its one case. Mutation after the move, `agentic mutate .github/scripts/version_only.py` with three mutants (`--no-renames` removed, default base `HEAD`, `VERSION_FILE in list(paths)`): 3 red, 0 survived.
```

### 3. A merge-ref case covers nothing its group does not, and the file's docstring says it was seen red against a mutant it passes

```iadd
severity: should
kind: unforeseen defect
location: `tests/github/test_version_only.py:152-163`, `tests/github/test_version_only.py:18-20`, `tests/github/test_version_only.py:28-29`
evidence: executed `bin/test tests/github/test_version_only.py -q -p no:xdist -k "merge_ref or default_base"` in the clone with `version_only.py`'s `--base` default set to `HEAD` (1 failed, 1 passed: `test_a_merge_ref_whose_branch_holds_more_is_no_skip` passed) and again with the default set to `HEAD^2` (the same case passed); read `tests/github/test_version_only.py:17-31`, `tests/github/test_version_only.py:130-163`
```

Why it matters: the file's docstring says "against a default base of `HEAD`, the two cases on a merge ref failed" (lines 28 to 29). The probe shows that only `test_the_default_base_is_the_first_parent_of_the_merge_ref` fails there. `test_a_merge_ref_whose_branch_holds_more_is_no_skip` passes, and it has to: the diff of `HEAD` to itself is empty, and an empty list is no skip, which is the `skip=false` the case asserts. With the default set to `HEAD^2`, the branch's tip, the list is the base's later change to `b.txt`, again no skip, and the case passes again. A merge-ref case whose answer is `skip=false` cannot fail against a wrong default base. What the case does hold, that the version file with another path is no skip, `test_the_version_file_with_another_path_is_no_skip` and the parametrized case already hold. So the case covers nothing its group does not, and the `seen red` claim on it is false. The phase record (`trail/phases/phase-1.md:15`) makes the same claim, "Two cases now merge a branch with `--no-ff` and run with no option", as the account of the mutant it says they kill. That record is no record a later step acts on, so the fix owes it nothing.

The docstring's line 18 says "Each case but the last drives `main` over a real `git` repository". The last case is `test_census`, and `test_only_the_one_path_list_is_a_skip` before it drives no repository, so that sentence is wrong too.

The fix removes the case and rewrites the two sentences. Where finding 2's classes are written first, the sentences name the classes instead.

```python
# delete test_a_merge_ref_whose_branch_holds_more_is_no_skip (lines 152-163)
```

```text
Each case that calls `main` or `changed_paths` builds a real `git`
repository in `tmp_path`, a base commit and a head commit, and a case of
`main` reads what the script wrote to the file `$GITHUB_OUTPUT` names.
...
against a default base of `HEAD`, the case on a merge ref whose branch moves
the version alone failed; a merge-ref case whose answer is `skip=false`
cannot fail there, since the diff of `HEAD` to itself is empty.
```

```iadd
verdict: fixed 2eed31f65
answer: Removed `test_a_merge_ref_whose_branch_holds_more_is_no_skip`, which cannot fail against a wrong default base, and rewrote the file's two sentences: the docstring now names the classes in place of 'each case but the last' and states that a merge-ref case answering `skip=false` cannot fail there. The sentence of `trail/phases/phase-1.md` that says two cases now merge a branch with `--no-ff` stays as it reads, since a phase record states its commit; at HEAD one case does, `Test_main.test_accepts_the_first_parent_of_the_merge_ref_as_the_default_base`.
```

### 4. Two statements of the old condition stand after the change: `CONTRIBUTING.md`'s promise for every push, and the `durations` case's name

```iadd
severity: should
kind: unforeseen defect
location: `CONTRIBUTING.md:25-26`, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py:214`
evidence: executed `git grep -n -F "Every push to an open pull request into" -- . ':!agentory/threads'` (printed `CONTRIBUTING.md:25`) and `git grep -n "runs_unless_cancelled" -- .` (printed the one `def` line, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py:214`) at `6f32a59a8`; read `CONTRIBUTING.md:18-40`, `.github/workflows/test.yml:73-75`, `.github/workflows/test.yml:264-266`
```

Why it matters: contract rule 19 asks a change to correct every statement of the fact it changes, in the same change. The build's census (`trail/phases/phase-1.md:17-22`, the list `frame/plan.md` L3 left to the build) searched for "on every run" and the change's names, and two statements in other words escaped it.

- `CONTRIBUTING.md:25-26` says "Every push to an open pull request into `release/next` runs the suite on Linux and Windows". After this change, a push to a pull request that changes `.claude-plugin/plugin.json` alone runs no `pytest` leg (`test.yml:75`). A contributor never opens such a pull request, since the same file forbids a contribution to touch that file. A maintainer or an orchestrator who reads this paragraph to learn what CI runs on the version-move pull request is told something wrong, and may wait for legs that will not start.
- The case that pins `durations`' condition is still named `test_the_durations_job_needs_pytest_and_runs_unless_cancelled`. Its assertion now pins `${{ !cancelled() && needs.pytest.result != 'skipped' }}` (`test.yml:266`), so the job also does not run where `pytest` was skipped. *Scope* item 3 asks that this case be rewritten to the new condition. Its assertion and docstring were rewritten, and its name was not.

The searches above are a sample (contract rules 12 and 19): a statement of the old condition in yet other words escapes them. Lines `CONTRIBUTING.md:38` and `.github/PULL_REQUEST_TEMPLATE.md:25` say that CI runs the rest "on Linux and Windows" for a contribution, which stays true, so the fix leaves them.

```markdown
**The contributor opens the pull request when the work is done, and opens it
ready.** Every push to an open pull request into `release/next` runs the
suite on Linux and Windows, and a branch with no pull request runs nothing.
The one pull request into `release/next` that runs no suite is the
maintainer's that moves the version alone (*Running the checks*).
macOS and Python 3.14 run on the release pull request into `main`.
```

```python
def test_the_durations_job_needs_pytest_and_runs_where_pytest_ran_unless_cancelled():
```

```iadd
verdict: fixed 2eed31f65
answer: `CONTRIBUTING.md` now says the one pull request into `release/next` that runs no suite is the maintainer's that moves the version alone, and the durations case is named `test_the_durations_job_needs_pytest_and_runs_where_pytest_ran_unless_cancelled`. The two commands of the finding's evidence run again after the fix: `git grep -n "runs_unless_cancelled" -- . ':!agentory/threads'` prints none; `git grep -n -F "Every push to an open pull request into" -- . ':!agentory/threads'` prints `CONTRIBUTING.md:25`, which stands because its next sentences now state the one exception. The searches are a sample.
```

## Confirmations

What matched: *Scope* item 1. `.github/scripts/version_only.py:56-66` lists the diff's paths with `git diff --name-only --no-renames -z` from `HEAD^1` to `HEAD` and reports a skip only for the list `[".claude-plugin/plugin.json"]`. A `gitcmd.Failed`, which covers both a non-zero exit (`Exited`) and a git that did not run (`Unrun`, `lib/gitcmd.py:206-208`), makes `main` print the line and return 2 with no output written (`version_only.py:76-79`). A `$GITHUB_OUTPUT` write that fails is printed and ignored (`lib/console.py:209-221`), which leaves the output empty and runs the legs. Read, and executed through the narrow run below.

What matched: *Scope* item 2 and S1 to S7, read against `.github/workflows/test.yml`. `version-only` (lines 42-56) runs only where `github.event_name == 'pull_request'`, the base starts with `release/` and `changed_files == 1`. `pytest` (lines 73-75) has `needs: version-only` and `!cancelled() && needs.version-only.outputs.skip != 'true'`, so an empty output from a skipped or failed job runs every leg. `durations` (lines 264-266) runs where `pytest` was not skipped. `lint`, `pytest-wide`, `release-report` (still `needs: [pytest, pytest-wide, durations]` with `!cancelled() && github.base_ref == 'main'`), the triggers and the concurrency group are unchanged in the diff. The comment beside the new job states the reason and which run reads the tree, and the comment over the `pytest` matrix states the new condition. The check name `version move only` stays outside the `pytest (...)` pattern `release_report.py` reads (G8). The new step runs through `lib/stop_commands.py` (G11).

What matched: *Scope* items 3 and 4. `tests/text/test_ci_gives_the_checks_what_they_need.py` pins `pytest`'s `if` and `needs`, and `version-only`'s `if`, output, name and step. `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` pins `durations`' new `if`, and its docstring sentence was rewritten. `CONTRIBUTING.md` *Running the checks* names the job and the new conditions, and `.github/scripts/durations_union.py`'s docstring was rewritten. Executed: the narrow run below passed. Finding 4 names the one statement these items left.

What matched: `frame/plan.md` A9. The crafter asked that someone weigh whether its verdict cell contradicts its approach cell. The approach cell says `durations` runs only where `pytest` ran, and `test.yml:266` does that. The verdict cell reads "chosen: left as `${{ !cancelled() }}`, it runs on a run whose legs were skipped and goes red with no part to union (G4)". In this table, every `chosen` cell gives its grounds after the colon (A1, A7 and A11 do too). The clause "left as `${{ !cancelled() }}`" is the condition under which `durations` would go red, which is the reason the approach is chosen. Read that way, the cell has one meaning and the target agrees with it. A reader who took "left as" for the decision would also have to read "goes red" as the chosen outcome, which no reader takes for a choice. So the round finds no defect in the row and no fold is owed. The phase record's sentence "The orchestrator folds it" is the crafter's request and binds nobody.

What matched: `frame/design.md` `## Rule changes`. Its `from` text matches `docs/releasing/release-checklist.md` *The release pull request* at the target, read at lines 157-162. `gaps.md` `## Not done` says the build does not edit the checklist, which is right: only the settle applies an operation.

What matched: `frame/design.md` `## Removes` and `frame/plan.md` *Operational impact*, read against `CONTRIBUTING.md` *What a change to a gate must carry* and `.github/PULL_REQUEST_TEMPLATE.md`. The failure direction, the prompt budget, the platforms not tested, what the job reads, and what it removes with its catch record and cost are each stated. The template asks nothing those sections do not answer.

What matched: `gaps.md` rows 1 and 3. On this item's own pull request the payload counts more than one changed file, so `version-only` is skipped and `pytest` runs only through `!cancelled()`, which is the run that answers G7. On the release pull request the base is `main`, so `version-only` is skipped by its condition and every leg runs.

What matched: the test file's other `seen red` claims, read against the code. A `git diff` without `--no-renames` lists only the new path of a rename onto the version file, which is a skip, so the rename-onto case fails there. An `is_version_only` that accepts any list holding the version file fails S2 and both rename cases. The round did not re-run the crafter's mutation run.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub Actions runs `pytest` after a skipped or failed `needs:` job under `!cancelled()` (G7), and whether the `pull_request` payload carries `changed_files` (G6), on a runner | `.github/workflows/test.yml:44`, `.github/workflows/test.yml:75` | The orchestrator, from the runs `gaps.md` `## Not verified` names |
| The full suite, the repository-wide lint and the typecheck. The round ran the touched case files and ruff on the touched Python files only, and leaves the suite `unverified` | the whole tree | The orchestrator's broad run, after its runs on the real path, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* orders them |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_version_only.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/behaviour/test_every_run_step_runs_through_the_stop.py -q` | 48 passed, 1 skipped |
| `bin/test tests/github/test_version_only.py -q -p no:xdist -k "merge_ref or default_base"` with `version_only.py`'s `--base` default edited to `HEAD` in the clone | 1 failed (`test_the_default_base_is_the_first_parent_of_the_merge_ref`), 1 passed (`test_a_merge_ref_whose_branch_holds_more_is_no_skip`) |
| The same command with the default edited to `HEAD^2`, then restored to `HEAD^1` | the same: 1 failed, 1 passed; `git status --short` empty after the restore |
| `bin/agentic layout --check` | exit 0; three `report:` lines for `.github/scripts/version_only.py`, one for each function with no class |
| `uvx ruff check` and `uvx ruff format --check` on the five touched Python files | exit 0 each |
