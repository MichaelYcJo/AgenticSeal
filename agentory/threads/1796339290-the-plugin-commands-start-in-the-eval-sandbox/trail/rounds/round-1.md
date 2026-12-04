# Review round 1: 1796339290-the-plugin-commands-start-in-the-eval-sandbox

```iadd
target: d4ebe9c3d against origin/release/next
```

The range is the whole branch from `f8d890656`: the routing, the frame at `82f845a51`, the orchestrator's reading row at `2c78f8a80`, phase 1 (`2fbb02e0d`, `dc4f90c45`) and the records at `dbd80c4da` and `d4ebe9c3d`. This is the first round, so no fact is carried from an earlier record; every coordinate below was opened at the target. No `agentory/parity.json` is declared.

The axes fixed before the read were the table's, and three of this change's own: the boundary between the home directory and the interpreter's prefix with links on either side, a `python3` that the operating system cannot start, and what the module's cases read of the host.

## Findings

### 1. A `python3` the operating system cannot start ends `run` in a traceback with exit 1, where the docstring and the README promise exit 2 and the refusal's message

```iadd
severity: should
kind: frame gap
location: `evals/scripts/noninferiority.py:231`
evidence: executed `bin/test tests/evals/test_tmp_refuse_probe.py -q -s -p no:xdist` in the round's clone; read `evals/scripts/noninferiority.py:46`, `evals/scripts/noninferiority.py:216`, `evals/README.md:19`; executed `git grep -n -F -e 'cannot answer' -e 'cannot print' -e 'exits nonzero when asked' -- evals agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox tests/evals`
```

Why it matters: `refuse_home_python` finds `python3` with `shutil.which`, which checks only that the file is executable, and then starts it with `subprocess.run` at `evals/scripts/noninferiority.py:231` with no `try`. A file the kernel will not start raises instead of exiting. The probe put an executable `python3` with no `#!` line on the side's PATH and got `OSError: [Errno 8] Exec format error`. A `python3` whose `#!` line names a missing interpreter gave `FileNotFoundError`. Run as a command, the first case ended with a traceback and exit 1. A binary built for another CPU, on a Mac with no Rosetta, takes the same path.

This is a new failure path of the change. Before it, such a machine went on to `claude plugin eval`. Now `run` exits 1, which the module's `Exit codes` paragraph reads as "the record's verdict is not `pass`". The orchestrator reads `run`'s exit by that paragraph, as H1's *Read by* cell says. The person sees a traceback and not the advice. The build's own texts promise more than the code does: the module docstring (`evals/scripts/noninferiority.py:46`, "cannot print its base prefix"), the function's docstring (`:216`, "one that cannot print its prefix, stops the run too") and `evals/README.md:19` ("where it cannot answer") all state exit 2 for this case. The `git grep` above printed those two lines and H1, S3 and `changelog.md:3`. H1 and S3 state "exits nonzero when asked", which a process that never started does not do. The search missed `:46`, which breaks its phrase across two lines, so it is a sample of the wording.

The frame neither decides nor leaves this case. H1 names three conditions, A10 leaves to the build only how the prefix is asked and where the check stands, and S3's title says "one that cannot answer" while its *Given* says "exits nonzero". The build's choice, to let the exception through, shows at `:231`. The reader that breaks is the orchestrator, which reads exit 2 as nothing ran.

```text
The choice the frame leaves open: what `run` does on macOS where the
`python3` the side's PATH names is found but cannot be started.
Either it refuses like a `python3` that exits nonzero: one message naming
the interpreter and the error, exit 2, and a case in
`Test_refuse_home_python` whose fake `subprocess.run` raises `OSError`.
H1, S3, `changelog.md` and the three texts above then keep their present
words, or say "cannot start or exits nonzero".
Or it lets the error through, and the module docstring at
`evals/scripts/noninferiority.py:46`, the function's docstring at `:216`
and `evals/README.md:19` stop promising exit 2 for an interpreter that
cannot answer.
```

