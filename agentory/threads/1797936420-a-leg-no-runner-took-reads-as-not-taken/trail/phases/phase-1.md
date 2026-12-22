# Phase 1: 1797936420-a-leg-no-runner-took-reads-as-not-taken

## What this phase found

**Departure from the frame.** `frame/design.md` scenario S2 opens no log where "H2's list holds such a job, and every other job on it needs that job". Two legs no runner took do not need each other, so the sentence as stated would fail for them. `skills/code-review/orchestration.md` reads "every listed job is such a job or needs one" instead. Grounds: the reading of H2 says each such job names no defect of the work (`frame/plan.md` A3).

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- Wording and paragraph cut: the dispatched-run text of `skills/code-review/orchestration.md` is cut in two bold-led paragraphs, the list and the no-runner reading first, then every other failure. The exit 1 row of `skills/code-review/gate-to-pull-request.md` states the no-runner case before its older sentences.
- The script's code: `.github/scripts/broad_gate_job.py` builds each line in a helper, `_line`, and names the value `NOT_TAKEN`. New cases, none extended.
- Further statements of R1, R2 or R3 outside the policy root: the searches below found none that needed a rewrite. The proofer of the first round reads this.

**Seen red**, the cases against the four changed files as `ea3793464` holds them:

```
agentic red --from ea3793464 --tests "bin/test tests/github/test_broad_gate_job.py tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_a_declaring_repository_takes_no_broad_run.py -q" .github/scripts/broad_gate_job.py skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md docs/releasing/branch-and-release.md
agentic red: red (exit 1 with the paths as ea3793464 holds them, exit 0 at HEAD 2a16e1d4d; 0 of 4 paths did not stand at ea3793464, and 0 files of HEAD's were taken out; 3.5s)
```

**Mutation claim** for the unit that adds behaviour, the bracket on an `abandoned` result; the change touches no seam:

```
agentic mutate .github/scripts/broad_gate_job.py --replace 'if result == NOT_TAKEN:' 'if False:' --replace 'if result == NOT_TAKEN:' 'if True:' --replace 'NOT_TAKEN = "abandoned"' 'NOT_TAKEN = "abandon"' --tests "bin/test tests/github/test_broad_gate_job.py -x -q -p no:xdist" --out "<scratch>/mutants-job"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (3.0s)
```

**Runs of the plan's *Verified by* cell** (`executed` at `2a16e1d4d`):

- `bin/test tests/github/test_broad_gate_job.py tests/text tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` printed `871 passed, 1 warning`. It ran on the tree that `2a16e1d4d` then committed.
- `LINT=success PYTEST=success PYTEST_WIDE=abandoned VERSION_SKIP= BASE_REF= python3 lib/stop_commands.py python3 .github/scripts/broad_gate_job.py` exited 1 and printed `pytest-wide: abandoned (not taken: no runner took at least one of its jobs)`.
- The command of H2 on run 51026759541, attempt 1, listed `pytest (macos-latest, 3.12, 10)` with `cancelled`, 0 and 0, beside `broad gate` with `failure`.
- The `Fast checks` command, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, exited 0. It names one line it did not read, in `skills/agent-contract/SKILL.md`, which this work does not change.

**Account of the search** (contract rule 19). The facts: what the `broad gate` job prints and fails on, what the orchestrator does with a failed run and a cancelled check, and what answers a red required check.

```
git grep -l -i -e 'no runner' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'abandoned' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'timed out or' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'cancelled' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'required check' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'turns it green' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'failed check' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'failed jobs' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'gh run rerun' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -e 'dispatched run' -- . ':!agentory/threads' ':!docs/experiments'
```

Places left standing that the frame's tables do not name as `stands`:

- `agents/proofer.md`, `bin/test`, `bin/test.cmd`, `docs/releasing/release-checklist.md`, `docs/releasing/branch-and-release.md` line on `dist`, `tests/requirements.txt`, `tests/run_tests.py`, `skills/verify/scripts/gate_compare.py`: "no runner" means a test runner or a machine, not a job GitHub left untaken.
- `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, `tests/skills/test_deferral_check.py`: the same other sense.
- `tests/skills/test_agentic_pytest_record.py`: "abandoned" is about a record a guard dropped.
- `.github/workflows/publish-release.yml`, the other `if:` lines of `.github/workflows/test.yml`, `tests/behaviour/test_a_release_publishes_its_note.py`, `tests/behaviour/test_release_hygiene.py`, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py`, `tests/text/test_the_rules_have_one_owner.py`: about a cancelled run or a `cancelled()` condition, which this work does not change.
- `lib/rerun_wait.py`: what `Rerun wait` declares, which does not change.
- `skills/verify/orchestration.md` *The broad gate*: the returns it counts are failures sent to a fix pass or a repair, which a job no runner took never is.
- `skills/implement/orchestration.md`, `skills/implement/before-the-preflight.md`, `tests/behaviour/test_the_inspector_inspects.py`: they cite the dispatched run and state no condition of it.
- `skills/code-review/gate-to-pull-request.md`, its statements on a dispatched run outside the exit 1 row: they cite the section and state no condition on a job no runner took.

The two reads of `skills/implement/sentences-against-the-code.md` found one sentence to correct, the departure above, fixed at `2a16e1d4d`.
