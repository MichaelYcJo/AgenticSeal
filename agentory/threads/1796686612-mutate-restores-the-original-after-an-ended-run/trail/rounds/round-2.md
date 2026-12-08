# Review round 2: 1796686612-mutate-restores-the-original-after-an-ended-run

```iadd
target: ef2b0eeff, fixes 1262d8f05..ef2b0eeff
```

The verifying round of #1863. It answers the eight findings round 1 closed, and reviews the range after round 1's record: the framer's fold `8c9986325`, the orchestrator's row `26aaeca5e`, the fix pass `76ec1802c`, `6891c8c33` and `d1a0e096d`, and the closes `1529e4099` and `ef2b0eeff`. The range holds no merge of the base. Every fact below was opened at `ef2b0eeff`, in a `git clone --no-local` under this round's scratch directory.

Carried from round 1, not re-established: where the copy and the start live (`skills/verify/scripts/mutation_copy.py`), that `main` of `skills/verify/scripts/mutation_check.py` wires them, and the H1 match round 1 read at `10ff54a62`, since the range leaves H1's code alone apart from `O_BINARY`. Every verdict below is this round's.

The suite's legs at `1529e4099` were read through `gh run view` of run 47955862090, which finished while this round ran. `1529e4099` and `ef2b0eeff` differ only in `trail/rounds/round-1.md`, so the legs state the target's code. Linux and macOS passed. One of the four Windows groups failed, with 12 failed and 1024 passed. Findings 1 and 2 are those 12 failures. The other three groups passed, and the cases of `Test_start` that restore a left copy carry no skip mark, so they ran there and passed.

## Findings

### 1. On Windows ten phase 1 cases fail, because their fixture writes the target in text mode and the cases compare its bytes with `\n`

```iadd
severity: must
kind: unforeseen defect
location: `tests/skills/test_mutation_check.py:534-540`, `tests/skills/test_mutation_check.py:2132`, `tests/skills/test_mutation_check.py:2213`, `tests/skills/test_mutation_check.py:2280`
evidence: executed `gh run view 47955862090 --job 147105539132 --log-failed`, the Windows leg's group 3 at `1529e4099`, which printed `12 failed, 1024 passed, 27 skipped`; read `tests/skills/test_mutation_check.py:534-540`, `tests/skills/test_mutation_check.py:1952`, `skills/verify/scripts/mutation_check.py:658-665`
```

Why it matters: phase 1's *Verified by* cell gives the Windows half of H1's lock to the suite's Windows leg, which the orchestrator reads before the pull request opens. That leg fails. Ten of its failures are cases of `Test_main` that phase 1 wrote:

- `test_every_verdict_removes_the_copy_and_leaves_the_original`, as `red`, `survived`, `no-baseline` and `could-not-start`;
- `test_a_restore_that_did_not_land_keeps_the_copy_and_names_its_path`;
- `test_a_second_run_on_the_target_refuses_and_writes_nothing`;
- `test_a_run_on_another_target_goes_on_beside_a_run_in_progress`;
- `test_a_start_that_refuses_ends_the_command_before_its_cases_run`;
- `test_an_exception_in_a_mutants_run_restores_from_the_copy_and_removes_it`;
- `test_an_exception_while_the_batch_prints_removes_the_copy`.

Each prints `assert b'VALUE = 1\r\n' == b'VALUE = 1\n'` or the same with `VALUE = 2` or `OTHER = 1`. The code is right and the fixture is wrong. `repo_with` writes the target with `write_text` (`test_mutation_check.py:539`), which writes each `\n` as `\r\n` on Windows. The run reads those bytes as the original (`mutation_check.py:658-665`), so its mutant and its restore both hold `\r\n`. The cases then compare the file's bytes with `\n` literals. The same holds for the second files these cases write at lines 2132, 2213 and 2280. The list of failing cases comes from the executed Windows run, so it is whole for the cases that run on Windows. The cases skipped on Windows (`POSIX_READ`, `POSIX_ENDING` and the signal cases) use the same fixture and would fail the same way if a later change unskipped them, so the fix covers the fixture and not only the ten cases.

