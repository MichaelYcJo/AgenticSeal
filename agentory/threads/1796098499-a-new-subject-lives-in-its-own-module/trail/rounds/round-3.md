# Review round 3: 1796098499-a-new-subject-lives-in-its-own-module

```iadd
target: f15b5f15, fixes 15278f79..f15b5f15
```

This round verifies round 2's fix pass. The range runs from round 2's target `15278f79` to `f15b5f15` and holds no merge of the base (executed: `git log --merges --oneline 15278f79..f15b5f15` printed nothing). The code reviewed is the diff of `50e26e5f`, `e4189e38`, `a74c30ba` and `ba6f356b`, in `skills/code-review/scripts/chain_check.py` and `tests/skills/test_chain_check.py`. The records reviewed are the fold at `38f854db`, the records commit `d2bd4670`, and each record a later step acts on, read whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `pr.md`. The work item holds no `pr.<lang>.md`, and `Commit and pull request language` is English, so none is owed.

Facts carried from earlier rounds without re-deriving them: what the body arm refused at `bb8f64cc` for a `config.json` that will not read (round 2's prose), that `lib/file_length.py` refuses such a file whether or not it holds the key (round 2), and every confirmation rounds 1 and 2 wrote for code this range does not change. That covers A1 to A19, H1, H4, H5 and round 1's findings 2 to 4. Facts this round re-established: how `agentic gate` joins and quotes a check's output (`skills/verify/scripts/broad_gate.py:938-941`, `:962`), every way out of `main` and `_checked` at the target, and how GitHub's runner handles a workflow command on stderr.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-2#1
```
What holds: where the check stops with exit 2 after the file-length arm, its reason now stands inside the gate's quote, and the guide's notices are the last lines of stderr. `_checked` sets `code` to 2 before the `try` (`chain_check.py:2320`). The two returns of 0 or 1 set `code` before they return (`:2339`, `:2434`). A `GITCMD.Failed` raised inside the `try` now prints `main`'s line on stderr inside `_checked` (`:2436-2439`). The `finally` prints the notices on stderr where `code` is 2 and on stdout otherwise (`:2440-2443`) (read).

The close's `answer:` is a claim. This round checked it against the code at the target for the list the fix owed. The finding's block holds a `recurs:` line, so the fix owed each path into and out of the unit. The only path into `_checked` is `main` (`:2225`). The ways out, read from the code: before the arm, the four `return 2` at `:2240`, `:2244`, `:2251` and `:2255`, and a `GITCMD.Failed` that `main` reads (`:2226-2228`). None of these has printed a notice yet. After the arm, there are five `return 2`: `:2330`, `:2390`, `:2409`, `:2417` and `:2421`. There is also a `GITCMD.Failed` inside the `try`, the return where nothing is declared (`:2339-2340`), the last return (`:2434-2435`), and an exception the check does not catch. Each of these is in the `answer:`'s list, and a case holds each one. The six parameters of `test_names_each_grown_file_after_the_reason_the_check_stopped` (`tests/skills/test_chain_check.py:5445`) hold the five returns and the git failure. Round 1's two cases at `:5401` and `:5422` hold the two returns of 0 or 1. `test_names_each_grown_file_on_stderr_where_an_arm_raises` (`:5491`) holds the uncaught exception. The fix adds a branch and replaces no mechanism, and the defect is no race, so neither of those lists is owed. The `answer:` names no surviving mutant.

The cases can fail. With `chain_check.py` at `15278f79` and the cases at the target, all seven new cases failed (executed). Round 2's probe, written again from its `## Probes` row, does not rebuild the join as the case's `gate_joined` (`:4601`) does. It runs the check as a subprocess through the gate's own `broad_gate.run` and reads `Check.first_lines()`. At the target it exited 2, with "chain-check: cannot read the commits after main" as the second quoted line and the nine notices of grown files as the output's last lines. Against the check at `15278f79` it failed (executed). So the case's join matches the gate's at `broad_gate.py:962`.

The fix rests on GitHub's runner reading a workflow command written on stderr. The comment at `chain_check.py:2315-2316` states that as a fact, and `gaps.md:12` cites the runner's source. This round read that source at `4812b901` through `gh api`. `src/Runner.Worker/Handlers/ScriptHandler.cs:332-336` attaches a separate `OutputManager` to `OutputDataReceived` and to `ErrorDataReceived`. `src/Runner.Worker/Handlers/OutputManager.cs:77-91` passes every line holding the command prefix to `TryProcessCommand`, whichever stream it came on (read). Round 2's `## Not judged` row on that premise is answered by reading. The run itself stays the person's, as `gaps.md:12` names.

What matched: the module docstring at `chain_check.py:19-27` and the exit paragraph at `:154-158` state where the notices print at each exit, and `_checked`'s docstring at `:2231-2235` states which git failures it reads. Each statement agrees with the code (read). `git grep` on the old and new wording found no other statement of the order outside the work item's records (executed).

What matched: the fold at `38f854db` narrows the first bullet of `frame/plan.md` *Operational impact* (`frame/plan.md:80`) and D12 (`:45`) to a ready pull request that declares no work item, which agrees with round 2's reading. `pr.md:7` quotes the bullet. Each quote of `pr.md` stands word for word in the file it names (executed: a script that matches each quote against its source). `agentic pr-body` composed a body at the target with exit 0 (executed). The sentence `d2bd4670` adds to `changelog.md:3` states the same narrowed change. `gaps.md` gains one row, `:12`, and loses none.

What matched: each new test was read against its group. The new cases cover exit paths that round 1's two cases do not cover, and `agentic layout --pairs` names no pair that holds them (executed).

Outside the findings: `file_lengths` loads `lib/file_length.py` with no `try` (`chain_check.py:2155`). A module that raises while it loads would end the check with a traceback and exit 1, where the exit paragraph gives a reader that will not load exit 2. The check's other readers catch that (`:1435`, `:1854`). This round opens no finding on it. An absent file is already the loader's exit 2 (`lib/sibling.py:104-106`). A module that raises on load is a broken release that the suite stops. Either exit fails the pull request and the gate's chain arm, so no reader acts differently. The unit is phase 1's and lies outside this fix range. The docstring at `chain_check.py:25-27` wraps "where the" onto a line of its own. That only reads badly.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. The round ran `tests/skills/test_chain_check.py` and ruff on the two changed code files alone, and labels the suite `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, once the rounds settle |
| Whether the installed workflow refuses a file past the limit on GitHub Actions, how the runner renders an escaped path, and whether it turns a workflow command on stderr into an annotation. This round read the runner's source and ran nothing on GitHub | `frame/questions.md` Q1, `gaps.md:8`, `gaps.md:11`, `gaps.md:12` | a person, as Q1 names |
| What a proofer does under the tree's `agents/proofer.md`. This round ran under the installed definition, and its chain run printed no notice of a grown file, since this repository sets no `File length` key | `gaps.md:9` | the orchestrator, as phase 3's *Verified by* cell gives it |
| The cases on Linux and Windows | `gaps.md:10` | the orchestrator, reading the `tests` workflow's legs on the pull request |

Nothing is open after this round. Next come the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py -q`, in a clone at the target | 282 passed, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` on `skills/code-review/scripts/chain_check.py` and `tests/skills/test_chain_check.py`, in the clone | exit 0 for each |
| `git checkout 15278f79 -- skills/code-review/scripts/chain_check.py`, then `bin/test tests/skills/test_chain_check.py tests/skills/test_tmp_r3_exit2.py -q -p no:xdist -k "reason_the_check_stopped or where_an_arm_raises or tmp_reason"`, in the clone | 8 failed: the six parameters, the crash case and the probe; the file restored to `f15b5f15` with `git checkout` after |
| `bin/test tests/skills/test_tmp_r3_exit2.py -q -p no:xdist -s`: round 2's probe written again. It grows 9 files past a guide of 1 on the module's branch, has `routing_trailers` answer None in a wrapper script, and runs that script through `broad_gate.run` | exit 2 from the check; the quote's first two lines are the state line and "chain-check: cannot read the commits after main", and its last six are notices; the output's last nine lines are the notices; 1 passed |
| `gh api repos/actions/runner/contents/src/Runner.Worker/Handlers/ScriptHandler.cs?ref=4812b901` and the same for `OutputManager.cs` | `ScriptHandler.cs:332-336` attaches a separate `OutputManager` to each stream; `OutputManager.cs:77-91` passes each line holding the prefix to `TryProcessCommand` |
| `bin/agentic layout --pairs`, in the clone | exit 0; the only pair in `tests/skills/test_chain_check.py` is two older cases, and none of this range's |
| `python3 skills/code-review/scripts/chain_check.py --baseline c81160aa --root <the branch worktree> --worktree`, both the installed plugin's copy and the clone's, before the record was written | exit 0 from each; notices that round 2's fixed finding and the commits after its target are owed a verifying round, and that the work item holds no gate record or inspection; no notice at `frame/design.md` |
| `bin/agentic pr-body agentory/threads/1796098499-a-new-subject-lives-in-its-own-module --body <scratch>/body.md --base origin/release/next`, in the branch worktree | exit 0 |
