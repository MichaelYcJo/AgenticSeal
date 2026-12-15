# Phase 1: 1797303088-a-base-failing-case-leaves-no-broad-run

## What this phase found

The frame held as its correction rows state it: `frame/design.md` G1 to G3 and G6 to G7 matched the tree (the gate failed every run that had a failing file, the readers took the last block, `lib/fields.py` refused an unknown key). Q1 of `frame/questions.md` was taken on its default, `By hand`, as the third row of *Judgments of the run* says.

Where the pieces stand, for phases 2 and 3:

- `lib/fields.py#ON_BASE` and `#ON_BASE_BY_HAND` are the two keys (`on-base:`, `on-base-by-hand:`), each at most once, one or more backticked paths joined by `, `. The block orders them after `grew:` and before `plugin:`.
- `skills/verify/scripts/gate_on_base.py#judge` decides whether a failed run is recorded and which files each line names. It returns `Recorded(on_base, by_hand, once)` or None. The gate wires it after the failure loop (`skills/verify/scripts/broad_gate.py`), and a recorded run takes the passing path: exit 0, the passing head, `gate_report.recorded_rows`, and `gate_file.write_gate_file(on_base=, by_hand=)`.
- Phase 3 must read these rules of `judge`: a named file is recorded only where its word reads `new?`; a file that the second run failed and the first run did not reads `failing in one run of two` and fails the run; a path with a backtick or a line break fails the run; with no record at `HEAD` every file of the `FAILED` lines must be named and the by-hand line names all named files, whether or not they appear in the output.
- The suite row of a recorded run reads the counts of the second run, with a tick, as the passing form always does. The head and the tick read as passed where a file failed. The rows under the report name the files and the word each reads.
- `--on-base-by-hand` beside `--preflight` is refused with exit 2 in `gate` (`PREFLIGHT_BY_HAND`), as `--record` is.

Decisions:

- The pull request check's messages `NO_RUN_BLOCK` and the absent-record message in `skills/code-review/scripts/chain_check.py` no longer say a block is written "on a green run"; they name the run that passed and the run that failed only in files that fail at the base. Grounds: *Scope* item 4 and contract rule 14, with the pinning case in `tests/skills/test_chain_check.py` changed in the same commit. Judged against `frame/design.md` *Scope* item 4.
- The case `tests/skills/test_broad_gate.py#Test_gate.test_refuses_a_red_suite_an_act_after_the_run_loop_turned_to_exit_0` now runs over the base `base`, where the file reads `new`, and keeps its other assertions. `test_accepts_a_red_session_behind_an_exit_of_0_where_the_base_fails_the_file_too` holds the case over `red-base`. This is the removal `frame/design.md` `## Removes` names, nothing more.
- A gate part joined the census: `PARTS` of `tests/skills/test_broad_gate.py` lists `on_base`, in the order `broad_gate.py` loads it, so the loader-sentence case covers the new module.
- `templates/setup/config.md` *What the gate reads when a test fails* gained one paragraph (Scope item 3) with the sentence on a part of the command after the runner that S15 and phase 3 read. Judged against `frame/design.md` S15.
- The operations of `## Rule changes` on `docs/running/the-broad-gate.md` and `docs/checks/the-pull-request-check.md` stand in those documents as the design states them, rewrapped to the 88-column limit of `tests/behaviour/test_docs_line_wrap.py`. The operations on `docs/forms/the-inspection.md` and `docs/running/what-a-script-gates.md` are phases 2 and 3's.

Left to the build, taken here: the order of the two lines in the block (after `grew:`, before `plugin:`), the names `Recorded`, `judge`, `ON_BASE_HEADING`, `BY_HAND_HEADING` and `PREFLIGHT_BY_HAND`, and the wording of the report's rows (`named by hand` for the by-hand rows).

