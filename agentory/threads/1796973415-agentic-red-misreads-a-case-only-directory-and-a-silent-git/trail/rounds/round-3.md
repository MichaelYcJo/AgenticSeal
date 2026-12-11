# Review round 3: 1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git

```iadd
target: 3f1594c11, fixes f617e2683..3f1594c11
```

This round answers round 2's two closes and reviews the fix diff `f617e2683..3f1594c11`. Its code is `425f7c1c9` and `88ad6b511`, both in `skills/verify/scripts/revert_check.py` and `tests/skills/test_revert_check.py`. The other commits change the work item's records alone. Every verdict below was reached at the target, in a `git clone --no-local` of the repository checked out at `3f1594c11`, on this machine's APFS, which folds case and Unicode normalization. `agentory/parity.json` is not declared, so the round compares with no original.

Carried from earlier rounds, not re-established: the coordinates of round 2's probe worlds P1 to P5, and round 1's result that the base, `0a2788790`, ran world (a) to `not red` with an empty status. Re-established here: the phase suites, the red of each case the fix pass added, what the put-back does with HEAD's entry in worlds (a) and (d), and the search behind finding 1.

Stage 1 was answered before any record of the work item past `routing.md` and round 2's record was opened.

## Findings

### 1. The refusal of HEAD's entry in the way says the put-back would remove it, where the put-back writes it back or removes what a link points at

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:362-369`, `tests/skills/test_revert_check.py`
evidence: executed `bin/test tests/skills/test_tmp_round3_probe.py -q -p no:xdist -s` in the clone at the target (`## Probes`, row 3); executed `git grep -n -e "put-back remove" -e "leave removed" -e "would replace and" -e "needs to move" -- skills tests docs agents lib agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git ':!agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/trail'` at the target; read `skills/verify/scripts/revert_check.py:335-345`, `skills/verify/scripts/revert_check.py:473-504`
regression: round-2#1
recurs: round-2#1
```

Why it matters: the unit is `planned`'s refusal of HEAD's entry in the way, at `revert_check.py:362-369`. The person or agent that ran `agentic red` reads this line to learn why the run was refused (H2). The fix pass rewrote its reason to say that HEAD's entry is one "which the write would replace and the put-back remove". That is false in two of the worlds the new cases hold. The put-back at the target is the same code as at `5b0e6fa18` and at the base (`revert_check.py#_put_back`, compared by `diff`). The probe ran each world through the module of `5b0e6fa18`, where the go-on rule still let the run reach the put-back:

- World (a): HEAD tracks the file `pkg/util`, and the commit tracked `pkg/util/__init__.py`; the run names `pkg`. The run ended at `not red`, the status was empty, and `pkg/util` held HEAD's bytes `U = 1`. The put-back wrote HEAD's entry back. It did not remove it.
- World (d): HEAD tracks `pkg/util` as a link to `../real`. The run ended at `not red`, the link stood, and `real/__init__.py` was gone. The put-back left HEAD's entry standing and removed what the link points at.

At the target both worlds are refused with the same reason, naming `pkg/util/__init__.py (at pkg/util)` as what the put-back would remove. The comment above the refusal, at `revert_check.py:342-343`, says the opposite: whether the put-back would leave HEAD's entry standing "turns on links and spellings no list closes". So the line gives a reason for the refusal that the code does not hold to. A reader who knows that the restore writes HEAD's entries under the named paths back, as world (a)'s reader does, is told otherwise.

The fix beside the frame: the second correction row of `frame/plan.md` *Judgments of the run* refuses every entry of HEAD's in the way "with H2's reason for HEAD's entries". H2 (`frame/design.md` *Data & interfaces*) asks the line to say that what stands there is HEAD's and that nothing needs to move, and it leaves the full text to the build. The fix kept both and replaced "which the run would leave removed" with "which the write would replace and the put-back remove". The defect comes from that new clause, which states one outcome of the put-back for every refused world.

No case pins the clause. Contract rule 14 asks that a change to a line a person reads be pinned in the same commit, and the cases of the fix pass assert `is HEAD's own` and `(at pkg/util)` alone.

The search above printed the clause at `revert_check.py:366` alone among the code. Its other hits state other facts and stay: `tests/skills/test_revert_check.py:460` is the docstring of the refusal of anything else, where the put-back does remove the ignored file; `:314` and the records' lines state that nothing needs to move. The search is a sample, since a statement of the fact in other words escapes it. The snippet covers the message and one pin.

