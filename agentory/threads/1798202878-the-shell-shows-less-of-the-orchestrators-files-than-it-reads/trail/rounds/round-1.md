# Review round 1: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

```aicd
target: 8ed5349621a2e12b6fd7f187da8c0f0c295e0d74 against origin/release/next
```

The rules of the cut files all still stand, each once. The five findings are about reaching them: three name a piece or a part that the reader's step does not open, one names citations that stop short of a moved paragraph, and one names a policy sentence the tree does not keep.

## Findings

### 1. A session asked only to review a pull request is no longer sent to the file that says how a round is spawned

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/SKILL.md:20`, `tests/text/test_a_moved_rule_leaves_its_definition.py`
evidence: executed `git grep -n -e 'orchestration.md' -- skills/code-review/SKILL.md`, `git grep -n -F 'A session orchestrating a review' -- skills docs agents README.md`, `bin/agentic mutate skills/code-review/SKILL.md --replace "run opens \`skills/code-review/the-rounds.md\` before round 1." "run opens nothing before round 1." --tests "bin/test tests/text tests/behaviour -x -q -p no:randomly"`
```

Why it matters: a plain review request reaches `skills/code-review/SKILL.md` and not `skills/implement/orchestration.md`. The `SessionStart` hook sends it there (`lib/core.py:97`), and `README.md` *Your first work item*'s sentence "a request to review reaches `code-review`" says so. Before the change the file's opening said that a session orchestrating a review run opens `skills/code-review/orchestration.md` before round 1. The opening now names `skills/code-review/the-rounds.md` there and `skills/code-review/preflight.md` for a work item, and `skills/code-review/orchestration.md` nowhere. The first search prints one line for that file, a citation at `:508`, in *The record*, on where findings are sent.

`skills/code-review/orchestration.md` still holds what such a session needs at round 1: that the first round is a fresh proofer, that the prompt holds only what is specific to the round, that each round's prompt names the issue, and that the contract and the core bind the orchestrator too. Its only opening step is "before the first phase is spawned or built" (step 2 of `skills/implement/orchestration.md`), which a review with no build never reaches. This is the loss the issue names, a rule in a piece that no step opens, and it breaks the *Done when* item "Each piece is named at the step that opens it".

`frame/design.md` R2 told the build to do this: its row on "opens `skills/code-review/orchestration.md` before round 1" says to rewrite the sentence to `the-rounds.md`. H1's row for `skills/code-review/orchestration.md` gives the first phase as the only condition. Both follow the fix. No case holds the sentence: the mutant that takes the path out of it survived `tests/text` and `tests/behaviour`, so the fix owes a case beside the entries for the pieces.

The second search prints the one sentence that states the fact. It is a sample, since a statement in other words escapes it.

```markdown
table below names, each at its step. A session orchestrating a review
run opens `skills/code-review/orchestration.md` and then
`skills/code-review/the-rounds.md` before round 1, each in a call of its own. The
```

The case asserts that the opening of `skills/code-review/SKILL.md` holds both paths in the sentence that opens "A session orchestrating a review run opens", and is seen red with each path removed.

```aicd
verdict: fixed dbe41194f
answer: the sentence on a review session in the opening of the code-review skill names the round spawn file and then the rounds file, and a new case holds both, red with each path removed; both of the finding's searches print only that sentence's new lines and earlier citations of other sections, which stand
```

### 2. No step of the run opens the file that holds the measurement and the new rule on the token table

```aicd
severity: must
kind: unforeseen defect
location: `skills/implement/orchestration.md:147`, `skills/verify/orchestration.md:1`
evidence: executed `git grep -n -e 'verify/orchestration.md' -- skills/implement skills/code-review skills/verify/SKILL.md`, `git grep -n -e 'agentic cost' -- skills/implement skills/code-review`; read `skills/verify/orchestration.md:111`, `skills/implement/reports-and-lessons.md:119`
```

Why it matters: the issue's *Direction* names `skills/verify/orchestration.md` among the files cut, and says each piece "is named at its step". What is left of that file after the cut is a piece the orchestrator opens whole, and it holds *Measure the run, and feed the flow log*, with the rule on a posted token table that this work adds. The order inside a ticket never names it. The first search prints citations on *Three returns and stop*, reached only when a check fails, and citations that say where a figure is stated. The nearest is the row of `skills/implement/reports-and-lessons.md:119` on "a reading of what a run cost", which a session meets only when it already holds such a reading. The second search prints no line.

