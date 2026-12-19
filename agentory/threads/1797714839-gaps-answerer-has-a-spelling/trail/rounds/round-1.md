# Review round 1: 1797714839-gaps-answerer-has-a-spelling

```aicd
target: 2f27c04cb against 5cfb10cd0
```

This is the first round, so no earlier round's coordinate or verdict was carried. The round read issue #2050 by `gh issue view 2050` and `routing.md`. It then read the diff `5cfb10cd0..2f27c04cb` and the code that diff calls (`lib/gaps.py#check_text`, `lib/questions.py#facts`, `lib/body_quotes.py#PERSON`, `skills/code-review/scripts/run_path.py#_plan`, `lib/gitcmd.py#under_root` and `#inside`, `skills/verify/scripts/broad_gate.py`) before it opened the work item's records. `agentory/parity.json` is not declared. In the commands below, `<clone>` is the round's own `git clone --no-local` of the branch at `2f27c04cb`, made in the round's scratch directory.

## Findings

### 1. The list of what stays English in every repository does not hold the five openings the records arm matches literally

```aicd
severity: should
kind: unforeseen defect
location: `templates/setup/config.md:162`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:955`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:1038`
evidence: executed `bin/test tests/behaviour/test_tmp_openings_listed.py -q -p no:xdist` in `<clone>` (5 failed, one for each member of `lib/answerer.py#OPENINGS`); `git grep -n -F -e 'before the preflight' -e 'the broad run' -e 'a person, Q' -e 'answerer.py' -- templates/setup/config.md tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`; read `templates/setup/config.md:129-172`, `skills/agent-contract/SKILL.md:130-137`, `lib/answerer.py:35-40`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:955-1042`
```

Why it matters: after this change, the records arm refuses an open row of `gaps.md` `## Not verified` unless its `Who must answer` cell opens with one of five English strings, matched exactly (`lib/answerer.py:35-40`, `:77-85`). These five strings are now vocabulary a checker reads literally. Contract rule 11 (`skills/agent-contract/SKILL.md:134-137`) tells every agent that the list of what stays English is in `templates/setup/config.md` *What no key governs*, and that this list is whole. For `gaps.md`, that list holds only the `## Not verified` heading, its `Item` and `Who must answer` columns, the no-change block, `## Not done` and the word `closed` (`templates/setup/config.md:144-148`, `:162-164`). It holds none of the openings. A builder in a repository whose `Record language` is Korean writes the memo's prose in Korean. The list tells it that only the heading and the column names stay English, so a cell such as "광역 실행: 오케스트레이터" is an expected result. The arm refuses that cell under `UNSPELT`, so the cost is an extra refusal at the preflight and one more edit of the records.

The case meant to catch this exists. `test_the_exclusion_list_holds_every_string_a_checker_matches` holds the list against each literal string a checker matches, and gets those strings from `_literal_strings` (`tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:955-998`). Before this change, that function already read `lib/gaps.py`'s `HEADING`, `HEADER` and `CLOSED`. It does not read `lib/answerer.py`, so the case stays green. The probe `tests/behaviour/test_tmp_openings_listed.py` in `<clone>` reads the same section with the same helpers and asserts each opening as a code span. It failed for all five. The `git grep` above prints no line of `templates/setup/config.md` holding any opening as a code span, and none of the test file. Its four hits are prose lines of `templates/setup/config.md` (`:257`, `:579`, `:586`, `:797`) that use the words "the broad run" in their plain meaning. The search is a sample under contract rules 12 and 19: a sentence that gives the list of English strings in other words escapes it. The probe reads the one section that rule 11 names as the list's home, and the frame's G9 search printed that file without naming it as a place to change.

The fix touches the list and the case that holds the list against the checkers. In `templates/setup/config.md`, in the bullet that opens **The markers and anchors.**:

```markdown
- **The markers and anchors.** The word `closed` that opens a closed
  `## Not verified` row, the openings of the `Who must answer` cell of an
  open row, `a person, Q<n>`, `a later act, phase <N>`, `the broad run`,
  `` the pull request checks, `<path>` `` and `before the preflight`, which
  `lib/answerer.py` reads, the line `## From the records` that opens the
  part of a pull request body `agentic pr-body` copies from the records, and
  the anchor table's header cells `Pact`, `Clause` and `Hash`.
