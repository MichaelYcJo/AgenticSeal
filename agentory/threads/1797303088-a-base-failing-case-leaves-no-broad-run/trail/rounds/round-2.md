# Review round 2: 1797303088-a-base-failing-case-leaves-no-broad-run

```iadd
target: 539a80eb, fixes f94faaf3..539a80eb
```

This is a verifying round over the range `f94faaf3..539a80eb`: the framer's fold at `37cdbd55`, the fix pass's code at `574d1a33`, and its test commits up to `215fd55d`. `<scratch>` below is this round's scratch directory. `<scratch>/clone` is a `git clone --no-local` of the branch at `539a80eb`, with the worktree's `.venv` copied in and run through the clone's own interpreter. Each run named below was made in that clone, and `<root>` is the repository's top.

From round 1 this round carried coordinates only: the shape of its probe, the lines of `skills/verify/failing-on-base.md` and `skills/verify/orchestration.md` its findings named, and the four pins its last `## Probes` row weighed. It did not carry round 1's weighing of those pins. This round settled that question again by a run (see the paragraph on the notices below).

The fix holds for the case round 1's probe planted, and the gate now refuses a failing case the branch adds to a file the base fails. The comparison by case adds a defect of its own, though. It compares whole pytest node IDs, and a node ID depends on pytest's rootdir (the directory pytest takes as the root of every test name). An unchanged case that fails at both commits reads `new` wherever the rootdir differs between the worktree at `HEAD` and the gate's scratch worktree at the base (finding 1). Finding 2 is a sentence of `## Removes` that round 1's finding 4 named in its grounds, and that neither the fix nor the fold corrected.

## Findings

### 1. The comparison by case reads an unchanged case the base also fails as `new` wherever pytest's rootdir differs between `HEAD`'s worktree and the base's scratch worktree

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/gate_record.py:324-329`, `skills/verify/scripts/gate_compare.py:186-190`, `skills/verify/scripts/gate_compare.py:310-320`, `tests/skills/test_gate_record.py`, `tests/skills/test_gate_compare.py`, `tests/skills/test_broad_gate.py`
evidence: executed `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r2.py -s` (cases `test_tmp_an_ini_above_the_worktree_moves_the_node_ids_at_head` and `test_tmp_a_tests_ini_the_branch_adds_moves_the_node_ids_at_head`); executed `git grep -n -F 'node id' 539a80eb -- docs skills agents templates lib tests`; read `templates/setup/config.md:520`, `tests/skills/test_agentic_pytest_record.py:17`, `skills/verify/scripts/gate_compare.py:277-283`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the units are `gate_record.read_record`, which now keeps each failed line's whole node ID in `failing_cases`, and `gate_compare.base_word`, which gives `failing on base too` only where the base's set holds each of `HEAD`'s IDs. The same units held round 1's finding 1, at `gate_record.py:319` and `gate_compare.py:165-181` at `f94faaf3`.

The frame's chosen row "The gate compares cases inside a file" stands on G16: "one case has one node id at `HEAD` and in the base's scratch worktree". The fix stored the whole ID as that row has it. The defect comes from G16's probe, which ran over the fixture repository. That repository has no pytest configuration file, so the rootdir is the repository's top at both commits. pytest builds a node ID as a path relative to its rootdir, and it picks the rootdir from the configuration files it finds at and above the arguments. The gate runs the command at `HEAD` in the work item's worktree, and at the base in a scratch worktree that `tempfile.mkdtemp` places elsewhere (`gate_compare.py`, `compare_at_base`). So the two runs name one case differently wherever:

- a configuration file stands above the worktree and not above the scratch directory. This happens to a repository with no pytest configuration of its own whose clone lies under a directory holding a `pytest.ini`, a `tox.ini` with a `[pytest]` section, or a `setup.cfg` with a `[tool:pytest]` section; or
- the branch adds or moves a pytest configuration file.

The probe over the base `red-base`, which fails `tests/test_two.py::test_two`, kept that one failing case unchanged at `HEAD`:

- With a `pytest.ini` in the directory that holds the worktree, the gate exited 1 under `BROAD GATE FAILED`, read `tests/test_two.py  new`, and printed `tests/test_two.py: the base's record does not hold this case failing: repo/tests/test_two.py::test_two`.
- With a `tests/pytest.ini` that the branch adds, it exited 1 the same way and named `test_two.py::test_two`.

