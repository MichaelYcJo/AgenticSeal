# Review round 3: 1796686612-mutate-restores-the-original-after-an-ended-run

```iadd
target: 59e82bfe9, fixes ef2b0eeff..59e82bfe9
```

The verifying round of #1863. It answers the five findings round 2 closed, and reviews the range after round 2's target: the Windows repair `f169ba1e8`, which came before round 2's record and which no round has read, round 2's record `f4c28b1e3`, the fix pass `75122f9ae` and `06f8ab282`, and the closes `59e82bfe9`. The range holds no merge of the base. Every fact below was opened at `59e82bfe9`, in a `git clone --no-local` under this round's scratch directory.

Carried from rounds 1 and 2, not re-established: where the copy and the start live (`skills/verify/scripts/mutation_copy.py`), that `main` of `skills/verify/scripts/mutation_check.py` wires them, and round 1's H1 match, since the range leaves H1's code alone. Every verdict below is this round's.

The fix pass's account is read as claims: the commit messages, the five close blocks of `trail/rounds/round-2.md` and the row of `gaps.md` the range rewrites. The close of round 2's finding 1 says the two `write_text` calls left in `tests/skills/test_mutation_check.py` compare no bytes. The file holds 32 such calls at the target, not two. What the close stands on still holds: each `read_bytes() ==` assertion of the file, traced to its source, compares with bytes the case wrote through `write_bytes` or read back from the file, so no case compares a text-mode write with a `\n` literal.

## Findings

### 1. A start's removal that fails where it wrote no target is re-raised unwrapped, and no case holds that path, though the close of round 2's finding 3 says one does

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/mutation_copy.py:399-411`, `tests/skills/test_mutation_copy.py:334-359`
evidence: executed `bin/agentic mutate skills/verify/scripts/mutation_copy.py` with three `--replace` pairs and `--tests "bin/test tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py -x -q -p no:xdist"`, which printed `3 mutants, 2 red, 1 SURVIVED`, the survivor being `if action != "restore":` with its `raise` turned to `if action == "never":`; executed `bin/test tests/skills/test_tmp_proofer3.py -q -p no:xdist -s`, case `test_tmp_the_case_the_fix_pass_owes`; executed `git grep -n -F '"_remove"' -- tests`, which printed `tests/skills/test_mutation_copy.py:350` alone; executed `git grep -n -F 'could not finish' -- tests`, which printed nothing and exited 1; read `skills/verify/scripts/mutation_copy.py:390-415`, `tests/skills/test_mutation_check.py:1351-1390`, `tests/skills/test_mutation_check.py:2308-2372`
regression: round-2#3
recurs: round-2#3
```

Why it matters: the unit is `start` in `skills/verify/scripts/mutation_copy.py`, the function that round 1's findings 3 and 4 and round 2's finding 3 named. H2 of `frame/design.md` says a `restored:` line means the copy is removed, and the third row of `frame/plan.md` *Judgments of the run* sends a start that cannot remove a copy after it wrote a target to `could not run`. The fix pass met both by splitting a failed removal in two. After a restore, the error is wrapped as an `OSError` naming the target and the copy. Where nothing was written, the error is re-raised as it was. The defect came from the second branch: no case holds it.

The close of round 2's finding 3 lists the paths into and out of `start`, which `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class* has a close owe where the finding carries a `recurs:` line. The close says "a removal that raises with no restore (re-raised, held by the case of `main`'s `could not run`)". No such case stands at the target. The `could not run` cases of `tests/skills/test_mutation_check.py` are a path that cannot be read (`:1351`) and the two exceptions of S18 (`:2308`, `:2334`), none of which reaches the start's removal. The only case that patches `_remove` is the one the fix pass rewrote, and it makes the removal fail after a restore. A mutation run over the branch settles it. Turning `if action != "restore":` so that it never re-raises left every case of both files green (`SURVIVED`), while the fix pass's own two mutants went red.

That mutant is no harmless shape. The probe ran the case below against the target and against the mutant. At the target, a start whose removal fails beside a target holding its original raised `PermissionError` naming the copy, said no line, and left the target and the copy alone. Under the mutant it raised `OSError: <tmp>/repo/target.py held a mutant of a run that ended and its original is written back from <copy>, but the copy could not be removed`, and `main` would print that inside `could not run`. A builder reading that line is told a file of its work tree was written that nothing touched. The probe is a probe and not a proof: it shows that the two test files hold nothing of this path, and does not search the rest of the suite beyond the `git grep` above.

