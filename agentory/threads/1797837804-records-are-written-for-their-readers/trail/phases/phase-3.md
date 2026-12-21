# Phase 3: 1797837804-records-are-written-for-their-readers

## What this phase found

Departures from the frame: none in *Scope* items 8 and 10 or in H3 and H5. Q1 was answered "remove both", so the operation reader, `rule_changes.py` and `--draft` are gone, and the checks read no part of a design's `## Rule changes`.

Decisions, each judged against `frame/design.md` *Scope* items 8 and 10, H3 and H5, and `docs/` as the tree holds it:

- `skills/settle/scripts/rule_changes.py` and `tests/skills/test_rule_changes.py` and `tests/behaviour/test_settle_applies_rule_changes_in_place.py` are deleted with their `ruff.toml` line. The rule changes arm of `chain_check.py` (its readers, the check-line, pin and copy readers and `policy_root`), the rule changes arm of `gate_records.py` (with the `reading` helper phase 2 added) and the excuse logic of `rules.py` are removed. `unresolved` now returns `(failures, unread, files, lines)` and `check` prints no `excused` line (S12). `close_blocks.py` loads `headings` from `changed_sections.py`.
- `lib/items.py` keeps `items`, `field_values`, `nothing_block` and `unread_block`, since `lib/gaps.py` calls the last two; only its docstrings and comments lost the operation text. This is the third *left to the build* row.
- `skills/settle/rule-changes.md` keeps a section *The no-change block*, since `## Removes` and `## Not verified` still read the block, and `skills/settle/rule-changes.md` *Rule changes* now states the H3 form. The `docs/` row of *Document layout* drops its exception for a work item whose subject is the policy root, because the frame now gives one path for every work item.
- `ruff.toml` no longer names the five settle scripts at `py39`: `rule_changes.py` was the only one `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` still reached from a floor-less entry, so its liveness half asked for the removal; `zip` in `changed_sections.py` took `strict=False` back for the lint at the default floor.

Further places that state a fact the work changes, re-pointed (the first *left to the build* row): the framer, crafter, proofer and inspector definitions; `skills/implement/SKILL.md` (*Document layout*, *3. The SDD file set* and the `## Not verified` paragraph), `framing.md`, `decisions-after-the-frame.md`, `fix-pass.md`, `before-the-preflight.md`, `orchestration.md`; `skills/code-review/gate-to-pull-request.md`; `skills/settle/SKILL.md`, `named-directories.md`, `rule-changes.md`; `skills/writing-style/SKILL.md`; `docs/README.md`, `docs/checks/the-pull-request-check.md`, `docs/running/what-a-script-gates.md`, `the-broad-gate.md`, `the-agent-set.md`, `docs/layout/the-record-layout.md`; `templates/records/sdd-design.md`, `templates/setup/config.md`, `templates/setup/agentory-README.md` and `agentory/README.md` (kept equal); `README.md` and `README.ko.md`; and the docstrings of `lib/config.py`, `lib/lines.py`, `lib/items.py`, `skills/settle/scripts/passages.py` and `skills/verify/scripts/broad_gate.py`. The check lines of G15 (`docs/running/what-a-script-gates.md`, `skills/writing-style/SKILL.md`; `docs/checks/the-fold.md` was re-pointed in phase 2) name existing tests in the same commit that deletes `test_rule_changes.py`, and `agentic rules --check` printed `all 233 check lines in 83 rule files hold`.

The owner's added requirement, that the same issue must not end saying two different things, was taken by a search over the tree outside `agentory/threads`, `tests` and `docs/experiments` for each sentence that states a `from` or `to` operation, `--draft`, or that a check reads `## Rule changes`. The first run printed the list of places above, each rewritten. After the rewrites:

