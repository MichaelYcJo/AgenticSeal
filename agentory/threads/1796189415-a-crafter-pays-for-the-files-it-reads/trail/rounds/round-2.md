# Review round 2: 1796189415-a-crafter-pays-for-the-files-it-reads

```iadd
target: a2998c272, fixes db92edd47..a2998c272
```

This is a verifying round. It read the fix range `db92edd47..a2998c272` in a `git clone --no-local` under the round's scratch directory, checked out at `a2998c272`. The range holds no merge of the base. It holds the framer's fold `b126532e2`, the fix commits `eb90eea56`, `8c4c639f1` and `d278f4e5e`, and the commit of round 1's record `a2998c272`. The work item's `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, the five phase records and `trail/rounds/round-1.md` were read whole at the target.

Carried from round 1 as coordinates and not re-established: the two syntax-tree probes that showed the move of phases 2 and 3 with no changed condition, since the range changes no moved unit apart from `gate_copy`; the mutation tables of phases 2 and 3; and the comparison of rule 3's account with its old cell. Carried from the fix pass as claims and not re-run: the seen-red runs its closes name, and its two preflight runs of rows A5 and A7 over the changed path. Two of the fix pass's mutation verdicts were run again, below. No finding was closed `deferred`.

## Findings

### 1. The mutant the close of `round-1#1` calls equivalent prints a 309-digit first call, and no case watches the arm it removes

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/session_cost.py:1387-1408`, `tests/skills/test_session_cost.py:2299-2370`
evidence: executed `bin/agentic mutate skills/verify/scripts/session_cost.py --replace "round(end) if math.isfinite(end) else 0" "round(end) if True else 0" --tests "bin/test tests/skills/test_session_cost.py -q -x -p no:xdist"` (SURVIVED, 290 passed, exit 1) and `bin/test tests/skills/test_tmp_round2.py -q -s -p no:xdist -p no:cacheprovider` (probe `test_tmp_an_end_that_is_an_integer_past_the_float_range_is_charged_0`); read `skills/verify/scripts/session_cost.py:784-822`, `skills/verify/scripts/session_cost.py:1387-1408`, `tests/skills/test_session_cost.py:2255-2370`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the unit is `context_ends`, which the fix `eb90eea56` changed, the function `round-1#1` also named. Row A2 and H3 of the fold `b126532e2` say an end that is not a finite count is charged 0. The fix charged an integer sum that no float holds 0 as well, through the `try` its answer names, and its docstring states that choice at `skills/verify/scripts/session_cost.py:1393-1396`. The defect came from the close. The close claimed: "the only non-finite value a count above zero takes is an infinity", so the mutant that replaces `math.isfinite(end)` with `True` is equivalent, and "the existing `input-huge-int` shape of the finiteness case holds that path".

The code shows otherwise:

- `count` turns `HUGE_INT` into 0 before any sum (`skills/verify/scripts/session_cost.py:812-822`). So the `input-huge-int` shape never reaches `context_ends`.
- The arm is reached by an integer sum. `count` lets each of two integers of `int(TOP_FLOAT)` through, since each has a float. Their sum, about 3e308, has none. At the target, `math.isfinite` raises `OverflowError` on that sum and the `except` charges 0.
- Under the mutant, `round` of an integer returns the integer unchanged and raises nothing. The end is the sum itself.

The probe ran `context_ends` over such a first call. At the target it returned `[0, 10]`, and `agentic cost` printed no `context` line. Under the mutant it returned a first end of 309 digits. The report would print that number as the first call's context, and `--json` would carry it, where the docstring says the end is charged 0. The shape `two-ints` of `test_a_sum_of_entered_values_does_not_end_the_report` already builds that sum on the first call, and it is what turns the narrowed `except` red. That case asserts the exit code, the `tokens` line and the type of each mean, and nothing of the two ends. So `agentic mutate` reported the mutant SURVIVED. A surviving mutant handed on as equivalent is what `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class* names as a finding.

The fix is a case, so the release ships the same code without it. It pins the docstring's own sentence where the next edit can take it back.

