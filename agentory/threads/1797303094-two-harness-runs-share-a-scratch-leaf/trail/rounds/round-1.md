# Review round 1: 1797303094-two-harness-runs-share-a-scratch-leaf

```iadd
target: def997d3 against ead72190
```

This is the work item's first round, so no earlier round carries a coordinate or a verdict into it. The repository declares no `agentory/parity.json`, so no parity review applies. Stage 1 read issue #1980, `routing.md`, the diff `ead72190..def997d3` and the code it calls: every shell script of `docs/experiments/2026-12-10-iadd-against-vanilla/` whole, and the places where the folder's Python scripts start a process or list files. One slip in the order of reading: at stage 1, a `git grep -n "run-claude\|CLAUDE_CODE_TMPDIR"` over the whole tree printed lines of `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` beside the code's lines. The stage 1 answers below rest on the issue, the diff, the scripts and the two probes, and not on those lines.

S2 promises that each script's session "receives the same arguments as at `ead72190`". The cases pin only part of each argument list. `tests/docs/test_run_claude.py:232` checks that `lean.sh` passes `-p` first and no `--resume`, and `tests/docs/test_run_claude.py:284` checks that `review.sh` passes `-p` and `--model claude-opus-5-5`. So a later edit that drops `--settings` or `--output-format json` from a start would pass every case. This is no finding: the diff replaces only the command word of each start, `claude` becoming `"$E/run-claude.sh" "$R"`, and leaves every argument after it as the base wrote it (read `git diff ead72190..def997d3 -- docs/`). The parts the diff could disturb are pinned: the prompt's position, `--resume` and its session id, `--plugin-dir`, and the exact list `run-claude.sh` passes on (`tests/docs/test_run_claude.py:158`).

## Findings

No finding.

## Confirmations

What matched: whether the change does what the issue asks, for the part the tree holds. Every start of a Claude Code session in the folder goes through `run-claude.sh`: `run.sh:8`, `run.sh:11`, `lean.sh:21`, `resume.sh:9` and `review.sh:7`. `run-claude.sh:6-9` sets `CLAUDE_CODE_TMPDIR` to the absolute path of `<run directory>/tmp`, and the run directory is named after the run, `$E/<run>` or `$E/blind-<pair>-<rv>`. The list of starts is whole by taking the folder apart at `def997d3`: each `.sh` file was read whole, and in each `.py` file every `subprocess`, `os.system` and `Popen` call was read (executed `grep -n -E "subprocess|os\.system|Popen" *.py` in the folder). None of them starts `claude`. `chain.sh` and `iadd-one.sh` start sessions only through `run.sh`, `lean.sh` and `resume.sh`. Whether Claude Code then puts the scratchpad under that root is a row of `## Not judged`.

What matched: whether what worked before still works. The diff changes only the command word of each start. The arguments, the redirections and the lines that write `exit`, `steps.log` and the turn lines are as at `ead72190` (read `git diff ead72190..def997d3 -- docs/`). `exec claude "$@"` at `run-claude.sh:9` passes on standard input, output and error and gives back `claude`'s exit status. `$R/tmp` stands beside `$R/owlery` and outside it, so no clone's `git status` lists it, and `blind.sh:10-15` reads only `$E/$run/owlery` and `$E/$run/base`. No Python reader of the folder lists the entries of a run directory: `actsum.py:38` globs `*.cut.json`, `carry.py:191` globs under `$TRANSCRIPTS`, and `records.py:265` and `timeline.py:130` glob under a transcript's directory (read). `lean.sh:23` logged `exit 0` for every step before the change and still does, which the second probe shows.

What matched: whether the tests protect the change. The seams the diff touches are the five calls into `run-claude.sh` and `run-claude.sh`'s `exec` of `claude`. `trail/phases/phase-1.md` claims a break of each call, made plain `claude` and given `$E` in place of the run directory, and a five-mutant run on `run-claude.sh`. Reading settles each break without running it again. The cases assert that the root is `<run>/tmp` resolved, at `tests/docs/test_run_claude.py:206-207`, `:231`, `:272` and `:283`. A plain `claude` logs `ROOT=unset` and `$E` gives `<E>/tmp`, so each break fails a case. The tests command named in the claim runs the one file that holds both sides of each seam.

What matched: whether the hand-over's label of the broad gate is honest. `gaps.md` *Not verified*, second row, names the orchestrator for the suite, the lint and the format check over the whole tree, and states what the phase ran in their place (read).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether Claude Code puts a session's scratchpad under `CLAUDE_CODE_TMPDIR`, also when the session's working directory lies inside another session's scratchpad. This is the issue's *Done when* on the platform (S3, S7, Q1). The cases run a stand-in `claude`, which holds only that the variable is set. | `gaps.md` *Not verified*, first row; `frame/questions.md` Q1 | the orchestrator, by its run on the real path |
| Whether a long root stops a session through its Unix socket paths. The first probe found Claude Code 2.1.347 strings that tell a user to "set CLAUDE_CODE_TMPDIR or $XDG_RUNTIME_DIR to a shorter directory" when a socket path passes "max ~104 bytes", and the string "[uds-messaging] Failed to start". A run directory inside a scratchpad gives the longest roots, and the plan's run on the real path makes such a directory. No read settles whether a `claude -p` session stops there or loses only its messaging socket. | `docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh:7`; `frame/plan.md` *Phases*, phase 1, *Verified by* | the orchestrator: its run on the real path reads each run's `run.err` for such a message, and reads a session that stopped there as a failure of the run, not as a pass |

## Probes

| Command | Result |
|---|---|
| `python3 -I <scratch>/test_tmp_binary_search.py <claude executable>`, where `<scratch>` is this round's scratch directory and `<claude executable>` is the Claude Code 2.1.347 executable: an `mmap` search for `CLAUDE_CODE_TMPDIR` and `/scratchpad` that prints 400 bytes on each side of each hit | Strings found: "restart Claude Code with CLAUDE_CODE_TMPDIR set to a directory on another one"; "Try a shorter --messaging-socket-path, or set CLAUDE_CODE_TMPDIR or $XDG_RUNTIME_DIR to a shorter directory"; "the path is too long for a Unix socket (max ~104 bytes)"; and the pattern `claude(-\d+)?/([^/]+/<uuid>\|s/\d{12})/scratchpad/`. No string found says how Claude Code picks the scratchpad of a session whose working directory lies inside another scratchpad. |
| `bash <scratch>/test_tmp_status_after_substitution.sh`: a function that returns 3, then an `echo` of `lean.sh:23`'s shape, then the function again and an `echo` of `resume.sh:12`'s shape | `lean-shape: ... exit 0` and `resume-shape: turn 1 exit 3`. `lean.sh:23` logs the status of its own `$(date ...)`, as the correction row of `frame/plan.md` *Judgments of the run* and `gaps.md` *Not done* state. `resume.sh:12` and `review.sh:8` read `$?` before their substitution, so they log `claude`'s status. |
