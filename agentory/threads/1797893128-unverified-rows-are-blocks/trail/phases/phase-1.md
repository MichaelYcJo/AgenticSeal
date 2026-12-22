# Phase 1: 1797893128-unverified-rows-are-blocks

## What this phase found

### Departures from the frame and gaps filled

The proofer reads each against the diff.

- `lib/lines.py`'s `visible`, `comment_lines` and `INVISIBLE` had no caller left once `lib/gaps.py` read blocks, and are removed with their cases. `## Removes` does not name them. Judged against `skills/core/SKILL.md` *The rule a mechanism is kept against*: a change removes in the same commit what stood on the old fact.
- `tests/behaviour/test_this_repository_passes_its_own_checks.py` runs the memo reader over `agentory/threads`, so the released memos of the old form fail an exit-0 assertion. The frame says no workflow runs the command over the tree and does not name this case. The case now accepts `rows`, `none` and `old form`, and refuses `unread` and `no block`. Judged against `frame/plan.md` *Operational impact*, which keeps released memos in the old form until a settle.
- `templates/setup/config.md` *What no key governs* named the table's columns as literals a checker reads. `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py` holds that list to the reader's constants, so the list is rewritten here and not in phase 2.
- `check_text` returns the rows it could parse whatever the memo reads as, so the records arm still judges the `answerer:` and `closure:` values beside another block's refusal. A memo that cannot be counted is one entry from `open_record_rows`, with the item `""`.
- H3 has `agentic open-row` write after `## Not verified` where the memo holds no block. An existing memo with no block reads `no block` and is refused under H2 and A7, so that clause has no input that reaches it. A memo begun from the template gets the template's text with its block replaced.
- `evals/scripts/rule_cases.py` with its generated scaffolds, and the teammate flow's memo, are written as blocks, since a command reads each.

### Choices from `left to the build` rows

- `check_text` returns a `Memo` of `reading`, `rows`, `errors`, `notices` and `blocks`.
- The checks across keys and across blocks are in `lib/gaps.py`; `lib/fields.py` holds the grammar of one field.
- A records-arm refusal names the `answerer:` or `closure:` line.

### What phase 2 needs

- `lib/closed_row.py` cites the paragraph `skills/implement/SKILL.md` *The second cell of a closed row names exactly what closed the item* in its docstring and in `SECTION`, as `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py` and `tests/text/test_the_memo_form_gives_the_closing_openings.py` do. Renaming the paragraph renames each.
- `tests/text/` cases still pin phrases of the documents phase 2 rewrites.
- `frame/keep-2.txt` holds the lines of code and cases that keep the old form's head on purpose.

### Runs

At `04079d0f1`: `bin/test tests/text tests/behaviour -q` printed `2466 passed, 27 skipped, 1 warning`, `bin/test tests/e2e tests/evals -q` printed `218 passed`, `bin/test` over each test file the phase changed printed `1588 passed`, and the `Fast checks` command exited 0.

In a `git clone --no-local` of `04079d0f1` under the scratch directory, `bin/agentic unverified agentory/threads` exited 1 with the old form's line for each of 22 released memos. `bin/agentic settle --released-at d5a1c291f` listed each as a row that cannot be read, and the same with `--apply` exited 1, kept each and removed no directory.

### Seen red and mutation claims

`7f35e047f` is the commit before the change. Each command ran from the work item's worktree, and each is followed by the last line it printed.

