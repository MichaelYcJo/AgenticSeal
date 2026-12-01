# Review round 1: 1796092202-a-fix-pass-covers-the-class

```iadd
target: 0338f818 against release/next
```

The base is `release/next` at `2c37fcda`, the merge base, which the branch took in at `ed0baebd` with #1705 and #1703. This round reviewed the branch's own commits against that base (`git diff 2c37fcda...0338f818`). That covers the reader and the check (`lib/fields.py`, `skills/code-review/scripts/chain_check.py`, `templates/records/sdd-round.md`), the four texts (`skills/implement/fix-pass.md`, `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`, `skills/verify/orchestration.md`) and the four test modules. It also read the work item's records whole at `0338f818`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md` and both phase records. No `pr.<lang>.md` stands, since `Commit and pull request language` is English. There is no earlier round, so this round carries no coordinate and no verdict from one. Each fact below was established in this round.

## Findings

### 1. The design's rule changes leave the round record's sentence that a round names an earlier finding by one of three relations, which a `recurs:` line then contradicts

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796092202-a-fix-pass-covers-the-class/frame/design.md:93-113`, `docs/forms/the-round-record.md:67-71`
evidence: executed `git grep -n -F 'one of three relations'` at `0338f818`, which printed `docs/forms/the-round-record.md:68` alone; read `docs/forms/the-round-record.md:64-80`, `agentory/threads/1796092202-a-fix-pass-covers-the-class/frame/design.md:93-113`
```

Why it matters: the settle writes `docs/forms/the-round-record.md` *The round record* from the operations of `## Rule changes`, and one sentence of that section is left standing that the new line contradicts. The paragraph opening **Each round answers to the next by reference** says, at `docs/forms/the-round-record.md:67-71`: "A round names an earlier finding by one of three relations, each its own line: `confirms:` ...; `reopens:` ...; `regression:` ...". The design's first `add` (`frame/design.md:108`) gives the same section a fourth line: "Its value is `round-<N>#<n>`, an earlier finding of the work item in the same function or method". So once the section is settled, a `recurs:` line is a line by which a round names an earlier finding, and it is none of the three. The design's two `change` operations rewrite the `severity:` sentence and the round 1 sentence. Neither touches this one, and the adds stand beside it without amending it.

The plugin's other statement of the three lines, `skills/code-review/SKILL.md:205-207` ("Every finding the round before closed `fixed <commit>` or `rejected` is named this round by one of three lines"), is scoped to closed findings and still holds, since a `recurs:` line names no close. That is why the fix below rewrites the policy sentence by the same scope: what the three lines do is answer a close. The search above is a sample under contract rules 12 and 19, because a statement of the fact in other words escapes it. The one command printed one line. No test pins the sentence, so no case changes with it.

```markdown
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: A round names an earlier finding by one of three relations, each its own line: `confirms:` where its close holds; `reopens:` on a new finding where the close does not hold and no fix pass's commit made the defect; `regression:` on a new finding where a fix pass's own commit introduced it.
  to: A round answers an earlier finding's close by one of three relations, each its own line: `confirms:` where its close holds; `reopens:` on a new finding where the close does not hold and no fix pass's commit made the defect; `regression:` on a new finding where a fix pass's own commit introduced it.
```

The operation goes into `frame/design.md` `## Rule changes`, after the second `change`.

