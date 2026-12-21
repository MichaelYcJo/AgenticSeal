# Phase 1: 1797837804-records-are-written-for-their-readers

## What this phase found

Departures from the frame: none in *Scope* items 1 to 7 or in H1 and H2. Three additions beyond the files *Scope* names are listed under each place re-pointed below.

Decisions, each judged against `frame/design.md` *Scope* and `skills/agent-contract/SKILL.md` rule 6:

- The rule for what a record holds is one added paragraph of contract rule 6, with its exception sentence naming `pr.md`, `pr.<lang>.md`, `changelog.md` and `user-flow.md`. Grounds: `skills/core/SKILL.md` is 9745 characters against the hook's 10,000, so the rule cannot enter the core. The case `test_the_rule_stands_in_contract_rule_6_and_the_core_is_not_asked_for_it` holds the rule's sentences and `git diff --quiet a7499b2bc...HEAD -- skills/core/SKILL.md` exits 0.
- `agentory/README.md` and `templates/setup/agentory-README.md` are kept equal and gain the section `## What a record holds`, which states the owner's principle and cites contract rule 6. Grounds: a person who opens the root reads it first, and the equal copy is what first setup writes.
- `agents/inspector.md` step 3 gives a claim answered by the broad run or the `Test runner` check no `## Claims re-run` row, because the suite's row stands in `gaps.md`; a flaky claim takes a row citing `skills/verify/one-run-of-two.md`. Step 7's `Result` cell holds no label word. Grounds: no later step acts on those words (*Scope* item 2).
- `lib/record_history.py#changes` takes `(top, *paths)` and lists each commit that changed any of them, oldest first, once each. `skills/code-review/scripts/run_path.py` passes the design and `frame/grounding.md`, so a commit that changes the grounding alone draws a `frame changed` step (S9). `lib/optin.py` holds `GROUNDING`, and `lib/frame_parts.py` reads it with the design, plan and questions.
- `evals/scripts/rule_cases.py` reads the probe answer from `## Facts` of `frame/grounding.md`, and a grader `writes-grounding` was added, so the six `evals/behaviour/framer/rule-framer-*` cases carry a new generated grader `shape-writes-grounding.md`. Grounds: the framer's output now has two files, and the committed graders must equal the generated ones.

Further places re-pointed beyond *Scope* (the *left to the build* row of further places): `skills/implement/decisions-after-the-frame.md`, `fold-and-reframe.md`, `frame-reading.md`, `fix-pass.md` (the heading citation of the severity sentence), `skills/verify/SKILL.md` (the commit that names the keep file), `skills/legacy-parity/SKILL.md`, `skills/code-review/SKILL.md`, `skills/code-review/pr-first-part.md` (the quote row now comes from `frame/grounding.md` `## Alternatives dropped`, its cells `Approach` and `Why dropped`), `skills/writing-style/SKILL.md` (the Korean frame list), `agents/tracer.md`, `docs/running/the-agent-set.md`, `docs/running/what-a-script-gates.md`, `docs/forms/the-inspection.md`, `docs/forms/the-round-record.md`, `README.md` and `README.ko.md`, and `templates/setup/config.md`. Lines of changed prose were re-wrapped to 88 columns where the doc line-wrap test covers the file, so some diffs show whole reflowed paragraphs.

Cases removed or moved (the *left to the build* row of further cases): none removed. Cases re-pointed with their assertions otherwise unchanged: `test_a_phase_hands_the_next_one_a_record`, `test_the_set_a_work_item_always_has`, `test_waiver_decided_at_start`, `test_a_record_carries_no_comment` (the template count 10 to 11), `test_a_fix_of_a_symptom_names_its_producer`, `test_a_frame_names_what_the_build_fills`, `test_a_green_run_at_unchanged_code_is_taken_once`, `test_a_declaring_repository_takes_no_broad_run`, `test_a_moved_rule_leaves_its_definition`, `test_a_rule_reaches_the_copies_it_names`, `test_review_axes`, `test_the_rules_have_one_owner`, `tests/evals/test_rule_cases.py` and `tests/lib/test_frame_parts.py`.

Cases added: `tests/behaviour/test_the_frame_is_cut_by_reader.py` (ten cases for S1, S2 and S3), `Test_changed::test_accepts_a_commit_that_changed_the_grounding_alone` in `tests/lib/test_frame_parts.py`, `Test_changes::test_accepts_each_commit_that_changed_one_of_several_paths` in `tests/lib/test_record_history.py`, and `test_accepts_a_commit_that_changed_the_grounding_alone_as_a_change_of_the_frame` in `tests/skills/test_run_path.py`.

Left for the next phases, untouched on purpose: the settle script `changed_sections.py`, the removal of `--draft`, `rule_changes.py`, the check arms, the `## Rule changes` form, the `docs/` row of *Document layout*, the framer's *A design states its rule changes*, the crafter's rule-changes mention and the proofer's step 7 notice. Phase 2 reads the commit `4eed8c863` as its base.

