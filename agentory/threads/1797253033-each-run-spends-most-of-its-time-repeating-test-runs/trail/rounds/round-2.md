# Review round 2: 1797253033-each-run-spends-most-of-its-time-repeating-test-runs

```iadd
target: 593048a2f, fixes d27d8c24b..593048a2f
```

This is a verifying round. It answers the four findings round 1 closed, and it reviews the fix diff, which is the commits `4d5c43807`, `ed477ab9d` and `6c312120a` and the commit `593048a2f` that holds round 1's closes. Every answer below was reached in a clone of the branch at the target, `<clone>` below, made with `git clone --no-local` under the proofer's scratch directory `<scratch>`. The worktree's `.venv` was copied into it as contract rule 22 states.

From round 1 the round carried coordinates and no verdicts. It carried the places of the one-pair path in `main` and of the `--out` cases in `tests/skills/test_mutation_check.py`. It also carried round 1's probe, which it wrote again from round 1's `## Probes` row and ran once. Whether each close holds, and whether the fix diff keeps what worked before, were judged again from the code at the target.

## Findings

The round opens no finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: a one-pair call whose `mutant-1.txt` cannot be written now ends at `could not run`, exit 2, with the target restored. The fix puts the write at `skills/verify/scripts/mutation_check.py:1012` in a `try` that catches `OSError`. This is what the batch path's write gives inside the `try` of `main`. Executed: round 1's probe, written again, ran the real command `bin/agentic mutate` with one pair. Its stand-in cases took write access away from the `--out` directory. The call printed `could not run: PermissionError: ...`, wrote nothing to stderr, exited 2, and left the target as it was. Two pairs gave the same line and exit. The class is each write of a mutant's file. Executed: `git grep -n "mutation_output.write" -- . ':!agentory/threads'` printed the one-pair write at `:1012` and the batch's write at `:1065` in `_report_batch`, and nothing else. The case `test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written[one-pair]` at `tests/skills/test_mutation_check.py:2549` holds the fix. With the `except OSError` turned into `except ZeroDivisionError`, that case was the one case that failed (`## Probes`, mutant 4).

```iadd
confirms: round-1#2
```
What holds: a one-pair call whose baseline measured nothing writes no file. `mutation_run` returns a fourth value, `ran`, as `(*refusal, False)` at `skills/verify/scripts/mutation_check.py:592` and as `True` once the mutant's run ended at `:603`. `main` writes `mutant-1.txt` only where `ran` holds, at `:1010`. Every refusal `_baseline` gives (`:709-737`) goes through that one `return`, so the fix covers the class round 1 named. A mutant run that ended without a verdict still writes its file. The probe showed this for a one-pair mutant that timed out, and H1 asks for it. The two return sites are the only ones in `mutation_run`. `git grep -n "mutation_run"` lists `main` as the one caller and the stand-in at `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py:116` as the one other reader, and both read four values. Executed: the probe's one-pair `no baseline` call printed `no baseline`, exited 2, and left the directory empty. The case `test_leaves_the_directory_empty_where_the_baseline_fails[one-pair]` failed when `False` was turned to `True` and when `and ran` was dropped. With the fourth value at the mutant's run turned to `False`, three one-pair cases failed (`## Probes`, mutants 1 to 3).

```iadd
confirms: round-1#3
```
What holds: the batch case `test_accepts_a_batch_and_writes_the_line_then_the_output_of_each_mutant` now bounds each run at 10 seconds (`tests/skills/test_mutation_check.py:2408`). The stand-in's hang sleeps 120 seconds (`:2383`), and the assertion reads `timed out after 10s` (`:2428`). Read: the baseline and mutants 1 and 3 each start one interpreter, which reads a short file and prints a line, and each now has five times the old bound to do it. The bound cannot become a wait on a condition, because the case asserts a timeout and `--timeout` gives every run of the call the same bound. So the span is the least the case can stand on, and 10 seconds is of the order of the 15-second bound the suite's own `tests/conftest.py:514` gives one shell's start. The earlier `timeout=2` cases at `tests/skills/test_mutation_check.py:116` and `:163` stand outside the fix diff. The orchestrator files them apart, and this round opens nothing on them.

```iadd
confirms: round-1#4
```
What holds: the `refused` bullet of `skills/verify/agentic-mutate.md:111-117` now names a `--out` directory the call cannot use. The new case `test_the_list_of_what_refused_means_names_the_out_refusal` at `tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py:45-50` pins the sentence. Read: the asserted string is not in the bullet as `d27d8c24b` holds it, so the case fails there. Executed: `git grep -n -e "refused a left" -e "does not land once" -e "holds a shell's operator" -- . ':!agentory/threads'` printed the bullet, the module docstring at `skills/verify/scripts/mutation_check.py:46-50`, which already names the refusal, and the new case. This search is on those words, so it is a sample (contract rules 12 and 19). `docs/running/what-a-script-gates.md` stays with the settle through `frame/design.md` `## Rule changes`.

