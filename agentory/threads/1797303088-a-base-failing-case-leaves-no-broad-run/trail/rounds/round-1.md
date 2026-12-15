# Review round 1: 1797303088-a-base-failing-case-leaves-no-broad-run

```iadd
target: f94faaf3 against release/next
```

The range is `ead72190..f94faaf3`. This is the first round, so no fact is carried from an earlier one. `<scratch>` below is this round's scratch directory, and `<scratch>/clone` a `git clone --no-local` of the branch at `f94faaf3`, with the worktree's `.venv` copied in. Each run named below was made in that clone.

The round was asked to weigh one question above the others: can a run in which the branch broke something be recorded as a run that failed only at the base, and do the inspector and the pull request's check still refuse it? Yes, it can be recorded. A probe showed the gate exit 0 and write `on-base:` over a file in which the branch added a failing case of its own (finding 1). The pull request's check decides nothing on the two lines. So the inspector's reading in `skills/verify/failing-on-base.md` is the one guard left, and finding 2 shows that it misses the case the probe planted. Findings 3 and 4 are further gaps in what the inspector and the orchestrator read. Finding 5 covers a block written after the verdict that no inspector reads.

## Findings

### 1. The gate records a branch's own failing case as a failure of the base wherever it shares a file with a case the base fails

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/gate_on_base.py:85-92`, `skills/verify/scripts/gate_record.py:319`, `skills/verify/scripts/gate_compare.py:165-181`
evidence: executed `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r1.py -s` (case `test_tmp_a_new_failing_case_in_a_file_the_base_fails`); read `skills/verify/scripts/pytest_record/agentic_pytest_record.py:30`, `skills/verify/scripts/pytest_record/agentic_pytest_record.py:301`
```

Why it matters: the issue asks how the record treats "a case that fails at the audited commit and at the base". Its *Done when* asks that "the pull request body names those cases". The gate compares whole files instead. `judge` records a file on `on-base:` wherever the base's record holds that file failing (`gate_on_base.py:87-88`). `RunRecord.failing` keeps only the file (`gate_record.py:319`), and `base_word` labels a file `failing on base too` wherever any test in it failed at the base (`gate_compare.py:171`).

In the probe, the base `red-base` fails `tests/test_two.py::test_two`. The branch adds `test_branch_broke` to the same file, and that new case fails. The gate exited 0 under `BROAD GATE PASSED`, reported `suite + 2 failed . 1 passed`, and wrote ``on-base: `tests/test_two.py` ``. Neither its report nor the block names `test_branch_broke`. The pull request body then lists the file under `## Failing at the base`.

So the branch's own failure passes the gate. The only thing left to stop it is the inspector's reading, which runs only where it judges that the diff reaches the file (`skills/verify/failing-on-base.md:21-25`), and finding 2 shows that this reading misses the probe's case.

The frame chose files (`frame/plan.md` *Alternatives considered*, the row opening "The record names test files"). It rejected cases on the ground that a case "needs an identity for a case that the recorder does not hold". The recorder does hold one: each `test` line carries `nodeid` (`agentic_pytest_record.py:30`, `:301`), and each failed `collect` line carries one too (`:32`). `templates/setup/config.md` says that "a report's node id alone never places it", but that sentence is about which file a report belongs to. Here the file is already known, and the node ID would only be compared inside it. Under `skills/core/SKILL.md` *The first value*, a question a script can answer exactly stays a script's. Comparing case IDs inside one file is such a question.

The fix covers the gate and the body. The frame's *Out* item "Naming the failing case inside a file" and the rejected row need a correction row from the orchestrator. Sketch, with the names the tree lacks marked:

```python
# skills/verify/scripts/gate_record.py, RunRecord: one more slot, set to {} in __init__
#   "failing_cases",   # NAME NOT IN TREE: {file: set of node ids that failed}
# read_record, beside line 319:
            if value.get("outcome") == "failed":
                record.failing.setdefault(named, None)
                record.failing_cases.setdefault(named, set()).add(value.get("nodeid"))  # NAME NOT IN TREE

# skills/verify/scripts/gate_compare.py, compare_at_base: return the base's RunRecord
# beside the words, so the gate can hand it to judge (today it is read and dropped).

# skills/verify/scripts/gate_on_base.py, judge(..., base_record):  # NAME NOT IN TREE: base_record
            if word == gate_compare.ON_BASE and (
                second.failing_cases.get(path, set())
                <= base_record.failing_cases.get(path, set())
            ):
                on_base.append(path)
```