The list in the close also leaves out four paths of `start`, each held by a case, so they cost the close a sentence and no code: a copy gone from its path at the open (`test_skips_a_copy_gone_from_its_path_when_the_start_opens_it`), a copy whose run ended between the open and the lock (`test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock`), a locked copy of another target skipped, and a locked copy of the start's own target refused as a run in progress (both `test_a_copy_a_live_run_holds_is_refused_for_its_target_and_skipped_for_others`).

What holds of round 2's finding 3: `start` says `restored:` only after `_remove` lands (`skills/verify/scripts/mutation_copy.py:412-418`). The probe that round 2 ran, written again, now prints no `restored:` line for a copy it could not remove. Its `could not run` line names the target, the copy and the `PermissionError`, the target holds `VALUE = 1`, and the copy stands. The sentences round 2's search printed are rewritten, and the same search at the target prints only `skills/verify/agentic-mutate.md:96` and `skills/verify/scripts/mutation_copy.py:334`, both in the new order.

The case below belongs in `Test_start` of `tests/skills/test_mutation_copy.py`, beside the case of the other branch. Under the mutant it fails on `pytest.raises(PermissionError)`, since the mutant raises a plain `OSError`. The probe ran its body at the target and under the mutant. The fix pass's close owes the four paths above by name, and names this case where round 2's close named a case of `main`'s `could not run`.

```python
    def test_re_raises_a_removal_that_fails_where_the_target_held_the_original(
        self, tmp_path, monkeypatch
    ):
        """No target was written, so the start says no line and the error is
        the removal's own: it names no restore."""
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = left_by_an_ended_run(target, holds=ORIGINAL)

        def cannot_remove(path, handle):
            handle.close()
            raise PermissionError(13, "the copies directory is read-only", path)

        monkeypatch.setattr(mod, "_remove", cannot_remove)
        said = []
        with pytest.raises(PermissionError) as raised:
            mod.start(str(target), say=said.append)
        assert said == []
        assert "written back" not in str(raised.value), raised.value
        assert os.path.exists(copy) and target.read_bytes() == ORIGINAL
```

