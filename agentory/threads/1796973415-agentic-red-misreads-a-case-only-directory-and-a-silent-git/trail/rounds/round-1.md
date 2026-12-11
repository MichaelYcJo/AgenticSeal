# Review round 1: 1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git

```iadd
target: 32ae56025 against 0a2788790
```

This is the first round. It reviews the range `0a2788790..32ae56025`, whose code is `d04309322` alone: `skills/verify/scripts/revert_check.py`, `tests/skills/test_revert_check.py` and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`. The other commits change only the work item's records. No earlier round exists, so nothing was carried. Every verdict below was reached at the target, in a `git clone --no-local` of the repository checked out at `32ae56025`. `agentory/parity.json` is not declared, so the round compares with no original.

Stage 1 was answered before any record past `routing.md` was opened. The run on a case-sensitive file system used a case-sensitive APFS volume made with `hdiutil create` under the round's scratch directory and detached after the run.

## Findings

### 1. A file standing at a directory of a file the commit holds is refused as a name the file system gives no answer for

```iadd
severity: should
kind: frame gap
location: `skills/verify/scripts/revert_check.py:321-329`, `skills/verify/scripts/revert_check.py:36-39`, `tests/skills/test_revert_check.py`
evidence: executed `bin/test tests/skills/test_tmp_round1_probe.py -q -p no:xdist -s` in the clone at the target (`## Probes`, row 3); read `skills/verify/scripts/revert_check.py:224-232`, `skills/verify/scripts/revert_check.py:319-347`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/design.md:32`, `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md:26`
```

Why it matters: in the first world, the commit tracks `pkg/util/__init__.py` and HEAD tracks the file `pkg/util`, or `pkg/Util` on a file system that folds case. `os.lstat` of the commit's name raises `NotADirectoryError`, because a file stands where the name needs a directory. `planned` takes every `OSError` other than `FileNotFoundError` as a name the file system gives no answer for (`revert_check.py:322-329`). It refuses at exit 2 with `the file system gives no answer for pkg/util/__init__.py ... (NotADirectoryError: [Errno 20] Not a directory: ...)`. The base code, `0a2788790`, ran the same world to `agentic red: not red` at exit 1. After that run, `git status --porcelain --ignored` printed nothing and HEAD's `pkg/util` held its bytes. Git's restore had replaced the file, and the put-back wrote it again. So the change refuses a run that measured before, in both spellings. Its line says the file system gave no answer, but the file system answered that a file stands at `pkg/util`. The line does not say that the file is HEAD's, and it gives no instruction.

In the second world, the commit tracks `build/x.py`, HEAD does not, and an ignored file `build` stands on disk. The base code ran it to `not red`, and `build` was gone afterwards. Git's write had replaced the ignored file with a directory, and the put-back removed that directory. The change refuses, and the file keeps its bytes, which fixes that loss. But the refusal gives the same `gives no answer` line. H2 (`frame/design.md:63`) says a refusal of anything else asks that it be moved out of the work tree.

The frame leaves this case open. *Scope* item 1 (`frame/design.md:32`) puts each name in one of three cases. Either something answers to it, or nothing answers and the name is free, or the file system gives no answer, where the row of `frame/plan.md:26` refuses "for a reason other than that no entry stands there". `NotADirectoryError` fits none of the three. No entry stands at the name, so by *Scope* item 1's words the name is free and the run goes on. In the second world, that reading brings back the base's loss of the ignored file. The build took the error as a reason other than an absent entry, and that refuses the first world. Neither reading looks at the directory above the name, and that directory is the entry the write replaces. That is why the kind is `frame gap` and not `promise not shown`: keeping *Scope* item 1's "free" reading as written is itself a defect. The class is every name whose path passes through a non-directory on disk. It holds a file HEAD tracks, an ignored or untracked file, and a link HEAD tracks that points to a file. The round probed the first two.

`planned`'s docstring at `revert_check.py:254-255` says it "Reads git alone". The answer to this gap reads the disk once more, so finding 3 is owed in the same change.