```python
            # In `test_a_sum_of_entered_values_does_not_end_the_report`, inside the
            # loop, after `data = json.loads(machine.stdout)`.
            # The first call's sum has no float of its own: an infinity for two
            # floats, an integer past the float range for two ints. Either end is
            # charged 0, and the line that would carry it does not print.
            if name in ("two-floats", "two-ints"):
                assert data["first_call_context"] == 0, f"{name}: {data}"
                assert "first call" not in proc.stdout, f"{name}: {proc.stdout}"
```

Seen red is owed with the mutant above. The shape `summed-third` is left out on purpose. Its first call is one finite float of 1.5e308, which row A2 prints as a whole number.

```iadd
verdict: fixed c90e130f9
answer: the claim of the close of `round-1#1` was wrong and is corrected here, not restated: the mutant `math.isfinite(end)` to `True` is not equivalent, because an integer sum of two `int(TOP_FLOAT)` fields reaches that arm (`count` lets each through, and the sum has no float), so under the mutant the end is the 309-digit sum; and `input-huge-int` never reaches the unit, because `count` turns `HUGE_INT` into 0 first. The paste-ready asserts now stand in `test_a_sum_of_entered_values_does_not_end_the_report` for the shapes `two-floats` and `two-ints`: the first call's context is 0 and no `first call` prints. Seen red: `agentic mutate` over `session_cost.py` with `round(end) if True else 0` printed `red` on that case (executed). The class is each claim of equivalence made for a mutant in this work item. The search `git grep -n -i "equivalent\|SURVIVED"` over the work item's phase records and `gaps.md` printed the mutation tables of phases 1 to 5 and one more claim of mine, in phase 5: that the case for a non-finite cache write stayed green because `token_thirds` also drops a context that is not above zero. That held for the NaN the case fed and not for an infinity, which `count` charges 0 and the mutant `(usage.get(field) or 0)` carries into the sum, so that mutant survived for an infinity. I added `test_a_non_finite_field_counts_as_zero_and_its_call_keeps_the_rest` (an infinite cache write on the first call, 10 input and 30 cache read, prints `first call 40`), red under that mutant, and corrected `gaps.md` *Not done* and `trail/phases/phase-5.md` *Mutation* in place. The survivors the tables of phases 2 and 3 list are breaks that survived at the base too, and none is claimed equivalent. The suite is the orchestrator's (`gaps.md` *Not verified*).
```

### 2. Row A10 promises a case for a file of a copy that cannot be read, and the case builds only a directory that cannot be listed

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_gate_copy.py:126-134`, `skills/verify/scripts/gate_copy.py:111-115`, `skills/verify/scripts/gate_copy.py:153-166`
evidence: executed `bin/agentic mutate skills/verify/scripts/gate_copy.py --replace "for name in names" "for name in names if os.access(os.path.join(os.path.dirname(installed), name), os.R_OK)" --tests "bin/test tests/skills/test_gate_copy.py tests/skills/test_broad_gate.py -q -x -p no:xdist"` (SURVIVED, 72 passed, exit 1) and `bin/test tests/skills/test_tmp_round2.py -q -s -p no:xdist -p no:cacheprovider` (probe `test_tmp_a_part_that_cannot_be_read_prints_the_row`); read `tests/skills/test_gate_copy.py:89-134`, `skills/verify/scripts/gate_copy.py:98-166`
regression: round-1#2
recurs: round-1#2
```

Why it matters: the units are `_same_bytes` and `gate_copy`. The fix `eb90eea56` added the first and changed the second, which is the function `round-1#2` named. Row A10 of the fold `b126532e2` names two givens that count the copies as different: a copy's directory that cannot be listed, and a file of it that cannot be read. Its *Verifiable how* cell asks for one case for each given. The fix sends both to the one `except OSError` of `gate_copy`. The listing goes through `gate_files`, and the reading through `_same_bytes`. The new case's docstring says "A directory that cannot be listed, or a file that cannot be read, counts as different". Its body names a missing directory, so `os.listdir` raises before any file is opened. The defect came from that case: it claims both givens and builds one.

The probe made two copies whose root and `gate_report.py` agree, with the installed `gate_report.py` made unreadable. At the target `gate_copy` answered `tree 1.2.3`. Under a mutant that skips an installed file it cannot read, it answered `None`, so the panel would say nothing. That mutant survived both gate test files. So nothing holds the second given. A later edit that makes `_same_bytes` lenient, for instance one that treats an unreadable file as equal, would pass the suite.