```python
def repo_with(tmp_path, text="VALUE = 1\n", name="target.py"):
    from conftest import git_repo

    repo = git_repo(tmp_path / "repo")
    target = repo / name
    # Bytes, not text: `write_text` writes each `\n` as `\r\n` on Windows,
    # and the cases compare the file's bytes with `\n` literals.
    target.write_bytes(text.encode("utf-8"))
    return repo, target
```

```python
        # tests/skills/test_mutation_check.py:2132 and :2213
        other.write_bytes(b"VALUE = 1\n")
        # tests/skills/test_mutation_check.py:2280
        left.write_bytes(b"VALUE = 1\n")
```

```iadd
verdict: fixed 75122f9ae
answer: `repo_with` writes bytes since `f169ba1e8`, and the three other writes of the finding, `other` twice and `left` once, now use `write_bytes(b"VALUE = 1\n")` as the proofer's snippet has it; I read every `write_text` of `tests/skills/test_mutation_check.py` after the fix and changed a fourth, the `path` of the case that calls `mc.restore` with an `original` and a hash, to write the `original` bytes it compares; the two left, the target before the wrapper's subprocess run and the module file of the bytecode case, compare no bytes; narrow suite 147 passed on macOS and the Windows leg is `unverified` until the orchestrator dispatches the run again
```

### 2. On Windows the case of round 1's finding 4 removes a file the start holds open, which Windows refuses

```iadd
severity: must
kind: unforeseen defect
location: `tests/skills/test_mutation_copy.py:370-394`, `skills/verify/scripts/mutation_copy.py:65-67`
evidence: executed `gh run view 47955862090 --job 147105539132 --log-failed`, which printed `FAILED tests/skills/test_mutation_copy.py::Test_start::test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock[gone] - PermissionError: [WinError 32] The process cannot access the file because it is being used by another process` and the same for `[new-run]`, raised at `tests\skills\test_mutation_copy.py:383`; read `skills/verify/scripts/mutation_copy.py:140-150`, `skills/verify/scripts/mutation_check.py:595`, `skills/verify/scripts/mutation_check.py:655`
regression: round-1#4
```

Why it matters: the unit is `test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock`, which the fix pass of round 1's finding 4 added. S10's last sentence and S12 say the start skips a copy whose run ended under it and touches no copy of another run. The fix pass held them with a case whose patched `_lock` runs `os.remove(copy)` while the start holds the copy open. Windows refuses to remove a file another handle holds open, so the case raises at line 383 before the start's guard runs, in both its parameters. The defect came from a platform behaviour the case assumes and Windows does not have.

The same fact settles the row round 1 left in `## Not judged`. On Windows, a run that ends inside this window cannot remove its copy. `_remove` closes the handle and then `os.remove` raises (`mutation_copy.py:140-146`). The raise leaves `Copy.end` in the `finally` of the run (`mutation_check.py:595`, `:655`), and `main` prints `could not run` though the restore landed. The copy stays with its target holding the original, and a start then removes it (S8). That end is no defect the frame names, and the docstring's paragraph on edges is where a reader learns it.

```python
    @pytest.mark.skipif(
        os.name == "nt",
        reason="Windows refuses to remove a file another handle holds open, so "
        "the run cannot end inside this window there",
    )
    @pytest.mark.parametrize("replaced", [False, True], ids=["gone", "new-run"])
    def test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock(
```

```text
**Edges the lock does not close.** A copy is created and locked as two
acts, so a start that lists the directory between them can lock an empty
file and refuses it as a copy it cannot read; it never removes it. On
Windows a file another handle holds open cannot be removed, so a run that
ends while a start holds its copy open fails its removal and ends at
`could not run`, its file restored and its copy left for a start to
remove, since the file holds the original.
```