```text
bin/agentic mutate lib/gaps.py --replace 'ORDER.index(key) < ORDER.index(last)' False --replace 'if key in got:
                return got[key].line, NONE_HOLDS' 'if False:
                return got[key].line, NONE_HOLDS' --replace 'if fields.GROUNDS not in got:' 'if False:' --replace 'if fields.GROUNDS in got:' 'if False:' --replace 'if key not in got:' 'if False:' --replace 'if closed and fields.CLOSURE not in got:' 'if False:' --replace 'if not closed and fields.CLOSURE in got:' 'if False:' --replace 'if ident in seen:' 'if False:' --replace 'if nones and row_blocks:' 'if False:' --replace 'for block in nones[1:]]' 'for block in []]' --replace 'if line.rstrip() == HEAD' 'if line == HEAD' --replace 'if head is not None:' 'if False:' --replace 'elif not read.blocks:' 'elif False:' --replace 'return row.state == fields.OPEN' 'return row.state != fields.OPEN' --replace '{row.item}  —  {row.answerer}' '{row.item} - {row.answerer}' --replace 'list(read.notices)' '[]' --replace 'if memo.errors:
        line, why' 'if False:
        line, why' --replace 'for row in memo.rows if is_open(row)]' 'for row in memo.rows]' --replace 'return [(GAPS, line, why) for line, why in memo.notices]' 'return []' --tests 'bin/test tests/lib/test_gaps.py -q -x -p no:xdist'
agentic mutate: 19 mutants, 19 red, 0 SURVIVED, 0 with no verdict (8.9s)

bin/agentic mutate lib/fields.py --replace '(?!<[^<>]*>\s*\Z)\S.*' '.*' --replace 'rf"{NONE_ID}|[1-9][0-9]{{0,14}}"' 'rf"{NONE_ID}|[0-9]+"' --replace 'rf"{OPEN}|{CLOSED}",' 'r".*",' --tests 'bin/test tests/lib/test_gaps.py -q -x -p no:xdist'
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.0s)

bin/agentic mutate skills/verify/scripts/unverified_check.py --replace 'open_rows = [row for row in memo.rows if GAPS.is_open(row)]' 'open_rows = list(memo.rows)' --replace 'for line_no, message in memo.notices:' 'for line_no, message in []:' --replace 'if not memo.errors and memo.rows:' 'if memo.rows:' --replace 'print(f"      open  {GAPS.said(row)}")' 'print("      open")' --tests 'bin/test tests/skills/test_unverified_check.py -q -x -p no:xdist'
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (3.1s)

bin/agentic mutate skills/settle/scripts/settle.py --replace 'if (held := reader.open_record_notices(records, f"{specs}/{i}"))' 'if (held := [])' --replace 'if found["fences"]:' 'if False:' --replace 'if not reader.is_open(row)
    ]' ']' --replace 'for name, line, why in reader.open_record_notices(records, directory)' 'for name, line, why in []' --replace 'out.write(f"    open in {name}: {said}\n")' pass --tests 'bin/test tests/skills/test_settle.py -q -x'
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (23.7s)

bin/agentic mutate skills/verify/scripts/gate_records.py --replace 'r.gaps.check_text(text).errors]' '[]]' --replace 'r.gaps.check_text(text).notices]' '[]]' --replace 'filter(r.gaps.is_open, r.gaps.check_text(text).rows)' 'r.gaps.check_text(text).rows' --replace 'row.lines[r.fields.ANSWERER]' row.line --replace '        if r.gaps.is_open(row):
            continue' '        if False:
            continue' --replace 'row.lines[r.fields.CLOSURE]' row.line --replace 'unread += notices(r, item, rel)' pass --tests 'bin/test tests/skills/test_gate_records.py -q -x -p no:xdist'
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (12.3s)

bin/agentic mutate skills/implement/scripts/open_row.py --replace '        (FIELDS.STATE, FIELDS.OPEN),' '        (FIELDS.STATE, FIELDS.CLOSED),' --replace '(FIELDS.GROUNDS, grounds)' '(FIELDS.ITEM, grounds)' --replace '    if nones:
        lines' '    if False:
        lines' --replace 'if end < len(lines) and lines[end].strip():' 'if False:' --replace 'skipping = line.strip() == SECOND_RUNG' 'skipping = False' --replace 'if memo.errors:
        return "".join(' 'if False:
        return "".join(' --replace 'if memo.reading != GAPS.ROWS or values != [row[1:6] for row in old] + [added]:' 'if False:' --replace 'return None if memo.reading == GAPS.NONE else ""' 'return None' --replace 'refusals += [MEMO.format(memo=memo, line=n, why=why) for n, why in held.errors]' pass --replace 'if memo_text is not None and not held.errors and rows:' 'if False:' --replace 'if GAPS.is_open(row) and (args.row in row.item or row.item in args.row):' 'if False:' --replace 'ident = max((row.id for row in rows), default=0) + 1' 'ident = len(rows) + 1' --replace 'block = FIELDS.assemble(pairs, FIELDS.MEMO)' 'block = chr(10).join(k + " " + v for k, v in pairs)' --replace 'why = reads_back(memo_text, after, new)' 'why = None' --tests 'bin/test tests/skills/test_open_row.py -q -x -p no:xdist'
agentic mutate: 14 mutants, 14 red, 0 SURVIVED, 0 with no verdict (69.2s)

bin/agentic mutate skills/implement/scripts/close_row.py --replace 'return [row for row in rows if GAPS.is_open(row) and text in row.item]' 'return [row for row in rows if text in row.item]' --replace 'f"{FIELDS.STATE} {FIELDS.CLOSED}{eol}",' 'f"{FIELDS.STATE} {FIELDS.CLOSED}" + chr(10),' --replace 'lines[at : at + 1] = [' 'lines[at + 1 : at + 1] = [' --replace 'if [r[1:6] for r in memo.rows] != wanted:' 'if False:' --replace 'refusals = [MEMO.format(memo=memo, line=n, why=why) for n, why in errors]' 'refusals = []' --replace 'if not errors and not rows:' 'if False:' --replace 'elif len(rows) > 1:' 'elif False:' --replace 'why = reads_back(text, after, row, second)' 'why = None' --tests 'bin/test tests/skills/test_close_row.py -q -x -p no:xdist'
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (126.6s)

bin/agentic red --from 7f35e047f --tests 'bin/test tests/skills/test_unverified_check.py -q -p no:xdist' skills/verify/scripts/unverified_check.py lib/gaps.py lib/fields.py lib/items.py lib/lines.py
agentic red: red (exit 1 with the paths as 7f35e047f holds them, exit 0 at HEAD 04079d0f1; 0 of 5 paths did not stand at 7f35e047f, and 0 files of HEAD's were taken out; 4.2s)

bin/agentic red --from 7f35e047f --tests 'bin/test tests/skills/test_settle.py -q -p no:xdist' skills/settle/scripts/settle.py lib/gaps.py lib/fields.py lib/items.py lib/lines.py
agentic red: red (exit 1 with the paths as 7f35e047f holds them, exit 0 at HEAD 04079d0f1; 0 of 5 paths did not stand at 7f35e047f, and 0 files of HEAD's were taken out; 50.1s)

bin/agentic red --from 7f35e047f --tests 'bin/test tests/skills/test_gate_records.py -q -p no:xdist' skills/verify/scripts/gate_records.py lib/gaps.py lib/fields.py lib/items.py lib/lines.py
agentic red: red (exit 1 with the paths as 7f35e047f holds them, exit 0 at HEAD 04079d0f1; 0 of 5 paths did not stand at 7f35e047f, and 0 files of HEAD's were taken out; 13.2s)

bin/agentic red --from 7f35e047f --tests 'bin/test tests/skills/test_open_row.py -q -p no:xdist' skills/implement/scripts/open_row.py lib/gaps.py lib/fields.py lib/items.py lib/lines.py
agentic red: red (exit 1 with the paths as 7f35e047f holds them, exit 0 at HEAD 04079d0f1; 0 of 5 paths did not stand at 7f35e047f, and 0 files of HEAD's were taken out; 19.8s)

bin/agentic red --from 7f35e047f --tests 'bin/test tests/skills/test_close_row.py -q -p no:xdist' skills/implement/scripts/close_row.py lib/gaps.py lib/fields.py lib/items.py lib/lines.py
agentic red: red (exit 1 with the paths as 7f35e047f holds them, exit 0 at HEAD 04079d0f1; 0 of 5 paths did not stand at 7f35e047f, and 0 files of HEAD's were taken out; 27.7s)
```
