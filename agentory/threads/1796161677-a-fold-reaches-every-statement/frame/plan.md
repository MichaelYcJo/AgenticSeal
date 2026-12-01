# Implementation Plan: a fold reaches every statement of the fact it changes (#1731)

## Technical context

The tree as read at `806484e08`.

- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*: the paragraph the work rewrites one sentence of (`frame/design.md` *Grounding* G1), beside the sentences of the same section that already state two clauses of the proposal (G2 and the table's row on step 1).
- `skills/implement/orchestration.md` *Under agentic*: the paragraph on `direct`, which the work reads and does not change (G7, G8, G13).
- `skills/code-review/gate-to-pull-request.md`: the paragraph on a repair after a `withheld` verdict, which gains a citation (G11).
- `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_waiver_decided_at_start.py`: the cases that read the two sections today (G12).
- `hooks/edit-leaves-copies.py`: the mechanism that already searches a work item's records at an edit, and what it does not find (G3, G4).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The first proposed sentence is taken with one change of order: the orchestrator searches before it commits, corrects each statement in that commit, and reads the commit and the files whole after it | The search adds a command and a judgment of each printed place to every such commit, and a fact written in words the orchestrator did not think of is still found only by the read after the commit | chosen: the proposal has the search follow the commit and has the commit's body name what the search found, and a body is written at the commit. Contract rule 19 asks for the correction in the same commit. The probe of `frame/design.md` *Grounding* G4 shows a search on one word of the fact printing the statement the first correction missed |
| The first proposed sentence as the issue writes it | The orchestrator commits, searches, and then amends the commit or makes a second one to write the body and the corrections, and the sentence does not say which | rejected |
| Decline the first proposal and leave the paragraph as it reads | The read after the commit is the only step the paragraph names, and the issue and its comment record commits that changed one statement and left another in the same directory, G4 among them, each costing a round or an inspection | rejected |
| D2. The sentence binds each commit of the orchestrator's own that changes a statement the work item's records hold: a fold of what a crafter's hand-back names, a narrowing among them, and a repair of a record the orchestrator writes. `skills/code-review/gate-to-pull-request.md` cites it at the repair after a `withheld` verdict | The paragraph's opening speaks of a fold, and a reader may take a repair to be outside it unless the sentence names the repair | chosen: the two withholdings the issue's comment records were repairs after a verdict and not folds of a crafter's statement (G4, G11), so a sentence on folds alone leaves out the case the comment adds. One sentence states the rule, and the other file cites it |
| The sentence binds a fold alone, as the issue writes it | The repair after a `withheld` verdict, where G4's second miss happened, stays under a paragraph that names no search | rejected |
| D3. The commit's body is the account (H1): the command as run, and each place it printed outside `trail/` and `inspection.md` that the commit leaves, with the reason. It lists no place the commit changed | A body's claim can be wrong, and the round that reads it spends a look on each place named | chosen: a place left is a judgment nothing else records, and a place changed is in the diff, which the section already calls the account of a change where it keeps an inventory out of a row of *Judgments of the run*. A body that always holds the command has one reading where it names no place: the search ran and left none. `trail/` and `inspection.md` quote what a party read, and G4's search printed five of its eight lines there |
| The body also names each place the commit changed, as the issue writes it | The body repeats the diff, and a place the body names and the diff lacks, or the reverse, is one more claim for a round to find | rejected |
| The account goes into a row of `frame/plan.md` *Judgments of the run* | The section refuses an inventory of a change in a row, and a row is written for a decision, not for each correction | rejected |
| D4. The clauses "adds no claim it has not measured" and "a narrowing narrows or removes a sentence and states nothing new" are not written into the sentence | An orchestrator that reads the paragraph alone does not meet the two rules there | chosen: step 1 of the same section states the first, and the paragraph opening **The framer writes a decision's fold** states the second (G2), both in the file the orchestrator opens for this step. A second statement of a rule leaves two sentences to keep in step, which `skills/core/SKILL.md` *The rule a mechanism is kept against* refuses. The false claim the issue records broke a sentence that stood, and a copy of the sentence adds no reader |
| D5. The second proposed sentence is declined, and the paragraph on `direct` stays as it reads | Where a person's words set a rule agents run on, the work item it now takes may be framed by the session and not by a framer, so the question of which mechanism the rule leans on can still go unasked (`frame/questions.md` Q1) | chosen: the sentence the proposal follows, and the weighing it adds a case to, left the tree in `eb875c8e7`, after the issue was filed (G7). The condition that replaced them sends every change to text an agent reads to a work item, however small, and names no exception for whose words set the text, so a rule agents run on takes a work item with no further sentence. The two rules the issue names were committed before that condition stood (G8). The proposal's reason, that a defect in such a rule shows within hours, answers a signal the paragraph no longer weighs, and it reads against the paragraph's sentence that a defect in text an agent reads does not show at once |
| The second sentence taken as written, after the paragraph's sentence on a change that restates a rule | It states as a case what the condition states as the rule, and its reason contradicts the sentence two lines above it | rejected |
| The second proposal changed into a clause of the Planning bullet: a rule agents run on takes `framer` even where a person's words set it | Every such rule pays a framer's spawn. The ground is two changes of one repository, routed under a paragraph the tree no longer holds, and no run shows what a work item framed by the session and read by a round misses on such a rule | rejected: `frame/questions.md` Q1 keeps it for a person, with this row's default |
| D6. The search is `grep -rn -i` over the work item's directory (H2), and not the `git grep` the issue writes | A file git ignores inside the directory is searched too, which prints a place nobody commits | chosen: local mode keeps the records root where git tracks nothing, so `git grep` with that pathspec lists nothing there (G6), and a record the orchestrator has written and not yet added is one git does not search. `-i` finds the word that opens a sentence |
| Widen `hooks/edit-leaves-copies.py` to search by the names an edited sentence holds | The hook chooses the words by a rule, so it prints places that hold a name for another fact at every edit, and it still misses a statement that shares no name with the edited sentence | rejected |
| A `PreToolUse` hook that refuses the orchestrator's commit of a record where the body holds no account | The hook cannot tell a commit that changes a statement from one that adds a row, and it would read whether a body's line meant the account, which `skills/core/SKILL.md` *The rule a mechanism is kept against* leaves to the agent that reads the text | rejected |
| An `agentic` subcommand that prints the places for a word | It wraps one `grep` and chooses nothing the orchestrator does not hand it | rejected |
| Replace the structure: every statement a crafter's hand-back names goes to the framer, and the orchestrator folds none | A framer is resumed after each build phase and fix pass that names a statement, and the framer finds the other statements by the same read of the files whole | rejected: the premise that keeps the orchestrator's fold is that it removes or narrows a sentence and judges nothing of what the work is, which the paragraph opening **The framer writes a decision's fold** states and G2 read. The issue's cases are missed places and one claim nobody measured, and none is a judgment the framer owns |
| Which words the rewritten sentence uses beyond what A1 to A4 fix, and whether it stays one sentence | | left to the build: the acceptance rows fix what the paragraph states, and the proofer reads it by `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* |
| Which module under `tests/text` holds the case of *Scope* item 3, and which words of the sentence it pins | | left to the build: the suite's command runs every module of the directory, and no other program reads the case |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 3; H1 and H2 | `bin/test tests/<file> -q` on each test module the phase touches, and `bin/test tests/text tests/behaviour -q`. The issue's *Done when* is what a file of the tree states, so its run on the real path is a case that reads `skills/implement/orchestration.md` in the tree: for the first sentence the case of *Scope* item 3, seen red with the sentence taken out, and for the second the cases of A6, which stay green. No run starts an agent | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1692 | `skills/code-review/gate-to-pull-request.md`. Its frame, read at `ed18ae19b` on 2026-12-02, changes the paragraph opening **The stamp is drawn for you at the end of the turn in which the inspector's report arrives, and you never draw one**. This work adds a citation to the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request** | #1731 | The two change different paragraphs, so the merge is a textual one. This work's diff is one sentence, one citation and one case, so it is the likelier to be cleared first, and the later item takes it by merging the base inside rounds it spends anyway |
| #1709 | No file, by the issue's text: it changes `skills/code-review/scripts/chain_check.py`, a sentence of `skills/code-review/orchestration.md` and a docstring of `pr_merge.py`. Its branch held `routing.md` alone when read at `4d5b4cfb2` on 2026-12-02 | either | Neither reads what the other changes. Where its frame later names `skills/implement/orchestration.md` or `skills/code-review/gate-to-pull-request.md`, its framer reads this design's *Scope* first |

## Operational impact

None. The work changes text the orchestrator reads and one test case, and it adds no key, no dependency and no format a program reads. This pull request does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
