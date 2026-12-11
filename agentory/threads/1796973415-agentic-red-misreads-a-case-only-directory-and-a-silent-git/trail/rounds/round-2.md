# Review round 2: 1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git

```iadd
target: f617e2683, fixes 32ae56025..f617e2683
```

This round answers round 1's three closes and reads the whole range `32ae56025..f617e2683` as a finding round. The code of the range is `3a9e5195b` and `be124eaef`, both in `skills/verify/scripts/revert_check.py` and `tests/skills/test_revert_check.py`. The other commits change the work item's records alone. Every verdict below was reached at the target, in a `git clone --no-local` of the repository checked out at `f617e2683`, on this machine's APFS, which folds case and Unicode normalization. `agentory/parity.json` is not declared, so the round compares with no original.

Carried from round 1, not re-established: the coordinates of its probe worlds, and the seam it broke, the `case` parameter of `test_refuses_a_file_the_commit_held_where_head_tracks_its_name`, which the fix diff leaves as it stood. Re-established here: the phase suites, the red of each case the fix pass added, and both searches of round 1's evidence lines.

Stage 1 was answered before any record of the work item past `routing.md` and round 1's record was opened.

## Findings

### 1. Where HEAD tracks a link to a directory on the path of a file the commit held, the run removes the file the link points at, outside the named paths, and prints a verdict

```iadd
severity: must
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:492-505`, `skills/verify/scripts/revert_check.py:218-222`, `skills/verify/scripts/revert_check.py:370`, `skills/verify/scripts/revert_check.py:347-349`, `skills/verify/scripts/revert_check.py:37-39`, `tests/skills/test_revert_check.py`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md:60`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/design.md:72`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/changelog.md:5`
evidence: executed `bin/test tests/skills/test_tmp_round2_probe.py -q -p no:xdist -s -k p3` in the clone at the target, with the module of `32ae56025` and of `0a2788790` loaded beside the target's (`## Probes`, rows 3 and 4); executed `git grep -n -e 'cannot reach' -e 'under a named path' -e 'above the name' -- skills tests agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git ':!agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/trail'` at the target; read `skills/verify/scripts/revert_check.py:240-254`, `skills/verify/scripts/revert_check.py:483-523`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the world is a commit that tracked `pkg/util/__init__.py` and a HEAD that tracks `pkg/util` as a symbolic link to `../real`. The directory `real` holds `real/__init__.py`, and the run names `pkg`. `_in_the_way` stops at `pkg/util`, since `os.lstat` reads the link and not its target. The link is HEAD's entry and stands under the named `pkg`, so the condition at `revert_check.py:370` lets the run go on. The write replaces the link with a directory, and the restore from HEAD writes the link back. Then `_put_back` removes `pkg/util/__init__.py` by its name (`revert_check.py:495-496`). That path now runs through the restored link, so `os.path.lexists` is true and `os.remove` deletes `real/__init__.py`. The probe at the target gave this:

- Where HEAD tracks `real/__init__.py`, `agentic red: not red` at exit 1, and `git status --porcelain --ignored` printed ` D real/__init__.py`. The status the run reads is of the named paths alone (`revert_check.py:509-511`), so the run says the paths are back.
- Where `real/` is ignored and `real/__init__.py` holds a person's bytes, the same verdict, and the file is gone. Nothing records it, and no commit holds its bytes.

Round 1's target, `32ae56025`, refused both worlds at exit 2, and so did the base, `0a2788790` (`## Probes`, row 4). So the fix pass's commits made this loss. It is the loss the `Move it out of the work tree first` refusal exists to prevent.

The correction row of `frame/plan.md:60` lets the run go on "where the entry is HEAD's, above the name, under a named path, since the restore from HEAD writes it back and the removal of the commit's file cannot reach it". The fix built that rule as written, at `revert_check.py:370`, with the comment at `:347-349` and the docstring at `:37-39`. The defect comes from the row's last clause. The removal does not reach the link itself, but it reaches through the link to whatever the link points at. A link to a file is safe, since the removal's path then holds a non-directory and `os.path.lexists` is false (`## Probes`, row 2, world P1).