Precondition: node IDs are relative to pytest's rootdir. The base's scratch worktree has the same layout as the repository, so the same ID names the same case at both commits. A `None` ID (a report without one) cannot match, so its file fails the run. Since the gate then holds the case IDs, the `on-base:` line, the report rows and the body can name the cases as the *Done when* asks. The fix pass also rewrites every statement of "the gate's unit stays the test file", which includes `docs/running/the-broad-gate.md` *What the gate runs* and `templates/setup/config.md`.

```iadd
verdict: fixed 215fd55d
answer: The gate compares cases inside a file. `gate_record.py` keeps each failed line's node id, `gate_compare.base_word` reads a file as `failing on base too` only where the base's record holds failing each case either run at `HEAD` failed in it, `compare_at_base` names the unheld cases, and `gate_report.py` prints them. The probe's shape is `test_broad_gate.py`'s `test_refuses_a_case_the_branch_added_to_a_file_the_base_fails`, seen red against `f94faaf3` with `agentic red` (5 failed there); the texts of *Scope* item 12 are rewritten.
location: `skills/verify/scripts/gate_compare.py`, `skills/verify/scripts/gate_record.py`, `skills/verify/scripts/gate_report.py`, `skills/verify/scripts/broad_gate.py`
```

### 2. The inspector withholds only over a case that "passes at the base", so a failing case the base does not have is let through

```iadd
severity: must
kind: unforeseen defect
location: `skills/verify/failing-on-base.md:23-25`, `skills/verify/failing-on-base.md:37-40`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:39`
evidence: executed `git grep -n -F 'passes at the base' f94faaf3 -- skills agents docs templates tests`, which printed `skills/verify/failing-on-base.md:24`, `:38`, `:39` and the test pins at `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:39` and `:89`; executed the probe of finding 1
```

Why it matters: the frame names the inspector's re-run as what bounds the wrong allow (`frame/plan.md` *Operational impact*, "the inspector runs the file where the diff reaches it"). Under an `on-base:` line, the inspector withholds where "A case that fails at the audited commit and passes at the base" (`failing-on-base.md:23-25`). Step 2 for `on-base-by-hand:` says the same (`:37-40`).

The probe's `test_branch_broke` is new at the branch, so the base does not have it. At the base it neither passes nor fails. Read as written, it is no reason to withhold, and the inspector clears. A new test, or a test renamed and then broken, is the most likely way a branch's failure ends up inside a file the base already fails. Together with finding 1, the gate passes such a case and the inspector clears it.

The same wording stands in the frame's S12 and S13 (`frame/design.md` *User scenarios & acceptance*), and the orchestrator corrects those with a correction row. The search on the phrase is a sample (contract rule 12). It does not find a statement of the same condition in other words. Fix, applied at both places in the file:

```markdown
commit and does not fail at the base, a case the base does not hold among
them, is a `withheld` reason that names the file and the case.
```

The pin at `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:39` changes in the same commit to `"fails at the audited commit and does not fail at the base"`.

```iadd
verdict: fixed 215fd55d
answer: Both places of `skills/verify/failing-on-base.md` read "does not fail at the base, a case the base does not hold among them"; `test_each_rerun_withholds_over_a_case_the_base_does_not_fail` pins the clause twice and the old wording absent, and was seen red with the wording put back in one place.
location: `skills/verify/failing-on-base.md`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`
```