```iadd
verdict: fixed bfc375175
answer: Built A14 as folded. `refuse_home_python` wraps the `subprocess.run` in `try`, and an `OSError` prints `<python> cannot start: <error>; <advice>` and exits 2, with no traceback. The new case `test_refuses_an_interpreter_the_operating_system_cannot_start` made the fake `subprocess.run` raise `OSError(8, "Exec format error")`, and it was red against the code at d4ebe9c3d (the error passed out of the unit, 1 failed, 8 passed) and green after. A second `agentic mutate` mutant, `except OSError` replaced by `except ZeroDivisionError`, was red. On the real path, a `python3` file of text with no `#!` line first on a PATH with no `claude` made `noninferiority.py run` exit 2 with the interpreter and `[Errno 8] Exec format error` in its message, from a clone at bfc37517. The module docstring, the function's docstring, `evals/README.md` and `changelog.md` now say the interpreter may fail to start; the paths other than the code are named here because the finding's `location:` names only the code. The evidence command `git grep -n -F -e 'cannot answer' -e 'cannot print' -e 'exits nonzero when asked'` over the paths it names still prints H1 and S3 of `frame/design.md` and the case names of `tests/evals/test_noninferiority.py`; the folded H1 and S3 say it, and the case names hold the nonzero-exit case, which stands. I read the range with `agentic range agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox --from d4ebe9c3d --out <scratchpad>/1796339290-the-plugin-commands-start-in-the-eval-sandbox/fix-1/range.txt --fix-pass` at HEAD bfc375175; the command printed `range: d4ebe9c3d…..bfc375175…`, `bound: 40 lines`, and the file has 433 lines. I read every printed hunk except lines 330 to 411, the hunks of the new cases of the test file, which I wrote and ran, and read `gaps.md` and `changelog.md` whole. Where a sentence of the phase record, which states the phase at its own commit, now differs: `trail/phases/phase-1.md` *Mutation* lists seven mutants and A10's account says the interpreter is started under the side's PATH, and HEAD has a ninth and tenth case and a `try` around that start; those sentences state the commit that closed the phase. The phase record's claim that the three cases left green by the stub take their red from the platform guard's removal is wrong for `test_accepts_a_saved_side_with_no_read_of_python3`, as the round's confirmations say; that case's red is a `run_side` that calls the unit before its `--from-raw` branch, and the phase record stays as it reads. Narrow set: `bin/test tests/evals/test_noninferiority.py -q` gave 181 passed and `bin/test tests/text tests/behaviour -q` gave 1081 passed, 19 skipped. The real-path runs gave exit 2 for the uv interpreter, `claude is not on PATH` for Homebrew's, and exit 2 for the file with no `#!` line. The broad gate stays the orchestrator's.
```

### 2. No case holds that the home directory is compared with its links resolved

```iadd
severity: should
kind: promise not shown
location: `tests/evals/test_noninferiority.py:600`, `evals/scripts/noninferiority.py:246`
evidence: executed `bin/test tests/evals/test_noninferiority.py -q -p no:xdist -k Test_refuse_home_python` in the round's clone with `:246` patched to `home = os.path.expanduser("~")`, before and after adding the case below
```

Why it matters: H1 says the prefix is under the home directory "symlinks resolved", for the prefix and for the home directory alike, and S1 refuses "as H1 states". `evals/scripts/noninferiority.py:246` resolves the home directory with `os.path.realpath`, which keeps the promise. No case holds it. With `:246` patched to drop `os.path.realpath`, all seven cases of `Test_refuse_home_python` passed on macOS. pytest hands each case a `tmp_path` whose links are already resolved, so the `HOME` the cases set is never a link. The case at `tests/evals/test_noninferiority.py:600` holds only the prefix's side, a prefix that reaches the home directory through a link.

The phase record's mutation run lists seven mutants (`trail/phases/phase-1.md` *Mutation*), and none of them removes this call. Without a case, a later edit can drop the resolution unseen. A home directory reached through a link then lets a pyenv interpreter through on the platform the refusal exists for.

The case below was added in the round's clone. It failed against the patched `:246` and passed against the code at the target.

```python
    def test_refuses_a_prefix_under_a_home_directory_reached_through_a_link(
        self, monkeypatch, tmp_path, capsys
    ):
        real = tmp_path / "real-home"
        prefix = real / ".pyenv" / "versions" / "3.12.11"
        prefix.mkdir(parents=True)
        self.interpreter(monkeypatch, tmp_path, str(prefix))
        home = tmp_path / "linked-home"
        try:
            home.symlink_to(real, target_is_directory=True)
        except OSError:
            pytest.skip("this machine makes no symlink")
        monkeypatch.setenv("HOME", str(home))
        monkeypatch.setenv("USERPROFILE", str(home))
        assert str(prefix) in self.refused(capsys)
