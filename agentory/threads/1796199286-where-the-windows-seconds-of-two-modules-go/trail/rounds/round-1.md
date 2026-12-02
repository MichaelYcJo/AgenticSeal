# Review round 1: 1796199286-where-the-windows-seconds-of-two-modules-go

```iadd
target: 0778eaa89 against release/next
```

The round read the branch against its merge base with the release branch, `7a86a7be3`, in a `git clone --no-local` at the target. `git log 7a86a7be3..release/next` printed nothing, so no merge of the base is in the range. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, both phase records and the aid at `8057000d2`, all of them whole at the target. There is no earlier round, so nothing is carried from one. The frame's G1, G2, G3, G7 and G10 are carried as the framer's coordinates and were not re-derived. G4 and G6 were re-derived (see *Confirmations*).

## Findings

### 1. Two issue drafts tell a later run to compare a union sum with a `call`-only figure, so an unchanged module reads as 6.5 s and 48.7 s slower

```iadd
severity: should
kind: handover mismatch
location: `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/trail/phases/phase-2.md:522`, `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/trail/phases/phase-2.md:536`, `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/trail/phases/phase-2.md:499`, `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/trail/phases/phase-2.md:526-530`
evidence: executed `python3 -I -c 'import json,sys;u=json.load(open(sys.argv[1]));m="tests/skills/test_chain_check.py::";a=sum(v for k,v in u.items() if k.startswith(m+"Test_records::"));t=sum(v for k,v in u.items() if k.startswith(m));print(sys.argv[2],round(a,2),round(t-a,2))' <runs>/<run>/test-durations/.test_durations <run>` for r1, r2 and r3, which printed `r1 81.02 183.69`, `r2 83.85 217.37` and `r3 87.6 265.67`; executed `python3 -I <scripts>/checks.py <runs> <base>/.test_durations r1 r2 r3`, whose r2 `call` line for `test_chain_check.py` holds `their_call_s: 168.7` over `cases_not_running_python: 299` and the class row `["Test_records", 19, 77.3, 306]`; read `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/frame/design.md:67`, `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/frame/design.md:52`
```

Why it matters: H5 asks each draft for "the runs and the command that would show the saving". Row A3 asks for "how a later run would show the saving". Both drafts name a union sum as that command. A union entry holds a case's setup, call and teardown (G4, and A2 of the reading, which found the entries equal to the three phases to 0.0 s). The baselines the drafts give beside those sums are `call` seconds alone.

- Draft 1 (`phase-2.md:522`) says to sum the `Test_records::` entries of a later union "against 77.3 s here". In r2 that sum is 83.85 s (81.02, 83.85 and 87.60 s over the three runs). 77.3 s is the class's `call` seconds alone. So a later run with no change reads 6.5 s slower than the baseline, which is about two fifths of the 16.0 s the class varies over the three runs.
- Draft 2 (`phase-2.md:536`) says to take the module's union total less the `Test_records::` entries "against 168.7 s here". In r2 that figure is 217.37 s (183.69, 217.37 and 265.67 s). 168.7 s is the `call` seconds of the 299 cases that start no `python` process. The union figure covers 303 cases, among them the four non-`Test_records` cases that start `python` (2 of `Test_module`, 1 of `Test_main`, 1 of `Test_parity_readers`, which this round recounted from the records), and it holds every case's setup. An unchanged module reads 48.7 s worse. Each 100 fewer processes saves 5.8 s by the draft's own figure, so the gap swamps the saving the draft asks a later run to show.
- Draft 2 also names "the count of `git` processes of a local run with the method of #1604" as a second way to show the saving. It gives no baseline for that count. The reading's own A4 section says #1604's method was not opened and that its 1,704 does not match the aid's 3,079. A reader therefore has nothing to compare that count with.

The person who answers Q1 opens these drafts as issues, and whoever builds them measures by them. Reading the instruction as written, they would report a regression where nothing changed. Recommendation 2 (`phase-2.md:499`) and Draft 2's title and body (`phase-2.md:526-530`) name the set as "the other 299 cases", while the command selects 303. The paste-ready fix keeps the 299-case `call` figures, because they carry the fit. It gives the later-run check its own baseline for the 303 cases. The sentence at `phase-2.md:502` ("A later run shows the saving of each from the union alone") stays true once the drafts carry union baselines. `changelog.md:3` states 77.3 s as what the 19 cases "cost ... of the module's total". That sentence names no later-run check, so the fix does not owe it, but its reader takes `call` seconds for the cases' whole union cost. `git grep -n -F '77.3' -- agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go` lists the other statements of 77.3 s. Each of them stands in the reading's account of `call` seconds, where 77.3 s is correct. That search is a sample under contract rule 12, because a statement of these baselines in other words escapes it. Under L3 every new number needs a command `phase-2.md` quotes, so the fix pass also adds a line under *The commands* that prints the union sums, such as the `evidence:` command above.

