# Review round 2: 1796386002-the-path-tells-questions-choices-and-work

```iadd
target: 65b290ec9, fixes aa65d7e00..788272589
```

This round verifies round 1's fix pass. Its target is `65b290ec9`, the branch's head. The fixes it reviews are `aa65d7e00..788272589`: the frame's fold at `3c9875e5c` and the fix pass's commits `d2be3d79b`, `c0957197f`, `0ed3cc14e`, `b0add0222`, `97b60f3c5`, `4d7cae99b`, `d15761987` and `788272589`. `65b290ec9` adds only round 1's record with its close blocks. The range holds no merge of the base, so `skills/code-review/merge-round.md` does not apply. The round worked in a `git clone --no-local` of the worktree, checked out at `65b290ec9` under the round's scratch directory. Every run and the one probe ran there. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`, `trail/phases/phase-2.md` and `trail/rounds/round-1.md`. It read the issue too, which holds no comment. No `agentory/parity.json` is declared. `agentory/config.json` sets no `File length` key, and the fix diff does not change that file.

Carried from round 1, as coordinates and not as verdicts: where #1805's work item is read (`pull/1838/head`), the units the drawing is built from (`run_path.py#_question_rows`, `#_placed`, `lib/record_history.py#_log` and `#follows`), and the constants of the body's section (`pr_body.py#PATH_HEADING`, `#PATH_FROM`, `#FOLD_END`, `#FOLDED`). Round 1's verdicts on S1, S2, S7, S13 and S14 were reached at `aa65d7e00` on code this fix diff does not touch. This round stays inside the fix diff and does not judge them again. The fix pass's leftover, that `run_path.py` and `pr_body.py` read a questions table's lines by different rules, has its home in issue #1844, outside this work item. The round did not write it up again.

The implementer's account was read as claims, each against the code.

- The fix pass claimed that `_question_rows` returns no row and no note where no unfenced line is a table row. `run_path.py:462-464` does that. The three mutants its close names were run again, and each was red (Probes, row 3).
- It claimed that after the fix, `bin/agentic path` prints no stderr line naming `frame/questions.md` for any of the 53 work items under `agentory/threads/` that hold one. The round ran the command over each of those 53 items. Their stderr held 51 lines, and none named `frame/questions.md` (Probes, row 5).
- It claimed that S16's new case was seen red with `--first-parent` added to `_log`. The round ran that mutant again, and the case failed at the assertion `the merge ref` (Probes, row 4).
- It claimed that two mutants of `whole_sections`, `range(at + 2, end + 2)` and `range(at + 1, end + 1)`, are equivalent. The round weighed this claim closely, because the orchestrator doubts it. The two mutants do survive (Probes, row 2). `whole_sections` opens a run only where its lines equal `OPENING`, and `OPENING`'s first line is `pr_body.py#PATH_HEADING`, `## Path of the work item`. It closes the run only at a line equal to `pr_body.py#FOLD_END`, `</details>`. So under either mutant the extra line read is always one of those two fixed texts, and `REFUSED` (`tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:32`) finds no stem in either. `hits`, the only caller (`git grep -n whole_sections` prints no other), therefore returns the same hits for every case file. The mutants are equivalent for `hits`. The set `whole_sections` returns does differ, and its docstring says the closing line is "among them". That set has no reader other than `hits`. Suppose a later edit gave `PATH_HEADING` a refused stem. The mutants would then name the heading in every inspector scaffold, and `test_no_case_file_holds_a_refused_word` would fail on the scaffolds, so the suite would kill them. The close holds on these two. The same mutation run left a third boundary unexamined, which is finding 1.
- `d2be3d79b`'s subject opens `wip:` and carries no co-author line. The branch is never rewritten, and the pull request merges as a squash whose title another step writes, so no reader of the base acts on that subject. That is no finding.

