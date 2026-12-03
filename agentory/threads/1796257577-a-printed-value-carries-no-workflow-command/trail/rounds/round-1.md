# Review round 1: 1796257577-a-printed-value-carries-no-workflow-command

```iadd
target: a33857d7c against origin/release/next
```

The round reviewed the branch against `origin/release/next` at `78ea6452b`, its merge base, which the base had not moved past when the round read it. It read the code in the branch's worktree at `a33857d7c` and ran its probes in a `git clone --no-local` of the branch at the same commit, under the round's scratch directory. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, and both phase records. The work item keeps no keep file of the frame. No `agentory/parity.json` is declared. `agentory/config.json` sets no `File length` key, so no file-length notice applies.

## Findings

### 1. The `durations` step runs the wrapper as `python`, where H1 names `python3` for every step outside the `pytest` job

```iadd
severity: should
kind: handover mismatch
location: `.github/workflows/test.yml:235`
evidence: read `agentory/threads/1796257577-a-printed-value-carries-no-workflow-command/frame/design.md:37`, `agentory/threads/1796257577-a-printed-value-carries-no-workflow-command/frame/design.md:96`, `.github/workflows/test.yml:221-235`, `tests/workflows.py:102-105`; executed `git grep -n -F 'python lib/stop_commands.py python' -- .` at `a33857d7c`
```

Why it matters: H1 fixes the wrapper's interpreter word for word. It reads "`<interpreter>` is `python3`, or `python` in the steps of the `pytest` job". *Scope* item 7 says the same: "A step runs the wrapper as `python3 lib/stop_commands.py <command> ...`", and only the `pytest` job's steps run it as `python`. The `durations` job is a job of its own (`.github/workflows/test.yml:221`, `durations:`, `runs-on: ubuntu-latest`), and its step reads `python lib/stop_commands.py python .github/scripts/durations_union.py ...`.

The phase 2 record names this as a departure: it says the step "keeps the `python` interpreter its line already used". The claim holds for the inner command. It does not cover the wrapper's own interpreter, which H1 fixes. The step runs either way, because `actions/setup-python` puts both names on the ubuntu runner. The handover is the reason for the finding, not a broken run. A reader who adds a step by H1 or by the census's refusal text writes `python3`. A reader of the comment on `WRAPPER` in `tests/workflows.py:102-104` reads that `python` is the `pytest` job's alone, "because that job also runs on Windows". The `durations` step contradicts both.

The search printed this line and the phase 2 record's sentence. The record is an account no later step acts on, so the fix does not owe it a change. The changelog fragment's sentence "`python` in the steps of the `pytest` job" holds once the step reads `python3`. The search is a sample (contract rules 12 and 19). Running `git grep -n 'lib/stop_commands.py' -- .github templates` lists every wrapped step, and it shows no other step outside the `pytest` job that runs the wrapper as `python`.

```yaml
      - run: python3 lib/stop_commands.py python .github/scripts/durations_union.py --parts parts --count 4 --out .test_durations
```

```iadd
verdict: fixed 0fc12e4b8
answer: The step now runs `python3 lib/stop_commands.py python .github/scripts/durations_union.py ...`, and the comment on `WRAPPER` in `tests/workflows.py` says `python3`, and `python` in the steps of the `pytest` job alone. The class is every step running the wrapper by an interpreter word other than H1's, listed by `git grep -n "python lib/stop_commands.py" -- .github templates` after the fix: it prints the two `pytest`-job steps (`pip install`, `pytest`) alone, which H1 names, and nothing else. The census holds the wrapper's presence and not its interpreter word, which the frame leaves to H1 and the reader, so no case is added: the `bare` helper strips either word by design. I also corrected the phase 2 record's sentence that stated the old spelling.
```

