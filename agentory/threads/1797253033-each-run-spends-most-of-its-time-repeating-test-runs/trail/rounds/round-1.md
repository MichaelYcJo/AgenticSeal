# Review round 1: 1797253033-each-run-spends-most-of-its-time-repeating-test-runs

```iadd
target: d27d8c24b against 99a5f12ed
```

This is the work item's first round, so it carries no fact from an earlier round. Every answer below was reached in a clone of the branch at the target, `<clone>` below, made with `git clone --no-local` under the proofer's scratch directory. The worktree's `.venv` was copied into it as contract rule 22 states. The round took no run whose only question was whether the build's cases pass at the target. Its runs were one probe file and the pairs listing.

## Findings

### 1. With one `--replace` pair, a mutant file that cannot be written ends `agentic mutate` in a traceback at exit 1, which is the exit code of `SURVIVED`

```iadd
severity: should
kind: handover mismatch
location: `skills/verify/scripts/mutation_check.py:1008-1011`, `tests/skills/test_mutation_check.py:2549`
evidence: executed `bin/test tests/skills/test_tmp_out_single.py -q -s -p no:xdist` in `<clone>`, the case `test_tmp_one_pair_whose_file_cannot_be_written`; read `skills/verify/scripts/mutation_check.py:1008-1011`, `skills/verify/scripts/mutation_check.py:995-1004`
```

Why it matters: H1 of `frame/design.md` says that a file that cannot be written once the batch runs ends the call at `could not run`, exit 2, with the target restored. Row A10 holds the one-pair call to H1's form. `changelog.md`, which becomes the release note, states the same thing for every call. A batch keeps that promise, because `_report_batch` writes each file inside the `try` of `main`, and the `except Exception` there turns an `OSError` into `could not run`. The one-pair path does not keep it. It writes `mutant-1.txt` at `mutation_check.py:1010`, after the `try` and its `finally` have closed, so an `OSError` there leaves `main` uncaught. The comment at `mutation_check.py:996-1000` names this exact failure: an uncaught exception exits 1, which is `SURVIVED`'s code, so the run reads as "nothing watches this unit". The probe ran the real command, `bin/agentic mutate`, with one pair and `--out`. Its stand-in cases took write access away from the `--out` directory while the mutant ran. The call printed no verdict line, wrote a `PermissionError` traceback to stderr, and exited 1. The target was restored. The same probe with two pairs printed `could not run: PermissionError: ...` and exited 2. The one case that holds the write failure, `test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written` at `tests/skills/test_mutation_check.py:2549`, runs `PAIRS` alone, a batch, so no case holds the one-pair path. The build's mutation run of `mutation_check.py` (`trail/phases/phase-2.md`) broke the single run's write and its number, and not this exit.

```python
    line = _line(verdict, detail, time.monotonic() - started)
    if args.out is not None:
        try:
            mutation_output.write(args.out, 1, line, output)
        except OSError as exc:
            # The target was restored when `mutation_run` returned. Left to
            # Python, the error exits 1, which is SURVIVED's code.
            print(
                f"{COULD_NOT_RUN}: {type(exc).__name__}: {exc}. No verdict.",
                flush=True,
            )
            return 2
    print(line, flush=True)
```

The case at `tests/skills/test_mutation_check.py:2549` takes both shapes of the call. The fix pass shows the one-pair case red against the unfixed lines (contract rule 15):

```python
    @pytest.mark.parametrize("pairs", [[PAIRS[0]], PAIRS], ids=["one-pair", "a-batch"])
    def test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written(
        self, tmp_path, capsys, monkeypatch, pairs
    ):
        out = tmp_path / "kept"
        target, argv = loud_argv(tmp_path, pairs, "--out", str(out))
```

```iadd
verdict: fixed 4d5c43807
answer: The one-pair write of mutant-1.txt in `main` now sits in a `try` that ends an OSError at `could not run`, exit 2, as the batch does; the target was already restored when `mutation_run` returned. The round's own fix was applied as written. The case `test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written` takes `one-pair` and `a-batch`; `agentic red --from 1ce3069dd` over `skills/verify/scripts/mutation_check.py` failed its one-pair id with `OSError: disk full` and the batch id passed, and a mutant that turns the `except OSError` into `except ZeroDivisionError` stays red under `agentic mutate` (3 mutants, 3 red, none SURVIVED). The stand-in of `mutation_run` in `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py` returned three values and failed on the fourth, so it returns four, in commit 6c312120a.
```

