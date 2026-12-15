# Review round 1: 1797303096-a-closed-colon-row-counts-open-silently

```iadd
target: e0225f14 against ead72190
```

This is the work item's first round, so no earlier round carries a coordinate or a verdict into it. Stage 1 read issue #1987 and the diff `ead72190..e0225f14` with the code it calls, and broke the three seams the diff touches, before the frame and the other records were opened.

## Findings

### 1. The new `Test_parse_section` case covers nothing its class did not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/lib/test_gaps.py:322`
evidence: read `tests/lib/test_gaps.py:109`, `tests/lib/test_gaps.py:117`, `tests/lib/test_gaps.py:140`, `tests/lib/test_gaps.py:322`; executed `git diff ead72190..e0225f14 -- lib/gaps.py`, which changes no line of `parse_section`
```

Why it matters: `test_accepts_a_named_row_as_open_with_no_refusal` at `tests/lib/test_gaps.py:322` calls only `parse`, so only `lib/gaps.py#parse_section`. The diff does not change that function. The case asserts three things: a `closed: foo` row is open, the rows `closed G4: foo` and `closed foo` are closed with the rest of the cell kept, and nothing is refused. The parametrised case `test_accepts_open_rows_and_the_word_that_closes_one` at `tests/lib/test_gaps.py:140` already asserts each of these. It holds `closed:` as open with no error at line 117. It holds `closed` followed by a space and text as closed with the rest kept at lines 100 and 109, and `closed G4: foo` has that same shape. `frame/design.md` G8 says the same of the existing class. So the new case passes at the base and fails on no break that the existing case would miss, and `agents/proofer.md` *Each new test is read against its group* makes such a case a `should`. The phase record says "A case shown red, each by the mutation claim below". None of the listed mutants changes `parse_section`, so this case could not have been shown red by any of them.

```python
# tests/lib/test_gaps.py: delete the whole case, lines 322-331.
    def test_accepts_a_named_row_as_open_with_no_refusal(self):
        ...
```

Scope item 1's statement that a named row stays open with no refusal is held by `Test_parse_section::test_accepts_open_rows_and_the_word_that_closes_one` (the reader) and `Test_main::test_names_an_open_row_whose_first_word_looks_like_closed` in `tests/skills/test_unverified_check.py` (the counts and the line). Deleting the case leaves `Test_parse_section` its `test_accepts_` and `test_refuses_` cases, so `agentic layout --check` still passes.

```iadd
verdict: fixed 9c81d864
answer: Removed `tests/lib/test_gaps.py` `Test_parse_section::test_accepts_a_named_row_as_open_with_no_refusal`, as the finding pastes. `Test_parse_section::test_accepts_open_rows_and_the_word_that_closes_one` holds the open row and the two closed rows with their rest, and `Test_main::test_names_an_open_row_whose_first_word_looks_like_closed` holds the counts and the line. The phase record's sentences that this fix makes false of HEAD stay as written: its "A case shown red, each by the mutation claim below" covers the removed case, which no listed mutant reached, and its census `tests/lib/test_gaps.py alone gave 97 passed` and the class move into `Test_parse_section` and `Test_check_text` now read 95 passed and a move into `Test_check_text` alone. The narrow set after the pass, `bin/test tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py -q`, gave 362 passed. `git grep` for the removed case's name prints nothing.
```

### 2. S8, the edge of what the naming reads, is held by a case that no break of the naming can fail

```iadd
severity: should
kind: promise not shown
location: `tests/lib/test_gaps.py:590`, `tests/skills/test_unverified_check.py:466`, `skills/verify/scripts/unverified_check.py:275`
evidence: executed in a `git clone --no-local` of the worktree at `e0225f14`, `skills/verify/scripts/unverified_check.py:275` edited to `named = GAPS.near_closed_line(item) or GAPS.near_closed_line(who)`, then `bin/test tests/skills/test_unverified_check.py tests/lib/test_gaps.py -q`: 144 passed; read `tests/lib/test_gaps.py:590`
```

Why it matters: S8 of `frame/design.md` *User scenarios & acceptance* promises that the naming reads only the first word of a `## Not verified` Item cell. It names neither a `closed:` line under `## Not done` nor a second cell that begins with `closed:`. *Operational impact* repeats this as "no other section or cell (S8)". `frame/design.md` *Grounding* ties S8 to `CONTRIBUTING.md` *What a change to a gate must carry*, which asks for a case at each edge of the scope a gate reads. The code keeps the promise: `unverified_check.py:275` passes the Item cell to `near_closed_line`, and `settle.py` never receives a second cell from `open_record_rows`.

