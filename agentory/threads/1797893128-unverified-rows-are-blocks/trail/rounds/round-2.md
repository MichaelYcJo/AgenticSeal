# Review round 2: 1797893128-unverified-rows-are-blocks

```aicd
target: 794fcf956, fixes ec50f1f89..794fcf956
```

This verifying round reviewed the range `ec50f1f89..794fcf956` in a `git clone --no-local` of the worktree at `794fcf956`. In the commands below, `<clone>` is that clone and `<scratch>` is the round's scratch directory. The range holds no merge. Outside the work item's records it changes test docstrings, comments, case names and assertion messages in eight test files, and one row of `docs/running/what-a-script-gates.md`. `git diff --stat ec50f1f89..794fcf956 -- lib skills hooks templates agents evals bin .github` prints nothing, so no unit of code changed, and the round's verdicts from round 1 on the code's axes stand at this target on the same code. In the records, the range adds round 1's record with its two close blocks and one row of `frame/plan.md` *Judgments of the run*. That row answers round 1's not-judged question: a released directory with no `gaps.md` still leaves, as at `d5a1c291f`. This agrees with `lib/gaps.py#open_record_rows`, which returns no row where no memo stands.

The `LEAKS` patterns of `tests/text/test_the_person_is_told_where_each_issue_stands.py:95` still name `who must answer` and no key of the block form. Round 1 named this, and the crafter's hand-back notes it again. It stays a gap of a case that holds no fact the frame states, and no finding.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the sentences round 1 listed, and the further ones the fix pass found in the same files and in `tests/text/test_a_moved_rule_leaves_its_definition.py:684-743`, now name the block's `answerer:`, `closure:` or `item:` line, and no assertion changed (`git diff ec50f1f89..794fcf956 -- tests` read whole). The round re-ran finding 1's two `evidence: executed` commands, which print 97 and 34 lines, and read each line. Each is one of four kinds: a variable, parameter or constant named `cell` or `CELL`; a `Status`, phase, plan, question or `Judgment` table's cell; a sentence about what a historical record held, such as Owlery's rows at `tests/skills/test_gate_records.py:160-169` and `:403-415` or `tests/lib/test_closed_row.py:71`; or a helper or a pinned phrase about the old form, such as `tests/skills/test_gate_records.py:67-69` and `:133` and `tests/text/test_settle_reads_before_it_removes.py:220-222`. The close's own search, `git grep -n -i -E '\bsecond cell\b|\bItem cell\b|the row.s cell\b' -- . ':!agentory' ':!CHANGELOG.md'`, printed nothing and exited 1. A wider search over `tests evals lib skills agents docs hooks templates` found no other present-tense statement of a memo cell. The lines that mention both a cell and a memo are the plan's `Verified by` and `Status` cells, the kept rewrite paragraph of `skills/implement/SKILL.md:741-743`, and `evals/scripts/rule_cases.py:585`, which reads a table of the frame and not a memo. These searches are a sample under contract rules 12 and 19, as the close says.

```aicd
confirms: round-1#2
```
What holds: the `agentic open-row` row at `docs/running/what-a-script-gates.md:124` now keeps `--nothing` over a memo that holds a row block in the exit-1 list and gives `--nothing` without `--why` exit 2, as argparse does. The round re-ran the finding's `evidence: executed` command, `python3 skills/implement/scripts/open_row.py <scratch>/probe-item --nothing`, which exited 2. No other text outside `agentory/` and `tests/` gives that refusal an exit code, by `git grep -n -e '--nothing' -- . ':!agentory' ':!tests'`.

What matched: the fix diff touches no seam between units. It changes wording in tests and one documentation row, and no break is owed. Whether the renamed cases still collect and pass was probed once (`## Probes`). `uvx ruff check` and `uvx ruff format --check` over the eight changed test files exited 0.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck, which no agent runs. The memo's row 1, `answerer: the broad run`, labels it honestly, and row 2 gives the Windows and Linux legs to `.github/workflows/test.yml`. | `agentory/threads/1797893128-unverified-rows-are-blocks/gaps.md` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i -w -E 'cells?' -- <the eleven test files of round-1#1's first command>` and `git grep -n -i -w -E 'cells?' -- tests/skills/test_settle.py tests/skills/test_pr_body.py tests/skills/test_agentic.py` in `<clone>` | 97 and 34 lines, each of the four kinds the first confirmation names |
| `python3 skills/implement/scripts/open_row.py <scratch>/probe-item --nothing; echo "exit $?"` in `<clone>` | `exit 2` |
| `xargs uvx ruff check < <scratch>/files.txt` and `xargs uvx ruff format --check < <scratch>/files.txt`, the list being `git diff --name-only ec50f1f89..794fcf956 -- tests` | `All checks passed!`, `8 files already formatted`, each exit 0 |
| `.venv/bin/python -m pytest <the eight changed test files> -q -n 4 -p no:cacheprovider -k "carries or step_7 or fix_pass or closure_names or value"` in `<clone>`, the renamed cases and the helper whose messages changed | 74 passed |
