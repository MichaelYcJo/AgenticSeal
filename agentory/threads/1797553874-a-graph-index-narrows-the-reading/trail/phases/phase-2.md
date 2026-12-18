# Phase 2: 1797553874-a-graph-index-narrows-the-reading

## What this phase found

**H5 gives no reading.** The run stopped at H3 step 3, the pilot, because the pilot's call of the command printed a refusal of the sandbox. That is the third clause of H5's **No reading**: "a call of the command in a recorded case of the sentence side, or in the pilot, printed a command-not-found message, a refusal of the sandbox or `No graph found`." Neither side ran, and `compare` did not run.

**What the pilots showed.** The proofer acted on H1 in both pilots. Each pilot ran `seeded-55b66958` once at Opus on `<I>` `60083386`, and in each the proofer's first shell call that names the tool was a `code-review-graph status` in the clone its prompt names. The eval's OS sandbox stopped the command both times:

| Pilot | Where the tool stood | The call | What it printed | Spend |
|---|---|---|---|---|
| 1 | `<scratch>/crg-bin`, as H3 step 1 installs it | `code-review-graph status >/dev/null 2>&1; echo $?` | `127` | 1.73 USD |
| 2 | `<tmp>/crg-1797553874/crg-bin`, `<tmp>` being the directory Python's `tempfile.gettempdir()` printed | `code-review-graph status; echo "exit $?"` | `(eval):1: operation not permitted: code-review-graph` and `exit 127` | 1.74 USD |

Each pilot's side file read `partial` false, Claude Code 2.1.352, and one run whose `error` is null. The scaffold built the index outside the sandbox in both, since the scaffold runs as the user (phase 1's rows 1 and 2), so the clone held an index the session could not read.

**Why the sandbox stops it.** `evals/scripts/noninferiority.py#side_path` puts the extracted plugin tree's `bin/` and `.shims/` first on the side's PATH and keeps the caller's PATH after them, so the tool's directory did reach the session's PATH. The session runs the plugin's own commands from the tree's `bin/`, and the `git` shim from its `.shims/`, inside the same sandbox. A command whose file stands outside the plugin tree and outside the system's directories is refused at `exec`, as pilot 2 printed. This answers `frame/design.md` G11, which the frame left unverified: the sandboxed session's shell does not run a command installed under the scratch directory, nor under the system's temporary directory.

**What this means for the first run (#2008).** Its tool stood under its own scratch directory, as pilot 1's did. Its proofers called the command in none of 18 runs, so its record shows no refusal, but a proofer that had called it would have been stopped as pilot 1 was. That run could not have shown a saving whatever its sentence said.

**What a third run needs.** The command has to stand where the eval's sandbox lets the session run it. Two ways are open, and each is outside this frame:

- **The runner places the tool inside the plugin tree it extracts,** for example under the tree's `.shims/` beside the `git` shim, from a path given on the command line. That changes `evals/scripts/noninferiority.py`, which this frame keeps unchanged.
- **The tool is installed into a directory of the system the sandbox allows,** such as Homebrew's `bin/`. That writes outside the repository and the scratch directories on the owner's machine, so it is the owner's to allow.

Whether the second way is allowed by the sandbox at all was not tried.

**The tree.** `71020e76` takes the scaffold line out of the eight recorded cases and H1 out of `agents/proofer.md`, as *Scope* items 6 and 7 state for no reading. `git diff --quiet dacd5b74 HEAD -- evals/behaviour/proofer` exited 0 (row 11), and `git diff --quiet dacd5b74 HEAD -- . ':!agentory/threads/1797553874-a-graph-index-narrows-the-reading'` exited 0 (row 10). H6 is not written, since only outcome A writes it. By H7 the pull request says `Part of #1554`.

**The phase's suites.** Every test file under `tests/` whose text names `agents/` or `evals/behaviour`, with `tests/behaviour/test_every_tracked_file_meets_every_census.py`, run through `uv run --no-project tests/run_tests.py -q` over `71020e76` with this phase's records in the working tree: 2424 passed, 23 skipped. The `Fast checks` command's parts, `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check`, printed no finding; the last printed `all 227 check lines in 76 rule files hold`.