### 3. The inspector reads the command for a part after the runner only under an `on-base:` line, so the issue's own kind of run, a block with only `on-base-by-hand:`, owes nothing

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/failing-on-base.md:52-60`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:60-63`
evidence: read `skills/verify/failing-on-base.md:41-47`, `skills/verify/failing-on-base.md:54`, `skills/verify/scripts/gate_on_base.py:70-76`, `templates/setup/config.md` the paragraph opening "A run that failed only in files that fail at the base"; executed `git grep -n -F 'Where the block holds an `on-base:` line' f94faaf3 -- .`, which printed `skills/verify/failing-on-base.md:54` alone
```

Why it matters: the gate does not use the command's exit code when it records a run (`gate_on_base.py`). So a part of the `Broad gate` command after the test runner that was skipped (after `&&`), or whose failure the command's exit hides, is shown passing by no run. `templates/setup/config.md` states this for every recorded run. `failing-on-base.md:54` opens the inspector's reading of it with "Where the block holds an `on-base:` line", following the frame's S15.

A command that starts no pytest is recorded with an `on-base-by-hand:` line alone (`gate_on_base.py:70-76`). That is the case of both runs the issue cites (`frame/design.md` G3). For such a block, the inspector's other check is step 3: it reads `suite.txt` for "a failure there outside the files the block names". A part after `&&` that never ran prints no failure there. So a key such as `vitest run && eslint .` is recorded and cleared over a lint failure the branch introduced, and no reader names the skipped part.

The same gap opens under either line wherever the key calls a script, as `node scripts/gate.mjs` does (G3). The key's text then shows no `&&`, so "a key whose runner is last owes nothing here", whatever the script runs after its tests. The probe's second case (`test_tmp_a_command_that_fails_naming_nothing`) shows how little the gate itself reads on this path: a command that exits 1 and prints nothing was recorded as `BROAD GATE PASSED` with ``on-base-by-hand: `tests/x.py` ``.

Fix for `failing-on-base.md:54-60`, with the frame's S15 corrected by a correction row:

```markdown
Where the block holds either line, read the `Broad gate` key of
`agentory/config.json`. A part that stands after the test runner, as `&&`, `;`
or `||` joins it, did not run, or its exit was hidden, in a run whose suite
failed, so no run showed that part passing. Where the key runs a script of
the repository, read the order in that script the same way. A part so placed
is a `withheld` reason that names the part. The person reorders the key, or
the script, so the runner comes last (`templates/setup/config.md` *What the
gate reads when a test fails*). A key whose runner is last owes nothing here.
```

```iadd
verdict: fixed 215fd55d
answer: The reading of a part after the runner opens "Where the block holds either line", reads the order inside a script the key runs, and the third step of the by-hand reading withholds over a named file the kept output shows no failure of; each sentence is pinned and was deleted in turn with `agentic mutate`.
location: `skills/verify/failing-on-base.md`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`
```

### 4. *Three returns and stop* tells the orchestrator that a failed run over `failing on base too` files was recorded, which leaves the failed runs the gate does not record with no next act

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/orchestration.md:176-180`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:94`
evidence: read `skills/verify/orchestration.md:164-194`, `skills/verify/scripts/gate_on_base.py:82-83`, `skills/verify/scripts/broad_gate.py:500-528`; executed `git grep -n -F 'is one the gate recorded' f94faaf3 -- .`, which printed only the test pin
```

Why it matters: the paragraph is about runs that failed: "Before it reads a failed run by its words". A run the gate records exits 0 and is not a failed run. The gate leaves some runs over `failing on base too` files unrecorded at exit 1: those where the second run counts a session that stopped part-way, a report left out of every list or a line that did not parse (`gate_on_base.py:82-83`, S8). On such a run, the new sentence "A run over files that read `failing on base too` is one the gate recorded, so it is no return either" is false. The next sentence then covers only files that read `failing in one run of two`.

So the orchestrator reads a failed, unrecorded run as recorded and takes no act: no second gate run, no report to the person. The inspector withholds `no broad run at HEAD`, and the run stalls without a stated cause. The frame's `## Removes` row 1 says "The gate records such a run (S1), so no second run and no person is owed". That holds only for runs S1 covers, not for the S8 runs. Fix:

```markdown
is a return. A run the gate recorded over files that read
`failing on base too` exited 0 and is no failed run. Otherwise, a failed run
whose files read only `failing in one run of two` or `failing on base too`
shows no breakage the
```

The pin at `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:94` changes in the same commit to the new first sentence.

