# Phase 1: 1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git

## What this phase found

**Departure: `--tests` that names no command now ends on a refusal line of `agentic red`'s, not on argparse's error.** At `54f7bf1b5` it ended through `parser.error`, after `--tests` was split. The split now runs inside the work of `main`, because an unclosed quote raises there (`frame/design.md` G7, S8). A `parser.error` there would raise a `SystemExit` that the arm for every other ending turns into `could not run`. The empty command therefore ends on `agentic red: refused: --tests names no command. Nothing was written.` at exit 2, as the shell-operator refusal does. The exit is unchanged. Only the last line differs, and it now opens `agentic red: ` as H1 gives every ending. Judged against `frame/design.md` *Scope* items 2 and 7: item 7 keeps argparse's own endings, which are the usage error and `--help`; this check is the command's own and not argparse's. Reader: the round.

**Choice: the `could not run` line names the error that left the work last.** In world G the write from the commit gets no answer from git. The put-back and then `red_run`'s read of the paths get no answer either, and the read's error is the one `main` says. The line names `git status` and not the restore, says the paths are not back, and names the marker. That marker path was read before the first write. H1 asks for "the error's type and text", and no reader acts on which git command failed first. Reader: the round.

**Choice from the `left to the build` row on how a case finds its file system.** `tests/skills/test_revert_check.py#reads_as_one` writes a probe file in the case's temporary directory and asks for the other spelling. `folds_case` asks with another case, and `folds_spelling` with the other Unicode normalization. Where the file system tells two names apart, the case cannot show a fold, so each folding case runs the branch that file system gives:
- The S1/S2 case and the S4 case run the command and assert its verdict and an empty status.
- The S6 case asserts that `planned` accepts.
- The S3 case skips, with the reason `this file system tells the two Unicode spellings apart`.

On this machine's APFS, every folding branch ran and the non-folding branches did not. Those run on the pull request's Linux legs of CI (`gaps.md`).

**Seen red** against `b1d05ded7`, the commit before the change. Each case ran with this command, `<k>` being the selection after it:

```
bin/agentic red --from b1d05ded7 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k '<k>'" skills/verify/scripts/revert_check.py
agentic red: red (exit 1 with the paths as b1d05ded7 holds them, exit 0 at HEAD d04309322; 0 of 1 paths did not stand at b1d05ded7, and 0 files of HEAD's were taken out; 1.3s)
```

The selections, each of which ended on `agentic red: red`:
- `Test_planned and test_refuses_a_file_the_commit_held_where_head_tracks_its_name and dir`
- `Test_planned and test_refuses_a_file_the_commit_held_where_head_tracks_its_name and case`
- `test_refuses_a_file_the_commit_held_where_heads_directory_answers_to_it` (S1, #1948 *Done when* 1)
- `test_refuses_a_file_the_commit_held_where_head_holds_it_spelled_otherwise and file` (S3)
- `test_refuses_a_file_the_commit_held_where_head_holds_it_spelled_otherwise and dir` (S3)
- `test_refuses_at_exit_2_where_git_stops_answering_after_the_run_at_head` (S7, #1948 *Done when* 2)
- `test_refuses_an_unclosed_quote_in_tests_at_exit_2` (S8)
- `test_accepts_a_verdict_whole_where_git_stops_answering_after_the_put_back` (S9)
- `test_refuses_any_other_error_at_exit_2_under_its_own_line and system-exit and before-write` (S11)
- `test_refuses_any_other_error_at_exit_2_under_its_own_line and system-exit and after-write` (S11)
- `test_refuses_any_other_error_at_exit_2_under_its_own_line and exception and after-write` (S11)

Two cases hold behaviour the code before the change already had, and `agentic red` printed `agentic red: not red` for each. Their red is a mutation of the unit the change adds.

S6, which breaks the identity comparison so that anything that answers reads as HEAD's. Its failing line is `assert 'stands on disk' in "what answers on disk to the name of old_only.py, ... is HEAD's own ..."`:

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace "(shadowed if found in heads else standing)" "(shadowed if True else standing)" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -x -k test_refuses_an_ignored_file_that_answers_to_the_commits_name_in_another_case"
red: the cases failed against the mutation (exit 1) (0.9s)
```

S11's plain `Exception` before the first write, which narrows `main`'s arm for every other ending. Its failing line is `test_revert_check.Test_main.Boom: boom`, raised out of `main`:

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace "except BaseException as exc:" "except GeneratorExit as exc:" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -x -k 'test_refuses_any_other_error_at_exit_2_under_its_own_line and exception and before-write'"
red: the cases failed against the mutation (exit 1) (0.9s)
```

**The runs on the real path**, each in a fixture repository under the scratch directory, through `test_tmp_real_path.py`:
- World D on this machine's APFS: `bin/agentic red --from <base> --tests "<python> check.py" pkg`. The base tracks the file `pkg/Util` and HEAD tracks `pkg/util/__init__.py`. It exited 2 with `agentic red: refused: what answers on disk to the name of pkg/Util, a file the commit holds and HEAD does not, is HEAD's own: ... nothing in the work tree needs to move. Nothing was written.`, and `git status --porcelain --ignored` printed nothing after.
- World D on a case-sensitive APFS volume made with `hdiutil create -fs "Case-sensitive APFS"` and detached after: it exited 1 at `agentic red: not red (...)`, and the same status printed nothing (S2).
- World G, where `PATH` holds git only as a link that the cases' first run removes: it exited 2 with `agentic red: could not run: Unrun: ... `git` is not on PATH. No verdict, and the paths are not back as HEAD holds them; ... then delete <git dir>/agentic-red.json.`, and the marker stood.

**Suites**: `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist -rs` printed `63 passed` at `d04309322`, with no skip on this machine. `uvx ruff format` and `uvx ruff check` on the three changed files printed `3 files left unchanged` and `All checks passed!`.

**The places the facts stand**, found by `git grep` on `differs in case`, `HEAD tracks a directory`, `names no command`, `compared on every file system`, `could not run` and `agentic red`, outside this work item:
- Rewritten: the module docstring's refusal list, its new paragraph on the endings, the comment above the refusals and the two refusal messages, all in `skills/verify/scripts/revert_check.py`; the `[dir]`/`[case]` assertions in `tests/skills/test_revert_check.py`; the reason `agentic red` carries in `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`.
- Left as they stand: #1926's work item records (`changelog.md`, `frame/design.md`, `frame/plan.md`, the round records). They are records of a released work item, and this work item's `## Rule changes` quotes the row of that `frame/design.md`. The mentions in `skills/agent-contract/SKILL.md`, `skills/implement/SKILL.md`, `skills/verify/SKILL.md` and `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` name the command and state none of the changed facts.

The search is a sample. A statement of these facts in other words escapes it.
