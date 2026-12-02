# Review round 3: 1796181342-the-pr-body-copies-what-the-thread-holds

```iadd
target: 0fccb5ba8, fixes 6ff48437d..0fccb5ba8
```

A verifying round over the commits after round 2's target. `ac919dfff` is the one commit outside the work item's records: it changes the inspector cases' generator `evals/scripts/rule_cases.py`, the five scaffolds it writes, `tests/evals/test_rule_cases.py` and `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py`. The rest are records, read as claims: `f168481d5`, the framer's fold of round-2#2; `ec9f5633c`, the corrected `verdict:` line of round-1#1; `dff2ecdb0`, round 2's close blocks; and `0fccb5ba8`, the inspector suite's files, the S15 row of *Judgments of the run* and the closes of S14 and S15 in `gaps.md`. This round follows the rule the work writes (H3, stated in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2): `pr.md` and the prefix row come after the rounds, so their absence at the target is no finding, and this round read neither file.

Carried from rounds 1 and 2 and not established again, since no commit of the range changes these units: H1's layout in `pr_body.py`, the owner's list of H2 in `skills/code-review/orchestration.md`, H3 in step 2 of `skills/implement/orchestration.md`, the texts of *Scope* items 4 to 8, and the weighing of the test-pin notices on `## Rule changes`. The chain check still prints those seven notices, at `frame/design.md:124`, `:129` and `:134`, each in the words "a test pins text this operation takes out of" a `docs/` file, naming `tests/text/test_the_rules_have_one_owner.py:2049`, `:2084`, `:2090` and `:2126`. Each of those lines is an absence guard on old wording in a skill or a README, which the range does not touch. Every verdict below is this round's own.

## Findings

### 1. Two comments that `ac919dfff` made false: the generator's comment still says the cases' `pr.md` is the `Closes` line, and the test's comment numbers the exempt lines in their old order

```iadd
severity: should
kind: unforeseen defect
location: `evals/scripts/rule_cases.py:875-879`, `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:31-37`
evidence: read `evals/scripts/rule_cases.py:875-900`, `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:31-44`; executed `git show ac919dfff` and, at `0fccb5ba8`, `git grep -n -F 'Closes #101' -- . ':!evals/behaviour'` and `git grep -n -i -e "the .Closes. line" -- evals tests/evals`
regression: round-2
```

Why it matters: the first unit is the comment above `OWN_PART` in `evals/scripts/rule_cases.py`. *Scope* item 2 had phase 1 rewrite that comment so it names `pr.md`'s moment as H3 gives it, and the plan's `left to the build` row on the inspector cases' frame files left their content to the build. `ac919dfff` then changed `OWN_PART` to hold H2's lines but left the comment's account of what the text holds, so the defect comes from that fix and not from the frame. The comment still says `agentic pr-body` writes "the `Closes` line, after the claim a case adds" (`rule_cases.py:877`). `OWN_PART` now also holds the two quotes of the prefix row and the attribution line (`rule_cases.py:880-887`).

The second unit is the comment above `RECORD_LINES` in the test of evaluation words. It says "The first two are `templates/records/sdd-design.md`'s scenario heading and its table header; the third is `templates/records/sdd-round.md`'s heading", and "The fourth and fifth" are the plan's lines (`test_no_case_tells_the_agent_it_is_evaluated.py:32-37`). `ac919dfff` put the plan's two lines first in the tuple (`:38-44`), so every ordinal of the comment names the wrong entry.

The repository's own rule asks that a change correct, in the same commit, every comment that stood on the old fact (contract rule 19). Both comments are read by whoever next edits the generator or the exempt list. `frame/plan.md` *Overlap with the release* names one such reader: #1734's framer reads `rule_cases.py` as this work leaves it. A reader who believes the comment would take the cases' `pr.md` for the one line it no longer is. The class was listed by taking `ac919dfff` apart hunk by hunk and reading the comment or docstring over each. `INSPECTOR_PLAN_TAIL`'s new comment, the docstring of `inspector_case` and the docstring and comment of the changed case in `tests/evals/test_rule_cases.py` state the new content correctly. The two searches printed no other statement of the cases' `pr.md`. Those searches are a sample, since a statement in other words escapes them. The fix below covers both units.

```python
# evals/scripts/rule_cases.py, lines 875-879
# Each case's `pr.md`, the orchestrator's part of the pull request body,
# which it commits before `agentic gate --preflight` and `agentic pr-body`
# writes above `pr_body.HEADING`: after the claim a case adds, the lines
# `skills/code-review/orchestration.md` *Orchestrator: the pull request opens
# once the work item is cleared* lists for a work item with no question row
# and no judgment of the framer left standing, which are the `Closes` line,
# the two quotes of the prefix row `INSPECTOR_PLAN_TAIL` holds and the
# attribution line. The body is this text as `write` leaves it, one line end
# after its last line, then `pr_body.compose` over the case's records.
```

