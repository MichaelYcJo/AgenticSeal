# Phase 1: 1798283699-a-joined-print-cuts-a-rule-file

## What this phase found

The frame held: no departure and no gap. The builder took these choices from `left to the build` rows of `frame/plan.md` *Alternatives considered*.

- Wording of H1: the paragraph of `skills/core/SKILL.md` whose lead is "A rule file opened through the shell is printed in a command of its own." Its grounds are H1 of `frame/design.md`, judged against that handover.
- Wording of H2: each of the four places words the order in its own way, because `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses one sentence shared by two rule files. In step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* the core sentences now open the step, and "Before the first edit" reads "Before the orchestrator opens another file for this step".
- Which test file holds the cases of S1, S6 and S8: `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, which already holds what the shell shows of one command's output.

The builder added no code unit and changed no call, so no `agentic mutate` run and no seam break was owed. The new cases and the three re-pointed leads were seen red against `b1f857d86`:

```
agentic red --from b1f857d86 --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -q" skills/core/SKILL.md skills/implement/SKILL.md skills/code-review/SKILL.md skills/settle/SKILL.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as b1f857d86 holds them, exit 0 at HEAD 1ba54ab4b; 0 of 5 paths did not stand at b1f857d86, and 0 files of HEAD's were taken out; 2.3s)
agentic red --from b1f857d86 --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_handoff_before_round_one.py -q" skills/implement/framing.md
agentic red: red (exit 1 with the paths as b1f857d86 holds them, exit 0 at HEAD 1ba54ab4b; 0 of 1 paths did not stand at b1f857d86, and 0 files of HEAD's were taken out; 2.1s)
```

Verification of the plan's row, `executed` on the tree of `1ba54ab4b` with this phase's records in the working tree:

- `bin/test tests/lib/test_core.py tests/hooks/test_core_start.py tests/skills/test_payload_meter.py -q`: 82 passed.
- `bin/test tests/text tests/behaviour -q`: 2735 passed, 32 skipped.
- The `Fast checks` key's command: exit 0.
- *Done when* 2: both `git grep` commands of the row printed nothing.
- *Done when* 1, the hook: `hooks/core-start.py` run with `CLAUDE_PLUGIN_ROOT` set to the tree, `OWLERY_CHAIN` unset and the tree as `cwd` printed an output that opens `AICD core from` and holds the rule.
- S3: with `core.whole`, a plugin root of `ROOT_ROOM` characters and version `0.69.5`, the plugin's own core makes 9,412 characters and a clone's, whose closing line also names the root, 9,624, against `CAP` 10,000.

Search for the statements of each fact the change removed or changed:

```
git grep -nE 'in a call of|shell shows' -- . ':!agentory/threads'
git grep -nE 'in one call|one call that|a call of its own|call of their own' -- agents skills docs templates hooks lib bin CLAUDE.md CONTRIBUTING.md README.md
git grep -nE 'single call|one shell call|in the same call|one `?Read`? call|each in one call|go out in one' -- agents skills docs templates ':!agentory/threads'
git grep -nE 'AICD core from|holds the core|hold the core|opens .skills/core/SKILL.md|reads .skills/implement/(orchestration|bootstrap)|context holds no core|lacks the core|no core in its context' -- . ':!agentory/threads'
git grep -nE 'holds the core once|beside the core|Before the first edit the orchestrator' -- . ':!agentory/threads'
```

Left standing beside what `frame/design.md` *Statements of a rewritten fact* names as `stands`:

- `agents/inspector.md`, "Claims on one file that name the same cases go in one call": the fact is one test command, not the files a party opens.
- `skills/implement/SKILL.md`, `skills/verify/SKILL.md`, `skills/verify/agentic-mutate.md`, `skills/verify/scripts/mutation_check.py` and `skills/code-review/gate-record.md`, each "in one call" line: a mutation batch or a suite command.
- `skills/update/SKILL.md`, "each block as a call of its own": commands of an update, not files opened.
- `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md`: a dated measurement.
- `skills/verify/scripts/session_cost.py`, "a single call": how the meter reads a transcript.
- `tests/text/test_the_rules_have_one_owner.py`, "The file the orchestrator opens beside the core": another file's place, not when the core is opened.

Cases that drive another program: none in `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`: its new cases read Markdown files of the tree; `tests/text/test_a_case_the_frame_leaves_out_is_run.py`; `tests/text/test_a_moved_rule_leaves_its_definition.py`; `tests/text/test_the_handoff_before_round_one.py`: each reads a lead of `skills/implement/framing.md`.
