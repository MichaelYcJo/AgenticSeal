# Phase 1: 1798283699-a-joined-print-cuts-a-rule-file

## What this phase found

The orchestrator's run on the real path of S8 failed at `f4d10bd42`, on the wording first built: a session with no core printed opened the core third, joined with two other files (`frame/grounding.md` F16). Commit `e03ae8689` rewrote H1, H2, S8 and A1, and `f79422a09` builds them, before any review round. The three texts of `skills/core/SKILL.md`, `skills/implement/SKILL.md` and the opening of `skills/implement/orchestration.md` are the wording the orchestrator measured, taken word for word, judged against H1, H2 and F16.

Two departures from the frame, both kept so that the measured wording stands:

- H1 (b) says a file is printed whole or at its section or sections. The measured paragraph names the sections a step reads only where it speaks of a file past 30,000 bytes, and does not say "printed whole".
- H2 says the reason stands at each place. The measured opening of `skills/implement/orchestration.md` states no reason; step 1 of the same file states it.

There is no gap. The builder took these choices from `left to the build` rows of `frame/plan.md` *Alternatives considered*.

- Wording of H2 in the openings of `skills/code-review/SKILL.md` and `skills/settle/SKILL.md` and in step 1 of *Orchestrator: the order inside a ticket*: each in words of its own, because `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a sentence two rule files share. In step 1 the core sentences open the step, and "Before the first edit" reads "Before the orchestrator opens another file for this step".
- Which test file holds the cases of S1, S6 and S8: `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, which already holds what the shell shows of one command's output.

The builder added no code unit and changed no call, so no seam break was owed. The new cases were seen red against the first wording, `e03ae8689`, and the three re-pointed leads against `b1f857d86`:

```
agentic red --from e03ae8689 --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -q" skills/core/SKILL.md skills/implement/SKILL.md skills/code-review/SKILL.md skills/settle/SKILL.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as e03ae8689 holds them, exit 0 at HEAD f79422a09; 0 of 5 paths did not stand at e03ae8689, and 0 files of HEAD's were taken out; 2.1s)
agentic red --from b1f857d86 --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_handoff_before_round_one.py -q" skills/implement/framing.md
agentic red: red (exit 1 with the paths as b1f857d86 holds them, exit 0 at HEAD 1ba54ab4b; 0 of 1 paths did not stand at b1f857d86, and 0 files of HEAD's were taken out; 2.1s)
```

Each part was also seen red with only its own words removed: in `skills/core/SKILL.md` the two shapes and the reason, in the other four places the reason, and in the orchestration file's opening the words on reading it first. `<scratch>` is the builder's scratch directory:

```
agentic mutate skills/core/SKILL.md --replace '`cat a b` and `cat a; cat b` each print two. ' '' --replace 'so a joined print loses the rest' 'so the rest is lost' --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -x -q -p no:xdist -k core_states" --out <scratch>/mutants-core
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
agentic mutate skills/implement/SKILL.md --replace 'The core says how each other file is opened, so read its output' 'Read its output' --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -x -q -p no:xdist -k opening_sends" --out <scratch>/mutants-impl
1 failed, 17 deselected in 0.03s
agentic mutate skills/code-review/SKILL.md --replace ': the core is what says how a
file is opened' '' --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -x -q -p no:xdist -k opening_sends" --out <scratch>/mutants-review
1 failed, 1 passed, 17 deselected in 0.03s
agentic mutate skills/settle/SKILL.md --replace ', for the core states the way
each is opened' '' --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -x -q -p no:xdist -k opening_sends" --out <scratch>/mutants-settle
1 failed, 2 passed, 17 deselected in 0.03s
agentic mutate skills/implement/orchestration.md --replace ', because
   the core says how each other file is opened' '' --replace 'reads it before it opens a file this one names' 'reads it' --tests "bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -x -q -p no:xdist -k 'opening_sends or step_1'" --out <scratch>/mutants-orch
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

Verification of the plan's row, `executed` on the tree of `f79422a09` with this phase's records in the working tree:

- `bin/test tests/lib/test_core.py tests/hooks/test_core_start.py tests/skills/test_payload_meter.py -q`: 82 passed.
- `bin/test tests/text tests/behaviour -q`: 2738 passed, 32 skipped.
- The `Fast checks` key's command: exit 0.
- *Done when* 2: both `git grep` commands of the row printed nothing.
- *Done when* 1, the hook: `hooks/core-start.py` run with `CLAUDE_PLUGIN_ROOT` set to the tree, `OWLERY_CHAIN` unset and the tree as `cwd` printed an output that opens `AICD core from` and holds the rule.
- S3: with `core.whole`, a plugin root of `ROOT_ROOM` characters and version `0.69.5`, the plugin's own core makes 9,476 characters and a clone's, whose closing line also names the root, 9,688, against `CAP` 10,000.

Search for the statements of each fact the change removed or changed:

```
git grep -nE 'in a call of|shell shows' -- . ':!agentory/threads'
git grep -nE 'in one call|one call that|a call of its own|call of their own' -- agents skills docs templates hooks lib bin CLAUDE.md CONTRIBUTING.md README.md
git grep -nE 'single call|one shell call|in the same call|one `?Read`? call|each in one call|go out in one' -- agents skills docs templates ':!agentory/threads'
git grep -nE 'AICD core from|holds the core|hold the core|opens .skills/core/SKILL.md|reads .skills/implement/(orchestration|bootstrap)|context holds no core|lacks the core|no core in its context' -- . ':!agentory/threads'
git grep -nE 'holds the core once|beside the core|Before the first edit the orchestrator' -- . ':!agentory/threads'
```

The same facts after `f79422a09`:

```
git grep -nE 'command of its own|context holds no core|lacks the core|no core in its context|opened through the shell|opens .skills/core/SKILL.md|holds the core|hold the core|headed \*The core' -- . ':!agentory/threads'
```

Its lines that stand are the new wording and its cases, `CLAUDE.md` *The core*, `skills/code-review/orchestration.md` on how the orchestrator holds the core, and lines on a commit, a console message or another command's own.

Left standing beside what `frame/design.md` *Statements of a rewritten fact* names as `stands`:

- `agents/inspector.md`, "Claims on one file that name the same cases go in one call": the fact is one test command, not the files a party opens.
- `skills/implement/SKILL.md`, `skills/verify/SKILL.md`, `skills/verify/agentic-mutate.md`, `skills/verify/scripts/mutation_check.py` and `skills/code-review/gate-record.md`, each "in one call" line: a mutation batch or a suite command.
- `skills/update/SKILL.md`, "each block as a call of its own": commands of an update, not files opened.
- `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md`: a dated measurement.
- `skills/verify/scripts/session_cost.py`, "a single call": how the meter reads a transcript.
- `tests/text/test_the_rules_have_one_owner.py`, "The file the orchestrator opens beside the core": another file's place, not when the core is opened.

Cases that drive another program: none in `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`: its new cases read Markdown files of the tree; `tests/text/test_a_case_the_frame_leaves_out_is_run.py`; `tests/text/test_a_moved_rule_leaves_its_definition.py`; `tests/text/test_the_handoff_before_round_one.py`: each reads a lead of `skills/implement/framing.md`.