### 2. With one `--replace` pair, a baseline that measured nothing still writes `mutant-1.txt`, holding the baseline's output

```iadd
severity: should
kind: handover mismatch
location: `skills/verify/scripts/mutation_check.py:589-591`, `skills/verify/scripts/mutation_check.py:1008-1010`, `tests/skills/test_mutation_check.py:2514`
evidence: executed `bin/test tests/skills/test_tmp_out_single.py -q -s -p no:xdist` in `<clone>`, the cases `test_tmp_one_pair_with_no_baseline` and `test_tmp_batch_with_no_baseline`; read `skills/verify/scripts/mutation_check.py:588-591`, `skills/verify/scripts/mutation_check.py:717-737`
```

Why it matters: H1 says that the call writes one file for each mutant whose run of `--tests` ended, and that the baseline's run has no file. `skills/verify/agentic-mutate.md` tells a builder the same. With one pair, `mutation_run` returns the refusal `_baseline` gives (`mutation_check.py:589-591`) in the same shape as a mutant's verdict. `main` then writes `mutant-1.txt` for it at `mutation_check.py:1010`. The probe ran a one-pair call whose cases fail against the file as it is. The call printed `no baseline` and exited 2, and the directory held `mutant-1.txt`, whose first line is the `no baseline` line and whose body is the baseline's output. The mutant was never written and never run. The same probe with two pairs left the directory empty, as `test_leaves_the_directory_empty_where_the_baseline_fails` at `tests/skills/test_mutation_check.py:2514` holds for a batch. The class is every refusal `_baseline` returns on the one-pair path: `no baseline`, and a baseline that timed out, could not start or could not run (`mutation_check.py:728-736`). A reader of the file is told by its first line that the verdict is `no baseline`. The harm is the extra file. The directory then holds a `mutant-1.txt` that is not mutant 1's output, so a party that lists the directory to see which mutants ran is told one did. No case holds the one-pair path.

`mutation_run` has one caller in the tree, `main` (`git grep -n "mutation_run(" -- .` printed the definition and that call). So it can say whether the mutant ran:

```python
            refusal = _baseline(command, cwd=cwd, env=env, timeout=timeout)
            if refusal:
                return (*refusal, False)
            ...
            return verdict, detail, output, True
```

```python
        verdict, detail, output, ran = mutation_run(
            ...
        )
    ...
    line = _line(verdict, detail, time.monotonic() - started)
    if args.out is not None and ran:
```

Finding 1's `try` goes around that write as well. The docstring of `mutation_run`, which names `(verdict, detail, output)`, names the fourth value. The case at `tests/skills/test_mutation_check.py:2514` takes `ids=["one-pair", "a-batch"]` as finding 1's case does, with the cases failing against the file as it is.

```iadd
verdict: fixed 4d5c43807
answer: `mutation_run` returns `ran`, False for each refusal `_baseline` gives (no baseline, timed out, could not start, could not run) and True once the mutant's run ended, and `main` writes mutant-1.txt only where `ran` holds; the docstring names the value. The class is that one return, held by one case on the baseline's output, since every refusal takes the same path. `test_leaves_the_directory_empty_where_the_baseline_fails` takes `one-pair` and `a-batch`; `agentic red --from 1ce3069dd` failed the one-pair id and passed the batch id, and a mutant that returns `True` where the baseline measured nothing, and one that drops `and ran`, are red under `agentic mutate` (3 mutants, 3 red, none SURVIVED). The one caller of `mutation_run` in the tree is `main`; the only other reader, the stand-in named under finding 1, is updated.
```

### 3. The new batch case bounds every run it reads at two seconds, so a slow runner fails it on the speed of Python's start-up

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_mutation_check.py:2408`, `tests/skills/test_mutation_check.py:2377-2386`
evidence: read `tests/skills/test_mutation_check.py:2377-2427`, `skills/code-review/when-a-case-acts.md`
```

Why it matters: `test_accepts_a_batch_and_writes_the_line_then_the_output_of_each_mutant` drives a process it does not own. `mc.main` starts the stand-in cases as a subprocess and waits for them under `--timeout 2`. The bound exists so that mutant 2 times out. It also bounds the baseline and mutants 1 and 3. The case asserts that the files of mutants 1 and 3 hold the line `saw ...`, which each subprocess prints only once a fresh interpreter has started and read the target. Where a loaded runner takes longer than two seconds to start one of those interpreters, mutant 1 or 3 times out with nothing printed, or the baseline times out and no file is written. The case then fails on its `rest == "saw ..."` assertion, which names nothing the change did. This is the second form of `skills/code-review/when-a-case-acts.md`: a state awaited on a deadline shorter than the harness's own bound. A pass on this machine, one file at a time, shows nothing of it. The same two-second bound stands in earlier cases of the module, `batch_run(..., timeout=2)` at `tests/skills/test_mutation_check.py:116` and `main_of` at `tests/skills/test_mutation_check.py:163`. Those lie outside this diff, and the orchestrator weighs whether this fix pass reaches them. A longer bound costs the case its length in seconds, since mutant 2 waits the whole bound.