```iadd
verdict: fixed 06f8ab282
answer: `f169ba1e8` skips the case where a file held open cannot be removed, decided by attempting the removal as `tests/conftest.py`'s `symlink_or_skip` does and not by `os.name`, and the module docstring of `skills/verify/scripts/mutation_copy.py` now states the edge under `**Edges the lock does not close.**`: on Windows a run that ends while a start holds its copy open fails its removal and ends at `could not run`, its file restored and its copy left for a start to remove; the case's skip on Windows and that end are `unverified` until the orchestrator's next Windows run
location: `skills/verify/scripts/mutation_copy.py`
```

### 3. A start says `restored: ... and the copy is removed.` before it removes the copy, and the line stays where the removal raises

```iadd
severity: should
kind: handover mismatch
location: `skills/verify/scripts/mutation_copy.py:384-398`, `skills/verify/scripts/mutation_copy.py:58-60`, `skills/verify/scripts/mutation_copy.py:326-327`, `skills/verify/scripts/mutation_check.py:141-142`, `skills/verify/scripts/mutation_check.py:888-889`, `skills/verify/agentic-mutate.md:95-96`, `tests/skills/test_mutation_copy.py:331-352`
evidence: executed `bin/test tests/skills/test_tmp_proofer2.py -q -p no:xdist -s`, case `test_tmp_start_restore_then_remove_raising`; executed `git grep -n -E 'printed as its restore lands|said as its restore lands|restored:. lines it|does not lose its' -- skills tests`; read `skills/verify/scripts/mutation_copy.py:384-398`, `tests/skills/test_mutation_copy.py:349-351`
regression: round-1#3
recurs: round-1#3
```

Why it matters: the unit is `start` in `mutation_copy.py`, the function round 1's finding 3 named, whose loop over the plan the fix pass changed to say each line through `say`. H2 gives `restored:` three facts: the target was written back, its bytes hash to `original`, and the copy is removed. `frame/plan.md` *Judgments of the run*, the row on round 1's finding 3, keeps the `restored:` lines a start printed before a removal fails. The fix pass met that row by saying the line as soon as the restore lands, before `_remove` at line 396, and that order is where the defect came from: it says H2's line before the last of the three facts holds.

The probe left a copy whose target held the mutant, made the copies directory read-only, and ran the command on another file. It printed `restored: <tmp>/repo/a.py held a mutant of a run that ended; its original is written back from <copy>, and the copy is removed.`, then `could not run: ... (PermissionError: ... '<copy>')`, and exited 2. The copy still stood. The fix pass's own case pins the false line. `test_says_each_line_as_its_restore_lands_though_a_later_removal_raises` makes the second removal raise and asserts two `restored` lines (`tests/skills/test_mutation_copy.py:349-351`). A builder reads the first line, takes the copy as gone, and the `could not run` line under it names a path the first line says no longer exists.

The fix keeps the judgment row's aim: no restore that landed goes unsaid. A target written back whose copy stays is named in the exception that `main` prints as `could not run`, and a `restored:` line follows only a removal that landed. The search above prints the sentences that state the old order: the two docstrings of `mutation_copy.py`, the module docstring and the comment in `main` of `mutation_check.py`, and `agentic-mutate.md:96`. The search is a sample, since a sentence saying this in other words escapes it. The snippets cover each place it printed, and the fix pass owes the case's name and its assertion as well. The row in `frame/plan.md` is the orchestrator's, and it holds as written once "as its restore lands" is read as the line's whole fact.

```python
        for path, handle, action, meta, original in plan:
            if action == "restore":
                line = _restore(path, handle, meta, original)
                if line:
                    said(line)
                    failed = True
                    continue
            try:
                _remove(path, handle)
            except OSError as exc:
                if action != "restore":
                    raise
                # H2's `restored:` says the copy is removed, so a target written
                # back whose copy stays is named in what `main` prints as
                # `could not run`, and gets no `restored:` line.
                raise OSError(
                    f"{meta['target']} held a mutant of a run that ended and its "
                    f"original is written back from {path}, but the copy could "
                    f"not be removed ({type(exc).__name__}: {exc})"
                ) from exc
            held.remove((path, handle))
            if action == "restore":
                said(
                    f"restored: {meta['target']} held a mutant of a run that "
                    f"ended; its original is written back from {path}, and the "
                    f"copy is removed."
                )
        return lines, failed
```

