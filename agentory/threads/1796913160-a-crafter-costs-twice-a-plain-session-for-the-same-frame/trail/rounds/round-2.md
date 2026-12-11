# Review round 2: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

```iadd
target: a1dee262b, fixes 4750bff9a..a1dee262b
```

This round reads the fix range `git diff 4750bff9a..a1dee262b`: `609148b05` and `6361420ed` change `skills/verify/scripts/revert_check.py`, `tests/skills/test_revert_check.py` and `tests/skills/test_range_read.py`, and `91831da34`, `bac63f31e` and `a1dee262b` change the work item's records alone. The range holds no merge of the base. The probes ran in a `git clone --no-local` of the worktree at `a1dee262b` under the round's scratch directory, with its own `.venv` that `bin/test` built there. A second clone at `4750bff9a` ran the old code of row 7 of `## Probes`.

Carried from round 1 and not re-established: where `agentic red` lives and what its helpers are for, and round 1's answers to whether the change does what #1926 asks at *Asked* 2 and 3 outside the fix range. Re-established here: every verdict on the fix diff, each of the fix pass's three `seen red` claims (row 2 of `## Probes`), and round 1's probe of finding 1 and break of finding 3, both written again from round 1's `## Probes` rows and run at `a1dee262b`.

The new case `Test_main::test_refuses_an_interrupt_inside_the_restore_and_keeps_the_marker` raises its interrupt in the process under test, and the cases' command it runs is waited on to its exit by `mutation_check.run_cases`. So it drives no program that answers in its own time, and `skills/code-review/when-a-case-acts.md` finds nothing in it.

Round 1's two nits on the refusal and ending lists still stand at `a1dee262b`. The `add` row of `frame/design.md` `## Rule changes` still lists no `could not start`, and the `Added` bullet of `changelog.md` still lists no `not restored`, `could not start` or `could not run` among the endings with no verdict. The orchestrator corrects those nits as round 1 recorded them, so this round does not write them again.

## Findings

### 1. `agentic red` refuses a case-only rename and a file that became a directory as "a file ... stands on disk", and tells the person to move a file HEAD tracks out of the work tree

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:254-268`, `skills/verify/scripts/revert_check.py:30-32`, `tests/skills/test_revert_check.py`
evidence: executed `python3 test_tmp_round2.py <clone>` in the round's scratch directory, worlds A and B (row 5 of `## Probes`); executed `python3 test_tmp_round2_old.py <clone at 4750bff9a>` (row 7 of `## Probes`); executed `git grep -n -F 'stands on disk' a1dee262b`; read `skills/verify/scripts/revert_check.py:254-268`, `skills/verify/scripts/revert_check.py:361-399`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the refusal names a file HEAD tracks and says "Move it out of the work tree first". A person who obeys moves a tracked file. That leaves an uncommitted change, so the next start is refused again, this time for the uncommitted change. The run can show nothing in either case, so the refusal itself is right. What is wrong is the reason it gives and the act it asks for.

The unit is the `standing` guard of `planned` that `609148b05` added. The guard reads `os.path.lexists` at each path of `only_at_commit`. On a file system that folds case, as macOS and Windows do by default, that call answers yes for `pkg/Mod.py` where HEAD tracks `pkg/mod.py`. Where HEAD tracks a directory at the path, it answers yes too. The correction row of `91831da34` grounds the refusal on a file "the restore would write over ... and the put-back remove". The fix tests whether anything at all answers to that name on disk. The defect comes from that difference: the file system answers for HEAD's own file, so the guard cannot tell it from an untracked or ignored one. The comment at `:255-258` claims "One that stands on disk now is untracked or ignored, since HEAD does not track it", and these two worlds make that claim false.

The probes built both worlds, each with `git status --porcelain` clean before the run. In world A the base tracks `pkg/Mod.py` and HEAD renames it to `pkg/mod.py` with the fix. In world B the base tracks a file `pkg/util` and HEAD tracks `pkg/util/__init__.py`. At `a1dee262b`, `agentic red --from <base> --tests "<python> check.py" pkg` printed this at exit 2, with `pkg/Mod.py` in world A and `pkg/util` in world B: `agentic red: refused: a file the commit holds and HEAD does not stands on disk, untracked or ignored, and the run would write the commit's bytes over it and then remove it: pkg/Mod.py. Move it out of the work tree first. Nothing was written.`