```python
    def test_accepts_an_installed_copy_that_cannot_be_read_as_different(self, tmp_path):
        """Row A10. A directory that cannot be listed, or a file that cannot be
        read, counts as different, so the row prints."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/broad_gate.py", "root\n")
        root = str(tmp_path / "repo")
        running = str(tmp_path / "repo/broad_gate.py")
        missing = str(tmp_path / "gone/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, missing) == "tree 1.2.3"

        # A copy that lists, with a part that cannot be opened as a file: a
        # directory under the part's name, which needs no permission bits.
        write(tmp_path, "repo/gate_report.py", "part\n")
        write(tmp_path, "installed/broad_gate.py", "root\n")
        (tmp_path / "installed/gate_report.py").mkdir()
        installed = str(tmp_path / "installed/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"
```

Precondition at the OS boundary: `open` on a directory raises `IsADirectoryError` on POSIX and `PermissionError` on Windows. Both are `OSError`. `os.listdir` lists the directory's name beside the files. So the case holds on each platform and under a user that permission bits do not stop. A case built on `chmod 0` would not hold for root or on Windows. Seen red is owed with a mutant that skips such a name, such as `for name in names if os.path.isfile(os.path.join(os.path.dirname(installed), name))`. The `os.access` mutant above lets a directory through, so the directory form does not turn that one red. A `chmod` form skipped on Windows and under root would.

```iadd
verdict: fixed c90e130f9
answer: the existing case is renamed `test_accepts_an_installed_copy_that_cannot_be_listed_as_different` and its docstring claims the listing alone. The new `test_accepts_a_part_of_the_installed_copy_that_cannot_be_read_as_different` builds a copy that lists, with a directory under a part's name, as the finding's paste-ready fix has it, and its docstring states the platform precondition: `open` raises `IsADirectoryError` on POSIX and `PermissionError` on Windows, both `OSError`, with no permission bits. `agentic mutate` over `gate_copy.py` with the finding's `os.access` mutant and an `os.path.isfile` one: the `isfile` mutant was red, and the `os.access` mutant SURVIVED with the directory form alone, since a directory passes `os.access`, as the finding says. It is closed by a third case, `test_accepts_a_part_withheld_by_its_permission_bits_as_different`, with the part at mode 0, skipped where `os.access` still reads the file (root, Windows). With it the same two pairs gave 2 red, 0 SURVIVED (executed; the case ran here and was not skipped). The class is each given of row A10, the listing and the reading by two ways, each now with its case. The suite is the orchestrator's.
```

### 3. A comment of the root still says `gate_copy` compares two files' bytes

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/broad_gate.py:533-538`
evidence: executed `git grep -n -E 'gate_copy|gate. row' -- ':!agentory/threads' ':!skills/verify/scripts/gate_copy.py' ':!tests/skills/test_gate_copy.py'` and `git grep -n -i -E 'byte for byte|bytes differ|compares one|the root alone|compare.{0,20}bytes' -- skills docs agents templates lib tests ':!agentory'`; read `skills/verify/scripts/broad_gate.py:533-538`, `skills/verify/scripts/gate_copy.py:118-166`
reopens: round-1#2
```

Why it matters: the close of `round-1#2` does not hold for every statement of the fact it replaced. The comment over `INVOKED_AS_VAR` says: "`gate_copy` compares the two files' bytes to decide whether the panel's `gate` row says anything." That was true at `db92edd47`. Since `eb90eea56`, `gate_copy` compares the two copies' root and each `gate_*.py` part. The fix pass corrected the same fact in the head comment of `gate_copy.py` in `d278f4e5e`. Its answer names a search for `compares one file`, which did not reach this wording. `skills/core/SKILL.md` *The rule a mechanism is kept against* has the change that replaces a fact remove what stood on it, a comment among them.

The reader is the next party that edits the gate's parts. That reader opens the root, reads that the row compares two files, and would conclude that a part it changes leaves the row silent. Finding `round-1#2` fixed exactly that misreading.

The first command above printed this comment and none other that states what `gate_copy` compares. `docs/running/the-broad-gate.md:101-106` says "the copy that ran", which holds. `skills/verify/scripts/gate_report.py:181-192` and `skills/verify/scripts/gate_record.py:38` cite `gate_copy` for its answer and for the shipped recorder, and both hold. The searches look for spellings, so they are a sample by contract rule 12. A statement in other words is the part they did not reach.

