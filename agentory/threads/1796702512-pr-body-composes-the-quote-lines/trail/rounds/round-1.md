# Review round 1: 1796702512-pr-body-composes-the-quote-lines

```iadd
target: 505a04fa1 against dfa70ea2c
```

This is the first round of the work item, so no fact was carried from an earlier record of it. Every coordinate below was opened at `505a04fa1` in the branch worktree. The spawn prompt named the base as `origin/release/next` at `60534c859`. `git rev-parse origin/release/next` printed `dfa70ea2c`, the commit of #1885, and `git log ea424f164..origin/release/next` printed nothing, so the branch's merge at `ea424f164` already holds the base's tip. `git show --cc ea424f164` and `git show --remerge-diff ea424f164` print no hunk, so the merge's resolution changed nothing. The code this round reviews is `git diff ea424f164 505a04fa1`, and the records were read against the merged tree, as `skills/code-review/merge-round.md` asks. The repository declares no `agentory/parity.json`, so no comparison with an original is owed, and `agentory/config.json` holds no `File length` key.

**Compliance.** H1 to H5 hold word for word in the code. `lib/body_quotes.py#_prefix` finds the one row whose `Judgment` cell, stripped, opens with `PREFIX_OPEN`, and refuses an absent plan, a missing or second section, a refused table, no row and a second row (`lib/body_quotes.py:130-163`). `lib/body_quotes.py#_asked` quotes a row whose trimmed `Who can answer` cell is exactly `a person`, skips `a measurement` and `the work`, and names any other cell and a header that lacks either cell (`lib/body_quotes.py:195-226`). The quote line and both coordinates are the ones H2 spells (`lib/body_quotes.py:63`, `lib/body_quotes.py:115-116`, `lib/body_quotes.py:215`). `pr_body.py#_unfolded` lays the section after the mark and before the changelog's section, outside `SECTIONS`, so `_folded` never folds it (`skills/code-review/scripts/pr_body.py:1436-1439`). `--records` reads the two language keys and the part below the heading, writes nothing, and exits 2 beside `--body` or `--check` (`skills/code-review/scripts/pr_body.py:1872-1896`, `skills/code-review/scripts/pr_body.py:1929-1951`). H5 stands in `chain_check.py#CLOSING_RECORDS`, `#CLOSING_PATTERN` and `#named_in`, and `follows_inspection` passes both to `follows` (`skills/code-review/scripts/chain_check.py:396-397`, `skills/code-review/scripts/chain_check.py:1136-1223`).

**H5 against the merged `chain_check.py`.** #1885's `FAILED` answer returns before the loop over a commit's paths, at each of `follows`'s git calls, so a failed git still reads as not cleared whatever the closing records name (`skills/code-review/scripts/chain_check.py:1168-1196`). A merge after the verdict is read by `lib/merge_resolution.py`, and its paths go through the same `named_in` test as a commit's, so S17 holds for the inspection arm (`skills/code-review/scripts/chain_check.py:1189-1204`). #1884's `merge_owing` serves the records arm alone and owes a round only for a path outside the work item's directory, so a merge that resolved `pr.md` owes no round (`skills/code-review/scripts/chain_check.py:1226-1252` holds no list of closing records). `pr_body.py#cleared_at_head`, `run_path.py` and the hook each ask `follows_inspection` and no second list (`git grep -n -E "CLOSING_RECORDS|CLOSING_PATTERN|follows_inspection" -- '*.py'`, outside the tests, printed those readers and nothing more).

**The order of the run.** Step 2 of `skills/implement/orchestration.md` and `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* give S20's order. `agents/inspector.md` names no body file, no `agentic pr-body` and no reading of `pr.md` or `pr.<lang>.md`, and step 2 says no `withheld` reason is located in the body (`agents/inspector.md:37-38`, `agents/inspector.md:72-80`). Two sentences that state the old order remain, and two texts that list the body's sections leave the quotes out: findings 1 and 2.

**The core's rows 2 and 4.** Row 2 now excepts every closing record committed after the verdict and says no party reads it. Row 4 excepts the body's first part alone from what the last party cleared, while its *Held by* cell lets `trail/gate.md` follow the verdict too. The two rows give a `trail/gate.md` committed after the verdict two answers: finding 3.

**The second rung.** H6's texts stand in `skills/implement/SKILL.md`, `skills/implement/orchestration.md` and `templates/records/sdd-gaps.md`, and `pr_body.py#_built` reads an absent plan as a plan with no `## Phases` section (`skills/code-review/scripts/pr_body.py:1126-1136`). `agentic settle` reads a plan that holds its judgments alone (`skills/settle/scripts/settle.py:1167-1215`), and the frame arm of `chain_check.py` asks for a plan only under `Planning | framer` (`skills/code-review/scripts/chain_check.py:1315-1325`). `agentic path` draws a step `not read` for such a plan: finding 4.

