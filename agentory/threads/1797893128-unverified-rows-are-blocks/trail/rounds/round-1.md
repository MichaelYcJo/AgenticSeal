# Review round 1: 1797893128-unverified-rows-are-blocks

```aicd
target: ec50f1f89 against origin/release/next
```

The round reviewed the branch's own commits from `f77e24cca` to `3a3d291bc` and the merge `dacc49e2b` against `origin/release/next` at `cd4a9cf48`, in a `git clone --no-local` of the worktree at `ec50f1f89`. In the commands below, `<clone>` is that clone and `<scratch>` is the round's scratch directory. The merge's resolution changed nothing (`git show --remerge-diff dacc49e2b` printed no hunk), and the files both sides touched hold no new sentence on the memo from the base side.

Carried and not re-established: Owlery's reader giving H1's shapes the readings of H2 (`frame/grounding.md` *Facts* F3, A13), an older build refusing a block memo (F10, A10), and the builder's mutation runs over the units it added, which the phase records state and this round read as claims. This round broke the seams between `lib/gaps.py` and each of its readers itself (`## Probes`).

The owner's ask that no text keep stating the memo's table was read over the whole tree at the target, merged-in texts among them. The shipped texts outside the work items' directories hold no such sentence beyond the kept lines. The test files of the memo's units still do, which finding 1 lists. One case holds no fact the frame states and lags the new form: the `LEAKS` patterns of `tests/text/test_the_person_is_told_where_each_issue_stands.py:95` still name the field `who must answer` and none of `answerer`, `closure` or `unverified`.

## Findings

### 1. The test files of the memo's units still say a row has cells, a second cell and an Item cell

```aicd
severity: must
kind: promise not shown
location: `tests/skills/test_close_row.py:111`, `tests/skills/test_close_row.py:284`, `tests/skills/test_close_row.py:321`, `tests/skills/test_close_row.py:550`, `tests/skills/test_close_row.py:590`, `tests/skills/test_close_row.py:869`, `tests/skills/test_settle.py:2774-2778`, `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py:141-147`, `tests/lib/test_answerer.py:5`, `tests/lib/test_answerer.py:49`, `tests/lib/test_answerer.py:85-86`, `tests/lib/test_answerer.py:109`, `tests/lib/test_answerer.py:136`, `tests/lib/test_closed_row.py:6-7`, `tests/lib/test_closed_row.py:63`, `tests/lib/test_closed_row.py:108`, `tests/lib/test_closed_row.py:118`, `tests/lib/test_closed_row.py:124-125`, `tests/lib/test_closed_row.py:176`, `tests/lib/test_closed_row.py:183`, `tests/skills/test_gate_records.py:26`, `tests/text/test_the_memo_form_gives_the_answerer_openings.py:70`
evidence: executed `git grep -n -i -w -E 'cells?' -- tests/skills/test_close_row.py tests/skills/test_open_row.py tests/skills/test_gate_records.py tests/skills/test_unverified_check.py tests/lib/test_gaps.py tests/lib/test_answerer.py tests/lib/test_closed_row.py tests/behaviour/test_a_work_items_branch_is_never_rewritten.py tests/text/test_the_memo_form_gives_the_answerer_openings.py tests/text/test_the_memo_form_gives_the_closing_openings.py tests/text/test_settle_reads_before_it_removes.py` and `git grep -n -i -w -E 'cells?' -- tests/skills/test_settle.py tests/skills/test_pr_body.py tests/skills/test_agentic.py` in `<clone>`, each printed line read
```

Why it matters: `frame/design.md` A14 promises that at the last phase's close no sentence outside the work items' directories states the table or its cells, except the kept lines, and the owner asked on 2026-12-21 that the change not leave two sentences of the tree saying different things. The modules now say `answerer:` value and `closure:` value (`lib/answerer.py:1`, `lib/closed_row.py:1`), and the docstrings of their own cases still say cell. Two of them change words in the same docstring: `tests/lib/test_answerer.py:3-5` opens on "the `answerer:` value" and then says "each a cell `read` answers None for", and `tests/lib/test_closed_row.py:3-7` does the same for `closure:`. `tests/skills/test_close_row.py:111` says "The second cell the command writes", which is false since `close_row.py#closure_of` writes a `closure:` line. A builder who next edits these cases reads the old form as the present one. The search of *Phases* row 2 did not print them because it matched `second cell of <a/the> <closed/open> row` and not `cell` alone, and `frame/plan.md` *Alternatives considered* left each further place to the build.

The command above searches one word over the test files of the memo's units, so it is a sample under contract rules 12 and 19, and a sentence that states the cells in other words escapes it. The lines it printed and this finding leaves out are of three kinds: the `Status` and phase cells of `frame/plan.md`, a variable or parameter named `cell`, and a sentence that describes what a historical record held, as the Owlery rows of `tests/skills/test_gate_records.py:160-162` and `tests/lib/test_closed_row.py:71` do, or what a fixture helper converts from the old form, as `tests/skills/test_gate_records.py:67-69` and `:133` do. The fix pass reads each printed line again for the class.