Mistake to know: the first commit of this phase carries the message `wip`, made before the mutation run and not rewritable (a work item's branch is never rewritten).

Seen red, against the code before the change (`agentic red --from cd4c7306`, over `lib/fields.py`, `skills/verify/scripts/broad_gate.py`, `skills/verify/scripts/gate_file.py` and `skills/verify/scripts/gate_report.py`):

```
bin/agentic red --from cd4c7306 lib/fields.py skills/verify/scripts/broad_gate.py skills/verify/scripts/gate_file.py skills/verify/scripts/gate_report.py --tests "bin/test tests/skills/test_broad_gate.py tests/skills/test_gate_file.py tests/skills/test_gate_report.py tests/lib/test_fields.py -q -k '...'"
agentic red: red (exit 1 with the paths as cd4c7306 holds them, exit 0 at HEAD 2c98b4aa; 0 of 4 paths did not stand at cd4c7306, and 0 files of HEAD's were taken out; 5.2s)
```

Mutation, `agentic mutate` over the units that add behaviour, each batch over the cases that cover the file:

```
bin/agentic mutate skills/verify/scripts/gate_on_base.py --replace ... (12 pairs) --tests "bin/test tests/skills/test_gate_on_base.py tests/skills/test_broad_gate.py -x -q -p no:xdist"
agentic mutate: 12 mutants, 11 red, 1 SURVIVED, 0 with no verdict (64.2s)
```

The survivor was the read of the first-run-only file's word (`elif word == gate_compare.ONE_OF_TWO` to `elif True`); the case `test_refuses_a_file_only_the_first_run_failed_that_reads_no_one_of_two` was added and that mutant run again red:

```
bin/agentic mutate skills/verify/scripts/gate_on_base.py --replace 'elif word == gate_compare.ONE_OF_TWO:' 'elif True:' --tests "bin/test tests/skills/test_gate_on_base.py -x -q -p no:xdist"
1 failed, 11 passed in 0.13s
```

```
bin/agentic mutate skills/verify/scripts/broad_gate.py --replace ... (9 pairs) --tests "bin/test tests/skills/test_broad_gate.py -x -q -p no:xdist"
agentic mutate: 9 mutants, 8 red, 1 SURVIVED, 0 with no verdict (247.5s)
```

The survivor was the panel taking the second run's counts for a recorded run; the S2 case now asserts the suite row, and the mutant run again was red:

```
bin/agentic mutate skills/verify/scripts/broad_gate.py --replace 'run=again[1] if again is not None and (passed_again or recorded) else head,' 'run=again[1] if passed_again else head,' --tests "bin/test tests/skills/test_broad_gate.py -x -q -k one_run_of_two"
1 failed, 2 passed in 1.51s
```

```
bin/agentic mutate skills/verify/scripts/gate_file.py --replace ... (5 pairs) --tests "bin/test tests/skills/test_gate_file.py -x -q"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (5.0s)
bin/agentic mutate skills/verify/scripts/gate_report.py --replace ... (3 pairs) --tests "bin/test tests/skills/test_gate_report.py -x -q"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (3.9s)
bin/agentic mutate lib/fields.py --replace ... (3 pairs) --tests "bin/test tests/lib/test_fields.py -x -q"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (3.3s)
```

Runs on the real path, each typed in a repository built in the scratch directory (a pytest command that fails `tests/test_two.py` on the base and on the branch, then a command that starts no pytest and prints one `FAILED` line):

```
bin/agentic gate --base base --record agentory/threads/1799000001-x --keep-output <scratch>/keep1
exit=0, first line: BROAD GATE PASSED   feature @ a175253 against base @ 8bd23ca; the block holds: on-base: `tests/test_two.py`
bin/agentic gate --base base --record agentory/threads/1799000001-x --keep-output <scratch>/keep2
exit=1, first line: BROAD GATE FAILED   feature @ d78a190 against base @ 8bd23ca; no trail/gate.md written
bin/agentic gate --base base --record agentory/threads/1799000001-x --keep-output <scratch>/keep3 --on-base-by-hand apps/a.test.ts
exit=0, first line: BROAD GATE PASSED   feature @ d78a190 against base @ 8bd23ca; the block holds: on-base-by-hand: `apps/a.test.ts`
```

`<scratch>` is the build's scratch directory. Neither run was this repository's broad run.

Suites run once at the phase boundary, in the commands of the plan's *Verified by* cell, each green after the repairs above: `bin/test tests/skills/test_broad_gate.py tests/skills/test_gate_on_base.py tests/skills/test_gate_file.py tests/skills/test_gate_report.py tests/skills/test_chain_check.py tests/lib/test_fields.py -q`, `bin/test tests/text tests/behaviour -q`, `uvx ruff check . && uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check`.

`bin/agentic rules --check` prints `not read: skills/agent-contract/SKILL.md:340` for a line this work does not touch, and ends `all 217 check lines in 74 rule files hold`.

Census of the units this phase adds: `gate_on_base.py` (`left_out`, `named_new`, `judge`), `ON_BASE` and `ON_BASE_BY_HAND` with their specs in `lib/fields.py`, `gate_file.files_value` and the two keyword arguments of `write_gate_file`, `gate_report.recorded_rows`, and `--on-base-by-hand` with `PREFLIGHT_BY_HAND` in `broad_gate.py`; each has a case named above.