Before the fix, both runs read `failing on base too` and were recorded. Now a run that fails only in a case the base fails cannot be recorded in these layouts, which is the issue's *Done when*. Nor can the orchestrator name the file by hand, because a file that reads `new` fails the run whatever the flag names (S3). The word `new` also tells the orchestrator that "this work broke it" (`skills/verify/orchestration.md` *The broad gate*), so the work goes back to the implement and review loop for nothing. The tree already knows the cause: `templates/setup/config.md:520` says a report's node ID "alone never places it". The recorder's tests rule out "a path made from a node id and a rootdir" (`tests/skills/test_agentic_pytest_record.py:17`). The docstring of `compare_at_base` says the file's name lets "no rootdir and no argument" in (`gate_compare.py:282`). The node ID now in the comparison lets both in.

The file is already placed by `path`, which `record_path` makes relative to each run's own worktree. So the part of the node ID after its first `::` names the case inside the file at both commits, whatever the rootdir. *Alternatives considered* leaves to the build "How the record's reader holds a file's failing cases", so this fix needs no frame decision. G16's conclusion and the chosen row's ground "one case has one node id" need a correction row from the orchestrator. The search above is a sample (contract rule 12). It printed these statements of "by node id", which the fix pass rewrites to the node ID's part after its file:

- `docs/running/the-broad-gate.md:162`, which is also the `to` of the `add` operation of `## Rule changes` on that file in `frame/design.md`;
- `skills/verify/orchestration.md:83`;
- `templates/setup/config.md:441`;
- the docstrings at `skills/verify/scripts/gate_compare.py:19`, `:177-183` and `:235-238`, and `skills/verify/scripts/gate_record.py:100-103`.

The cases whose node IDs change are in `tests/skills/test_gate_record.py` (`test_accepts_the_node_ids_of_each_files_failed_lines`), `tests/skills/test_gate_compare.py` (`BY_CASE` and the cases after it) and the pins in `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:173` and `:180`. The probe's first case belongs in `tests/skills/test_broad_gate.py` as a regression case.

```python
# skills/verify/scripts/gate_record.py, read_record, in place of lines 324-329.
# No OS precondition: `::` is pytest's own separator in a node id, and the file
# is placed by `path` above, relative to the run's own worktree.
                # The case's name inside its file: the node id's part after
                # its first `::`, or "" for a failed collection of the file
                # itself. The part before it is the file as pytest names it
                # from its rootdir, which differs between the worktree at
                # `HEAD` and the base's scratch worktree where a configuration
                # file above one of them, or one the branch adds, moves the
                # rootdir. None where the line has no node id.
                nodeid = value.get("nodeid")
                record.failing_cases.setdefault(named, set()).add(
                    nodeid.partition("::")[2]
                    if isinstance(nodeid, str) and nodeid
                    else None
                )

# skills/verify/scripts/gate_compare.py, compare_at_base, the naming of an
# unheld case (lines 316-320), so the report still names `<file>::<case>`:
                    unheld[f] = sorted(
                        NO_NODE_ID
                        if case is None
                        else (f"{f}::{case}" if case else f)
                        for case in held
                        if case is None or case not in base_holds
                    )
```