```text
Rewrite each sentence at the locations to the block's terms, with no change to any assertion:
- "cell" of an open row -> "`answerer:` value"; "cell" of a closed row and "second cell" -> "`closure:` value";
  "Item cell" -> "`item:` value"; "the cell names <commit>" -> "the `closure:` line names <commit>".
- tests/skills/test_close_row.py:111  """The `closure:` value the command writes for WORDS at COMMIT."""
- tests/skills/test_close_row.py:869  """S12: the `closure:` value is `ran` with the command as ..."""
- tests/skills/test_settle.py:2774    rename to test_a_removed_record_prints_a_closure_in_an_opening_as_it_stands,
                                      docstring: "a closed row whose `closure:` value holds an opening of
                                      `lib/closed_row.py` is printed as any closed row's `closure:`, whole, ..."
- tests/behaviour/test_a_work_items_branch_is_never_rewritten.py:141  rename to
      test_a_closed_row_cites_the_home_of_what_its_closure_names, and the comment at :146
      "The `closure:` line's rule is stated once, in the home, ..."
- tests/lib/test_answerer.py:85 and tests/lib/test_closed_row.py:108  rename to
      test_refuses_a_value_that_opens_with_no_opening; tests/lib/test_closed_row.py:124 to
      test_refuses_a_run_whose_coordinates_a_value_cannot_hold.
- tests/skills/test_gate_records.py:26  "# The reader of a closed row's `closure:` value, loaded on its own ..."
- tests/text/test_the_memo_form_gives_the_answerer_openings.py:70
      "# Each text that tells a party what to write in the `answerer:` value or how to read an ..."
```

```aicd
verdict: fixed c2b639ce5
answer: Each listed sentence, the further ones `git grep -i cell` found in the same files (test names among them) and, in the added `location:` path, the row's "cell" and "column" now name the block's `answerer:`, `closure:` or `item:` line, with no assertion changed; after the last commit the two evidence commands print 97 and 34 lines, each a variable or parameter named `cell`, a `Status`, plan or question table's cell, a historical record's cell or a conversion from the old form; old test names stay only in three other work items' records of past runs; `agentic range agentory/threads/1797893128-unverified-rows-are-blocks --from ec50f1f89` at c2b639ce5 wrote 1499 lines, read to the end as the 1495 lines at b68d00dad plus a diff of the two files; `git grep -i -E '\bsecond cell\b|\bItem cell\b|the row.s cell\b'` outside `agentory/` and CHANGELOG.md prints nothing; these searches are a sample, and a sentence stating cells in other words is left to the next round.
location: `tests/text/test_a_moved_rule_leaves_its_definition.py`
```

### 2. The open-row row of the script table says `--nothing` without `--why` is refused at exit 1, and the command exits 2

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/what-a-script-gates.md:124`
evidence: executed `.venv/bin/python skills/implement/scripts/open_row.py <scratch>/probe-item --nothing; echo "exit $?"` in `<clone>`, which printed argparse's usage, `agentic open-row: error: --nothing needs --why, which the block writes as `grounds:``, and `exit 2`; read `skills/implement/scripts/open_row.py:470-473`, `skills/implement/scripts/open_row.py:52-54`
```

Why it matters: the row's *Refuses* cell opens "refuses at exit 1, writing nothing," and lists "`--nothing` without `--why`" among those refusals. `open_row.py#checked` refuses that combination through `p.error`, which exits 2, and the command's own docstring gives 2 to "arguments argparse refuses". A party that reads exit codes directly, as contract rule 1 asks, and follows this table reads 2 as a file it could not read or write when the cause was a missing argument. The `## Rule changes` row on `docs/running/what-a-script-gates.md` *The checks* is read against this sentence.

```text
In the `agentic open-row` row of docs/running/what-a-script-gates.md, take
"`--nothing` without `--why` or over a memo that holds a row block" out of the exit-1 list as
"`--nothing` over a memo that holds a row block", and add after the list:
"; refuses at exit 2, as argparse does, `--nothing` without `--why`"
```

```aicd
verdict: fixed b68d00dad
answer: The `agentic open-row` row now lists `--nothing` over a memo that holds a row block at exit 1 and `--nothing` without `--why` at exit 2, as `open_row.py` and its docstring give them; `git grep -- --nothing` outside `agentory/`, `tests/` and CHANGELOG.md shows no other text giving it another exit code.
```

## Confirmations

What matched: whether the change does what the issue asks, for its three *Done when* items. The template writes the blocks and `lib/gaps.py#check_text` reads them at every writer and the records arm (`templates/records/sdd-gaps.md:7-14`, `skills/verify/scripts/gate_records.py:239-250`); `agentic unverified` exits 1 and `agentic settle --apply` keeps the directory with the head's line for a memo of the old form (the `## Probes` breaks of `lib/gaps.py#open_record_rows` and `unverified_check.py`); the duplicate id, the `none` beside rows and the placeholder value are refused (`lib/gaps.py:182-194`, `lib/fields.py:374`). The shipped texts that named the table, its cells or `- nothing` state the blocks: the search of *Phases* row 2 printed nothing beyond `frame/keep-2.txt` at the target, and a search of `Who must answer`, `second cell`, `no-change block`, `- nothing`, `| closed ` and the word `closed` over the tree outside `agentory/threads` printed only kept lines, the `## Removes` block, `agentory/follow-up.md` and the test lines of finding 1.