```

It goes after `test_refuses_a_prefix_that_reaches_the_home_directory_through_a_link` in `Test_refuse_home_python`. Its one OS boundary is the symlink, and a machine that makes none skips the case, as it skips the case beside it.

```iadd
verdict: fixed bfc375175
answer: Added `test_refuses_a_prefix_under_a_home_directory_reached_through_a_link` after the case beside it, as the record gives it. It is red against the mutant the record names: `agentic mutate` of `home = os.path.expanduser("~")` in place of the `os.path.realpath` form ran `-k Test_refuse_home_python` and the mutant was red, none survived. It was green against the code, as the record says, so its red is the mutant's.
```

### 3. *Operational impact* states no prompt budget, and no reason why blocking more is the cheaper mistake

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/frame/plan.md:51`
evidence: read `CONTRIBUTING.md` *What a change to a gate must carry*, `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/frame/plan.md:51`, `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/frame/design.md:149`, `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/gaps.md:3`, `skills/code-review/scripts/pr_body.py:290`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* calls a gate what "decide[s] whether someone's pull request or run goes ahead", and this refusal decides whether an eval run goes ahead. The frame itself cites that section for `## Removes`. The section asks a pull request for a stated failure direction with why that direction is the cheaper mistake, a prompt budget, and the platforms not tested. It places them in `frame/plan.md` *Operational impact*, which `agentic pr-body` copies into the body (`skills/code-review/scripts/pr_body.py:290`). `templates/records/sdd-plan.md` *Operational impact* asks the same, where no other copied record holds it.

The section at `frame/plan.md:51` says the run now refuses, which is the direction, and nothing else of the three. Nothing copied states the prompt budget. `gaps.md` `## Not verified` names the Linux and Windows legs, so the platforms are answered there. Why a wrong refusal is cheaper than a wrong pass stands in the A1 row of *Alternatives considered*, which the body does not copy. Acting on the body, the person who merges reads no answer to two of the questions the contribution guide asks of a gate.

```markdown
On a macOS machine whose first `python3` has its base prefix under the home
directory, a pyenv or uv install among them, `noninferiority.py run` now
refuses the side with exit 2 until the person puts a `python3` at or above
the floor, installed outside the home directory, first on `PATH`. No
migration, environment variable, dependency or version move.

- The refusal blocks more. A wrong refusal stops a run that a later Claude
  Code would have let a home interpreter finish, and its message says what to
  put first on `PATH`. A wrong pass spends paid sessions whose graders measure
  the sandbox and not the agent (`frame/design.md` G1). On a Mac whose only
  interpreter at the floor lies under the home directory, every `run` is
  refused until another is installed.
- Prompt budget: the change puts no question in front of a person. The
  refusal is one message and exit 2.
```

