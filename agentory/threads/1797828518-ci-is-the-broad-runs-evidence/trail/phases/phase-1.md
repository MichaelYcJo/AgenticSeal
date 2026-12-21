# Phase 1: 1797828518-ci-is-the-broad-runs-evidence

## What this phase found

**Decisions the orchestrator gave the build after the frame, judged against the owner's answers of 2026-12-21 and not yet in `frame/design.md`.** H2 is built as follows. The key is `Test runner`, and its value is `local`, which an absent key reads as, or the name of one CI check exactly as `gh pr checks` lists it, with no prefix, not empty, with no line break and no blank at either end. An empty value, a JSON boolean and any value that is no string are refused, so a mistyped `local` reads as a name and `agentic pr-wait` exits 1 naming the missing check. Only a person writes a check's name, and no party proposes one; `templates/setup/config.md` *Test runner* and the key's row and edit item of `skills/config/SKILL.md` say so. The module keeps the name `lib/broad_gate_check.py`, because phase 2 and the frame cite that path and it answers for the check that carries the broad gate. `skills/implement/bootstrap.md`, which would write `local` into a new repository, is outside phase 1's *Scope* and is in `gaps.md` *Not done*.

**Departures and gaps filled.**

- The job's script is `.github/scripts/broad_gate_job.py`, a script and not a `run:` step (*left to the build*), and a case runs it in a process. Its first name collided with `skills/verify/scripts/broad_gate.py` under `agentic layout`, which then wants both test files named by their directories.
- Where the key names a check, `agentic pr-body` also leaves out the section `## Failing at the base` and the release note on stderr, since both read `trail/gate.md`, which H6 says no line of stands in the body.
- The broad gate arm reads the key from the root on disk, as `file_lengths` reads its key, and `agentic path` derives the root from the work item's directory two levels up; a gate record to come is drawn by neither, and `_gate_owed` stays as it was, since the arm answers no problem where a check is named.
- `docs/running/what-a-script-gates.md` gained the key in the `agentic pr-merge` and `agentic path` rows too, beyond the three operations of `## Rule changes`, because those rows state the old reads. The paragraph added to `docs/checks/the-pull-request-check.md` also says `local` reads as an absent key, which the frame's `to` does not.
- `templates/setup/config.md` words what the pull request's check does in its own words: the frame's `to` in `docs/checks/the-pull-request-check.md` and a first draft of the section shared a run the pull request's check prints a notice for.
- A notice the real-path run printed names a pin the `to` of `docs/releasing/branch-and-release.md` takes out: `tests/text/test_the_person_is_told_where_each_issue_stands.py:49` holds "the pull request's checks". That operation is phase 2's, which reads it.

**Real path.** `python3 skills/code-review/scripts/chain_check.py --baseline release/next --inspecting` ran in a scratch clone of this branch (the base ref cut at the commit this branch was cut from) whose `agentory/config.json` named a check in the key. It printed one notice at `agentory/config.json:0` naming the key and the check, and no line about `trail/gate.md`. With the key left out, the same run printed the line of `git carries no gate record` for this work item. The run's other lines belong to a work item still being built, and it exited 1 under `--inspecting`'s strict reading.

**Suites.** The set is the files this phase changed and every test file that names a path it changed, 102 files, under one command, `uv run --no-project tests/run_tests.py -q <the files> tests/behaviour/test_chain_hooks_hardening.py`. Its last run printed `1 failed, 4888 passed, 26 skipped`: `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, a run of 16 words that `skills/config/SKILL.md` copied from the key's section, repaired in the last commit and run again with `tests/text/test_the_settings_have_a_front_door.py` (`30 passed`). The first run of the set failed at `tests/behaviour/test_chain_hooks_hardening.py`, which asks every work item that reached the ladder for a `gaps.md`; the file is written in the commit that closes the phase. `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, the `Fast checks` key's command, exited 0 at the last commit of the phase. The full suite, the repository-wide lint and the typecheck are the broad run's, and the Windows legs are the pull request's.

**Mutation claims.** Each batch is one `agentic mutate <file> --replace <old> <new>... --tests "<runner> <cases> -x -p no:xdist"` call, and each printed its last line below. `lib/broad_gate_check.py` (the `local` comparison, the `strip` comparison, the line-break test, the empty test):

```
agentic mutate lib/broad_gate_check.py --replace ... --tests "uv run --no-project tests/run_tests.py -q tests/lib/test_broad_gate_check.py -x -p no:xdist"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (3.7s)
```

`.github/scripts/broad_gate_job.py` (each leg's result and the two skip reasons), with `tests/github/test_broad_gate_job.py`:

```
agentic mutate .github/scripts/broad_gate_job.py --replace ... --tests "uv run --no-project tests/run_tests.py -q tests/github/test_broad_gate_job.py -x -p no:xdist"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (1.7s)
```

`.github/workflows/test.yml` (the `if`, the `needs:` list, the `PYTEST_WIDE` value), with `tests/text/test_ci_gives_the_checks_what_they_need.py`:

```
agentic mutate .github/workflows/test.yml --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/text/test_ci_gives_the_checks_what_they_need.py"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.6s)
```

`skills/code-review/scripts/pr_wait.py` (`decide`'s required read, the none-listed line, the skipped bucket, the call from `main`, the refusal of the key), with `tests/skills/test_pr_wait.py`, and `pr_merge.py` (the three places the check reaches the wait, the seam from the merge to the wait), with `tests/skills/test_pr_merge.py`:

```
agentic mutate skills/code-review/scripts/pr_wait.py --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_pr_wait.py"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (10.6s)
agentic mutate skills/code-review/scripts/pr_merge.py --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_pr_merge.py"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (42.1s)
```

`chain_check.py#broad_gate` (the declared branch, the refusal branch, the notice, the path in the refusal), with `tests/skills/test_chain_check.py -k Test_broad_gate`:

```
agentic mutate skills/code-review/scripts/chain_check.py --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_chain_check.py -k Test_broad_gate"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (5.1s)
```

`run_path.py` survived twice in its first run, and each survivor was answered. The condition `not declared` before `_gate_owed` was redundant, since the arm answers no problem where a check is named, so it was removed; a gate record with no run block stood unheld, so a case holds it and the mutant on that return was shown red after:

```
agentic mutate skills/code-review/scripts/run_path.py --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_run_path.py -k Test_flow"
agentic mutate: 5 mutants, 3 red, 2 SURVIVED, 0 with no verdict (288.5s)
red: the cases failed against the mutation (exit 1) (1.3s)
```

`pr_body.py` (the section's replacement, the left-out section and release note, the three places the refusal is raised, its path), with `tests/skills/test_pr_body.py`; its release-note mutant survived the first run, a case now holds it and the mutant was shown red after:

```
agentic mutate skills/code-review/scripts/pr_body.py --replace ... --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_pr_body.py"
agentic mutate: 7 mutants, 6 red, 1 SURVIVED, 0 with no verdict (114.4s)
```

**The next phase needs** the key's name, `Test runner`, its value `local` or a check's name, the job `broad gate` of `.github/workflows/test.yml`, the module path `lib/broad_gate_check.py` and the job's script `.github/scripts/broad_gate_job.py`. This repository does not declare the key yet (*Scope* item 13).
