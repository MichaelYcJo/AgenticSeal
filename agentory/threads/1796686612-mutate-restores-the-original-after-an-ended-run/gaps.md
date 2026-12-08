# Closing memo: 1796686612-mutate-restores-the-original-after-an-ended-run

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow suites of phase 1's cell ran; `tests/behaviour/test_every_tracked_file_meets_every_census.py` passes at the head of the fix pass of round 1 | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The Windows leg for the copy's binary mode (`O_BINARY`, round-1#1: the case that holds it strips a stand-in bit on POSIX, so only Windows shows that the bytes on disk hold no `\r\n`) and for the case of `Test_Copy` that now reads the copy after the run's lock is released (round-1#2). The Windows leg after the repair of run 47955862090's twelve failures (the fixture of `repo_with` now writes bytes, and the case of a run that ends between the start's open and lock skips where a file held open cannot be removed): both repairs ran on macOS only, and whether a run's `copy.end()` removal meets a start's open handle on Windows stays open. The Linux and Windows legs of the suite for `skills/verify/scripts/mutation_copy.py`: the lock (`msvcrt.locking` over the copy's first byte), the removal of an open file and `os.fsync` ran on macOS only, and the cases that read the copy while a mutant's cases run are skipped on Windows because that lock refuses every other reader | the orchestrator, which reads the suite's Linux and Windows legs in CI before the pull request opens, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| A kill of the command on Windows, and a `SIGKILL` and its next start on Linux: the real-path runs of phase 1's cell ran on macOS | the suite's Windows and Linux legs for what the cases hold; nobody runs the kill by hand there (`frame/plan.md` *Operational impact*, platforms not tested) |
| Owlery's run of 2026-12-05 that the issue cites (`frame/design.md` G9): no decision of this work stands on it | the orchestrator, where the pull request quotes it |

## Not done

Nothing of phase 1's *Delivers* cell is left. The policy document `docs/running/what-a-script-gates.md` still states the row of `agentic mutate` as it stood: `frame/design.md` *Rule changes* states its new text for the settle, and no file under `docs/` is in this diff. The version in `.claude-plugin/plugin.json` stands as it is; the release moves it.

Two things within reach were not taken. The window between a copy's creation and its lock, in which a start that lists the directory can lock the empty file and refuse it as a copy it cannot read, is left open: closing it needs a temporary file linked into place, and a refusal that never removes the file is the cheaper mistake (`mutation_copy.py`'s docstring names it). A line for a start that removes a copy whose file holds the original is not printed, since no reader breaks either way (`frame/plan.md` *Alternatives considered*, the row left to the build).