```python
# The one variable the gate reads, and it sets it itself: `main`
# hands the tree's copy, on the redirect, the realpath of the copy the caller
# invoked, and nobody else sets or reads it. `gate_copy` compares the two
# copies' gate files, the root and each `gate_*.py` part beside it, to decide
# whether the panel's `gate` row says anything.
# Absent, the running copy was invoked directly, or redirected by an installed
# copy that sets no such variable.
INVOKED_AS_VAR = "AGENTIC_GATE_INVOKED_AS"
```

```iadd
verdict: fixed c90e130f9
answer: the comment over `INVOKED_AS_VAR` in `skills/verify/scripts/broad_gate.py` says `gate_copy` compares the two copies' gate files, the root and each `gate_*.py` part beside it, as the finding's paste-ready text has it. The class is each statement of what `gate_copy` compares. The search `git grep -n -i -E "two files|compares the two|compare.{0,30}(bytes|copies)|byte for byte" -- skills docs agents templates lib tests ':!agentory'` printed the comment now fixed, `gate_copy.py:112` (`_same_bytes`, which compares two files and says so), `docs/running/the-broad-gate.md:102` ("the copy that ran is not byte for byte the copy invoked", which holds, and the test line 86 of `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` that quotes it), and places about other files. The search is a sample by contract rule 12: a statement in other words is the part it did not reach.
```

### 4. The `No TARGET` line of the inspection's behaviour file names the root alone, while its cases read four parts

```iadd
severity: should
kind: promise not shown
location: `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:20`
evidence: executed `git grep -n 'No TARGET' -- tests`, which printed five lines naming the gate, and `grep -n -E 'gate_[a-z]+\.py|gate_[a-z]+\.[A-Z_a-z]+' tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`; read the same file at lines 20, 56-68, 112-198, 324, 337, 387 and 572-578
reopens: round-1#3
```

Why it matters: the close of `round-1#3` does not hold for its whole class. Round 1 named the `No TARGET` line of `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py` because it named `broad_gate.py` alone where the cases also read `gate_base.py`. The fix corrected that line. Line 20 of `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` has the same shape and still reads "its cases hold the broad gate row and the inspection across broad_gate.py, the policy, ...". The same fix edited lines 3-6 of that file. Its cases read `gate_key` at lines 57-68, `gate_compare` and `gate_report` at lines 113-198, and they cite `gate_compare.py#ONE_OF_TWO`, `gate_report.py#AGAIN_LINE`, `gate_file.py#failed_line` and `gate_file.py#once_line` at lines 324-578. The panel's rows, which the line names first, are `gate_report.py`'s since phase 3.

The fix pass's answer says it read lines 77, 218, 219, 275 and 472 of that file as naming the gate command. Line 20 is not among them. The other `No TARGET` lines the command printed hold as they stand: `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py:22` names the root's `--help`, which the root keeps, and the two in `tests/behaviour/test_the_broad_gate_row_is_asked_for_and_runs_as_written.py` and `tests/text/test_broad_gate_rule.py` name no module. The command lists every `No TARGET` line of the tests, so this list of that shape is whole. A prose sentence of another shape that names the root for a part's cases is not reached by it.

```python
# No TARGET: its cases hold the broad gate row and the inspection across broad_gate.py, gate_key.py, gate_compare.py, gate_file.py, gate_report.py, the policy, templates/setup/config.md, skills/verify/orchestration.md and the agent definitions.
```

