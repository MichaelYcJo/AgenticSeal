# Review round 1: 1797303093-mutation-check-cases-wait-two-seconds

```iadd
target: 37304ff0 against release/next
```

This is the first round of the work item, so no earlier round's coordinate or verdict was carried. One fact was carried from `frame/design.md` G1 rather than re-run whole: the harness sets no per-case bound and the CI legs' `timeout-minutes` are the only bound. This round re-read the second half at `.github/workflows/test.yml:46` and `:283`. It also found no `pytest-timeout` in `tests/conftest.py` or `bin/test`.

The `--out` case at `tests/skills/test_mutation_check.py:2488` still hands every run of its call a 10-second bound. Its baseline and its first and third mutants must end under that bound, and its hanging mutant must print under it. That is the form the issue names, at a wider margin. `frame/plan.md` *Alternatives considered*, its second rejected row, says a 10-second span "keeps the defect's form at a larger margin". `frame/design.md` *Scope* Out leaves the case where it is, on G7. The issue names only its two cases and leaves the rest of the class open, so the frame's Out stands as grounds and this round opens no finding on it. The orchestrator may want an issue of its own for the 10-second case and for the elapsed-time ceilings at `:1486` (10 s), `:1725` and `:1771` (15 s).

## Findings

### 1. The two child-process cases hand the run its 1-second bound once the pid file exists, before the pid is in it

```iadd
severity: must
kind: promise not shown
location: `tests/skills/test_mutation_check.py:1693`, `tests/skills/test_mutation_check.py:1751`
evidence: executed `git grep -n -F "pid_file.exists" 37304ff0 -- tests`; executed in a clone at 37304ff0 with `STARTS_A_CHILD` given a 2-second pause between opening the pid file and writing it: `bin/test tests/skills/test_mutation_check.py -p no:xdist -q -k "test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started"` (2 failed, "the wrapper never started its child"); executed the same run with both `ready=` lines replaced by the fix below and the escaped-child case added to `-k` (3 passed); read `tests/skills/test_mutation_check.py:459-468`, `:504-508`, `:1683-1724`, `:1741-1776`
```

Why it matters: `frame/design.md` *Scope* item 2 says the bound reaches the hanging run "only once the run has reached the state the case reads of it", and it names "a child's process id" as one such state. Both cases read the child's pid after the call: `:1712` through `read_pid(pid_file)` for `assert pid is not None`, and `:1769` through `end_if_alive(read_pid(pid_file))`. But `ready=pid_file.exists` is true as soon as `STARTS_A_CHILD` opens the file for writing at `:465`. The pid is written at `:466` and lands on disk when the `with` block closes. The 1-second bound therefore starts between the program's two steps. This is the third form of `skills/code-review/when-a-case-acts.md`: a state read between the program's own two steps.

A runner that stalls the wrapper for more than the bound in that gap gets the run killed with an empty pid file. In `test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started` the case then fails on "the wrapper never started its child", though the wrapper started it. The probe shows this with a 2-second pause standing in for the stall. In `test_a_process_outside_the_group_does_not_hold_the_verdict_back` the child runs in a session of its own, so the group kill does not reach it, and `end_if_alive(None)` ends nothing. The child then outlives the case for up to its 30-second sleep, against the file docstring's rule that every process a case starts is reaped or proven dead before the case returns. That second consequence is `read` and was not run.

The gap is far narrower than the one the change closed: two system calls, against an interpreter's start-up. It is still a deadline counted from a state the case does not read, and the issue asks that no case give up before the harness's bound. `read_pid` already returns `None` for an empty file, so the case can wait on the pid itself. The search above is a sample, as contract rule 12 calls it, built on the fixture's one spelling. It listed these two lines and no other `ready=` that waits on a file the fixture writes in two steps. The other `ready=` callables read a log line's content or a file created and closed in one statement (`reached`, `started`), and each of those is the state its case reads.

```python
# tests/skills/test_mutation_check.py, in both
# test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started (:1693)
# and test_a_process_outside_the_group_does_not_hold_the_verdict_back (:1751)
            ready=lambda: read_pid(pid_file) is not None,
```

```iadd
verdict: fixed adf3692d
answer: The proofer's fix holds and is applied as written (read against the two cases: `read_pid` returns None for an empty or absent file, and each case reads the pid after the call). Both `ready=pid_file.exists` lines now read `ready=lambda: read_pid(pid_file) is not None`. Class: every `ready=` of the two test files, listed by `grep -n "ready=" tests/skills/test_mutation_check.py tests/skills/test_revert_check.py` (7 lines at 37304ff0): `:147` and `:204` read a log line's content, `:1921` reads "wrote" in the log, and `:2054` (`reached`) and `test_revert_check.py:849` (`started`) read a file the probe creates and closes in one `open(...).close()` call, which is the state their cases read; only the two pid lines read a file written in two steps. Shown red: with `STARTS_A_CHILD` pausing 2 s between opening the pid file and writing it, the old line fails 2 of 3 (`test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started[mutated]` and `[baseline]`, "the wrapper never started its child", `assert None is not None`), and the same pause with the new line passes 3 of 3; the pause was then removed, so the committed fixture is unchanged. The escaped-child case passed under the old line in that run, since its failure is a leaked child outliving the case and not an assertion, so its red is read and not executed. Still printed by `git grep -n "pid_file.exists" -- tests skills docs`: nothing. Not a mutation target: the change adds no behaviour of a shipped unit.
```

