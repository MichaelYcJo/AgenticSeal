# Review round 3: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

```iadd
target: f1f5be8e6, fixes a1dee262b..f1f5be8e6
```

This round reads the fix range `git diff a1dee262b..f1f5be8e6`. In it, `43cb99326`, `b52f04598` and `7852789ee` change `skills/verify/scripts/revert_check.py` and `tests/skills/test_revert_check.py`. The commits `50c5773a5`, `2aae976b8` and `f1f5be8e6` change the work item's records alone. The range holds no merge of the base. The probes ran in a `git clone --no-local` of the worktree at `f1f5be8e6` under the round's scratch directory, with its own `.venv` that `bin/test` built there. A second clone at `a1dee262b` ran the old code of row 4 of `## Probes`.

Carried from rounds 1 and 2 and not re-established: where `agentic red` lives and what its helpers are for, and round 1's answers to whether the change does what #1926 asks at *Asked* 2 and 3 outside the fix range. Re-established here: every verdict on the fix diff, the fix pass's three `seen red` claims (row 8 of `## Probes`), three of the mutants its answers name (rows 5 to 7), and round 2's worlds A, B and C, written again from its `## Probes` row 5 and run at `f1f5be8e6` (row 3, worlds HA, HB and F).

The three cases the fix diff adds raise their interrupt or their error in the process under test. The cases' command each one runs is waited on to its exit by `mutation_check.run_cases`. So no case drives a program that answers in its own time, and `skills/code-review/when-a-case-acts.md` finds nothing in them.

Round 1's two nits on the lists of refusals and endings are carried and not written again. The `add` row of `frame/design.md` `## Rule changes` still lists no `could not start`. The `Added` bullet of `changelog.md` still lists no `could not start` or `could not run` among the endings with no verdict. The orchestrator corrects those nits as round 1 recorded them.

## Findings

### 1. `agentic red` still tells the person to move a directory HEAD tracks, where that directory's name differs in case alone from a file the commit held

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:270-292`, `skills/verify/scripts/revert_check.py:30-32`, `tests/skills/test_revert_check.py:237-258`, `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md`
evidence: executed `python3 test_tmp_round3.py <clone>` in the round's scratch directory, world D (row 3 of `## Probes`); executed `git grep -n -F 'differs in case' f1f5be8e6` and `git grep -n -F 'differs from it in case' f1f5be8e6`; read `skills/verify/scripts/revert_check.py:270-306`
reopens: round-2#1
recurs: round-2#1
```

Why it matters: the close of round-2#1 does not hold for its whole class. Its answer names the rule each path decides by: whether what answers to the name on disk is HEAD's. The guard `shadowed` that `43cb99326` added in `planned` does not test that rule. It tests two shapes: a directory at the exact name (`name.startswith(rel + "/")`), and a file whose name differs in case alone (`name.casefold() == rel.casefold()`). A directory whose name differs in case alone is neither shape. It passes the guard. On a file system that folds case, `os.path.lexists` at the commit's name then answers yes for HEAD's directory, so the `standing` guard refuses with the reason round-2#1 named.

Probe world D showed it. The base tracks the file `pkg/Util`, and HEAD tracks `pkg/util/__init__.py`. `git status --porcelain` printed nothing before the run. At `f1f5be8e6`, `agentic red --from <base> --tests "<python> check.py" pkg` printed this at exit 2: `agentic red: refused: a file the commit holds and HEAD does not stands on disk, untracked or ignored, and the run would write the commit's bytes over it and then remove it: pkg/Util. Move it out of the work tree first. Nothing was written.` What stands at `pkg/Util` on that disk is HEAD's directory `pkg/util`. A person who obeys moves a tracked directory, and the next start is refused again for the uncommitted change. The comment at `:273-274` says the fold "is compared on every file system, so the refusal does not turn on which one the worktree sits on". For this path the refusal does turn on it: where the file system does not fold case, `lexists` answers no and the run goes on.

The parts of the class the close named do hold. Round 2's worlds A and B, written again (HA and HB, row 3), now end at the new refusal, which asks for no move. The fold the guard compares is `str.casefold`. A file system can fold names in other ways, as macOS also treats two Unicode spellings of an accented name as one. This round did not probe that, so this list of the folds is a sample, and the fix pass names what it does not reach as one.

`git grep -n -F 'differs in case' f1f5be8e6` prints these statements of the refusal outside the round records: `skills/verify/scripts/revert_check.py:31` and `:287`; `tests/skills/test_revert_check.py:253`; `changelog.md:3`, its `Added` bullet; and `frame/plan.md:90`, the last correction row. `git grep -n -F 'differs from it in case' f1f5be8e6` adds `frame/design.md:176`, the `add` row of `## Rule changes`. The snippets cover the module and its case. The fix pass rewrites the refusal in the `Added` bullet of `changelog.md:3`. The builder does not write the frame, so the fix pass names `frame/design.md:176` in its hand-back for the orchestrator's correction row. A search on these words is a sample, and a statement of the refusal in other words escapes it.