```iadd
verdict: fixed 3e1ecb35
location: `agentory/threads/1796092202-a-fix-pass-covers-the-class/frame/design.md`
answer: the framer's fold at `3e1ecb35` added the round's paste-ready operation to `frame/design.md` `## Rule changes` as its third `change`, after the second, with the round's `from` and `to` word for word, and added the third `from` to G12, which says it stands in the paragraph opening **Each round answers to the next by reference** at `9a44c104`; `git grep -n 'three relations' 9a44c104 -- docs/forms/the-round-record.md` printed `docs/forms/the-round-record.md:68`, and the same command at HEAD prints the same line. No file outside the frame changes for this finding, since the settle writes `docs/forms/the-round-record.md` from the operation and the build edits no file under `docs/` (G12's grounds, `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes*), and no test pins the sentence, as the finding states. The fix replaced no mechanism, is of no race, holds no unit a mutation run reaches, and the block holds no `recurs:` line, so the close owes no list of H6.
```

### 2. The rule on a surviving mutant gives a fix pass no route where it can neither turn the mutant red nor show it equivalent, and its ban on a `gaps.md` row meets the same file's rule that unfinished work goes there

```iadd
severity: should
kind: frame gap
location: `skills/implement/fix-pass.md:133-143`, `skills/implement/fix-pass.md:213-214`, `agentory/threads/1796092202-a-fix-pass-covers-the-class/frame/design.md:44`
evidence: read `skills/implement/fix-pass.md:133-143`, `skills/implement/fix-pass.md:213-214`, `skills/implement/fix-pass.md:79-84`, `skills/agent-contract/SKILL.md:136`, `agentory/threads/1796092202-a-fix-pass-covers-the-class/frame/design.md:44`; executed `git grep -n -F 'surviving mutant' -- skills agents docs` at `0338f818`, which printed `skills/code-review/SKILL.md:258` and `skills/implement/fix-pass.md:139`
```

Why it matters: a fix pass will meet a mutant it can neither kill nor prove equivalent, and the text gives it no outcome. Each act it might take is either forbidden or left unstated. The paragraph at `skills/implement/fix-pass.md:133-143` states two ways to close a surviving mutant. It then says "The fix pass does not name a surviving mutant as a follow-up, in a row of `gaps.md` or in its hand-back" and "It writes no `fixed` close for a finding while a mutant of that finding's fix survives with neither." It says nothing of what happens when neither way works: whether the finding stays open, what the hand-back says, and whether a row is written.

The same file, at `skills/implement/fix-pass.md:213-214`, says "What the pass did not finish goes to `gaps.md` `## Not done` too". A mutant left alive is unfinished work, so that sentence sends it to the very row the mutant paragraph forbids. The tree's contract rule 12 (`skills/agent-contract/SKILL.md:136`) has every hand-back name "what you did not finish as not done". The ban on naming the mutant "in its hand-back" can be read as forbidding that disclosure, which gives the sentence two readings.

The file already gives the outcome for a finding the pass cannot close, in the section at `skills/implement/fix-pass.md:79-84`: the pass writes no close block, the finding stays open, and the hand-back names it with why. *Scope* item 5 of the design (`frame/design.md:44`) states the prohibition and no outcome either, so the gap is the frame's, and the fold writes the sentence into the design before the fix pass writes it into the skill. Of the places the search printed, `skills/code-review/SKILL.md:258` has the verifying round treat "a surviving mutant handed on" as a finding. It stays correct under the fix below, which keeps "handed on" meaning a deferral and not a disclosure.

```markdown
In `skills/implement/fix-pass.md`, the third paragraph of *A fix covers the
class, not the coordinate*, the two sentences from "The fix pass does not
name" to "survives with neither." become:

The fix pass does not hand a surviving mutant on as a follow-up for a later
pass or item, and writes no `fixed` close for a finding while a mutant of
that finding's fix survives with neither. Where the pass can do neither, it
writes no close block for that finding, which stays open for the
orchestrator to weigh, and its hand-back and its row of `gaps.md`
`## Not done` name the mutant, the cases the pass tried, and why none turns
it red. That is work not done, and no follow-up.