```iadd
verdict: fixed 1b3f5801
answer: `gate_record.read_record` keeps, inside the file its `path` places, the part of each node id after its first `::` (`""` for a collection of the file, `None` for a line with no node id), and `compare_at_base` names an unheld case as `<file>::<case>` or the file alone. Every text that said the gate compares by node id is rewritten (`gate_compare.py` and `gate_record.py` docstrings, `skills/verify/orchestration.md`, `templates/setup/config.md`, `docs/running/the-broad-gate.md`, the `to` of that operation in `frame/design.md`, `changelog.md`), found by a search on "node id" run again over the tree and a read of its output. The proofer's two layouts are the `above` and `added` cases of `test_accepts_a_case_the_base_fails_where_pytests_rootdir_moves`, seen red with `agentic red --from 574d1a33` (4 failed there, with the reader's and the collection's cases). The S21 nit is answered by `test_compares_a_failed_collection_of_the_file_as_a_case` and `test_names_a_failed_collection_by_its_file_alone`.
location: `skills/verify/scripts/gate_record.py`, `skills/verify/scripts/gate_compare.py`, `tests/skills/test_gate_record.py`, `tests/skills/test_gate_compare.py`, `tests/skills/test_broad_gate.py`
```

### 2. `## Removes` and *Scope* item 9 say a failed run over `failing on base too` files no longer goes to a second run and then to the person, and `skills/verify/orchestration.md` keeps that rule for the failed runs the gate does not record

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/design.md:222`, `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/design.md:52`
evidence: read `skills/verify/orchestration.md:183-196`, `skills/verify/scripts/gate_on_base.py:13-20`, `frame/design.md` S8; executed `git grep -n -i -E "no second run|second run of the gate|asks for no second run" 539a80eb -- skills docs agents templates agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/changelog.md`
reopens: round-1#4
```

Why it matters: round 1's finding 4 named this sentence in its grounds. "The frame's `## Removes` row 1 says 'The gate records such a run (S1), so no second run and no person is owed'. That holds only for runs S1 covers, not for the S8 runs." The fix rewrote *Three returns and stop* and its pin. The fold rewrote `## Removes` in place but left that row. So the fact the finding repaired still stands wrong in the frame, and the close did not cover its class.

At the target, *Three returns and stop* reads (`skills/verify/orchestration.md:184-196`): "a failed run whose files read only `failing in one run of two` or `failing on base too` shows no breakage …, and runs the gate again". Where that run fails the same way, "the orchestrator names the files in its report to the person". The gate leaves such a run unrecorded wherever its second run at `HEAD` counts a session that stopped part-way, a report left out of every list or a line that did not parse (S8, `gate_on_base.py:14-16`). So the rule the row says is removed stays for those runs. The row's last sentence names only `failing in one run of two` as the case it stays for. *Scope* item 9 says the same texts "no longer send a run whose failures are the base's to a second run and then to the person".

`agentic pr-body` copies `## Removes` into the pull request body. The settle reads it as what goes in return for the mechanism the work adds (`CONTRIBUTING.md` *What a change to a gate must carry*). A settle acting on the row counts a removal that did not happen as payment for the mechanism. It could also take out the clause of *Three returns and stop* that still serves the S8 runs. `## Removes` is a part a script reads, which the correction row of *Judgments of the run* says the fold rewrites in place. Fix:

```markdown
| The rule that a failed run whose files read only `failing on base too` is run again and, where it fails the same way, goes to the person, for a run the gate now records (S1) | `skills/verify/orchestration.md` *The broad gate* | The gate records such a run (S1), so no second run and no person is owed for it. The rule stays for a failed run whose files read `failing in one run of two`, and for a failed run over `failing on base too` files that the gate does not record (S8). |
```

*Scope* item 9, its last clause: "and no longer send a run the gate records over files whose failures are the base's to a second run and then to the person".

```iadd
verdict: deferred a correction row of `frame/plan.md` *Judgments of the run*, written by the orchestrator
answer: *Three returns and stop* in `skills/verify/orchestration.md` already says what the finding asks of the document: a failed run whose files read only `failing in one run of two` or `failing on base too` shows no breakage, and a run the gate recorded exited 0. What stands wrong is the frame's `## Removes` row 1 and the last clause of *Scope* item 9 in `frame/design.md`, and the finding's fix is a change to those frame statements. This pass makes no edit for it.
location: `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/design.md`
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: a failing case that the branch adds to a file the base fails no longer passes the gate. Round 1's probe was written again from its `## Probes` row and run at `539a80eb`. The gate exited 1 under `BROAD GATE FAILED`, read `tests/test_two.py  new`, named `tests/test_two.py::test_branch_broke` on the line `gate_report.NOT_AT_BASE` gives, and wrote no `trail/gate.md`. Executed. Finding 1 above is the regression the same fix brought.