At `4750bff9a`, world A ended at `not restored ( D pkg/mod.py)`, and the `pkg` directory was gone. The put-back had removed `pkg/Mod.py` by its folded name, which is HEAD's `pkg/mod.py`, and had then removed the empty parent. So the new refusal is safer than the old run, and the fix keeps it. The fix gives these paths a refusal of their own, whose reason is true and which asks for no move.

`git grep -n -F 'stands on disk' a1dee262b` prints these statements of the refusal outside the round records: `skills/verify/scripts/revert_check.py:30`, `:256` and `:264`; `tests/skills/test_revert_check.py:253`; `changelog.md:3`, its `Added` bullet; `frame/design.md:176`, the `add` row of `## Rule changes`; and `frame/plan.md:88`, the correction row. The snippets below cover the module and its cases. The fix pass adds the new refusal to the refusal list of `changelog.md:3`. The builder does not write the frame, so the fix pass names `frame/design.md:176` in its hand-back for the orchestrator's correction row. A search on these words is a sample, and a statement of the refusal in other words escapes it.

```python
# skills/verify/scripts/revert_check.py, `planned`, in place of lines 254-268.
# Precondition: git spells each path from the top with `/`. The case fold is
# compared on every file system: where the file system tells the two names
# apart, the run is refused here as well, and only the reason differs.
    only_at_commit = sorted(set(at_commit) - set(at_head_files))
    listed = _git(top, "ls-tree", "-r", "-z", "--name-only", "--full-tree", head)
    head_all = [name for name in listed.stdout.split("\0") if name]
    # HEAD tracks a directory at the path, or a file whose name differs from
    # it in case alone, which a file system that folds case reads as one
    # name: what stands there is HEAD's, and the put-back would remove it.
    shadowed = [
        rel
        for rel in only_at_commit
        if any(
            name.startswith(rel + "/")
            or (name != rel and name.casefold() == rel.casefold())
            for name in head_all
        )
    ]
    if shadowed:
        raise Refused(
            "HEAD tracks a directory, or a file whose name differs in case "
            "alone, where the commit holds the file "
            + "; ".join(shadowed)
            + ", so the run cannot write the commit's file there and put "
            "HEAD's back; nothing in the work tree needs to move"
        )
    # The write from the commit puts its bytes at each of these, and the
    # put-back removes them. One that stands on disk now is untracked or
    # ignored, since HEAD tracks nothing at its name, and `git status` above
    # lists no ignored file: no commit holds its bytes.
    standing = [
        rel for rel in only_at_commit if os.path.lexists(gitcmd.under_root(top, rel))
    ]
    if standing:
        raise Refused(
            "a file the commit holds and HEAD does not stands on disk, untracked "
            "or ignored, and the run would write the commit's bytes over it and "
            "then remove it: " + "; ".join(standing) + ". Move it out of the "
            "work tree first"
        )
```

```python
# skills/verify/scripts/revert_check.py, the docstring's refusal list, before
# the item on a file that stands on disk:
  a file the commit holds where HEAD tracks a directory, or a file whose name
    differs in case alone, since the put-back would remove HEAD's
```

```python
# tests/skills/test_revert_check.py, class Test_planned.
    def test_refuses_a_file_the_commit_held_where_head_tracks_a_directory(
        self, world
    ):
        """Round 2 finding 1 of #1926: HEAD tracks `old_only.py/keep.py`, so
        what stands at `old_only.py` is HEAD's directory and no file the
        person keeps. The refusal says so and asks for no move."""
        repo, base = world
        (repo / "old_only.py").mkdir()
        (repo / "old_only.py" / "keep.py").write_text("K = 1\n", encoding="utf-8")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "a directory where old_only.py stood")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        assert "HEAD tracks a directory" in str(refused.value)
        assert "Move it out" not in str(refused.value)
```