```iadd
verdict: fixed 215fd55d
answer: *Three returns and stop* says a run the gate recorded over `failing on base too` files exited 0 and is no failed run, and a failed run whose files read only `failing in one run of two` or `failing on base too` shows no breakage; the pin is rewritten.
location: `skills/verify/orchestration.md`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`
```

### 5. A broad run after a merge past the verdict can append `on-base:` files that no inspector reads, under a body sentence saying the inspector read them

```iadd
severity: should
kind: frame gap
location: `skills/code-review/scripts/pr_body.py:498-501`, `docs/forms/the-inspection.md:204-205`, `skills/code-review/orchestration.md:563-576`
evidence: read `skills/core/SKILL.md` the row *No pull request without a cleared inspection*, `skills/code-review/scripts/chain_check.py:397`, `skills/code-review/orchestration.md:563-576`, `skills/code-review/orchestration.md:596-607`, `skills/code-review/scripts/pr_body.py:1246-1272`
```

Why it matters: `trail/gate.md` is a closing record (`chain_check.py:397`). The core's row excepts "the broad run's record of a merge after it" from inspection. A merge after the verdict whose resolution touches nothing the inspector read is owed no inspector and writes no *Judgments of the run* row (`orchestration.md:563-576`, `:596-607`). Before this work, the block such a broad run wrote could only record a run that passed. Now it can carry `on-base:` files. These can be new ones the merged base fails, or a file in which the merge broke a case of the branch, as finding 1 shows. No inspector applies `failing-on-base.md` to them.

`_at_base` copies the newest block's lines into the body above the fold, under `FROM_AT_BASE`: "… whose lines name test files the run failed in and the inspector read the work over" (`pr_body.py:500`). `docs/forms/the-inspection.md:204` says "The inspector cleared the work over those failures". For such a block, both sentences are false, and the person deciding the merge reads them. A block with `on-base-by-hand:` is not affected, because its *Judgments of the run* row is a commit that lapses the inspection.

The frame does not settle this choice. The framer or the orchestrator answers it:

```text
Choice the frame leaves open: whether a run block written after the inspector's
verdict that holds an `on-base:` line owes the inspector again (as a merge
whose resolution changed what it read does), or whether the body says which
block the inspector read and names the newer block's files as read by no
inspector. Readers that break today: the person reading `## Failing at the
base`, and the reading of S12, which no party takes for such a block.
```

```iadd
verdict: fixed 215fd55d
answer: `skills/code-review/orchestration.md` owes the inspector again to a run block after the verdict that names a new file, citing `docs/forms/the-inspection.md`, which holds the rule as a second operation; `pr_body.py#FROM_AT_BASE` states no party's read of the files, and the other operation's sentence now reads "The run the work item is cleared on failed in those files".
location: `skills/code-review/orchestration.md`, `docs/forms/the-inspection.md`, `skills/code-review/scripts/pr_body.py`
```

### 6. The last phase closed without `changelog.md`, so the body and the release note carry no entry for the fix

```iadd
severity: should
kind: unforeseen defect
location: `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md`, `agents/crafter.md:30`
evidence: executed `git show --stat f94faaf3` and `ls` of the work item's directory at `f94faaf3`, which hold no `changelog.md`; read `agents/crafter.md:30-33`, `skills/code-review/scripts/pr_body.py:1122-1124`
```

Why it matters: the crafter writes `changelog.md` "in the last phase and in every fix pass" (`agents/crafter.md:30`). Phase 3 is the last phase of `frame/plan.md` *Phases*, and its closing commit `f94faaf3` holds no fragment. `agentic pr-body` then writes "`changelog.md` is not in this work item." above the fold (`pr_body.py:1124`). The release note workflow (`.github/scripts/publish_release_note.py`) then has no entry for #1985.

The location names `gaps.md` because the file that needs fixing does not exist yet. The fix pass adds `changelog.md` beside it. Fragment to adapt after the fixes of this round:

```markdown
### Fixed

