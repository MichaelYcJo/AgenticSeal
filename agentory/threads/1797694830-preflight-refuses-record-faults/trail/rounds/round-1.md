# Review round 1: 1797694830-preflight-refuses-record-faults

```aicd
target: b58ca9dd6 against release/next
```

The round read the branch against the merge base `4512b5580` of
`origin/release/next`. In this record, `<scratch>` is the proofer's scratch
directory for this work item, `<clone>` is a `git clone --no-local` of the
worktree under it at `b58ca9dd6`, with the worktree's `.venv` copied in and
run through the copy's interpreter, and `<owlery>` is the clone of Owlery
the spawn prompt names, read with `git show` alone. Round 1 has no earlier
record, so no fact was carried from one; every verdict below was reached at
this target.

## Findings

### 1. Two parametrized cases of the new test file repeat what a case on a reading's record already covers

```aicd
severity: should
kind: unforeseen defect
location: `tests/skills/test_gate_records.py:75`, `tests/skills/test_gate_records.py:147`
evidence: read `tests/skills/test_gate_records.py:62-69`, `tests/skills/test_gate_records.py:75`, `tests/skills/test_gate_records.py:131-141`, `tests/skills/test_gate_records.py:147`; executed a count of the pipes of each phase row of `PHASES_BFF8BBE4`, through `ast.literal_eval` over the test file at `b58ca9dd6`, which printed 5 for row 1 and 6 for row 2
```

Why it matters: `agents/proofer.md` *Each new test is read against its
group* makes a test that covers nothing its group does not already cover a
`should` finding. Two entries of the new file are such tests.

- `Test_memo::test_refuses_the_rows_of_three_cells_of_the_memo_of_1797363383`
  (`tests/skills/test_gate_records.py:62-69`) hands `memo` a table whose rows
  read as three cells, and asserts the sentence `3 cells, expected 2`, its
  path and its lines. The first entry of
  `Test_memo::test_refuses_each_memo_its_reader_refuses`
  (`tests/skills/test_gate_records.py:75`) hands `memo` one row of three cells
  and asserts the same sentence and the same path. It reaches the same branch
  of `lib/gaps.py#parse_section`, the `len(cells) != 2` refusal, through the
  same call. `frame/design.md` S1 asks for "a case ... for each member, the
  first on the rows of G3's record", so the first member's case is the
  record's case, and the entry adds a second case for the same member.
- `Test_phases::test_refuses_the_table_of_bff8bbe4_that_lost_a_separator`
  (`tests/skills/test_gate_records.py:131-141`) hands `phases` a `## Phases`
  table whose row 1 holds four cells under a header of five. The count above
  shows it: 5 pipes. The first entry of
  `Test_phases::test_refuses_each_table_the_reader_of_agentic_path_refuses`
  (`tests/skills/test_gate_records.py:147`) hands it a row of four cells under
  the same header, and asserts the `stops at` sentence the record's case
  already asserts. `frame/design.md` S4 asks for "a case on the row of G5's
  record `bff8bbe4`, and one for each other member". The other member is a
  second `## Phases` section, which the entry on line 148 holds. A row of too
  few cells is the record's own member.

Each entry is one more case the file's next editor maintains. Each holds a
fact that a case beside it already holds.

```python
    @pytest.mark.parametrize(
        ("body", "said"),
        [
            (TABLE + "| an item |  |\n", "an empty cell"),
            (TABLE + "| closed an item |  |\n", "an empty cell"),
            (TABLE + "| <item> | <who> |\n", "the template's placeholder"),
            (TABLE + "| closed | a run |\n", "a bare `closed`"),
            ("## Not done\n\nnothing\n", "no `## Not verified` section"),
            (NOTHING + "\n" + NOTHING, "more than one `## Not verified` section"),
            (NOTHING + "\n<!-- a comment -->\n", "comment"),
            ("## Not verified\n\nall is verified\n", "found prose"),
        ],
    )
    def test_refuses_each_memo_its_reader_refuses(self, tmp_path, body, said):
        """S1's members other than the first, which the case on the memo of
        1797363383 holds: whatever sentence `lib/gaps.py` refuses with is the
        refusal, at the reader's line."""
```

```python
    def test_refuses_a_second_phases_section(self, tmp_path):
        """S4's other member: a second section. A row of too few cells is the
        member the case on `bff8bbe4` holds."""
        plan = HEADER + "| 1 | nothing | a | b | |\n\n" + HEADER
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(plan)})
        found = records.phases(R, item, rel)
        assert len(found) == 1 and "two `## Phases`" in found[0][2], found
