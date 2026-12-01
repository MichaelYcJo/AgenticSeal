# Phase 2: 1796098499-a-new-subject-lives-in-its-own-module

## What this phase found

**The frame holds against the tree at `19a173fd` for this phase.** G6 holds: the gate keeps the chain arm's output in a file, so the gate reads the reading itself. G7 holds: `skills/code-review/scripts/pr_body.py` copies each run block whole, and it is unchanged; the A6 case and the run below show the `grew:` line reaching the body. G8 holds: before this phase `lib/fields.py` refused the line as no field of a run block. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*. The row of `gaps.md` `## Not done` that left A13 for a decision now states D15 of `frame/plan.md`, in the phase's first commit.

**Phase 1's sentences on the guide now hold.** The `guide` row and the second bullet of `templates/setup/config.md` *File length*, and the key's row in `skills/config/SKILL.md`, said the check names each grown file. The check now does, by the notice below.

**Decision: the grown file's notice is a sentence of the reading, and the check's arm gains no code.** `lib/file_length.py#read` appends one notice per grown file, at the file's own path, after its notices at the config. `skills/code-review/scripts/chain_check.py#file_lengths` already prints every notice of the reading, so only its docstrings change. Grounds: D5 keeps the subject's logic in `lib/file_length.py` and gives the check the wiring alone, and H3 places the notice at the file's path. Judged against D5 and H3.

**Decision: the reading gives the guide it read.** `Reading` gains a last field, `guide`, which defaults to None, so the gate can write `past <guide>:` without reading the key a second time. A reading that counts nothing gives None. The existing cases that build a `Reading` of five fields still compare equal. Judged against H2 and H4.

**Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- *The text of each refusal, each notice and each line of the gate's report.* The check's notice is `lib/file_length.py#GREW`: "4 lines, up from 0 at the merge base: the change grew it past the `guide` of 3 that `File length` sets, which refuses nothing; whether the file still holds one subject is judged at review". Its run "the change grew it past the `guide`" stands in no other line of the check. The gate's line is `skills/verify/scripts/broad_gate.py#GREW_LINE`: "grew past the `guide` of 3 that `File length` sets: `src/a.py`, 6 lines".
- *Where the lines of A5 stand, and how `broad_gate.py` reaches the reading.* The gate loads `lib/file_length.py` through `lib/sibling.py` and calls `read` with the root `agentory_home` resolves and the merge base of HEAD and the resolved base commit, once per run, after the arms. The lines stand after a blank line below the rest of each form. In the passing form they stand above the line on an uncommitted `trail/gate.md`.
- *The names of the test files and the split of the cases.* The `grew:` line's cases stand in `tests/lib/test_fields.py` `Test_read`. The notice's case stands in `tests/lib/test_file_length.py` `Test_read` and in `tests/skills/test_chain_check.py` `Test_main`. The gate's cases stand in `tests/skills/test_broad_gate.py`: `Test_write_gate_file`, two new classes `Test_grew_value` and `Test_grew_lines`, and `Test_gate`. A6 stands in `tests/skills/test_pr_body.py` `Test_main`. Judged against `CONTRIBUTING.md` *The test layout*.

**Decision: a path the `grew:` line cannot hold keeps its report line.** H4 has the line leave out a path holding a backtick or a line break, and the report name it as left out. The report writes such a path as JSON writes a string, so the line stays one line, and appends "its path holds a backtick or a line break, so a recorded run leaves it out of the `grew:` line". The preflight prints the same words, since it writes no record. Where every grown path is left out, the run block holds no `grew:` line, as H4's shape needs one entry or more. Judged against H4.

**Decision: the `grew:` line's shape refuses a count of 0 and a leading zero.** A grown count is past a guide of 1 or more, so the shape reads the guide and each count as `[1-9][0-9]*`. A path is any text between two backticks with no backtick and no line break in it. Judged against H4.