```python
    if shadowed:
        raise Refused(
            "what stands on disk where the commit's file would be written is "
            "HEAD's own, a file HEAD tracks or a directory holding one, and the "
            "run writes over no entry of HEAD's: "
            + "; ".join(shadowed)
            + ". Nothing in the work tree needs to move"
        )


# tests/skills/test_revert_check.py, in
# Test_planned::test_refuses_heads_file_in_the_way_under_a_named_path, after
# the assertion on "is HEAD's own":
        assert "the run writes over no entry of HEAD's" in last, last
```

```iadd
verdict: deferred #1952
answer: This is the third finding of the chain round-1#1, round-2#1, round-3#1, so the fixes stopped with no weighing (`skills/code-review/orchestration.md` *A chain of findings that reaches its third finding stops the fixes*; the stop row of `frame/plan.md` *Judgments of the run*, `228dfe2ae`). #1952, labelled `from-review` and `chain: capped`, owns the refusal's reason and its pin, and its body cites this record for the paste-ready message and case.
```

### 2. No case holds the refusal of a name the file system gives no answer for, on the walk the fix pass made the one gate before any removal

```iadd
severity: should
kind: promise not shown
location: `skills/verify/scripts/revert_check.py:349-357`, `skills/verify/scripts/revert_check.py:239-253`, `tests/skills/test_revert_check.py`
evidence: executed `bin/agentic mutate skills/verify/scripts/revert_check.py --replace "        except FileNotFoundError:" "        except OSError:" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist"` in the clone at the target, which printed `SURVIVED` (`## Probes`, row 6); executed `grep -n "no answer for\|OSError\|PermissionError" tests/skills/test_revert_check.py`, which printed nothing; executed `bin/test tests/skills/test_tmp_round3_snippet.py -q -p no:xdist` and the same mutation against that file (`## Probes`, row 7); read `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md:26`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md:48`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/design.md:32`
reopens: round-2#1
recurs: round-2#1
```

Why it matters: round 2's finding 1 carries `recurs: round-1#1`, so its close owes a case on each path into and out of the unit it names (`skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class*). Its `answer:` rests the class on one walk: the three units of the put-back "reach a path only through components `os.lstat` read as real directories, or that stood absent at the start". `_in_the_way` (`revert_check.py:239-253`) is that walk. It has one more way out: an `OSError` other than `FileNotFoundError`, which `planned` turns into a refusal at `revert_check.py:349-357`. That refusal is what keeps a name the walk could not read from reaching the write and the removal.

No case holds it. The round changed `_in_the_way`'s `except FileNotFoundError:` to `except OSError:`, so that every error reads as an absent entry and the run goes on. The whole of `tests/skills/test_revert_check.py` passed against that change, 59 cases. The close names no case for this path, and the fix pass kept the arm as it stood.

The promise is *Scope* item 1 of `frame/design.md`, which leaves a name the file system gives no answer for to the `chosen` row of `frame/plan.md:26`: "refused at exit 2 naming the file and the error". *Operational impact* names it as a behaviour a person sees. A later edit that widens the walk's `except`, or that changes how the walk reads a name, can drop the refusal, and the run then writes and removes through a name it could not read.

The case below joins *Test_planned*. It passed at the target, and it failed against the mutation above with `DID NOT RAISE Refused`. Its world is the fixture's: the base holds `old_only.py`, and HEAD does not. The precondition at the operating-system boundary is that `planned` asks `os.lstat` of the commit's name alone through the module's `os`; the patch raises only for that name.

```python
    def test_refuses_a_name_the_file_system_gives_no_answer_for(
        self, world, monkeypatch
    ):
        """#1948 *Scope* item 1 and the row of `frame/plan.md` *Alternatives
        considered* on a name the file system gives no answer for: an error
        other than an absent entry, met on the walk to a file the commit holds
        and HEAD does not, refuses naming the file and the error, and nothing
        is written."""
        repo, base = world
        real = os.lstat

        def lstat(path, *args, **kwargs):
            if os.path.basename(path) == "old_only.py":
                raise PermissionError(13, "Permission denied", path)
            return real(path, *args, **kwargs)

        monkeypatch.setattr(rc.os, "lstat", lstat)
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        assert "the file system gives no answer for old_only.py" in str(
            refused.value
        )
        assert "PermissionError" in str(refused.value)
        assert clean(repo)
```

```iadd
verdict: deferred #1952
answer: This is the third finding of the chain round-1#1, round-2#1, round-3#2, so the fixes stopped with no weighing, by the same stop row (`228dfe2ae`). #1952 owns the case for the refusal of a name the file system gives no answer for, with the mutation of `_in_the_way`'s `except FileNotFoundError:` as its red.
```

## Confirmations