```markdown
Draft 1, the paragraph opening "A later run shows it":

> A later run shows it: the sum of the `tests/skills/test_chain_check.py::Test_records::` entries in the `test-durations` artifact of a `workflow_dispatch` run of `tests`, against 83.9 s here (81.0 s, 83.9 s and 87.6 s over the three runs). An entry of the artifact holds a case's setup and teardown beside its `call`, so this sum is not the 77.3 s of `call` above. The command is `python3 -I -c` over `.test_durations` as `gh run download <run id> -n test-durations` writes it.

Draft 2, the paragraph opening "A later run shows it":

> A later run shows it by the union alone: the module's total in the `test-durations` artifact less the `Test_records::` entries, against 217.4 s here (183.7 s, 217.4 s and 265.7 s over the three runs). That figure holds the 303 cases outside `Test_records`, the four other cases that start `python` among them, and each case's setup and teardown beside its `call`, so it is not the 168.7 s of `call` above.
```

```iadd
verdict: fixed 848f34cba
answer: Applied the paste-ready baselines after reading them against H5 and A3. Draft 1 now gives 83.9 s (81.0, 83.9, 87.6) and Draft 2 gives 217.4 s (183.7, 217.4, 265.7), each a union sum and each said not to be the `call` seconds above. Draft 2's second check, the #1604 count, is dropped, since it had no baseline and A4 says the method was not opened. `union.py` is added to *The commands* and its text to the record. It printed `r1 Test_records 81.02 chain_check_without_it 183.69 cases 303`, `r2 83.85 217.37` and `r3 87.60 265.67`, equal to the round's figures, and it prints `test_settle.py`'s union sums (69.23, 67.58, 78.03), which are Draft 3's existing baseline of 69.2 s. The class of statements giving a later-run baseline was listed from the drafts and the paragraph after Recommendation 3: Draft 3 already compares a union total with a union total, and that paragraph now says the baselines are union sums. `changelog.md` now names 77.3 s as `call` seconds, 25.7% of the module's total in the median run. `git grep -n -F -e '77.3' -e '168.7'` over the work item's records, after the fixes, prints the intro, the call section, the recommendations, the Draft 1 and Draft 2 bodies and the changelog; each states `call` seconds as such, and Draft 1 and Draft 2 give the union sum beside it. Draft 2's title and Recommendation 2 keep "299 cases" for the `call` figures that carry the fit, and its check now names the 303 cases it sums.
```

### 2. The workflow still says the `--durations` table gives per-case figures, beside the new comment that says it cannot add up a case

```iadd
severity: should
kind: unforeseen defect
location: `.github/workflows/test.yml:10-11`, `.github/workflows/test.yml:120-121`, `.github/workflows/test.yml:150`
evidence: executed `git grep -n -i -e 'per-case figure' -e 'slowest cases' -e 'durations=50' -e '`--durations` table' -- . ':!agentory/threads'` at the target, which printed `.github/workflows/test.yml:10`, `:11`, `:89`, `:121`, `:150` and `:163`; read `.github/workflows/test.yml:82-92`
```

Why it matters: the new comment at `.github/workflows/test.yml:89-92` states the fact this work item measured. The `--durations=50` table "prints single phases, the 50 slowest of that one job, so it can add up neither a case's phases nor a module's cases". Three comments of the same file still state the reading #1605 corrected. `:10-11` calls the table and the artifact "the only per-case figures". `:120-121` says "The current per-case figures are each leg's own `--durations` table below". `:150` says each leg "prints its own slowest cases". D6 places H4's facts in this file because the issue misread the two outputs (G5), so the reader the comment serves meets the misreading first, at the top of the file. Contract rule 19 says that a correction written beside the sentence it corrects "leaves both for the next reader to choose between". `skills/core/SKILL.md` *The rule a mechanism is kept against* asks the same change to remove what stood on the old fact. No test pins these comment lines: the search above found them in the workflow alone. Line `:163` is the command and `:89` is the new comment. The search is a sample under contract rules 12 and 19, because a statement of the same reading in other words escapes it.

```yaml
  # A pushed branch measured without a pull request (#841): a branch whose
  # routing stops before the pull request runs nothing on push, and the
  # `durations` job's `test-durations` artifact is the only per-case figure
  # for it, beside the single phases its own `--durations` table prints.
```