In `frame/design.md` *Scope* item 5, the sentence "The fix pass does not
name a surviving mutant as a follow-up, in a row of `gaps.md` or in its
hand-back, and writes no `fixed` close for the finding while a mutant of that
finding's fix survives with neither." becomes the same two sentences, with
the third added after them.
```

```iadd
verdict: fixed b72bcec5
location: `skills/implement/fix-pass.md:133-150`, `agentory/threads/1796092202-a-fix-pass-covers-the-class/changelog.md:3`, `tests/text/test_review_axes.py:428-436`
answer: built *Scope* item 5 as the framer's fold at `3e1ecb35` rewrote it (D17): in `b72bcec5` the third paragraph of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* replaces the sentence that forbade naming the mutant "in a row of `gaps.md` or in its hand-back" with the folded rule, so the pass does not hand a surviving mutant on as a follow-up for a later pass or a later work item, writes no `fixed` close while a mutant of the finding's fix survives with neither, and where it can do neither writes no close block for that finding, which stays open, while its hand-back and a row of `gaps.md` `## Not done` name the mutant, the cases it tried and why none turns it red, which is work not done that contract rule 12 has a hand-back name, and the orchestrator then sends the finding to another fix pass or gives it a home as `docs/running/the-run.md` *The run* gives one to a finding still open; the paragraph's lead, H3's, stands, and the sentence at `skills/implement/fix-pass.md` on what the pass did not finish going to `gaps.md` `## Not done` now agrees with it. The same commit corrects the *Fixed* sentence of `changelog.md` that ended "and is never handed on" to the folded rule, and the row of `### Process changes` keeps the lead's words. In `tests/text/test_review_axes.py`, `test_the_fix_pass_owes_the_class_in_one_section_of_four_rules` now pins four facts of the paragraph, `SURVIVED` as before and three new ones; the case failed at `3e1ecb35` on "writes no close block for that finding" before the paragraph changed, and `agentic mutate` over each new pin's words printed red three times, each failing line naming its pin. The fix touched texts and one case, replaced no mechanism, is of no race, and holds no unit that adds behaviour, so no mutation run of a behaviour unit left a mutant, and the block holds no `recurs:` line. The narrow set of `skills/implement/fix-pass.md` at `b72bcec5`, `bin/test tests/github/test_publish_release_note.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_range_read.py tests/skills/test_settle.py -q`, printed 704 passed; `bin/test tests/text tests/behaviour -q` printed 955 passed, 11 skipped and 1 warning at `skills/code-review/SKILL.md:385`, which stood before this work; `uvx ruff check` and `uvx ruff format --check` on the test file printed all checks passed and already formatted. The read of the range: `bin/agentic range agentory/threads/1796092202-a-fix-pass-covers-the-class --from 9a44c104 --out <scratchpad>/1796092202-a-fix-pass-covers-the-class/fix-1/range.txt` printed `9a44c104..b72bcec5`, 518 lines, a bound of 40 lines and 0 hunks cut, and the file was read whole: the hunks of `3e1ecb35` and `b72bcec5` and the work item's `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md` whole at HEAD, which contradicted none of them. The sample `git grep -n -e 'as a follow-up' -e 'survives with neither' -e 'surviving mutant' -e 'never handed on' -- . ':!agentory/threads/*/trail'` printed `skills/code-review/SKILL.md:258`, "a surviving mutant handed on", which holds since handing on stays a deferral, the `### Process changes` row of `changelog.md`, which quotes the lead, and lines of the frame that state the folded rule; it is a sample under contract rule 12, since the fact in other words escapes it.
```

## Confirmations

What matched: `lib/fields.py:191-196` gives the finding block a `recurs:` key of the shape `round-<N>#<n>`, at most one, outside the pair `one_of=((REGRESSION, REOPENS),)`, under the name `RECURS` (`lib/fields.py:83`), as H1 and H2 state. Phase 1 claimed that `Finding` gains `recurs` and `recurs_line` at its end. `chain_check.py:207` does, and `finding_of` fills both at `chain_check.py:858` and `chain_check.py:872-873`. The `git grep -n -e 'Finding(' -e '_replace(' -e '\._make'` this round ran printed one constructor, so no positional caller breaks (executed). In `chain_check.py#channel`, the first reading walks `sorted(answers + recurs)` and the second builds `named` from `answers` alone. So a `recurs:` line is refused in a first record, where it names no earlier record, and where it names a finding the record lacks, and it answers no close, as H1 and D7 state (read). The first record's refusal names `recurs:` among the lines a first record holds none of.

What matched: `templates/records/sdd-round.md:17` shows `recurs: round-1#1` as the finding block's last line, after `regression:`, as H1 places it (read).

What matched: `skills/implement/fix-pass.md:93` holds the heading H3 names, between *A fix that needs a unit the frame does not name waits for the fold* and *The narrow set, then the read of the range*, and its four paragraphs open with H3's four leads in H3's order (read). Each paragraph holds what *Scope* items 3 to 6 say it holds, and each ends with the list H6 gives for that paragraph. The changed sentence of *The close blocks, last* cites the section and restates no list.

What matched: `skills/code-review/SKILL.md:227-263` holds H4's two rules under `## Earlier rounds`, and `skills/code-review/SKILL.md:391-399` holds the third rule between the rule on a paste-ready fix's statements and **A finding is not closed too early.** (read). The bullet of *The record* at `skills/code-review/SKILL.md:307-311` names the `recurs:` line. The second rule lists the findings *Scope* item 7 names, and keeps the reference lines to the paragraphs above it.

What matched: `skills/code-review/orchestration.md:206` names a finding that carries a `recurs:` line among the signals, and the paragraph at `skills/code-review/orchestration.md:271-280` says the line marks that signal for one unit, cites the fix pass's section and the round's rule, and routes nothing on the line, as *Scope* item 8 and D13 state (read). The merged bullet of #1703 that routes a finding by its `location:` stands apart from it, as phase 2 claimed.

What matched: `skills/verify/orchestration.md:242` is H5's row, after *Findings by kind*, and names no command (read).

What matched: `changelog.md` holds the `### Process changes` table that `docs/layout/the-record-layout.md:52` owes for a diff that changes `skills/implement/fix-pass.md` and a `skills/*/orchestration.md` file. Its fragment states the break S6 names beside #1703's, with the two commands that move the pin (read). Each quote of `pr.md` stands verbatim at the source it names: `frame/plan.md` *Judgments of the run* and *Operational impact*, `frame/design.md` `## Removes` and `gaps.md` `## Not verified` (read).