Round 1's close names no list of what the replaced read handled. The fix replaced `_identity` of the file's own name, a read that `os.lstat` made through every directory of the path and through any link among them, with a walk that stops at the first non-directory. That changes the data the unit decides on, so `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* owes the list. The read it replaced handled four kinds of input:

- nothing at the name;
- an entry at the name, HEAD's or anything else;
- an `OSError`, `NotADirectoryError` among it;
- a link to a directory on the path, which the read followed to the target's entry.

The fix keeps the first two. It drops `NotADirectoryError` on purpose, which was the defect round 1 named. It changes the last: the link is now the entry in the way, and the go-on rule lets the run pass it. No case holds a link on the path, and the close says so: "A link HEAD tracks on the path falls under the same rule and was not probed."

The class is every read or removal, after the write, of a file the commit holds by its name: the name can run through a link that the restore wrote back. The round listed the class by `git grep -n "only_at_commit\|lexists\|os.remove\|os.rmdir\|gone" -- skills/verify/scripts/revert_check.py`, which lists each unit that reads those names on disk:

- `_put_back`'s removal and its `os.rmdir` loop (`:492-505`). The loop also follows the link, so an empty directory under the link's target goes too.
- `_changed`'s reading of `gone` (`:218-222`), which `red_run` calls after an interrupt or an error (`:562`). Through the link it reports `!! pkg/util/__init__.py` for HEAD's `real/__init__.py`, and so keeps the marker for paths that are back.
- `_commands`' `git clean -f -x`, which git refuses beyond a link. That unit is outside the class.

The search behind the location is a sample, by contract rules 12 and 19. It printed the go-on rule at `revert_check.py:37-39`, `:347-349` and `:370`, in `changelog.md:5`, in the `to` of `frame/design.md:72` and in the correction row of `frame/plan.md:60`. It also printed `tests/skills/test_revert_check.py:364`, whose world holds a file and no link, so that line stays true. The snippet below covers the code, the comment, the docstring and one case. The changelog bullet and the `to` are the fix pass's to rewrite to the rule the snippet keeps. A correction row that states it is the orchestrator's.

The precondition at the operating-system boundary is that `os.lstat` reads a symbolic link as no directory. A Windows junction may read as a directory there, and the round did not measure it.

```python
def _stands(top, rel):
    """Whether REL itself stands on disk with every directory of its path a
    directory on disk, no link among them. A name reached through a link
    names what the link points at, outside the paths, so it does not stand."""
    try:
        found = _in_the_way(top, rel)
    except OSError:
        return False
    return found is not None and found[0] == rel


# _changed: in place of `os.path.lexists(gitcmd.under_root(top, rel))`
        if f"?? {rel}" not in entries and _stands(top, rel)


# _put_back: the loop over `plan.only_at_commit`
    for rel in plan.only_at_commit:
        try:
            found = _in_the_way(plan.top, rel)
        except OSError as exc:
            problems.append(f"{rel}: {exc}")
            continue
        if found is not None and found[0] != rel:
            # A non-directory stands on its path, a link the restore wrote
            # back among them: the restore replaced the directory the write
            # made, and a removal by name would reach through the link.
            continue
        if found is not None:
            try:
                os.remove(gitcmd.under_root(plan.top, rel))
            except OSError as exc:
                problems.append(f"{rel}: {exc}")
                continue
        # The directories the write made for it, deepest first, while empty;
        # each is a directory on disk, since the walk above found no
        # non-directory on the path.
        parts = rel.split("/")[:-1]
        while parts:
            try:
                os.rmdir(gitcmd.under_root(plan.top, "/".join(parts)))
            except OSError:
                break
            parts.pop()
```

The comment at `revert_check.py:347-349` and the docstring at `:37-39` keep the rule and change its reason. Each says that the restore writes HEAD's entry back, and that the removal goes only where every directory of the name's path is a directory on disk, so it reaches no entry above the name and nothing a link there points at.

The replaced `os.path.lexists` handled five kinds of input, and the snippet keeps four. A file at the name is removed. A link at the name is removed as itself, since the walk returns the name for any entry at the last part. Nothing at the name means no removal, and the empty directories go. A non-directory on the path means no removal. The fifth is an `OSError` on the name, which `lexists` read as nothing there. The snippet changes it to a problem that ends at `not restored`, since a name the file system gives no answer for after the write is not shown back. The case, in *Test_red_run*:

```python
    @pytest.mark.parametrize("real", ["tracked", "ignored"])
    def test_accepts_heads_link_to_a_directory_in_the_way_and_keeps_its_target(
        self, world, capsys, real
    ):
        """HEAD tracks `pkg/util` as a link to `../real`, and the commit
        tracked `pkg/util/__init__.py`. The restore writes the link back, so a
        removal of the commit's file by its name would reach `real/__init__.py`
        through it, HEAD's or an ignored one; the run measures and that file
        keeps its bytes."""
        repo, _ = world
        files = {"pkg/util/__init__.py": "I = 1\n"}
        if real == "tracked":
            files["real/__init__.py"] = "R = 1\n"
        first = two_commits(repo, files, {}, ["pkg/util/__init__.py"])
        try:
            os.symlink("../real", repo / "pkg" / "util")
        except OSError as exc:  # a platform that makes no symbolic link here
            pytest.skip(f"no symbolic link: {exc}")
        if real == "ignored":
            (repo / ".gitignore").write_text(
                HEAD[".gitignore"] + "real/\n", encoding="utf-8", newline="\n"
            )
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "link")
        if real == "ignored":
            write(repo, {"real/__init__.py": "R = 1\n"})
        code, last, _ = run(
            capsys, "--from", first, "--tests", cases_line("check_any.py"), "pkg"
        )
        assert code == 1, last
        assert last.startswith("agentic red: not red "), last
        assert (repo / "real" / "__init__.py").read_text(encoding="utf-8") == "R = 1\n"
        assert os.path.islink(repo / "pkg" / "util")
        status = out(repo, "status", "--porcelain")
        assert status == "", status