```python
# skills/verify/scripts/revert_check.py, `planned`, in place of lines 270-292.
# Precondition: git spells each path from the top with `/`. The fold is
# compared on every file system, so the refusal does not turn on which one
# the worktree sits on.
    # HEAD tracks a directory or a file at the path, or at a name that
    # differs from it in case alone, which a file system that folds case
    # reads as one name: what stands there is HEAD's, and the put-back would
    # remove it.
    head_all = [(name, name.casefold()) for name in _files(top, head, ["."])]
    shadowed = [
        rel
        for rel in only_at_commit
        if any(
            folded.startswith(rel.casefold() + "/")
            or (name != rel and folded == rel.casefold())
            for name, folded in head_all
        )
    ]
    if shadowed:
        raise Refused(
            "HEAD tracks a directory or a file at the name, or at a name that "
            "differs from it in case alone, where the commit holds the file "
            + "; ".join(shadowed)
            + ", so the run cannot write the commit's file there and put "
            "HEAD's back; nothing in the work tree needs to move"
        )
```

```python
# skills/verify/scripts/revert_check.py, the docstring's refusal list, in
# place of lines 30-32:
  a file the commit holds where HEAD tracks a directory or a file at its
    name, or at a name that differs from it in case alone, since a file
    system that folds case reads the two as one and the put-back would
    remove HEAD's
```

```python
# tests/skills/test_revert_check.py, Test_planned, in place of the decorator
# and the assertion on the reason of
# test_refuses_a_file_the_commit_held_where_head_tracks_its_name.
    @pytest.mark.parametrize(
        "head_path",
        ["old_only.py/keep.py", "Old_Only.py", "Old_Only.py/keep.py"],
        ids=["dir", "case", "dir-case"],
    )
    ...
        assert "HEAD tracks a directory or a file at the name" in str(
            refused.value
        )
```

```iadd
verdict: deferred #1948
answer: The finding is the third of the chain round-1#1, round-2#1, round-3#1, which `chain_check.py --worktree` printed at this record, so the fixes stop and a `should` takes an issue (`skills/code-review/orchestration.md` *A chain of findings that reaches its third finding stops the fixes*). #1948 holds it with the probe and asks what `agentic red` reads to judge a path HEAD holds.
```

### 2. Where git gives no answer at the put-back and again after it, `agentic red` exits 1, the exit `not red` holds, and prints no `agentic red:` line

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:636-656`, `skills/verify/scripts/revert_check.py:450`, `tests/skills/test_revert_check.py`
evidence: executed `python3 test_tmp_round3_g.py <clone>` and `python3 test_tmp_round3_g.py <clone at a1dee262b>` in the round's scratch directory (row 4 of `## Probes`); read `lib/gitcmd.py:194-208`, `skills/verify/scripts/revert_check.py:320-324`, `skills/verify/scripts/revert_check.py:475-486`, `skills/verify/scripts/revert_check.py:56-65`
regression: round-2#2
recurs: round-2#2
```

Why it matters: the unit is the one `except` arm of `main` that `43cb99326` made from the arms for an interrupt and for any other error. The arm now reads `kept` for both, and `kept` calls `_marker_path`, which asks git `rev-parse --absolute-git-dir`. Before the fix, the arm for an error asked git nothing. Where the error is `gitcmd.Unrun`, git did not start or did not finish within its 60 seconds, and the arm asks it again. A second `Unrun` raised there leaves `main`. `gitcmd.Failed` is a `SystemExit` whose code is its line (`lib/gitcmd.py:194-200`), so the process ends at exit 1 with that line on stderr. The module docstring (`:56-65`) gives exit 1 to `not red` and exit 2 to every ending that measured nothing. A builder that reads the exit code is told its case does not notice the change, and the marker stands with no line naming it. The frame's last correction row (`frame/plan.md:90`) and the `add` row of `frame/design.md:176` state that an error ends at exit 2 at `could not run` and says whether the paths are back. The fix made the `could not run` line say so by reading the marker through git. The defect comes from that read: it asks git about a failure that may be git's own.

Probe world G showed it in process. A fixture repository's base tracks `pkg/calc.py` with the defect, and HEAD fixes it. `gitcmd.git` was patched to raise `Unrun` from the restore from HEAD on. At `f1f5be8e6`, `main` raised `Unrun('`git` did not finish within 60 seconds')`. The same world, run through the module at `a1dee262b`, printed `agentic red: could not run: Unrun: `git` did not finish within 60 seconds. No verdict.` and returned 2. An uncaught `Unrun` run through the interpreter exited 1. The arm for an interrupt read `_marker_path` the same way before the fix, so the interrupt that follows a git failure ends the same way. The snippet covers both.

The fix reads the marker's path once, before anything is written, and the arm reads that path on disk with no git call. Where `red_run` failed before it read the path, nothing was written and the paths are HEAD's.

```python
# skills/verify/scripts/revert_check.py, `red_run`, in place of line 450.
    marker = plan.marker = _marker_path(plan.top)