```iadd
verdict: fixed 43cb99326
answer: `planned` now reads HEAD's whole file list (`_files(top, head, ["."])`) and, before the `standing` guard, refuses at exit 2 each file of `only_at_commit` where HEAD tracks a directory at its name or a file whose name differs from it in case alone, compared by `casefold` on every file system; the reason says what stands there is HEAD's and that nothing in the work tree needs to move, and the `standing` guard's comment now says HEAD tracks nothing at the name it reads. The fix adds a guard and replaces no mechanism. `recurs: round-1#1` owes the paths into and out of `planned`'s guards on `only_at_commit`: a name HEAD tracks as a directory (`Test_planned::test_refuses_a_file_the_commit_held_where_head_tracks_its_name[dir]`), a name HEAD tracks in another case (`[case]`), an ignored copy on disk (`test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk`), an untracked copy under a named path (`test_refuses_an_untracked_file_under_a_named_directory`), and nothing at the name (`Test_main::test_accepts_a_path_that_did_not_stand_and_counts_it` and the cases that name `old_only.py`); the rule each path decides by is whether what answers to the name on disk is HEAD's. Shown red against `a1dee262b` by `bin/agentic red --from a1dee262b --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k test_refuses_a_file_the_commit_held_where_head_tracks_its_name" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as a1dee262b holds them, exit 0 at HEAD 43cb99326; ...)`, failing on the old reason `... Move it out of the work tree first`. Mutants `if shadowed:` to `if False:`, the directory test to `False` and the case fold to `name == rel` were red in a batch of 8 (`agentic mutate: 8 mutants, 7 red, 1 SURVIVED`; the survivor is finding 2's and was taken out of the code in `b52f04598`). The docstring's refusal list and `changelog.md`'s `Added` bullet name the new refusal. The evidence's `git grep -n -F 'stands on disk'`, run again at `7852789ee`, prints `revert_check.py:33`, `:47`, `:190`, `:294` and `:302`, which state the ignored-file refusal or the on-disk reading and stand; `tests/skills/test_revert_check.py:276`, the ignored-file case; `changelog.md:3`, rewritten; `frame/design.md:176` and `frame/plan.md:88`, which the builder does not write and the hand-back names; the round records; and test files of other modules that use the words for another fact.
location: `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md`
```

### 2. After an interrupt in the put-back, `agentic red` removes its marker and says the paths hold what HEAD holds, though a file the commit held and HEAD ignores still stands with the commit's bytes

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:435-446`, `skills/verify/scripts/revert_check.py:596-612`, `skills/verify/scripts/revert_check.py:80-83`, `tests/skills/test_revert_check.py`
evidence: executed `python3 test_tmp_round2.py <clone>` in the round's scratch directory, world C (row 5 of `## Probes`); executed the break of row 4 of `## Probes`, `bin/test tests/skills/test_revert_check.py -q -p no:xdist` with `if not left:` at `skills/verify/scripts/revert_check.py:439` replaced by `if False:`; read `skills/verify/scripts/revert_check.py:182-190`, `skills/verify/scripts/revert_check.py:361-399`, `skills/verify/scripts/revert_check.py:596-612`
reopens: round-1#2
recurs: round-1#2
```

Why it matters: the close does not hold. Its answer says the `except BaseException` arm of `red_run` "removes the marker only where `_changed` lists nothing". `_changed` reads `git status`, which lists no ignored file. The fix of round-1#1, in the same commit, refuses at the start for exactly that reason. So an interrupt can leave a path differing from HEAD without the arm seeing it. In that case the marker goes, and the last line says what the tree does not hold. That is the ending round-1#2 named, and the correction row of `a1dee262b` says such an interrupt "keeps the marker and its line says the paths are not back".

Probe world C showed it. The base tracks `pkg/calc.py` with the defect and `pkg/gen.py`. HEAD fixes `pkg/calc.py`, untracks `pkg/gen.py` and ignores it, and no copy of it stands on disk. The probe raised `KeyboardInterrupt` at the put-back's `os.remove` of `pkg/gen.py`, which comes after the tracked paths are back. `main` returned 2 and printed `agentic red: interrupted: no verdict. What the run started was ended, and the paths hold what HEAD holds.` The marker was gone, and `pkg/gen.py` stood holding `GENERATED = 'base'`. `git status --porcelain` printed nothing. The next start refused with the new guard's reason, telling the person to move the run's own leftover out of the work tree.

Two further parts of the class the fix owed are uncovered:

- **No case holds the arm where the paths are back.** With `if not left:` at `:439` replaced by `if False:`, the marker stays after every interrupt. All 36 cases of `tests/skills/test_revert_check.py` passed against that break. The `kept` reading in `main` (`:598`) has no case on its false side either. The fix changed this behaviour, from a removal that ran every time to one with a condition, and only the true side is held.
- **The `could not run` arm says nothing of a kept marker.** An exception other than `NotRestored` that leaves from `_put_back` reaches the same arm. Examples are a `gitcmd.Failed` from its `git status`, or an `OSError` from `_clear`. That arm keeps the marker where the paths differ, but `main`'s `could not run` line (`:610-612`) neither says the paths are not back nor names the marker.

```python
# skills/verify/scripts/revert_check.py, `red_run`, in place of lines 435-446.
    except BaseException:
        # An interrupt inside the restore can leave the paths as the commit
        # holds them, so the marker goes only where they are back. `git
        # status` lists no ignored file, so each file the commit held and
        # HEAD does not is looked for on disk too.
        left = _changed(plan.top, plan.paths)
        standing = [
            rel
            for rel in plan.only_at_commit
            if os.path.lexists(gitcmd.under_root(plan.top, rel))
        ]
        if not left and not standing:
            os.remove(marker)
        else:
            written = [entry[3:] for entry in left if entry.startswith("?? ")]
            meta["remove"] = sorted(set(plan.only_at_commit) | set(written))
            with open(marker, "w", encoding="utf-8") as stream:
                json.dump(meta, stream)
        raise


