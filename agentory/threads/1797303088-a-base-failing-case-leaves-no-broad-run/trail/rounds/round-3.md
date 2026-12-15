# Review round 3: 1797303088-a-base-failing-case-leaves-no-broad-run

```iadd
target: aa6f5dec, fixes 539a80eb..aa6f5dec
```

This is a verifying round over the range `539a80eb..aa6f5dec`, which holds four commits:

- the orchestrator's correction row at `a109e934`;
- the fix pass's code at `1b3f5801` and its texts at `98cf3b3a`;
- the orchestrator's in-place rewrite of `## Removes` row 1 and *Scope* item 9, with a second correction row, at `aa6f5dec`.

`<scratch>` below is this round's scratch directory. `<scratch>/clone` is a `git clone --no-local` of the branch at `aa6f5dec`, with the worktree's `.venv` copied in and run through the clone's own interpreter. Each run named below was made in that clone, and `<root>` is the repository's top. From round 2 this round carried only coordinates: the shapes of its probes and the four pins its notices named. It settled each question again by a run.

The round found no defect. The gate now keys a case by the part of its node ID after the first `::`, inside the file the record places by its path. That key holds in both layouts round 2 showed, and for each shape asked of it here: a parametrized ID holding `::`, a case in a class, and a collection error. Its seams are held by cases that fail when each is broken.

## Findings

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `gate_record.read_record` keeps `nodeid.partition("::")[2]`, which is `""` for a collection of the file and `None` for a line with no node ID (`skills/verify/scripts/gate_record.py:330-342`). `compare_at_base` names an unheld case as `<file>::<case>`, or as the file alone (`skills/verify/scripts/gate_compare.py:318-324`). Round 2's two layouts were written again and run at `aa6f5dec`. With a `pytest.ini` above the worktree, and with a `tests/pytest.ini` the branch adds, the gate exited 0 under `BROAD GATE PASSED` and wrote ``on-base: `tests/test_two.py` ``. Round 2's third case, a collection the branch broke in a file the base fails, still reads `new` and names `tests/test_two.py`. Executed.

The fix replaced how a case is named, and each kind of line the whole node ID handled still has a case that pins it: a test line in any phase, a parametrized ID, a case in a class (`K::m`), a failed collection (`""`) and a line with no node ID (`tests/skills/test_gate_record.py`, `test_accepts_the_node_ids_of_each_files_failed_lines`). The search `git grep -n -F 'node id' aa6f5dec -- docs skills agents templates` prints only sentences that state the new key, the name of a line with no node ID, or `templates/setup/config.md:520`, which is about placing a file. Executed.

Round 2's finding 2 is closed `deferred a correction row of frame/plan.md *Judgments of the run*, written by the orchestrator`, so this round does not write it up again. Its home has acted. At `aa6f5dec`, `## Removes` row 1 and *Scope* item 9 of `frame/design.md` read as round 2's paste-ready text. *Judgments of the run* holds a row that opens with "Which frame statement this corrects:" and names both. Read.

What matched: round 1's rewritten closes stand. Findings 1, 5 and 6 of `trail/rounds/round-1.md` now read `verdict: fixed 574d1a33`, and the chain check run before this record printed no refusal for any of them. Executed.

What matched: whether the tests protect the new key at its seams. Three breaks were made in the clone with the `Edit` tool and restored after each run:

- keeping the whole node ID failed five cases, both rootdir cases of `tests/skills/test_broad_gate.py` among them;
- keying by the part after the last `::` failed the reader's case, through its class case `K::m`;
- naming a collection as `<file>::` failed `test_names_a_failed_collection_by_its_file_alone`.

Executed (`## Probes`).

What matched: the key's shapes, run over a base built for them. A base branch committed the same failing files that stood at `HEAD`, and the gate was run with that branch as its base:

- A parametrized ID holding `::` (`test_p[a::b]`) and a class case (`TestK::test_m`) were recorded with ``on-base: `tests/test_colons.py`, `tests/test_klass.py` ``, under the plain layout, with an ini above the worktree, and with an ini the branch adds.
- A parameter the branch adds beside them, `test_p[a::c]`, read `new` and was named `tests/test_colons.py::test_p[a::c]`, so the `::` inside the brackets stays part of the case.
- A collection error at both commits, under a key with `--continue-on-collection-errors`, was recorded with ``on-base: `tests/test_broken.py` ``, in the plain layout and with an ini above the worktree.

Executed.