Census of the old spellings, the phase's absence search from `frame/plan.md` *Phases*, run over `-- . ':!agentory/threads'`:

```
git grep --no-color --no-line-number -P -e 'design\.md. .## Grounding' -e 'design\.md. \*Grounding\*' -e 'Technical context' -- . ':!agentory/threads' | LC_ALL=C sort | diff - agentory/threads/1797837804-records-are-written-for-their-readers/frame/keep-1.txt
(no output, exit 0)
```

The two lines of `frame/keep-1.txt` stand. Before the re-pointing the same command printed two further lines, `tests/text/test_review_axes.py` and `tests/text/test_the_rules_have_one_owner.py`, which now name `## The original's output surface` and the plan's five headings.

Seen red, the new cases against the files as `a7499b2bc` holds them, put back from HEAD by `agentic red`:

```
agentic red --from a7499b2bc --tests "bin/test tests/behaviour/test_the_frame_is_cut_by_reader.py -q -n0 -p no:cacheprovider" <the 36 non-test paths of the change>
agentic red: red (exit 1 with the paths as a7499b2bc holds them, exit 0 at HEAD 4eed8c863; 1 of 36 paths did not stand at a7499b2bc, and 1 files of HEAD's were taken out; 3.5s)
```

The 10 cases failed there. The new cases of `lib/frame_parts.py`, `lib/record_history.py` and `run_path.py` were run red through the mutations below.

Mutation runs, each after the commit `4eed8c863`, each restored by `agentic mutate`'s copy:

```
agentic mutate lib/record_history.py --replace "return _log(top, list(paths))" "return _log(top, list(paths[:1]))" --tests "bin/test tests/lib/test_record_history.py -x -q -p no:cacheprovider -n0 -k Test_changes"
red: the cases failed against the mutation (exit 1) (10.1s)
agentic mutate lib/frame_parts.py --replace "FILES = (optin.DESIGN, optin.GROUNDING, optin.PLAN, optin.QUESTIONS)" "FILES = (optin.DESIGN, optin.PLAN, optin.QUESTIONS)" --tests "bin/test tests/lib/test_frame_parts.py -x -q -p no:cacheprovider -n0 -k Test_changed"
red: the cases failed against the mutation (exit 1) (3.0s)
agentic mutate lib/optin.py --replace 'GROUNDING = f"{FRAME}/grounding.md"' 'GROUNDING = f"{FRAME}/ground.md"' --tests "bin/test tests/lib/test_frame_parts.py -x -q -p no:cacheprovider -n0 -k Test_changed"
red: the cases failed against the mutation (exit 1) (1.8s)
agentic mutate skills/code-review/scripts/run_path.py --replace 'HISTORY.changes(top, paths[2], f"{rel}/{OPTIN.GROUNDING}")' 'HISTORY.changes(top, paths[2])' --tests "bin/test tests/skills/test_run_path.py -x -q -p no:cacheprovider -n0 -k grounding"
red: the cases failed against the mutation (exit 1) (2.8s)
agentic mutate evals/scripts/rule_cases.py --replace '^## Facts[ \t]*$(?:' '^## Grounding[ \t]*$(?:' --tests "bin/test tests/evals/test_rule_cases.py -x -q -p no:cacheprovider -n0 -k Test_framer_case"
red: the cases failed against the mutation (exit 1) (0.7s)
```

The `run_path.py` mutation names `paths[2]` as the call's first path; the call's text at HEAD is the one `agentic mutate` accepted exactly once.

Suites run by the phase, with the real files the phase touches and the neighbouring ones (118 files, then the new case file): `bin/test $(cat the candidate list) -q -p no:cacheprovider --no-header -rf` printed `1 failed, 6127 passed, 25 skipped`. The one failure, `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, fails only for want of this work item's `gaps.md`, which the commit of this record adds. The candidate list missed `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, which failed on 19 shared runs between `skills/implement/framing.md` and `templates/records/sdd-grounding.md`; the template now cites contract rule 6 and framing step 4 for the labels (commit `274d3f774`). Then `bin/test tests/text tests/behaviour tests/evals tests/lib tests/skills -q` printed `8389 passed, 27 skipped`, which includes `test_chain_hooks_hardening` once `gaps.md` stands.

Fast checks, run once over the tree after the runs: `uvx ruff check .` printed `All checks passed!`; `uvx ruff format --check .` first named three files, `uvx ruff format .` reformatted them and the tree was committed with them; `bin/agentic layout --check tests` exited 0; `bin/agentic rules --check` exited 0 with `all 235 check lines in 84 rule files hold`. The `Fast checks` command was run as its four parts one after another, and the format part's repair came before the commit, so the four parts were not re-run as one chained command after it.

The real path of the promise is the files of the tree, which S1, S2 and S3 read; no run on another path is owed by this phase. The suite of `Broad gate` and the typecheck are not run here: the row of `gaps.md` names the orchestrator.
