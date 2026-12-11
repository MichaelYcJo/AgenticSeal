# Phase 1: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

## What this phase found

**The frame holds for this phase.** Judged against the tree at `4abb1e55e` by `skills/implement/SKILL.md` *The frame is judged before it is built to*: `skills/verify/scripts/revert_check.py` did not stand, `skills/implement/scripts/agentic.py#TOOLS` named no command that restores paths and runs cases (design G5), `skills/verify/scripts/mutation_check.py#command_words` and `#shell_operators` are the reading of `--tests` H1 follows, and contract rules 15 and 22, `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* and `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` stood as `frame/plan.md` *Technical context* names them.

**Departures from H1, each judged against H1 and design rows A3 to A5.**

- H1 says the command "writes the worktree's files alone". It also writes one marker, `<git dir>/agentic-red.json`, the git directory being what `git rev-parse --absolute-git-dir` prints, so each linked worktree has its own. Row A5 asks the next start to refuse an ended run and print the command that puts its paths back, and to refuse a second run while one runs. Without a record outside the process, a start cannot tell paths an ended run left as the commit held them from an uncommitted change, and a printed restore would take that change away. The marker is no stash entry, no ref, no worktree entry and no index entry, which is what row A6 holds.
- Beyond the refusals H1 and row A3 list, the command refuses a `--from` that names no commit, a path outside the work tree, and a path that is the whole work tree. The whole work tree holds the cases themselves, so a run over it removes each case file HEAD added and reads red for a case that pins nothing, the direction H1 says the command refuses rather than guesses.
- The verdict line holds, beside what H1 lists, the count of HEAD's files under the named paths that the commit lacks, which the run takes out. A named directory can hold a file the cases load that did not stand, and H1's count of named paths does not show it. Where that count is not 0, the line adds that a case loading such a file fails at its import, and the reader reads the failing line printed above.
- Row A5's printed command is `git -C <top> restore --source=HEAD --worktree -- <paths HEAD holds>`, followed, where the commit held files HEAD does not, by `git -C <top> clean -f -x -- <those files>`, since `git restore` names no file its source lacks. The refusal's last line then says to delete the marker.

**For the framer: the `add` operation of `frame/design.md` `## Rule changes` states less than the command does.** Its third cell omits the marker the start reads. Its fourth cell omits the refusals of the second item above, and the refusal at an earlier run's marker. The builder does not write the frame, so the hand-back names it.

**Choices from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The row on the units of `revert_check.py` and whether it shares code with `mutation_check.py` names no reader. The module's units are `planned`, which reads git alone and returns the plan or refuses; `held`, which reads a marker; `red_run`, which holds the marker over `_runs`, the two runs and the restore; and `main`. It loads `mutation_check.py` through `lib/sibling.py` and takes from it the reading of `--tests` (`command_words`, `shell_operators`), the run under a bound that ends the process group (`run_cases`), the bytecode clear and its environment (`clear_bytecode_cache`, `_environment`), the signal handlers (`_end_on_signals`, `_restore_handlers`, `Signalled`), `_exit_of` and `DEFAULT_TIMEOUT`. A same-sized source written inside one second reads the other commit's `.pyc`, the defect `mutation_check.py` already clears, so one source holds it. Five of those names are private to `mutation_check.py`, and a change to their spelling there breaks this module's cases at their load.
- The row on further places that state a rule this work changes, whose reader is the round. The search, run at `4abb1e55e` before the edit, typed as:

  ```
  git grep -n -i -e "case first" -e "as it stands, then the code" -e "test-first" -e "tests first" -e "seen red against" -e "rule 22 states" -e "contract rule 22" -- ':!agentory' ':!docs/experiments' ':!CHANGELOG.md'
  ```

  and, for the same fact in other words:

  ```
  git grep -n -i -e "seen red" -e "shown red" -e "test-first cadence" -e "old code" -e "pre-change code" -- agents skills templates docs hooks lib README.md CONTRIBUTING.md ':!docs/experiments'
  ```

  The phase changed, beyond *Scope* item 1's two places: `skills/verify/SKILL.md` *2. Able to fail*, which named contract rule 22's run for the pre-change code of a new test and now names `agentic red` and `agentic mutate`; contract rule 22's opening example, which was the run rule 15 asked for and is now a test file run at the base, with one sentence sending a case shown red to `agentic red`; and the description line of `skills/implement/SKILL.md`, which named "the test-first cadence". Left standing, each with why: `agents/crafter.md` step 1's word "test-first" and every citation of the section by its heading, since the heading stays (`frame/plan.md` *Alternatives considered*, the row on keeping it); `agents/crafter.md` *The broad gate is not yours, and its label is* and `skills/verify/orchestration.md` *That comparison is reactive*, which run a file at the base by rule 22 and are no case shown red; `skills/implement/fix-pass.md` *A case that holds the fix of a race opens the race's window*, whose case seen red against the code before the fix `agentic red` now runs; `agents/inspector.md` *A `seen red` is re-run against the code before the change*, which `frame/plan.md` *Overlap with the release* leaves to #1925; contract rule 22's `<paths>` clause "so a new case's file stays at HEAD", which still describes a run of rule 22's forms; `docs/running/the-agent-set.md`'s paragraph on rule 22, whose fact holds; and `CONTRIBUTING.md` *What a change to a gate must carry*, whose "A test seen red" asks a contributor of a gate change for a red and orders the test first for that person, not for a builder.

