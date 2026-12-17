# Phase 1: 1797483780-ci-reads-the-bases-changes-as-the-branchs

## What this phase found

The frame held as written. `frame/plan.md` *Judgments of the run* held one row when the build began, the reading of the frame against the issue, and no correction row. The build wrote *Scope* items 1 to 6 with H1 and H2. The `add` and both `change` operations of `## Rule changes` went into their documents as the design states them, with the `add` placed after the section's own text and its `check:` line.

**Where the case of row S3 stands.** `bin/agentic layout --check tests` refused a class `Test_the_check_runs_at_the_head` in `tests/skills/test_chain_check.py`, because a class there names a top-level definition of `skills/code-review/scripts/chain_check.py`. The case runs the check through `main`, so it is a method of `Test_main`, and it carries H2's marker on the method. Its helpers `at_checkout`, `CHECKOUTS`, `HEAD_REF`, `BASES_LONG` and `MOVED` stand before `words_of`. The case calls `answered`, as the other cases of a declared work item in that file do, so `follows` answers that nothing follows the closing records and the records are read from disk. The arms the case is about, the file length arm and the rule changes arm, read git and the disk as in CI, and the case asserts the run exits 0 with no line of either arm at the head.

**Gap of the frame filled.** The frame names the cases of rows S1 and S2 as "a case that reads the file through `tests/workflows.py`" and names no file. They stand in `tests/text/test_ci_gives_the_checks_what_they_need.py`, the group of cases that read a workflow's checkout and the template's settings, as one case parametrized over both files. Its module docstring now counts five workflow settings and gains a paragraph, **Which commit the check reads.**, which cites the rule and does not restate it.

**Choice from the `left to the build` row on further places outside the policy root.** The build took G12's list as the places to change and ran no wider search. After the edits, `git grep -n -i -E "merge ref|the CI merge|checkout CI makes|CI checks out|merge commit CI|GitHub's merge|merged into the base|head already merged|checks out GitHub|checkout of a pull request|merge commit the check" -- . ':(exclude)agentory/threads' ':(exclude)docs/experiments'` printed, outside the lines this phase wrote, only the places G12 keeps. A sentence that states the checkout in words that search does not use was not looked for, and the proofer of the round reads for it.

**Seen red, against the workflows before the change.** The commit was made first. The S3 cases failed on the file length arm's line `bases_long.txt:0  5 lines, past the `limit` of 4 that `File length` sets` and the rule changes arm's refusal of the design's `check:` line, `tests/test_moved.py does not exist`. The S1 and S2 cases failed on the checkout's `with:`, which held `fetch-depth` alone.

```
bin/agentic red --from af0925e2 --tests "bin/test tests/skills/test_chain_check.py tests/text/test_ci_gives_the_checks_what_they_need.py -q -p no:xdist -k 'test_a_base_change_after_the_gate_run_refuses_no_branch or test_the_check_checks_out_the_pull_requests_head_commit'" templates/setup/hygiene.yml .github/workflows/hygiene.yml
agentic red: red (exit 1 with the paths as af0925e2 holds them, exit 0 at HEAD 7adee5c0; 0 of 2 paths did not stand at af0925e2, and 0 files of HEAD's were taken out; 15.4s)
```

**Mutation of the seam the change touches.** The seam is each workflow's checkout step and the check that runs at the commit it takes. Two mutants per file: the `ref:` line taken out, and the `ref:` naming `${{ github.sha }}`. The S1 or S2 case of the file failed first on each, under `-x`.

```
bin/agentic mutate templates/setup/hygiene.yml --replace '          ref: ${{ github.event.pull_request.head.sha }}\n' '' --replace 'ref: ${{ github.event.pull_request.head.sha }}' 'ref: ${{ github.sha }}' --tests "bin/test tests/skills/test_chain_check.py tests/text/test_ci_gives_the_checks_what_they_need.py -p no:xdist -x -q -k '...'" --out "<scratch>/mutants-template"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (6.8s)
```

```
bin/agentic mutate .github/workflows/hygiene.yml --replace '          ref: ${{ github.event.pull_request.head.sha }}\n' '' --replace 'ref: ${{ github.event.pull_request.head.sha }}' 'ref: ${{ github.sha }}' --tests "bin/test tests/skills/test_chain_check.py tests/text/test_ci_gives_the_checks_what_they_need.py -p no:xdist -x -q -k '...'" --out "<scratch>/mutants-repo"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (9.5s)
```

**The suite commands.** One suite, `tests/run_tests.py` through `bin/test`. The set is the test files the phase changed and each test file that `git grep -l -F <path> -- tests` lists for a file the phase changed, with `tests/behaviour/test_this_repository_passes_its_own_checks.py`.

```
bin/test tests/behaviour/test_a_body_naming_two_issues_claims_one.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_first_setup_asks_once.py tests/behaviour/test_release_hygiene.py tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_release_check_watches_what_ships.py tests/behaviour/test_waiver_decided_at_start.py tests/e2e/teammate/test_teammate_flow.py tests/github/test_issue_claims_check.py tests/github/test_release_completeness_check.py tests/hooks/test_ask_under_automation.py tests/lib/test_closing.py tests/lib/test_screenshots.py tests/skills/test_agentic.py tests/skills/test_broad_gate.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_pr_merge.py tests/skills/test_run_path.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py tests/text/test_a_release_milestone_names_the_release.py tests/text/test_a_run_that_failed_only_at_the_base_is_read.py tests/text/test_broad_gate_rule.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/text/test_every_agent_reads_the_contract.py tests/text/test_review_axes.py tests/text/test_the_person_is_told_where_each_issue_stands.py tests/text/test_the_release_check_runs_from_its_step.py tests/text/test_the_rules_have_one_owner.py tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_this_repository_passes_its_own_checks.py -q
2304 passed, 23 skipped in 71.87s (0:01:11)
```

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 227 check lines in 76 rule files hold.
```
