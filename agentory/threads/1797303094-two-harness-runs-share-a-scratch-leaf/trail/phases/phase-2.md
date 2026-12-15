# Phase 2: 1797303094-two-harness-runs-share-a-scratch-leaf

## What this phase found

The frame held as its correction rows state it, and the build kept every `chosen` row and handover: H3 stands in `docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh`, the dated note of the 2026-12-10 record states the refusal and G12's cause, and S9 and S10 are cases of `tests/docs/test_run_claude.py`. No gap of the frame was filled and no choice came from a `left to the build` row, since the plan leaves none. No `chosen` row or handover was left unkept.

Choices the frame names nowhere, where no other person, program or phase breaks on the choice. H3's two reads are `pwd` and `pwd -P`, and the match is `case "/$dir/" in */scratchpad/*`, which takes a component named exactly `scratchpad` and no longer name. The line names the directory that matched, and so the second read's directory where only it matched. The refusal sits before the `mkdir`, so a run directory that an earlier script made inside a scratchpad is refused with no `tmp/` made. The cases' world falls back to a directory under `/tmp` when pytest's own temp directory lies under a scratchpad, since the refusal would otherwise refuse every case of phase 1 in a session whose temp directory is a scratchpad. Judged against `frame/design.md` H3 and S9.

One statement of the 2026-12-10 note changed in place: item 5 of `## Scope` has it state the refusal and G12's cause, so the sentence that said `CLAUDE_CODE_TMPDIR` keeps the scratch files of one run apart is gone from it.

`gaps.md` `## Not verified` row 1 is closed with what answered it, and a row for phase 2's run on the real path stands open for the orchestrator. `changelog.md` is rewritten for the whole work item as it now is. No `### Process changes` row is written: the work changes a measurement script and no process the records layout lists.

The cases cover the stand-in `claude` only. They hold that the refusal fires, that no `tmp/` is made and that no session starts; they do not hold that an agent of a run outside every scratchpad keeps its scratch under `<run>/tmp/`, which is Q2's run.

The suite, run from the worktree's top at the commit that holds the code and tests:

```
uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py tests/behaviour/test_docs_line_wrap.py -p no:xdist
```

It printed `75 passed in 44.23s`. `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check` ran over the tree at the same commit.

A mutation claim for the refusal of `run-claude.sh`, seven mutants in one call: the logical read dropped, the physical read dropped, the match widened to `*scratchpad*`, the exit status of the refusal 0, the line not written to standard error, the match narrowed to a trailing component, and the match without its leading slash.

```
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh --replace 'in "$(pwd)" "$(pwd -P)"' 'in "$(pwd -P)"' --replace 'in "$(pwd)" "$(pwd -P)"' 'in "$(pwd)"' --replace '*/scratchpad/*)' '*scratchpad*)' --replace 'exit 2 ;;' 'exit 0 ;;' --replace 'outside every scratchpad" >&2' 'outside every scratchpad"' --replace '*/scratchpad/*)' '*/scratchpad)' --replace '*/scratchpad/*)' 'scratchpad/*)' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist" --out <scratch>/mut
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (104.1s)
```

A seam claim, the status of the refusal as the scripts record it, broken once in `run.sh` (`exit $?` written as `exit 0`) and once in `review.sh` (the logged status written as 0). The cases that caught them are `test_run_sh_writes_the_exit_status_of_a_failed_session` and `test_refuses_the_reviewer_of_review_sh`.

```
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/run.sh --replace 'echo "exit $?" > "$R/exit"' 'echo "exit 0" > "$R/exit"' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist" --out <scratch>/m2
FAILED tests/docs/test_run_claude.py::Test_module::test_run_sh_writes_the_exit_status_of_a_failed_session
bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/review.sh --replace 'review $1 $3 exit $?' 'review $1 $3 exit 0' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist" --out <scratch>/m3
FAILED tests/docs/test_run_claude.py::Test_refusal::test_refuses_the_reviewer_of_review_sh
```

The run on the real path, S9's first run, S11 and Q2, is not taken here: it starts `claude` sessions that spawn agents, and the phase's *Verified by* cell gives it to the orchestrator. `gaps.md` holds its row.
