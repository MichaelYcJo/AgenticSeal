# Review round 4: 1797303088-a-base-failing-case-leaves-no-broad-run

```iadd
target: 4927050d, fixes aa6f5dec..4927050d
```

The range `aa6f5dec..4927050d` holds the merge of the base at `87ad6f75`, so this round reads as `skills/code-review/merge-round.md` states. It reviews two things:

- the branch's own commits, from `git log --ignore-submodules=none --no-merges -p aa6f5dec..4927050d ^ecdc82ad`: `8c27de73`, `ec47a120` and `4927050d`, each of them records of the work item;
- the merge's resolution, from `git show --ignore-submodules=none 87ad6f75` and `git show --remerge-diff 87ad6f75`.

It reviews none of the base's own text. It holds this work's diff, and the records a later step acts on, against the tree as merged.

`<scratch>` below is this round's scratch directory. `<scratch>/clone` is a `git clone --no-local` of the branch at `4927050d`, with the worktree's `.venv` copied in and run through the clone's own interpreter. `<root>` is the repository's top. `<measure>` is the directory of the orchestrator's runs that `ec47a120` closes a row on. This round opened its files with the `Read` tool, as contract rule 23 asks of a file outside the round's own directories. Nothing was carried from round 3 but coordinates.

The round found no defect. The resolution keeps each side's facts. The merged base contradicts no operation of `## Rule changes`, and each `to` still stands. The orchestrator's runs behind the closed row of `gaps.md` show what the row says, apart from one reason the row leaves out (`## Nits`).

## Findings

## Confirmations

What matched: whether the resolution keeps each side's facts. In step 5 of `agents/inspector.md`, the merge's sentence now reads "as after a run that failed and was recorded over no file the base fails, after a run that was stopped, or where your prompt named no PID". That keeps #1983's wait on the gate's PID, its stopped run and its prompt with no PID. It also keeps #1983's removal of "while the gate still runs". It keeps this work's run that failed and was recorded over no file the base fails, which is S14's case. The bullet that sends a block with an `on-base:` or an `on-base-by-hand:` line to `skills/verify/failing-on-base.md` (S12) is unchanged by the merge. The pin in `tests/behaviour/test_the_inspector_inspects.py`, `test_step_5_reads_the_gate_record_and_runs_nothing`, asserts each side's facts. The sentence was put back in the clone as #1983's side alone, and then as this branch's side alone. Each time the case failed on this work's assertion, at the line that holds the merged sentence (`## Probes`). Executed.

What matched: whether the merged base contradicts this work. This round read the base's changes between the merge base `ead72190` and `ecdc82ad` in `skills/verify/`, `skills/code-review/gate-to-pull-request.md`, `docs/running/the-broad-gate.md`, `docs/forms/the-inspection.md` and contract rule 23:

- `docs/forms/the-inspection.md` and `docs/running/the-broad-gate.md` now have the inspector wait for the run to end. That agrees with this work's rule that a run block after the verdict owes the inspector again: such a spawn follows a run that ended, and `skills/code-review/gate-to-pull-request.md` names no PID for it.
- `skills/verify/SKILL.md` and `skills/verify/orchestration.md` add the `Fast checks` key, which touches no word the gate prints and no line of the run block.
- Contract rule 23 has an agent open a file outside its own three directories with the `Read` tool. That fits step 3 of `skills/verify/failing-on-base.md`, where the inspector reads `suite.txt` under the orchestrator's scratch directory.
- In `skills/code-review/gate-to-pull-request.md`, #1983's merged sentence says a record with no run block comes back withheld "as after a failed or stopped run". The same paragraph says the gate appends a block "on one whose failures are all in files the base fails too". Under H3 the gate exits 0 under the passing head on such a run, so the orchestrator, who acts on the exit code, takes no other act. This is wording and no finding.

Read.

What matched: each `## Rule changes` operation still stands in `docs/`. The eight operations of `frame/design.md` parse with no refusal. With whitespace collapsed, each `to` stands in its file at `4927050d`, and no `from` of a `change` does. Among them is the row of `docs/running/what-a-script-gates.md` that the merge's resolution kept beside the base's changes to the rows around it. Executed.