```iadd
verdict: fixed c90e130f9
answer: the `No TARGET` line of `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` names `gate_key.py`, `gate_compare.py`, `gate_file.py` and `gate_report.py` beside the root, as the finding's paste-ready line has it. The class is each `No TARGET` line over a file that reads a gate part. `git grep -l -E 'gate_(pieces|copy|base|key|check|record|compare|file|report)' -- tests/behaviour tests/text tests/github tests/lib` printed ten files, and `grep -n "No TARGET"` over each printed the line of eight: the two that name a part now, and six that name no gate module (the broad gate row's documents, the inspection's documents, the document sweep, the release hygiene, the rules' owners and the broad gate rule). `tests/github/test_release_mark.py` and `tests/lib/test_fields.py` carry no such line. Each of the six reads a document and not a module's code, so its line stands. The search lists files that spell a part's name, so a file that reaches a part another way is the part it did not reach. The account of the read of the range, at `c90e130f9`: `bin/agentic range agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads --from a2998c272 --out <scratch>/fix-2/range.txt` printed `agentic range: a2998c2722b366af39cb18aa4485e5d0be1e733e..c90e130f94081af33e76cddc810d4d359662fb0a`, `wrote: ..., 696 lines` and `bound: 40 lines, printed hunks cut at it: 3`, and I read the file to its last line. It found one statement HEAD contradicts in a file I write: `gaps.md` *Not done* under phase 2 lists the `except OSError: pass` of `gate_copy.py#gate_copy` among the breaks no case watches, and the cases of round 1's and this pass's fixes hold it (mutation red on both). I corrected it in place in `68cdd96ca`, the one commit the read made. It leaves standing: the mutation table of `trail/phases/phase-2.md`, which states the run of phase 2 at its time; the `frame/plan.md` route row, committed unchanged in `3b595cf3d`; and the rest of the frame files and `routing.md`, which state nothing HEAD contradicts. The sample is the searches of closes 3 and 4, and the part it did not reach is a statement in other words.
```

## Confirmations

```iadd
confirms: round-1#4
```
What holds: `frame/plan.md:91-95` answers each item of `CONTRIBUTING.md` *What a change to a gate must carry* that the section places in *Operational impact*: the failure direction, the prompt budget, the platforms not tested and what the gate reads. `## Removes` answers what the change removes. The original search, `git grep -n -i 'prompt budget\|failure direction'` over the work item, now prints the bullets (read, executed).

The orchestrator doubted the sentence "The build ran on macOS" because the framer took it from the machine's platform and did not open each phase record. No phase record names an operating system (executed, `grep -n -i 'macos\|darwin\|platform\|windows\|linux'` over `trail/phases/`). Phase 2's record says "this machine" for its runs. Its skipped case is the `cmd.exe` half that only a Windows shell runs. D8's reading took phase 4's transcript from this machine's harness directory. The round ran on the same machine, and `uname -s` printed `Darwin` (executed). So the sentence stands on the machine and not on a record, as the doubt says. Nothing contradicts it. The person who merges acts on the bullet's last two sentences, which name what was not run, and those hold. No finding.

What holds of `round-1#1` apart from finding 1: at the target, the plain report prints no `inf`, `--json` holds no `Infinity`, and a finite float end is a whole number. `test_a_charged_third_is_not_a_baseline_the_context_line_multiplies` and `test_a_finite_end_that_is_a_float_prints_as_a_whole_number` assert this (read, and executed in the narrow run below). The comment over the line at `skills/verify/scripts/session_cost.py:2201-2205`, the third bullet of `changelog.md` *Changed* and the `context` bullet of *Operational impact* each state the qualifier (read). The close is not confirmed, because of the surviving mutant of finding 1.

What holds of `round-1#2` apart from findings 2 and 3: a part that differs, or stands in one copy alone, now prints the row (read, `skills/verify/scripts/gate_copy.py:153-166`). `test_accepts_a_tree_whose_roots_agree_and_one_part_differs` holds this, and it fails against a comparison of the root alone (read). The four kinds of input the replaced comparison handled each keep a case, as the answer lists them, though the fourth holds only the listing path (finding 2). The orchestrator doubted whether the failure-direction bullet, "It blocks more in one state, a copy that lacks a part, which exits 2", and the bound in the `gate_copy` docstring, "A part that stands in one copy and not in the other counts as different", say one thing. They speak of two copies, and they do not contradict:

- The root loads all nine parts at import (`skills/verify/scripts/broad_gate.py:134-142`), before `main` hands a run over and before `gate_copy` runs. So the running copy that lacks a part, and an invoked installed copy of the split that lacks one, exit 2 as row A6 says, and neither reaches the comparison.
- `gate_copy` therefore meets a part in one copy alone only in two ways: two copies whose roots load different parts, such as the one-file 0.47.1 installed today beside the split tree, where the roots differ anyway; or a stray `gate_<x>.py`, the bound D16 names. In both cases a printed row is right.