- **A broad run that failed only in test files the base fails too is recorded, so the inspector can clear it (#1985).** `agentic gate` used to exit 1 and append no run block whenever the suite failed, even where each failing file failed at the base as well, so the inspector withheld `no broad run at HEAD` over a failure no commit of the work could repair. The gate now exits 0 and appends a run block where each file the command's second run at `HEAD` failed reads `failing on base too` from its own run at the base (an `on-base:` line), or was named with the new `--on-base-by-hand <path>` after the orchestrator ran it at the base (an `on-base-by-hand:` line). The inspector reads both lines through `skills/verify/failing-on-base.md`, `agentic pr-body` names the files above the fold, and the core's row *No inspection without the broad run* now reads "recorded at HEAD".
```

```iadd
verdict: fixed 215fd55d
answer: `changelog.md` is added with a `### Fixed` entry that says the gate compares cases inside a file, and the `### Process changes` row the changed files of the way of working ask for.
location: `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/changelog.md`
```

## Confirmations

What matched: whether what worked before still works. A run that passes writes the same block as before. `write_gate_file` still appends nothing for the same run and the same release, and appends a new block where only the file lines differ (`skills/verify/scripts/gate_file.py:188-196`). A file that reads `new`, a file that reads `new?` and is not named, a failing chain arm, a stopped second run and `--preflight` beside `--on-base-by-hand` each still fail or refuse. Read at `skills/verify/scripts/gate_on_base.py:61-99` and `skills/verify/scripts/broad_gate.py:313-315`, and held by the cases S3, S4, S8 and S10 in `tests/skills/test_broad_gate.py`.

What matched: whether the tests protect the change at its seams. The diff splits no module. The one behaviour it narrows, "a failed suite appends no run block", is still held by the S3, S4, S6 and S8 cases of `tests/skills/test_broad_gate.py` and by the cases of `tests/skills/test_gate_on_base.py`. The units the diff adds are covered by the build's mutation runs recorded in `trail/phases/phase-1.md`. So the round broke no seam. Read.

What matched: issue question 3, about CI. A pull request whose checks fail only in a named file stays open for the person, with no question asked during the run. Read at `skills/code-review/gate-to-pull-request.md:49`.

What matched: where the diff placed each subject the frame placed. The gate's judgment is in `skills/verify/scripts/gate_on_base.py`, and `broad_gate.py` only wires it in. The inspector's reading is in `skills/verify/failing-on-base.md`, and step 5 of `agents/inspector.md` only points to it. Read.

## Nits

| What differs | Location |
|---|---|
| Phase 2's *Verified by* cell says the run of `bin/agentic pr-body <item> --records` "names the file". That command prints one `composes:` line, and phase 2 ran `--body <file>` to see the naming, as its record says. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/plan.md` *Phases* |
| The spawn called the three rows of *Judgments of the run* correction rows. None opens with `Which frame statement this corrects:`, so none corrects a frame sentence, and this round read the frame as written. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a command the gate cannot measure may be cleared on two agents' runs and one agent's reading. The probe's second case shows that the gate records a command that exits 1 and prints nothing once any file is named by hand. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/questions.md` Q1 | a person; the run took the default `By hand` |
| The inspector's verdict over a recorded block, from a session whose plugin is a clone of the branch (phase 3's *Verified by* cell). | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md` *Not verified* | the orchestrator |
| The broad gate over the branch: the full suite, `ruff check`, `ruff format --check`. The suite stays labelled `unverified`. | `agentory/config.json` `Broad gate` | the orchestrator |
| The Linux and Windows legs of CI for the new gate cases. | `tests/skills/test_broad_gate.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r1.py -s`, with the file `tests/skills/test_tmp_proofer_r1.py` written in the clone | 2 passed in 7.34s. Case 1: base `red-base`, with `test_branch_broke` added failing to `tests/test_two.py`. The gate returned 0, printed `BROAD GATE PASSED` with `suite + 2 failed . 1 passed`, and wrote ``on-base: `tests/test_two.py` ``. Case 2: key `python -c "import sys; sys.exit(1)"` with `--on-base-by-hand tests/x.py`. The gate returned 0, printed `BROAD GATE PASSED` with `suite exit 1`, and wrote ``on-base-by-hand: `tests/x.py` `` |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, before this record was written | exit 0. It printed four notices at `frame/design.md:184`, each "a test pins text this operation takes out of `docs/running/what-a-script-gates.md`" (`tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:277`, `:331`, `:476`, `tests/skills/test_gate_compare.py:41`, each holding "failing on base too"). Weighed, no finding: each pin reads that word from `skills/verify/orchestration.md`, `agents/crafter.md`, `templates/setup/config.md` or the constant `gate_compare.ON_BASE`, none of which the operation edits, and none reads `docs/running/what-a-script-gates.md`. No `File length` line was printed |