```
git grep -n -i -E '`to` (of|is|does)|`from` (of|is)|\boperations? of `## Rule|`## Rule changes` (operation|parse)|rule.changes arm|the settle.s dry run would still|excused' -- . ':!agentory/threads' ':!tests' ':!docs/experiments'
docs/checks/the-fold.md:134:  what this protects is that nothing is excused or declared by a line
skills/implement/scripts/agentic.py:1606:    excused — which is also what makes a second run of a stopped switch
templates/setup/config.md:768:| `exceptions` | a JSON object. Each member's name is one file's path from the top of the repository, joined with `/`, with no glob, and its value is a string holding the
```

The three hits are the word `excused` in an unrelated sense. `--draft` stands in `tests/skills/test_settle.py` alone, in the case of its refusal (S11).

The two absence searches of the phase's *Verified by* cell, run after the last code commit `fe5eec71a`, each printed nothing:

```
git grep -nP -e 'rule_changes\.py' -e 'settle --draft' -e 'settle/draft\.md' -- . ':!agentory/threads'
git ls-files -- '*rule_changes*' 'skills/settle/draft.md' ':!agentory/threads'
```

Cases removed or moved (the second *left to the build* row), with the behaviour each held:

- `tests/skills/test_rule_changes.py`: the reader of the operation grammar, its apply step and its pin and copy checks. Its heading and section cases moved to `tests/skills/test_changed_sections.py` in phase 2.
- `tests/behaviour/test_settle_applies_rule_changes_in_place.py`: that `--draft` wrote each `to` into the policy root.
- `tests/skills/test_chain_check.py`: `Test_rule_changes_read`, `Test_check_lines_in`, `Test_pins_and_copies_in`, `Test_rule_changes_reader` and `Test_policy_root`, and the `rule_changes_read` and `stop` variants of the main cases (the arm's refusals and its stop on an unreadable reader). Added `test_accepts_a_design_whose_rule_changes_no_reader_takes` (S5).
- `tests/skills/test_gate_records.py`: `Test_rule_changes` (a `to` the tree does not hold). Added `test_accepts_a_design_whose_operations_the_tree_does_not_hold` (S5).
- `tests/skills/test_rules.py`: the excused-line case, replaced by `test_a_refusal_in_a_section_an_unsettled_design_removes_is_refused` (S12).
- `tests/behaviour/test_a_cited_section_stands_in_its_file.py`: the pending and excuse machinery (`corrections`, `holds`, `excuser`, the S9 block of #1970). A citation of a section a design removes is no longer excused; the case of a dangling citation stays.
- `tests/behaviour/test_this_repository_passes_its_own_checks.py`: the pending removal logic. `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`: the `rules` checker and the grammar strings. `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`: the `rule_changes.py` entry.
- Text cases re-pointed to the new sentences: `test_settle_reads_before_it_removes.py` (the cheat sheets name the commits the settle reads; the build writes its rules into the policy root; the Korean edition; step 4), `test_the_rules_have_one_owner.py` (rows 29 and 39), `test_a_frame_names_what_the_build_fills.py`, `test_a_phase_hands_the_next_one_a_record.py` (the template's `## Rule changes` holds the `| Rule | Document |` header, S1) and `test_waiver_decided_at_start.py` (`in_force` reads the section through `changed_sections.py`; the framer cites the form). `test_the_proofer_weighs_a_named_pin_of_a_fact_as_the_builds` went, since the pin reading it held is removed.

S1's second half and the promise's file reading: `test_the_spec_template_carries_the_rule_changes_section_above_removes` holds the table header in the template, and the two cases of `test_settle_reads_before_it_removes.py` named above hold `skills/settle/rule-changes.md` *Rule changes* in the tree.

The promise run on the real path, after `fe5eec71a`, with the release branch's ref `release/next`:

```
python3 skills/code-review/scripts/chain_check.py --baseline release/next --root <worktree> --worktree
exit 0; the lines it printed name the work item's own missing round and inspection records, the config's check, and the body it did not read
```

The tree holds designs in the operation form (the worktrees of #2073 and #2082 write it, and no other released design reads it), and no line of any is named.

Seen red against `14e552fac`, with the non-test paths of the diff taken from it:

```
agentic red --from 14e552fac --tests "bin/test tests/skills/test_gate_records.py tests/skills/test_chain_check.py tests/skills/test_rules.py -q -n0 -p no:cacheprovider -k 'operations_the_tree_does_not_hold or rule_changes_no_reader_takes or unsettled_design_removes'" <39 paths>
agentic red: red (exit 1 with the paths as 14e552fac holds them, exit 0 at HEAD fe5eec71a; 0 of 39 paths did not stand at 14e552fac, and 0 files of HEAD's were taken out; 4.4s)
```

Mutation runs, each after the commit:

```
agentic mutate skills/settle/scripts/rules.py --replace <2 pairs> --tests "bin/test tests/skills/test_rules.py -q -n0 -p no:cacheprovider -x"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.2s)
agentic mutate skills/implement/scripts/close_blocks.py --replace <2 pairs> --tests "bin/test tests/skills/test_close_blocks.py tests/skills/test_close_row.py -q -n0 -p no:cacheprovider -x"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (17.0s)
```

A first mutant of `close_blocks.py` (`headings(()) or headings(`) was equivalent to the line and survived by construction, so it was replaced by the two above. The seam of `chain_check.py` (`_checked` taking the diff's paths), one mutant over `tests/skills/test_chain_check.py`, was red: `1 failed, 77 passed` with `-x`. `gate_records.py` kept only the removal of an arm and holds the S5 case above.

Suites run by the phase, over the tree after `fe5eec71a`: `bin/test tests/text tests/behaviour tests/lib tests/skills -q -p no:cacheprovider --no-header -rf` printed `7985 passed, 28 skipped, 1 warning in 115.17s`. The first run of the wider set (with `tests/evals`) had failed on 20 cases, each repaired in `fe5eec71a`. The warning is `skills/code-review/SKILL.md:516` in a spelling the citation check does not read, a line this phase does not change.

Fast checks, once over the tree after those runs: `uvx ruff check .` printed `All checks passed!`; `uvx ruff format --check .` printed `345 files already formatted`; `bin/agentic layout --check tests` printed `0 refused`; `bin/agentic rules --check` printed `all 233 check lines in 83 rule files hold`.

Statements that HEAD now contradicts in frame lines this phase does not write: `frame/design.md` `## Rule changes` (its no-change block and its `why`) and the `docs/` clause in row 3 of the design's *Grounding* table, and the rationale of A10 in `frame/plan.md` ("which the row `docs/` gives to a direct edit"). The rows are the framer's to fold, and no later step acts on them.

Not taken here: the broad gate and the typecheck (the orchestrator's row in `gaps.md`), and the issue's *Done when* 2, the owner's measurement after the release (a later-act row in `gaps.md`).
