# Review round 1: 1798511389-two-checks-that-do-not-earn-their-cost-leave

```aicd
target: c2f6a884f against release/next
```

The base is `8c10d7e6f`. The code under review is `0edf81826`; the commit after it adds records alone.

## Findings

### 1. The rebuilt-module record cannot be written for an old file split between modules, or for a module that lost or gained a case

```aicd
severity: should
kind: unforeseen defect
location: `CONTRIBUTING.md:377`, `CONTRIBUTING.md:379`
evidence: executed `git grep -n -F -e 'item count' -e 'number of items' -e 'only moved' -e 'cases were' c2f6a884f -- CONTRIBUTING.md docs skills agents agentory/threads/1798511389-two-checks-that-do-not-earn-their-cost-leave`; read `CONTRIBUTING.md:373-400`, and `CONTRIBUTING.md` at `8c10d7e6f`, *The test layout*
```

Why it matters: the paragraph is now the only instruction for confirming a move, since no command does it any more. It gives no usable answer in two cases that the text at the base answered.

- **An old file whose cases go to two modules, or that keeps some for later.** The new text sets the count per module: the items of "the old files before" and of "the new files after", "which are equal". If an old file of five items sends three to one module and two to another, each module's record reads five before and three or two after. The counts differ although nothing was lost. The base text avoided this. One run covered a group of modules, and an old file that kept cases for a later group stood in both lists. The removed cases `test_accepts_an_old_file_split_across_two_new_files` held both shapes. That unit of counting left with the command, but the count that replaces the command still needs it.
- **A module with a case cut or added and every other case moved.** Such a module is not "written anew", has no case "changed beyond its place, its name or the class around it", and is not one "whose cases were only moved". The text names neither a table nor a count for it. At the base the move check exited 1 there, and the module carried the table. *A module's old cases get one verdict each* does ask for a table for one kind of cut, but not where the guarded behaviour has left the tree.

The rest of the paragraph has one reading without the removed command, including the sentences on a changed case in a file with no `TARGET` and the census case left out of both counts.

The search also printed `frame/design.md` H1 and S4 and the `chosen` row of `frame/plan.md` on the item count. H1 states the count in the same per-module form, so it follows this fix. The other two, and `changelog.md`, stay true. The search is a sample: it finds the fact in these words only.

The snippet replaces the bullet from its start to "the review's to read." The sentences after it stay.

```markdown
- the mutation table of each module written anew, or with a case added, cut,
  merged or changed beyond its place, its name or the class around it. For
  modules whose cases were only moved, the record carries in its place the
  number of items pytest collects from the old files before and from the new
  files after, the census case left out of both, which are equal, with the
  command that printed each. One count covers a group, the modules rebuilt
  together: it takes every old file the group's cases came from and every new
  file the group wrote, and an old file that keeps cases for a later group is
  counted both before and after. That a moved case is unchanged is the
  review's to read.
```

```aicd
verdict: fixed 62123abfd
answer: The proposed text was read against H1 and the base's text and applied: the count covers a group of modules rebuilt together, an old file that keeps cases for a later group is counted before and after, and a module with a case added, cut or merged carries the table. H1 of `frame/design.md` states the same, and the three nits are corrected in the same commit. No test file changed. The evidence search at that commit still prints S4, the `chosen` row on the item count, `changelog.md` and `trail/phases/phase-1.md`, which stay true; the lines it prints in `docs/checks/` and `chain_check.py` are of other facts. The read of the range ran at `62123abfd`: `agentic range <item> --from c2f6a884f --out <scratch>/range.txt` printed `wrote: <scratch>/range.txt, 87 lines` and `bytes: 7957 in the file, 6014 in its hunks, 1733 in its records`, and it reached line 87. The search is a sample, and other words for the fact are not searched
```

## Confirmations