What matched: each `## Rule changes` operation still stands in `docs/`. The eight operations of `frame/design.md` parse with no refusal. With whitespace collapsed, each `to` stands in its file at `aa6f5dec` and no `from` of a `change` does, among them the rewritten `add` on `docs/running/the-broad-gate.md`. Executed.

The four notices the chain check prints at `frame/design.md:214` are the ones round 2 weighed, one line lower. Neither the operation nor any of the four pins changed in this range. Neither test file holds the string `what-a-script-gates`. The two files passed at `aa6f5dec`, where the operation is applied: 46 passed. None is a finding.

Two limits of the key were run and are no finding, since the frame states both:

- A parametrized ID built from a path of the worktree names the case differently at the two commits. The probe's ID read `test_p[p0]` at `HEAD` and held the scratch worktree's path at the base, so the file read `new` and the run exited 1. The frame's chosen row "The gate compares cases inside a file" names this as its failure scenario.
- Under pytest's default, a collection error stops the session with exit 2. The gate then reads the run as S8 and records nothing, whatever the base fails. So the comparison of a collection case is reached only under `--continue-on-collection-errors`.

## Nits

| What differs | Location |
|---|---|
| *Operational impact* still bounds the wrong allow to "a case the base's record holds failing under the same node id", and the correction row of `a109e934` now keys a case by the part of its node ID after its first `::`. `agentic pr-body` copies this section into the body, where no correction row stands beside it. | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over the branch: the full suite, `ruff check` and `ruff format --check`. The suite stays labelled `unverified`. | `agentory/config.json` `Broad gate` | the orchestrator |
| The inspector's verdict over a recorded block, from a session whose plugin directory is a clone of the branch (phase 3's *Verified by* cell). | `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md` *Not verified* | the orchestrator |
| The Linux and Windows legs of CI for the new gate cases, the rootdir cases among them. | `tests/skills/test_broad_gate.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r3.py -s`, with the file written in the clone | 7 passed in 15.63s. Round 2's ini above the worktree and the ini the branch adds: exit 0, ``on-base: `tests/test_two.py` ``. Round 2's broken collection: exit 1, `new`, naming `tests/test_two.py`. A parameter built from a path of the worktree: exit 1, `new`, naming `tests/test_pathy.py::test_p[p0]`, while the base's ID held the scratch worktree's path. The three shapes in one base under the default key: exit 1, since the collection error stopped the session with exit 2 and no test ran |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_proofer_r3b.py -s`, with the file written in the clone | 6 passed in 3.29s. `test_p[a::b]` and `TestK::test_m`: exit 0 with ``on-base: `tests/test_colons.py`, `tests/test_klass.py` `` in each of the plain, `above` and `added` layouts. A collection error at both commits under `--continue-on-collection-errors`: exit 0 with ``on-base: `tests/test_broken.py` ``, plain and `above`. `test_p[a::c]` added by the branch: exit 1, `new`, naming `tests/test_colons.py::test_p[a::c]` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/skills/test_gate_record.py tests/skills/test_gate_compare.py tests/skills/test_broad_gate.py`, with `nodeid.rpartition("::")[2]` in `read_record` | exit 1: 1 failed, 128 passed (`test_accepts_the_node_ids_of_each_files_failed_lines`). Restored |
| The same command, with the whole `nodeid` kept in `read_record` | exit 1: 5 failed, 124 passed, among them `test_accepts_a_case_the_base_fails_where_pytests_rootdir_moves[above]` and `[added]`. Restored |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/skills/test_gate_compare.py tests/skills/test_gate_report.py tests/skills/test_broad_gate.py`, with `compare_at_base` naming every case `<file>::<case>` | exit 1: 1 failed, 138 passed (`test_names_a_failed_collection_by_its_file_alone`). Restored |
| `<scratch>/clone/.venv/bin/python <scratch>/test_tmp_rule_ops.py <scratch>/clone` | No refusal and no unread line. For each of the eight operations, `to-stands=True` and `from-stands=False` |
| `<scratch>/clone/.venv/bin/python -m pytest -p no:cacheprovider -q tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/skills/test_gate_compare.py`, at the target, where the operation on `docs/running/what-a-script-gates.md` is applied | exit 0: 46 passed |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, before this record was written | exit 0. No refusal of round 1's closes. It printed that a verifying round is owed for round 2's finding 1, and the four notices at `frame/design.md:214`, each "a test pins text this operation takes out of `docs/running/what-a-script-gates.md`", which are weighed in `## Confirmations`. It printed no `File length` line |
