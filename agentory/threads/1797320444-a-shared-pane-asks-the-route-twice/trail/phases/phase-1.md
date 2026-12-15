# Phase 1: 1797320444-a-shared-pane-asks-the-route-twice

## What this phase found

The frame held as written, and no correction row stood in `frame/plan.md` *Judgments of the run* when the build began. The build wrote *Scope* items 1 to 6 and H1: `lib/owl_chain.py`, the condition in `lib/core.py#output` outside `rendered`, the hook's call, the cases, the sentences of G16, the list in the hardening case's docstring, and both `add` operations of `## Rule changes`, each `to` as the design states it, each placed after the section's own text with its `check:` line.

**Choice from the `left to the build` row on `lib/core.py#output` reading the environment.** `output(cwd, plugin_root, environ=None)` is handed the environment, and `hooks/core-start.py` hands it `os.environ`. An `environ` of `None` holds nothing. Judged against the row's own ground: the cases of `tests/lib/test_core.py` that call `output` with two arguments keep their assertions and do not depend on the environment the suite runs in (scenario 3), and `agentic payload` calls `rendered`, which has no such parameter.

**Choice from the `left to the build` row on further places that state where the hook prints.** The build took G16's list as the places to change and ran no wider search for a sentence that says where the hook prints. After the edits it ran `git grep -n -e 'OWLERY' -e 'owl_chain' -- ':!agentory/threads' ':!tests'`, which prints only the lines this phase wrote, so it shows the variable is named in no file the phase did not edit and says nothing of a place that states where the hook prints without naming the variable. The places G16 holds as they stand, among them `CONTRIBUTING.md`'s hooks bullet, `skills/core/SKILL.md`'s `description` and `CLAUDE.md` *The core*, were left unedited on G16's reading, which the build did not repeat. The part not reached is a sentence in words G16's search did not use, and the proofer of the round reads for it.

**Gaps of the frame filled.**

- `tests/hooks/test_core_start.py#start` now takes the suite's environment without `OWLERY_CHAIN`, and an `environ` argument for a case that sets it. Scenario 3 needs the cases that expect the core to hold in a suite started inside a chain pane, and the frame names the command and not the helper. The orchestrator reads it in the diff and the proofer judges it.
- `tests/skills/test_payload_meter.py::Test_module::test_a_copy_without_the_scan_exits_2_on_a_run_that_reads_a_claude_md` builds a copy of the plugin from a named list of `lib/` files. `lib/core.py` now imports `lib/owl_chain.py`, so the copy failed at that import (`ModuleNotFoundError: No module named 'owl_chain'`) and not at the meter's own exit 2. The frame's *Scope* names no such file. The build added `lib/owl_chain.py` to the list, and the case keeps its assertions. It is the seam of `lib/core.py` loading a module, held by that case on the far side.
- `README.md`, `README.ko.md` and `SECURITY.md` each gained the exception in the places G16 lists, and each line was rewrapped to 88 display columns where `tests/behaviour/test_docs_line_wrap.py` required it. In `SECURITY.md` the rewrap moved the words of the neighbouring `PreToolUse` sentence across lines and changed none.

**Seen red, against the code before the change.**

```
agentic red --from f0ad3b7a --tests "uv run --no-project tests/run_tests.py tests/hooks/test_core_start.py tests/lib/test_core.py -q -k owl_chain" lib/core.py hooks/core-start.py
agentic red: red (exit 1 with the paths as f0ad3b7a holds them, exit 0 at HEAD 62e3090b; 0 of 2 paths did not stand at f0ad3b7a, and 0 files of HEAD's were taken out; 7.0s)
```

`test_refuses_to_print_into_a_pane_that_carries_the_owl_chain` failed on its first assertion, the hook printing `IADD core from ...` with the variable set. `test_refuses_an_environment_that_holds_the_owl_chain` failed with `TypeError: output() takes 2 positional arguments but 3 were given`, which names the signature and not the guard, so the guard's red is the mutation below. `test_accepts_a_session_whose_chain_variable_is_empty_or_absent` and the cases of `tests/lib/test_owl_chain.py` are not in that run: the first asserts what the hook printed at `f0ad3b7a` and passes there by design, and the second fails at its import against the old tree.

**Mutation of the unit the change adds, and of both seams.** The commit was made first. One call for each file, with `-x` and the three files `tests/lib/test_owl_chain.py`, `tests/lib/test_core.py` and `tests/hooks/test_core_start.py` as the cases.

`lib/owl_chain.py#holds`, five mutants: the length test left out, the type test left out, the `None` guard turned off, the variable's name changed, and the return made `True`.

