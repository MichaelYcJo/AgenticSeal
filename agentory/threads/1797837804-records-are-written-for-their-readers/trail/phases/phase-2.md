# Phase 2: 1797837804-records-are-written-for-their-readers

## What this phase found

Departures from the frame: none in *Scope* item 9 or in H4 and H5. Q1 was answered "remove both", so `--draft` and the operation reader go from the settle and `rule_changes.py` stays for phase 3.

Decisions, each judged against `frame/design.md` *Scope* item 9 and H4 and H5:

- The new module is `skills/settle/scripts/changed_sections.py`. It holds the heading reading (`headings`, `letters`, `section_lines`, `heading_of`), the reading of what a commit changed (`changed_documents`, `changed_lines`, `commit_places`, `item_commits`, `read`) and the order (`overlapping`, `group`, `order`, `merge_order`, `unordered`). `settle.py` loads only it; `rule_changes.py` keeps `headings`, `letters` and `section_lines` as delegates to it, because `chain_check.py`, `close_blocks.py` and `rules.py` still call them (H5).
- `gate_records.py#reading` is a small function of the arm's own, in place of `settle.py#reading`, which went with the operation reader. Grounds: the arm that names a rule change the tree does not hold stays until phase 3, and H5 forbids `settle.py` to load `rule_changes.py`. Its message tail `WOULD_WRITE` now reads "the build did not write it into the policy root", since the dry run no longer writes anything; `Test_rule_changes` holds both.
- A work item's commits are the non-merge commits that add a file inside its directory or carry a routing trailer naming it (A7); in local mode its pull request's merge commit against its first parent. A commit git cannot read is named with git's message, once, at the first work item that holds it, and the others are read (S10).
- `ruff.toml` names `changed_sections.py` and `no_item_commits.py` at `py39`, since the settle's scripts run before any floor is checked and `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` asks for it. `zip(..., strict=False)` became a plain `zip` for that floor.
- `run_git` of the two settle test modules moved to `tests/conftest.py`, since `agentic layout --check tests` refuses a function defined byte-identically in two modules.

Gaps of the frame filled: where the units that other readers still call land (*left to the build*): `headings`, `letters` and `section_lines` live in `changed_sections.py` and `rule_changes.py` delegates; `reading` lives in `gate_records.py`. Both go with phase 3's removals.

Further places re-pointed beyond *Scope*: `skills/settle/local-mode.md`, `skills/settle/rule-changes.md` (the `same text:` sentence), `skills/code-review/merge-round.md`, `docs/checks/the-fold.md` (its settle paragraph and its `check:` line), `docs/releasing/release-checklist.md`, `docs/running/what-a-script-gates.md` (the settle row), `agentory/README.md` and `templates/setup/agentory-README.md` (kept equal), `skills/implement/scripts/agentic.py`, `lib/gitcmd.py`, `lib/tables.py`, and the argparse description of `settle.py`. `skills/settle/draft.md` is deleted.

Cases removed or moved (the *left to the build* row of further cases): `Test_section_lines` and `Test_group` of `tests/skills/test_rule_changes.py` moved to `tests/skills/test_changed_sections.py`, with the order cases, as the design's sort asked. Removed with their units: `Test_same_text`, `Test_apply_op` and the cell fixtures of `test_rule_changes.py`; in `test_settle.py` the cases of `--draft`, of the `same text:` line, of the no-change block, of the near heading and `Test_show`. Re-pointed: the two cases of `tests/text/test_settle_reads_before_it_removes.py` that pinned the old step 4 sentences (`test_step_4_keeps_what_each_design_of_a_group_adds`, `test_step_4_reads_each_section_before_it_writes_it`), and `tests/behaviour/test_docs_line_wrap.py`'s list. Added: `test_step_5_opens_the_rule_changes_of_each_design_listed_to_read_whole`, 50 cases of `tests/skills/test_changed_sections.py`, and in `test_settle.py` the cases of S1, S2, S4 to S7, S9, S10 and S11 (`test_refuses_the_removed_draft_option_with_the_parsers_message`, `test_a_commit_git_cannot_read_is_named_and_the_run_goes_on`).

S12 (a refused check line) is not this phase's, since the design places it with `rules.py` in phase 3.

The real path, S13, taken by the builder in this worktree after the last commit `1a17f9aad`:

```
bin/agentic settle --released-at release/next
```

It exited 0 in 4.4 s; its second line is `20 groups, 2 to read whole; 40 open rows in 15 records`, the group `place: docs/running/the-run.md section `The run`, at docs/running/the-run.md:6-198` stands in it, and its last line is `sections and closes the rows; `agentic settle --apply` removes.` (after `Nothing was written and nothing was removed. The settling session writes the`).

Mutation runs, each after a commit and each restored by `agentic mutate`'s copy. The first call, 18 mutants of `changed_sections.py` over `tests/skills/test_changed_sections.py` and `test_settle.py`:

```
agentic mutate skills/settle/scripts/changed_sections.py --replace <18 pairs> --tests "bin/test tests/skills/test_changed_sections.py tests/skills/test_settle.py -x -q -p no:cacheprovider -n0" --out <scratch>/mutants-cs
agentic mutate: 18 mutants, 14 red, 4 SURVIVED, 0 with no verdict (177.9s)
```

Of the four that survived, `parents[1]` to `parents[-1]` is equivalent for the two-parent merges the module reads. The other three were the one-line count of a hunk's new side, the file named as the work item, and `--root`; the cases `test_accepts_a_line_put_in_with_no_line_taken_out`, `test_refuses_a_file_that_is_named_as_the_work_item_and_is_no_directory` and `test_accepts_the_places_of_a_root_commit` were written and run against those three:

```
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (11.5s)
```

The seam of `settle.py` over `changed_sections.py` (`timeline`, `place_line`, the plain and unread lists), seven mutants over `tests/skills/test_settle.py`:

```
agentic mutate: 7 mutants, 6 red, 1 SURVIVED, 0 with no verdict (62.0s)
```

The survivor, `"unread": reading.unread` to `[]`, had no case at the dry run; `test_a_commit_git_cannot_read_is_named_and_the_run_goes_on` was added and fails against it (`1 failed, 199 deselected`). The seam of `gate_records.py#reading` over `test_gate_records.py`: `agentic mutate: 2 mutants, 2 red, 0 SURVIVED`.

The cases of S11 and the text cases of step 4 and step 5 were not shown red against `841c2d3ca` by `agentic red`; they pin sentences and an argparse refusal that the mutation runs above do not reach, and the removal of `--draft` is what makes S11 pass.

Suites run by the phase: `bin/test tests/text tests/behaviour tests/evals tests/lib tests/skills -q -p no:cacheprovider --no-header -rf` printed `8369 passed, 28 skipped, 1 warning in 167.14s`, run over the tree after the last commit. Before it the same command had failed on 19 cases and then 1 (the floor case of `ruff.toml`); each was repaired in the commit `d70e80e6d`.

Fast checks, once over the tree after those runs: `uvx ruff check .` printed `All checks passed!`; `uvx ruff format --check .` printed `348 files already formatted`; `bin/agentic layout --check tests` printed `0 refused`; `bin/agentic rules --check` printed `all 235 check lines in 83 rule files hold`.

The settle after the release applies the procedure first; its row is in `gaps.md` under a later act. The broad gate and the typecheck are not run here, and the row phase 1 wrote names the orchestrator.