```iadd
verdict: fixed 3a59966fc
answer: Closed by the framer's fold at 3a59966fc, which adds to `frame/plan.md` *Operational impact* the failure direction (the refusal blocks more, with why a wrong refusal is the cheaper mistake against a wrong pass that spends paid sessions) and the prompt budget (no question put to a person), and rewrites A1's verdict to point there. This pass changed nothing for it. The platforms not tested are answered in `gaps.md` `## Not verified`, as the finding says.
```

## Confirmations

What matched: H1 against `evals/scripts/noninferiority.py:210`, read word for word. `run_side` calls the unit with `env["PATH"]`, the PATH `side_path` builds, immediately before `call_eval` (`:508`). It finds `python3` there with `shutil.which(..., path=path)` and starts it under that PATH. It refuses with one message and exit 2 for no `python3`, a nonzero exit, and a prefix under the home directory with both sides resolved (`:246`, `:247`). A refused run leaves the `finally` that removes the work directory before `saved_dir` is reached, so neither `--out` nor `<out>.raw/` is written. Each message carries the sandbox sentence H1 asks for.

What matched: the `chosen` rows. A1's refusal stands before the first session. A7's unit stands beside `side_path` and `write_git_shim` in the same file. A9's message names the prefix and not a `libpython` file. No logic of the subject went elsewhere (read).

What matched: the session runs `python3` from its PATH as G7 assumes, since `bin/agentic` ends in `exec python3 "$here/../lib/launch.py"` (read). Whether the eval hands sessions that PATH stays Q1.

What matched: the module's cases pass in the round's clone at the target, 179 passed (executed, `bin/test tests/evals/test_noninferiority.py -q`). The autouse fixture `no_host_python` keeps every other case off the host's `python3`, and `REFUSE` keeps the real unit for its own class (read).

What matched: the new case `test_accepts_a_saved_side_with_no_read_of_python3` at `tests/evals/test_noninferiority.py:1048` can fail. The phase record claims that the three cases left green by the stub "take their red from the mutation run below, where the platform guard is removed". That holds for the two platform cases and not for this one: removing the platform guard does not touch a `--from-raw` run, which never calls the unit. The round patched `run_side` to call the unit before its `--from-raw` branch, and this case failed with `AssertionError: --from-raw read python3` while `test_accepts_a_saved_side_again_with_no_eval` passed. The claim is wrong, and the case holds S5.

What matched: the real-path runs of S1 and S2, which the *Verified by* cell gives to the build, carry the label `executed` in `trail/phases/phase-1.md` *Real-path runs*, with the outcome each scenario asks. The round's own run of them was refused (*Not judged*).

What matched: the new cases read against their group. `Test_refuse_home_python` is a new class with accepting and refusing cases. The two new cases of `Test_run_side` hold facts no other case of the class holds, since the autouse fixture makes every other case blind to the refusal. `agentic layout --pairs` printed no pair naming `noninferiority` (executed).

What matched: `## Removes` says why nothing goes and what the refusal catches against what it costs, as `CONTRIBUTING.md` asks. `gaps.md` `## Not verified` names an answerer on each row and the broad gate as the orchestrator's. `changelog.md` states what the code does for each of H1's conditions (read).

The other statements of what `run` gives a session were searched with `git grep -n -i -e 'noninferiority.py run' -e "eval's sandbox" -e 'in the sandbox' -e 'libpython' -e 'pyenv' -- docs skills evals agents CONTRIBUTING.md README.md README.ko.md templates`. It printed only `evals/README.md` and an unrelated line of `README.ko.md` about the floor. That search is a sample of words.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The real-path runs of S1 and S2. The auto-mode classifier refused the round's run of `noninferiority.py run` from its clone with no `claude` on PATH, as it refused the framer's (G12), so the round read the build's `executed` label and did not re-run it | `trail/phases/phase-1.md` *Real-path runs* | the orchestrator, where it wants the runs taken again |
| Whether a session resolves `python3` from the PATH `run` hands it, and whether the sandbox loads an interpreter whose prefix lies outside the home directory. A virtual environment under the home directory over Homebrew's interpreter passes the refusal and belongs to the same question | `frame/questions.md` Q1, `gaps.md` row 1 | a measurement, which the repository owner decides whether to take |
| The new cases on the ubuntu and Windows legs, where they set `NI.sys.platform` to `darwin` for the length of a case | `tests/evals/test_noninferiority.py:571` | CI at the pull request, read by the orchestrator |
| The suite as a whole, the lint and the format check: `unverified`, since no agent runs the broad gate | `agentory/config.json` `Broad gate` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_noninferiority.py -q` in the round's clone at `d4ebe9c3d` | exit 0, 179 passed |
| `bin/test tests/evals/test_noninferiority.py -q -p no:xdist -k saved_side`, with `run_side` patched to call `refuse_home_python` before its `--from-raw` branch | exit 1; `test_accepts_a_saved_side_with_no_read_of_python3` failed with `AssertionError: --from-raw read python3`, the older saved-side case passed |
| `bin/test tests/evals/test_tmp_refuse_probe.py -q -s -p no:xdist`, the real `refuse_home_python` on macOS with an executable `python3` that has no `#!` line, and one whose `#!` names a missing file | `OSError: [Errno 8] Exec format error` and `FileNotFoundError` raised out of the unit; run as a command, exit 1 with a traceback |
| `bin/test tests/evals/test_noninferiority.py -q -p no:xdist -k Test_refuse_home_python`, with `noninferiority.py:246` patched to `home = os.path.expanduser("~")` | exit 0, 7 passed: no case holds the home directory's link resolution |
| the same with finding 2's case added, against the patched line and then against the code at the target | 1 failed, 7 passed; then 8 passed |
| `env PATH=<scratch>/home:/usr/bin:/bin /opt/homebrew/bin/python3.12 evals/scripts/noninferiority.py run --agent framer ...` | not run: the auto-mode classifier refused it |