# `main`, in place of lines 636-644. The marker's path was read before the
# run, so this arm asks git nothing: the error it handles may be git's own.
    except (KeyboardInterrupt, Exception, gitcmd.Failed) as exc:
        # `red_run` keeps its marker where the paths are not back.
        marker = getattr(plan, "marker", None)
        kept = marker is not None and os.path.exists(marker)
        where = (
            f"the paths are not back as HEAD holds them; the next start prints "
            f"the commands that put them back, then delete {marker}"
            if kept
            else "the paths hold what HEAD holds"
        )
```

```python
# tests/skills/test_revert_check.py, class Test_main.
    def test_refuses_a_git_that_stops_answering_at_the_restore_at_exit_2(
        self, world, capsys, monkeypatch
    ):
        """Round 3 finding 2 of #1926: git gives no answer from the restore
        from HEAD on. The run still ends at exit 2 at `could not run`, and
        the line says the paths are not back."""
        repo, base = world
        real = rc.gitcmd.git
        down = []

        def unanswered(top, *args, **kwargs):
            if "--source=HEAD" in args:
                down.append(True)
            if down:
                raise rc.gitcmd.Unrun(["git", *args], "`git` did not finish")
            return real(top, *args, **kwargs)

        monkeypatch.setattr(rc.gitcmd, "git", unanswered)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.setattr(rc.gitcmd, "git", real)
        assert code == 2, last
        assert last.startswith("agentic red: could not run"), last
        assert "the paths are not back as HEAD holds them" in last
        assert os.path.exists(marker(repo))
```

```iadd
verdict: deferred #1948
answer: The finding is the third of the chain round-1#2, round-2#2, round-3#2, which `chain_check.py --worktree` printed at this record, so the fixes stop and a `should` takes an issue (`skills/code-review/orchestration.md` *A chain of findings that reaches its third finding stops the fixes*). #1948 holds it with the probe and asks that no path of `main` exit 1 but `not red`.
```

## Confirmations

```iadd
confirms: round-2#2
```
What holds: after an interrupt or an error, the marker goes only where `git status` of the paths lists nothing and no file of `only_at_commit` stands on disk (`skills/verify/scripts/revert_check.py:188-205`, `:475-486`). Round 2's world C, written again as world F (row 3 of `## Probes`), ended at `main` returning 2. Its line said the paths are not back, the marker stood, and `pkg/gen.py` stood with the base's bytes. The next start was refused and named the marker. Each part of the class round 2 named is held by a case. With `if not left:` at `:479` replaced by `if False:`, `test_accepts_an_interrupt_before_the_write_and_removes_the_marker` failed (row 5). With `plan.only_at_commit` dropped from the arm's `_changed` call, `test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker` failed (row 6). The `could not run` line now names a kept marker, as `test_refuses_an_error_inside_the_restore_and_says_the_marker_stands` holds. `b52f04598` dropped the on-disk read from `_put_back`, and that holds. Each file of `only_at_commit` there is removed, or its failure goes into `problems` (`:408-415`), so `git status` reads the rest. Finding 2 above holds the part of `main`'s arm that the fix made and that does not hold. Executed.

What matched: whether the fix diff still does what #1926's *Asked* 3 asks. `agentic red` still writes the paths as the commit holds them, runs the cases and puts the paths back. The narrow runs of the two test modules the branch changed passed, `86 passed` (row 1 of `## Probes`). Executed.

What matched: the fix diff splits no module, and it removes, moves or narrows no case. It adds three cases and widens one by a parameter, so it touches no seam that *Probes and regression tests* has a round break. Read: `git diff a1dee262b..f1f5be8e6 -- tests`.

