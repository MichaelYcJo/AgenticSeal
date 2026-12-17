# Phase 1: 1797483812-the-writers-take-the-aicd-spellings

## What this phase found

The frame holds against the tree as phase 1 reads it, with the departures and fills below.

**Departure: the keep file grew by 15 lines.** *Scope* items 1 to 3 write lines of the kinds `frame/design.md` G15 keeps: the graders' and the generator's patterns for both openers (`evals/scripts/behaviour.py`, `evals/scripts/rule_cases.py` and the seven grader files under `evals/behaviour/`), the form's definition in `docs/forms/the-round-record.md`, the two sentences of `docs/checks/the-pull-request-check.md` and the row of `docs/method/iadd.md` that state a reader takes both fences, and the opening sentence of `lib/fields.py`. Each is written into `frame/keep-4.txt` in this phase's commit, as `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* asks. Phase 4's search prints no `>` line and one `<` line, the row of `docs/running/what-a-script-gates.md` that still names `IADD-Routing`, which phase 2 rewrites. The row of `docs/method/iadd.md` carries the old path in the keep file, and phase 4 changes the path in both places when it moves the document.

**Departure: reader statements keep the order they had.** `lib/fields.py#INFOS`, `lib/fields.py#OPENERS`, the sentence of its docstring naming the info strings, `lib/fields.py#NEAR` and the matching sentences of `docs/running/what-a-script-gates.md` and `skills/implement/scripts/close_blocks.py` still name `iadd` before `aicd`. G2's table keeps those lines, and a reorder would have rewritten each into the keep file for no reader's gain. H2 asks that a message stating the openers name both, which they do.

**Gap filled: `skills/implement/scripts/close_blocks.py` and `docs/method/iadd.md` row of the form.** G2 lists the first under the form's name and the second under *Scope* item 8, and phase 1's search for `iadd` block printed both. The build renamed the form in the first, and in the second row, in place, though the document moves in phase 4. The reader is the proofer at the round.

**Left to the build, the places outside the policy root.** The row of `frame/plan.md` *Alternatives considered* about a test's name, docstring or comment under `tests/` is taken as follows. These comments and docstrings name the form as "the `aicd` block" now: `tests/lib/test_fields.py` (module docstring), `tests/lib/test_blocks.py`, `tests/skills/test_chain_check.py` (module docstring), `tests/skills/test_pr_body.py`, `tests/github/test_finding_counts.py`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, `tests/text/test_a_record_carries_no_comment.py`, `tests/text/test_the_record_is_written_in_words.py`, and the fact `tests/text/test_review_axes.py` asks `skills/code-review/SKILL.md` to hold. A docstring that describes a fixture written in the old opener keeps `iadd`: `tests/conftest.py#iadd_block`, the `block` helper of `tests/skills/test_close_blocks.py`, `tests/skills/test_checks_release.py`, and the reader cases of `tests/lib/test_fields.py` that tell the two openers apart. The reader is the proofer at the round.

**Cases written, and which of them are red against the old code.** The cases that pin what a command or a template writes, or what a message and a grader say, are red at `4a14bf82` (the `seen red` claims below). Two kinds stay green there by design, since they pin a reading step 1 already held and S3 and S7 keep: the `iadd` parameter of the grader cases in `tests/evals/test_rule_cases.py`, and `tests/skills/test_chain_check.py::Test_round_of::test_reads_a_close_block_of_one_opener_under_a_finding_block_of_the_other`. The rehearsal case of `tests/lib/test_fields.py` that rewrote `INFO` to `aicd` now rewrites it back to `iadd` and asserts that `INFOS` and `OPENERS` keep both, which pins the writer's one statement standing apart from the reader's.

**The eval baseline.** The graders under `evals/behaviour/` were regenerated with `python3 evals/scripts/rule_cases.py`, which touched the seven files above and no other. The scaffolds' fixture records and markers are as they were (*Scope* items 11 and 12). No agent ran against the changed graders, so the new baseline `frame/plan.md` *Operational impact* names is not taken (`gaps.md`).

**Seen red.** Each command ran in this worktree at `019cc597` and put the paths back from HEAD.

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/lib/test_fields.py -q -p no:cacheprovider -k 'templates_open or names_it_the_aicd or accepts_pairs_and_writes'" lib/fields.py templates/records/sdd-round.md templates/records/sdd-inspection.md
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 019cc597; 0 of 3 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 5.4s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/evals/test_rule_cases.py -q -p no:cacheprovider -k 'either_opener'" evals/scripts/behaviour.py evals/scripts/rule_cases.py evals/behaviour
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 019cc597; 0 of 3 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 5.6s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/skills/test_close_blocks.py tests/skills/test_gate_file.py tests/skills/test_checks_release.py -q -p no:cacheprovider -k 'Test_place or Test_write or Test__plugin_line or aicd'" lib/fields.py skills/implement/scripts/close_blocks.py skills/verify/scripts/gate_file.py skills/code-review/scripts/checks_release.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 019cc597; 0 of 4 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 6.1s)
```

**Mutation.** The unit this phase adds behaviour to is `lib/fields.py`'s writer statement and the two grader patterns. The first call broke the writer's `INFO`, then each of the reader's two tuples (the phase's seam between a block a command writes and the reader), under the cases of `tests/lib/test_fields.py`, `tests/skills/test_close_blocks.py` and `tests/skills/test_gate_file.py`. The second broke each alternative of the two patterns of `evals/scripts/rule_cases.py` (the `shape-kind` pattern, the `shape-verdict` pattern) under `tests/evals/test_rule_cases.py`. The third broke the pattern of `evals/scripts/behaviour.py#FINDINGS_SHAPE` the same way. A fourth broke the `shape-verdict.md` grader of `rule-inspector-cleared`, the generated file, which `tests/behaviour/test_evals_layout.py::test_the_inspector_cases_are_the_generators_output` and `test_every_inspector_case_grades_the_inspection` fail on. A fifth changed the template's verdict block to `iadd`, which `tests/skills/test_chain_check.py::test_the_template_is_the_record_the_check_reads` fails on. No mutant survived.

