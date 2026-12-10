# Review round 1: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

```iadd
target: 4750bff9a against release/next
```

The range is `git diff fd438f5d3...4750bff9a`, `fd438f5d3` being what `git merge-base origin/release/next HEAD` printed. No earlier round record of this work item exists, so this round carried no fact from one and re-established each fact it states. The probes ran in a `git clone --no-local` of the worktree under the round's scratch directory, checked out at `4750bff9a`, with its own `.venv` that `bin/test` built there.

## Findings

### 1. `agentic red` destroys an ignored file under a named path that the commit tracked and HEAD does not, and still reports `red` at exit 0

```iadd
severity: must
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:222-255`, `skills/verify/scripts/revert_check.py:22-32`, `tests/skills/test_revert_check.py:220-247`
evidence: executed `python3 test_tmp_ignored.py` in the round's scratch directory (row 3 of `## Probes`); executed `git grep -n -F 'untracked file under a named directory'` and `git grep -n -F 'a path with an uncommitted change'` at `4750bff9a`; read `skills/verify/scripts/revert_check.py:173-181`, `skills/verify/scripts/revert_check.py:325-353`
```

Why it matters: the command writes a person's worktree, and the one guard that keeps a file no commit holds is `_changed` (`skills/verify/scripts/revert_check.py:173-181`). That guard reads `git status --porcelain --untracked-files=all`, which lists no ignored file. `_write_commit` (`:325-335`) then runs `git restore --source=<commit> --worktree`, which writes the commit's bytes over a file at a path the commit tracks, and `_put_back` (`:346-353`) removes each file of `only_at_commit` with `os.remove`. A file the change untracked and added to `.gitignore` while the person kept a local copy, such as a local configuration file or a build output, is overwritten and then deleted, and no commit holds its bytes.

The probe built that case. The base commit tracks `pkg/local.cfg`. The head commit fixes `pkg/calc.py`, runs `git rm --cached pkg/local.cfg` and ignores the file, and the worktree keeps a local `pkg/local.cfg` holding `MY OWN SETTINGS`. `git status --porcelain` printed nothing before the run. `bin/agentic red --from <base> --tests "<python> check.py" pkg` printed `agentic red: red (exit 1 with the paths as cb55b9e holds them, exit 0 at HEAD c17a28a; 0 of 1 paths did not stand at cb55b9e, and 0 files of HEAD's were taken out; 0.3s)` at exit 0, and `pkg/local.cfg` no longer existed.

Claimed, at `skills/verify/scripts/revert_check.py:27-29`: the command refuses "an untracked file under a named directory ... since the restore writes HEAD's bytes over it". Claimed, in the `chosen` row of `frame/plan.md` *Alternatives considered* on `agentic red`: "HEAD holds every byte the run replaced, since it refused uncommitted paths". Found: an ignored file passes the guard, and the run removes it.

The class, built from what produces the defect: the restore writes a path whose bytes no commit holds only where the worktree's file there is not HEAD's tracked, clean file. Each file the commit and HEAD both hold is tracked at HEAD, and `_changed` already refuses one that differs from HEAD. So the class is exactly the files of `only_at_commit` that stand on disk when the run starts, untracked or ignored. A refusal of `git status --ignored` entries in place of this would refuse every `__pycache__` under a named directory.

The statements of the refusal list the fix reaches, as the two `git grep` commands printed them: the module docstring at `skills/verify/scripts/revert_check.py:22-32`, and the refusal list of the `Added` bullet of `changelog.md:3`. The same command printed `frame/design.md:176`, the `add` row of `## Rule changes`, whose refusal cell the settle writes into `docs/running/what-a-script-gates.md`; the builder does not write the frame, so the fix pass names that cell in its hand-back for the orchestrator's correction row. A search on these words is a sample, and a statement of the refusals in other words escapes it.

```python
# skills/verify/scripts/revert_check.py, `planned`, in place of lines 236-255.
# Precondition: `only_at_commit` holds paths from the top as git spells them;
# `gitcmd.under_root` joins them on the platform's separator, and `lexists`
# counts a symbolic link that stands there.
    at_commit = _files(top, full, named)
    at_head_files = _files(top, head, named)
    absent = [rel for rel in named if not _files(top, full, [rel])]
    if len(absent) == len(named):
        raise Refused(
            f"nothing it was given stood at {_short(top, full)}, so every case "
            f"would fail at its import whatever the change did; a unit the "
            f"change adds is shown red by `agentic mutate`"
        )
    only_at_commit = sorted(set(at_commit) - set(at_head_files))
    # The restore writes each of these and the put-back removes it. One that
    # stands on disk now is untracked or ignored (`git status` above lists no
    # ignored file), and no commit holds its bytes.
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
    return Plan(
        top=top,
        paths=named,
        commit=full,
        head=head,
        absent=absent,
        at_head=[rel for rel in named if _files(top, head, [rel])],
        only_at_commit=only_at_commit,
        taken_out=len(set(at_head_files) - set(at_commit)),
        files=sorted(set(at_commit) | set(at_head_files)),
    )
```

```python
# skills/verify/scripts/revert_check.py, the docstring's refusal list, after
# the item on an uncommitted change:
  a file the commit holds and HEAD does not that stands on disk, untracked
    or ignored, since the run writes the commit's bytes over it and then
    removes it
```

```python
# tests/skills/test_revert_check.py, class Test_planned.
    def test_refuses_an_ignored_file_the_commit_held(self, world):
        repo, base = world
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "old_only.py\n", encoding="utf-8"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore old_only.py")
        (repo / "old_only.py").write_text("MINE = 1\n", encoding="utf-8")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        assert "old_only.py" in str(refused.value)
        assert (repo / "old_only.py").read_text(encoding="utf-8") == "MINE = 1\n"
```

```iadd
verdict: fixed 609148b05
answer: `planned` now refuses at exit 2, before anything is written, each file of `only_at_commit` that stands on disk (`os.path.lexists`) when the run starts, untracked or ignored, the class the finding builds from what produces the defect; an untracked copy was already refused by `_changed`, so the new guard reaches the ignored one, and no `git status --ignored` reading was added, which would refuse a `__pycache__` under a named directory. The fix adds a guard and replaces no mechanism, so no list of what replaced lines handled is owed. `tests/skills/test_revert_check.py::Test_planned::test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk` holds it, shown red against `4750bff9a` by `bin/agentic red --from 4750bff9a --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as 4750bff9a holds them, exit 0 at HEAD 609148b05; ...)`, failing on `DID NOT RAISE Refused`; the mutant `if standing:` to `if False:` was red in an `agentic mutate` batch of 7 mutants, 7 red, 0 SURVIVED. The module docstring's refusal list and the refusal list of `changelog.md`'s `Added` bullet name the new refusal. The evidence line's two `git grep` commands, run again at `6361420ed`, print `frame/design.md:176`, which the orchestrator's `91831da34` rewrote and the builder does not write, `trail/rounds/round-1.md:17` and `:24`, the round's own record, `skills/verify/scripts/revert_check.py:28`, the item before the new one in the docstring's list, and `changelog.md:3`, which holds the new refusal; each stands as it reads.
location: `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md`
```