**The texts this phase changes outside the code.** `templates/setup/config.md` *File length* says the gate names each grown file in every form and writes them as the `grew:` line, which `agentic pr-body` copies. Its paragraph on the version line, and the header of `templates/setup/hygiene.yml`, add that an earlier release's check refuses a run block holding a `grew:` line (A11, *Operational impact*). The comment of the check's step in `templates/setup/hygiene.yml` adds that the check names each grown file. `.github/workflows/hygiene.yml` states nothing this phase changes: its step's comment names the template as its one source.

**A11's second half was run, though no case holds it** (executed). In the scratch repository below, the check of the installed plugin 0.44.1, a build from before this work, refused `trail/gate.md` line 5, the `grew:` line: "is no field of a run block, which takes `run:`".

**Where each case stands, and what it was seen red against** (executed).

- `tests/lib/test_fields.py`, the three `grew:` cases: written before the key, 13 failed. The cases of the shape and of a second line were then shown red with their guard broken, below.
- `tests/lib/test_file_length.py` `test_accepts_each_grown_file_as_one_notice_at_its_path`: failed against phase 1's reading at `found.guide`, an `AttributeError`.
- `tests/skills/test_broad_gate.py`: written before the code, nine of the ten cases then new failed, on `write_gate_file`'s fourth argument and on the names `grew_value`, `grew_lines` and `GREW_LINE`. The tenth, `test_names_no_file_where_none_grew_past_the_guide`, holds that nothing is named, and its red is a mutation below. So is the red of `test_refuses_a_path_the_grew_line_cannot_hold_naming_it_left_out`, split out later from the accepting case of `Test_grew_lines`.
- `tests/skills/test_chain_check.py` and `tests/skills/test_pr_body.py`: their red is the reading's and the reader's guard broken, below, which is the code each stood on before this phase.
- `tests/behaviour/test_this_repository_passes_its_own_checks.py::Test_agentic_layout` refused `Test_grew_lines` for having no `test_refuses_` case. The case of a path the line cannot hold left the accepting case for a case of its own.

**Mutation, one command each, at `4ce54bfc`, the last two at `7052c83a`** (executed). Each run's verdict was read, and `git status --short` printed nothing after the runs. For the cases that hold that something is not named, the failing line was read for the guard the case names.

| File | Break | Cases | Verdict |
|---|---|---|---|
| `lib/fields.py` | the `grew:` key renamed out of the run block | `test_fields.py -k grew_line_after_the_run_line`; `test_pr_body.py -k grown_files`; `test_broad_gate.py -k grew_line_after_the_run_line` | red, each |
| `lib/fields.py` | the shape turned to any text | `-k grew_value_outside_its_shape` | red |
| `lib/fields.py` | the refusal of a second key removed | `-k second_grew_line` | red, at the block read with both lines |
| `lib/fields.py` | a count taking a leading zero | `-k "grew_value_outside_its_shape and leading"` | red |
| `lib/file_length.py` | the grown files' notices dropped | `test_file_length.py -k grown_file_as_one_notice`; `test_chain_check.py -k grew_past_the_guide` | red, each; the second at `named == grown` with no line named |
| `lib/file_length.py` | the guide left out of the reading | `-k grown_file_as_one_notice` | red |
| `lib/file_length.py` | the guide's test turned to take every count | `test_broad_gate.py -k names_no_file_where_none_grew`; `test_chain_check.py -k grew_past_the_guide` | red, each: the first at `"src/short.py" not in out`, the second naming `src/to_guide.py` |
| `lib/file_length.py` | the test that the file grew turned to true | `test_chain_check.py -k grew_past_the_guide` | red, naming `src/same.py` and `src/shrank.py` |
| `skills/verify/scripts/broad_gate.py` | the report lines emptied; then each of the three forms' lines taken out alone | `-k every_form`, narrowed to the form | red, each |
| `skills/verify/scripts/broad_gate.py` | the `grew:` value not handed to the record | `-k "every_form and broad and passed"` | red |
| `skills/verify/scripts/broad_gate.py` | `write_gate_file` dropping the `grew:` pair | `-k grew_line_after_the_run_line` | red |
| `skills/verify/scripts/broad_gate.py` | the last block's run never read as the same | `-k second_grew_line_for_one_run` | red, at two `grew:` lines |
| `skills/verify/scripts/broad_gate.py` | `_left_out` false; then the backtick, the line feed and the carriage return each taken out of its test alone | `-k "Test_grew_value or Test_grew_lines"`, then `-k backtick_or_a_line_break` | red, each, at the value naming that path |
| `skills/verify/scripts/broad_gate.py` | the entries joined by a space | `-k readings_order` | red |
| `skills/verify/scripts/broad_gate.py` | the JSON spelling of a left-out path taken out; then `LEFT_OUT` taken out | `-k Test_grew_lines` | red, each, at `test_refuses_a_path_the_grew_line_cannot_hold_naming_it_left_out` |
| `skills/verify/scripts/broad_gate.py` | the merge base never asked, so no fork | `-k every_form` | red |