```text
The choice the frame leaves open: what `agentic red` does where `os.lstat`
of a file the commit holds and HEAD does not raises `NotADirectoryError`,
that is, where a directory on the name's path is no directory on disk.

The entry in the way is the first directory of the name, from the top down,
that `os.lstat` answers as no directory. Its device and inode can be
compared with HEAD's entries as *Scope* item 1 compares the name's own. The
open answers are these:

- It is HEAD's entry, and it is under a named path, so a path of
  `Plan.at_head` holds it. The base ran this world to a verdict with an empty
  status (Probes, row 3), since git's restore replaces the file and the
  put-back writes it again. Going on keeps that run. Refusing it as HEAD's
  entry costs the run and saves nothing the round saw.
- It is HEAD's entry, outside every named path, for example a run named with
  `pkg/util/__init__.py` alone. The put-back restores only the named paths,
  so HEAD's file would likely be left removed while `git status` of the
  named paths prints nothing. The round did not probe this. Refusing it with
  H2's reason for HEAD's entries keeps HEAD's file.
- Anything else, an ignored file among it. The write replaces it (Probes,
  row 3, at the base), so it is refused with H2's reason for anything else,
  which asks for the move.

Whatever is chosen also reaches the module docstring's refusal list
(`revert_check.py:30-39`), the changelog bullet on "gives no answer", the
`to` of `## Rule changes`, and one case in *Test_planned* for each answer.
```

```iadd
verdict: fixed 8b8506a42
answer: The framer answered the open choice with one rule. Its fold rewrote `## Rule changes` and *Operational impact* at `bfac50995`, and the orchestrator's correction row in `frame/plan.md` *Judgments of the run* states the rule at `8b8506a42`. `agentic red` finds the one entry the write would replace: the name, or the first directory on its path that stands on disk as no directory. The run goes on only where the put-back leaves HEAD's tree standing, that is, where nothing is there or where HEAD's entry stands above the name under a named path. Any other HEAD entry is refused as HEAD's own, and anything else is refused with a request to move it. `NotADirectoryError` no longer reaches the `gives no answer` refusal. The code is `be124eaef` (`revert_check.py#_in_the_way`, `#planned`, the docstring's refusal list), with the changelog bullet. The cases `test_accepts_heads_file_in_the_way_under_a_named_path`, `test_refuses_heads_file_in_the_way_outside_every_named_path` and `test_refuses_an_ignored_file_in_the_way_of_the_commits_directory` hold scenarios (a), (b) and (c). Each was shown red by `bin/agentic red --from 8b8506a42 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k <case>" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as 8b8506a42 holds them, exit 0 at HEAD be124eaef; ...)`. Each failed on the old `the file system gives no answer for ... (NotADirectoryError ...)` refusal. A link HEAD tracks on the path falls under the same rule and was not probed.
location: `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md`
```

### 2. No case holds the new last line for a `--tests` that names no command

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:685-697`, `tests/skills/test_revert_check.py`
evidence: executed `grep -n 'names no command' tests/skills/test_revert_check.py` at the target, which printed nothing; executed `bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_tmp_round1_snippet.py -q -p no:xdist" skills/verify/scripts/revert_check.py` in the clone (`## Probes`, row 7)
```

Why it matters: the diff changes what a person sees when `--tests` names no command. At the base, argparse ended the run at exit 2 with `agentic red: error: --tests names no command` on stderr. At the target, the run ends at exit 2 with `agentic red: refused: --tests names no command. Nothing was written.` on stdout. `trail/phases/phase-1.md` names this change as its departure, and `changelog.md` states it. Contract rule 14 asks that a change to a line a person reads be pinned in the same commit. No case of `tests/skills/test_revert_check.py` runs `agentic red` with an empty `--tests`, at the base or at the target. So the next edit can move the line back to stderr, or drop the `agentic red: ` opening H1 gives every ending, and no case would fail. This is the *Regression test* row's `should`: a behaviour the diff changed that no case holds.

The case below passes at the target. `agentic red` showed it red at `b1d05ded7`, where it failed on `SystemExit: 2` raised from `agentic red: error: --tests names no command`.

```python
    def test_refuses_a_tests_line_that_names_no_command_at_exit_2(self, world, capsys):
        """#1948 phase 1's departure: `--tests` that names no command ends at
        exit 2 under `agentic red: refused` on stdout, and writes nothing."""
        repo, base = world
        before = tree(repo)
        code, last, _ = run(capsys, "--from", base, "--tests", "", "calc.py")
        assert code == 2, last
        assert last == (
            "agentic red: refused: --tests names no command. Nothing was written."
        ), last
        assert tree(repo) == before
        assert not os.path.exists(marker(repo))
```

```iadd
verdict: fixed 3a9e5195b
answer: The round's case was taken as written: `Test_main::test_refuses_a_tests_line_that_names_no_command_at_exit_2`. It was shown red by `bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k test_refuses_a_tests_line_that_names_no_command_at_exit_2" skills/verify/scripts/revert_check.py`, last line `agentic red: red (exit 1 with the paths as b1d05ded7 holds them, exit 0 at HEAD 3a9e5195b; ...)`. The evidence's `grep -n 'names no command' tests/skills/test_revert_check.py`, run again, prints lines 717 and 724 of that case.
```

### 3. `planned`'s docstring says it reads git alone, and it now reads the disk for every entry of HEAD

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/revert_check.py:254-255`
evidence: read `skills/verify/scripts/revert_check.py:254-255`, `skills/verify/scripts/revert_check.py:319-331`, `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:76-83`; executed `git grep -n -F 'Reads git alone' -- skills lib docs agents` at the target, which printed `revert_check.py:255` alone
```

Why it matters: the change made `planned` call `os.lstat` on each of HEAD's files and on each directory holding one (`revert_check.py:319`). It also calls `os.lstat` on each file the commit holds and HEAD does not (`revert_check.py:321-331`). The diff rewrote the reason in `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:76-83` to say that the command asks the disk. It left `planned`'s docstring saying "Reads git alone". The sentence was already false at the base, where `planned` called `os.path.lexists`. The diff widened what it gets wrong and rewrote the comment beside it, so contract rule 19 asks for the sentence in this change. An agent that edits `planned`, such as the fix pass for finding 1, reads that docstring to learn what the function may touch. The search above is a sample: a statement of the fact in other words escapes it.

```python
    """The `Plan` for PATHS, named from CWD, at COMMIT; `Refused` for
    anything that keeps the run from showing the change. Reads git, and asks
    the disk what answers to the names of HEAD's entries and of each file the
    commit holds and HEAD does not; writes nothing."""
```

```iadd
verdict: fixed 3a9e5195b
answer: `planned`'s docstring now says it reads git and asks the disk what answers to the names of HEAD's entries and of each file the commit holds and HEAD does not, and writes nothing. That is the round's sentence. The evidence's `git grep -n -F 'Reads git alone' -- skills lib docs agents`, run again at `be124eaef`, prints nothing.
```

## Confirmations

What matched: #1948's first edge is answered on a file system that folds case. In the world where the commit tracks the file `pkg/Util` and HEAD tracks `pkg/util/__init__.py`, the refusal now says the entry is HEAD's own and asks for no move (`revert_check.py:319-340`, read). `test_refuses_a_file_the_commit_held_where_heads_directory_answers_to_it` passes in the clone on this APFS. `agentic red --from b1d05ded7` showed it red (`## Probes`, row 5). Executed.

What matched: #1948's second edge and its *Done when* 2. `main` returns 2 for any `BaseException` that leaves `_measured` (`revert_check.py:643-651`, read). `_measured` returns 1 only through `EXIT[verdict]` for `not red` (`revert_check.py:730-732`). Argparse's own endings stay at 2 and 0. `_say_ended` names the marker from the path read before the first write, and asks git nothing. `agentic red` showed S7 and S11's `SystemExit` after the write red at `b1d05ded7` (`## Probes`, row 5). Executed.

What matched: the change keeps what worked before, except finding 1. On a case-sensitive APFS volume, `bin/test tests/skills/test_revert_check.py` passed all 52 cases (`## Probes`, row 2). That run took the non-folding branches of S1/S2, S4 and S6, so the narrowed `case` parameter's run measures there and puts both names back as HEAD holds them. The `dir` parameter's refusal stood on both file systems. Executed.

What matched: the tests protect the seam the diff narrows, the `case` parameter of `test_refuses_a_file_the_commit_held_where_head_tracks_its_name`. The round broke the classification it held: every entry that answers read as not HEAD's. Five cases failed on APFS and three on the case-sensitive volume (`## Probes`, row 4). The new cases each hold a scenario no existing case held, and `bin/agentic layout --pairs tests/skills/test_revert_check.py` printed `0 pairs`. Executed.

## Nits

| What differs | Location |
|---|---|
| The `to` row lists what `agentic red` refuses, but it leaves out two refusals the target makes: a name the file system gives no answer for (`revert_check.py:325-329`), and a `--tests` that names no command, which now ends on `agentic red: refused`. | `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/design.md` *Rule changes* |
| "Two behaviours a person sees change" leaves out three changes a person sees. The errors that ended at exit 1 now end at exit 2 under `could not run`. An empty `--tests` now ends on stdout under `agentic red: refused`. A name the file system gives no answer for is refused. | `agentory/threads/1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `os.lstat` identifies an NTFS file and directory by device and inode, so the folding cases pass on Windows (`frame/questions.md` Q1). No Windows machine ran here. | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Windows legs of CI; Q1 stays a person's |
| The non-folding branches on Linux. This round ran them on a case-sensitive APFS volume as a stand-in, and that volume still reads the two Unicode spellings as one, so S3's skip did not run. | `tests/skills/test_revert_check.py` *Test_planned* | the orchestrator, from the pull request's Linux legs of CI |
| The broad gate. The round ran the phase's suites alone, and the suite stands `unverified`, as the build labelled it. | the whole suite | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist -rs`, in the clone at the target on APFS | `63 passed`, no skip |
| `bin/test tests/skills/test_revert_check.py -q -p no:xdist -rs --basetemp=<a directory on a case-sensitive APFS volume>` | `52 passed`; a check on the volume confirmed it tells `Fold` from `fold` |
| `bin/test tests/skills/test_tmp_round1_probe.py -q -p no:xdist -s`. Each world ran through `main` of the base module (the source of `0a2788790` run beside the target's) and of the target's. Its first try stopped at fixture setup and ran no world, so it was run once more after the fixtures were imported. | HEAD file `pkg/util`, commit `pkg/util/__init__.py`, named `pkg`: base `not red` exit 1, empty status, `pkg/util` holds `U = 1`; target `refused: the file system gives no answer ... NotADirectoryError` exit 2. HEAD file `pkg/Util`: the same two results. Ignored file `build`, commit `build/x.py`, named `build keep.py`: base `not red` exit 1 with `build` gone from disk; target the same `gives no answer` refusal at exit 2, with `build` holding `MINE` |
| In the clone, `(shadowed if found in heads else standing)` edited to `(shadowed if False else standing)`, then `bin/test tests/skills/test_revert_check.py -q -p no:xdist -k "head_tracks_its_name or heads_directory_answers or spelled_otherwise or another_case"` on APFS and on the case-sensitive volume, then the edit restored | APFS: 5 failed (`head_tracks_its_name[dir]`, `[case]`, `heads_directory_answers_to_it`, `spelled_otherwise[file]`, `[dir]`), 1 passed. Case-sensitive: 3 failed (`[dir]`, `spelled_otherwise[file]`, `[dir]`), 3 passed |
| `bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k '<k>'" skills/verify/scripts/revert_check.py`, for `<k>` in `test_refuses_a_file_the_commit_held_where_heads_directory_answers_to_it`, `test_refuses_at_exit_2_where_git_stops_answering_after_the_run_at_head` and `test_refuses_any_other_error_at_exit_2_under_its_own_line and system-exit and after-write` | each printed `agentic red: red (exit 1 with the paths as b1d05ded holds them, exit 0 at HEAD 32ae5602; ...)` |
| `bin/agentic layout --pairs tests/skills/test_revert_check.py` | `1 files read, 0 pairs` |
| `bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_tmp_round1_snippet.py -q -p no:xdist" skills/verify/scripts/revert_check.py`, with finding 2's case as the snippet file | `agentic red: red (exit 1 ...)`; the base run failed on `SystemExit: 2` after `agentic red: error: --tests names no command` |