**The rule's case and its `check:` line.** `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* now ends its first paragraph with `check: tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/skills/test_revert_check.py`. Contract rule 15 carries none, since `skills/settle/rule-changes.md` *A rule has one shape* bars a check line from a file every spawn preloads; the case that holds it stands in the same behaviour file.

**Each new case shown red, as the command typed and the last line it printed.** The text cases, against the texts at `4abb1e55e`, in this worktree:

```
bin/agentic red --from 4abb1e55e --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k rule_15_names_the_commands" skills/agent-contract/SKILL.md
agentic red: red (exit 1 with the paths as 4abb1e55e holds them, exit 0 at HEAD 6f0420cfc; 0 of 1 paths did not stand at 4abb1e55e, and 0 files of HEAD's were taken out; 1.2s)
```

```
bin/agentic red --from 4abb1e55e --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k condition_2_of_verify_names_the_commands" skills/verify/SKILL.md
agentic red: red (exit 1 with the paths as 4abb1e55e holds them, exit 0 at HEAD 6f0420cfc; 0 of 1 paths did not stand at 4abb1e55e, and 0 files of HEAD's were taken out; 1.0s)
```

```
bin/agentic red --from 4abb1e55e --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k builders_rule_names_agentic_red" skills/implement/SKILL.md
agentic red: red (exit 1 with the paths as 4abb1e55e holds them, exit 0 at HEAD 6f0420cfc; 0 of 1 paths did not stand at 4abb1e55e, and 0 files of HEAD's were taken out; 1.0s)
```

Each failed on its first assertion, the sentence that names `agentic red`. Each of the three also asserts an absence, `rule 22` in rule 15, `contract rule 22` in condition 2 and `its case first` in section 2, which the old text also fails, so each absence was shown red alone by a mutant that puts its words back with the presence assertions holding, its failing line read as that assertion:

```
bin/agentic mutate skills/agent-contract/SKILL.md --replace "sentence it pins deleted. A case" "sentence it pins deleted, as rule 22 states. A case" --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k rule_15_names_the_commands"
red: the cases failed against the mutation (exit 1) (0.7s)
```

```
bin/agentic mutate skills/verify/SKILL.md --replace "pre-change code, is shown red the way contract rule 15 states" "pre-change code, is shown red the way contract rule 22 states" --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k condition_2_of_verify_names_the_commands"
red: the cases failed against the mutation (exit 1) (0.6s)
```

```
bin/agentic mutate skills/implement/SKILL.md --replace "and the code is written first is the builder's. A case" "and the code is written first is the builder's: its case first. A case" --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k builders_rule_names_agentic_red"
red: the cases failed against the mutation (exit 1) (0.6s)
```

The subcommand's cases, against `agentic.py` at `4abb1e55e`, whose `TOOLS` held no `red`:

```
bin/agentic red --from 4abb1e55e --tests "bin/test tests/skills/test_agentic.py -q -p no:xdist -k test_accepts_each_tool_and_hands_its_script_every_argument" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as 4abb1e55e holds them, exit 0 at HEAD 6f0420cfc; 0 of 1 paths did not stand at 4abb1e55e, and 0 files of HEAD's were taken out; 1.7s)
```

```
bin/agentic red --from 4abb1e55e --tests "bin/test tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist -k test_every_shipped_command_is_classified" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as 4abb1e55e holds them, exit 0 at HEAD 6f0420cfc; 0 of 1 paths did not stand at 4abb1e55e, and 0 files of HEAD's were taken out; 1.1s)
```

The entry `tests/skills/test_revert_check.py#shared` of `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py#LISTS_A_FIXTURE` was red before it was added, in the boundary run at `6f0420cfc`: `test_no_scope_in_the_suite_lists_paths_from_git_without_a_guard` failed on "the suite derives a path list from git in ['tests/skills/test_revert_check.py#shared'] that this case does not account for".

`tests/skills/test_revert_check.py` was written before `revert_check.py` stood, and its first run failed at collection, `FileNotFoundError` for the module, which shows nothing of any one case. What its cases hold is shown by the mutation run below.

