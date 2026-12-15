# Phase 1: 1797303093-mutation-check-cases-wait-two-seconds

## What this phase found

The frame held as written: no correction row stands in `frame/plan.md` *Judgments of the run*, and each coordinate of `frame/design.md` G6 and G9 matched the files at the build. No `chosen` row was departed from.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*, read by the proofer and the inspector:

- How each case tells the run it needs timed out from the others: `bound_only` in `tests/skills/test_mutation_check.py` takes a `hangs()` callable, evaluated when the module calls the wait, that reads the target's text (it holds the mutant the run is about), and a `ready()` callable for the state the case reads. Read against `frame/design.md` *Scope* item 2.
- The state each case waits on: the stand-in's log line (batch case and the `main_of` cases), the child's pid file (the two cases of a child process), the log line of the baseline's write (the baseline-timeout case), a file the fixture gains (the copy-removal case, `reached`, written by its hanging body before it sleeps), and the file `started` (the `agentic red` case).
- Bounds stay at 2 s and 1 s, below the 30 s the fixtures hang, and the one assertion that reads a bound's number still reads the bound.
- `main_of` takes `monkeypatch` and returns the list of bounds as a fifth value, and `run` takes the module the case replaced the wait on, so a case that calls through `module()` holds the object it replaced (G5).

No gap of the frame was filled. No removal: no case was removed or moved.

Census, where each statement is `read` from the diff: the cases changed are the ones G6 lists at 2 s and 1 s and the 2-s case of G9. The cases at 0 s, -1 s, 10 s and 20 s, and the 1-s case of `tests/skills/test_revert_check.py` that G9 puts out of scope, are unchanged.

Suites run in this worktree at the phase's last code commit, each `executed`:

```
bin/test tests/skills/test_mutation_check.py tests/skills/test_revert_check.py -q -p no:xdist
192 passed in 49.33s
```

```
bin/test tests/text tests/behaviour -q
1416 passed, 24 skipped, 1 warning in 53.63s
```

S1, each case run with every child interpreter of a test slowed by a 3-second `sitecustomize.py` on `PYTHONPATH` (above both bounds), with the cases in scope selected by `-k`. At the old test files, restored from `ead72190` by contract rule 22's scratch index and put back after:

```
PYTHONPATH=<scratch>/slow bin/test <both test files> -q -p no:xdist -k "<the cases in scope>"   (at ead72190's test files)
10 failed, 11 passed, 171 deselected in 46.18s
PYTHONPATH=<scratch>/slow bin/test <both test files> -q -p no:xdist -k "<the cases in scope>"   (at HEAD)
21 passed, 171 deselected in 133.89s (0:02:13)
```

The 11 that passed at the old files include the escaped-child case, the timed-out variant of the copy-removal case and the `agentic red` case, none of which failed under this slow start: their baseline run, or the run at HEAD, did not meet the bound there, which `executed` shows for this one machine and no other.

Mutation claims of `agentic mutate`, run at the phase's code commit, with `--tests` the cases in scope of each file. The pairs: the bound dropped from the call to the wait, the timed-out arm replaced by an exception that never comes, the module's wait without its bound, the batch cut after its first mutant, and the restore after the baseline removed. A mutant that drops the bound was red after the fixture's 30-second hang ended (31.2 s and 33.9 s), the form of S3:

```
bin/agentic mutate skills/verify/scripts/mutation_check.py --replace <5 pairs> --tests "bin/test tests/skills/test_mutation_check.py -x -p no:xdist -k <the cases in scope>" --out <scratch>/mutants-mc
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (103.8s)
```

The pairs on `skills/verify/scripts/revert_check.py`: the commit's run without its bound, the put-back after it removed, and a timed-out run at the commit read as `not red`:

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace <3 pairs> --tests "bin/test tests/skills/test_revert_check.py -x -p no:xdist -k test_refuses_a_run_past_its_timeout_and_puts" --out <scratch>/mutants-rc
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (71.6s)
```

The mutation runs were not taken at `ead72190` as `frame/plan.md` *Phases* asks ("at `ead72190` and after the change"): only after the change. The comparison at `ead72190` was not run.