### 2. After a run that ends with no verdict, what `agentic red` prints and keeps about the paths can differ from the tree

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:363-370`, `skills/verify/scripts/revert_check.py:397-405`, `skills/verify/scripts/revert_check.py:554-560`, `tests/skills/test_revert_check.py:506-526`
evidence: read `skills/verify/scripts/revert_check.py:222-229`, `skills/verify/scripts/revert_check.py:265-285`, `skills/verify/scripts/revert_check.py:337-370`, `skills/verify/scripts/revert_check.py:391-405`, `skills/verify/scripts/revert_check.py:546-560`, `tests/skills/test_revert_check.py:506-526`
```

Why it matters: a builder acts on what the command says the paths hold, and in two endings it says something the tree does not hold.

At `not restored`, the cases left an untracked file under a named path. `_put_back` names the file in its reason (`:363-368`), but the commands it prints are `_commands(plan.top, plan.at_head, plan.only_at_commit)` (`:369`), which restore tracked paths and clean the files of `only_at_commit` alone. `git restore` touches no untracked file, so the file stays, and the marker's `remove` list, written before the run, does not name it either. `main` then says "The commands above put the paths back from HEAD; then delete" the marker (`:550-551`). A builder who runs them and deletes the marker meets, at the next start, the refusal of `:224-229`: "an uncommitted change touches what it was given ... Commit it first", for a file the run of the old code wrote. `tests/skills/test_revert_check.py:506-526` builds this case, `pkg/left.txt`, and asserts that a restore command is printed without running it. `planned` refused every untracked file under the named paths before the run (`--untracked-files=all`, `:222-229`), so each untracked file standing after the restore was written during the run, and removing it loses nothing a commit or the person held.