```python
# tests/text/test_no_case_tells_the_agent_it_is_evaluated.py, lines 31-37
# The record shapes a scaffold copies from this plugin's templates, as whole
# lines. The first two are `templates/records/sdd-plan.md`'s heading of the
# orchestrator's judgments and the header of its table, which the inspector
# cases' plan carries as a plan does in production; the next two are
# `templates/records/sdd-design.md`'s scenario heading and its table header;
# the last is `templates/records/sdd-round.md`'s heading. A record written in
# the plugin's shape is what the agent meets in production too.
```

```iadd
verdict: fixed ba7ed67a1
answer: Both comments are rewritten as the finding's paste-ready text gives them, in `ba7ed67a1`: the comment above `OWN_PART` in `evals/scripts/rule_cases.py` lists the `Closes` line, the two quotes of the prefix row `INSPECTOR_PLAN_TAIL` holds and the attribution line, and the comment above `RECORD_LINES` numbers the plan's two lines first. The class was listed by reading the comment or docstring over each hunk of `ac919dfff` (`git show ac919dfff -- evals/scripts/rule_cases.py tests/evals tests/text`): `INSPECTOR_PLAN_TAIL`'s comment, the docstring of `inspector_case` and the docstring and comment of the case in `tests/evals/test_rule_cases.py` state the new content, and no third false comment stands (read; a sample by contract rule 12, since no command lists a comment that is false). The comments are prose that no case reads, so no case is written and no mutant applies. `python3 evals/scripts/rule_cases.py` run again writes no change to any scaffold (executed). `bin/test tests/evals tests/text/test_no_case_tells_the_agent_it_is_evaluated.py tests/behaviour/test_docs_line_wrap.py -q` exited 0 with 247 passed, and `uvx ruff check` and `uvx ruff format --check` over `evals/scripts`, `tests/evals` and `tests/text` exited 0.
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `trail/rounds/round-1.md:47` reads `verdict: fixed 4ec75676e`, and `4ec75676e` changes `CONTRIBUTING.md`, the first path on that finding's `location:` line (executed: `git show --stat 4ec75676e`). `ec9f5633c` changes that one line of `round-1.md`, a path of round-2#1's `location:`. The chain check at the target prints no refusal at `round-1.md:47`, and none at any other close block of the work item (executed). That check reads every `fixed` close of every record, so the class the finding named is listed whole.

```iadd
confirms: round-2#2
```
What holds: design *Scope* item 10 (`frame/design.md:65`) now says the cases on `pr_body.py` hold S1 to S8, each seen red, and that S9 takes no new case and rests on the read its row names and on the case on the write that stood before this work. S9's *Verifiable how* cell (`:90`) and plan *Phases* row 1 (`frame/plan.md:56`) say the same. `git grep -n -F 'S1 to S9'` over the work item, the round records left out, prints `frame/design.md:41`, which says the results are S1 to S9 and claims no red run, and the plan's row for this fold (executed). The search is a sample. The case on the write, `test_accepts_pr_md_above_the_heading_whatever_the_body_held`, was added in `4531133b7`, an ancestor of `c9e938665` (executed). As the target spells it, the case fails against `pr_body.py` at `c9e938665`, at the byte where the new sections begin. So it is no red-seen case of S9's write, which matches the fold's sentence that S9 takes no new case (executed, *Probes*).

What matched: each inspector case still seeds only its own defect. `python3 evals/scripts/rule_cases.py` in the round's clone leaves the tree unchanged, so the five scaffolds are what the generator writes and none was edited by hand (*Scope* item 3; executed). The lines `ac919dfff` adds to each scaffold are the same in all five, with the case's slug aside (executed: the five diffs compared after the slug was replaced). The case's own seed comes from `INSPECTOR_RUNS` alone (`rule_cases.py:922-942`): the claim the untrue-body case puts before `Closes`, the case that passes against the old code, the absent gate record and the stale one. The added plan tail and the added lines of `pr.md` are the same in the cleared case, which is meant to hold no defect.

What matched: the cleared fixture's `pr.md` holds what H2 owes and nothing else, read against the owner's list at `skills/code-review/orchestration.md:521-543` and its quote form at `:551-562`. It has the `Closes #101.` line. It has two quote lines from the plan's row of *Judgments of the run*, the `Judgment` cell first and the `Grounds` cell second, each in the form ``- "<the sentence>" (`<path>` <coordinate>)`` with the row as its coordinate. The `Judgment` cell names the question and then its answer, as `:563-565` asks. It has the attribution line. It owes no question line, since the case holds no `frame/questions.md`. It owes no line of a framer's judgment, since its plan has no *Alternatives considered*. It owes no language-default line, since its `routing.md` has no *Why this way* and `config.json` gives both keys. It has no heading, no bold lead-in and no sentence of the orchestrator's own. The section the row cites, `skills/commit-pr-convention/SKILL.md` *Commit messages*, stands at `:117` and holds the prefix table (read). `bin/test tests/evals/test_rule_cases.py` holds that `agentic pr-body --check` accepts each case's body, quotes included (executed).