The new cases were read against their groups. `bin/agentic layout --pairs` names one pair the fix diff adds. In `tests/skills/test_run_path.py` *Test_flow*, `test_accepts_a_questions_table_whose_pipes_hold_no_space` (`:854-863`) pairs with `test_accepts_a_questions_header_of_another_release_by_its_three_cells` (`:839-852`) once strings are normalised. The new case covers what its group did not: it is the one case red under the `line.startswith("| ")` mutant (Probes, row 3). So it is no `should` finding under the group rule. `CONTRIBUTING.md` *The test layout* asks that a pair carry its reason in its class's docstring. *Test_flow* has no class docstring, so this pair carries no reason. A pair with no stated reason counts toward the threshold that decides whether a module's tests are written anew. *Test_compose* in `tests/skills/test_pr_body.py` has an older pair in the same shape. The release ships nothing wrong from this. The round names it here and opens no finding. The parameters the fix pass added to the S6 cases (`:865-903`) and S16's case (`:1352-1384`) cover inputs their groups did not hold.

## Findings

### 1. The rewritten S18 case no longer holds H8's rule that the line right after the section's `</details>` is read, and a mutant that exempts that line survives

```iadd
severity: should
kind: handover mismatch
location: `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:159-167`
evidence: executed `bin/agentic mutate tests/text/test_no_case_tells_the_agent_it_is_evaluated.py --replace 'range(at + 1, end + 2)' 'range(at + 1, end + 3)' --tests "bin/test tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -x -q -p no:xdist"` (Probes, row 2); executed `bin/agentic mutate tests/text/test_no_case_tells_the_agent_it_is_evaluated.py --replace 'range(at + 1, end + 2)' 'range(at + 1, end + 3)' --tests "bin/test tests/text/test_tmp_line_after_section.py -x -q -p no:xdist"` and `bin/test tests/text/test_tmp_line_after_section.py -q -p no:xdist` (Probes, row 6); executed `git grep -n -F -e 'after that block' -e 'The line after that one' -e 'the lines after it' -- tests/text evals/README.md agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame`; read `git show aa65d7e00:tests/text/test_no_case_tells_the_agent_it_is_evaluated.py` lines 121-144, `skills/code-review/scripts/pr_body.py:1158-1161`, `skills/code-review/scripts/pr_body.py:1199-1217`
regression: round-1#4
```

Why it matters: H8 (`frame/design.md:97`) exempts a whole section "through the line `</details>` that closes the `<details>` block the section itself holds", and then says "The line after that one is read." The unit is `test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are` (`:159-167`), which `d2be3d79b` rewrote for round-1#4. The frame says the fix narrows the exemption to the whole form (`frame/plan.md` A22 and phase 2's row). The fix did that, and in the same commit it rebuilt the case on `laid(PR._path(...))`. `pr_body.py#_laid` (`:1158-1161`) follows each block with a blank line, so the section the case lays out ends with `</details>` and then `""`. The case's refused word therefore stands two lines after `</details>`, not one. At `aa65d7e00` the case put `A judgment after the section.` on the line right after `PR.FOLD_END` (lines 134-135 of the file at that commit), and that pinned the boundary. The rewrite lost the pin. As a result, `whole_sections` under `range(at + 1, end + 3)` exempts the line right after the section's `</details>`, and every case of the file stays green (Probes, row 2). This mutant is not equivalent. A case file with a refused word on the line right after that `</details>` is named by the code and not by the mutant. The probe shows it: green against the file, red under the mutant, failing on `assert [] == [(12, 'judgment')]` (Probes, row 6). Today's scaffolds hold a blank line there because `_laid` writes one, so nothing goes unnamed in the tree today. But no case holds H8's last sentence now, which is the thing the case is named for. Round 1's close lists the mutants its run left alive. It does not list this one, because the run never tried it.

The search on the evidence line prints H8 and the case's own docstring (`:164`, "on a line after that block"), which says less than H8. The fix below covers both statements in the test file. H8 stays as it reads, since it already states the rule. The search is a sample under contract rules 12 and 19.

```python
# tests/text/test_no_case_tells_the_agent_it_is_evaluated.py
def test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are(tmp_path):
    """Guards #1842 S18, H8: the word `judgment` in the path section of a
    body an inspector case's scaffold carries, in its whole form as
    `pr_body.py` lays it out, from its heading through the `</details>`
    that closes its own block, is not named, and the same word on the line
    right after that `</details>` is. Seen red with `whole_sections`
    holding `range(at + 1, end + 3)`, which exempts that line."""
    section = laid(PR._path(['    n3["3 judgment<br>Which prefix"]']))
    # `_laid` ends the section with a blank line; H8 reads the line right
    # after the section's `</details>`, so the word stands there.
    whole = section[: section.index(PR.FOLD_END) + 1]
    lines = ["cat > body.md <<'BODY'", *whole, "A judgment after it.", "BODY"]
    assert scaffold_hits(tmp_path, lines) == [(len(whole) + 2, "judgment")]
```