# `main`, in place of lines 596-612: one sentence for both arms.
    except (KeyboardInterrupt, Exception, gitcmd.Failed) as exc:
        kept = plan is not None and os.path.exists(_marker_path(plan.top))
        where = (
            f"the paths are not back as HEAD holds them; the next start prints "
            f"the commands that put them back, then delete {_marker_path(plan.top)}"
            if kept
            else "the paths hold what HEAD holds"
        )
        if isinstance(exc, KeyboardInterrupt):
            by = f" ({exc.name})" if isinstance(exc, mutation_check.Signalled) else ""
            _say(
                f"{LEAD}{INTERRUPTED}: no verdict{by}. What the run started was "
                f"ended, and {where}."
            )
        else:
            _say(
                f"{LEAD}{COULD_NOT_RUN}: {type(exc).__name__}: {exc}. No verdict, "
                f"and {where}."
            )
        return 2
```

The module docstring at `:80-83` says the marker stays where "an interrupt that leaves a path differing from HEAD" ends the run. The fix pass extends that sentence to the `could not run` ending, and says that an ignored file the commit held is looked for on disk. The `Added` bullet of `changelog.md:3` says the marker stays where "an interrupt left a path differing from HEAD", and the fix pass extends it the same way. The `add` row of `frame/design.md:176` gives `could not run` "the paths as HEAD holds them". The fix pass names that cell in its hand-back for the orchestrator's correction row.

```python
# tests/skills/test_revert_check.py, class Test_main.
    def test_accepts_an_interrupt_before_the_write_and_removes_the_marker(
        self, world, capsys, monkeypatch
    ):
        """Round 2 finding 2 of #1926: an interrupt at the write from the
        commit. The put-back finds the paths as HEAD holds them, so the
        marker goes and the line says the paths hold what HEAD holds."""
        repo, base = world
        real = rc._git

        def interrupted(top, *args):
            if f"--source={base}" in args:
                raise KeyboardInterrupt
            return real(top, *args)

        monkeypatch.setattr(rc, "_git", interrupted)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.setattr(rc, "_git", real)
        assert code == 2, last
        assert "the paths hold what HEAD holds" in last
        assert not os.path.exists(marker(repo))
        assert clean(repo)

    def test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker(
        self, world, capsys, monkeypatch
    ):
        """Round 2 finding 2 of #1926: `old_only.py` stood at the base and
        HEAD ignores it, so `git status` does not list the copy the write
        put there. An interrupt at its removal keeps the marker."""
        repo, base = world
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "old_only.py\n", encoding="utf-8"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore old_only.py")
        real = os.remove

        def interrupted(path, *args, **kwargs):
            if str(path).endswith("old_only.py"):
                raise KeyboardInterrupt
            return real(path, *args, **kwargs)

        monkeypatch.setattr(rc.os, "remove", interrupted)
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_add.py"),
            "calc.py",
            "old_only.py",
        )
        monkeypatch.setattr(rc.os, "remove", real)
        assert code == 2, last
        assert "the paths are not back as HEAD holds them" in last
        assert os.path.exists(marker(repo))
        assert (repo / "old_only.py").read_text(encoding="utf-8") == BASE["old_only.py"]
        code, last, commands = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert last.startswith("agentic red: refused"), last
        assert any("clean" in c and "old_only.py" in c for c in commands), commands