```

In `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, `_literal_strings` loads the answerer and adds its openings. The assertion spells an opening that holds a backtick in double backticks, as the section spells it:

```python
    answerer = _checker("answerer", "lib", "answerer.py")
    ...
        *unverified.HEADER,
        *answerer.OPENINGS,
    ...

def test_the_exclusion_list_holds_every_string_a_checker_matches(literal):
    ...
    span = f"`` {literal} ``" if "`" in literal else f"`{literal}`"
    assert span in flattened(section(read(*TEMPLATE), GOVERNS_NOTHING)), (
```

`skills/agent-contract/SKILL.md` rule 11 needs no edit, because it names the list's home and gives examples, not the list itself.

```aicd
verdict: fixed b790a041b
answer: The finding holds: `templates/setup/config.md` *What no key governs* named none of the five openings `lib/answerer.py#OPENINGS` the records arm matches literally. The bullet opening **The markers and anchors.** now lists `a person, Q<n>`, `a later act, phase <N>`, `the broad run`, `` the pull request checks, `<path>` `` and `before the preflight` with `lib/answerer.py` as their reader, in the proofer's words. `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py#_literal_strings` loads the answerer and adds its openings, and `test_the_exclusion_list_holds_every_string_a_checker_matches` spells a literal that holds a backtick in double backticks. The fix edits the body of a bullet and a test helper the tree already holds, so it adds no unit the frame must name. Seen red: `bin/agentic red --from 920e707d0 --tests "bin/test tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q -p no:xdist -k test_the_exclusion_list_holds_every_string_a_checker_matches" templates/setup/config.md` printed `agentic red: red (exit 1 with the paths as 920e707d0 holds them, exit 0 at HEAD b790a041b; 0 of 1 paths did not stand at 920e707d0, and 0 files of HEAD's were taken out; 1.6s)`, failing one parameter per opening. The double-backtick branch was broken by `bin/agentic mutate tests/behaviour/test_the_pull_request_language_is_the_repositorys.py --replace 'span = f"`` {literal} ``" if "`" in literal else f"`{literal}`"' 'span = f"`{literal}`"' --tests "bin/test tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q -p no:xdist -k test_the_exclusion_list_holds_every_string_a_checker_matches" --out "<scratch>/mutants-language"`, whose last line was `1 failed, 30 passed, 54 deselected in 0.13s`, the parameter `the pull request checks, `<path>`` failing; no mutant survived. The narrow set: `bin/test tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q` printed `85 passed in 1.11s`; the `Fast checks` key's command exited 0. The finding's `git grep` run again after the fix prints `templates/setup/config.md:164`, `:165` and `:166`, the new list item, and `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:975`, the load of the answerer; its other prints, `templates/setup/config.md:260`, `:582`, `:589` and `:800`, use "the broad run" as plain words and stand. The changelog now says the openings stay English and where they are listed (`b86e4ab65`), and `gaps.md` holds the pass's broad-run and platform rows. `trail/phases/phase-2.md` says every other line its search printed "holds as it stands"; that search printed `templates/setup/config.md:147`, the list this finding found short, so the sentence was false of `ae838fea4` too, and it stays as written.
```

## Confirmations

What matched: whether the change does what the issue asks. Asked item 1 is met. `skills/implement/SKILL.md:650-684` gives one opening for each of the four kinds that `agents/inspector.md` step 4 lets stand open, and `before the preflight` for a row of none of them. `a person, Q<n>` and `a later act, phase <N>` each carry a coordinate that `skills/verify/scripts/gate_records.py#Coordinates` resolves. `templates/records/sdd-gaps.md:11` cites the section. Asked item 2 is met. `answerers` refuses an unspelt cell, an open row spelt `before the preflight` and a coordinate that does not resolve, and `main` wires it in for each judged work item (`skills/verify/scripts/gate_records.py:250-275`, `:507`). The arm reads no closed row, and whether a row is truly of its kind stays with the inspector (`agents/inspector.md:216-275`). Asked item 3 is met by `docs/running/the-broad-gate.md:212-233` and `frame/plan.md` *Operational impact*. The second *Done when* item, the count of 14 of the 26 grounds, stands in *Operational impact*, which `agentic pr-body` copies into the body. Read, with the run of the arm on this branch executed (`## Probes`).