**Mutation of `revert_check.py`, at `6f0420cfc`.** Twenty-four mutants, one at each decision point of `planned`, `held`, `_clear`, `_write_commit`, `_put_back`, `red_run`, `_runs`, `_verdict_line` and `main`, and at `EXIT`. The command, from a script under the scratch directory, typed as `sh <scratch>/mutate.sh`, ran:

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace '    if not gitcmd.is_ancestor(top, full, head):' '    if False:' ... --replace 'f"--source={plan.commit}", "--worktree"' '"--source=HEAD", "--worktree"' --tests "bin/test tests/skills/test_revert_check.py -q -x -p no:xdist"
agentic mutate: 24 mutants, 24 red, 0 SURVIVED, 0 with no verdict (173.5s)
```

Each red was `exit 1`. The first run of the same batch, without `-p no:xdist`, read every red as `exit 2`, pytest-xdist's interrupt under `-x`, which says nothing of which case failed, so the batch was run again without it. Three cases were added after the module, each for a decision point no case held: the bytecode clear (`Test_red_run.test_accepts_bytecode_of_heads_source_and_runs_the_commits`), the check after the restore (`Test_main.test_refuses_a_restore_that_did_not_land_and_keeps_the_marker`) and the run at HEAD past its bound (`Test_main.test_refuses_a_run_at_head_past_its_timeout_and_writes_nothing`). Mutants 12, 16 and 14 of the batch above break those three points, and each was run again alone, its `FAILED` line naming that case:

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace '        if rel.endswith(".py"):' '        if False:' --tests "bin/test tests/skills/test_revert_check.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (19.5s)
FAILED tests/skills/test_revert_check.py::Test_red_run::test_accepts_bytecode_of_heads_source_and_runs_the_commits
```

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace '    if left or problems:' '    if problems:' --tests "bin/test tests/skills/test_revert_check.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (26.9s)
FAILED tests/skills/test_revert_check.py::Test_main::test_refuses_a_restore_that_did_not_land_and_keeps_the_marker
```

```
bin/agentic mutate skills/verify/scripts/revert_check.py --replace '    if verdict != mutation_check.SURVIVED:' '    if False:' --tests "bin/test tests/skills/test_revert_check.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (22.3s)
FAILED tests/skills/test_revert_check.py::Test_main::test_refuses_a_run_at_head_past_its_timeout_and_writes_nothing
```

The verdict is the first line each printed and the `FAILED` line is read from the output below it.

**The real path, the *Verified by* cell's run.** In a clone of this repository under the scratch directory, made by `git clone --no-local`, checked out detached at `632eb4cc3`, with the worktree's `.venv` copied in by `cp -R` as contract rule 22 states. `632eb4cc3` changed `lib/routing.py` and added `tests/lib/test_routing.py::Test_current_branch::test_accepts_the_branch_beside_a_tag_of_the_same_name` (`git show --stat 632eb4cc3`). `tests/requirements.txt` is the same there and at this branch's HEAD (`git diff --quiet 632eb4cc3 HEAD -- tests/requirements.txt`, exit 0). The clone's `bin/agentic` at that commit has no `red`, so the command is this branch's, run from the clone:

```
<worktree>/bin/agentic red --from 632eb4cc3~1 --tests "bin/test tests/lib/test_routing.py -q -p no:xdist -k test_accepts_the_branch_beside_a_tag_of_the_same_name" lib/routing.py
agentic red: red (exit 1 with the paths as 6aaa9946 holds them, exit 0 at HEAD 632eb4cc; 0 of 1 paths did not stand at 6aaa9946, and 0 files of HEAD's were taken out; 3.6s)
```

It exited 0. The failing line above the verdict is the defect the commit fixed, `assert 'heads/feat/the-work' == 'feat/the-work'`. After it, `git status --porcelain` in the clone printed nothing and the clone's `.git/agentic-red.json` did not exist.

**The phase boundary set, at `aa79c8d52`.** The *Verified by* cell's commands, and under the same suite each other test file that reads a path the phase changed, found by `grep -rlE` over `tests` for the changed paths' names outside `tests/text` and `tests/behaviour`:

```
bin/test tests/skills/test_revert_check.py tests/skills/test_agentic.py tests/e2e/teammate/test_teammate_flow.py tests/hooks/test_edit_leaves_copies.py tests/lib/test_config.py tests/lib/test_gaps.py tests/lib/test_gitcmd.py tests/skills/test_gate_key.py tests/skills/test_mutation_check.py tests/skills/test_passages.py tests/skills/test_session_cost.py -q
1227 passed, 1 skipped in 22.52s
```

```
bin/test tests/text tests/behaviour -q
1201 passed, 24 skipped, 1 warning in 20.33s
```

That run read this record's `gaps.md` on disk before its commit. `uvx ruff check` and `uvx ruff format --check` passed on each Python file the phase touched.

**For phase 3 and the next builder.** `agentic red` stands at `bin/agentic red`, and its module docstring is the one place that states its refusals, its marker and its limits. A case whose code reads git through the tracked files sees HEAD's under it, as under contract rule 22's first way.