The case written for S8 cannot fail. `Test_check_text::test_refuses_to_read_the_second_cell_or_another_section` at `tests/lib/test_gaps.py:590` runs `check_text`, which the diff does not change. It then calls `near_closed` on each closed row's rest, which here is `a thing`. It never passes the second cell, `closed: by a run`, to `near_closed`, so the property its name claims is never exercised. Its `check_text` assertions repeat the section scope that `Test_check_text`'s cases already hold through `memo()`, whose text opens with a `## Not done` section. Its `near_closed("a thing") == ""` assertion repeats the "no closed in it" case of `Test_near_closed` at line 388. The one place where a second cell could reach the naming is `unverified_check.py#main`, which holds `who` beside `item`. The break above makes `main` name the second cell too, and every case of both files stays green. So the edge S8 states has no case that can fail.

The fix holds S8 at the caller that has the second cell in scope, and takes out the case that holds nothing:

```python
# tests/skills/test_unverified_check.py, in class Test_main, after
# test_names_an_open_row_whose_first_word_looks_like_closed:
    def test_refuses_to_name_another_cell_or_another_section(self, tmp_path, capsys):
        """S8 of #1987: a `closed:` line under `## Not done`, and a second
        cell that opens with `closed:`, on an open row and on a closed row,
        are not named; only the first word of the Item cell is read."""
        memo_at(
            tmp_path,
            "## Not done\n\nclosed: a line here\n\n"
            "## Not verified\n\n| Item | Who must answer |\n|---|---|\n"
            "| a gate nobody ran | closed: by nobody |\n"
            "| closed a thing | closed: by a run |\n",
        )
        assert run([str(tmp_path)]) == 0
        out = capsys.readouterr().out
        assert "1 open · 1 closed" in out, out
        assert "is not the word that closes a row" not in out, out
```

`memo_at` writes a `## Not done` section of its own before the text it is given, so the memo holds two such sections, and the reader reads neither. Show the case red with the break this finding's `evidence:` line names (contract rule 15). Then delete `Test_check_text::test_refuses_to_read_the_second_cell_or_another_section` at `tests/lib/test_gaps.py:590`. S8's *Verifiable how* cell names `tests/lib/test_gaps.py`, so the case's new home differs from that cell. The orchestrator answers that with a correction row; it is no part of the fix pass.

```iadd
verdict: fixed 9c81d864
answer: Added the paste-ready `Test_main::test_refuses_to_name_another_cell_or_another_section` to `tests/skills/test_unverified_check.py`, and removed `tests/lib/test_gaps.py` `Test_check_text::test_refuses_to_read_the_second_cell_or_another_section`. The new case was shown red with `bin/agentic mutate skills/verify/scripts/unverified_check.py --replace 'named = GAPS.near_closed_line(item)' 'named = GAPS.near_closed_line(item) or GAPS.near_closed_line(who)' --tests "bin/test tests/skills/test_unverified_check.py -x -q -p no:xdist -k another_cell_or_another_section" --out <scratch>/mutants-s8`, which printed `1 failed, 47 deselected`; the mutant's file shows it failing on `assert "is not the word that closes a row" not in out`, the guard the case names. The other statements of the case: `git grep -n "second_cell_or_another"` and for the removed name print nothing at HEAD, the correction row of `frame/plan.md` `1ea7bb66` already moves S8's Verifiable how, and the phase record names no S8 case. The set after the pass, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, exited 0, with `0 refused` from layout; the notices it printed (duplicate helpers under `tests/`, a `check:` line in `skills/agent-contract/SKILL.md:340` not read) stand on paths this branch did not change. The read of the range, `bin/agentic range agentory/threads/1797303096-a-closed-colon-row-counts-open-silently --from e0225f14 --out <scratch>/range.txt`, ran at `9c81d864` and was read to its last line, 247, which holds `changelog.md` whole; it found no statement HEAD contradicts, and the fragment's text stays true because the fix changed no behaviour.
```

## Confirmations

What matched: the change does what #1987 asks. A row written `closed: <text>` stays open and gets a line beneath it giving the spelling that closes a row, and the counts and the exit code do not change. Executed with the probe of `## Probes`, which ran `agentic unverified` over twelve first words: it printed `11 open · 1 closed`, exited 0, and printed the line beneath `closed:`, `closed:foo`, `Closed`, `CLOSED`, `closed` followed by an em dash, and `closed-loop`. Read at `lib/gaps.py:197` to `lib/gaps.py:223` and `skills/verify/scripts/unverified_check.py:273` to `skills/verify/scripts/unverified_check.py:277`.

What matched: what worked before still works. `parse_section`, `check_text` and `open_record_rows` are not changed, so every count, refusal and exit code stays the same. `settle.py#apply` still keeps a directory with any open row and adds only an output line (read, `skills/settle/scripts/settle.py:2172` to `skills/settle/scripts/settle.py:2189`). The other loader of `lib/gaps.py`, `skills/code-review/scripts/pr_body.py:358`, reads `HEADING` alone (read).

What matched: the seams the diff touches have cases that fail when the seam breaks. Executed: three wiring calls were broken one at a time, and the named case failed for each. These were the `main` call of `near_closed_line` in `unverified_check.py`, given `who` in place of `item`; the `report` call in `settle.py`, emptied; and the `apply` call in `settle.py`, emptied. The S8 edge of the same `main` call is finding 2.

The history of every `gaps.md` under `agentory/threads/` holds two first-word spellings of a closed row: `closed`, written 172 times, and `closed:`, written once. The build names the second, so the spellings the repository has met are covered. The spelling class is unbounded, so this count is a sample. The `Out` item of *Scope* leaves a first word with a character before `closed`, such as `` `closed` `` or `**closed**`, open and unnamed, and the probe shows that.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at the phase's last commit: the repository-wide `uvx ruff check .`, `uvx ruff format --check .` and the whole suite. `gaps.md` labels the suite `unverified` and names the orchestrator, and that label is honest: no party has run it. | `gaps.md` `## Not verified` | the orchestrator, at `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The Linux and Windows legs of CI over the three changed test files | `gaps.md` `## Not verified` | the orchestrator, through `agentic pr-wait` at the pull request |

## Probes

`<clone>` is a `git clone --no-local` of the worktree at `e0225f14` under this round's scratch directory, and `<scratch>` is that scratch directory. Each break was an edit through the `Edit` tool and was restored after its run. `git -C <clone> status --porcelain` printed nothing at the end.

| Command | Result |
|---|---|
| `bin/test tests/skills/test_unverified_check.py tests/lib/test_gaps.py -q -p no:xdist` in `<clone>`, with `unverified_check.py:275` passing `who` in place of `item` to `near_closed_line` (and `settle.py`'s `report` call emptied, a break the two files do not reach) | 1 failed, 143 passed: `Test_main::test_names_an_open_row_whose_first_word_looks_like_closed` |
| `bin/test tests/skills/test_settle.py -q` in `<clone>`, with the `report` call of `near_closed_line` in `settle.py` replaced by `""` | 1 failed, 218 passed: `Test_report::test_a_row_whose_first_word_looks_like_closed_is_named_beneath_its_line` |
| `bin/test tests/skills/test_settle.py -q` in `<clone>`, with the `apply` call of `near_closed_line` in `settle.py` replaced by `""` | 1 failed, 218 passed: `Test_apply::test_apply_names_a_row_whose_first_word_looks_like_closed_and_keeps_it` |
| `bin/test tests/skills/test_unverified_check.py tests/lib/test_gaps.py -q` in `<clone>`, with `unverified_check.py:275` naming the second cell as well: `near_closed_line(item) or near_closed_line(who)` | 144 passed, no case failed (finding 2) |
| `<clone>/.venv/bin/python -m pytest -q -s <scratch>/test_tmp_near_closed.py`, which ran `near_closed` over twelve Item cells and then ran `unverified_check.py` over one `gaps.md` holding them | `closed:`, `closed:foo`, `Closed`, `CLOSED`, `closed` with an em dash, and `closed-loop` were named. `` `closed` ``, `~~closed~~`, `*closed*`, `closedness`, `(closed)`, and `closed` followed by a no-break space were not named; the last of these is read as closed. The command printed `11 open · 1 closed` and exited 0. |
| `git log --all -p --format= -- 'agentory/threads/*/gaps.md'`, filtered to the added rows whose first word holds `closed` in any case | `closed` 172, `closed:` 1 |