At an interrupt inside the restore, `_put_back` runs in the `finally` of `_runs`. A `SIGTERM`, a `SIGHUP` or a second Ctrl-C raised while it runs leaves `_put_back` before its check at `:363`, and `red_run`'s `except BaseException` arm (`:402-404`) removes the marker whatever the paths hold. `main` then prints "the paths hold what HEAD holds" (`:556-559`). The module docstring says the marker "is removed once the paths are back" (`:73-74`), and the marker is what tells the next start that the paths are out of place.

```python
# skills/verify/scripts/revert_check.py

class NotRestored(Exception):
    """A path still differs from HEAD after the restore. `commands` put it
    back, and `remove` is what the marker names for the next start."""

    def __init__(self, why, commands, remove=()):
        super().__init__(why)
        self.commands = list(commands)
        self.remove = list(remove)


# `_put_back`, in place of lines 363-370:
    left = _changed(plan.top, plan.paths)
    if left or problems:
        # `planned` refused an untracked file under the paths, so each one
        # standing now was written during the run.
        written = [entry[3:] for entry in left if entry.startswith("?? ")]
        remove = plan.only_at_commit + written
        raise NotRestored(
            "a path still differs from HEAD after the restore ("
            + "; ".join(left + problems)
            + ")",
            _commands(plan.top, plan.at_head, remove),
            remove,
        )


# `red_run`, in place of lines 397-405:
    try:
        result = _runs(plan, command, cwd, timeout)
    except NotRestored as exc:
        # The marker stays, and names what the next start prints.
        meta["remove"] = exc.remove
        with open(marker, "w", encoding="utf-8") as stream:
            json.dump(meta, stream)
        raise
    except BaseException:
        # Removed only once the paths are back: an interrupt inside the
        # restore can leave them as the commit holds them.
        if not _changed(plan.top, plan.paths):
            os.remove(marker)
        raise
    os.remove(marker)
    return result


# `main`, the KeyboardInterrupt arm, in place of lines 554-560:
    except KeyboardInterrupt as exc:
        by = f" ({exc.name})" if isinstance(exc, mutation_check.Signalled) else ""
        kept = plan is not None and os.path.exists(_marker_path(plan.top))
        where = (
            f"the paths are not back, and the next start prints the commands "
            f"that put them back; then delete {_marker_path(plan.top)}"
            if kept
            else "the paths hold what HEAD holds"
        )
        _say(f"{LEAD}{INTERRUPTED}: no verdict{by}. What the run started was ended, and {where}.")
        return 2
```

The case at `tests/skills/test_revert_check.py:506-526` owes the run of each printed command and a next start that is not refused for `pkg/left.txt`; a new case owes an interrupt inside `_put_back`, such as a `_git` patched to raise `KeyboardInterrupt` at the restore from HEAD, after which the marker still stands.

