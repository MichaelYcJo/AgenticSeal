# Closing memo: 1797320446-agents-grep-where-a-graph-index-stands

## Not verified

| Item | Who must answer |
|---|---|
| closed The paid run of `frame/design.md` H3: the with side and the without side of the proofer suite at Opus, two runs of each case, at the commit phase 1's Status cell names and the commit `frame/design.md` *Data & interfaces* defines as `<W>`, their records under this work item's `evals/` directory, and the counts of H4 | The with side only, as the correction row of `frame/plan.md` dated 2026-12-16 gives it. From `<root>`, with `<scratch>` the orchestrator's scratch directory: `UV_TOOL_DIR=<scratch>/uv-tools UV_TOOL_BIN_DIR=<scratch>/crg-bin uv tool install --python <python> code-review-graph==2.4.0`; `git diff --name-only f0ad3b7a 28e03510 -- . ':!agentory' ':!evals/behaviour'` printed `agents/proofer.md` alone; `PATH="<scratch>/crg-bin:$PATH" python3 evals/scripts/noninferiority.py run --agent proofer --rev 28e03510 --suite-rev 28e03510 --model claude-opus-5-5 --runs 2 --out <scratch>/with-proofer.json` exited 0, `partial` false, 18 runs of 9 cases with no run's `error` set, 31.86 USD; its side file is `<dir>/evals/with-proofer.json`. `<I>` is `28e03510`, `<W>` is `f0ad3b7a`. H4's counts, read from each tool call of the 18 traces under `<scratch>/with-proofer.raw/traces/`: a call of `code-review-graph` that printed the index's answer, 0 runs; a call that printed `No graph found` or a command-not-found message, 0 runs; no call, 18 runs. One run (`017.jsonl`) listed the scaffold's `.code-review-graph` directory with `ls` and read `graph.db` there, and called the command in none. The without side and `compare` were not run, so no `Verdict` and no token comparison stands |
| closed Whether the eval hands the scaffold the PATH that holds the tool's bin directory (`frame/design.md` G7) | The with side's run above: each of the eight recorded scaffolds runs `code-review-graph build -q` under `set -eu`, and every one of the 18 runs carries no `error`, so the scaffold reached the command on the side's PATH and the build exited 0. `017.jsonl` lists `graph.db` in the scaffold's directory |

## Not done

Whether the sandboxed session's shell runs a command installed under the scratchpad (`frame/design.md` G7, its second half) was not shown: no with-side run called the command. In outcome B no sentence naming the command ships, so nothing in this work item stands on it.


`changelog.md` is not written in phase 1. `frame/plan.md` *Phases* makes phase 2 the last phase, and the fragment states what ships, which waits on the paid run's reading (`frame/design.md` H5). Phase 2 writes it.