```iadd
verdict: fixed 2678fb277
answer: The paste-ready case is in `Test_start` as `test_re_raises_a_removal_that_fails_where_the_target_held_the_original`, and the mutant `if action != "restore": raise` turned to `if action == "never": raise` is red under `agentic mutate` with the narrow suite (2 mutants, 2 red, 0 SURVIVED, the other being the read-error refusal turned to `remove`). This is the third finding on `start`, so I took no further edge and listed every path out of it from its code at HEAD, one case each: (1) no copy listed, or a copy of another worktree, returns `([], False)` (`test_a_start_in_another_worktree_does_not_see_the_copy`); (2) a path gone at the open is skipped (`test_skips_a_copy_gone_from_its_path_when_the_start_opens_it`); (3) a copy that cannot be opened is refused (`test_refuses_a_copy_the_start_cannot_open_and_writes_to_no_target`); (4) a locked copy of another target is skipped and (5) a locked copy of the start's own target is refused as a run in progress (both `test_a_copy_a_live_run_holds_is_refused_for_its_target_and_skipped_for_others`); (6) a copy whose run ended between the open and the lock is skipped (`test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock`, skipped where a held file cannot be removed); (7) a copy whose bytes cannot be read is refused (`test_refuses_a_copy_whose_bytes_cannot_be_read_and_writes_to_no_target`, new, seen red under the mutant above); (8) a copy cut, of an unknown format, no JSON object, or whose bytes are not its `original` is refused (`test_refuses_a_copy_whose_first_line_is_cut`, `test_refuses_a_format_it_does_not_know`, `test_refuses_a_first_line_that_is_json_and_no_object`, `test_refuses_a_copy_whose_bytes_are_not_the_original_it_names`); (9) a target holding neither, or standing and unreadable, is refused with nothing written (`test_refuses_a_target_holding_neither_and_leaves_every_target_alone`, `test_refuses_a_target_that_stands_and_cannot_be_read`); (10) any refusal returns before a write; (11) a restore that did not land says `not restored:`, keeps the copy and goes on (`test_refuses_a_restore_that_did_not_land_as_not_restored_and_goes_on`, `test_refuses_a_restore_whose_bytes_do_not_match_what_the_copy_names`); (12) a restore and a removal that land say `restored:` after the removal (`test_accepts_a_target_holding_a_mutant_the_copy_names_and_restores_it`); (13) a target holding the original removes the copy and says nothing (`test_accepts_a_target_holding_the_original_and_writes_nothing`); (14) a removal that fails after a restore raises an `OSError` naming the target and the copy (`test_says_each_restored_line_once_its_copy_is_removed_and_names_one_it_could_not_remove`); (15) a removal that fails with nothing written re-raises as it was (the new case); (16) a copy beside a target in no work tree is decided by a start on that target (`test_a_copy_beside_a_target_in_no_work_tree_is_decided_by_a_start_on_that_target`). The docstring of `start` now states the rule it decides by: a copy is acted on only where the start holds its lock, the path still names the file it holds, and every fact the decision stands on was read exactly; it lists no kinds. Round 3's `confirms: round-2#1` is right that the close of round-2#1 is wrong where it says "the two left": 32 `write_text` calls remain in `tests/skills/test_mutation_check.py`, and none compares bytes against a `\n` literal; that close stands in the committed `trail/rounds/round-2.md`, which a fix pass does not edit, so this answer is what holds. The account of the read of the range: I ran `bin/agentic range --from eacca8070 --out <scratch>/range-fix3.txt --fix-pass agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run` at HEAD `1897144fb` and read what it wrote, the hunks of `mutation_copy.py` and `tests/skills/test_mutation_copy.py`; the read found that the rule paragraph first said every copy failing the lock is skipped, which the own-target refusal contradicts, and I corrected it in the next commit.
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `repo_with` writes the target's bytes (`tests/skills/test_mutation_check.py:534-542`), and the three other writes the finding named now write bytes (`:2134`, `:2215`, `:2282`). The class is every byte compare of the file against a text-mode write. Each `read_bytes() ==` assertion of the file was traced to its source. Every one compares with bytes the case wrote through `write_bytes`, or with a variable written that way, and none with a file written by `write_text`. Run 47957054847 at `f169ba1e8`, which held the fixture's repair and not yet the three other writes, passed on every leg, the four Windows groups among them. The three other writes are read, and their Windows leg is the orchestrator's (`## Not judged`). Executed through the run's legs and read.

```iadd
confirms: round-2#2
```
What holds: the case `test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock` skips where removing a file held open raises `PermissionError`, asked by attempting the removal (`tests/skills/test_mutation_copy.py:384-394`). On macOS the removal succeeds and both parameters ran and passed in the narrow run below. The Windows group that failed on the case in run 47955862090 passed in run 47957054847 at `f169ba1e8`. The module docstring now states the Windows end under **Edges the lock does not close.** (`skills/verify/scripts/mutation_copy.py:68-74`). The code bears it out: the run's `finally` puts the file back before `copy.end()` (`skills/verify/scripts/mutation_check.py:593-596`, `:652-656`), and on Windows `_remove` closes the handle before `os.remove` (`skills/verify/scripts/mutation_copy.py:147-157`), so a failed removal leaves an unlocked copy beside a restored file, which a start removes (S8). Executed through the run's legs and read.

```iadd
confirms: round-2#4
```
What holds: the list of verdicts in `skills/verify/agentic-mutate.md:109-123` gives `restored:` as a start's line and no verdict, and its `refused` names a start's refusal of a left copy and says nothing was written to any file. Its `not restored` says a start's line names the file it wrote and that the start still restores the other copies. Each word carries the meaning H2 gives it and the module docstring's table gives it (`skills/verify/scripts/mutation_check.py:130-139`). The `restored:` entry does not repeat H2's clause that the bytes read back hash to `original`, and neither does the table; a builder acts on the line the same way either way. Read.