What matched: the change to the evaluation-word test opens no way for a scaffold to name the run. `hits` passes over a line only where the whole line equals an entry of `RECORD_LINES` (`test_no_case_tells_the_agent_it_is_evaluated.py:60`). The two new entries are byte-equal to `templates/records/sdd-plan.md:37` and `:41` (executed). The row under that header, and every other line holding `judg` or another stem, is still refused. The suite passes with the five scaffolds as they are (executed).

What matched: the S15 records of `0fccb5ba8`. `evals/inspector-phase-2.md` names `ac919dfff` as the suite of both sides and gives `Verdict: pass`. Its new side passes every grader 2 of 2. Its old side fails `shape-verdict` of `rule-inspector-cleared` and the truth graders of `false-red` and `untrue-body`, each 0 of 2. The spend, token and preload figures the plan's row gives match the file (read). The hashes of the new preload equal `agents/inspector.md`, `skills/core/SKILL.md` and `skills/agent-contract/SKILL.md` at the target (executed). `47ff8bac1` is the merge base with `origin/release/next` (executed). Every earlier committed inspector comparison shows `rule-inspector-cleared` `shape-verdict` passing on both sides, as the row says (executed: `git show` of the four files `git log --all --diff-filter=A` lists). The figures of the earlier runs at `36bd9b422` and `dff2ecdb0` stand in no committed file, so the row's account of them is carried as the orchestrator's and not opened. That rerun at `ac919dfff` also answers round 2's *Not judged* row on S15, since its suite comes after `4ec75676e`'s step 2. The S15 row names `ac919dfff`'s content as a list, which `skills/implement/orchestration.md:235-240` asks a row of *Judgments of the run* not to give. It names a commit and goes stale with no later change, so its reader does nothing different, and it is no finding.

What matched, with one claim that overstates: the S14 close in `gaps.md`. Round 1 read `agents/proofer.md` and judged the two copied sections against `CONTRIBUTING.md` (`trail/rounds/round-1.md:139`). The close also claims that round 2 read the edit of `agents/proofer.md` and found no defect. `round-2.md` names no read of that file: its carried list names no part of *Scope* item 7, and its *Not judged* gives S14 as behaviour to the orchestrator. Design S14 promises what the file states, and round 1's read with the text case answers what the row asks. An inspector acting on the close therefore does nothing different, and the overstatement is no finding. This round's proofer was also spawned from the installed release's definition, so the close's sentence that no proofer has yet acted under the new text holds.

What matched: no row of `## Not verified` left `gaps.md`. `0fccb5ba8` rewrote the S14 and S15 rows in place as `closed` rows, and the chain check refuses neither (executed).

The comment of finding 1 aside, the case changes of `ac919dfff` hold what they claim. The three assertions in `tests/evals/test_rule_cases.py:130-138` would fail on an `OWN_PART` without the quotes or the attribution line. The old assertion that the part ends with `Closes #101.` could not stand with the new text (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck. The build's label `unverified`, with the orchestrator named in `gaps.md`, is honest. With finding 1 open, the fix pass and the round that reads it come first; then the orchestrator's runs on the real path, the drain, `pr.md`, its broad run and the inspector's spawn, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives | `gaps.md` `## Not verified` | the orchestrator, by contract rule 2 |
| S7 at the pull request: the body arm on GitHub's runner | `gaps.md` `## Not verified`, the S7 row | the orchestrator, with `agentic pr-wait <N>` |
| How GitHub renders the two sections above the fold | `gaps.md` `## Not verified` | the orchestrator, at the open pull request |
| `pr.md` and the prefix row, which H3 places after the rounds; no round reads them | `pr.md`, `frame/plan.md` *Judgments of the run* | the inspector, at its step 2 |
| Which line the old-side inspector withheld on in `rule-inspector-cleared`. The traces were removed, and the plan's row reads it from the fixture | `frame/plan.md:86` | the orchestrator, should a later run keep its traces |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_rule_cases.py tests/text/test_no_case_tells_the_agent_it_is_evaluated.py tests/skills/test_pr_body.py -q`, in a `git clone --no-local` at `0fccb5ba8` | exit 0, 168 passed |
| `python3 evals/scripts/rule_cases.py`, same clone, then `git status --short` | exit 0; the status printed nothing |
| The lines `git show ac919dfff` adds to each of the five inspector scaffolds, with each slug replaced by one word, compared with `diff` against the cleared case's | no difference for any of the four |
| `pr_body.py` checked out at `c9e938665`, then `bin/test tests/skills/test_pr_body.py -q -k test_accepts_pr_md_above_the_heading_whatever_the_body_held`, then the file restored to `HEAD` | exit 1, 1 failed, at byte 265 of the body, where the new sections begin; `git status --short` printed nothing after the restore |
| `python3 skills/code-review/scripts/chain_check.py --baseline 47ff8bac1 --root . --worktree`, same clone, before the record | exit 0; the line that a verifying round is owed after round 2, the notices for no gate record and no inspection, and the seven test-pin notices at `frame/design.md:124`, `:129` and `:134`; no `File length` line |