```text
mutation_copy.py:58-60, the module docstring:
A copy the start cannot remove raises, and `main` ends as `could not run`;
where the start wrote that copy's target, the exception names the target and
the copy, and no `restored:` line is said for it, since that line says the
copy is removed. Each other `restored:` line has been said by then, since a
line is said once its copy is removed.

mutation_copy.py:326-327, the docstring of `start`:
`say`, where given, is called with each line as it is made, so a failure
after a copy was restored and removed does not lose its `restored:` line.

mutation_check.py:141-142:
A start that cannot remove a copy after it wrote a file ends as `could not
run`, after the `restored:` lines of the copies it removed, and names the
file it wrote and the copy that stands.

mutation_check.py:888-889, the comment in `main`:
# Each line is printed once its copy is removed, so an exception after one
# does not lose it.

agentic-mutate.md:95-96:
A start that cannot remove a copy after it wrote a file ends as `could not
run`, after the `restored:` lines it printed, and names that file and the
copy that stands.
```

```python
    def test_says_each_restored_line_once_its_copy_is_removed_and_names_one_it_could_not_remove(
        self, tmp_path, monkeypatch
    ):
        ...
        with pytest.raises(OSError) as raised:
            mod.start(str(first), say=said.append)
        assert [line.split(":", 1)[0] for line in said] == ["restored"]
        assert calls[1] in str(raised.value)
        assert first.read_bytes() == ORIGINAL and second.read_bytes() == ORIGINAL
```

```iadd
verdict: fixed 06f8ab282
answer: The line promised three facts, the target written back, its bytes hashed to `original`, and the copy removed, so `start` now says `restored:` after `_remove` lands and, where the removal of a restored target's copy raises, raises an `OSError` that names the target, the copy and the cause, which `main` prints as `could not run`; a removal that raises for a copy whose target held the original is re-raised as it was, since no `restored:` line stood for it; I rewrote the places the search printed (module and `start` docstrings, the docstring and comment in `mutation_check.py`, `agentic-mutate.md`) and the case, now `test_says_each_restored_line_once_its_copy_is_removed_and_names_one_it_could_not_remove`, seen red against the code before the change on `['restored', 'restored'] == ['restored']`, and the two mutants of the new branch, `if action != "restore":` turned to `==` and the final `if action == "restore":` turned to `!=`, both went red; the paths into and out of the unit are a refused copy (`refused:` and return, held by the refusal cases), a restore that did not land (`not restored:`, `test_refuses_a_restore_that_did_not_land_as_not_restored_and_goes_on`), a restore and a removal that land (`restored:` after the removal), a copy removed with the target holding the original (nothing said), a removal that raises after a restore (the new case) and a removal that raises with no restore (re-raised, held by the case of `main`'s `could not run`); the `frame/plan.md` judgment row holds as written, the `restored:` lines said before a failure are kept for copies whose removal landed
```

### 4. The verify file's list of verdicts gives no `restored:`, and its `refused` leaves out a start's refusal of a left copy

```iadd
severity: should
kind: handover mismatch
location: `skills/verify/agentic-mutate.md:104-118`
evidence: read `skills/verify/agentic-mutate.md:104-118`, `skills/verify/scripts/mutation_check.py:43-48`, `skills/verify/scripts/mutation_check.py:127-140`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:122-131`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:183`
reopens: round-1#8
```

Why it matters: the close of round 1's finding 8 says `skills/verify/agentic-mutate.md` now says what H2 says, and its list of verdicts does not. The fold `8c9986325` made the list one of H2's readers. *Scope* item 4 asks that the list give each word of H2 with the meaning H2 gives it, and H2's *Read by* names `agentic-mutate.md`'s list of verdicts as a text that gives each word this meaning. The list at lines 108-118 holds no `restored`. Its `refused` names four causes, `<old>`, a `.py` mutant, `--tests` and the copy of the run's own, and no start's refusal of a left copy. The module docstring's table names that refusal (`mutation_check.py:44-46`) and gives the start's three words below it (`:127-140`). The paragraph above the list states the start's lines, so the meaning is in the file. A builder that gets a start's `refused:` line and looks it up in the list finds no cause that matches it, and finds no entry at all for `restored:`.