## Confirmations

What matched: whether the change does what the issue asks. Both cases the issue names, the direct `mc.batch_run(..., timeout=2)` case at `tests/skills/test_mutation_check.py:139-155` and the `main_of` helper at `:195-209`, now await each run they need to end with no bound. They hand the 2-second bound only to the hanging run, after its log line holds the mutant, and that run sleeps 30 s, so the bound cannot expire on a run that must finish. Read at `:95-118` and `:139-209`, and executed through the breaks below.

What matched: whether what worked before still works. The diff removes no case and no assertion: every `-` line of `tests/skills/test_mutation_check.py` and `tests/skills/test_revert_check.py` is a signature, a docstring, a call, or the hang body rewritten to write `reached` before it sleeps, read in `git diff ead72190..37304ff0 -- tests`. `frame/design.md` `## Removes` writing nothing is right, so the one review `routing.md` gives stands. The cross-file import `from test_mutation_check import bound_only` at `tests/skills/test_revert_check.py:27` follows the precedent of `tests/behaviour/test_every_entry_point_runs_at_the_floor.py:22` and others. It collects in the clone (`bin/test ... --collect-only`, executed, 60 and 132 cases).

What matched: whether the tests protect the change, its seams broken. The seam the diff touches is the cases' replacement of the module's `_wait`, between each changed case and `skills/verify/scripts/mutation_check.py`. Three breaks of the bound's path were each red on the changed cases of both files: the bound dropped from `run_cases`'s call to `_wait`, the module's `_wait` ignoring its bound, and `batch_run` handing its mutants no bound. Both of the issue's cases failed under each break that reaches them. *Probes* names the run.

## Nits

| What differs | Location |
|---|---|
| The row hands the orchestrator an `agentic mutate` run at `ead72190`, but no promise turns on it. *User scenarios* S2 is shown once every pair is red after the change, which `trail/phases/phase-1.md` and this round's breaks both show, so the half at the base settles nothing. | `agentory/threads/1797303093-mutation-check-cases-wait-two-seconds/gaps.md:9` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The changed cases on CI's Windows and Linux legs under `-n auto`. This round ran them on macOS only, under breaks, and no slow runner was reachable. | `tests/skills/test_mutation_check.py`, `tests/skills/test_revert_check.py` | the orchestrator, by its broad run and the pull request's checks |
| The broad gate (full suite, repository-wide lint and typecheck): `unverified`, as contract rule 2 leaves it. | `agentory/config.json` *Broad gate* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, a `git clone --no-local` of the worktree at `37304ff0`: `bin/agentic mutate skills/verify/scripts/mutation_check.py --replace "            _wait(proc, timeout)" "            _wait(proc, None)" --replace "return proc.wait(timeout=timeout)" "return proc.wait()" --replace "result = run_cases(command, cwd=cwd, env=env, timeout=timeout)" "result = run_cases(command, cwd=cwd, env=env, timeout=None)" --tests "bin/test tests/skills/test_mutation_check.py tests/skills/test_revert_check.py -q -k \"<the ten changed case names>\"" --timeout 400 --out <scratch>/breaks1` | 3 mutants, 3 red. Mutant 1: 13 failed, the issue's two cases and the `agentic red` case among them. Mutant 2: 10 failed, every timed-out case, the `agentic red` case among them. Mutant 3: 5 failed, `Test_batch_run::test_accepts_a_run_with_no_verdict_and_goes_on_to_the_next_pair` and the four `main_of` batch cases. `<scratch>` is the round's scratch directory. |
| In `<clone>`, `STARTS_A_CHILD` patched to pause 2 s between opening the pid file and writing it: `bin/test tests/skills/test_mutation_check.py -p no:xdist -q -k "test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started"` | 2 failed, both variants on "the wrapper never started its child". Patch restored with `git checkout`. |
| The same patch, plus both `ready=pid_file.exists` replaced by `ready=lambda: read_pid(pid_file) is not None`: `bin/test tests/skills/test_mutation_check.py -p no:xdist -q -k "test_a_run_past_the_bound_is_timed_out_and_leaves_nothing_it_started or test_a_process_outside_the_group_does_not_hold_the_verdict_back"` | 3 passed. Patch restored with `git checkout`. |