The bullet's last sentence names the row's extra state as "a part that differs". The stray file is a part by `gate_files`'s definition, so the merger reads nothing false (read).

What holds of `round-1#3` apart from finding 4: the module docstring of `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py` and its `No TARGET` line, lines 3-6 of `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, and the docstring at `tests/github/test_release_mark.py:504-507` each name the file that holds the cases now (read). `git grep -n -F 'reader and counter' -- tests .github skills docs` prints nothing (executed). The citation `gate_record.py#read_record` passes `tests/behaviour/test_a_cited_section_stands_in_its_file.py` (executed, 64 passed).

What matched: the fold's frame sentences that a later step acts on agree with the target. *Scope* item 8 says `shipped_gate`, `running_line` and `redirect_line` still read the root. H6 says `gate_copy` compares two copies over the lists `gate_files` gives. D16 names a stray `gate_<x>.py`, the recorder's directory and the sibling arms as the bound. A2, A3 and H3 say an end that is not finite is charged 0 and a finite one is whole. The gate-row bullet of `changelog.md` describes the comparison of the two copies. The new row of `gaps.md` *Not verified* names the orchestrator for the suite (read, against `skills/verify/scripts/gate_copy.py:98-166` and `skills/verify/scripts/session_cost.py:1387-1408`).

What matched: each new test covers what its group did not. `test_refuses_two_copies_whose_every_gate_file_agrees` holds the filter that leaves `chain_check.py` out. `test_accepts_a_tree_whose_roots_agree_and_one_part_differs` holds a part that differs and a part in one copy alone. `test_a_finite_end_that_is_a_float_prints_as_a_whole_number` holds the rounding. None repeats an existing case (read, `tests/skills/test_gate_copy.py:66-134`, `tests/skills/test_session_cost.py:2528-2727`, the last of them at line 2710).

What matched: the narrow run over the test files the fix range changed passed. The files are `tests/skills/test_gate_copy.py`, `tests/skills/test_session_cost.py`, `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py`, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` and `tests/github/test_release_mark.py`: 390 passed (executed).

`agentory/config.json` sets no `File length` key, so the check names no file the change grew past a guide.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at the target (contract rule 2). The round ran the narrow set above, and the suite is `unverified` | the tree at `a2998c272` | the orchestrator, by its broad run after the rounds |
| The `cmd.exe` half of `Test_run::test_refuses_the_row_only_under_cmd_exe_and_runs_it_on_the_real_platform` and `Test_run::test_a_switch_against_a_program_runs_on_the_real_platform` | `tests/skills/test_gate_check.py` | the `windows-latest` job of `.github/workflows/test.yml`, read by the orchestrator at `agentic pr-wait` |
| The fix pass's two preflight runs of rows A5 and A7 over the changed `gate_copy`, carried as claims and not re-run | `trail/rounds/round-1.md`, the close of `round-1#2` | the orchestrator, by its runs on the real path after the rounds |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2.py -q -s -p no:xdist -p no:cacheprovider`, run from the clone | At the target, `agentic cost` over a first call of two `int(TOP_FLOAT)` fields printed no `context` line, and `--json` held `0` and `10` for the two ends. The mutated `context_ends` returned a first end of 309 digits. With the installed `gate_report.py` unreadable, `gate_copy` answered `tree 1.2.3` at the target and `None` under the `os.access` mutant. Both probes failed on their last assert, which asserts the mutant's answer, so the two mutants are not equivalent. The file was run a second time to print its lines, with the same result |
| `bin/agentic mutate skills/verify/scripts/session_cost.py --replace "round(end) if math.isfinite(end) else 0" "round(end) if True else 0" --tests "bin/test tests/skills/test_session_cost.py -q -x -p no:xdist"` | SURVIVED, 290 passed, exit 1; run twice, the first time with its output cut by `tail`, with the same verdict |
| `bin/agentic mutate skills/verify/scripts/gate_copy.py --replace "for name in names" "for name in names if os.access(os.path.join(os.path.dirname(installed), name), os.R_OK)" --tests "bin/test tests/skills/test_gate_copy.py tests/skills/test_broad_gate.py -q -x -p no:xdist"` | SURVIVED, 72 passed, exit 1; run twice, as above |
| `bin/test` over the five test files the fix range changed, `-q` | 390 passed |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` | 64 passed |
