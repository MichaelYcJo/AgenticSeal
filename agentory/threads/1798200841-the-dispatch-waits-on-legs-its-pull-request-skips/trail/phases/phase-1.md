# Phase 1: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

## What this phase found

The frame held: no departure and no gap. From the `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- The names in `.github/scripts/broad_gate_job.py`: `failing` takes `event_name`, `wide` and `ref_name` after its old arguments, and the condition is the local `wide_skip_is_due`, inline, so the script gains no unit.
- The wording: the input's description, the workflow comments and the sentences of `CONTRIBUTING.md`, `docs/releasing/release-checklist.md` and `docs/releasing/branch-and-release.md`. `CONTRIBUTING.md` explains the input in a paragraph of its own under *Running the checks*, opening "A dispatch runs the legs its pull request runs". The rewritten sentences say on which runs `pytest-wide` is skipped, not on which it runs, because a pull request into any branch outside `release/` runs it, not one into `main` alone.
- R1's search (`frame/design.md` *Statements of a rewritten fact*) was run again after the edits. It printed no further statement on the old fact, and the rows marked `stands` were left as they are.

The suite commands. Beside the row's two commands, these ran for the test files that read a changed path, each `executed`, exit 0: `bin/test tests/test_workflows.py tests/test_run_tests.py` with the `tests/github/` modules `test_release_report.py`, `test_publish_release_note.py`, `test_plugin_directory_check.py`, `test_label_merged_on_release_branch.py` and `test_finding_counts.py`; and `bin/test` over the `tests/lib/` modules `test_answerer.py`, `test_closing.py`, `test_launch.py` and the `tests/skills/` modules `test_agentic.py`, `test_broad_gate.py`, `test_chain_check.py`, `test_deferral_check.py`, `test_gate_records.py`, `test_open_row.py`, `test_passages.py`, `test_session_cost.py`, `test_settle.py`.

Seen red against the code before the change. Each command ended on a line opening `agentic red: red`:

```
agentic red --from HEAD~1 --tests "bin/test tests/github/test_broad_gate_job.py -q -k accepts_a_skipped_pytest_wide_on_a_dispatch" .github/scripts/broad_gate_job.py
agentic red: red (exit 1 with the paths as 78e7746af holds them, exit 0 at HEAD d54829afb; 0 of 1 paths did not stand at 78e7746af, and 0 files of HEAD's were taken out; 1.6s)
agentic red --from HEAD~1 --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k 'asks_for_the_two_wide_legs or runs_ubuntu_3_12 or one_job_of_one_name'" .github/workflows/test.yml
agentic red: red (exit 1 with the paths as 78e7746af holds them, exit 0 at HEAD d54829afb; 0 of 1 paths did not stand at 78e7746af, and 0 files of HEAD's were taken out; 2.3s)
agentic red --from HEAD~1 --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k name_the_input_beside" CONTRIBUTING.md
agentic red: red (exit 1 with the paths as 78e7746af holds them, exit 0 at HEAD d54829afb; 0 of 1 paths did not stand at 78e7746af, and 0 files of HEAD's were taken out; 1.5s)
agentic red --from HEAD~1 --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k name_the_input_beside" docs/releasing/release-checklist.md
agentic red: red (exit 1 with the paths as 78e7746af holds them, exit 0 at HEAD d54829afb; 0 of 1 paths did not stand at 78e7746af, and 0 files of HEAD's were taken out; 1.5s)
```

The dispatch-input case failed there on a `TypeError`; it was changed to fail on an assertion, and mutant 6 of the workflow run below holds its `default`.

Mutation claims on the script, one break each: the test of `WIDE`, of `REF_NAME` and of `EVENT_NAME` taken out; the dispatch read as excusing `lint`, then `pytest`; each of the three new environment reads in `main` replaced by an empty string; the passing line put back to naming the suite. `<scratch>` is this phase's scratch directory:

```
agentic mutate .github/scripts/broad_gate_job.py --replace 'and wide != "true"' 'and True' --replace 'and not ref_name.startswith(RELEASE_BASES)' 'and True' --replace 'event_name == "workflow_dispatch"
        and' 'True
        and' --replace 'if lint != "success":' 'if lint != "success" and event_name != "workflow_dispatch":' --replace 'pytest == "success" or (pytest == "skipped" and version_skip == "true")' 'pytest == "success" or (pytest == "skipped" and version_skip == "true") or event_name == "workflow_dispatch"' --replace 'env.get("EVENT_NAME", ""),' '"",' --replace 'env.get("WIDE", ""),' '"",' --replace 'env.get("REF_NAME", ""),' '"",' --replace 'each check passed or was skipped as the event allows' 'lint and the suite passed' --tests "bin/test tests/github/test_broad_gate_job.py -q -x -p no:xdist" --out "<scratch>/mutants-script"
agentic mutate: 9 mutants, 9 red, 0 SURVIVED, 0 with no verdict (5.2s)
```

The test of `BASE_REF` taken out, and the test of `EVENT_NAME` again for the case of the other events alone:

```
agentic mutate .github/scripts/broad_gate_job.py --replace 'base_ref.startswith(RELEASE_BASES) or (' '(' --tests "bin/test tests/github/test_broad_gate_job.py -q -x -p no:xdist -k whatever_else"
red: the cases failed against the mutation (exit 1) (0.4s)
agentic mutate .github/scripts/broad_gate_job.py --replace 'event_name == "workflow_dispatch"
        and' 'True
        and' --tests "bin/test tests/github/test_broad_gate_job.py -q -x -p no:xdist -k any_other_event" --out "<scratch>/mutants-event"
red: the cases failed against the mutation (exit 1) (0.4s)
```

The seams of the workflow, each held by `tests/text/test_ci_gives_the_checks_what_they_need.py`: `inputs.wide` and the `release/` test of `ref_name` taken out of the `if`, each of `EVENT_NAME`, `WIDE` and `REF_NAME` taken out of the step's `env`, and the input's default turned to `true`:

```
agentic mutate .github/workflows/test.yml --replace "|| inputs.wide ||" "||" --replace "|| startsWith(github.ref_name, 'release/')) }}" ") }}" --replace "          EVENT_NAME: \${{ github.event_name }}
" "" --replace "          WIDE: \${{ inputs.wide }}
" "" --replace "          REF_NAME: \${{ github.ref_name }}
" "" --replace "        default: false
" "        default: true
" --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -x -p no:xdist"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (2.4s)
```