So an orchestrator that follows the order to the open pull request is told to remove its scratch directory and is never told to measure the run, and does not meet the rule that the table holds its own row. That leaves two *Done when* items open: "Each piece is named at the step that opens it" and, for a table written by hand, "A posted token table holds the orchestrator's row". The base has the same gap in the order, but the issue asks for the piece to be named.

`frame/design.md` H1 lists ten pieces with their step and leaves this one out, so its table and J29 follow the fix. The entry belongs with the other pieces in `tests/text/test_a_moved_rule_leaves_its_definition.py`.

The sentence below goes into step 2 of `skills/implement/orchestration.md`, before "Once the pull request is open, the orchestrator removes the work item's scratch directory":

```markdown
   Once the pull request is open and the work item's last segment has handed
   back, the orchestrator opens `skills/verify/orchestration.md` *Measure the
   run, and feed the flow log*, measures the run and posts the reading as that
   section states.
```

The opening of `skills/implement/orchestration.md`, which lists the parts and their steps, gains the same file.

```aicd
verdict: fixed dbe41194f
answer: step 2 of the order inside a ticket opens the measurement section before the scratch directory is removed and the opening of that file lists it, a new case holds both, red with each path removed; the search now prints both places, and `agentic cost` still prints no line in the orchestrator's files, which stands since the section they open names the command
```

### 3. The orchestrator creates the work item's directory before the table has it open the part that says how the directory is named

```aicd
severity: must
kind: unforeseen defect
location: `skills/implement/SKILL.md:24`, `skills/implement/SKILL.md:551`
evidence: executed `git grep -n -F 'date +%s' -- skills templates agents`; read `skills/implement/SKILL.md:19`, `skills/implement/SKILL.md:551`, `skills/implement/SKILL.md:560`, `skills/implement/start-of-a-run.md:219`
```

Why it matters: the orchestrator writes `routing.md` before the first edit "and so before a framer is spawned", as the `routing.md` row of *3. The SDD file set* states, and writing it creates the directory. The form of the directory's name, `<unix-epoch-seconds>-<slug>` with the prefix taken from `date +%s`, stands in *3. The SDD file set* alone for a work item in one repository. The search prints that place and `skills/implement/multi-repository.md:27`. The table opens *3. The SDD file set* "once the framer hands the frame back, or before it draws one itself", which is after the directory exists. `skills/implement/start-of-a-run.md` writes `<work-item-id>` and does not say what it is.

Before the change the orchestrator was told to read the whole file before the first edit, so it held the rule in time. Now it is told to open the part too late, against the issue's "No party is told to read less than its step needs". The same part gives who writes each file and the three values of `Who can answer`, which a row of `frame/questions.md` written from the batch also takes. On the ladder's second rung, where nobody draws a frame, the row's step never comes.

`frame/design.md` H5 gives this row in these words, so it follows the fix. The section is under the bound, so opening it earlier fits one call.

```markdown
| *The language the records are written in*, *Document layout*, *3. The SDD file set* | before it creates the work item's directory and writes its first record |
```

The row that holds *3. The SDD file set* today goes. The check of the bound reads part names and not steps, so it stays green with either order.

```aicd
verdict: fixed dbe41194f
answer: the first records' row of the table now opens the SDD file set before the work item's directory is created and the later row is gone; `date +%s` still prints in the SDD file set and in multi-repository.md, which stand as the two places that state the form
```

### 4. Citations about what a merge of the base owes the broad run stop at a file that no longer says it

```aicd
severity: must
kind: promise not shown
location: `skills/code-review/merge-of-the-base.md:136`, `skills/code-review/dispatch-and-opening.md:46`, `skills/verify/SKILL.md:363`, `skills/verify/SKILL.md:223`
evidence: executed `git grep -n -E 'the merge owes a round|says which run takes those checks|holds it, read against the base commit|conditions that section gives' -- skills docs agents`; read `skills/code-review/broad-run.md:243`, `skills/code-review/merge-of-the-base.md:125`
```

Why it matters: the paragraph on what a merge after the newest broad run owes, with the three conditions under which the pull request's checks stand in for that run, moved to `skills/code-review/broad-run.md` *Orchestrator: a merge after the newest broad run*. The reading of a run against the base commit moved to the same file. Four sentences still send the reader elsewhere:

- `skills/code-review/merge-of-the-base.md:136` says "once the conditions that section gives it hold at HEAD". The only section its sentence names is `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*, for the issue body's file. That section holds no condition of the stand-in, so an orchestrator that follows the words finds none before it writes the body.
- `skills/code-review/dispatch-and-opening.md:46` says that `merge-of-the-base.md` states "what the merge owes a round, the broad run and the inspector". It states the first and the third.
- `skills/verify/SKILL.md:363` says that `merge-of-the-base.md` "says which run takes those checks: the broad run again, or the pull request's checks at HEAD in its place". That section now says only what holds where `Test runner` names a check.
- `skills/verify/SKILL.md:223` says that `skills/verify/orchestration.md` *The broad gate* holds the broad run "read against the base commit". That reading left the section.

The issue asks that "Each citation of a moved section reaches it", and A6 of `frame/design.md` promises that the named file holds the text. The citation check passes on all four, since each path and heading exists. `frame/design.md` R4 and R5 mark the two lines of `skills/verify/SKILL.md` as standing, and those two rows follow the fix. J26 names the right section for the first.

The search is on the sentences' own words, so it is a sample. The two messages that cite `merge-of-the-base.md` for what a merge owes, in `skills/code-review/scripts/chain_check.py` and `skills/code-review/scripts/pr_merge.py`, speak of the merge as a whole and are left. `skills/verify/SKILL.md` has 424 bytes left under the bound, and the two replacements stay within them.

In `skills/code-review/merge-of-the-base.md`:

```markdown
broad run's record is committed or, where the stand-in is taken, once the
conditions `skills/code-review/broad-run.md` *Orchestrator: a merge after the
newest broad run* gives it hold at HEAD. Before it starts the inspector
```

In `skills/code-review/dispatch-and-opening.md`:

```markdown
request whose branch holds such a merge. That file states when and how a
conflict with the base is integrated, and what the merge owes a round and the
inspector; what it owes the broad run is `skills/code-review/broad-run.md`
*Orchestrator: a merge after the newest broad run*'s, where `Test runner` reads
`local` or is absent.
```

In `skills/verify/SKILL.md`, the end of the merge row, then the sentence under the first table:

```markdown
For a merge of the base into a work item's branch, `skills/code-review/broad-run.md` *Orchestrator: a merge after the newest broad run* says whether the broad run or the pull request's checks at HEAD take them, and where `Test runner` names a check, that check's run at the merge's push does (`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*). |
```

```markdown
The last row is the orchestrator's: `skills/verify/orchestration.md` *The
broad gate* says when it is taken, and `skills/code-review/broad-run.md` how
it is read against the base commit.
```

```aicd
verdict: fixed dbe41194f
answer: the four sentences now cite broad-run.md for what moved, and so does the sentence of dispatch-and-opening.md that the broad gate arm reads no merge; the search prints one line, the rewritten sentence of dispatch-and-opening.md, and the other citations of merge-of-the-base.md read were about the merge, its resolution or a repository whose key names a check, which stand
```

### 5. The new policy sentence says every file a party opens whole is under the bound, and two such files are not

```aicd
severity: must
kind: unforeseen defect
location: `docs/layout/the-record-layout.md:32`
evidence: executed `wc -c skills/*/SKILL.md`, `git grep -n -F 'a party opens whole' -- docs skills agents`; read `agents/proofer.md` *Order of work* step 1, `skills/settle/SKILL.md:31`, `tests/text/test_a_file_opened_whole_fits_one_shell_call.py:17`
```

Why it matters: the sentence reads "A file under `skills/` that a party opens whole is under the 30,000 bytes the shell shows of one command's output." The proofer opens `skills/code-review/SKILL.md` and follows it (step 1 of `agents/proofer.md` *Order of work*), and that file holds 38,627 bytes. The settling session works from `skills/settle/SKILL.md`, which holds 32,398, and `changelog.md` of this work item says so. The next sentence of the policy excepts only a `SKILL.md` "which the orchestrator opens", and only from being cut. So the clause is broken by the tree in the commit that writes it, and its `check:` line names a check whose docstring says it does not read `skills/settle/SKILL.md`. A policy document outranks the code, so a later agent that holds the tree to this clause owes a cut that the issue and the frame decided against.

What the check holds is narrower: each supporting file, which is any file of a skill's directory but its `SKILL.md`. The search prints this one statement in the policy, the skills and the agents. The first row of `## Rule changes` in `frame/design.md` states the rule in the same wide words and follows the fix.

```markdown
**A supporting file under `skills/`, a Markdown file beside a skill's
`SKILL.md`, is under the 30,000 bytes the shell shows of one command's
output.** A session that prints a longer file is shown its beginning and
misses the rest, so a supporting file past the size is cut at the step that
opens each part. A `SKILL.md` past that size which stands beside an
`orchestration.md` says at its top which part the orchestrator opens at which
step, and any other `SKILL.md` is held to no size.
check: tests/text/test_a_file_opened_whole_fits_one_shell_call.py
```

```aicd
verdict: fixed dbe41194f
answer: the policy sentence covers supporting files, and a SKILL.md only where it stands beside an orchestration.md, and the check's docstring says the same; `a party opens whole` prints no line
```

## Confirmations

What matched: whether what worked before still works, for the rules themselves. A comparison of each sentence and table row at the base `ba30b74c8` with the pieces at the target found none missing and none held twice; what differed was citations, the new openings and tables, the joints the frame lists, and the wordings the phase records name. The reasons that left `skills/implement/routing-question.md` stand in `docs/running/the-routing-declaration.md` and order no act. Findings 1 to 4 are on reaching the rules, and not on their text.

What matched: whether the change does what the issue asks, in the case of the bound. The largest supporting file is `skills/implement/fix-pass.md` at 22,677 bytes, and the largest of the cut pieces is `skills/implement/start-of-a-run.md` at 22,523. `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` reads each supporting file git tracks, with no list to keep.

What matched: whether the tests protect the change, for the bound, the tables of the two `SKILL.md` files and the opening step of each of the eight new files. The breaks in the phase records replace the condition and the path in the text of the step, and the narrow command runs the case that reads both sides. Finding 1 names the seam they left.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the lint and the typecheck at the audited commit, which `gaps.md` labels honestly as open | `gaps.md` row 1 | the orchestrator, by the check `Test runner` names |
| The cases on Windows and Linux; the dispatched run 51794764212 was under way during the round and was not read | `gaps.md` rows 2, 3, 4 and 7 | the orchestrator, by the dispatched run and the pull request's checks |
| Whether a real session opens the pieces at their steps, and whether this work item's own token table holds the orchestrator's row | `gaps.md` rows 5 and 6 | the orchestrator, by its runs on the real path |

## Probes

| Command | Result |
|---|---|
| `test_tmp_cmp.py` in the round's scratch directory: each sentence and table row of the eight old files at `ba30b74c8` against the pieces and `docs/running/the-routing-declaration.md` at the target, citations included | each old sentence that no longer stands word for word has its rewritten form in a piece; no old sentence stands more often than before |
| `test_tmp_cite.py` in the same directory: each citation of a path with a heading in italics, and each citation of a paragraph by its bold lead, outside the tests and the records | 1181 citations with a heading read; every miss was a string or a comment broken across lines, and none was a citation of a moved text. The four places of finding 4 resolve by name and were found by reading |
| `wc -c skills/*/SKILL.md skills/implement/*.md skills/code-review/*.md skills/verify/*.md` | past 30,000: `skills/implement/SKILL.md` 58,991, `skills/code-review/SKILL.md` 38,627, `skills/settle/SKILL.md` 32,398. The settle's file is the second case the frame leaves out; no step of the orchestrator's files opens it, so the case gives none of the three results a finding needs, and finding 5 is on the policy sentence alone |
| `bin/agentic mutate skills/code-review/SKILL.md` with two breaks of the opening, `tests/text` and `tests/behaviour` as the cases | the path of `skills/code-review/the-rounds.md` taken out before round 1: survived. The path of `skills/code-review/preflight.md` taken out: red |
| `bin/agentic mutate skills/code-review/orchestration.md`, the lead **Each round's prompt names the issue** reworded, the same cases | red: `tests/text/test_review_axes.py::test_each_round_is_handed_the_issue` |
| `bin/agentic mutate skills/code-review/merge-of-the-base.md`, the words that point at the moved section taken out of the sentences on the lapsed stand-in and on the body, the same cases | both survived. The first pins wording alone and is named here only; the second is the sentence finding 4 rewrites |
| `bin/agentic rules --check` | all check lines hold; one line of `skills/agent-contract/SKILL.md` is named as not read, which this change does not touch |
