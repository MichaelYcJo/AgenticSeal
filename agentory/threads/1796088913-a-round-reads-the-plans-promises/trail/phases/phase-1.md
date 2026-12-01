# Phase 1: 1796088913-a-round-reads-the-plans-promises

## What this phase found

**The frame holds against HEAD at `0dbbf085` for this phase.** `lib/fields.py` refused a `kind:` line as no field of a finding block, as G1 says. It reads a block's first line as the key that names its kind and holds the later lines to no order, as G3 says. `skills/code-review/scripts/pr_body.py#_round` copies each block whole through `chain_check.py#round_read`, as G4 says. Row 1 of `frame/plan.md` *Phases* gives this phase no run on the real path, and no promise of this phase is handed on. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Gap of the frame, filled: the names the reader gives the key and the six values.** H1 fixes the line's spelling and its six values. It names no constant for either, and phase 2's S6 case compares the values `skills/code-review/SKILL.md` names "with the module's own". The build took `lib/fields.py#KIND`, which reads `"kind:"` beside `SEVERITY` and the other keys, and `lib/fields.py#FINDING_KINDS`, a tuple of the six values in H1's order. The phase 2 crafter reads the result, through this record. Judged against the module's own convention for its keys and the design's H1.

**Decision: the template's finding block shows `kind: unforeseen defect`.** H1 puts the line second and names no value for the template. `unforeseen defect` is the kind a finding takes where no other applies, so it fits the template's other example lines, which name no frame. No reader breaks on the choice. Judged against H1.

**Decision: the docstring and comment the phase changed in a script.** *Scope* item 1 asks each docstring and message of a script that lists the lines of a finding block to list `kind:`. The comment above the kinds in `lib/fields.py` lists the keys that take any text, so it now says that `kind:` takes one of `FINDING_KINDS`, may be left out, and decides nothing. The refusal `lib/fields.py#NOT_A_FIELD` lists a kind's keys from the module, so it names `kind:` with no edit. `chain_check.py`'s module docstring and its comment on `Finding` list what the check reads, and it reads no `kind:` value (D3), so neither changed. The list came from `git grep -n -e 'evidence:' -e 'reopens' -- '*.py' ':!tests'`, which printed 15 lines outside `lib/fields.py`. That is a sample: a docstring that names the lines in other words escapes it, and the agents' texts are phase 2's (*Scope* item 8).

**Seen red.** At `0dbbf085`, before the reader changed, `bin/test tests/lib/test_fields.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py -q -p no:xdist -k "kind"` failed 16 cases and passed 8 (executed).

- S1, the six `test_accepts_a_kind_line_of_each_value_after_the_severity` cases, failed on `(found.refusals, found.notices) == ([], [])`: the reader refused the line as no field of a finding block.
- S1's `test_accepts_a_reviewed_branch_whose_finding_names_its_kind` failed on `code == 0`: the check printed the refusal at `round-1.md:13` and exited 1.
- S5's `test_accepts_a_finding_block_with_its_kind_line_copied_whole` failed: `chain_check.py` refused the record, so the body was not composed.
- H1's assertion added to `test_the_round_template_opens_each_block_with_its_kind_and_reads` and S2's cases failed at the name `fields.KIND`, which did not exist. That is not the guard they name. S3's case passed. Their red comes from the mutation runs below (contract rule 15).

**Mutation, at `b98adeaf`, one command each** (executed). Each failing line was read for the guard the case names.

| Break | Verdict | Cases that failed, and the line |
|---|---|---|
| `lib/fields.py`: the `kind:` shape `"\|".join(re.escape(value) for value in FINDING_KINDS)` replaced by `r".*"` | red | the six S2 cases of `test_refuses_a_kind_outside_the_six_naming_the_six`, each at line 174, where the block was read |
| `lib/fields.py`: the `kind:` count `AT_MOST_ONE` replaced by `ONE` | red | S3's `test_accepts_a_finding_block_with_no_kind_line_as_before`, refused at its opener for lacking the line |
| `lib/fields.py#_block`: `if key in got:` replaced by `if False:` | red | S2's `test_refuses_a_second_kind_line_at_its_line`, where the block was read with both lines |
| `lib/fields.py`: `KIND = "kind:"` replaced by `KIND = "kinds:"` | red | the six S1 reader cases, S1's chain check case and S5's body case |
| `lib/fields.py`: the value `"acted-on record"` replaced by `"acted on record"` | red | the S1 case for `acted-on record` alone |
| `lib/fields.py`: the refusal's last value, `` f" or `{FINDING_KINDS[-1]}`" ``, removed | red | the six S2 cases, each at line 183, where the sentence did not name `acted-on record` |
| `templates/records/sdd-round.md`: the line `kind: unforeseen defect` removed | red | the template case, at its `kind:` line, which read `location:` |

The `--tests` of each run was `bin/test <the module> -q -p no:xdist -k <the cases>`. The fourth run named the three changed test files.

**The phase-boundary set, at `b98adeaf` with the reader built** (executed). The three changed test files, and the test files that read `lib/fields.py`, `templates/records/sdd-round.md` or a module that imports the reader: `tests/lib/test_gaps.py`, `tests/lib/test_items.py`, `tests/lib/test_lines.py`, `tests/lib/test_blocks.py`, `tests/skills/test_rule_changes.py`, `tests/evals/test_rule_cases.py`, `tests/skills/test_broad_gate.py`, `tests/skills/test_stamp.py`, `tests/skills/test_unverified_check.py`, `tests/skills/test_settle.py`, `tests/skills/test_agentic.py`, `tests/skills/test_pr_merge.py`, `tests/skills/test_passages.py`, `tests/github/test_finding_counts.py`, `tests/github/test_release_mark.py`, `tests/github/test_publish_release_note.py`, `tests/test_conftest.py`, `tests/test_censuses.py`, `tests/lib/test_closing.py`, `tests/lib/test_config.py`, `tests/lib/test_gate.py` and `tests/hooks/test_ask_under_automation.py`. One `bin/test ... -q` run of them passed 2495 cases and skipped 1. The list came from `git grep -l` on the changed paths' names and on the importers' names under `tests/`, which over-includes files that name a path only in a fixture. Every file belongs to the one suite `bin/test` runs, which the *Verified by* cell names. `uvx ruff check` and `uvx ruff format --check` on `lib/fields.py` and the three test files passed.

**The tree-wide files**, `bin/test tests/text tests/behaviour -q` (executed). The first run failed two cases. `tests/text/test_a_cited_commit_outlives_the_squash.py` refused the new cases' docstrings, which cited the branch commit `0dbbf085` that a squash removes. The docstrings now say "the reader as 0.44.0 shipped it", since `git diff v0.44.0 0dbbf085` prints nothing for the reader, the check, the body script and the template. `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview` asked for `gaps.md`, which this phase writes. With both in place the run passed 942 cases and skipped 11. Its one warning names `skills/code-review/SKILL.md:262`, a line this phase did not touch.