### 2. Two of the chain check's refusal loops print through `emit`, and no case fails where either prints as before

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_chain_check.py:5665`, `skills/code-review/scripts/chain_check.py:2500`, `skills/code-review/scripts/chain_check.py:2517`
evidence: executed `python -m pytest tests/skills/test_chain_check.py tests/e2e/teammate -q -n auto` in the clone with `skills/code-review/scripts/chain_check.py:2500` and `:2517` put back to `print(CONSOLE.annotate(...))` (330 passed); executed `python -m pytest tests/skills/test_chain_check.py -q -n auto` with `:2500`, `:2517` and `:2617` put back (1 failed, at `test_queues_the_draft_notice_where_the_wrapper_names_a_queue`); executed `git grep -n -c AGENTIC_WORKFLOW_COMMANDS -- tests`; executed the probe of `## Probes`
```

Why it matters: *Scope* item 3 says each writer of G6 "print[s] each line `workflow_command` or `annotate` returns through *Scope* item 2's unit", and S7 says that with the queue variable set, each writer appends its workflow commands to the queue file and prints none of them. `chain_check.py` has four loops that print through `emit`. Line 2500 prints the `File length` refusals. Line 2517 prints the trailer refusals of a branch that no work item declares. Line 2617 prints the refusals of a declared branch, and lines 2634-2637 print the notices. The one S7 case in `tests/skills/test_chain_check.py` is `test_queues_the_draft_notice_where_the_wrapper_names_a_queue`. It is the only case of that file that sets the variable (`git grep -c` printed 2 lines in the file, both in that case). With the variable unset, `emit(line)` and `print(line)` print the same thing, so only a case that sets it can tell the two apart.

The phase 1 record claims "the case drives the notice loop and does not reach those three". The first mutant run shows that the case does reach line 2617. On a draft, `kind` is `notice`, and its `## Rule changes` problem prints there. Put back to `print`, line 2617 turns the case red. The second run puts lines 2500 and 2517 back to `print` and leaves line 2617 as it is. The module and the teammate flow then pass whole.

The two loops that no case holds print the gate's refusals. Under the wrapped hygiene step and the template's step, an edit that prints either one directly would put the `::error` line inside the stop. GitHub's runner would then show it as text in the log and drop it from the pull request's annotations. The step's verdict would stay red with nothing on the pull request to say why, and no case would fail. This is the *Regression test* row of `skills/code-review/SKILL.md` *Probes and regression tests*: the diff changed both lines, and no case holds the change.

The probe below is the case that should exist. It went red against the two-site mutant, with both refusals on stdout, and passed at the target. It belongs in `Test_main`, beside `test_refuses_an_unlisted_file_past_the_limit_where_nothing_is_declared`. It uses that file's `undeclared`, `limited`, `commit_saying`, `ROUTED`, `answered` and `check`, and needs no other change.

```python
    def test_queues_its_refusals_where_the_wrapper_names_a_queue(
        self, undeclared, capsys, monkeypatch, tmp_path
    ):
        """S7 of #1770, the two refusal loops the draft notice case does not
        reach: in CI, with `AGENTIC_WORKFLOW_COMMANDS` naming a file, the
        `File length` refusal and the trailer refusal of a branch nothing
        declares are appended there and neither is on stdout. Seen red with
        each loop printing as before."""
        root = undeclared
        limited(root)
        write(root, "a.txt", "a\n")
        named = commit_saying(root, "feat: a", f"IADD-Routing: {ROUTED}")
        answered(monkeypatch)
        monkeypatch.setenv("GITHUB_ACTIONS", "true")
        queue = tmp_path / "queue"
        queue.write_text("", encoding="utf-8")
        monkeypatch.setenv("AGENTIC_WORKFLOW_COMMANDS", str(queue))
        code, out = check(root, capsys)
        assert code == 1 and "::error" not in out, out
        queued = queue.read_text(encoding="utf-8").splitlines()
        assert any(x.startswith(f"::error file={LONG},") for x in queued), queued
        assert any(x.startswith("::error") and named[:8] in x for x in queued), queued
```