```yaml
      # stood then; by 2026-10-06 the windows job took 37-40 minutes. The
      # current figures are each leg's own `--durations` table below, which
      # prints single phases, and on Windows the `test-durations` artifact,
      # which sums each case's phases.
```

```yaml
      # `--durations=50`: each leg prints its own 50 slowest phases, so a figure
      # for one operating system is read off that operating system (#841).
```

```iadd
verdict: fixed 6490198ca
answer: Applied the three paste-ready comments after reading each against the file: the first two keep the artifact as the per-case figure and the table as single phases, and the third says "50 slowest phases". Re-ran the evidence search, `git grep -n -i -e 'per-case figure' -e 'slowest cases' -e 'durations=50' -e '`--durations` table' -- . ':!agentory/threads'`, and then a wider class search, `git grep -n -i -E "\-\-durations|durations table|slowest (cases|phases)" -- . ':!agentory/threads' ':!tests/skills/test_chain_check.py'`, which lists every place describing the table or the flag. After the fix `.github/workflows/test.yml` still prints line 10, which now says the artifact is "the only per-case figure", true of the artifact; line 89, the new H4 comment; line 121-123, which says the table prints single phases; line 150, "50 slowest phases"; and line 163, the command. The other hits are the `--durations` and `--durations-at` options of `release_report.py` and the test files of that script, which name a file argument and no table. `CONTRIBUTING.md`, `docs/` and `skills/` print nothing. The search is a sample for statements of the reading in other words, and the part it did not reach is a sentence that calls the table's lines cases without the words searched. No test pins these comment lines; `bin/test tests/behaviour tests/text tests/test_workflows.py tests/test_censuses.py -q` passed (1292 passed, 16 skipped) and the workflow's diff from `7a86a7be3` has no non-comment line.
```

## Confirmations

What matched: the reading's numbers. `shares.py`, `median.py` and `checks.py` were taken from the text of `phase-2.md:50-289` and run over r1, r2 and r3 and the base run's union. Their output equals phase 2's own `shares.out`, `median.out` and `checks.out` byte for byte. Every figure in the H3 tables (`phase-2.md:315-337`), A2, A4, A6, the six cases, the ten slowest cases and the `call` section matched the printed lines (executed). `fiftieth.py`, run over the 16 Windows job logs mapped to their runs by `gh run view <id> --json jobs`, printed each cell of the table at `phase-2.md:404-409`. It also printed 50 table lines in each job and 0 to 39 module lines (executed).

What matched: the numbers that carry a recommendation. The following come from arithmetic on printed figures, and this round recomputed each from the records (executed): the `Test_records` class at 75.55, 77.29 and 82.09 s of `call` with 285 `git` and 21 `python` processes; the 0.573 s mean of the other 303 cases and the 66.4 s ceiling of Recommendation 1; 168.66 s for the 299 cases; and `test_settle.py`'s 51.9 s, 844 processes and 75.0%. The breakdown of the 23 `python`-starting cases into 19, 2, 1 and 1 is printed by no command `phase-2.md` quotes. This round recounted it and it holds. No recommendation stands on it. The 66.4 s ceiling is a true upper bound. It is not a tight one: the 19 cases start 285 `git` processes of their own, which cost about 0.87 s a case at the fitted 0.0578 s, more than the 0.573 s the ceiling assumes. Draft 1 already says that no floor is given.

What matched: D7's list. `call` is the one share at a fifth or more of its module's total in the median run (83.3% and 76.5%). Builds are 7.2% and 12.4% and copies 8.5% and 9.7%, as `median.py` prints. Each large share has a recommendation and a draft, which covers row A3 apart from finding 1.

What matched: the two explanations of the issue. A2's equality of each union entry with the sum of its three phases (largest difference 0.0 s, 0 cases over 0.01 s in each run, executed) shows that the artifact holds no time outside a phase. The per-shard idle figure of 0.2% to 1.1% matches the `idle` lines, and so does the 32% to 67% share of lines whose `start` equals `stop`. The builds are charged once for each worker. This round probed the records for every worker of every shard of the three runs: no worker built any fixture wider than a case more than once in either module (executed), so each build count is the count of workers that ran a case asking for that fixture.