**The check's notice.** The run of `chain_check.py --worktree` named one test pin, at `frame/design.md:169`, for the operation on `docs/checks/the-pull-request-check.md`. The pin it names, `tests/text/test_the_rules_have_one_owner.py:808`, is an entry of a list of phrases that case asserts are absent from `skills/code-review/gate-to-pull-request.md`. The settle's removal of the phrase from the docs file breaks no assertion there, so the pin holds no wording of the rule the operation rewrites, and no finding is taken from it.

**Tests against their groups.** The cases of `tests/lib/test_body_quotes.py` pin `quotes`, and the cases of `tests/skills/test_pr_body.py` for S3, S8 and S10 pin the line the command prints, which the frame's cells name, so neither set repeats the other. One case of `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py` covers nothing its group does not: finding 5.

## Findings

### 1. Two orchestrator texts still say `pr.md` is written before the gate prints its lines and before the broad run

```iadd
severity: should
kind: promise not shown
location: `skills/code-review/gate-to-pull-request.md:205-213`, `skills/code-review/orchestration.md:665-671`, `tests/text/test_the_chain_section_has_one_shape.py:1-6`
evidence: executed `git grep -n -I -E 'pr\.md` (is|are) (written|committed)' 505a04fa1 -- . ':!agentory/threads'`; read `skills/implement/orchestration.md:73-91`, `skills/code-review/gate-to-pull-request.md:120-147`
```

Why it matters: *Scope* item 8 promises that `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* says when `pr.md` is written, and item 9 promises that `skills/code-review/gate-to-pull-request.md` gives the steps in S20's order. Under S20 the orchestrator runs the preflight and the broad run, then `--records`, then the inspector, and writes `pr.md` only once `inspection.md` reading `cleared` is committed (`skills/implement/orchestration.md:73-91`). Two sentences of the orchestrator's texts still put `pr.md` before those runs:

- `skills/code-review/gate-to-pull-request.md:212-213` says "the gate prints it after `pr.md` is written, so no record holds it and `pr.md` cannot quote it". The build changed "committed" to "written" in this sentence, and under the new order the gate prints its lines before `pr.md` is written.
- `skills/code-review/orchestration.md:666-668` says "The broad run's printed figures, a CI run taken after the build and the run's comparison table come after `pr.md` is committed, so none stands in `pr.md`". The broad run now comes before `pr.md`.

An orchestrator writing `pr.md` after the verdict holds the gate's printed lines and the broad run's figures in its context. Each sentence gives it a reason that is now false for keeping them out of `pr.md`, and a reader who checks the reason against step 2 finds the texts disagree on the order. The rule that keeps those lines out is that `pr.md` quotes only records, and the fix states that reason. The search is a sample over the spellings `pr.md is written` and `pr.md is committed`, as contract rule 19 calls it. It also printed the docstring of `tests/text/test_the_chain_section_has_one_shape.py`, which says the table "comes after `pr.md` is committed", and two lines of `tests/text/test_the_rules_have_one_owner.py` that hold the old order as a phrase the case asserts is gone, which stand as they are.

```markdown
<!-- skills/code-review/gate-to-pull-request.md, the paragraph opening **Pass the base as a plain branch name** -->
a fact a reader learns from nowhere else, and no record holds it, so
`pr.md`, which quotes records alone, cannot quote it.