What matched: whether what worked before still works. The commands keep their arguments, refusals and whole-file replacement, apart from `--why` now being required with `--nothing`, which `frame/plan.md` *Alternatives considered* chose. The writers place a block as H3 and H4 state: the probe file's `test_tmp_writers` showed `begun` dropping `## Scope confirmation`, a second row after the first with a blank line each side, an `unverified: none` block replaced by a row, a memo ending at its closer with no line end, and a CRLF memo closed with its line ends kept, each read back as `rows` or `none`. A work item in flight with a memo of the old form is refused until rewritten, which `frame/plan.md` *Operational impact* states.

What matched: whether the tests protect the change. Each of nine seams between `lib/gaps.py` and its readers, broken in turn, failed a case named for it (`## Probes`).

## Nits

| What differs | Location |
|---|---|
| The phase's *Verified by* cell gives the build a run of `bin/agentic open-row` on this work item's memo, read by `bin/agentic unverified` on it for exit 0 and the row printed open, and *Runs* labels the clone runs alone. This round ran `bin/agentic unverified agentory/threads/1797893128-unverified-rows-are-blocks` at the target: exit 0, both rows printed open with id, item and answerer. | `agentory/threads/1797893128-unverified-rows-are-blocks/trail/phases/phase-1.md` *Runs* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the issue's sentence "A settle lets a directory go only on `none` or on `rows` with no open row" reaches a released directory that holds no `gaps.md`. `lib/gaps.py#open_record_rows` returns no row there, so `--apply` removes it as before, and H2 names no reading for an absent memo. | `lib/gaps.py:242-264`, `frame/design.md` *Data & interfaces* H2 | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the typecheck, which no agent runs. The memo labels it honestly as row 1, `answerer: the broad run`, and row 2 gives the Windows and Linux legs to `.github/workflows/test.yml`. | `agentory/threads/1797893128-unverified-rows-are-blocks/gaps.md` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `.venv/bin/python -m pytest tests/lib/test_tmp_round1_probe.py -q -s -p no:xdist -p no:cacheprovider` in `<clone>` | 2 passed. The readings: the old head quoted in a fenced block of `## Not done` or as a prose line beside a valid row reads `old form` (the plan's chosen row on the head accepts this); a line opening an HTML block above a row, and a row in a list item, read `unread` at the fence; the template as shipped reads `unread` at `item:`'s placeholder; a memo of `- nothing` alone reads `no block`; `closure:` before `state:` reads `unread`; an opener with a trailing space and a `~~~aicd` fence read `no block` with a notice; `item: <what> x` reads `rows`; an indented old head reads `no block`; a CRLF memo reads `rows`. The writers' placements are in the second confirmation. |
| break: `lib/gaps.py#open_record_rows` drops the entry of a memo it cannot count; `unverified_check.py` drops `memo.errors`; `gate_records.py#answerers` names `row.line`. Then `.venv/bin/python -m pytest tests/skills/test_settle.py tests/skills/test_unverified_check.py tests/skills/test_gate_records.py tests/lib/test_gaps.py -q -n 4 -p no:cacheprovider` | 14 failed, 399 passed: among them `test_apply_keeps_a_memo_of_the_old_form_with_why`, `test_names_a_memo_of_the_old_form_at_its_head_and_exits_1`, `test_refuses_each_of_several_rows_at_its_own_line` and `test_refuses_to_read_a_memo_it_cannot_count_as_nothing_open`; each break restored from HEAD |
| break: `gate_records.py#memo` returns no refusal; `unverified_check.py` emits no notice; `settle.py#apply` drops the fence lines. Then the same command over `test_settle.py`, `test_unverified_check.py` and `test_gate_records.py` | 11 failed, 337 passed: `test_apply_names_a_fence_like_a_block_and_decides_nothing`, `test_names_a_fence_like_a_block_and_changes_no_exit_code` and each `test_refuses_each_memo_its_reader_refuses` member among them; restored |
| break: `gate_records.py#main` drops the notices; `settle.py#survey` drops `fences`. Then the same command over `test_settle.py` and `test_gate_records.py` | 2 failed, 298 passed: `test_the_dry_run_names_a_fence_like_a_block`, `test_accepts_a_fence_like_a_block_and_prints_it_beside_each_item`; restored |
| `.venv/bin/python skills/implement/scripts/open_row.py <scratch>/probe-item --nothing; echo "exit $?"` | `exit 2` with argparse's usage line (finding 2) |
| `bin/agentic unverified agentory/threads/1797893128-unverified-rows-are-blocks` | exit 0; `2 open · 0 closed`, each row printed with its id, item and answerer |
| the search of *Phases* row 2 of `frame/plan.md`, piped through `diff` against `frame/keep-2.txt` | no output, exit 0 at the target, after the merge |
