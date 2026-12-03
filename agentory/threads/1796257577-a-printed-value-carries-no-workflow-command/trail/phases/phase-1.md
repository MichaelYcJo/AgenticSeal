# Phase 1: 1796257577-a-printed-value-carries-no-workflow-command

## What this phase found

**The frame holds.** Each coordinate phase 1 builds on was opened at the tree and read as `frame/design.md` states it: the five writers of G6 load `lib/console.py` already, `release_mark.py` loads nothing before it is asked, `tests/conftest.py` removes every `GITHUB_` name at import, and no `ruff` is on this machine, so lint and format ran through `uvx ruff`. No `chosen` row and no handover was left unbuilt.

**Choices taken from the `left to the build` rows.**

- The unit of *Scope* item 2 is `lib/console.py#emit(line, out=print)`. `out` is a callable, so `issue_claims_check.py#report`, which already takes `out`, passes it on, and `chain_check.py`'s notice loop passes a lambda that prints to the stream it chose. Read by the writers and their cases; no other program calls it by name.
- `release_mark.py`'s inline copy is `emit(line)`. It has no guard for a plain line or a line break, since its two lines are always escaped warnings.
- The queue file is `tempfile.mkstemp(prefix="agentic-workflow-commands-")`, read by the wrapper alone.
- The wrapper reads the command's output through a pipe (`stderr=subprocess.STDOUT`) and writes each chunk as bytes, so a byte of either stream reaches the log as the command wrote it.

**A gap of the frame, filled.** H2 says a writer appends the line `workflow_command` formed. `annotate` also returns a plain line outside CI, and `release_completeness_check.py` prints its plain lines in the same loops as its commands. I filled the gap in `emit`: it queues a line only where it opens with `::` and holds no line break, and prints every other line as before. Without the guard a plain line holding a value would be replayed after the resume line, where the runner reads it. What I took: the guard above, in `lib/console.py#emit` and in `tests/lib/test_console.py#Test_emit`. Who reads it: the proofer, against H2's sentence that each queued line is one command whose escape leaves no line break.

**A departure from the plan's phase split.** I first wrote *Scope* item 9, the docstring of `release_milestone.py` and its case, in this phase, and took both back at the last commit. The sentence item 9 asks for says the step's wrapper keeps a value in the milestone report from being read, and that holds only once phase 2 wraps the step, so it stays in phase 2 with the removal of the case's assertion. The two files stand at `7ea0e9a44`.

**What this phase delivers beyond the writers.** *Scope* item 11's probe is the job `stop-probe` of `.github/workflows/test.yml`, which runs only where `github.event_name` is `workflow_dispatch`. It forms `::` and `##[` at run time from `printf` escapes, so no committed line holds a command's spelling whole, prints four control lines outside the wrapper, then runs the wrapper over a `sh -c` that prints the same four and queues one notice whose message holds `100%`. Not run here: the orchestrator dispatches it (`gaps.md`). Phase 2 removes the job.

**How each case was shown red.** `agentic mutate`, with `-x` and `-p no:xdist`, over the committed tree, one guard removed per mutant:

- `lib/stop_commands.py`, nine mutants, nine red: the line break before the resume line removed (S6), the stop line removed (S1), a signal's `128 +` removed (S3), exit 2 for a queue that cannot be made replaced by 0 (S4), the inner-wrapper branch removed (S5), a fixed token (S1's second run), exit 127 replaced by 1 (S3), the queue's name left out of the command's environment (S2), and stderr no longer joined to stdout (S1).
- `lib/console.py#emit`, five mutants, five red: the queue branch removed, the `::` guard removed, the line-break guard removed, the return after the append removed, and the return in the `OSError` branch.
- Each writer, its print replaced by the old `print`: `issue_claims_check.py`, `release_completeness_check.py` (both loops), `rules_notices.py`, `unverified_check.py`, `chain_check.py`'s notice loop, and `release_mark.py`'s two warnings are red under their S7 case. `release_mark.py`'s second mutant, the skipped warning, first SURVIVED, and the S7 case now queues both warnings and holds it. `chain_check.py`'s three `print(CONSOLE.annotate(...))` sites for problems were not mutated one by one: the case drives the notice loop and does not reach those three. They are the same edit as the loop's, read in `git diff`.
- `tests/conftest.py`, the removal of the variable replaced by `pass`: red under the S8 case.

Two cases are not shown red against a guard: `test_refuses_to_print_a_resume_line_for_a_wrapper_a_signal_ended` and `test_refuses_the_command_a_view_of_the_token` pass against any wrapper that adds no handler and puts no token in the environment, so they hold the property, and no one guard of this file's.

**What the narrow runs read.** `bin/test tests/text tests/behaviour tests/lib tests/github tests/skills/test_chain_check.py tests/skills/test_unverified_check.py tests/test_conftest.py tests/test_censuses.py tests/test_workflows.py -q` printed 3681 passed, 16 skipped, none failed, with `gaps.md` and this record written. `bin/test tests/e2e/teammate -q` was not run: phase 1 changes no step of the template.

**The three manual runs of the *Verified by* cell**, on this machine, as typed from the repository root:

- `python3 lib/stop_commands.py printf '%s\n' "$(printf '0.1.0\n::error::forged')" 'skills/##[warning]forged.md'` printed the stop line, `0.1.0`, `::error::forged`, `skills/##[warning]forged.md`, an empty line, the resume line, and exited 0.
- `GITHUB_ACTIONS=true python3 lib/stop_commands.py python3 .github/scripts/issue_claims_check.py --body-file <a body>`, over `Closes #11 and #22 and holds 100%.`, printed the two plain lines, the resume line, then the `::warning::` line with `100%25`, and exited 0.
- `TAG='v1%' REPO=o/r DRY_RUN=1 python3 lib/stop_commands.py python3 .github/scripts/release_mark.py` printed `no mark: ...`, the resume line, then `::warning::release mark skipped: 'v1%25' is not a vX.Y.Z tag`, and exited 0.

**For phase 2.** The wrapper's module docstring states the rule that a step whose output carries a value runs through it, and the exemption line of H3, and names no census, since none exists at this phase; phase 2 adds the census's path to that sentence when it writes the case. The wrapper is `lib/stop_commands.py`, and the writers queue through `AGENTIC_WORKFLOW_COMMANDS` where the wrapper sets it. The suite unsets the variable at import. The `pytest` steps will run the wrapper as `python`: it was run here as `python3` and under `sys.executable` in its cases, and no Windows leg ran it.