<!-- skills/code-review/orchestration.md, after "the row that says why the title takes its prefix with the spelling above." -->
The broad run's printed figures, a CI run taken after the build and the
run's comparison table stand in no record that `pr.md` quotes, so none
stands in `pr.md`: the copy carries `trail/gate.md`'s `run:` line, and the
table goes to the flow log's comment alone (`skills/verify/orchestration.md`
*Measure the run, and feed the flow log*).
```

```python
# tests/text/test_the_chain_section_has_one_shape.py, the docstring's first sentence after "(#1044)."
"""... The run's comparison table opened the orchestrator's part until #1415,
which made that part the work item's `pr.md`; the table stands in no record
`pr.md` quotes, so it goes to the flow log's comment alone, and the skill names
the section that owns its rows as the table's one destination. ..."""
```

```iadd
verdict: fixed f4aff136e
answer: Both sentences now give the reason that `pr.md` quotes records alone, as the paste-ready fix words it, and the docstring of `tests/text/test_the_chain_section_has_one_shape.py` says the table stands in no record `pr.md` quotes and no longer says the inspector reads `pr.md`. The new case `test_no_orchestrator_text_puts_the_gate_or_the_broad_run_after_pr_md` in `tests/text/test_the_rules_have_one_owner.py` pins the two new sentences and the absence of the two old ones; it was seen red with the two texts restored from HEAD before the fix, failing on the line asserting the gate sentence. The evidence command, run again at 35a970be7 as `git grep -n -I -E 'pr\.md` (is|are) (written|committed)' HEAD -- . ':!agentory/threads'`, prints four lines, all in `tests/text/test_the_rules_have_one_owner.py`: lines 829 and 830 are the two old phrases of the new case's gone-list, line 2194 is a comment heading of a section about `pr.md` written after the rounds, and line 2377 is an entry of an existing gone-list; each asserts an absence and stands. The same fact in other words, searched by `git grep -n -I -E 'after `pr\.md`|before `pr\.md`|(prints|printed|comes?|come) after.{0,40}pr\.md|(gate|broad run).{0,60}(before|after).{0,30}pr\.md'`, printed no other text; that search is a sample over those spellings.
location: `tests/text/test_the_rules_have_one_owner.py`
```

### 2. Two texts that list the body's parts below the heading leave out the quotes' section

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/gate-to-pull-request.md:154-162`, `skills/code-review/scripts/pr_body.py:1387-1391`
evidence: read `agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame/design.md:108`, `skills/code-review/scripts/pr_body.py:1436-1439`; executed `git grep -n -I -i -E "then the changelog|changelog fragment(,| stands)? (first|whole)|changelog.{0,30}first|the changelog fragment, then|changelog's section" -- . ':!agentory/threads' ':!tests'`
```

Why it matters: H2 places the quotes' section below the heading, after the inspection mark and before the changelog's section, and names the orchestrator as a reader that renders its lines in `pr.<lang>.md`. `skills/code-review/gate-to-pull-request.md:154-162` tells the orchestrator what `agentic pr-body` writes: `pr.<lang>.md`, `pr.md`, the heading's line, "then the changelog fragment", then the frame sections. It names neither the mark nor the quotes. An orchestrator that reads the written body against that list finds two lines and a section the list does not hold, and it is the one text at this step that says what the file holds. The docstring of `pr_body.py#_unfolded` says TOP holds a blank line, the mark and "the changelog's section followed by a blank line". The code at `skills/code-review/scripts/pr_body.py:1439` puts the quotes' section into TOP before the changelog, so a later builder reading the docstring misreads what TOP holds. The other texts that list the order were rewritten: `skills/commit-pr-convention/SKILL.md:226-228`, `skills/writing-style/outside-the-review.md:35-37` and the docstring of `pr_body.py` at `skills/code-review/scripts/pr_body.py:188-190`. The operation of `## Rule changes` on `docs/forms/the-inspection.md` *The inspection* covers the policy root. The search is a sample over those spellings.