```iadd
verdict: fixed ffe8cefa8
answer: `f9f1c8dcd` applies the paste: `test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are` cuts the laid section at its `</details>` with `section[: section.index(PR.FOLD_END) + 1]`, so the refused word stands on the line right after it, and the docstring says the case reads that line and was seen red against `range(at + 1, end + 3)`. `agentic mutate tests/text/test_no_case_tells_the_agent_it_is_evaluated.py --replace 'range(at + 1, end + 2)' 'range(at + 1, end + 3)'` over the case was red, failing on `assert [] == [(12, 'judgment')]`, the line after the section's `</details>`. The same cause, an edge of the exemption no case holds, has one other member, the line right before the heading, which H8 also leaves read ("from the line that is the section's heading"): the mutant `range(at, end + 2)` survived the whole file, so `ffe8cefa8` puts the word on the line before the heading too and names that mutant in the docstring; both mutants were then red over the case, `range(at + 1, end + 3)` failing on `assert [(2, 'judgment')] == [...]` and `range(at, end + 2)` on `assert [(13, 'judgment')] == [...]`. The class was listed from the two bounds of the `range` in `whole_sections`, the only lines that fix where a run starts and ends. The finding's search, run again at HEAD, `git grep -n -F -e 'after that block' -e 'The line after that one' -e 'the lines after it' -- tests/text evals/README.md <the work item>/frame`, prints `frame/design.md:97`, H8, which states the rule and stands; the case's docstring no longer says "after that block". `f71329492` carries this pass in the two rows of `gaps.md` `## Not verified` that name the fix passes.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the fold at `3c9875e5c` states the rule in H7 (`frame/design.md:96`) and S6 (`frame/design.md:72`). `run_path.py#_question_rows` (`:455-470`) returns no row and no note where no line among `TABLES.unfenced(CHAIN.BLOCKS.gfm_lines(text))` is one `TABLES.table_cells` reads as a row. `gfm_table` walks the same lines (`lib/tables.py:173-187`), so a fenced table is no table line to either. The module docstring (`:48-50`, `:104-107`), `_questions` and `_question_rows` say so. The class the close owes is the guard's inputs: no file, a table with no row, no table line, a table only in a fence, a table with no space beside its pipes, and a table line under no header H7 finds. Each is a parameter or a case of `tests/skills/test_run_path.py:854-903`. The three mutants the close names were each red when run again (Probes, row 3). `_placed`'s reader of the file at each commit goes through the same `_question_rows`, so the one guard covers both readings, as the close says. Executed.

```iadd
confirms: round-1#2
```
What holds: `tests/skills/test_run_path.py:1352-1384`, `test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges`, holds S16 for a section whose rows the history places. It covers a gate commit, an inspection commit, a merge of the base, and a detached `--no-ff` merge whose first parent is the base. Its first assertion makes sure a placed question stands in the section, so the case cannot pass on S7's form. Run again with `--first-parent` added to `lib/record_history.py#_log`, it failed at `the merge ref` (Probes, row 4). The S7 case of `tests/skills/test_pr_body.py:3001-3012` now says in its docstring that it holds S7's form, and it names the new case. Executed.

```iadd
confirms: round-1#3
```
What holds: H5 (`frame/design.md:94`) now says that a round whose `target:` commit is the dating commit anchors no row. `run_path.py#_placed`'s docstring (`:668-676`) says the same, and the module docstring at `:34-37` already did. The code at `lib/record_history.py#follows` did not change, and `tests/lib/test_record_history.py`'s case for `read` still passed in the narrow run (Probes, row 1). Read and executed.