What matched: whether what worked before still works. `agentic unverified`, `agentic pr-body` and `agentic settle` do not load `lib/answerer.py`. `git grep -n "Who must answer\|open_record_rows\|check_file("` over the Python files prints no caller of the new module outside the arm, and `skills/code-review/scripts/pr_body.py:1312-1318` copies the section whole. `tests/skills/test_broad_gate.py`, the caller's side of the arm, passes at the target. The arm reads this work item's own memo and refuses nothing. `test_every_cited_commit_outlives_the_squash`, which phase 2's record names as failing at `ae838fea4`, passes at the target once the clone holds the release refs. Executed (`## Probes`).

What matched: whether the tests protect the change. The seam the diff adds is the call of `answerers` from `main`, between the arm's entry point and the new read. The round broke that call, and `Test_main::test_refuses_an_unspelt_row_of_a_judged_item_and_no_merged_ones` failed. The other seams are the readers the arm calls: `lib/questions.py`, `lib/body_quotes.py`, the reader of `agentic path` and `lib/gitcmd.py`. Phase 1's mutation run breaks each refusal and each resolution of `Coordinates` against them (`trail/phases/phase-1.md:110-137`), and the round read that run as a claim that holds. `bin/agentic layout --pairs` names no case the diff adds. Executed (`## Probes`).

## Nits

| What differs | Location |
|---|---|
| The grounds of the row for #2049 say this work's "route holds one review, so it is the likelier to be cleared first". The last row of *Judgments of the run* raised the route to the default of three rounds. The merge order the row decides, #2050 first, still holds on its other grounds. | `agentory/threads/1797714839-gaps-answerer-has-a-spelling/frame/plan.md` *Overlap with the release* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the target. This round ran narrow modules alone, and the suite is `unverified` | the tree at `2f27c04cb` | the orchestrator, at the broad run (contract rule 2) |
| The arm's refusal of a workflow path that begins with `\` or names a drive, and the new cases, on Windows and Linux. This round ran on macOS alone | `skills/verify/scripts/gate_records.py#Coordinates.workflow` | the pull request checks of `.github/workflows/test.yml`, as `gaps.md` rows 8 and 10 give them |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_broad_gate.py -q` in `<clone>` at `2f27c04cb` | 77 passed |
| The line `found += answerers(r, root, item, rel)` removed from `skills/verify/scripts/gate_records.py#main` in `<clone>`, then `bin/test tests/skills/test_gate_records.py tests/skills/test_broad_gate.py -q`; the file restored by `git checkout` after the run | 1 failed, `tests/skills/test_gate_records.py::Test_main::test_refuses_an_unspelt_row_of_a_judged_item_and_no_merged_ones`; 153 passed |
| `python3 skills/verify/scripts/gate_records.py --base 5cfb10cd0 --root .` in `<clone>` | `agentory/threads/1797714839-gaps-answerer-has-a-spelling: read, and nothing refused`, exit 0 |
| `bin/test tests/text/test_a_cited_commit_outlives_the_squash.py -q -p no:xdist` in `<clone>`, after fetching `origin/release/next` and `origin/main` into it | 17 passed |
| `bin/test tests/behaviour/test_tmp_openings_listed.py -q -p no:xdist` in `<clone>`, a probe that asserts each member of `lib/answerer.py#OPENINGS` as a code span in `templates/setup/config.md` *What no key governs* | 5 failed, one for each opening |
| `bin/agentic layout --pairs` in `<clone>` | exit 0; 216 pair lines, none of which names a case the diff adds or changes (a `grep -c -E` over its output for the names of those cases printed 0) |