```markdown
<!-- skills/code-review/gate-to-pull-request.md, in the paragraph opening **The orchestrator writes the pull request body once** -->
behind it. It writes `pr.<lang>.md` where the
two language keys differ, then `pr.md`, then the line
`skills/code-review/scripts/pr_body.py#HEADING` holds, then the inspection
mark where the repository turns it on, then the quotes' section
`skills/code-review/orchestration.md` *Orchestrator: the pull request opens
once the work item is cleared* describes, then the changelog
fragment, then `## Removes` of `frame/design.md` and *Operational impact*
```

```python
# skills/code-review/scripts/pr_body.py, the docstring of `_unfolded`
    """`(top, sections, opener)` for the generated part below `HEADING`, that
    line left out, before any section is folded. TOP is `[(line, source)]`: a
    blank line, the line MARK and a blank line where it is given, the quotes'
    section (`_quoted`) followed by a blank line, and the changelog's section
    followed by a blank line, outside any fold so the reader meets them before
    the fold. ...
```

```iadd
verdict: fixed 6e12c5e37
answer: The paragraph of `skills/code-review/gate-to-pull-request.md` now lists the inspection mark where the repository turns it on and the quotes' section between the heading's line and the changelog fragment, and the docstring of `pr_body.py#_unfolded` names the quotes' section (`_quoted`) in TOP, as the paste-ready fix words them. The case `test_the_steps_list_what_the_body_holds_below_the_heading_in_its_order` pins the order of the four phrases; seen red with `gate-to-pull-request.md` restored from HEAD, failing at the lookup of the mark's phrase with a `ValueError`. The evidence command, run again at 35a970be7, prints `docs/forms/the-inspection.md:32` and `:126`, which list the body's sections without the quotes' section and stand because the policy root is the settle's to write by the operation of `## Rule changes` on `docs/forms/the-inspection.md` *The inspection*, as the round says and as `gaps.md` `## Not done` records; `skills/code-review/orchestration.md:626`, `pr_body.py:65`, `:134`, `:188`, `:218`, `:456` and `skills/commit-pr-convention/SKILL.md:228`, which state the order with the quotes' section or say only that the mark or the first part stands before the changelog and so hold; and the two lines this fix wrote. That search is a sample over those spellings, and the tests were left out of it.
location: `tests/text/test_the_rules_have_one_owner.py`
```

### 3. The core's rows 2 and 4 give a `trail/gate.md` committed after the verdict two answers

```iadd
severity: should
kind: unforeseen defect
location: `skills/core/SKILL.md:110`, `skills/core/SKILL.md:112`, `tests/text/test_a_moved_rule_leaves_its_definition.py:851-871`
evidence: read `skills/code-review/orchestration.md:549-566`, `agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame/design.md:43`, `agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame/plan.md:62-63`; executed `git grep -n -F "the body's first part excepted" 505a04fa1 -- . ':!agentory/threads'`
```

Why it matters: the orchestrator, the proofer and the inspector each read this table, and the second fold added A18 so that the rows give a commit after the verdict one answer. Row 2 now says "a closing record committed after the verdict is excepted, which the row *No pull request without a cleared inspection* names and no party reads". That covers all four closing records, `trail/gate.md` among them. Row 4's *What it protects* cell says "nothing reaches the base that the last independent party did not clear, the body's first part excepted". It names one exception, and `trail/gate.md` is not in it. Its *Held by* cell lets `trail/gate.md` follow the verdict all the same. G21 reads that case at `7171796c5`: the orchestrator's broad run after a merge of the base writes a `trail/gate.md` that follows the verdict, and `skills/code-review/orchestration.md:557-561` says such a commit owes no inspector. A party that reads row 4 for that commit finds it outside the one exception, so it holds that the inspector owes the record a clearing, and it spawns the inspection that row 2 and the orchestration text say is not owed. That is A18b's failure, for the other closing record. Before the change row 4 stated no exception, and the build's wording made the exception a list of one. The fix names the closing records as the exception and keeps *Scope* item 5's sentence on the first part. The case at `tests/text/test_a_moved_rule_leaves_its_definition.py:851-871` holds the cell's present words and moves with it.

```markdown
| No pull request without a cleared inspection | nothing reaches the base that the last independent party did not clear, the closing records committed after the verdict excepted: the broad run's record of a merge after it, and the body's first part, a report the orchestrator writes after the verdict and no party clears | the same check's inspection arm: ... |
```

```python
# tests/text/test_a_moved_rule_leaves_its_definition.py, test_the_core_row_of_the_inspection_lets_the_first_part_follow
    assert (
        "the closing records committed after the verdict excepted: the broad "
        "run's record of a merge after it, and the body's first part, a report "
        "the orchestrator writes after the verdict and no party clears"
    ) in row, row
```

```iadd
verdict: fixed d20885a51
answer: The *What it protects* cell of the row *No pull request without a cleared inspection* now reads, as the paste-ready fix words it, "the closing records committed after the verdict excepted: the broad run's record of a merge after it, and the body's first part, a report the orchestrator writes after the verdict and no party clears", so a `trail/gate.md` committed after the verdict has one answer in this row and in *No fix that no round reads*; no code changed. `test_the_core_row_of_the_inspection_lets_the_first_part_follow` holds the new words and was seen red on the old cell, failing on the second assertion. `git grep -n -F "the body's first part excepted" HEAD -- . ':!agentory/threads'` prints nothing at 35a970be7. The changelog fragment's core bullet and its core row of *Process changes* now state the exception of the closing records (bd16e1c50). The phase 2 record states the old cell at its commit and stands as it reads.
location: `agentory/threads/1796702512-pr-body-composes-the-quote-lines/changelog.md`
```

### 4. `agentic path` draws a `phases` step marked `not read` for every second-rung work item, whose plan H6 shapes with no `## Phases` section

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/run_path.py:492-496`, `skills/code-review/scripts/run_path.py:579-580`
evidence: read `agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame/design.md:112`, `skills/code-review/scripts/run_path.py:411-426`, `skills/code-review/scripts/run_path.py:479-506`; executed `sh test_tmp_second_rung_path.sh` in the round's scratch directory (see `## Probes`)
```

Why it matters: H6 shapes the plan of a second-rung work item as its title line and `## Judgments of the run` alone, and names `agentic path` among its readers. Before this work such an item held no plan, and `run_path.py#_plan` gave `({}, [])` for an absent file, drawing no `phases` step. With H6's plan, `_section_table` answers "holds no `## Phases` section", `_plan` notes it and sets `phases` to None, and `_phases` draws a `phases` step with `read=False`. The probe shows the drawing `2 phases not read` with the line `agentic path: frame/plan.md: holds no ## Phases section` on stderr, for a plan that is exactly H6's shape. G16 saw the stderr line and the frame took no decision on it. A person following the run, or the orchestrator, reads a step marked `not read` as a record that failed to parse, on every second-rung work item. The body's path section draws the same steps (`skills/code-review/scripts/pr_body.py#_path`), so a reviewed second-rung item's pull request shows it too. This is the name `CONTRIBUTING.md` *What a change to a gate must carry* warns of: a name given where nothing is wrong tells its reader to repair a line that needs none. The replaced reading handles three inputs: a plan with no `## Phases` section, a plan with two, and a table `lib/tables.py` refuses. The fix keeps the last two as notes and a `not read` step, and reads the first as a plan with no phases, as an absent plan reads. A first-rung plan that lacks the section then draws no phases step either, and its phase records still draw a `phase <N>` step each, since `_phases` lists `trail/phases/`.

```python
# skills/code-review/scripts/run_path.py, _plan
    phases, judgments = {}, []
    header = _phase_header(text)
    # A plan with no `## Phases` section, as a second-rung work item's holds
    # (`skills/implement/SKILL.md` *4. The closing memo holds only what the
    # diff cannot show*), has no phases to draw and nothing that was not read.
    rows, why = _section_table(text, PLAN_PHASES, header, absent=True)
```

```iadd
verdict: fixed 87b9433af
answer: `run_path.py#_plan` now reads the `## Phases` section with `absent=True`, so a plan with none draws no `phases` step and writes no note, while a plan with two such sections and a table the reader refuses keep the step marked not read and the note; the docstrings of `_plan`, `_phases` and `_section_table` say so (87b9433af, 35a970be7). The plan reader's paths: an absent file gives no phases and no note; an unreadable file gives None and a note; a section absent gives no phases and no note; a section twice gives None and a note; a refused table gives None and a note; a read table gives its rows. The first three cases are held by existing and new cases (`test_accepts_a_plan_with_no_phases_section_as_a_plan_with_no_phases` holds the absent section; the absent file by the cases that build no plan), the section twice by `test_refuses_a_plan_with_two_phases_sections_as_one_step_not_read`, the refused table by `test_accepts_a_plan_phase_table_its_reader_refuses_as_one_step_not_read`. Seen red: the first case at 505a04fa1's `run_path.py` before the fix, failing on the line asserting no `phases` step; the second with the guard `len(starts) != 1` in `_section_table` weakened to `not starts`, failing on the line asserting `phases not read`. On the real path, `python3 skills/code-review/scripts/run_path.py` in a clone under the scratch directory on a work item whose plan holds its title and a prefix row under `## Judgments of the run` alone drew routing, judgment, `gate 1 now` and `inspection 1`, no `phases` step, and wrote nothing on stderr (exit 0); the same item at 505a04fa1's script drew `3 phases not read` and wrote `frame/plan.md: holds no `## Phases` section`. The changelog's second-rung bullet states what `agentic path` draws (bd16e1c50).
location: `tests/skills/test_run_path.py`, `agentory/threads/1796702512-pr-body-composes-the-quote-lines/changelog.md`
```

### 5. `test_a_quotes_coordinate_exempts_nothing` covers nothing its group does not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:105-122`
evidence: read `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:47-104`; executed `git show ea424f164:tests/text/test_no_case_tells_the_agent_it_is_evaluated.py | grep -n COORDINATE`, which printed nothing
```

Why it matters: the case asserts that a refused word on a line of a `scaffold.sh` is named by `hits`. `test_a_rule_cases_word_is_named_and_a_recorded_case_is_not_read` already asserts that a refused word in a rule case's file is named by its file, line and word, and `hits` reads `prompt.md` and `scaffold.sh` by one code path. The case's docstring says it guards against the `COORDINATE` exemption. That exemption never stood at the base: phase 1 added it and phase 3 removed it, and the base's file holds no `COORDINATE`. So the case pins the absence of a branch no release shipped, which `docs/running/what-a-script-gates.md` *The checks* has go. The fix removes the case; `test_no_case_file_holds_a_refused_word` still names any such line in a real case file.

```python
# tests/text/test_no_case_tells_the_agent_it_is_evaluated.py: delete
# test_a_quotes_coordinate_exempts_nothing (lines 105-122) whole.
```

```iadd
verdict: fixed d5bc6a72a
answer: `test_a_quotes_coordinate_exempts_nothing` is removed from `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py`; `test_no_case_file_holds_a_refused_word` and `test_a_rule_cases_word_is_named_and_a_recorded_case_is_not_read` stay and pass. The sentences of `trail/phases/phase-3.md` lines 15, 34 and 35 name the removed case and state it as built at that phase's commit, so they stand as they read and are named here as sentences HEAD contradicts. Account of the read of the range: the commit the read ran at is 35a970be7; the command is `bin/agentic range agentory/threads/1796702512-pr-body-composes-the-quote-lines --from 505a04fa1 --out <scratch>/range.txt --fix-pass`, which printed `agentic range: 505a04fa16f6d24ee98a305d845eb0c421e901c4..bd16e1c50754bb13492b90179c84e58f7e550989`, `wrote: <scratch>/range.txt, 984 lines`, `bound: 40 lines, printed hunks cut at it: 3` and four `not printed whole` lines for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`. It ran at bd16e1c50, one commit before 35a970be7, which changed two docstrings and `gaps.md`, read as `git show 35a970be7`'s hunks. I read lines 414 to 984 of the file to its last line; lines 1 to 413 of it, the hunks of the frame files, the round record and the first lines of the changelog, I did not read as printed: I read the frame's hunks by `git diff -U0 505a04fa1 HEAD -- agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame` and the round record whole by `cat`, and the changelog whole at its end in the file. The corrections the read produced are the two docstrings and the reflowed sentence of `skills/code-review/orchestration.md` in 35a970be7, printed by `git show 35a970be7`. The samples are the `git grep` commands quoted in the closes of findings 1 to 3, each a sample over its spellings, and the part they did not reach is `docs/`, which the frame leaves to the settle. Statements the read leaves standing: `docs/forms/the-inspection.md:32` and `:126` as the close of finding 2 says; the phase records as findings 3 and 5 say; `gaps.md` `## Not verified` rows for S19 and S11 and S15, which this fix pass does not change. Narrow set run at 35a970be7: `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py -q` exit 0, `bin/test tests/text tests/behaviour -q` 1136 passed and 22 skipped, `uvx ruff check` and `uvx ruff format --check` on the seven changed Python files passed; the broad gate was not run, and `gaps.md` `## Not verified` names the orchestrator for it. No mutant survived because no mutation run was taken: the units the fix changes are a reader's `absent` argument and texts, and the case that holds the argument was seen red with its one guard removed.
```

## Confirmations

What matched: the narrow set of the changed code passed: `bin/test` over `tests/lib/test_body_quotes.py`, `tests/lib/test_questions.py`, `tests/skills/test_pr_body.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_run_path.py`, `tests/hooks/test_ask_under_automation.py`, `tests/evals/test_rule_cases.py` and `tests/behaviour/test_the_inspector_inspects.py` ran 834 cases with exit 0, and the three changed files under `tests/text/` ran 122 cases with exit 0 (executed).

What matched: S4 to S10 refuse and name as H1, H3 and the acceptance rows state, at the row's line, and an unclosed `<!--` is refused by `lib/body_quotes.py#_opens_comment` with code spans masked (`lib/body_quotes.py:166-192`, read).

What matched: `## Removes` holds against the diff. The inspector's body check and its spawn's body file are gone from `agents/inspector.md`, the hand quote lines of the two rows are gone from the list of `skills/code-review/orchestration.md:617-621`, the repair of a `withheld` reason in `pr.md` is gone from both orchestration texts, the case `rule-inspector-untrue-body` is gone, the `_built` line for an absent plan is gone, and the exemptions and the `evals/README.md` sentence are gone (read).

What matched: each operation of `## Rule changes` parses, and its `from` stands in its section, by the `chain_check.py --worktree` run, which refused no operation (executed). The build edits no file under `docs/` (`git diff --stat ea424f164 505a04fa1 -- docs` printed nothing, executed).

What matched: the build's `seen red` and mutation claims in `trail/phases/phase-1.md`, `trail/phases/phase-2.md` and `trail/phases/phase-3.md` were read as claims and not re-run. Each new case of `tests/lib/test_body_quotes.py` targets a module that does not exist at `ea424f164`, so it cannot pass there (read).

What matched: the run on the real path each phase's *Verified by* cell gives the build is labelled in its phase record (S1 and S12 at `trail/phases/phase-1.md:40`, S15 and S16 at `trail/phases/phase-2.md:29`, S13 and S23 at `trail/phases/phase-3.md:37`), and the runs the cells give the orchestrator, S11 and S15 on GitHub's runner and S19's eval run, are rows of `gaps.md` `## Not verified` naming the orchestrator (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over the tree at `505a04fa1`: the suite, the lint and the format check, which contract rule 2 leaves to the orchestrator; the crafter's label of it is `unverified`, which is honest | `agentory/threads/1796702512-pr-body-composes-the-quote-lines/gaps.md` `## Not verified` | the orchestrator |
| S19 on the real path: the eval run of `rule-inspector-cleared` with the tree's `agents/inspector.md` | `agentory/threads/1796702512-pr-body-composes-the-quote-lines/gaps.md` `## Not verified` | the orchestrator |
| S11 and S15 on GitHub's runner, `frame/questions.md` Q1 | `agentory/threads/1796702512-pr-body-composes-the-quote-lines/frame/questions.md` | the orchestrator, with `agentic pr-wait <N>` |
| The Linux and Windows legs of the new cases | `agentory/threads/1796702512-pr-body-composes-the-quote-lines/gaps.md` `## Not verified` | the pull request's checks on GitHub's runner |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_body_quotes.py tests/lib/test_questions.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/hooks/test_ask_under_automation.py tests/evals/test_rule_cases.py tests/behaviour/test_the_inspector_inspects.py -q` in the branch worktree | 834 passed, exit 0 |
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -q` in the branch worktree | 122 passed, exit 0 |
| `sh test_tmp_second_rung_path.sh`, which runs `python3 skills/code-review/scripts/run_path.py` at `505a04fa1` on a work item directory under the round's scratch directory holding `routing.md` and a `frame/plan.md` of its title and one prefix row under `## Judgments of the run` | exit 0; stderr `agentic path: frame/plan.md: holds no ## Phases section`; the drawing holds the step `2 phases not read`, listed as `not read` |
| `git show --cc --format= ea424f164` and `git show --remerge-diff --format= ea424f164` | no line printed: the base's merge resolved nothing |