```python
# LOUD: the hang outlasts any bound a case gives it.
if "B = 2" in text and sys.argv[2] == "hang":
    time.sleep(120)
```

```python
        target, argv = loud_argv(
            tmp_path, PAIRS, "--out", str(out), "--timeout", "10", hang="hang"
        )
        ...
        assert "mutant 2: timed out after 10s" in printed, printed
```

```iadd
verdict: fixed 4d5c43807
answer: The stand-in cases hang for 120 s and the batch case bounds each run at 10 s, with its assertion on `timed out after 10s`, as the round's paste-ready fix reads, so the baseline and mutants 1 and 3 have a deadline above the harness's own start-up. The case is not red against the old code: it changes a bound, and no input the old code mishandles reaches it, so no `agentic red` claim is made for it. The two-second bounds at the older `batch_run(..., timeout=2)` and `main_of` cases stand outside this diff and the pass did not change them; they are a leftover for `agentory/follow-up.md`, which a fix pass does not write, and the orchestrator writes the row. The assertion on `tmp_path/__pycache__` that the round's Confirmations names as pinning nothing is removed in the same commit.
```

### 4. `skills/verify/agentic-mutate.md` lists what `refused` means without the `--out` refusal

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/agentic-mutate.md:113-116`
evidence: executed `git grep -n -F "refused a left copy" -- . ':!agentory/threads'` at the target in `<clone>`; read `skills/verify/agentic-mutate.md:111-118`, `skills/verify/scripts/mutation_check.py:45-50`
```

Why it matters: the verdict bullets of `skills/verify/agentic-mutate.md` say what each exit-2 verdict means to the builder that reads the call's output. The `refused` bullet lists five causes and stops at "a start refused a left copy". The diff added a sixth, a `--out` directory the call cannot use, and rewrote the same list in the module docstring at `mutation_check.py:45-50`. It left this list as it stood, so the list now says something false by leaving the cause out. The new paragraph lower in the same file states the refusal, which leaves two statements in one document that a reader must reconcile (contract rule 19). The search printed `skills/verify/scripts/mutation_check.py:49`, already rewritten, and `skills/verify/agentic-mutate.md:115`. It is a search on one wording, so it is a sample (contract rules 12 and 19). `docs/running/what-a-script-gates.md` holds the same list in other words, and `frame/design.md` `## Rule changes` gives its edit to the settle.