What matched: the design's first `change` quotes as `from` the `to` that the design of #1703 (`agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/design.md:120`) writes on the same sentence, as G12 states. That design changes no other sentence this work's operations touch (executed: `grep -n -A3 'file: docs/forms/the-round-record.md' agentory/threads/*/frame/design.md`). The second `from` stands at `docs/forms/the-round-record.md:78-79`.

What matched: each new case was read against its group. The `recurs:` cases of `tests/lib/test_fields.py` stand beside the `kind:` and `reopens:` cases of the same reader and hold the H1 facts that those cases do not: the pairs it stands beside, a second line, the shape, and the template's place for it. S5 for the reader reuses `test_accepts_a_finding_block_with_no_kind_line_as_before` and writes no case. The three `recurs:` cases of `tests/skills/test_chain_check.py` hold the `recurs` list of `channel`, which no earlier case reaches. S1's case is the run on the real path through `chain_check.py#main`. No case covers only what its group already covers.

What matched: `python3 skills/code-review/scripts/chain_check.py --baseline 2c37fcda --root <the branch worktree> --worktree` printed no notice on `frame/design.md` before this record was written, as the orchestrator's spawn claimed (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether any case of `evals/behaviour/proofer/` holds a finding in a function or method that an earlier round of its work item named. Where none does, S11 holds with no `recurs:` line written, and the proofer's half of #1724's first *Done when* item stays unshown. The replay cases fetch their histories from the remote (`scaffold.sh`), and this round did not fetch them | `frame/design.md:80`, `gaps.md:9` | the orchestrator, when it reads the run of `frame/plan.md` *Phases* row 2 against S11 |
| `tests/skills/test_chain_check.py::Test_tracked_declarations::test_accepts_the_declarations_at_head_read_in_one_process` failed once of three runs in this round's clone at `0338f818`, with `['ls-tree']` where it asserts `['ls-tree', 'cat-file']`. It passed alone at `2c37fcda` and at `0338f818`, and passed in the next run of the four modules. The diff does not touch the function it covers (`tracked_declarations`, #1603) | `tests/skills/test_chain_check.py:4138` | the orchestrator, at the broad run |
| The broad gate, and the phase records' runs of `bin/test tests/text tests/behaviour -q`, which this round read and did not run (contract rule 2) | `gaps.md:7` | the orchestrator, once the rounds settle |
| `lib/fields.py`'s `recurs:` key and the check's reading of it on Linux and Windows | `gaps.md:8` | the orchestrator, by the `tests` workflow's legs on the pull request |

Once findings 1 and 2 are closed, what comes due is their fix pass and the verifying round after it. The orchestrator's runs on the real path and its broad run follow, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_fields.py tests/skills/test_chain_check.py tests/text/test_review_axes.py tests/text/test_a_segment_feeds_the_flow_log.py -q`, in a `git clone --no-local` of the worktree at `0338f818` | first run: 1 failed, 418 passed; the failure is the #1603 case in `## Not judged` |
| `bin/test tests/skills/test_chain_check.py -q -k test_accepts_the_declarations_at_head_read_in_one_process`, at `2c37fcda` in the clone, at `0338f818` in the clone, and at `0338f818` in the branch worktree | 1 passed, each time |
| the four modules of the first row again, at `0338f818` in the clone | 419 passed |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q`, at `0338f818` in the clone | 210 passed, 1 warning |
| `bin/agentic rules --check`, in the branch worktree | exit 0 |
| `python3 skills/code-review/scripts/chain_check.py --baseline 2c37fcda --root <the branch worktree> --worktree`, before this record | exit 0, no notice on the frame; it named no round record, gate record or inspection, which come later |
