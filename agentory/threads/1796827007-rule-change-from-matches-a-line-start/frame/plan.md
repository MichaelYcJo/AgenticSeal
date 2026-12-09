# Implementation Plan: a Rule changes operation whose from matches only the start of a line

## Technical context

The tree as read at `47f179673`.

- `skills/settle/scripts/rule_changes.py`: `pattern`, `section_lines` and `unordered`, the readings over one group, beside which the new reading stands (design *Scope* item 1).
- `skills/settle/scripts/settle.py`: the reading that builds the groups, the dry run's report and the draft. That each group has its operations in merge order and the working tree's text of each place is design G6.
- `skills/settle/SKILL.md` *The settling session's procedure*, `skills/settle/draft.md` *What `--draft` writes* and `skills/settle/rule-changes.md` *Rule changes*, which the build edits directly.
- `docs/checks/the-fold.md` *The fold, and what tells it from a deletion*, changed only through the design's *Rule changes* (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Name each pair of operations, from two work items of one group, whose `from`s match overlapping text of the working tree. The pair is named in the dry run and in the draft, from one reading in `rule_changes.py` carried with the groups. Step 4 and the-fold's rule say that such a pair restates nothing, and that the section keeps what each `to` adds. | A pair whose two `to`s contradict still needs the settling session to choose. The rule sends that choice to the code, as it already does where the code has moved past a decision. | chosen: what drops the text is step 4 reading the later `to` as the latest decision (G1), and the pair is the fact step 4 needs. Over 222 past operations it names seven pairs of work items, each a real overlap (G4). |
| `apply_op` refuses, or names, every `from` that equals neither a whole line nor a whole paragraph of its section, as the issue's first *Done when* reads. | This names 147 of 188 located past operations (G3). A refusal leaves most operations unplaced, and a notice that fires on 78% of them tells the reader nothing. `apply_op` also keeps no record of what an earlier operation wrote (G2), so it cannot tell the issue's case from a sentence change. | rejected |
| The draft keeps track of the text each placement wrote, and names a later `from` that lands on only part of that text. | This names 22 of 222 (G5). Most of those are a later design that quotes the earlier `to` and edits one sentence of it, which is a restatement that step 4 is right to read as the latest decision. | rejected |
| `chain_check.py` at the pull request refuses, or names, a design whose `from` overlaps the `from` of another pending design at HEAD, so that the later framer re-quotes the earlier `to`. | Each such pair costs a design edit and a round, and the refusal can land after the inspection when the orchestrator merges the base. In local mode the check does not see the records root. The settle needs the naming anyway for designs that merged without it. | rejected: the settle is where the section is written and where the merge order is fixed, and step 4 writes that section in any case. |
| A script reads the settled section after step 4 and refuses where a word an earlier `to` added is missing. | Whether two texts say the same thing is a judgment of meaning. A word check refuses a correct rewording (`skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest*). | rejected |
| Replace the structure: the settle drops the latest-decision rule and writes every operation literally, as the draft does. | Where a later design restates an earlier one and reverses it, the reversed text stays in the section. | rejected: the premise that keeps the rule was checked. Later designs do restate earlier ones by quoting their `to` (G5), and an overlap of quotes from two designs is the minority (G4). |
| Keep the structure, latest decision wins, and add the one exception that the pair names. | As the first row. | chosen: the exception is exactly the case where the later design did not read the earlier one, and the dry run reads that case exactly. |
| Two operations of one design whose `from`s overlap are named as well. | One design is one decision, written together by one framer, so the line would ask the settling session to merge what that framer already merged. | rejected |
| Only operations of two work items are paired. | A design that quotes one text twice gets no line. Its two operations still stand in the group, as they do today. | chosen |
| The new reading goes in a module of its own. | It would read the same group and the same places that `unordered` and `section_lines` read, and it would load `rule_changes.py` to do so. | rejected |
| The new reading goes in `skills/settle/scripts/rule_changes.py`, beside `unordered`. | none found: the file's subject is where an operation's text stands in a document and how a group is ordered, and the reading answers that. | chosen |
| The name and the arguments of the new reading, and how the timeline carries its pairs. | Changing either way breaks no reader. | left to the build: no other program reads them, and the work has one phase. |
| The words of an H1 line after its label, its two work items and its `<file>:<line>`, and whether two pairs of operations that name the same two work items and the same line print once. | Changing either way breaks no reader. | left to the build: the settling session reads the line as prose, and the cases pin what the build writes. |
| Further places, outside the policy root, that state the superseded rule or the dry run's output in words G8's search did not list. | One such place could keep the old wording. | left to the build: the reader is the proofer, and the record it reads is `trail/phases/phase-1.md` under `## What this phase found`, where the build names each place it changed beyond design *Scope* items 2, 4, 5 and 6. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The settle's dry run and its draft name two designs whose rule changes quote one text, and the settle's procedure keeps what each adds. Design *Scope* items 1 to 6, and H1. | The suite, over the slice the build touches, with `uv run --no-project tests/run_tests.py -q <the test files>`, as contract rule 2 states. The full suite is the broad gate's. The first *Done when*, as narrowed in `frame/questions.md` Q1: one run of `bin/agentic settle --released-at HEAD`, then of `bin/agentic settle --released-at HEAD --draft`, from a scratch git repository holding design G1's two designs. The phase record quotes the `same text:` line of each run and the drafted check line. The second *Done when* is a promise that a later act first applies. Before the merge, it is held by a case that reads `skills/settle/SKILL.md` in the tree for step 4's sentence, and by the round that reads the design's *Rule changes* operation on `docs/checks/the-fold.md`. The later act is the settle after the release that carries this work, and the party that takes it is the settling session the owner runs. | 042da150e |

## Overlap with the release

Read on 2026-12-09. The spawn names #1917 and #1918. Each one's branch holds only its `routing.md` commit, and neither frame is committed. #1918 adds a `tools:` list to `agents/*.md`. #1917 may change the crafter's and the framer's texts and `skills/agent-contract/SKILL.md`. This work changes `skills/settle/` and, through its *Rule changes*, `docs/checks/the-fold.md`, so the three share no file. No check of the run reads what the others add: the dry run reads every released design, theirs among them, only at the settle after the release, after all three have merged. So none meets this work, and no merge order is owed.

## Operational impact

None. No key, dependency or form of a record changes. The dry run and `--draft` print one more kind of line, and their exit codes stay as they are.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against #1916 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame at `e5cd1f93c`. Its narrowing of the issue's first *Done when* is argued in design G3 and G4 and left to the owner as `frame/questions.md` Q1, whose default the build takes; the second *Done when* is held by *Scope* item 4, the *Rule changes* operation and phase 1's *Verified by*; the issue's case is the scenario *The issue's case*. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-10 | Where does round 1's one finding, the frame's count of pairs, go? To the framer's fold, then the orchestrator's close. | The finding names a count in three frame sentences and no code; the framer reran the reading over each settle and the fold changed only those sentences, so no fix pass is owed and the close is the orchestrator's. | `skills/implement/fold-and-reframe.md` |
| 2026-12-10 | Which prefix the pull request's title takes: `fix:`. The settle read two designs whose rule changes quote one text as one restating the other and merged them by hand; it now names each such pair and its place in the dry run and the draft, and its procedure keeps what each `to` adds. | `git diff --stat e8aac50f9 HEAD` outside the records: `skills/settle/SKILL.md`, `skills/settle/draft.md`, `skills/settle/rule-changes.md`, `skills/settle/scripts/rule_changes.py`, `skills/settle/scripts/settle.py`, and three test files; a reading that gave a wrong result is repaired, and nothing a user relies on is removed. | `skills/commit-pr-convention/SKILL.md` *Commit messages* prefix table |
