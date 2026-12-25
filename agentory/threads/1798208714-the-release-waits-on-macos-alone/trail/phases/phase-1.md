# Phase 1: 1798208714-the-release-waits-on-macos-alone

## What this phase found

**The frame holds, with one statement R1 did not list.** `tests/text/test_a_declaring_repository_takes_no_broad_run.py` pins the sentence of `docs/releasing/branch-and-release.md` that excepts a `pytest` leg no runner took. The R1 row rewrites that sentence and names no case, and neither search of the frame prints the case. The case now pins "a `pytest` leg other than macOS".

**Gap filled: the leg of the push ran past its time.** S9 of `frame/design.md` states the leg of the push "not taken", and S8 does not say what follows where it gave no result for another reason. The box of *After the merge* reruns it once where it "was not taken either, or ran past its time", as S7 treats the two before the merge (`frame/design.md`, H4: both give no result of the suite). The orchestrator reads the box.

**Choice taken (`left to the build`: wording, and the names of the case and constants).** H4 is written as one `--jq` expression broken inside its single quotes, so it holds no backslash; the spawn asked for that form where it reads as well. The test names are `section_of`, `MACOS_LEGS`, `WAIT_COMMANDS`, `MACOS_COMMAND`, `MACOS_SENTENCES`, `test_the_checklist_holds_the_commands_of_the_release_wait` and `test_the_checklist_says_who_reads_the_macos_leg_and_what_follows`.

H4 was run once, `executed`, with `<commit>` as `b0cc1e15e` (the tip of `origin/main` at the build): it printed `completed`, `cancelled` and the job's address. At a commit no run read, it prints nothing.

The case of the legs by job was seen red against the workflow before the change:

```
bin/agentic red --from d7c6c243b --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k 'release_branch_runs_ubuntu'" .github/workflows/test.yml
agentic red: red (exit 1 with the paths as d7c6c243b holds them, exit 0 at HEAD b13a4a49c; 0 of 1 paths did not stand at d7c6c243b, and 0 files of HEAD's were taken out; 1.8s)
```

The cases that read the checklist were seen red against the checklist before the change:

```
bin/agentic red --from d7c6c243b --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k 'who_reads_the_macos or commands_of_the_release'" docs/releasing/release-checklist.md
agentic red: red (exit 1 with the paths as d7c6c243b holds them, exit 0 at HEAD b13a4a49c; 0 of 1 paths did not stand at d7c6c243b, and 0 files of HEAD's were taken out; 1.8s)
```

Each pinned sentence and each command block was also seen red when taken out alone. `<scratch>/mut.py` hands `agentic mutate` one `--replace <text> ""` for each entry of `MACOS_SENTENCES` and for each of the two command blocks:

```
.venv/bin/python <scratch>/mut.py
agentic mutate: 26 mutants, 26 red, 0 SURVIVED, 0 with no verdict (18.5s)
```

The refusal of `pytest-macos` in a `needs:` was seen red with the job added to the gate's list; the failing line read `these jobs wait for the macOS leg: ['broad-gate']`:

```
bin/agentic mutate --replace 'needs: [version-only, lint, pytest, pytest-wide]<newline>' 'needs: [version-only, lint, pytest, pytest-wide, pytest-macos]<newline>' --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -x -q -k broad_gate_is_one_job" .github/workflows/test.yml
red: the cases failed against the mutation (exit 2) (1.3s)
```

### The account of the search

```
git grep -n -i -E 'macos[- ]leg|macOS and|and macOS|macOS at|macOS as|macOS in|pytest[-_]wide|WIDE_(IF|LEGS|INPUT|NAME)|two (wide )?legs|(both|those) legs|every leg\b' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
git grep -n -i -E 'no run found' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
git grep -n -i -E 'suite is red|every leg' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
git grep -l -i -E 'no runner took' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
git grep -l -i -E 'pr-wait|gh pr checks' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
```

What the first two print and the build leaves is what the frame's R1 and R2 rows mark as standing, and what the build wrote. Of the other three:

- `.github/scripts/version_only.py`, `tests/github/test_version_only.py`: say the release pull request runs every leg, which it still starts.
- `tests/lib/test_console.py`, `tests/lib/test_gitcmd.py`, `tests/skills/test_broad_gate.py`, `tests/github/test_release_report.py`, `tests/github/test_broad_gate_job.py`, `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py`, `tests/workflows.py`: say what a case or a reader does on each leg, which does not turn on who waits for macOS.
- `skills/code-review/`, `skills/implement/`, `skills/config/`, `skills/core/`, `agents/inspector.md`, `lib/`, `templates/setup/config.md`, `README.md`, `README.ko.md`, `docs/running/`, `docs/checks/`: state what `agentic pr-wait`, `agentic pr-merge` and a dispatch do in any repository, which ship unchanged (`frame/design.md` *Scope*, Out).
- The remaining files under `tests/` that the last two searches print: hold those texts and scripts.