```iadd
verdict: fixed 6361420ed
answer: Both endings fixed in `609148b05`, with the interrupt case widened in `6361420ed`. At `not restored`, `_put_back` adds to the files to remove each `??` entry `git status` lists after the restore, since `planned` refused every untracked file under the paths before the run; `NotRestored` carries that list as `remove`, the printed `git clean -f -x` command names it, and `red_run` rewrites the marker's `remove` with it. At an interrupt, `red_run`'s `except BaseException` arm removes the marker only where `_changed` lists nothing, and otherwise rewrites its `remove` the same way and keeps it; `main`'s interrupted line says the paths are not back and names the marker where it still stands, and says the paths hold what HEAD holds where it does not. No new name was added beyond the `remove` attribute of the existing `NotRestored`. `Test_main::test_refuses_a_restore_that_did_not_land_and_keeps_the_marker` now reads `pkg/left.txt` in the marker, runs each printed command, deletes the marker and gets exit 0 from the next start; `Test_main::test_refuses_an_interrupt_inside_the_restore_and_keeps_the_marker` patches `_git` to raise `KeyboardInterrupt` at the restore from HEAD, and reads the line, the marker, `calc.py` at the base and a refused next start whose commands clean `pkg/left.txt`. Each was shown red against `4750bff9a` by `bin/agentic red --from 4750bff9a --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, each last line `agentic red: red`, failing on `assert 'pkg/left.txt' in []` and on the interrupted line's old wording. The `agentic mutate` batch over `revert_check.py`, 7 mutants, 7 red, 0 SURVIVED, broke the written list in `_put_back` and in the interrupt arm, the marker rewrite, the marker's removal condition and `kept`. The module docstring's paragraph on the marker and `changelog.md`'s `Added` bullet say the marker stays at both endings and names the files the cases left.
location: `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md`
```

### 3. No case holds that `agentic range` names, in its summary, a record that is absent on disk under a local root

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_range_read.py:730-770`, `skills/implement/scripts/range_read.py:488-491`
evidence: executed the break of row 1 of `## Probes`, `bin/test tests/skills/test_range_read.py -q -p no:xdist` with `absent.append(shown)` at `skills/implement/scripts/range_read.py:490` replaced; executed `git show fd438f5d38915cd0ada801f5dc6c0f8d07e12c55:tests/skills/test_range_read.py | grep -n 'NOT_PRINTED.format(path=gaps'`
```

Why it matters: the diff removed `Test_main.test_accepts_a_local_root_reading_the_records_on_disk`, which asserted at its line 729 that the summary names a record absent on disk, `not printed: <path>, absent`. The case that took its place, `Test_main.test_accepts_a_local_root_reading_two_records_on_disk`, asserts the `ABSENT_ON_DISK` line of the file and not the summary's line. With the one line that feeds the summary for a local root broken, the module's 45 cases passed. The summary is what the builder of a fix pass reads first, and design `## Removes` says of the remaining case that it "holds that read for the one form". The tracked root's arm of the same naming stays held by `Test_main.test_accepts_an_absent_record_named_as_absent`.

```python
# tests/skills/test_range_read.py, Test_main.test_accepts_a_local_root_reading_two_records_on_disk,
# after the assertion on `ABSENT_ON_DISK` at line 766:
        assert RANGE.NOT_PRINTED.format(path=shown("changelog.md"), why="absent") in said
```

```iadd
verdict: fixed 609148b05
answer: `Test_main::test_accepts_a_local_root_reading_two_records_on_disk` now asserts `RANGE.NOT_PRINTED.format(path=shown("changelog.md"), why="absent") in said`, the summary's line, beside the file's `ABSENT_ON_DISK` line. Shown red by the break of the round's probe: `bin/agentic mutate skills/implement/scripts/range_read.py` with `absent.append(shown)` taken out of the local root's arm, `--tests "bin/test tests/skills/test_range_read.py -q -x -p no:xdist -k test_accepts_a_local_root_reading_two_records_on_disk"`, last line `red: the cases failed against the mutation (exit 1)`, failing on the new assertion. No code changed, so no mutant of a fix is owed.
```

## Confirmations

What matched: whether the change does what #1926 asks, at its *Asked* 2 and 3. `skills/verify/scripts/revert_check.py` is a command that reverts the changed paths and runs the new cases (*Asked* 3). The phase's closing read, the wide set at the last phase and the case-first order are cut or narrowed in `skills/implement/SKILL.md:272-299`, `skills/implement/SKILL.md:424-450`, `skills/verify/SKILL.md:211-246` and `agents/crafter.md:62-69` (*Asked* 2). *Asked* 1's post and the re-measurement are open rows of `gaps.md` `## Not verified` naming the orchestrator and #1940's run, which the issue's *Done when* and the correction row of 2026-12-11 give them to. Read, and the diff's cases executed in the narrow runs of row 5 of `## Probes`.