What matched: the change does what #2204 asks. The analyser and its cases left `tests/skills/test_session_cost.py`; `--moved`, `--from` and `--to` left `skills/verify/scripts/test_layout.py` with their cases; both rows left `agentory/follow-up.md`. The reading and the owner's decision stand on the issue. A search of the tree outside `agentory/threads/` for the option, the move check, the analyser's names and the removed functions printed no statement of either check. What `CONTRIBUTING.md` puts in the move check's place is finding 1.

What matched: what worked before still works. `--check` and `--pairs` gave the same exit code, stdout and stderr at the base and at the target in each case run: this repository's whole tree and a path of it, a constructed tree with refusals of several kinds, a file that does not parse, a missing path, a directory outside a repository, no `git` on `PATH`, and an index git cannot read. Only argparse's usage and its list of required options differ, which is the removal itself. `Unreadable` was raised only by the move check's units, so no path of the two modes lost a handler. `skills/verify/scripts/session_cost.py` changed in one docstring alone.

What matched: the tests protect the change. A comparison of the case names in `tests/skills/test_session_cost.py` at both commits shows that only the analyser's cases left. In `tests/skills/test_test_layout.py`, `Test_main` kept its two rows for a git that does not answer, and the row that left passed `--moved`. The guards the analyser also held are each held by a case that runs the report: `count`, `context_ends`, `token_thirds` and the size read in `branch_declarations` were broken one at a time, and every break was seen red. The claim of four red guard mutants holds.

Cases that drive another program: none in `tests/skills/test_session_cost.py` (cases and a docstring part removed), `tests/skills/test_test_layout.py` (cases removed; the changed case calls `main` in process over a git reading it replaces).

The module docstring of `tests/skills/test_session_cost.py:9` still says that the cases of `tests/test_a_derived_number_reaching_an_int_carries_a_guard.py` were placed in the file. It is dated to #942's phase 6 and no step acts on it, so it is no finding.

## Nits

| What differs | Location |
|---|---|
| H1 asks for equal counts and does not leave the census case out, which `CONTRIBUTING.md` does | `agentory/threads/1798511389-two-checks-that-do-not-earn-their-cost-leave/frame/design.md` *Data & interfaces* |
| H1 says that what the section says of where a table's mutants sit stays, and the build rewrote the sentence on a case in a file with no `TARGET`, which rested on the move check's output | `agentory/threads/1798511389-two-checks-that-do-not-earn-their-cost-leave/frame/design.md` *Data & interfaces* |
| "The issue orders #2204 before #2205 and #2206": the bodies of the three issues state no such order | `agentory/threads/1798511389-two-checks-that-do-not-earn-their-cost-leave/frame/plan.md` *Overlap with the release* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the target | the whole tree | the orchestrator, by the dispatched CI run |

## Probes

`<scratch>` is the round's scratch directory, outside the repository.

| Command | Result |
|---|---|
| `python3 -I <scratch>/test_tmp_compare.py`: the script of each commit run over the same trees, 16 argument sets and an index git cannot read under both modes | each run of a mode alone was equal in exit code, stdout and stderr. The three argument errors (both modes, no mode, an unknown option) differ in the usage text and the option list, and exit 2 at both |
| the same probe, `--moved HEAD --from a --to b` and `--check --to a` at the target | usage and exit 2 for each |
| `bin/agentic mutate skills/verify/scripts/session_cost.py` with 7 `--replace` pairs, `--tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist"` | 7 red. `count`, its `except OverflowError`: `test_a_nan_token_count_does_not_end_the_report`. `count`, its finite test: `test_a_non_finite_field_counts_as_zero_and_its_call_keeps_the_rest`. `context_ends`, its finite test and its `OverflowError`, and `token_thirds`, its `except` and its finite test: `test_a_sum_of_entered_values_does_not_end_the_report`. `branch_declarations`, its `ValueError`: `test_a_work_item_on_another_local_branch_is_read` |
| `bin/test tests/skills/test_test_layout.py -q -p no:xdist` | 40 passed, run to build the clone's virtual environment |
