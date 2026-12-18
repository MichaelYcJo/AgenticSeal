# Closing memo: 1797553874-a-graph-index-narrows-the-reading

## Not verified

| Item | Who must answer |
|---|---|
| closed Rows 3 to 7: the paid run of `frame/design.md` H3 at `<I>` `60083386` against `<W>` `dacd5b74`, read by H4 and H5 | on 2026-12-18 the orchestrator took H3 to step 3 and the run stopped there with no reading, by H5's third **No reading** clause. Step 1: `UV_TOOL_DIR=<scratch>/uv-tools UV_TOOL_BIN_DIR=<scratch>/crg-bin uv tool install --python /opt/homebrew/bin/python3 code-review-graph==2.4.0` exited 0. Step 2: `git diff --name-only dacd5b74 60083386 -- . ':!agentory' ':!evals/behaviour'` printed `agents/proofer.md` alone. Step 3, pilot 1: `PATH="<scratch>/crg-bin:$PATH" python3 evals/scripts/noninferiority.py run --agent proofer --rev 60083386 --suite-rev 60083386 --model claude-opus-5-5 --runs 1 --case '*seeded-55b66958*' --out <scratch>/pilot-proofer.json` exited 0, `partial` false, one run, `error` null, 1.73 USD. Pilot 2, the correction row of 2026-12-18 in `frame/plan.md` *Judgments of the run*: the same install with `<tmp>/crg-1797553874` in place of `<scratch>`, then the same `run` with `PATH="<tmp>/crg-1797553874/crg-bin:$PATH"` and `--out <scratch>/pilot2-proofer.json`, exited 0, `partial` false, one run, `error` null, 1.74 USD. H4's counts, read from each trace's shell calls whose command holds `code-review-graph` by `python3 <scratch>/count_calls.py <scratch>/<pilot>-proofer.raw/traces`: pilot 1, `status` 1 call, which printed `127`; `impact` or `query` answered 0; refused or missing 1; other subcommand 0. Pilot 2, `status` 1 call, which printed `(eval):1: operation not permitted: code-review-graph` and `exit 127`; `impact` or `query` answered 0; refused or missing 1; other subcommand 0. Steps 4 to 7 did not run, so no side file and no `compare` record stand in `evals/`, and both pilots' side files and traces stay in `<scratch>` (the orchestrator) |
| The suite over the whole tree, and the repository-wide lint and typecheck | the orchestrator's broad run |
| The phase's cases on Linux and Windows: every run of this phase was on one macOS machine | the pull request's checks (`.github/workflows/test.yml`, which runs on `pull_request`) |

## Not done

- The framer's cases are not run: the approved spend names the proofer's cases, and the issue's *Done when* gives the framer's sentence to the proofer's reading (`frame/design.md` *Scope*, Out).
- Neither way to let the eval's sandbox run the command is taken: the runner placing the tool inside the plugin tree changes `evals/scripts/noninferiority.py`, and an install into a directory of the system is the owner's to allow (`trail/phases/phase-2.md`).