```markdown
- `red`, exit 0: a case failed against the break, so the unit is watched.
- `SURVIVED`, exit 1: the cases passed, so nothing they run watches the unit.
- exit 2 for every run that measured nothing: `no baseline` (the cases fail
  without the break, so the break was never written), `timed out`, `could not
  start`, `could not run`, `refused` (nothing was written to any file: `<old>`
  does not land once, a `.py` mutant does not compile, `--tests` holds a
  shell's operator, the copy cannot be written, or a start refused a left
  copy, which the line names), `not restored` (the restore did not land, so
  the file may hold the break or what the cases wrote; the copy is kept, the
  line names it, and the original's bytes follow its first line; a start's
  `not restored:` line says this of the file it wrote, and the start still
  restores the other copies), and `interrupted`.
- `restored:`, a start's line and no verdict: the file held a mutant its ended
  run's copy names, was written back from the copy, and the copy is removed.
  The run then goes on and prints its own verdict.
```

```iadd
verdict: fixed 75122f9ae
answer: The list of verdicts in `skills/verify/agentic-mutate.md` now has a `restored:` entry and the `refused` entry names a start's refusal of a left copy, with `not restored` saying what a start's line means, as the proofer's snippet has it; the sentences of H2's readers are the paragraph above the list and the module docstring table of `mutation_check.py`, which already give those meanings, read again at HEAD
```

### 5. The case of a copy the start cannot open has no guard for root, which its two sibling cases carry

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_mutation_copy.py:270-286`
evidence: read `tests/skills/test_mutation_copy.py:270-286`, `tests/skills/test_mutation_copy.py:288-290`, `tests/skills/test_mutation_copy.py:305-307`, `tests/skills/test_mutation_copy.py:31-38`; executed `grep -rn geteuid tests | wc -l`, which counted 7 lines, each a guard of a case in `tests/skills/test_mutation_check.py` or `tests/skills/test_mutation_copy.py` that rests on a file mode
regression: round-1#8
```

Why it matters: the unit is `test_refuses_a_copy_the_start_cannot_open_and_writes_to_no_target`, which the fix pass added for S10's row "on POSIX, a case whose copy's mode lets nobody open it". The fix pass built three cases that rest on a mode, and guarded two of them with `os.geteuid() == 0` (lines 288-290 and 305-307). The defect came from leaving that guard off the third. Root opens a mode 0 file. Run as root, the start opens `shut_copy`, finds its target holding the mutant, and restores both targets. The case then fails at `assert refused is True`, on a code path that is right. The suite guards every other mode-based case against root, so a run in a container as root fails here alone. On Windows the case passed in the leg above, since `os.chmod(path, 0)` makes the file read-only and an open for writing is refused.

```python
    @pytest.mark.skipif(
        os.name != "nt" and os.geteuid() == 0, reason="root opens a mode 0 file"
    )
    def test_refuses_a_copy_the_start_cannot_open_and_writes_to_no_target(
```