```
agentic mutate lib/owl_chain.py --replace 'isinstance(value, str) and len(value) > 0' 'isinstance(value, str)' --replace 'isinstance(value, str) and len(value) > 0' 'len(value) > 0' --replace 'if environ is None:' 'if False:' --replace 'VARIABLE = "OWLERY_CHAIN"' 'VARIABLE = "OWLERY_CHAINS"' --replace 'return isinstance(value, str) and len(value) > 0' 'return True' --tests "uv run --no-project tests/run_tests.py tests/lib/test_owl_chain.py tests/lib/test_core.py tests/hooks/test_core_start.py -p no:xdist -x -q" --out "<scratch>/mutants-owl"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (6.8s)
```

The seam of `lib/core.py#output` calling `owl_chain.holds`, two mutants: the condition made `False`, and the condition negated. The case `Test_output` of `tests/lib/test_core.py`, `test_refuses_an_environment_that_holds_the_owl_chain`, failed on the first, and `Test_origin`'s `test_accepts_a_clone_of_the_running_plugin_and_names_its_core` on the second.

```
agentic mutate lib/core.py --replace 'if owl_chain.holds(environ):' 'if False:' --replace 'if owl_chain.holds(environ):' 'if not owl_chain.holds(environ):' --tests "uv run --no-project tests/run_tests.py tests/lib/test_owl_chain.py tests/lib/test_core.py tests/hooks/test_core_start.py -p no:xdist -x -q" --out "<scratch>/mutants-core"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (7.3s)
```

The seam of `hooks/core-start.py` handing `os.environ` to `core.output`, one mutant: the argument taken out. The case `Test_main`'s `test_refuses_to_print_into_a_pane_that_carries_the_owl_chain` failed.

```
agentic mutate hooks/core-start.py --replace 'core.output(cwd, root, os.environ)' 'core.output(cwd, root)' --tests "uv run --no-project tests/run_tests.py tests/lib/test_owl_chain.py tests/lib/test_core.py tests/hooks/test_core_start.py -p no:xdist -x -q" --out "<scratch>/mutants-hook"
red: the cases failed against the mutation (exit 1, 11.1s)
```

**The suite commands.** All belong to one suite, `tests/run_tests.py`, so no command is missing. The set is the cases the plan row names, the test files the phase changed (`tests/lib/test_owl_chain.py`, `tests/hooks/test_core_start.py`, `tests/lib/test_core.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/skills/test_payload_meter.py`), and, for the plan row's "each file that reads what the phase changes", the files that name the changed code, documents or floor: `tests/behaviour/test_every_entry_point_runs_at_the_floor.py`, `tests/behaviour/test_both_editions_carry_the_same_folds.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/skills/test_rules.py`, `tests/skills/test_settle.py`, `tests/skills/test_fold_check.py`, `tests/hooks/test_edit_leaves_copies.py`, `tests/text/test_the_rules_have_one_owner.py` and `tests/text/test_no_passage_is_pasted_into_a_second_file.py`. The tree-wide files are the broad run's.

```
uv run --no-project tests/run_tests.py tests/lib/test_owl_chain.py tests/hooks/test_core_start.py tests/lib/test_core.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py tests/behaviour/test_both_editions_carry_the_same_folds.py tests/behaviour/test_docs_line_wrap.py tests/skills/test_payload_meter.py tests/skills/test_rules.py tests/skills/test_settle.py tests/skills/test_fold_check.py tests/hooks/test_edit_leaves_copies.py tests/text/test_the_rules_have_one_owner.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q
611 passed in 44.57s
```

```
OWLERY_CHAIN=x uv run --no-project tests/run_tests.py tests/hooks/test_core_start.py tests/lib/test_core.py -q
33 passed in 4.11s
```

The first run of the set, before the payload meter's list held `lib/owl_chain.py` and before `gaps.md` stood, failed two cases: that payload case, repaired as above, and `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which wants the work item's `gaps.md` and passed once it stood. The `Fast checks` command, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, ran once over the tree after those runs and exited 0. Its `rules` line `not read: skills/agent-contract/SKILL.md:343 ... 22 Run another commit's code` is a file the build did not change.

**The second *Done when* line.** `bin/agentic settle --released-at HEAD` listed group 10 and group 11, each one `add` of this work item with `to found`, for `docs/layout/one-root-by-lifetime.md` and `docs/layout/one-root-by-lifetime.ko.md`.

**Not run by the build.** Runs 1 and 2 of `frame/plan.md` *The real-pane check* and the later act: `gaps.md` holds a row for each, naming the orchestrator for the first two and the repository owner for the later act.
