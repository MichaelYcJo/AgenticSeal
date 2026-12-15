# Phase 1: 1797303096-a-closed-colon-row-counts-open-silently

## What this phase found

The frame held as written: its coordinates matched the tree, and no `chosen` row or handover needed a change. No gap of the frame was filled, no departure was made, and nothing in `routing.md` or in a frame line the build does not write contradicts HEAD.

Choices taken from the two `left to the build` rows of `frame/plan.md` *Alternatives considered*, judged against `frame/design.md` H1 and H2:

- **How the reader hands a named row to its callers.** `lib/gaps.py` gains two public functions, `near_closed(cell)` and `near_closed_line(cell)`. `open_record_rows` and `parse_section` keep their return shapes, so no existing caller or case changed. The commands ask the module per open row. The grounds are that every caller is in the tree (`frame/design.md` G7) and none breaks on either shape. `near_closed_line` holds the one wording, so both commands print the same sentence.
- **Where H2's line stands in the settle's dry run.** It stands directly beneath the row's `open in gaps.md:` line, before the lines naming the paths the row cites, so a person reads the row and its note together.

The reader is `NEAR_CLOSED`, the pattern `closed` then no word character, matched at the start of the first word, case ignored, and `near_closed` excludes the word `closed` itself. It reads the word through `visible` and `closing_word`, as the closing word is read, so a zero-width space before `closed` does not hide the word, and a character that is not whitespace before `closed` leaves the cell unnamed (S4).

The existing cases of `tests/lib/test_gaps.py` `Test_parse_section` that hold `closed.`, `closed:`, `Closed` and `CLOSED` rows as open were left as they are, and still pass.

The first layout check refused a class `Test_near_closed_in_a_section`, because `agentic layout --check` reads a test class as the name of a function of the module. Its two cases moved into `Test_parse_section` and `Test_check_text`, the functions they read, in the second commit of the phase.

A case shown red, each by the mutation claim below, one call per file with `--out` kept under the scratch directory. The first call broke `lib/gaps.py`: the word-boundary lookahead, the case flag, the exclusion of the exact word, the `visible` normalisation and the early return of `near_closed_line`.

```
bin/agentic mutate lib/gaps.py --replace '(?!\w)' '' --replace 'CLOSED + r"(?!\w)", re.IGNORECASE' 'CLOSED + r"(?!\w)"' --replace 'if word != CLOSED and NEAR_CLOSED.match(word):' 'if NEAR_CLOSED.match(word):' --replace 'word, _ = closing_word(visible(cell))' 'word, _ = closing_word(cell)' --replace 'if not word:\n        return ""' 'if False:\n        return ""' --tests "bin/test tests/lib/test_gaps.py tests/skills/test_unverified_check.py -x -q -p no:xdist" --out <scratch>/mutants-gaps
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (2.3s)
```

The seams the change touches are the two calls that wire the unit into a report. The second call broke `skills/verify/scripts/unverified_check.py#main`'s call of `GAPS.near_closed_line`, run under `tests/skills/test_unverified_check.py` `Test_main`'s case that names an open row whose first word looks like `closed`. The third broke the two `settle.py` writes of the line, in the dry run's `report` and in `--apply`'s listing of a kept directory, run under `tests/skills/test_settle.py`'s two cases that name a row whose first word looks like `closed`.

```
bin/agentic mutate skills/verify/scripts/unverified_check.py --replace 'named = GAPS.near_closed_line(item)' 'named = ""' --tests "bin/test tests/skills/test_unverified_check.py -x -q -p no:xdist -k names_an_open_row" --out <scratch>/mutants-uc
agentic mutate: 1 mutants, 1 red, 0 SURVIVED, 0 with no verdict
bin/agentic mutate skills/settle/scripts/settle.py --replace 'write(f"            {named}\n")' 'pass' --replace 'out.write(f"        {named}\n")' 'pass' --tests "bin/test tests/skills/test_settle.py -x -q -p no:xdist -k looks_like_closed" --out <scratch>/mutants-st
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.0s)
```

`<scratch>` is the crafter's scratch directory of the work item. The last line of each call is the one its output file ends on.

Suites, each run in this worktree at HEAD of the phase:

```
bin/test tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py -q
363 passed in 3.89s
```

The same three files ran again after the class move, and `tests/lib/test_gaps.py` alone gave `97 passed`. `bin/test tests/text tests/behaviour -q` ran first before `gaps.md`, the phase record and the class move stood, and printed `3 failed, 1413 passed, 24 skipped`, the three being the layout refusal fixed above and two files that read the work item's missing `gaps.md`. `bin/agentic rules --check` printed `all 217 check lines in 74 rule files hold`, and `uvx ruff check` and `uvx ruff format` over the six changed Python files found no change to make. After the records and the class move stood, the same `bin/test tests/text tests/behaviour -q` printed `1416 passed, 24 skipped`, and `bin/agentic layout --check` named no refused file.

The run on the real path of the *Verified by* cell: `bin/agentic unverified <dir>`, `<dir>` a scratch directory holding one `gaps.md` with the rows `closed: foo`, `closed G4: foo` and `closed foo`. It printed `1 open · 2 closed`, the `open  closed: foo  --  a maintainer` line, and beneath it the line giving the spelling `closed`, lower case, then a space and the item; it printed no line for the other two rows, and its exit code was 0.
