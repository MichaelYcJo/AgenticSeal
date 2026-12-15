# Phase 1: 1797303094-two-harness-runs-share-a-scratch-leaf

## What this phase found

The frame held as written, with no correction row to read, and the build kept every `chosen` row and handover: H1 is `docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh`, and H2's roots are each script's run directory plus `tmp`. No gap of the frame was filled and no choice came from a `left to the build` row, since the plan leaves none.

Two choices the frame names nowhere, where no other person, program or phase breaks on the choice. `run-claude.sh` ends in `exec claude "$@"`, so `claude`'s exit status is the script's and no wrapper process stands between them. It takes its run directory's absolute path through `cd "$RUN/tmp" && pwd`, so a relative run directory still gives H1's absolute root. Judged against `frame/design.md` H1.

One departure of fact from the frame's S5, which says `lean.sh` logs a failed session's exit as at `ead72190`: it logs `exit 0` for every step, before and after this work. The line is `echo "$(date -u +%FT%TZ) end $1 exit $? ..."`, in which `$(date ...)` runs before `$?` expands, so `$?` is the status of `date`. The build leaves the line as it stood, since the work changes no log, and no case pins the exit status of a failed `lean.sh` step. S5 is pinned for `run.sh`, which writes `exit <n>`, and for `run-claude.sh`, whose status is `claude`'s.

The cases are `tests/docs/test_run_claude.py`, shown red by the mutation run below. The stand-in `claude` logs the root, a directory check, one variable of the caller's environment and each argument. The cases skip where `os.name` is `nt` or no `bash` stands on `PATH`, since the folder's scripts are bash and the stand-in is one too. The two runs of S1 are started one after the other, not at once: the root is a function of the run directory alone, so concurrency adds no case of its own.

The suite, run from the worktree's top at the commit that holds the code and tests:

```
uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py tests/behaviour/test_docs_line_wrap.py
66 passed in 2.17s
```

The second file is the one test file that reads the changed record `docs/experiments/2026-12-10-iadd-against-vanilla.md`. The suite that owns both files is the one command; no file of the set belongs to another suite. `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` (refusals 0) and `bin/agentic rules --check` (exit 0) ran over the tree after the files were added.

A mutation claim for the unit `run-claude.sh`, five mutants in one call, `<scratch>` being the crafter's scratch directory: the directory made without `tmp`, the variable not exported, the arguments dropped, the root left relative, and the exit status dropped.

```
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh --replace 'mkdir -p "$RUN/tmp" || exit 2' 'mkdir -p "$RUN"' --replace 'export CLAUDE_CODE_TMPDIR' ':' --replace 'exec claude "$@"' 'exec claude' --replace '$(cd "$RUN/tmp" && pwd)' '"$RUN/tmp"' --replace 'exec claude "$@"' 'claude "$@"; exit 0' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist" --out <scratch>/mut-rc
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (8.9s)
```

A seam claim, the call each script makes into `run-claude.sh`, broken in two ways each: the call turned into a plain `claude` (the call taken out) and the run directory replaced by the folder `$E` (a root two runs share). One `agentic mutate` call for each of `run.sh` (four mutants, both starts of the file), `lean.sh`, `resume.sh` and `review.sh`, with `--tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist"`. The cases that caught them are those of `test_run_claude.py`'s `Test_module`: `test_two_runs_of_run_sh_start_their_sessions_with_two_roots`, `test_lean_sh_starts_every_step_with_the_root_of_its_run`, `test_resume_sh_resumes_in_the_root_of_a_run_with_no_root` and `test_review_sh_starts_its_reviewer_with_the_root_of_the_blind_run`.

```
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/run.sh --replace '<the two starts, each as plain claude and each with $E>' --tests "<as above>"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (6.5s)
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/lean.sh --replace '<the start, as plain claude and with $E>' --tests "<as above>"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (7.1s)
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/resume.sh --replace '<the start, as plain claude and with $E>' --tests "<as above>"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (8.4s)
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/review.sh --replace '<the start, as plain claude and with $E>' --tests "<as above>"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (10.6s)
```

The run on the real path, S3, S7 and Q1, is not taken here: it starts `claude` sessions, and the phase's *Verified by* cell gives it to the orchestrator. `gaps.md` holds its row.
