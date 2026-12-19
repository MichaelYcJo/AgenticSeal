# Phase 1: 1797694830-preflight-refuses-record-faults

## What this phase found

In this record, `<root>` is the worktree's top, `<scratch>` is the
crafter's scratch directory for this work item, and `<owlery>` and
`<seal>` are scratch clones of Owlery and of this repository. Each clone
was fetched from the source clone with its remote refs, so that the
targets of the reading resolve. The phase's code stands at `ab445d5f2`.

**The frame holds as it stands, with two exceptions that HEAD contradicts.**
No correction row stands in `frame/plan.md` *Judgments of the run*. The
frame was judged against `skills/implement/SKILL.md` *The frame is judged
before it is built to*. Two of its lines are contradicted by what the
build ran. Neither line is the build's to write:

- **G6 and S6 name the wrong record.** `frame/design.md` G6 says that at
  the target of verdict `402765c4`, Owlery's `1797310251`, phase 1's
  Status cell "names a commit". S6's case is set on that row. The cell
  reads `` built `fd8fc6af8`, fixed `de4760825` ``. That is no commit as
  `run_path.COMMIT_CELL` reads one, and S6 is defined by that reading. So
  S6 refuses nothing there. The tree's `agentic gate --preflight` at
  `5eb0d3d29b` in `<owlery>` printed `PREFLIGHT PASSED`.
  - The case on that row, `Test_phases::test_accepts_the_status_cell_of_402765c4_as_no_commit`,
    holds that the arm decides nothing on the cell. The rule of S6 is
    shown on a built record, in
    `Test_phases::test_refuses_a_commit_with_no_record_under_a_crafter_route`.
  - No record of the reading shows S6's refusal. The `missing-record`
    ground stands outside the 47, so the count below does not move.
  - The orchestrator reads this departure. A statement of G6 that holds
    would say that the cell names two commits in prose.
- **The two `add` operations of `frame/design.md` `## Rule changes` cannot
  both stand verbatim.**
  - The design gives the same sentence twice: as the last sentence of the
    first `to` and as the last cell of the second. It runs to 30 words.
  - Written so, `tests/text/test_no_passage_is_pasted_into_a_second_file.py::test_no_pair_of_rule_documents_shares_a_run`
    failed with "docs/running/the-broad-gate.md and
    docs/running/what-a-script-gates.md share 16 runs of 15 words". That
    test enforces `docs/layout/the-record-layout.md` on a copied passage,
    and under it the copy is the defect.
  - So the row in `docs/running/what-a-script-gates.md` *The checks* ends
    with "the judgments of meaning `docs/running/the-broad-gate.md` *What
    the gate runs* names: the inspector". That links to the paragraph that
    holds the sentence. The first `to` stands as the design gives it,
    wrapped at the documents' limit; the settle's reading collapses
    whitespace.
  - The built arm reads the difference exactly.
    `python3 skills/verify/scripts/gate_records.py --base origin/main` at
    `ab445d5f2` printed `agentory/threads/1797694830-preflight-refuses-record-faults/frame/design.md:241: `add`: its `to` is not in `docs/running/what-a-script-gates.md` section `The checks`; `agentic settle`'s dry run would still write it`
    and exited 1.
  - The design is not the build's to write. Of the two repairs that
    `skills/code-review/gate-to-pull-request.md` gives, this one takes a
    correction row on that operation plus a rewrite of its `to` in place
    to the row as the tree holds it (`skills/implement/decisions-after-the-frame.md`).
    Until then the preflight on this branch fails on this one line.

**Answers to the four `left to the build` rows of `frame/plan.md`
*Alternatives considered*:**

1. **Which tree the arm reads.** It reads records and policy documents
   from the working tree, as `agentic unverified`, `agentic path` and
   `agentic settle` read them. The row says that no reader breaks either
   way. Reading the working tree keeps one reader per record, the one
   those commands already use.
2. **The members of S1 that the row does not name.**
   `Test_memo::test_refuses_each_memo_its_reader_refuses` holds one case
   for each of these:
   - a row of three cells;
   - a row of one cell;
   - a separator that is not one;
   - a header of another shape;
   - an empty `Who must answer` cell.

   `Test_memo::test_refuses_a_memo_that_is_no_utf8_text` holds the S11
   member. The case on the memo of G3 is
   `Test_memo::test_refuses_the_rows_of_three_cells_of_the_memo_of_1797363383`.
   Q1 of `frame/questions.md` stays open at its default, **It counts**.