```

```iadd
verdict: fixed 43cb99326
answer: Whether the paths are back after an interrupt or an error is now `git status` of the paths listing nothing and no file of `only_at_commit` standing on disk: `_changed` takes the files the commit held and HEAD does not as `gone`, and adds `!! <file>` for each that stands on disk and `git status` did not list, and `red_run`'s `except BaseException` arm reads it with `plan.only_at_commit`, keeping the marker and naming the file in its `remove` where one stands. `_put_back` keeps `git status` alone (`b52f04598`), since it removes each such file itself or puts its failure in `problems`; with `gone` there the mutant that dropped it survived, as no input changed the verdict, the commands or the marker. `main` reads the kept marker in one arm for `interrupted` and `could not run`, and the `could not run` line now says the paths are not back and names the marker where it stands. `recurs: round-1#2` owes the paths out of `red_run` with each case: a verdict (`Test_main::test_accepts_a_red_case_and_says_red_at_exit_0`), `not restored` (`test_refuses_a_restore_that_did_not_land_and_keeps_the_marker`), an interrupt before the write, the paths back (`test_accepts_an_interrupt_before_the_write_and_removes_the_marker`, new), an interrupt at the restore from HEAD (`test_refuses_an_interrupt_inside_the_restore_and_keeps_the_marker`), an interrupt at an ignored file's removal (`test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker`, new), an error at the restore (`test_refuses_an_error_inside_the_restore_and_says_the_marker_stands`, new), and a run past its timeout (`test_refuses_a_run_past_its_timeout_and_puts_the_paths_back`); the rule is that the marker goes only where the paths read back. The two new cases that hold changed behaviour were shown red against `a1dee262b` by `bin/agentic red --from a1dee262b --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, each `agentic red: red`, failing on `'the paths are not back as HEAD holds them' in 'agentic red: interrupted: ... the paths hold what HEAD holds.'` and in `'agentic red: could not run: RuntimeError: the restore failed. No verdict.'`; the interrupt-before-the-write case holds behaviour that stood before (`agentic red` printed `not red`), and its red is the mutant `if not left:` to `if False:`, red in the batch, with the mutants that drop `gone` from the arm, drop the on-disk reading in `_changed` and confine `kept` to an interrupt. The module docstring's paragraphs on the put-back and the marker and `changelog.md`'s `Added` bullet say what reads the paths as back and that the marker stays at an interrupt or an error that leaves them not back.
location: `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md`
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the class round 1 built, an untracked or ignored file of `only_at_commit` standing on disk at the start, is refused before anything is written (`skills/verify/scripts/revert_check.py:254-268`). Round 1's probe, written again from its row 3 and run at `a1dee262b`, ended at exit 2 with the refusal naming `pkg/local.cfg`, and the file still held `MY OWN SETTINGS` (row 6 of `## Probes`). The fix pass's `seen red` of `Test_planned::test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk` was run again and printed `agentic red: red`, failing on `DID NOT RAISE Refused` (row 2 of `## Probes`). The guard reaches beyond its class, and finding 1 above holds that part. Executed.

```iadd
confirms: round-1#3
```
What holds: `Test_main::test_accepts_a_local_root_reading_two_records_on_disk` now asserts the summary's `not printed: <path>, absent` line (`tests/skills/test_range_read.py:768-771`). Round 1's break was run again, with `absent.append(shown)` at `skills/implement/scripts/range_read.py:490` replaced by `pass`. It failed that case on the new assertion, `1 failed, 44 passed` (row 3 of `## Probes`). Executed.

What matched: whether the fix diff still does what #1926's *Asked* 3 asks. `agentic red` still writes the paths as the commit holds them, runs the cases and puts the paths back. The narrow runs of the two changed test modules passed, `81 passed` (row 1 of `## Probes`). Executed.

What matched: the fix diff splits no module, and it removes, moves or narrows no case. It adds three cases and widens one, so it touches no seam that *Probes and regression tests* has a round break. Read: `git diff 4750bff9a..a1dee262b -- tests`.