```markdown
  start`, `could not run`, `refused` (nothing was written to any file: `<old>`
  does not land once, a `.py` mutant does not compile, `--tests` holds a
  shell's operator, the copy cannot be written, a start refused a left
  copy, which the line names, or `--out` names a directory the call cannot
  use), `not restored` (the restore did not land, so
```

```iadd
verdict: fixed 4d5c43807
answer: The `refused` bullet of `skills/verify/agentic-mutate.md` lists the `--out` directory the call cannot use as its sixth cause, in the round's words. The new case `test_the_list_of_what_refused_means_names_the_out_refusal` fails against the file as the commit before the fix holds it (`agentic red --from 1ce3069dd ... skills/verify/agentic-mutate.md`: red, exit 0 at HEAD ed477ab9d). `git grep -n -e 'mutation_run' -e 'refused a left copy' -- . ':!agentory/threads'` after the last fix printed the docstring list of `mutation_check.py:49`, already rewritten, and the case's own sentence; it is a sample on those words, and `docs/running/what-a-script-gates.md` stays with the settle through `frame/design.md` `## Rule changes`, whose operation already holds the clause. The nit on `gaps.md:8` is corrected in the same commit: its row now names row A13 and the texts, and the real-path run of rows A8 to A11 as phase 2's. The read of the range: at HEAD 6c312120a, `bin/agentic range agentory/threads/1797253033-each-run-spends-most-of-its-time-repeating-test-runs --from d27d8c24b --out <scratch>/range2.txt` printed 648 lines, and every hunk and `gaps.md` and `changelog.md` whole were read to the last line; the bound cut one hunk of `main`, whose paragraph was opened at HEAD. It left no statement HEAD contradicts in a file the pass writes. No test, mutation run or suite beyond the narrow set ran broad: the suite, lint and typecheck are the orchestrator's.
```

## Confirmations

What matched: whether the change does what the issue asks, read. The reading of *Asked* 1 is posted on #1968 (`gh issue view 1968 --json body,comments`, the comment of 2026-12-14). For *Asked* 2, a round takes no green run at its target (`agents/proofer.md:256-263`), and the inspector answers a green `executed` claim from the broad run's record while it still re-runs each `seen red` and mutation claim (`agents/inspector.md:82-95`). Both keep the two limits the issue sets: the inspector's proof of a claim stays its own, and the broad run stays at the audited commit. `agentic mutate --out` removes the second run of a mutant (`skills/verify/scripts/mutation_check.py:873-883`, `skills/verify/scripts/mutation_output.py`). The issue's second *Done when*, the re-run of #1940's three issues, is the later act that `frame/plan.md` *Phases* row 2 and `gaps.md:9` give to the orchestrator of the release's measurement.

What matched: whether what worked before still works, read. A call without `--out` prints the same lines and writes no file. `_report_batch` (`skills/verify/scripts/mutation_check.py:1024-1067`) builds each mutant's line as before. It prints a run's output only for a verdict other than `red` and `SURVIVED`, as the old `continue` branches did, and `out is None` skips each write. `test_accepts_the_same_printed_lines_as_a_call_without_the_option` compares the two outputs. The two changed agent definitions take no act away from any other party, since `agents/inspector.md` step 5 and the broad run stand as they were.

What matched: the diff splits no module, and it removes, moves or narrows no test: `git diff --stat 99a5f12ed..d27d8c24b -- tests` lists additions alone. So it touches no seam that a break would read, and the round broke none. `mutation_output.py` is a new module. Its logic and the build's mutation claim over it were read as claims in stage 2.

In `test_refuses_a_directory_that_holds_an_earlier_calls_file_before_the_baseline_runs`, the assertion at `tests/skills/test_mutation_check.py:2496` says that `tmp_path/__pycache__` shows whether the cases ran. The stand-in runs as a script under `PYTHONDONTWRITEBYTECODE=1`, so that directory never appears. The assertion pins nothing, and its message claims more than it pins. The `printed.startswith("refused: --out ")` assertion of the same case holds the fact.

## Nits

| What differs | Location |
|---|---|
| The row gives the real-path run of rows A8 to A12 to the orchestrator of the release's measurement, a later act. `frame/plan.md` *Phases* row 2 gives that run to the builder, and `trail/phases/phase-2.md` shows it taken. Step 4 of `agents/inspector.md` reads an open row whose cell gives the run to the build as a `withheld` reason. | `gaps.md:8` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at the target are `unverified`. The round ran none of them, by contract rule 2. | the work item at `d27d8c24b` | the orchestrator's broad run |
| How `mutation_output.prepare`'s write check and the `--out` files behave on Linux and Windows. The round ran on macOS alone. | `skills/verify/scripts/mutation_output.py:41-66` | the orchestrator, through the Linux and Windows legs of `.github/workflows/test.yml` at the pull request |
| Whether a proofer and an inspector, spawned from the definitions of this branch, take no green run at unchanged code (rows A1 and A6) on the real path. This round was spawned from the installed plugin's definition. | `agents/proofer.md:256-263`, `agents/inspector.md:82-95` | the orchestrator of the release's measurement, after the release's items have merged, as `gaps.md:9` names |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_out_single.py -q -s -p no:xdist` in `<clone>`, one run of four cases through `bin/agentic mutate` with `--out` | 4 passed, each printing what it saw. One pair whose `--out` directory lost write access during the mutant's run: exit 1, no verdict line, a `PermissionError` traceback on stderr, the target restored. Two pairs, the same: `could not run: PermissionError: ...`, exit 2, the target restored. One pair whose cases fail at the file as it is: `no baseline`, exit 2, and `mutant-1.txt` written, holding the `no baseline` line and the baseline's output. Two pairs, the same: `no baseline`, exit 2, and the directory empty |
| `bin/agentic layout --pairs` in `<clone>` | exit 0. No pair names `tests/skills/test_mutation_output.py`, `Test_out_option`, or either new file under `tests/text/` |

`<clone>` is the round's clone of the branch at the target, under the proofer's scratch directory of contract rule 17. The probe file, `tests/skills/test_tmp_out_single.py`, stands there and in no tree of the repository.