What matched: H4 and G4, the open row of `gaps.md` that names this round. This round downloaded `pytest-split==0.11.0` with `pip download --no-deps` and read `pytest_split/plugin.py`. `PytestSplitCachePlugin.pytest_sessionfinish` adds each `TestReport`'s `duration` to its node id's entry. It skips a negative duration and a `setup` or `teardown` report longer than `STORE_DURATIONS_SETUP_AND_TEARDOWN_THRESHOLD = 60 * 10` (read, `plugin.py:20` and `:188-213` of the wheel). The comment at `.github/workflows/test.yml:82-92` states each of H4's three facts, and "the pin below" is `.github/workflows/test.yml:134`.

What matched: A7 (executed at the target). `git grep -n phase_clock -- . ':!agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go'` exited 1. `git diff --name-only 7a86a7be3 HEAD` outside the work item printed `.github/workflows/test.yml` alone. The file's added and removed lines with comment lines filtered out printed nothing. The test files that read the workflow passed under `bin/test` (executed, 123 passed, 1 skipped). Phase 1's Status cell `8057000d2` holds `tests/phase_clock.py`, as D1 says it should, and the aid read there counts `subprocess.Popen` children and times each fixture net of the fixtures it requests, as H1 and `phase-1.md` state (read).

What matched: H3's copies. The fixtures `phase-2.md:16` lists as copies each call `shutil.copytree` or `a_copy` on a module or session fixture's directory, and `removals`, `one_removal` and `drawn` make no copy (read, an `ast` walk of the fixtures in `tests/skills/test_chain_check.py`, `tests/skills/test_settle.py` and `tests/conftest.py`). The `Test_records` claim at `phase-2.md:491` holds: each of the class's ten test functions calls `entry`, which runs `chain_check.py` through `subprocess.run([sys.executable, ...])` (read).

What matched: the records a later step acts on. `gaps.md` reworded its three rows in place and removed none. `frame/plan.md` *Operational impact* answers each bullet that `CONTRIBUTING.md` *What a change to a gate must carry* asks of a gate change. *Overlap with the release* still holds, since the release branch has not moved since `7a86a7be3`. The open row on the 1,704 count names the owner. The coordinate it rests on is #1604's `frame/plan.md` at `916b52c8`, under *Judgments of the run*. It says only "A count of every git process the module starts, run locally with no xdist", so no method is recorded there to explain the difference.

The phase records name the narrow sets they ran and claim no broad run. This round did not see the hand-back, which is where the label `unverified` belongs.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether pytest-xdist's `load` scheduling can return a worker to a module after it ran another, which would rebuild a module fixture on that worker. The comment's "counted once for each worker" would then be a floor. The three runs show no such rebuild, and this round did not read xdist's scheduler | `.github/workflows/test.yml:85-89` | the orchestrator, who may leave it to the owner; no promise of the work item rests on it beyond the comment's wording |
| The broad gate: the full suite, the lint and the format check of `agentory/config.json` `Broad gate` | the tree at the target | the orchestrator (contract rule 2) |
| How #1604 counted the 1,704 `git` processes. #1604's records at `916b52c8` state no method beyond "a count of every git process the module starts, run locally with no xdist" | `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/gaps.md:9` | the repository owner, as the row says |
| Whether the drafted issues open | `agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go/frame/questions.md:14` | a person (Q1) |

## Probes

| Command | Result |
|---|---|
| `python3 -I <scripts>/shares.py <runs> r1 r2 r3 > shares.out`, then `python3 -I <scripts>/median.py < shares.out`, the scripts taken from the text of `phase-2.md` | exit 0; output equal byte for byte to phase 2's `shares.out` and `median.out` |
| `python3 -I <scripts>/checks.py <runs> <base>/.test_durations r1 r2 r3` | exit 0; output equal byte for byte to phase 2's `checks.out` |
| `python3 -I <scripts>/fiftieth.py <job id>.log` over the 16 Windows job logs of the three runs and run 46835309197 | each printed 50 table lines; the 50th line and session seconds equal the table at `phase-2.md:404-409` |
| A count, over every worker of every shard of r1, r2 and r3, of the builds of each fixture wider than a case | no worker built any such fixture of either module more than once |
| The union sums of `Test_records::` and of the module less `Test_records::`, the `evidence:` command of finding 1 | `r1 81.02 183.69`, `r2 83.85 217.37`, `r3 87.6 265.67` |
| `python3 -m pip download --no-deps pytest-split==0.11.0`, then a read of `pytest_split/plugin.py` | the sum of setup, call and teardown, with a setup or teardown over 600 s and a negative duration skipped |
| `bin/test tests/behaviour/test_release_hygiene.py tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/skills/test_deferral_check.py tests/test_workflows.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py -q` in the clone | 123 passed, 1 skipped |
