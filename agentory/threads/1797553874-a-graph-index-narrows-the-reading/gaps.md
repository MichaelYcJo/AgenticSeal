# Closing memo: 1797553874-a-graph-index-narrows-the-reading

## Not verified

```aicd
unverified: 1
item: Rows 3 to 7: the paid run of `frame/design.md` H3, read by H4 and H5
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: on 2026-12-18 the orchestrator took H3 as the correction rows of `frame/plan.md` *Judgments of the run* give it, and H5 read outcome B (`trail/phases/phase-2.md`). Pilot 1: `UV_TOOL_DIR=<scratch>/uv-tools UV_TOOL_BIN_DIR=<scratch>/crg-bin uv tool install --python <python> code-review-graph==2.4.0` exited 0, then `PATH="<scratch>/crg-bin:$PATH" python3 evals/scripts/noninferiority.py run --agent proofer --rev 60083386 --suite-rev 60083386 --model claude-opus-5-5 --runs 1 --case '*seeded-55b66958*' --out <scratch>/pilot-proofer.json` exited 0, 1.73 USD; its `status` call printed `127` alone. Pilot 2: the same install under `<tmp>/crg-1797553874` and the same `run` with that `crg-bin` on PATH and `--out <scratch>/pilot2-proofer.json` exited 0, 1.74 USD; its `status` call printed `(eval):1: operation not permitted: code-review-graph` and `exit 127`. Pilot 3: `PATH=".git/crg/bin:$PATH" python3 evals/scripts/noninferiority.py run --agent proofer --rev 60083386 --suite-rev c6897077 --model claude-opus-5-5 --runs 1 --case '*seeded-55b66958*' --out <scratch>/pilot3-proofer.json` exited 0, 2.26 USD; its `status` call printed `0` and its two `impact` calls printed the index's answer. Step 2: `git diff --name-only 6f79913f 1e6bc1ba -- . ':!agentory' ':!evals/behaviour'` printed `agents/proofer.md` alone. Step 4: `PATH=".git/crg/bin:$PATH" python3 evals/scripts/noninferiority.py run --agent proofer --rev 1e6bc1ba --suite-rev 1e6bc1ba --model claude-opus-5-5 --runs 2 --out <scratch>/sentence-proofer.json` exited 0, `partial` false, not cut short, 18 runs with `error` null, 32.23 USD. Step 6: the same with `--rev 6f79913f` and `--out <scratch>/base-proofer.json` exited 0, `partial` false, not cut short, 18 runs with `error` null, 32.22 USD. Step 7: both side files copied to `evals/`, then `python3 evals/scripts/noninferiority.py compare --agent proofer --phase 1 --old <dir>/evals/base-proofer.json --new <dir>/evals/sentence-proofer.json --out <dir>/evals/proofer-phase-1.md` exited 0 and wrote `Verdict: fail`. H4's counts, read by `python3 <scratch>/count_calls.py <scratch>/<side>-proofer.raw/traces` over each trace's shell calls whose command holds `code-review-graph`: on the sentence side, `status` 1 call in each of 17 runs and none in `seeded-7a8899d5`'s first; `impact` or `query` answered in 15 of the 16 recorded runs; a command-not-found message in the rule case's second run alone; no other subcommand. On the base side, no call in any of 18 runs. The spend in all was 70.18 USD (the orchestrator)
```

```aicd
unverified: 2
item: The suite over the whole tree, and the repository-wide lint and typecheck
answerer: the orchestrator's broad run
state: closed
closure: settle, answered: the broad run `trail/gate.md` records, run 63af999a against 6f79913f, and the checks of #2029 at `e61d2fc80`, where lint and the pytest legs on ubuntu-latest and windows-latest passed
```

```aicd
unverified: 3
item: The phase's cases on Linux and Windows: every run of this phase was on one macOS machine
answerer: the pull request's checks (`.github/workflows/test.yml`, which runs on `pull_request`)
state: closed
closure: settle, answered: the checks of #2029 at `e61d2fc80`, where the pytest leg on ubuntu-latest and the four windows-latest legs passed
```

## Not done

- The framer's cases are not run: the approved spend names the proofer's cases, and the issue's *Done when* gives the framer's sentence to the proofer's reading (`frame/design.md` *Scope*, Out).
- The run measured one reading of the index, H1's directed call. A bare permission was answered against in `frame/questions.md` Q2, and the first run on this issue (#2008) saw it acted on in none of 18 runs.