What matched: the case the fix pass left untouched on purpose still holds, a file HEAD tracks at a parent of a path the commit held. In world E the base tracks `pkg/a/b.py` and HEAD tracks the file `pkg/a`. That world ended at `agentic red: red` at exit 0, with `git status --porcelain --ignored` printing nothing after it and `pkg/a` a file again (row 3 of `## Probes`). Executed, on macOS alone.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: `unverified` here, since a round runs narrow | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |
| `agentic red` and its cases on Linux and Windows. Every run of this round was on one macOS machine, whose file system folds case. On a file system that does not fold case, finding 1's world D runs where macOS refuses it, and world E was not run there | `skills/verify/scripts/revert_check.py`, `tests/skills/test_revert_check.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| In the clone at `f1f5be8e6`, `bin/test tests/skills/test_revert_check.py tests/skills/test_range_read.py -q -p no:xdist` | exit 0, `86 passed` |
| `python3 test_tmp_round3.py <clone>` in the round's scratch directory, its first run | World D printed the line of row 3. The script then stopped on its own fixture's `IsADirectoryError` while building world E, and the fixture was corrected through the `Edit` tool for the run of row 3 |
| `python3 test_tmp_round3.py <clone>` in the round's scratch directory. Each fixture repository ran through the clone's `bin/agentic red` with `--tests "<python> check.py" pkg`, and F and G ran its `main` in process. D: the base tracks the file `pkg/Util`, and HEAD tracks `pkg/util/__init__.py`. E: the base tracks `pkg/a/b.py`, and HEAD tracks the file `pkg/a`. F: round 2's world C, where the base tracks `pkg/gen.py`, HEAD untracks and ignores it, and `os.remove` raises `KeyboardInterrupt` at `pkg/gen.py`. G: `gitcmd.git` raises `Unrun` from the restore from HEAD on. HA and HB: round 2's worlds A and B | D: exit 2, `agentic red: refused: a file the commit holds and HEAD does not stands on disk, untracked or ignored, and the run would write the commit's bytes over it and then remove it: pkg/Util. Move it out of the work tree first. Nothing was written.` E: exit 0, `agentic red: red (exit 1 with the paths as 1bd6858 holds them, exit 0 at HEAD d0947d6; 0 of 1 paths did not stand at 1bd6858, and 1 files of HEAD's were taken out; ...)`; `git status --porcelain --ignored` printed nothing, `pkg/a` was a file and no marker stood. F: `main` returned 2 and printed `agentic red: interrupted: no verdict. What the run started was ended, and the paths are not back as HEAD holds them; ...`; the marker stood, `pkg/gen.py` stood, and the next start was refused naming the marker. G: `main` raised `Unrun`. HA and HB: exit 2, `agentic red: refused: HEAD tracks a directory, or a file whose name differs in case alone, where the commit holds the file pkg/Mod.py` (HB: `pkg/util`) `, so the run cannot write the commit's file there and put HEAD's back; nothing in the work tree needs to move. Nothing was written.` |
| `python3 test_tmp_round3_g.py <clone>`, then `python3 test_tmp_round3_g.py <clone at a1dee262b>`, in the round's scratch directory: world G alone, then an uncaught `gitcmd.Unrun` raised through the interpreter | At `f1f5be8e6`: `main` raised `Unrun` with the code `` `git` did not finish within 60 seconds ``. At `a1dee262b`: `agentic red: could not run: Unrun: `git` did not finish within 60 seconds. No verdict.` and `main` returned 2. The uncaught `Unrun` exited 1 with its line on stderr |
| In the clone, `if not left:` at `skills/verify/scripts/revert_check.py:479` replaced by `if False:` through the `Edit` tool, then `bin/test tests/skills/test_revert_check.py -q -p no:xdist` | exit 1, `1 failed, 40 passed`: `Test_main::test_accepts_an_interrupt_before_the_write_and_removes_the_marker`. The line was restored through the `Edit` tool |
| In the clone, `_changed(plan.top, plan.paths, plan.only_at_commit)` at `:478` replaced by `_changed(plan.top, plan.paths)` through the `Edit` tool, then the same command | exit 1, `1 failed, 40 passed`: `Test_main::test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker`. The line was restored through the `Edit` tool |
| In the clone, `name.casefold() == rel.casefold()` at `:281` replaced by `name == rel` through the `Edit` tool, then the same command | exit 1, `1 failed, 40 passed`: `Test_planned::test_refuses_a_file_the_commit_held_where_head_tracks_its_name[case]`. The line was restored through the `Edit` tool, and `git status --porcelain` printed nothing |
| In the clone, `bin/agentic red --from a1dee262b --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, once for each of `test_refuses_a_file_the_commit_held_where_head_tracks_its_name`, `test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker` and `test_refuses_an_error_inside_the_restore_and_says_the_marker_stands` | exit 0 each, `agentic red: red (exit 1 with the paths as a1dee262 holds them, exit 0 at HEAD f1f5be8e; ...)`. The cases failed on the old reason `... Move it out of the work tree first`, on `... and the paths hold what HEAD holds.`, and on `agentic red: could not run: RuntimeError: the restore failed. No verdict.`. `git status --porcelain` printed nothing after them |