```

```iadd
verdict: fixed 425f7c1c9
answer: The finding's paste-ready patch was not applied. The second link of the chain on round-1#1 sent the mechanism back to the framer, as `skills/code-review/orchestration.md`'s paragraph **Where the signal is one mechanism whose edges each fix pass chased** asks. The framer agreed to drop the go-on clause. `## Rule changes` `to` was rewritten at `2ec5093a8`, and the correction row in `frame/plan.md` *Judgments of the run* is at `5b0e6fa18`; it also corrects *Operational impact*'s sixth item. `agentic red` finds the one entry the write would replace: the name, or the first part of its path that stands on disk as no directory, a link among them. Every entry of HEAD's there is refused, wherever it stands. The run goes on only where nothing is in the way. The class the finding names is three units: `_put_back`'s removal, its `rmdir` loop, and `_changed`'s `gone` reading. All three now reach a path only through components `os.lstat` read as real directories, or that stood absent at the start; a missing link inside a named path is refused earlier as an uncommitted change. The code is `425f7c1c9`, with `_under` removed and the docstring's refusal list and the `planned` comment rewritten; its case's world was repaired at `88ad6b511`. The changelog bullet now says the run goes on only where nothing stands in the way. The cases are `test_refuses_heads_link_in_the_way_and_keeps_what_it_points_at[tracked]` and `[ignored]`, scenario (d), and `test_refuses_heads_file_in_the_way_under_a_named_path`, scenario (a) as corrected. Each was shown red by `bin/agentic red --from 5b0e6fa18 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k '<case>'" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as 5b0e6fa18 holds them, exit 0 at HEAD 88ad6b511; ...)`, each failing on the old `agentic red: not red`. `bin/agentic mutate skills/verify/scripts/revert_check.py` broke two units: `_in_the_way`'s stop at a non-directory, and the identity split, swapped. It printed `agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict`. A Windows junction is not judged here; it stays with Q1 and the pull request's Windows legs.
```

### 2. Whether HEAD's entry above the name stands under a named path is judged by spelling, so a HEAD that spells one directory two ways loses a tracked file and prints a verdict

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:370`, `skills/verify/scripts/revert_check.py:257-259`, `skills/verify/scripts/revert_check.py:344-349`, `tests/skills/test_revert_check.py`
evidence: executed `bin/test tests/skills/test_tmp_round2_probe.py -q -p no:xdist -s` in the clone at the target, worlds P4 and P5 (`## Probes`, row 2); read `skills/verify/scripts/revert_check.py:257-259`, `skills/verify/scripts/revert_check.py:339-372`, `skills/verify/scripts/revert_check.py:483-490`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the go-on rule asks whether the restore from HEAD writes HEAD's entry back. The restore writes HEAD's files under the named paths, which git matches by spelling. `_under(where, path)` (`revert_check.py:257-259`) asks something else: whether the commit's spelling of the entry starts with the named path's spelling. On a file system that folds case, the two answers part. This happens in two worlds:

- P4: HEAD tracks the file `PKG/util` and `pkg/two.py`, one directory on disk. The commit tracked `pkg/util/__init__.py`, and the run names `pkg`. `_under("pkg/util", "pkg")` is true, so the run goes on. The restore of `pkg` writes `pkg/two.py` alone. The run printed `agentic red: not red` at exit 1, and the status printed ` D PKG/util` afterwards. The status the run reads, of `pkg`, listed nothing.
- P5: HEAD tracks the file `pkg/Util`, the commit tracked `pkg/util/__init__.py`, and the run names `pkg/util/__init__.py pkg/Util`. The restore of `pkg/Util` would write HEAD's file back. But `_under("pkg/util", "pkg/Util")` is false, so the run is refused, with a line saying HEAD's entry "the run would leave removed". That line is untrue.