```

The first snippet replaces the decorator, the signature and the docstring
of `test_refuses_each_memo_its_reader_refuses` at
`tests/skills/test_gate_records.py:72-88`, and the body below them stays.
The second snippet replaces the parametrized
`test_refuses_each_table_the_reader_of_agentic_path_refuses` and its
`@pytest.mark.parametrize` decorator whole, at
`tests/skills/test_gate_records.py:144-157`. No other statement of either
fact stands outside the file. `trail/phases/phase-1.md` lists S1's members,
but no later step acts on that record.

```aicd
verdict: fixed e24fcaaf7
answer: The finding holds, read against `frame/design.md` S1 and S4 and `skills/verify/scripts/gate_records.py#memo` and `#phases`: each entry reached the reader's branch the case on its record reaches, through the same call. `a8fc8ecc7` applies both paste-ready fixes as written: the three-cell entry leaves `test_refuses_each_memo_its_reader_refuses` and its docstring names the first member's case, and `test_refuses_a_second_phases_section` replaces the parametrized S4 case. The class was listed by taking `tests/skills/test_gate_records.py` apart into each case on a record (G3, G5, G6 `dd24fcfd`, G6 `402765c4`, G7 `11e1c187` and `642b134d`) and reading every case of its class against it. One further instance stood: the `built in two commits` entry of the S5 case of a Status cell that decides nothing reached, with no record under a `crafter` route, the branch the case on `402765c4` reaches, and with its record the branch the `deferred #N` entry reaches. `e24fcaaf7` takes it out and renames the case `test_accepts_a_deferred_status_cell_whether_or_not_its_record_stands`. The S5 case on `dd24fcfd` and the S7 cases on `11e1c187` (a `change` whose `to` is absent) and `642b134d` (an `add` whose section stands without its `to`) have no member entry that repeats them. Seen red: `test_refuses_a_second_phases_section` on two breaks of `phases`'s reader-refusal branch, and the renamed case on two breaks of its Status-cell rule (`agentic mutate`, 2 of 2 red each). The two mutation runs over the fixes left no mutant alive. Narrow set at `e24fcaaf7`: `bin/test tests/skills/test_gate_records.py tests/skills/test_broad_gate.py tests/skills/test_gate_check.py -q` gave 133 passed, 1 skipped. `bin/test tests/text tests/behaviour -q` gave 2170 passed, 24 skipped. The `Fast checks` command exited 0. The fixes change only the case file, so no run on the real path covers them and `changelog.md` is not changed. The finding's own statement that no other statement of either fact stands outside the file was checked again with `git grep -n -e "test_accepts_a_status_cell_of_another_shape" -e "built in two commits" -- ':!agentory/threads/*/trail/rounds/*'`, which printed none. `trail/phases/phase-1.md`, *left to the build* item 2, says that `test_refuses_each_memo_its_reader_refuses` holds a case for a row of three cells, a row of one cell, a separator that is not one, a header of another shape and an empty `Who must answer` cell. At `ab445d5f2` its entries held no row of one cell, no false separator and no header of another shape. At HEAD they also hold no row of three cells, which the case on the memo of `1797363383` holds. They hold an empty cell twice, the template's placeholder, a bare `closed`, no section, two sections, a comment and prose.
location: `tests/skills/test_gate_records.py:85`, `tests/skills/test_gate_records.py:144`, `tests/skills/test_gate_records.py:172`
```

## Confirmations

What matched: whether the change does what issue #2042 asks. For each of the issue's two faults the arm refuses the part a script reads exactly, through the reader the plugin already acts on. For the memo, that part is what `lib/gaps.py#check_text` refuses, the issue's own example of a `closed` row with an empty second cell among it (`tests/skills/test_gate_records.py:77`). For the frame cells, it is the `## Phases` table that `run_path.py#_plan` refuses, a Status cell that disagrees with the phase records, and an operation of `## Rule changes` its document does not hold (`skills/verify/scripts/gate_records.py:184-280`). The arm runs in the preflight (`skills/verify/scripts/broad_gate.py:427-434`). What stays a judgment is named and left to the inspector in `docs/running/the-broad-gate.md:189-205`. Read. The one part this round cannot settle is a row of `## Not judged`: whether the memo's record is a record of the reading's list.

What matched: whether what worked before still works. The diff leaves the chain and mode arms and their arguments unchanged. `lib/routing.py` changes in a docstring alone, and the one script that reads `parse(...)["implementation"]` is the new arm (`git grep` over `*.py` outside `tests/`). The new failure paths are the five refusals of `skills/verify/scripts/gate_records.py:102-114`, which are the fix the issue asks for, and the `Unread` lines, each of which fails closed. The arm run over this branch printed `read, and nothing refused` and exited 0. Records written with CRLF line ends read as their LF form, by the probe of `## Probes`. Executed.