## Nits

| What differs | Location |
|---|---|
| The `add` row's cell of what `agentic red` reads names `git status` "before the first run and after the restore", and not the read on disk of each file the commit holds and HEAD does not, which the refusal of `91831da34` stands on, or the `git status` the interrupt arm reads | `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/design.md:176` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: `unverified` here, since a round runs narrow | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |
| `agentic red` and its cases on Linux and Windows. Every run of this round was on one macOS machine, whose file system folds case, and finding 1's world A behaves otherwise on a file system that does not fold case | `skills/verify/scripts/revert_check.py`, `tests/skills/test_revert_check.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| In the clone at `a1dee262b`, `bin/test tests/skills/test_revert_check.py tests/skills/test_range_read.py -q -p no:xdist` | exit 0, `81 passed` |
| In the clone, `bin/agentic red --from 4750bff9a --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, once for each of `test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk`, `test_refuses_a_restore_that_did_not_land_and_keeps_the_marker` and `test_refuses_an_interrupt_inside_the_restore_and_keeps_the_marker` | exit 0 each, `agentic red: red (exit 1 with the paths as 4750bff9 holds them, exit 0 at HEAD a1dee262; ...)`. The cases failed on `DID NOT RAISE Refused`, on `assert 'pkg/left.txt' in []` and on the interrupted line's old wording, as the closes of round 1 record. `git status --porcelain` printed nothing after them |
| In the clone, `absent.append(shown)` at `skills/implement/scripts/range_read.py:490` replaced by `pass` through the `Edit` tool, then `bin/test tests/skills/test_range_read.py -q -p no:xdist` | exit 1, `1 failed, 44 passed`. `test_accepts_a_local_root_reading_two_records_on_disk` failed on `assert 'not printed: .git/agentory/threads/1700000000-a-work-item/changelog.md, absent' in ...`. The line was restored through the `Edit` tool, and `git status --porcelain` printed nothing |
| In the clone, `if not left:` at `skills/verify/scripts/revert_check.py:439` replaced by `if False:` through the `Edit` tool, then `bin/test tests/skills/test_revert_check.py -q -p no:xdist` | exit 0, `36 passed`: no case failed on the break (finding 2). The line was restored through the `Edit` tool, and `git status --porcelain` printed nothing |
| `python3 test_tmp_round2.py <clone>` in the round's scratch directory. Three fixture repositories ran through the clone's `bin/agentic red` and, for C, its `main` in process. A: the base tracks `pkg/Mod.py`, and HEAD renames it to `pkg/mod.py` with the fix. B: the base tracks the file `pkg/util`, and HEAD tracks `pkg/util/__init__.py`. C: the base tracks `pkg/gen.py`, HEAD untracks and ignores it, and `os.remove` raises `KeyboardInterrupt` at `pkg/gen.py` | A and B: exit 2, `agentic red: refused: a file the commit holds and HEAD does not stands on disk, untracked or ignored, ...: pkg/Mod.py` (B: `pkg/util`) `. Move it out of the work tree first. Nothing was written.` C: exit 2, `agentic red: interrupted: no verdict. What the run started was ended, and the paths hold what HEAD holds.`. The marker was gone, `pkg/gen.py` held `GENERATED = 'base'` and `git status --porcelain` printed nothing. The next start was refused, naming `pkg/gen.py` and saying `Move it out of the work tree first` |
| `python3 test_tmp_ignored.py <clone>` in the round's scratch directory, round 1's row 3 written again: the base tracks `pkg/local.cfg`, and HEAD untracks and ignores it, with a local copy holding `MY OWN SETTINGS` | exit 2, `agentic red: refused: a file the commit holds and HEAD does not stands on disk, ...: pkg/local.cfg. Move it out of the work tree first. Nothing was written.`. `pkg/local.cfg` still held `MY OWN SETTINGS` |
| `python3 test_tmp_round2_old.py <clone at 4750bff9a>` in the round's scratch directory, worlds A and B of row 5 through the old code | A: exit 2, `agentic red: not restored: a path still differs from HEAD after the restore ( D pkg/mod.py)`. The `pkg` directory no longer existed, and the script stopped on its own `FileNotFoundError` there, so world B did not run |
