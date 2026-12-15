# Phase 1: 1797303090-the-gate-fails-on-format-after-a-hand-back

## What this phase found

The frame held as written, and no correction row stood in `frame/plan.md` *Judgments of the run* when the build began. The build wrote *Scope* items 1 to 10, H1 to H3 and the three `change` operations and one `add` of `frame/design.md` `## Rule changes`, into `docs/` and into the files `## Rule changes` names, each `to` as stated.

**The run caught its own build's first failure.** Step 7's run of H2's value, from the repository's top level over the tree after the build commit's files were written, exited 1: `ruff format --check` named `tests/text/test_broad_gate_rule.py`, where the new case's last `assert` was one line too long. This is the failure class of G1 and G2, met in the build that adds the rule. The repair was `uvx ruff format` on that path, which the branch changed, and the run again exited 0, before the build commit. Grounds: H3 and `frame/design.md` A2.

**Choices from the two `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The section `## Fast checks` stands in `templates/setup/config.md` directly before `## Reference specs`, after the sections that belong to the `Broad gate` key. Its row in the table of `skills/config/SKILL.md` stands directly under the `Broad gate` row. Judged against the row's own ground: each reader cites the section by its heading and the row by its key.
- Further places that say the run over the tree is the broad gate's alone, beyond `frame/design.md` G9: the build ran `git grep -n -i -e "nothing broad" -e "repository-wide" -e "no agent runs" -e "whole tree" -e "over the tree"` over `agents`, `skills`, `docs`, `templates`, `CONTRIBUTING.md` and `README.md`, excluding `skills/*/scripts` and `agentory/threads`, and read each line. None needed a change beyond the places the frame names. `docs/method/iadd.md`, `README.md`, `skills/verify/orchestration.md` *The broad gate*'s second paragraph and `docs/running/the-broad-gate.md`'s first paragraph speak of the broad gate, which still holds. The search is a sample, as the row says: a sentence that states the same in words none of those terms carry is not found by it, and the proofer of the round reads for such a sentence.

**Gaps of the frame filled.**

- `frame/design.md` *Scope* item 2 asks for a row in `skills/config/SKILL.md`. The build also wrote a bullet for `Fast checks` in that skill's list of keys that the skill points at the template for, beside the bullets of `Rerun wait` and `Small change`, since a key of that table with no bullet leaves the person to guess whether to ask for a value. It states that the value is the person's to name and that a command which fixes the tree is refused. The orchestrator reads it in the diff; the proofer judges it.
- The `Handoff to review` row's *Label* cell says the run is `executed` and the suite `unverified`. The frame's item 4 names the *What runs* cell only, and the *Label* cell would otherwise say nothing of the run.
- `skills/implement/fix-pass.md` holds the fix pass's run as one paragraph after the narrow set's paragraph and before the paragraph on `agentic range`, so the run comes before the range is read, as every repair commit it makes is then inside that range.

**Seen red, against the code before the change.**

```
agentic red --from 5107cd96 --tests "uv run --no-project tests/run_tests.py tests/text/test_broad_gate_rule.py tests/text/test_the_settings_have_a_front_door.py -q -k fast_checks" agents docs skills templates agentory/config.json
2 failed in 0.62s
```

`test_the_builder_runs_the_fast_checks_key_at_each_hand_back` failed on its first fact, `'once over the tree at each hand-back'` not in the verify skill. `test_the_fast_checks_key_is_stated_where_a_builder_and_a_person_read_it` failed on `the text holds 0 headings '## Fast checks'`. A later fact of each case is not shown red by this run alone, since an `assert` stops at the first. The front door's parametrized row `Fast checks` is a parameter of an existing case, and was not run against the old tree.

**Mutation.** The phase adds no unit of code, so `agentic mutate` ran over none. It touches no seam in the sense of the *Seam* row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: no call is wired in and no behaviour a case held is removed, moved or narrowed. Judged against that row.

**The suite commands.**

```
uv run --no-project tests/run_tests.py tests/text/test_broad_gate_rule.py tests/text/test_the_settings_have_a_front_door.py -q
39 passed in 1.03s
```

The files of the phase's *Verified by* cell belong to one suite, `tests/run_tests.py`, so no command is missing. The tree-wide files of the last phase are the broad run's. A run of `tests/text` and `tests/behaviour` whole, made as an extra, failed two cases before `gaps.md` stood, `test_every_spec_directory_that_reached_the_ladder_has_an_overview` and `Test_agentic_unverified::test_this_repositorys_own_overviews_are_all_readable`, each on the work item having no `gaps.md`. That is the state `frame/design.md` G10 names. After `gaps.md` was written the same command passed, `1419 passed, 24 skipped`, and the value of H2 exited 0 again.

**Real path, runs (a) and (b).** (a) The value read from `agentory/config.json` at the phase's HEAD ran as written from the worktree's top level and exited 0, after the repair above. (b) In a `git clone --no-local` of the worktree at the build commit, under `<scratch>` (the builder's scratch directory), the value exited 0 clean; exited 1 with `1 file would be reformatted` after one unformatted line was appended to `tests/lib/test_config.py`; and exited 1 with `refused: tests/lib/test_config.py: class Test_tmp_planted_option names no top-level definition of lib/config.py` after a test class naming no unit was appended in its place. Each was planted alone and the file restored with `git checkout` between. `git status --porcelain` of the clone printed nothing at the end. Run (c) spawns a crafter and is the orchestrator's: `gaps.md` holds its row.