```iadd
verdict: fixed 75122f9ae
answer: The case carries `os.name != "nt" and os.geteuid() == 0` as the proofer's snippet has it, the guard `test_refuses_a_target_that_stands_and_cannot_be_read` carries; the root run is `unverified` since I ran as an ordinary user The account of the read of the range: I ran `bin/agentic range --from ef2b0eeff --out <scratch>/range-fix2.txt --fix-pass agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run` at HEAD `06f8ab282` and read the 1179 lines it wrote, with the hunks of `mutation_copy.py`, `mutation_check.py`, `agentic-mutate.md` and both test files; it showed one docstring line past its width, wrapped in `06f8ab282`, and no sentence of the range that states the old order of the `restored:` line.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `Copy.create` ORs `getattr(os, "O_BINARY", 0)` into its flags (`skills/verify/scripts/mutation_copy.py:184-188`). The copy's other opens are Python's `open` with a `b` mode, which is binary on every platform (`:278`, `:346`, `:409-411`). The cases of `Test_start` that restore a left copy passed on the Windows leg of run 47955862090. Under a text-mode descriptor they would refuse the copy over a `\r\n`. The ten Windows failures of finding 1 also show the run's restore putting back `\r\n` bytes unchanged. On POSIX, a batch run of `agentic mutate` that drops the `O_BINARY` term went red on `test_accepts_a_copy_opened_in_binary_mode_on_every_platform`. Executed.

```iadd
confirms: round-1#2
```
What holds: `test_accepts_a_target_and_writes_one_json_line_then_the_originals_bytes` reads `original_bytes()` under the lock, then reads the file after the copy ends (`tests/skills/test_mutation_copy.py:98-120`). It carries no skip mark, and the Windows leg's failures do not name it. The class is the cases of `Test_Copy` that open the copy a second time while a `Copy` holds it. The only other such case, the lock case at `:141-152`, only tries the lock through the second handle, which Windows allows. Executed through the Windows leg, and read.

```iadd
confirms: round-1#3
```
What holds: `main` wraps `mutation_copy.start` in a `try` whose `except Exception` prints `could not run` and returns 2 (`skills/verify/scripts/mutation_check.py:890-904`). The probe of round 1's evidence line, written again, printed exit 2 and `could not run: the start could not finish the copies ended runs left (PermissionError: ...)` where round 1 saw exit 1 and a traceback. That holds both where the target held the original and where it held the mutant. A batch run that turned `say(line)` into `pass` went red, and so did one that turned `main`'s `say=` into `None`. The close holds. Finding 3 is a defect in the unit the fix made. Executed.

```iadd
confirms: round-1#4
```
What holds: `start` compares `os.fstat` of the handle with `os.stat` of the path after the lock and skips a copy that is no longer the same file (`skills/verify/scripts/mutation_copy.py:365-375`). Round 1's two probes, written again, each returned `([], False)`. In the second, the second run's copy stood and the target kept that run's mutant. A batch run that turned `if not same:` into `if False:` went red, and so did one that turned `except FileNotFoundError:` into `except NotADirectoryError:`. Executed on macOS. The case's failure on Windows is finding 2.

```iadd
confirms: round-1#5
```
What holds: the finding's search, `git grep -n -i -E "writes nothing to git|nothing to the work tree|to the work tree but" -- . ':!agentory/threads'`, prints nothing and exits 1 at the target. Both sentences now name the copy and the file a start writes (`skills/verify/agentic-mutate.md:77-80`, `skills/verify/scripts/mutation_check.py:125-128`). Executed.

```iadd
confirms: round-1#6
```
What holds: `frame/design.md` G4 writes the home directory as `<home>` (`:42-47`). The narrow run below, with `tests/behaviour/test_every_tracked_file_meets_every_census.py` among its files, passed. Executed.

```iadd
confirms: round-1#7
```
What holds: `trail/phases/phase-1.md:5` quotes the census's refusal in words, with no user path, and the census passed in the same run. Executed.

What matched: S19 and H2's `not restored:`. `_restore` returns a line opening `not restored:` (`skills/verify/scripts/mutation_copy.py:419-423`). `start` keeps that copy, goes on with the others and returns `failed` (`:384-390`), and `main` returns 2 before it reads its target (`skills/verify/scripts/mutation_check.py:905-906`). `test_refuses_a_restore_that_did_not_land_as_not_restored_and_goes_on` asserts the two lines, both targets and both copies. A batch run that turned `if line:` into `if False:` went red. Executed.

What matched: S9's and S10's new refusals. A copy the start cannot open (`mutation_copy.py:349-355`) and a target that stands and cannot be read (`:277-290`) are refused, and the cases at `tests/skills/test_mutation_copy.py:270` and `:291` hold them on POSIX. The fold's `## Rule changes` `to`, `frame/plan.md` *Operational impact* and `changelog.md` name the same refusals and the `not restored` end. Read.