What matched: whether what worked before still works. A fix pass's `agentic range` prints the form it printed with `--fix-pass` before the change (`skills/implement/scripts/range_read.py:156-162`, `:471-509`), and no shipped text, hook or eval passes `--fix-pass` any more (`git grep -n -e '--fix-pass'` outside `agentory/threads` prints only the cases that assert its absence). Each citation the change re-pointed resolves: `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed at `4750bff9a`, and failed when the citation in `skills/code-review/orchestration.md:166` was put back to the removed paragraph (row 2 of `## Probes`). Executed.

## Nits

| What differs | Location |
|---|---|
| The `add` row's cell of what the command does with what it cannot read lists the endings with no verdict as `no baseline`, a run past its timeout, `could not run`, `interrupted` and `not restored`; the code also ends at `could not start`, where the tests command cannot start (`skills/verify/scripts/revert_check.py:423-428` returns `mutation_check.COULD_NOT_START` as the last line's word) | `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/design.md:176` |
| The `Added` bullet lists the endings with no verdict as a failure at HEAD, a run past its timeout and an interrupt, and leaves out `not restored`, `could not start` and `could not run` | `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md:3` |
| *Operational impact* answers `CONTRIBUTING.md` *What a change to a gate must carry* for the failure direction by pointing to design H1, and does not state what `agentic red` reads, while that guide has both stand in *Operational impact*, the section `agentic pr-body` copies into the body | `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: `unverified` here, since a round runs narrow | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |
| `agentic red` and its cases on Linux and Windows: every run of this round was on one macOS machine | `skills/verify/scripts/revert_check.py`, `tests/skills/test_revert_check.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| In the clone, `absent.append(shown)` at `skills/implement/scripts/range_read.py:490` replaced with `pass` through the `Edit` tool, then `bin/test tests/skills/test_range_read.py -q -p no:xdist` | exit 0, `45 passed`: no case failed on the break (finding 3). The line was restored through the `Edit` tool, and `git status --porcelain` printed nothing |
| In the clone, the citation at `skills/code-review/orchestration.md:166` put back to `skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words*, then `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist` | exit 1, `test_every_cited_section_stands_in_its_file` failed naming `skills/code-review/orchestration.md:166`; the file was restored from HEAD |
| `python3 test_tmp_ignored.py` in the round's scratch directory: a fixture repository whose base tracks `pkg/local.cfg` and whose head untracks and ignores it, with a local copy on disk, then `bin/agentic red --from <base> --tests "<python> check.py" pkg` through the clone's wrapper | exit 0, `agentic red: red (exit 1 with the paths as cb55b9e holds them, exit 0 at HEAD c17a28a; 0 of 1 paths did not stand at cb55b9e, and 0 files of HEAD's were taken out; 0.3s)`, and `pkg/local.cfg` did not exist after it (finding 1) |
| `bin/agentic red --from 2e51ead14 --tests "bin/test tests/text/test_broad_gate_rule.py::test_the_crafter_opens_the_sections_of_the_verify_skill_it_names -q -p no:xdist" agents/crafter.md` in the clone, phase 3's `seen red` claim run again | exit 0, `agentic red: red (exit 1 with the paths as 2e51ead1 holds them, exit 0 at HEAD 4750bff9; ...)`, failing on `the crafter's definition lost 'and no other part of it'`, as `trail/phases/phase-3.md` records; `git status --porcelain` printed nothing after it |
| `bin/test` over `tests/skills/test_revert_check.py`, `tests/skills/test_range_read.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_broad_gate_rule.py`, `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`, `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py`; then over `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_chain_hooks_hardening.py`; then `bin/test tests/skills/test_agentic.py -q`; then `bin/agentic rules --check` | exit 0 each: `167 passed`, `180 passed`, `392 passed`, and `all 210 check lines in 74 rule files hold` |