```iadd
confirms: round-1#2
```
What holds: both places in `skills/verify/failing-on-base.md`, at `:23-26` and `:39-41`, read "does not fail at the base, a case the base does not hold among them". Round 1's search `git grep -n -F 'passes at the base' 539a80eb -- skills agents docs templates tests` now prints `failing-on-base.md:39`, whose "A file that passes at the base" is a separate reason and is correct. It also prints the pin of absence at `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:57` and an unrelated pin at `:111`. Executed. The correction row's items (3) and (4) replace S12's and S13's wording.

```iadd
confirms: round-1#3
```
What holds: `skills/verify/failing-on-base.md:56-65` opens with "Where the block holds either line" and reads the order inside a script the key runs. Step 3, at `:42-48`, withholds over a named file that the kept output shows no failure of. Round 1's search for "Where the block holds an `on-base:` line" prints only round 1's own record at `539a80eb`. Executed.

```iadd
confirms: round-1#5
```
What holds: `pr_body.py#FROM_AT_BASE` now says only that the lines "name test files the run failed in", and `test_states_no_partys_read_of_the_files_in_its_opening_sentence` pins it. `docs/forms/the-inspection.md` holds the rule that a block appended after the verdict owes the inspector where it names a new file. `skills/code-review/orchestration.md:588-593` cites that rule beside its rule on a merge after the verdict. Read.

```iadd
confirms: round-1#6
```
What holds: `changelog.md` stands with a `### Fixed` entry and a `### Process changes` row. Each sentence of the entry matches the target, apart from "by node id", which finding 1's fix changes. Read.

What matched: whether the tests protect the change at the seams the fix diff touches. The seams are where `broad_gate.gate` hands the cases and the dict of unheld cases to `gate_compare.compare_at_base`, and where it hands that dict to `gate_report.failure_lines`. Each seam was broken in the clone with the `Edit` tool and then restored. Each break failed `test_refuses_a_case_the_branch_added_to_a_file_the_base_fails` and `test_refuses_a_case_only_the_first_run_failed_in_a_file_the_base_fails` of `tests/skills/test_broad_gate.py` (`## Probes`). Executed.

What matched: whether each `## Rule changes` operation stands in the policy root as written. All eight operations of `frame/design.md` were parsed with `skills/settle/scripts/rule_changes.py#parse`. With whitespace collapsed, each `to` stands in its file at `539a80eb` and no `from` of a `change` does. Executed.

What matched: where the diff put each subject that *Scope* item 12 placed. The comparison is in `gate_compare.py`, the reading of the node IDs in `gate_record.py` and the naming in `gate_report.py`. `broad_gate.py` only builds the two runs' cases and passes them on, and `gate_on_base.py` keeps its judgment and reads the word. Read.

The notices `chain_check.py` prints at `frame/design.md:213` were weighed by a run, and none is a finding. Each pin holds the word `` `failing on base too` `` or its constant. Each reads that word from a file the operation does not edit: `templates/setup/config.md` at `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:277`, *Three returns and stop* of `skills/verify/orchestration.md` at `:331`, `agents/crafter.md` at `:476`, and the constant `gate_compare.ON_BASE` at `tests/skills/test_gate_compare.py:41`. Neither file opens `docs/running/what-a-script-gates.md`. The build has already written the operation into that file, so the target is the state the settle leaves. The two files passed with the operation applied, and passed again with its `from` put back in its place. The word the pins hold is a fact a reader acts on, the word the gate prints, and the operation takes it out of only one row of that document.

One added case holds no fact the frame states and adds nothing to its group: `test_compares_the_file_alone_where_no_cases_are_given` (`tests/skills/test_gate_compare.py:118`) asserts what `test_accepts_a_file_the_base_fails_or_passes` (`:64`) already holds, the file compared alone where no cases are given.