```iadd
confirms: round-1#4
```
What holds: the frame gap is answered. The fold at `3c9875e5c` adds H8, S18, G15, *Scope* item 10, A22 and its three rejected rows, and phase 2's *Verified by* gains the test file. The build matches H8 apart from the case gap in finding 1. `whole_sections` (`tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:89-105`) opens only on the whole form's `OPENING`, which it reads from `pr_body.py#_laid(_path(...))` and does not copy. It ends at the first `</details>` after that opening. It exempts nothing for a folded section or an unclosed one. `test_a_bodys_path_section_not_whole_exempts_nothing` holds both. By reading, it is red against `hits` as `aa65d7e00` holds it, since that `hits` exempted from the heading to the next `</details>` or to the file's end. The sentence in `evals/README.md:71-73` names the whole form and says a folded section exempts nothing, as H8 does. The two mutants the close called equivalent are equivalent for `hits`, on the grounds given above the findings. The scaffolds under `evals/behaviour/inspector/` pass the test (Probes, row 1). Executed and read.

What matched: `gaps.md`, read. `## Not verified` rewords its broad-gate row and its Ubuntu and Windows row in place to cover round 1's fix pass. No row left. The suite stays labelled open, with the orchestrator as its answerer, so the label is honest.

What matched: `frame/plan.md` *Judgments of the run*, its third row, and *Operational impact*'s **Failure direction**, read against the fix diff. The judgment row names the three findings it folds, as the fold did. The failure direction of the narrowed exemption matches `whole_sections`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's page draws the section's Mermaid block as a readable flowchart; the round ran no renderer | `frame/questions.md` Q1; `gaps.md` `## Not verified`, first row | a person, on this work item's pull request, as Q1 states |
| The broad gate over the tree after the next fix pass, and the suites on Ubuntu and Windows | `gaps.md` `## Not verified`, second and third rows | the orchestrator: its broad run, then the pull request's runs of `.github/workflows/test.yml`, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, after finding 1 is closed and before the inspector's spawn |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_no_case_tells_the_agent_it_is_evaluated.py tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/lib/test_record_history.py tests/lib/test_mermaid_label.py tests/evals/test_rule_cases.py -q` | exit 0, 300 passed |
| `bin/agentic mutate tests/text/test_no_case_tells_the_agent_it_is_evaluated.py` with the four `--replace` pairs `range(at + 1, end + 2)` to `range(at + 2, end + 2)`, `range(at + 1, end + 1)`, `range(at + 1, end + 3)` and `range(at + 1, end + 4)`, `--tests "bin/test tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -x -q -p no:xdist"` | baseline passed; mutants 1, 2 and 3 `SURVIVED`, mutant 4 red |
| `bin/agentic mutate skills/code-review/scripts/run_path.py` with three `--replace` pairs on the guard of `_question_rows`: `TABLES.table_cells(line)` to `line.startswith("| ")`, `TABLES.unfenced(lines)` to `enumerate(lines)`, and the whole condition to `if False:`, `--tests "bin/test tests/skills/test_run_path.py -x -q -p no:xdist"` | baseline passed; 3 mutants, 3 red |
| `bin/agentic mutate lib/record_history.py --replace '"--format=%H %s",' '"--first-parent", "--format=%H %s",' --tests "bin/test tests/skills/test_run_path.py -x -q -p no:xdist -k test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges"` | red, failing at `assert PATH.section(item) == before, "the merge ref"` |
| `bin/agentic path <d>` for each `agentory/threads/<d>/` that holds `frame/questions.md`, stderr gathered into one file under the scratch directory, then `grep -F 'frame/questions.md'` over it | 53 items, 51 stderr lines, none naming `frame/questions.md` |
| `tests/text/test_tmp_line_after_section.py`, a probe that lays out the whole section through `laid(PR._path(...))`, drops `_laid`'s trailing blank line and puts `A judgment after it.` on the line right after `</details>`, asserting `scaffold_hits` names it: run once with `bin/test tests/text/test_tmp_line_after_section.py -q -p no:xdist`, and once under `bin/agentic mutate` with `range(at + 1, end + 3)` | 1 passed against the file; red under the mutant, `assert [] == [(12, 'judgment')]` |
| `bin/agentic layout --check`; `bin/agentic layout --pairs` | exit 0, 176 files read, 0 refused; exit 0, one pair in a file the fix diff changed, in `tests/skills/test_run_path.py` *Test_flow*, with the case `97b60f3c5` adds |