3. **Places changed beyond *Scope* items 2 and 3**, for the proofer:
   - the docstring of `parse` in `lib/routing.py`. It said that no script
     reads the `Implementation` row, and it now names the records arm as
     that row's one script reader;
   - the tuple of arm names in `skills/verify/scripts/gate_check.py`,
     which gains `RECORDS_NAME`;
   - in `tests/skills/test_broad_gate.py`:
     - `PARTS` gains `records`, since the copy-of-the-plugin cases load
       each part by name;
     - the green-tree case reads `records.txt` and its command line;
     - a case for S10 and S8 is added;
   - the case of the four names in `tests/skills/test_gate_check.py`;
   - `NO_SUBCOMMAND` in `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`,
     which classifies `gate_records.py` as an arm with no subcommand. That
     test failed when the arm was first named in a shipped document.

   The search behind "no other place lists the arms" was
   `git grep -n -i -E "(chain|mode)[ ,]+(and )?(mode|chain)[ ,]+arms|arms? (alone|only)|chain and mode|the three arms|two record arms|record arms" -- ':!agentory' ':!docs/experiments'`
   at `ab445d5f2`. It returned these hits:
   - `skills/verify/orchestration.md:48` says "the gate's record arms",
     which names no arm and holds;
   - `skills/verify/scripts/broad_gate.py`, where the sentence of line 80
     is the one this phase rewrote;
   - three docstrings of `tests/skills/test_broad_gate.py` that name the
     arms a case answers, which hold;
   - `tests/text/test_broad_gate_rule.py`, which names the preflight's
     arms without listing them.

   The 31 tracked files outside the records that name the preflight were
   listed with `git grep -l -i preflight`. None lists its arms by name
   except `broad_gate.py`.
4. **The count of the 47 grounds the built arm refuses: 4.** This is
   `executed` on the 42 grounds whose target resolves in a clone.
   - **Method.** For each ground of
     `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv`
     whose `subtype` is `open-row` or `frame-cell`:
     - the target came from the framer's per-verdict table;
     - the clone was checked out at the target on the branch that the
       work item's `routing.md` names;
     - this command was run in the clone:
       `python3 <root>/skills/verify/scripts/gate_records.py --base <target> --root <clone>`

     The probe is `<scratch>/test_tmp_count.py`, and its output
     `<scratch>/count.out` holds 47 grounds: 21 runs exiting 1 and 21
     exiting 0.
   - **The four counted**, each by its key in `kinds.tsv` (repository,
     work item, verdict, reason):
     - `owlery 1797234242 bff8bbe4 1.1`, S4: the `Phase|` table that stops
       at row 1;
     - `owlery 1797542348 dd24fcfd 1.1`, S5: phase 1's record stands with
       an empty Status cell;
     - `owlery 1797483315 11e1c187 1.1`, S7: eight `change` operations;
     - `owlery 1797642901 642b134d 1.1`, S7: the two `add` operations, at
       `design.md:95` and `:100`.
   - **Not counted.** `owlery 1797233188 cfdc8c09 2.1`: at its target S7
     refuses every operation of the design, but the ground says that the
     `to` disagrees with a correction row and with HEAD, which is a
     judgment of meaning. G9 also left it out.
   - **Exits of 1 not counted.** Many targets of `179723…` work items
     exited 1 on S7 lines that are not their ground's fault (A12). None
     of the 26 `open-row` grounds is refused.
   - **The 5 grounds no clone holds:**
     - `agenticseal 1797303091 52861cf7 1.2`;
     - `agenticseal 1797320444 e736f58f 2.1`;
     - `agenticseal 1797547200 e266053c 1.1`;
     - `agenticseal 1797553874 4b398c1e 1.1`;
     - `agenticseal 1797553874 4b398c1e 1.2`.

     Their targets resolve in neither `<seal>` nor the source clone,
     since squash merges left them unreachable. None of them is a fault
     that S1, S4, S5, S6 or S7 reads: by `kinds.tsv`'s text they are three
     open rows and two `Verified by` cells.

**The real-path runs of the first *Done when* item**, `executed`, by the
probe `<scratch>/test_tmp_preflight.py`. Output is in
`<scratch>/preflight.out`. Each run was
`python3 <root>/skills/verify/scripts/broad_gate.py --preflight --base <target>`
in `<owlery>` at the record's commit, on the branch that its `routing.md`
names:

| Scenario | Record | Commit | Last lines printed |
|---|---|---|---|
| S1 | `1797363383` | `0a1bcda9c` | `PREFLIGHT FAILED`; `gaps.md:8` and `:11`, "3 cells, expected 2" |
| S4 | `1797234242` (`bff8bbe4`) | `63dff25bd` | `PREFLIGHT FAILED`; `frame/plan.md`, the `Phase\|…` table that stops, beside 4 S7 lines |
| S5 | `1797542348` (`dd24fcfd`) | `1c2e0af31` | `PREFLIGHT FAILED`; phase 1's record stands while its Status cell is empty |
| S6 | `1797310251` (`402765c4`) | `5eb0d3d29b` | `PREFLIGHT PASSED`: the departure above |
| S7 | `1797483315` (`11e1c187`) | `75a8837f8` | `PREFLIGHT FAILED`; 8 `change` lines |
| S7 | `1797642901` (`642b134d`) | `9dd3f609f` | `PREFLIGHT FAILED`; 2 `add` lines |

Every case on a record copies the record's part into
`tests/skills/test_gate_records.py`, with the commit and lines it was cut
from. A script compared each part with its source before the parts were
written. `SECTION_11E1C187` leaves out line 238 of Owlery's
`docs/iadd.md`, which links the specification by its old repository name.
`tests/text/test_the_plugin_names_the_method_aicd.py` refuses that name
outside the records, and the operation's `to` is absent from the section
with or without the line.

**How the work items are chosen.** The work items judged are the ones the
chain arm judges, composed from `chain_check.py`'s own units: `changed`,
`declared_for_this_branch`, `changed_routing`, `carried_by` and
`read_record`. `frame/design.md` *Scope*, *Out* item 3 keeps
`chain_check.py` unchanged, so the arm calls the units rather than adding
one.

**Seen red and mutation**, each as the command and the last line it
printed:

- Each case of `tests/skills/test_gate_records.py` other than
  `test_census` was turned red by at least one mutant of this run. The
  map from case to mutant is read from `<scratch>/mutants-all/`:
  ```
  bin/agentic mutate skills/verify/scripts/gate_records.py --replace <36 pairs> --tests "bin/test tests/skills/test_gate_records.py -q -p no:xdist" --out <scratch>/mutants-all
  agentic mutate: 36 mutants, 36 red, 0 SURVIVED, 0 with no verdict (114.7s)
  ```
- The seam in `broad_gate.py`:
  - mutant 1 runs `python -c pass` in place of the arm. It turned red the
    green-tree case and the new S10 and S8 case;
  - mutant 2 loads no `gate_records.py`. It turned red
    `test_refuses_a_copy_that_lacks_one_part_in_the_loaders_sentence[records]`
    and the S10 and S8 case.
  ```
  bin/agentic mutate skills/verify/scripts/broad_gate.py --replace '        [py, gate_records.__file__, "--base", base.commit, "--root", root],' '        [py, "-c", "pass"],' --replace 'gate_records = sibling.load("skills/verify/scripts/gate_records.py")' 'gate_records = gate_report' --tests "bin/test tests/skills/test_broad_gate.py -q -p no:xdist -k 'record_its_reader or lacks_one_part or green_tree'" --out <scratch>/mutants-broad_gate
  agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (13.2s)
  ```
- The case of the four names in `tests/skills/test_gate_check.py`:
  ```
  bin/agentic red --from 8c4ebbd24 --tests "bin/test tests/skills/test_gate_check.py -q -p no:xdist -k one_word" skills/verify/scripts/gate_check.py
  agentic red: red (exit 1 with the paths as 8c4ebbd24 holds them, exit 0 at HEAD 7f72bf8c5; 0 of 1 paths did not stand at 8c4ebbd24, and 0 files of HEAD's were taken out; 1.5s)
  ```

**The suites of the *Verified by* cell**, at `ab445d5f2`:

```
bin/test tests/skills/test_gate_records.py tests/skills/test_broad_gate.py tests/skills/test_gate_check.py -q
136 passed, 1 skipped in 10.55s
```

```
bin/test tests/text tests/behaviour -q
1 failed, 2166 passed, 24 skipped, 1 warning in 17.83s
```

The one failure is
`tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`.
It names this work item, which had no `gaps.md` before the commit that
closes the phase writes it.

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 228 check lines in 83 rule files hold.
```