```iadd
verdict: fixed 0fc12e4b8
answer: The proofer's case is added as written, in `Test_main` beside the undeclared-branch case; it passes at HEAD. Shown red with `agentic mutate` over `chain_check.py`, one `--replace` for each of the three loops that print a refusal (the `File length` loop, the undeclared-branch trailer loop and the declared-branch loop), each put back to `print`: 3 mutants, 3 red, 0 survived. The class is every call of `emit` outside `lib/console.py`, listed by `git grep -n -E "emit\(" -- '*.py' ':!tests' ':!lib/console.py'` (a method of rule 12, since the unit has one name): `issue_claims_check.py:266`, `release_completeness_check.py:329` and `:339`, `rules_notices.py:58`, `unverified_check.py:291`, `release_mark.py:422` (the inline copy) with its two calls at `:576` and `:653`, and `chain_check.py:2500`, `:2517`, `:2617` and `:2634`; `durations_union.py` and `session_cost.py` define an `emit` of their own that prints no workflow command. Each site was mutated back to `print` and its module's cases run: `issue_claims_check`, `release_completeness_check` (both loops), `rules_notices`, `unverified_check`, `release_mark` (both calls) and `chain_check`'s notice loop were each red, so no other site is unheld; this commit already covers the class whole. The phase 1 record's sentence on which sites the S7 case reaches is corrected in `trail/phases/phase-1.md`. The account of the pass's closing read, from the builder's hand-back: it ran at `54bd2017d`, after the last fix and correction commit. The command, as typed: `python3 skills/implement/scripts/agentic.py range agentory/threads/1796257577-a-printed-value-carries-no-workflow-command --from a33857d7c --out <scratch>/crafter-2/fix-range.txt --fix-pass`, where `<scratch>` is the work item's scratch directory; it printed `range: a33857d7c...54bd2017d`, `402 lines`, `bytes: 43020 in the file, 35217 in its hunks, 7593 in its records` and `bound: 40 lines, printed hunks cut at it: 2`, and named `routing.md` and the three frame files as read by their hunks. The read stopped short of the file: it read `cut -c1-260 <range> | grep -v "^ " | head -150`, which printed every hunk header, every added and removed line and the round record's text, and not the context lines or the tail of the hunk of `tests/skills/test_chain_check.py`; in their place the builder read the new case in the file before committing it, and ran `bin/test tests/skills/test_chain_check.py tests/test_workflows.py tests/text tests/behaviour tests/e2e/teammate -q` (1414 passed, 16 skipped). The read found one statement HEAD contradicted, the phase 2 record's spelling of the `durations` step's wrapper, which `a9b09db72` corrects. The sample was `git grep -n "python lib/stop_commands.py" -- .github templates` and `git grep -n -E "emit\(" -- '*.py' ':!tests' ':!lib/console.py'`; prose that restates the interpreter rule in other words is the part it did not reach. It leaves standing the changelog's sentence that the wrapper runs as `python` in the steps of the `pytest` job, which holds at HEAD.
```

## Confirmations

What matched: H1 at `lib/stop_commands.py:117-149`, read against each sentence of the handover. The wrapper makes the queue file with `tempfile.mkstemp` before it writes the stop line. Where the file cannot be made, it writes one line on stderr, prints no stop line and returns 2. It draws the token from `secrets.token_hex(16)` and leaves it out of the command's environment, which holds the queue's absolute path. It runs the command with no shell, with the wrapper's stdin, and with stderr joined to stdout. After the command ends, it writes a line break, the resume line and the queued lines, then removes the file and returns the command's status. A wrapper that finds the variable already set prints neither line and replays nothing. Read, and executed through the CI run below.

What matched: H2 at `lib/console.py:162-180`. `emit` queues only a line that opens with `::` and holds no `\n` or `\r`, and prints every other line to its caller's `out`. The inline copy in `.github/scripts/release_mark.py:422-438` has no guard, but its only inputs are the two `workflow_warning` lines. Each of those opens with `::warning::`, and its escape (`release_mark.py:417`) turns `\r` and `\n` into `%0D` and `%0A`, so every line it queues meets H2's condition. The plain lines that `release_completeness_check.py` hands `emit` open with the writer's own words (`L \ D`, `D (carried`, `number read:`, `plugin.json:`, `feat: subject:`), never with a value. Read.

What matched: each writer of G6 prints its workflow commands through the unit, and its plain lines go where they went before. The writers are `issue_claims_check.py:266`, `release_completeness_check.py:329` and `:339`, `rules_notices.py:58`, `unverified_check.py:291`, `chain_check.py:2500`, `:2517`, `:2617` and `:2634`, and `release_mark.py:576` and `:653`. `git grep -n -E 'workflow_command\(|annotate\(|workflow_warning\('` over the tree outside `tests` printed no other caller that prints such a line. A search for `::` and `##[` in `.py`, `.yml`, `.yaml` and `.sh` files outside `tests` and `agentory/threads` printed no other writer that builds a command inline. The two `echo` lines of `hygiene.yml` stand outside the wrapper. Executed. Finding 2 covers the cases.

What matched: every `run:` step of `.github/workflows/*.yml` and `templates/setup/hygiene.yml`, listed through `tests/workflows.py#run_steps` at the target, is wrapped or carries H3's line, as the table under *Scope* gives it. The phase 2 record asks that each multi-line script be read for an unwrapped command beside a wrapped one. Its account was checked against the scripts:

- The version step prints both value lines through one wrapper run. `base is`, `nothing that ships changed` and the `::error::` refusal stay outside, and `exit 1` follows the refusal.
- In the release check step, the `base is` line stays outside.
- In the `mark` job's suite step, `git config` and `mkdir` print nothing.
- In the `release-report` step, the two `git worktree add` lines are wrapped.

Executed for the listing, read for each script.