The four notices `chain_check.py` prints at `frame/design.md:214` are the ones rounds 2 and 3 weighed. Neither pinned test file changed in the range, and neither holds the string `what-a-script-gates`. The two files passed at `4927050d`: 46 passed. None is a finding.

What matched: whether the closed row of `gaps.md` states what the runs showed. The round read the runs in `<measure>`.

- `run-a.json` is session `605fada4`. Fixture `a`'s `trail/gate.md` holds ``on-base: `tests/test_two.py` ``, and its `inspection.md` reads `Verdict: cleared` at `95cf27e`. The run row shows `tests/test_two.py` run at the base's code and at the audited commit, with exit 1 at both on `test_scale_by_three`.
- `run-b1.json` is session `3bb83f6e`, and `run-b2.json` is session `e0f25057`. Fixture `b`'s `trail/gate.md` holds two blocks with ``on-base-by-hand: `tests/test_two.py` ``. Its `inspection.md` holds a `withheld` block at `34cf06b` and then `Verdict: cleared` at `dcee46b`, after the inspector ran `sh scripts/check.sh` at the base and read `suite.txt`. Neither run withheld for `no broad run at HEAD`.

Those runs used the plugin clone at `8c27de73`, before the merge. Between `8c27de73` and `4927050d`, the merge changed no line of `skills/verify/failing-on-base.md`, of the gate's scripts, of `lib/fields.py`, of `pr_body.py` or of `chain_check.py`. Nor did it change any line of step 5 that names either line of the run block. So the row's result holds at `HEAD`. Read.

## Nits

| What differs | Location |
|---|---|
| The closed row says the first inspector of fixture `b` (session `3bb83f6e`) withheld because the *Judgments of the run* row and the `--keep-output` directory were missing. Its verdict block in `<measure>`'s fixture `b` `inspection.md` names a third reason: the open `gaps.md` row `The whole suite \| the orchestrator broad run`. The second inspector (`e0f25057`) wrote that it reads `agents/inspector.md` step 4 otherwise and dropped that reason. The row leaves out that two inspectors read step 4 two ways on an open row that defers the suite to the broad run. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md` *Not verified* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over the merged branch: the full suite, `ruff check` and `ruff format --check`. The suite stays labelled `unverified`. | `agentory/config.json` `Broad gate` | the orchestrator |
| Whether an open `## Not verified` row that defers the suite to the broad run is a `withheld` reason under `agents/inspector.md` step 4, which two inspectors read two ways in the runs of `ec47a120`. This work's own `gaps.md` holds such a row. | `agents/inspector.md` step 4; `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md` *Not verified* | the orchestrator |
| The Linux and Windows legs of CI. | `tests/skills/test_broad_gate.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `<scratch>/clone/.venv/bin/python <scratch>/test_tmp_rule_ops.py <scratch>/clone` | No refusal and no unread line. For each of the eight operations, `to-stands=True` and `from-stands=False` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/behaviour/test_the_inspector_inspects.py`, with step 5's sentence put back as #1983's side alone ("as after a run that failed or was stopped, or where your prompt named no PID") through the `Edit` tool | exit 1: 1 failed, 37 passed. `test_step_5_reads_the_gate_record_and_runs_nothing` failed on "as after a run that failed and was recorded over no file the base fails, after a run that was stopped". Then edited again |
| The same command, with the sentence put back as this branch's side alone ("while the gate still runs or after a run that failed and was recorded over no file the base fails") | exit 1: 1 failed, 37 passed, the same case. Restored with `git checkout` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/skills/test_gate_compare.py`, at `4927050d` | exit 0: 46 passed |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, before this record was written | exit 0. It printed that round 3's `target:` is behind HEAD, for merge `87ad6f75`'s resolution of `agents/inspector.md` and for a base commit's path. It also printed the four notices at `frame/design.md:214`, which are weighed in `## Confirmations`, and a line for each merged-in work item, "judged at its own pull request". It printed no refusal and no `File length` line |