What matched: the records a later step acts on, read at the target for what the range changed. They are the fold's *Scope* items 1 to 4, S9, S10, S14, S19, H2 and `## Rule changes`, the three `chosen` rows and two rejected rows added to *Alternatives considered*, the *Phases* note, *Operational impact*, the two judgment rows, `frame/questions.md`, `gaps.md` and `changelog.md`. No sentence of them is contradicted by the target, apart from what findings 3 and 4 state of the texts the build ships. `gaps.md`'s diff rewrites its two rows in place and takes none out. Read.

What matched: each test the range adds covers something its group did not. They are the binary mode, a copy that cannot be opened, a target that cannot be read, a restore that did not land, a line said before a later removal, a copy gone at the open, and a copy whose run ended between the open and the lock. `bin/agentic layout --pairs` printed `0 pairs` over the file in round 1, and the range adds no test file. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite's Windows leg after the fix pass for findings 1, 2 and 5; this round read run 47955862090 at `1529e4099` and ran no Windows host | `tests/skills/test_mutation_check.py`, `tests/skills/test_mutation_copy.py` | the orchestrator, which reads the Windows leg in CI before the pull request opens |
| The broad gate at the target, labelled `unverified` by the build; this round ran only the narrow suites below | the whole suite, lint and typecheck | the orchestrator (contract rule 2) |
| A kill of the command on Windows outside the suite, and a `SIGKILL` and its next start on Linux by hand | `frame/plan.md` *Operational impact* | nobody runs these by hand, as *Operational impact* states; the Linux leg's cases passed in run 47955862090 |
| Owlery's run of 2026-12-05 that the issue cites | `frame/design.md` G9 | the orchestrator, where the pull request quotes it |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`, in the clone at the target | exit 0, `158 passed`, on macOS |
| `bin/test tests/skills/test_tmp_proofer2.py -q -p no:xdist -s`, run once | `5 passed`. Copies directory read-only, target holding the original: exit 2, `could not run: the start could not finish the copies ended runs left (PermissionError: ...)`, empty standard error, the copy standing. The same with the target holding the mutant: `restored: ... and the copy is removed.`, then the same `could not run` line, exit 2, the target holding `VALUE = 1`, the copy standing. A copy whose run ends inside the start's patched `_lock`: `([], False)`. The same with a second run's copy at the path: `([], False)`, the target holding that run's `VALUE = 2`, its copy standing. A copy's bytes on disk read in binary after its lock is released: no `\r\n`, on macOS |
| `bin/agentic mutate skills/verify/scripts/mutation_copy.py` with five `--replace` pairs: the `O_BINARY` term dropped, `if not same:` to `if False:`, `say(line)` to `pass`, `except FileNotFoundError:` to `except NotADirectoryError:`, `if line:` to `if False:`; `--tests "bin/test tests/skills/test_mutation_copy.py -x -q -p no:xdist"` | exit 0, `5 mutants, 5 red, 0 SURVIVED, 0 with no verdict` |
| `bin/agentic mutate skills/verify/scripts/mutation_check.py --replace 'say=lambda line: print(line, flush=True)' 'say=None' --tests "bin/test tests/skills/test_mutation_check.py -x -q -p no:xdist"` | exit 0, `red: the cases failed against the mutation (exit 1)` |
| `gh run view 47955862090 --json status,conclusion,headSha,jobs` | completed, `failure`, at `1529e4099`: lint, both ubuntu legs, the macOS leg and Windows groups 1, 2 and 4 passed; Windows group 3 failed |
| `gh run view 47955862090 --job 147105539132 --log-failed` | `12 failed, 1024 passed, 27 skipped`: the ten cases of finding 1 and the two parameters of finding 2's case |
| `git grep -n -i -E "writes nothing to git\|nothing to the work tree\|to the work tree but" -- . ':!agentory/threads'` | no line, exit 1 |