The fix beside the frame: the correction row of `frame/plan.md:60` lets the run go on where HEAD's entry stands "under a named path, since the restore from HEAD writes it back". The comment at `revert_check.py:345-346` says entries are "compared with HEAD's entries by identity, never by spelling". The fix pass added `_under`, which decides "under a named path" by the spelling of the commit's name, and the defect comes from that unit. HEAD tracking two spellings of one directory is rare on a file system that folds case, and the loss in P4 is of a tracked file that `git restore` brings back. That is why the severity is `should`. But the run reports the paths back and prints a verdict over a removed file, and the identity HEAD's files already give answers the question without spelling.

The snippet replaces a mechanism, so its replaced lines' inputs are listed here. `_under` handled three:

- the entry equal to a named path;
- the entry under a named directory;
- the entry outside every named path.

The snippet keeps each of them where the commit and HEAD spell the path alike. It decides by whether the entry is one of the files the restore writes, which are HEAD's files under the named paths, compared by device and inode. `where == rel` stays refused, as the correction row has it.

```python
    at_head = [rel for rel in named if _files(top, head, [rel])]
    # ... the comment, its sentence on going on: "or where HEAD's entry stands
    # above the name and is one of HEAD's files under the named paths, told
    # by identity, which the restore writes back"
    heads = _identities(top, _files(top, head, ["."]))
    # The entries the restore from HEAD writes back: HEAD's files under the
    # named paths, as `git restore` matches them, and the directories above.
    restored = _identities(top, at_head_files)
    shadowed, standing = [], []
    for rel in only_at_commit:
        ...
        if identity not in heads:
            standing.append(said)
        elif where == rel or identity not in restored:
            shadowed.append(said)
```

`_under` goes with its one caller. The case below runs where the file system folds case. It joins *Test_planned*, beside `test_refuses_heads_file_in_the_way_outside_every_named_path`.

```python
    def test_refuses_heads_file_in_the_way_that_the_restore_spells_otherwise(
        self, world
    ):
        """HEAD tracks `PKG/util` and `pkg/two.py`, one directory where the
        file system folds case, and the commit `pkg/util/__init__.py`. The
        restore of the named `pkg` writes `pkg/two.py` alone, so HEAD's
        `PKG/util` would be left removed: the run is refused as HEAD's own."""
        repo, _ = world
        if not folds_case(repo):
            pytest.skip("this file system tells `PKG` from `pkg`")
        write(repo, {"pkg/util/__init__.py": "I = 1\n", "pkg/two.py": "A = 1\n"})
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "before")
        first = out(repo, "rev-parse", "HEAD").strip()
        git(repo, "rm", "-q", "pkg/util/__init__.py")
        write(repo, {"pkg/util": "U = 1\n", "pkg/two.py": "A = 2\n"})
        sha = out(repo, "hash-object", "-w", "pkg/util").strip()
        git(repo, "update-index", "--add", "--cacheinfo", f"100644,{sha},PKG/util")
        git(repo, "add", "pkg/two.py")
        git(repo, "commit", "-qm", "two spellings")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), first, ["pkg"])
        assert "is HEAD's own" in str(refused.value)
        assert "pkg/util/__init__.py (at pkg/util)" in str(refused.value)
        assert (repo / "PKG" / "util").read_text(encoding="utf-8") == "U = 1\n"
```

```iadd
verdict: fixed 425f7c1c9
answer: Closed by the same decision as finding 1: `_under` and the go-on clause are gone, so no reading of a named path's spelling remains. HEAD's `PKG/util` in the way is refused as HEAD's own. The case is `test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path`, scenario (e). It runs where the file system folds case, and its world puts `PKG/util` into the index by its own spelling, since `git add` spells it as the directory on disk does. That world was repaired at `88ad6b511`, after `425f7c1c9` committed a world that held `pkg/util`. It was shown red by `bin/agentic red --from 5b0e6fa18 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as 5b0e6fa18 holds them, exit 0 at HEAD 88ad6b511; ...)`, failing on the old `agentic red: not red`.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: `Test_main::test_refuses_a_tests_line_that_names_no_command_at_exit_2` stands at `tests/skills/test_revert_check.py:716-727`, and the evidence's `grep -n 'names no command' tests/skills/test_revert_check.py` prints its lines 717 and 724. `bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k test_refuses_a_tests_line_that_names_no_command_at_exit_2" skills/verify/scripts/revert_check.py`, run in the clone, printed `agentic red: red`. Executed.