```
bin/agentic mutate lib/fields.py --replace 'INFO = "aicd"' 'INFO = "iadd"' --replace 'OPENERS = (FENCE + "iadd", FENCE + "aicd")' 'OPENERS = (FENCE + "iadd",)' --replace 'INFOS = ("iadd", "aicd")' 'INFOS = ("iadd",)' --tests "bin/test tests/lib/test_fields.py tests/skills/test_close_blocks.py tests/skills/test_gate_file.py -q -x -p no:cacheprovider" --out <scratch>/mut-fields
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (18.4s)
```

```
bin/agentic mutate evals/scripts/rule_cases.py --replace 'rf"^{FENCE}(?:aicd|iadd)\n' 'rf"^{FENCE}iadd\n' --replace 'r"(?:aicd|iadd)\n(?:[^`\n][^\n]*\n)*?Verdict: "' 'r"iadd\n(?:[^`\n][^\n]*\n)*?Verdict: "' --replace 'rf"^{FENCE}(?:aicd|iadd)\n' 'rf"^{FENCE}aicd\n' --tests "bin/test tests/evals/test_rule_cases.py -q -x -p no:cacheprovider" --out <scratch>/mut-rc
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (35.9s)
```

```
bin/agentic mutate evals/scripts/behaviour.py --replace 'r"(?:aicd|iadd)\nseverity: \S"' 'r"iadd\nseverity: \S"' --replace 'r"(?:aicd|iadd)\nseverity: \S"' 'r"aicd\nseverity: \S"' --tests "bin/test tests/evals/test_rule_cases.py tests/evals/test_behaviour.py -q -x -p no:cacheprovider" --out <scratch>/mut-b
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (26.6s)
```

**Seams broken.** The seams this diff touches are the writer to the reader (`lib/fields.py#assemble` to `chain_check.py` and `gate_file.py`), the template to the check (`templates/records/sdd-round.md` to `chain_check.py#round_of`), and the generator to its graders (`evals/scripts/rule_cases.py` to `evals/behaviour/`). The first call above breaks the first, the fifth mutant above the second and the fourth the third. Each went red on a case that stood at HEAD, so no case was kept or written for a surviving break.

**The run on the real path** (S1, S3), in a scratch clone of the branch at `019cc597` under `<scratch>/phase-1/clone`, where `<scratch>` is this phase's scratch directory. A work item holding a round record of `iadd` blocks and one open finding was committed, and `python3 skills/code-review/scripts/chain_check.py --baseline 4a14bf82 --worktree` ran before and after the close. The commit the close block names is the one that changed the path the finding locates.

```
python3 skills/code-review/scripts/chain_check.py --baseline 4a14bf82 --worktree
exit 0 before; 12 lines
bin/agentic close agentory/threads/1797500000-probe-item/trail/rounds/round-1.md <scratch>/phase-1/closes.md
agentic close: placed 1 close block in agentory/threads/1797500000-probe-item/trail/rounds/round-1.md
python3 skills/code-review/scripts/chain_check.py --baseline 4a14bf82 --worktree
exit 0 after; 12 lines
```

The block `agentic close` appended opens with three backticks and `aicd`, under the round record's `iadd` finding block. Of the 12 lines the check printed, one differs: the finding's line said "no close block, so the finding is open" before and "reads `verdict: fixed 019cc597` ... a verifying round is owed" after. The check read the mixed record and exited as before.

**The suites run.** At `9e320e34`, `bin/test` over the files of the plan's *Verified by* cell and over each test file `git grep -l -F -e <path> -- tests` lists for a file the phase changed, the documents among them: 1 failed, 5051 passed, 23 skipped. The failure was `tests/text/test_review_axes.py::test_a_difference_in_the_records_alone_is_a_nit`, which asked `skills/code-review/SKILL.md` for "no `iadd` block", a sentence this phase rewrote to the `aicd` block. The case was rewritten, and the files this last pass changed (`tests/text/test_review_axes.py`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, `tests/github/test_finding_counts.py`, `tests/lib/test_blocks.py`, `tests/lib/test_fields.py`, `tests/skills/test_pr_body.py`, `tests/text/test_a_record_carries_no_comment.py`, `tests/text/test_the_record_is_written_in_words.py`, `tests/behaviour/test_docs_line_wrap.py`) ran again: 663 passed. The `Fast checks` command ran once over the tree and exited 0. The runs were on macOS only.