```iadd
confirms: round-2#5
```
What holds: the case carries `os.name != "nt" and os.geteuid() == 0` (`tests/skills/test_mutation_copy.py:270-272`). The class is every case of both files that rests on a file mode. `grep -n "os.chmod\|geteuid"` over both files lists seven `os.chmod` cases, at `tests/skills/test_mutation_copy.py:281`, `:298`, `:319` and `tests/skills/test_mutation_check.py:1265`, `:1369`, `:2242`, `:2272`, and the stand-in `LOCKS_THE_MUTANT` (`tests/skills/test_mutation_check.py:372-379`), whose case is guarded at `:1238-1240`. Each carries a root guard. No run as root was taken. Executed for the list, read for the guards.

What matched: the records a later step acts on that the range changes. `gaps.md`'s diff rewrites its second row in place, adding the Windows repair and the open question of a run's removal against a start's handle, and takes no row out. `changelog.md`, the frame and `frame/questions.md` are not in the range, and their sentences on the start's lines, `could not run` and the Windows end still state the target. Read.

What matched: the range adds no test function. It renames the case of round 2's finding 3 and rewrites its assertions, and adds a skip to two others. So no new test is read against its group. `bin/agentic layout --pairs` printed `0 pairs` in round 1, and the range adds no test file. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite's Windows leg for the fix pass, run 47958121536 at `59e82bfe9`, which was in progress when this round ran; this round read run 47957054847 at `f169ba1e8` and ran no Windows host | `tests/skills/test_mutation_check.py`, `tests/skills/test_mutation_copy.py`, `skills/verify/scripts/mutation_copy.py` | the orchestrator, which reads the run's legs before the pull request opens |
| The broad gate at the target, labelled `unverified` by the build; this round ran only the narrow suites below | the whole suite, lint and typecheck | the orchestrator (contract rule 2) |
| A run of the mode-based cases as root | `tests/skills/test_mutation_copy.py`, `tests/skills/test_mutation_check.py` | nobody runs one; the guards are read above |
| A kill of the command on Windows outside the suite, and a `SIGKILL` and its next start on Linux by hand | `frame/plan.md` *Operational impact* | nobody runs these by hand, as *Operational impact* states |
| Owlery's run of 2026-12-05 that the issue cites | `frame/design.md` G9 | the orchestrator, where the pull request quotes it |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`, in the clone at the target | exit 0, `158 passed`, on macOS |
| `bin/agentic mutate skills/verify/scripts/mutation_copy.py` with three `--replace` pairs: `if action != "restore":` and its `raise` to `if action == "never":`, `if action != "restore":` to `if action == "restore":`, and the last `if action == "restore":` after `held.remove` to `!=`; `--tests "bin/test tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py -x -q -p no:xdist"` | exit 1, `3 mutants, 2 red, 1 SURVIVED, 0 with no verdict`; mutant 1 survived |
| `bin/test tests/skills/test_tmp_proofer3.py -q -p no:xdist -s`, run once | `4 passed`. Copies directory read-only, target holding the original: exit 2, `could not run: ... (PermissionError: ... '<copy>')`, the target at `VALUE = 1`, the copy standing. The same with the target holding the mutant: exit 2, no `restored:` line, `could not run: ... (OSError: <tmp>/repo/a.py held a mutant of a run that ended and its original is written back from <copy>, but the copy could not be removed (PermissionError: ...))`, the target at `VALUE = 1`, the copy standing. The case of finding 1 at the target: no line said, `PermissionError` naming the copy, target and copy unchanged. The same case under the mutant: no line said, `OSError: <tmp>/repo/target.py held a mutant of a run that ended and its original is written back from <copy>, ...` |
| `git grep -n -F '"_remove"' -- tests` | `tests/skills/test_mutation_copy.py:350` alone |
| `git grep -n -F 'could not finish' -- tests` | no line, exit 1 |
| `git grep -n -E 'printed as its restore lands\|said as its restore lands\|restored:. lines it\|does not lose its\|as its restore lands' -- skills tests` | `skills/verify/agentic-mutate.md:96` and `skills/verify/scripts/mutation_copy.py:334`, both stating the line after the removal |
| `gh run view 47957054847 --json status,conclusion,headSha,jobs` | completed, `success`, at `f169ba1e8`: lint, both ubuntu legs, the macOS leg and the four Windows groups passed |