## Nits

| What differs | Location |
|---|---|
| S21's *Verifiable how* cell names "cases of the comparison for a failed collection". The build's case for a failed collection is of the reader (`tests/skills/test_gate_record.py`, `test_accepts_the_node_ids_of_each_files_failed_lines`), and no case of `base_word` or `compare_at_base` uses one, since the comparison treats a collection's node ID as any other. This round's probe ran a collection the branch broke in a file the base fails, and the gate read it `new` and named `tests/test_two.py`. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/design.md` *User scenarios & acceptance* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The chain check prints a refusal for round 1's findings 1, 5 and 6: "reads `verdict: fixed 215fd55d`, and `215fd55d` touches no path its `location:` names". Their code fix is `574d1a33`. The check reads that field exactly, so this round writes no finding on it, and the close blocks need correcting before the pull request is ready. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/trail/rounds/round-1.md:54`, `:174`, `:199` | the orchestrator |
| The broad gate over the branch: the full suite, `ruff check` and `ruff format --check`. The suite stays labelled `unverified`. | `agentory/config.json` `Broad gate` | the orchestrator |
| The inspector's verdict over a recorded block, from a session whose plugin directory is a clone of the branch (phase 3's *Verified by* cell). | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md` *Not verified* | the orchestrator |
| The Linux and Windows legs of CI for the new gate cases. | `tests/skills/test_broad_gate.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/skills/test_gate_compare.py tests/skills/test_gate_record.py -x` | 52 passed. A check that the copied `.venv` runs in the clone, and no evidence for any finding |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r2.py -s`, with the file written in the clone | 3 passed in 2.05s. Case 1, a `pytest.ini` in the directory holding the fixture repository, base `red-base`, `tests/test_two.py::test_two` failing unchanged: exit 1, `tests/test_two.py  new`, "the base's record does not hold this case failing: repo/tests/test_two.py::test_two". Case 2, a `tests/pytest.ini` the branch adds: exit 1, `new`, naming `test_two.py::test_two`. Case 3, an import error the branch adds to `tests/test_two.py`: exit 1, `new`, naming `tests/test_two.py` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r1.py -s`, round 1's case 1 written again in the clone | 1 passed. The gate returned 1 under `BROAD GATE FAILED`, read `tests/test_two.py  new`, named `tests/test_two.py::test_branch_broke`, and wrote no `trail/gate.md` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/skills/test_broad_gate.py tests/skills/test_gate_report.py tests/skills/test_gate_compare.py`, with `broad_gate.py` handing `None` in place of the unheld cases to `gate_report.failure_lines` | exit 1: 2 failed, 133 passed. `test_refuses_a_case_the_branch_added_to_a_file_the_base_fails` and `test_refuses_a_case_only_the_first_run_failed_in_a_file_the_base_fails` failed. Restored |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/skills/test_broad_gate.py tests/skills/test_gate_compare.py`, with `broad_gate.py` handing `None` in place of the cases to `gate_compare.compare_at_base` | exit 1: 2 failed, 99 passed. The same two cases failed. Restored |
| `<scratch>/clone/.venv/bin/python <scratch>/test_tmp_rule_ops.py <scratch>/clone` | No refusal and no unread line. For each of the eight operations, `to-stands=True` and `from-stands=False` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/skills/test_gate_compare.py`, at the target, where the operation on `docs/running/what-a-script-gates.md` is applied | exit 0: 44 passed |
| The same command, with the operation's `from` put back in place of its `to` in `docs/running/what-a-script-gates.md` through the `Edit` tool | exit 0: 44 passed. Restored with `git checkout` |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, before this record was written | exit 0. Four notices at `frame/design.md:213`, each "a test pins text this operation takes out of `docs/running/what-a-script-gates.md`", naming `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:277`, `:331`, `:476` and `tests/skills/test_gate_compare.py:41`, each holding "failing on base too". They are weighed in `## Confirmations`. The run also printed the three refusals of the row under `## Not judged`, and that a verifying round is owed. It printed no `File length` line |