```iadd
confirms: round-1#3
```
What holds: `planned`'s docstring at `skills/verify/scripts/revert_check.py:281-284` now says that it reads git, that it asks the disk about HEAD's entries and the commit's files, and that it writes nothing. `git grep -n -F 'Reads git alone' -- skills lib docs agents` at the target printed nothing. Executed.

What matched: the fix diff keeps #1948's two edges answered. The phase suites, `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist -rs`, printed `67 passed` in the clone on APFS. Round 1's three worlds (a), (b) and (c) are held by `test_accepts_heads_file_in_the_way_under_a_named_path`, `test_refuses_heads_file_in_the_way_outside_every_named_path` and `test_refuses_an_ignored_file_in_the_way_of_the_commits_directory`. Each printed `agentic red: red` against `8b8506a42` (`## Probes`, row 5). Executed.

What matched: the fix diff splits no module and removes, moves or narrows no case. Its one change to an existing case is the capital `N` of `Nothing in the work tree needs to move` in an assertion of the same strength (`tests/skills/test_revert_check.py:314`), so it touches no seam the round owes a break. Read.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases hold each branch of `_in_the_way` and `_under`. The close of round 1's finding 1 names no `agentic mutate` run of either unit, which `skills/implement/SKILL.md` *Mutation-test every unit that adds behaviour* asks of a unit that adds behaviour. The round breaks no logic of a unit the diff adds | `skills/verify/scripts/revert_check.py:240-259` | the orchestrator, through the fix pass of this round |
| Whether `os.lstat` identifies an NTFS file and directory by device and inode (`frame/questions.md` Q1), and how it reads a link or a junction there. No Windows machine ran here | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Windows legs of CI; Q1 stays a person's |
| The non-folding branches on Linux. This round ran on APFS alone, which folds case and Unicode normalization | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Linux legs of CI |
| The broad gate. The round ran the phase's suites alone, and the suite stands `unverified` | the whole suite | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist -rs`, in the clone at the target on APFS | `67 passed`, no skip |
| `bin/test tests/skills/test_tmp_round2_probe.py -q -p no:xdist -s`, worlds P1, P2, P4 and P5 through the target's `main` or `planned`. World P3 stopped at its own print in this run, and row 3 ran it again | P1, HEAD's link `pkg/util` to the file `inner.py`, commit `pkg/util/__init__.py`, named `pkg`: `not red` at exit 1, the link standing, empty status. P2, the same world named `pkg/util/__init__.py`: refused as `pkg/inner.py/__init__.py is the same at ... and at HEAD`, since the naming resolves the link. P4: `not red` at exit 1, status ` D PKG/util`. P5: refused, `what stands on disk ... is HEAD's own ... which the run would leave removed: pkg/util/__init__.py (at pkg/util)` |
| `bin/test tests/skills/test_tmp_round2_probe.py -q -p no:xdist -s -k p3`, world P3 (HEAD's link `pkg/util` to `../real`, commit `pkg/util/__init__.py`, named `pkg`), with `real/__init__.py` tracked or ignored, through the target's `main` and the `main` of `32ae56025` loaded beside it | Target, tracked: `not red` at exit 1, `real/__init__.py` gone, status ` D real/__init__.py`. Target, ignored: `not red` at exit 1, `real/__init__.py` gone, status empty. `32ae56025`: refused at exit 2 in both, `real/__init__.py` standing |
| The same probe with `-k "p3 and base"`, the `main` of `0a2788790` loaded beside the target's | Refused at exit 2 in both, `Move it out of the work tree first`, `real/__init__.py` standing |
| `bin/agentic red --from 8b8506a42 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, for each of the three cases of round 1's finding 1; and `--from b1d05ded7` for `test_refuses_a_tests_line_that_names_no_command_at_exit_2` | Each printed `agentic red: red (exit 1 with the paths as ... holds them, exit 0 at HEAD f617e268; ...)` |
| `bin/test tests/skills/test_tmp_round2_snippet.py -q -p no:xdist`, the two findings' cases in a file of their own, at the target | 3 failed: both parameters of finding 1's case on `FileNotFoundError` for `real/__init__.py`, and finding 2's case on `DID NOT RAISE Refused` |
| In the clone, the code of both snippets applied to `skills/verify/scripts/revert_check.py` through the `Edit` tool, then `bin/test tests/skills/test_tmp_round2_snippet.py tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist`, then the file restored with `git checkout` | `61 passed` |

World P2's refusal names a path that does not exist, because the naming resolves a link HEAD tracks among the directories of a named path. That reading stands at the base, `0a2788790`, outside this work item's change, and no finding is opened for it.
