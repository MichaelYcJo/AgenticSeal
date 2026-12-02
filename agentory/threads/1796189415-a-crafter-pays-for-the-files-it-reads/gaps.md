# Closing memo: 1796189415-a-crafter-pays-for-the-files-it-reads

## Not verified

| Item | Who must answer |
|---|---|
| the suite, the repository-wide lint and the typecheck at the phase's HEAD: the phase ran `bin/test` over the files its changed paths reach and the tree-wide `tests/text` and `tests/behaviour`, and ruff over the three files it changed | the orchestrator, who takes the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| the suite, the repository-wide lint and the typecheck at phase 2's HEAD: the phase ran `bin/test` over the set its cell names (the tree-wide `tests/text` and `tests/behaviour`, the gate's test files and each test file that reads a path it changed) and `uvx ruff check .` and `uvx ruff format --check .` over the tree | the orchestrator, who takes the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| the `cmd.exe` half of two moved cases of `tests/skills/test_gate_check.py`, `Test_run::test_refuses_the_row_only_under_cmd_exe_and_runs_it_on_the_real_platform` and `Test_run::test_a_switch_against_a_program_runs_on_the_real_platform`, which only a Windows shell runs (one case skipped on this machine) | the `windows-latest` job of `.github/workflows/test.yml` on the pull request, read by the orchestrator at `agentic pr-wait` |
| rows A5 and A7 of `frame/design.md`, the gate's forms and the tree's copy handing over, over the gate with phase 2's parts moved and phase 3's not: the phase took one `agentic gate --preflight` run on the real path as a smoke and delivers neither row | phase 3's crafter, whose *Verified by* cell names the two runs |

## Not done

Phase 1's scope was left whole. `skills/verify/agentic-mutate.md` line 13 still says "one command per break" above the batch it states; the frame keeps that file as it stands.

Phase 2's scope was left whole, with these left standing on purpose:

- The root's module docstring still states the base's resolution and the key's refusals that `gate_base.py` and `gate_key.py` hold in code. *Phases* row 3 names the docstring, and `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py#test_the_gates_own_docstring_says_the_base_is_resolved` reads it.
- These breaks of the new modules that no case watches, in the old file or the new: the `except OSError: pass` of `gate_copy.py#gate_copy` and the two words in `gate_copy.py#redirect_line`; the `len(value) > 1` of `gate_key.py#wholly_substituted` and the `min` of `gate_key.py#cmd_cut`; the `n + 1` bound of `gate_check.py#Check.first_lines`, the newline `gate_check.py#run` writes between stdout and stderr, and `gate_check.py#QUOTED`'s value. `gate_base.py#UPSTREAM_BASE` is the one other survivor, held by a tree-wide case. The move adds no behaviour, so no case was written for them, and the repository owner reads them as follow-up candidates.
- `skills/verify/scripts/broad_gate.py` keeps `HERE`, `LIB`, `console`, `AGENTIC_SCRIPT`, `CHAIN_CHECK`, `CHAIN`, `FIELDS_READER`, `ROUTING` and `FILE_LENGTH_READER`. L1 of `frame/plan.md` leaves their place to the build, and `trail/phases/phase-2.md` states the rule phase 3 applies.
