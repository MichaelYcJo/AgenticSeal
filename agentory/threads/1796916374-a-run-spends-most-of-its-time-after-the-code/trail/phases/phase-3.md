# Phase 3: 1796916374-a-run-spends-most-of-its-time-after-the-code

## What this phase found

**Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.** The frame holds for this phase, and the build keeps H2 and the `chosen` row on a module of its own as stated. At `fec72f1b0`, `docs/experiments/2026-12-10-iadd-against-vanilla/` held `timeline.py` and `active.py` as `frame/plan.md` *Technical context* names them, and no `records.py`. No tracked `.py` had the stem `records`. `agentory/follow-up.md` holds no item this work is the prerequisite of. The frame names no keep file for this phase.

**The choices of the `left to the build` row on names and test files.** The tables are titled *Output tokens and model minutes by what the turn wrote*, *The work item's records written, by file*, *What each segment read*, *The commits of `<base>..HEAD`* and *The records at HEAD, by section*, and a `## Left out` section names each table the script could not print. A segment is named `the session`, or `<agent type>: <description>` from the subagent's `.meta.json`, and the run's rows are named `the run`. The kinds a turn wrote are `thinking`, a record of a work item by Write or Edit, code, tests and scratch files, `git commit`, other shell commands, a hand-back, a report or a note, spawn prompts and messages to agents, and other tool calls. Each is the class of design G3, with two splits: the session's text blocks join the agents' hand-backs, and calls such as `Read` have a row of their own. The cases stand in `tests/docs/test_records.py`. `CONTRIBUTING.md` *The test layout* gives that path for a module at `docs/...` with the stem `records`. It declares `TARGET`, holds `Test_main` for the one public function, and ends with `test_census`.

**A choice no row names: `--clone` without `--base` is a usage error.** H2 gives the two flags together. The script refuses either one alone through `argparse`, which exits 2 before any file is read. No reader of H2 passes one alone, so no reader breaks on it.

**A choice no row names: a command that runs `git commit` is no read of the records.** Such a command often names the records it stages. Its output is the commit's summary, and on owlery#1130 a compound command's output also held plugin text or a gate's report. Counting that output as a read added 7,867 characters to the session's reads there. The case's fixture commits a record by its path, and the session's row pins that the commit's output is not counted.

**The run on the real path, design row A7.** `python3 docs/experiments/2026-12-10-iadd-against-vanilla/records.py <owlery#1130's session transcript> --clone <its clone> --base 7ec7c12f` ran on the machine that builds and exited 0. The transcript was `02fd9287-b210-400d-8644-3b05e574a087.jsonl`, under `~/.claude/projects/`, with its four subagents. The clone was the run's own, at `fcb1047c`. It printed the five tables, with no `## Left out` section. A transcript path that does not exist exited 2, and its stderr names the path. Set against `frame/design.md`:

- G3: the run's rows for thinking, records, code, commits and spawn prompts are G3's to the token and the minute: 99,345 (39.3%, 15.0 min), 40,065 (15.9%, 5.3 min), 17,762, 10,774 and 4,324. The records by file are G3's second table's: `trail/rounds/round-1.md` 8,667, `inspection.md` 5,403 and `trail/phases/phase-1.md` 2,617. The shell commands other than a commit are 56,318 tokens and 8.2 minutes, against G3's 56,319 and 8.4. The hand-backs, reports and notes are 22,467, against G3's 17,924 for an agent's hand-back. The script's class also holds the session's text blocks, 4,172 tokens of it, and the agents' segments hold 18,295.
- G4: 16 commits, 11 of them touching the work item's records alone.
- G6 and G7: `trail/rounds/round-1.md` is 24,406 bytes, with 6,373 of `What matched:` lines, 1,761 of `Why it matters:` and 5,923 of `iadd` blocks. `inspection.md` is 11,967 bytes.
- G5: the proofer's records read are 55,527 characters of 255,949, and the fold's are 94,720 of 144,214, as G5 gives them. The session's are 80,430 against G5's 101K, and the inspector's are 30,612 against G5's 50K. Over the run they are 282,773 against G5's 321K. A per-call comparison with the design's probe found three causes. First, the probe's file-name pattern had no boundary. So it counted two calls of plugin text as records: the session's call that printed `templates/records/sdd-routing.md` and `skills/implement/routing-question.md` (13,519 characters), and the inspector's call that printed `docs/forms/the-inspection.md` and `templates/records/sdd-inspection.md` (19,807). Second, the probe counted the output of a commit command that named a record by its file name, and the script counts none (above). Third, the script counts a command that reaches the work item's directory through a shell variable or a `cd`, which the probe did not (1,635 and 481 characters). The comparison is `executed`, by `crafter-3/compare_reads.py` in this work item's scratch directory. That script loaded the probe from the framer's scratch directory and the script from the tree, and printed each call the two class differently. G5 is a statement of `frame/design.md` that this phase does not write.

**Seen red, contract rule 15.** The cases were written first. Run before the script existed, `bin/test tests/docs/test_records.py -q -p no:xdist` stopped at collection on the missing file. The case on a commit's output was added after the first green run, and shown red against the script without the guard: `test_accepts_a_run_and_its_clone` failed on `| the session | 1,420 | 400 | 28.2% | 1,000 |`.

**Mutation, `agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/records.py` with `--tests "bin/test tests/docs/test_records.py -q -p no:xdist -x"`, at `3fd3c3617`.** It printed `15 mutants, 15 red, 0 SURVIVED, 0 with no verdict`. The mutants took out, one at a time:

- the guard on a commit's output;
- the thinking share of a turn's minutes;
- the charge of a write to the record it wrote;
- the time of the entry before a turn;
- a `Read` of a record by its path;
- a read of the plugin's text;
- the test that a commit touches the records alone;
- the `iadd` fence;
- the `What matched:` pattern;
- a paragraph's continuation line;
- the `rejected` cell;
- the line that names the subagents as left out;
- exit 2;
- git's exit code;
- the `## ` section heading.

**Left as it stands: `docs/experiments/2026-12-10-iadd-against-vanilla.md`.** Its *Method* lists the scripts of its own runs, and `records.py` measures the runs after this release. The spawn kept this phase's writes inside the experiment's directory, so the file stands, and the script's docstring states its method.

**Phase boundary set.** The phase changed `docs/experiments/2026-12-10-iadd-against-vanilla/records.py`, `tests/docs/test_records.py` and this work item's records. The search for test files outside `tests/text` and `tests/behaviour` that read the experiment's directory or this repository's work-item records found none that reads either: those that name `experiments` or `threads` build their own fixture trees. So the set is `tests/docs/test_records.py` and the tree-wide files, all of the one suite `bin/test` runs, the suite the *Verified by* cell names. The run and its result are in the crafter's hand-back.