```iadd
confirms: round-2#2
```
What holds: `_under` is gone, and no reading of a named path's spelling remains in `planned` (`revert_check.py:346-361`, read). World P4 is held by `test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path` (`tests/skills/test_revert_check.py:410-440`). It ran in the clone on APFS and did not skip. `git cat-file -e HEAD:PKG/util` in its world shows that HEAD holds the name in the spelling the case needs. `bin/agentic red --from 5b0e6fa18` printed `agentic red: red` for it, and its failing line is `assert code == 2` on the old `agentic red: not red` (`## Probes`, row 2). Executed.

What matched: the fix diff keeps #1948's two edges answered. `test_refuses_a_file_the_commit_held_where_heads_directory_answers_to_it`, the cases of S7 and S11, and the whole of the phase suites printed `70 passed` in the clone on APFS, with no skip (`## Probes`, row 1). Executed.

What matched: the fix diff narrows one behaviour a case held, the go-on of HEAD's entry above the name under a named path. The round broke that seam by running the cases against `5b0e6fa18`'s module, which still goes on. Four cases failed, each on `assert code == 2` against `agentic red: not red`: `test_refuses_heads_file_in_the_way_under_a_named_path`, both parameters of `test_refuses_heads_link_in_the_way_and_keeps_what_it_points_at`, and `test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path` (`## Probes`, row 2). A break of `_in_the_way` that follows links failed both link cases on the guard they name (`## Probes`, row 5). Executed.

What matched: each new case holds a world no other case of its group holds. Scenario (d) is a link HEAD tracks on the path, and (e) is HEAD's entry spelled unlike the named path. `bin/agentic layout --pairs tests/skills/test_revert_check.py` printed `1 files read, 0 pairs`. Executed.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `os.lstat` identifies an NTFS file and directory by device and inode (`frame/questions.md` Q1), and how the walk reads a junction there. `test_refuses_heads_link_in_the_way_and_keeps_what_it_points_at` skips on Windows. No Windows machine ran here | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Windows legs of CI; Q1 stays a person's |
| The non-folding branches on Linux, where `test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path` skips. This round ran on APFS alone | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Linux legs of CI |
| The broad gate. The round ran the phase's suites alone, and the suite stands `unverified` | the whole suite | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist -rs`, in the clone at the target on APFS | `70 passed`, no skip |
| `bin/agentic red --from 5b0e6fa18 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, for each of the three cases the fix pass added or rewrote, and once with `-k test_refuses_heads_`, which also selects `test_refuses_heads_file_in_the_way_outside_every_named_path` | Each printed `agentic red: red (exit 1 with the paths as 5b0e6fa1 holds them, exit 0 at HEAD 3f1594c1; ...)`. In the run with `-k test_refuses_heads_`, the three cases failed, four with the link case's two parameters, each on `assert code == 2` against `agentic red: not red`, and the case of scenario (b) passed |
| `bin/test tests/skills/test_tmp_round3_probe.py -q -p no:xdist -s`: worlds (a) and (d) named `pkg`, each through the target's `main` and through the `main` of `5b0e6fa18`, written beside the clone with `git show` | (a), `5b0e6fa18`: `not red` at exit 1, empty status, `pkg/util` a file holding `U = 1`. (a), target: refused at exit 2 with `which the write would replace and the put-back remove: pkg/util/__init__.py (at pkg/util)`, empty status. (d), `5b0e6fa18`: `not red` at exit 1, the link standing, `real/__init__.py` gone, status ` D real/__init__.py`. (d), target: the same refusal, the link standing, `real/__init__.py` kept, empty status |
| `bin/agentic mutate skills/verify/scripts/revert_check.py --replace "(shadowed if identity in heads else standing)" "(shadowed if True else standing)" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -x -k Test_planned"` | red: 1 failed |
| `bin/agentic mutate skills/verify/scripts/revert_check.py --replace "found = os.lstat(gitcmd.under_root(top, entry))" "found = os.stat(gitcmd.under_root(top, entry))" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k 'Test_planned and link'"` | red: both link cases failed, `[tracked]` on the missing `(at pkg/util)`, `[ignored]` on `Move it out of the work tree first` in place of `is HEAD's own` |
| `bin/agentic mutate skills/verify/scripts/revert_check.py --replace "        except FileNotFoundError:" "        except OSError:" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist"` | `SURVIVED`, 59 passed |
| `bin/test tests/skills/test_tmp_round3_snippet.py -q -p no:xdist`, finding 2's case in a file of its own, then the mutation of row 6 run against that file | `1 passed` at the target; red against the mutation, `DID NOT RAISE Refused` |