What matched: whether the change still does what the issue asks, read. The fix diff touches the `--out` option of *Asked* 2's second answer, so that a party reads a mutant's output from a file and runs no mutant twice. It leaves alone the rules of `agents/proofer.md` and `agents/inspector.md` that round 1 read against the issue.

What matched: whether what worked before still works, executed and read. Without `--out`, `ran` is never read, and the call prints and exits as it did before (`skills/verify/scripts/mutation_check.py:1009-1024`). With `--out` and one pair, the probe's red call exited 0. It printed `red: ...` and the cases' output, and wrote `mutant-1.txt` holding that line and then the output. This is what round 1 read at `d27d8c24b`. The batch path is not in the fix diff.

What matched: the seams the fix diff touches were broken, executed. The fix diff splits no module. It changes the shape of `mutation_run`'s return, which `main` and one stand-in read. It removes the assertion on `tmp_path/__pycache__` that round 1 found pins nothing. It also widens two cases to one-pair and a-batch, which narrows no case. The four breaks in `## Probes` each failed a case on the line that names the guard they broke. The removed assertion held no behaviour: the stand-in runs under `PYTHONDONTWRITEBYTECODE=1` (`skills/verify/scripts/mutation_check.py:697-706`), so the directory it read never appears. The case keeps `printed.startswith("refused: --out ")` and the untouched target.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at the target are `unverified`. The round ran none of them, by contract rule 2. | the work item at `593048a2f` | the orchestrator's broad run |
| How the one-pair write's `could not run` behaves on Linux and Windows. The round ran on macOS alone, and its probe took write access away with a mode bit, which Windows does not read the same way. | `skills/verify/scripts/mutation_check.py:1010-1020` | the orchestrator, through the Linux and Windows legs of `.github/workflows/test.yml` at the pull request |
| Whether a proofer and an inspector spawned from this branch's definitions take no green run at unchanged code (rows A1 and A6) on the real path. This round was spawned from the installed plugin's definition. | `agents/proofer.md`, `agents/inspector.md` | the orchestrator of the release's measurement, after the release's items have merged, as `gaps.md` `## Not verified` names |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_out_single.py -q -s -p no:xdist` in `<clone>`. This is round 1's probe through `bin/agentic mutate --out`, written again from its row, with two cases added: a one-pair mutant that times out under `--timeout 5`, and a one-pair red | 6 passed in 6.38s, each printing what it saw. One pair, directory made unwritable during the mutant's run: `could not run: PermissionError: ...`, exit 2, empty stderr, target restored. Two pairs, the same: `baseline: ...`, then `could not run: PermissionError: ...`, exit 2, target restored. One pair, cases failing at the file as it is: `no baseline`, exit 2, directory empty. Two pairs, the same: directory empty. One pair timed out: `timed out after 5s: ...`, exit 2, `mutant-1.txt` holding that line and `saw A = 2\|B = 1\|`. One pair red: exit 0, `mutant-1.txt` holding the `red: ...` line and the output |
| `bin/agentic mutate skills/verify/scripts/mutation_check.py` in `<clone>`, `--tests 'bin/test tests/skills/test_mutation_check.py tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py -q -k "Test_out_option or default_bound"'`, `--out <scratch>/mutants`. Four pairs: 1, `return (*refusal, False)` to `return (*refusal, True)`; 2, `if args.out is not None and ran:` to `if args.out is not None:`; 3, `return verdict, detail, output, True` to `return verdict, detail, output, False`; 4, the one-pair write's `except OSError as exc:` to `except ZeroDivisionError as exc:`, the pair taken with the comment line below it so that it lands once | exit 0. `agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (61.7s)`. Each mutant's file named the failing case. Mutants 1 and 2: `test_leaves_the_directory_empty_where_the_baseline_fails[one-pair]`. Mutant 3: `test_accepts_one_pair_and_writes_mutant_1_with_the_line_a_single_run_prints`, `test_reads_a_relative_directory_from_where_the_call_starts_and_not_from_cwd` and `test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written[one-pair]`. Mutant 4: `test_ends_at_could_not_run_with_the_target_restored_where_a_file_cannot_be_written[one-pair]`. `git status --porcelain` afterwards listed only the probe file |

`<clone>` is the round's clone of the branch at the target, and `<scratch>` is the proofer's scratch directory of contract rule 17 that holds it. The probe file, `tests/skills/test_tmp_out_single.py`, stands in `<clone>` and in no tree of the repository.