What matched: whether the tests protect the change, with the seams the diff touches broken. The diff touches two seams: the gate's start of the arm, `skills/verify/scripts/broad_gate.py:429-434`, and the arm's calls into `lib/gaps.py`, `skills/code-review/scripts/run_path.py`, `skills/settle/scripts/rule_changes.py`, `skills/settle/scripts/settle.py` and `skills/code-review/scripts/chain_check.py`. The round broke the first seam twice in `<clone>`, and each break turned a case of `tests/skills/test_broad_gate.py` red (`## Probes`). The second seam is held by cases that call the real readers, with no stand-in. The build's mutation claim for the unit it adds is a claim of `trail/phases/phase-1.md`, read as one. Executed and read.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the memo of Owlery's `1797363383`, which stands at a `cleared` verdict and holds no ground of the 26, is "a record of the reading's list" for the memo's read under the issue's first *Done when* item. The frame took the default **It counts**, and the question is the meaning of the issue's own words | `frame/questions.md` Q1 | the owner, asked by the orchestrator |
| Whether the arm leaves the count at 4 at each of the 42 resolving targets, as `trail/phases/phase-1.md` claims. The round did not re-run the arm over them. It read the 47 ground texts of `kinds.tsv` against S1 to S7 and found the same four: `bff8bbe4` 1.1, `dd24fcfd` 1.1, `11e1c187` 1.1 and `642b134d` 1.1. It found `cfdc8c09` 2.1 outside them on the build's ground, since the repair the arm would name there writes the stale `to`. It found the five unreachable `agenticseal` grounds outside every read. It opened two of the copied records in `<owlery>`. Phase 1's Status cell at `1c2e0af31` is empty beside a standing phase record, and the cell at `5eb0d3d29b` reads `` built `fd8fc6af8`, fixed `de4760825` `` | `trail/phases/phase-1.md`, the count's item 4 | the orchestrator, which writes the count into the pull request body's first part |
| The suite over the whole tree, the repository-wide lint and the typecheck, labelled `unverified` by the build (contract rule 2) | `gaps.md` `## Not verified` | the orchestrator's broad run |
| The cases on Linux and Windows | `gaps.md` `## Not verified` | the pull request's checks, `.github/workflows/test.yml`, whose ubuntu and Windows legs run on every pull request |

The build's account was read as a claim. It held, except for one claim.
`trail/phases/phase-1.md`, under the answers to the `left to the build`
rows, item 2, claims that
`Test_memo::test_refuses_each_memo_its_reader_refuses` holds a case for "a
row of one cell; a separator that is not one; a header of another shape".
`tests/skills/test_gate_records.py:72-83` holds none of the three. Its
entries are three cells, an empty cell twice, the placeholder, a bare
`closed`, no section, two sections, a comment and prose. The frame leaves
the further members to the build, and no reader acts on the phase record's
list, so the difference grounds no finding.

The probe's case of a `remove` with no `from` refuses where the build took
out a `## Notes` section and a `### Notes` under another section of the same
document still stands. That refusal matches what
`skills/settle/scripts/rule_changes.py#apply_op` would do on that tree: it
would take out the other section. So the round opens no finding on it.

## Probes

| Command | Result |
|---|---|
| `python3 skills/verify/scripts/gate_records.py --base 4512b5580 --root .` in the worktree at `b58ca9dd6` | printed `agentory/threads/1797694830-preflight-refuses-record-faults: read, and nothing refused`; exit 0 |
| `<clone>/.venv/bin/python -m pytest -q -p no:cacheprovider tests/skills/test_gate_records.py` in `<clone>`, the baseline the breaks below are read against | 52 passed |
| Break B1: in `<clone>`, the arm's `gate_check.run(gate_check.RECORDS_NAME, ...)` call in `skills/verify/scripts/broad_gate.py:429-434` replaced by `pass` through `Edit`, then `<clone>/.venv/bin/python -m pytest -q -p no:cacheprovider -n 4 tests/skills/test_broad_gate.py tests/skills/test_gate_records.py`, then restored | 2 failed, 127 passed: `Test_gate::test_accepts_a_green_tree_and_runs_every_check_in_order` and `Test_gate::test_refuses_a_record_its_reader_refuses_in_the_preflight_and_the_broad_run` |
| Break B2: in `<clone>`, the arm handed `"--base", "HEAD"` in place of `"--base", base.commit` at `skills/verify/scripts/broad_gate.py:431`, then `<clone>/.venv/bin/python -m pytest -q -p no:cacheprovider -n 4 tests/skills/test_broad_gate.py`, then restored | 1 failed, 76 passed: `Test_gate::test_accepts_a_green_tree_and_runs_every_check_in_order`, on its line reading the records arm's command |
| `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider tests/skills/test_tmp_records_probe.py`, one probe file of eight cases over `memo`, `phases` and `rule_changes` | a valid memo with CRLF line ends: nothing refused; a plan and a `routing.md` with CRLF line ends, a phase record standing and the Status cell empty: the empty-Status refusal; a Status cell reading `` `abc1234` `` in backticks under a `crafter` route with no record: nothing refused; a `trail/phases/phase-2.md` with no plan row: nothing refused; an `add` whose wrapped `to` stands in a CRLF document: nothing refused; a `remove` of `S` whose heading stands only inside a fence: nothing refused; a `remove` of `Notes` where a `### Notes` stands under another section: refused, the heading still stands; a `change` whose `from` and `to` both stand: nothing refused |
| `git -C <owlery> show 1c2e0af31:agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/frame/plan.md` and the phase record beside it; `git -C <owlery> show 5eb0d3d29b:` of `1797310251`'s plan, `routing.md` and `trail/phases/` | phase 1's Status cell empty and `trail/phases/phase-1.md` standing at the first; at the second, the cell reads `` built `fd8fc6af8`, fixed `de4760825` ``, the route reads `crafter` and no phase record stands |