What matched, with one claim that differs: the table row for `release-report` says that every command but the two `git worktree add` lines sends its stdout to a file, the job summary or a `$(...)`. `gh run download "$run" -n test-durations -D ...` (`.github/workflows/test.yml:320`) does not redirect its stdout, and neither do `back=4`, `since=()` and `: >`. None of them prints a value the step does not form. `gh run download` writes the artifact to the directory it names. On failure, its stderr names the artifact and the run id, both formed by the step, which is the row's own reason for leaving the step's stderr unwrapped. No reader of the row would act differently, so the difference is no finding. Read.

What matched: H3 and *Scope* item 8 at `tests/behaviour/test_every_run_step_runs_through_the_stop.py:50-82`. The census refuses a step that runs no wrapper and has no exemption. It refuses an exemption over a wrapped step, and an exemption over no `run:` step. The exemption must stand directly above the step's `- ` line at that line's indent. The census reads each script with its shell comments off, and the case declares no `TARGET`. Read.

What matched: *Scope* items 5 and 9 and the frame's `## Removes`. `tests/conftest.py:348` pops the variable at import. `release_milestone.py`'s docstring and S2's docstring say what *Scope* item 9 says. The assertion that no line opens with `::` is gone from `test_refuses_a_mismatch_by_naming_the_number_and_each_title`. The probe job `stop-probe` is gone from `.github/workflows/test.yml`: `git grep -n -i 'stop-probe\|stop_probe' -- .github` printed nothing. Executed for the search, read for the rest.

What matched: the fix pass `f8a01f817`. The account says it was not shown red, since the failure needs Windows. The inner program of `test_accepts_an_inner_wrapper_that_stops_nothing_and_queues_outward` now receives the library's path as `sys.argv[1]`, so no path stands in a string a second interpreter parses. In the dispatched `tests` run 47011021755 at `a33857d7c`, `gh run view` printed `success` for each of the four Windows legs, where run 47008335915 had failed this case on one of them. The log of the leg `--splits 4 --group 2` shows `::stop-commands::***` and `::***::` around both of the `pytest` job's wrapped steps, and `1444 passed, 7 skipped`. Executed (`gh run view 47011021755`, `gh run view --job <id> --log`). The orchestrator reads that run as the row of `gaps.md` names it. The round does not close the row.

What matched: the account of S14 in the closed row of `gaps.md`. The round did not re-read run 47008335915's annotations. It names the row as the orchestrator's reading of that run.

Two cases assert a property and pin no guard, as the phase 1 record says itself. `test_refuses_to_print_a_resume_line_for_a_wrapper_a_signal_ended` (`tests/lib/test_stop_commands.py:171`) ends the wrapper with `SIGKILL`, which no handler can catch. A run cancelled on GitHub sends `SIGINT`, which raises `KeyboardInterrupt` in `pump` and so skips the resume line at `lib/stop_commands.py:136`. No case drives that path. `test_refuses_the_command_a_view_of_the_token` holds the property of any wrapper that leaves the token out of the environment. The frame states the behaviour of each case, S6 and H1, and the code keeps it, so neither gap is a finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The pull request's own `hygiene` and `tests` runs, read for the stop and resume lines with the token masked and for each step's verdict (S14's second half) | `gaps.md` `## Not verified`, third row | the orchestrator |
| The `label-merged-on-release-branch` run that the merge into the release branch starts, and the release's own `publish-release` and `close-issues-on-release` runs | `frame/questions.md` Q1; `gaps.md` `## Not verified`, fourth row | the orchestrator for the first, a person for the release's runs |
| The full suite, the repository-wide lint and format, and the typecheck at the target, which the round labels `unverified` | contract rule 2 | the orchestrator, at the broad gate |

## Probes

| Command | Result |
|---|---|
| `python -m pytest tests/skills/test_chain_check.py -q -n auto`, in the clone, with `chain_check.py:2500`, `:2517` and `:2617` put back to `print(CONSOLE.annotate(...))` | 1 failed, 322 passed: `test_queues_the_draft_notice_where_the_wrapper_names_a_queue` failed on its `"::notice" not in out` assertion, with the `## Rule changes` problem on stdout |
| `python -m pytest tests/skills/test_chain_check.py tests/e2e/teammate -q -n auto`, in the clone, with only `:2500` and `:2517` put back | 330 passed |
| `python -m pytest tests/skills/test_tmp_chain_queue.py -q -p no:xdist -k test_tmp`, the case of finding 2 in a probe file, run against the two-site mutant and then against the target | red against the mutant, failing on `assert code == 1 and "::error" not in out` with the `File length` refusal and the trailer refusal both on stdout; 1 passed against the target |