**Runs on the real path, in a scratch repository** (executed). Its `agentory/config.json` holds `Mode`, its own `Broad gate` of `python3 -c pass`, both language keys and a `File length` key with a `guide` of 3 and `paths` of `src/**`. `main`, pushed to a bare `origin`, holds `src/a.py` of 2 lines, `src/same.py` of 5 and `src/small.py` of 1. `feature/x` grows `src/a.py` to 6, adds `src/new.py` of 5, grows `src/small.py` to 3 and adds a work item whose routing names the branch, with `pr.md`, `changelog.md` and `gaps.md`. Each command was the tree's `bin/agentic`.

- `agentic gate --preflight --base origin/main` exited 0. Its stdout opened `PREFLIGHT PASSED` and named `src/a.py`, 6 lines, and `src/new.py`, 5 lines, past the guide of 3. It named neither `src/same.py` nor `src/small.py`. The chain arm's kept output held the check's two notices at `src/a.py:0` and `src/new.py:0`.
- `agentic gate --base origin/main --record <item>` exited 0. Its report opened `BROAD GATE PASSED` and held the same two lines, and the run block it wrote reads `run: b9d975a against 8bcb01f` then `` grew: past 3: `src/a.py` 6, `src/new.py` 5 ``. A second run over the same tree exited 0, and the record still held one `grew:` line (A15).
- With the record committed, `agentic pr-body <item> --body <file> --base origin/main` exited 0, and the body's broad gate section holds the `grew:` line as written. The same command with `--check` exited 0 and printed `matches:`.
- The workflow's own command line, `python3 skills/code-review/scripts/chain_check.py --baseline origin/main`, with `GITHUB_EVENT_PATH` naming a ready payload that holds that body, printed the two notices and no line on the body or on `trail/gate.md`. It exited 1, on the inspection arm alone, since the scratch item has no `inspection.md`.

**The phase-boundary set** (executed, at `4ce54bfc`). The set is each test file that `git grep` over `tests/` finds naming a changed path, `tests/text`, `tests/behaviour` and `tests/test_workflows.py`, run as `bin/test <files> -q`. It gave 3313 passed, 12 skipped and the one layout failure above. After `7052c83a`, `bin/test` on `tests/skills/test_broad_gate.py`, `tests/lib/test_file_length.py`, `tests/skills/test_chain_check.py` and `tests/behaviour/test_this_repository_passes_its_own_checks.py` passed 540 with 1 skipped, and `bin/test tests/text tests/behaviour -q` passed 956 with 11 skipped. `uvx ruff check` and `uvx ruff format --check` on the nine Python files the phase changed passed.

**No keep file.** The phase renames and moves nothing, so it adds, changes and removes no line of a keep file.
