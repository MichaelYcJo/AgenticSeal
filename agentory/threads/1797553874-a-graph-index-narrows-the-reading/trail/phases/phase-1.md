# Phase 1: 1797553874-a-graph-index-narrows-the-reading

## What this phase found

The frame held as written. The build wrote *Scope* items 1 and 2, H1 and H2, in one commit, `60083386`, which is `<I>`. `<W>` is `dacd5b74`, the commit `git merge-base 60083386 origin/release/next` printed before the release branch took the settle.

**H1's bytes.** The sentence stands in `agents/proofer.md` *Order of work* step 4, right after the sentence ending "before you open the records of step 6.", with H1's words exactly. The step was rewrapped at the file's width of 76 columns, so five of its old lines changed only where they break.

**H2.** Each of the eight recorded cases, the four `replay-*` and the four `seeded-*`, ends its `scaffold.sh` with `code-review-graph build -q`. The rule case and every `case.yaml`, `prompt.md` and grader stand as they were. `git diff --name-only dacd5b74 60083386 -- . ':!agentory' ':!evals/behaviour'` printed `agents/proofer.md` alone, which is H3 step 2.

**Rows 1 and 2, run on this machine.** The tool was installed by H3 step 1 into the work item's scratch directory: `UV_TOOL_DIR=<scratch>/uv-tools UV_TOOL_BIN_DIR=<scratch>/crg-bin uv tool install --python /opt/homebrew/bin/python3 code-review-graph==2.4.0` exited 0, and `code-review-graph --version` printed `code-review-graph 2.4.0`. `/opt/homebrew/bin/python3` is Python 3.15.0. Each scaffold below was run with `bash <case>/scaffold.sh` in an empty directory under `<scratch>`:

| Case | PATH | Scaffold exit | `code-review-graph status` in the clone | `git status --porcelain` |
|---|---|---|---|---|
| `replay-1793411151-r2` | with `<scratch>/crg-bin` | 0 | 0 | empty |
| `replay-1793411151-r2` | without | 127, `code-review-graph: command not found` | not run | empty |
| `seeded-55b66958` | with `<scratch>/crg-bin` | 0 | 0 | empty |
| `seeded-55b66958` | without | 127, `code-review-graph: command not found` | not run | empty |

**The phase's suites.** Every test file under `tests/` whose text names `agents/` or `evals/behaviour`, 54 files, with `tests/behaviour/test_every_tracked_file_meets_every_census.py`, run through `uv run --no-project tests/run_tests.py -q` over the tree `60083386` holds: 2423 passed, 23 skipped, and 1 failed. The failure was `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, naming this work item, which held no phase record yet. This record is what it asks for, and the run is taken again at the records' commit. The `Fast checks` command's parts, `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check`, printed no finding; the last printed `all 227 check lines in 76 rule files hold`.

**Rows 3 to 7** are the paid run of H3, which the orchestrator takes after this phase closes. Its row stands in `gaps.md` *Not verified*.
