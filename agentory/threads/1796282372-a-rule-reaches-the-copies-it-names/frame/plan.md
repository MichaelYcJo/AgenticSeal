# Implementation Plan: a rule reaches the copies it names (#1718)

## Technical context

The tree as read at `9a8378d52`.

- `skills/agent-contract/SKILL.md` *19 A change rewrites the text it amends in place, and writes nothing that goes stale*, its three paragraphs, which *Scope* items 1 to 3 of `frame/design.md` rewrite. Every agent preloads the file, and the orchestrator opens it at step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* (design G3).
- `skills/implement/fold-and-reframe.md` *implement, the framer's fold and reframe*, the rule opening **You have two routes back**, which *Scope* item 4 rewrites, and the citations H1 keeps.
- `skills/implement/fix-pass.md` *The close blocks, last*, which *Scope* item 5 rewrites.
- The cases that read those files (design G9), and the checks of the whole tree that the contribution guide names: `bin/test tests/text tests/behaviour -q` among them, which holds the `check:` lines and the citations of sections.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Rewrite in place the sentences that already state each rule: rule 19's three paragraphs, the fold's first rule, and the fix pass's sentence on phase records (design *Scope* items 1 to 5) | A reader still reads a sentence for the amended words and not for the fact; the next settle's count shows it (`frame/questions.md` Q1) | chosen: each rule reached its party when the copies were made (design G3), so what failed is what the reader looked for, and the rewrite names what to look for in the sentence the reader already acts on |
| A2. A new rule or checklist on stale copies, beside the sentences that state each rule today | Two statements of one rule, which the next change amends one of | rejected: the issue asks for no rule beside, and `skills/core/SKILL.md` *The rule a mechanism is kept against* has a change rewrite the text it amends |
| A3. A names arm for `hooks/edit-leaves-copies.py`: take each backticked span and each row number such as `G9` from `old_string`, and print each record that holds one | Rows #1689 r2 f5, #1712 r1 f5, #1671 r1 f1, r2 f1 and r3 f1 hold no name an edit replaced, so it prints nothing for them; a common name such as `G9` prints many places at every `Edit`; and the hook keeps no record of what it caught (design G6) | rejected: which names a fact carries is a reading of meaning, which the core gives to the reader and not to a script, and a hook with no record of its catches cannot be weighed for an arm more. Its weighing is the owner's row of `agentory/follow-up.md` |
| A4. The hook matches `Write` calls too | A fold that writes a frame file whole prints every place that shares a span with the whole file | rejected: the copies of the table came from edits of a sentence, not from a file written whole |
| A5. `agentic range --fix-pass` prints each frame statement that names an identifier its hunks change | It undoes the narrowing #1795 measured and put in place (design G4), whose weighing is a row of `agentory/follow-up.md` the repository owner answers | rejected: none of the table's rows is a fix pass's frame statement left beyond the hunks' bound; the rows came from folds, frames and records commits |
| A6. `chain_check.py` refuses a record line that holds a count or a prediction | A count that opens its list, and a dated value, are refused | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* holds a script to facts it reads exactly, and whether a sentence counts a list or predicts a state is meaning |
| A7. A `PreToolUse` hook on the orchestrator's `git commit` that runs the names search over the work item's directory | The hook cannot know which fact the commit changes, so it searches the diff's words, which is the existing hook's reading | rejected: the orchestrator's search is a rule of its procedure since #1763 (design G4), and the names are the writer's to choose |
| A8. A fold agent whose frontmatter preloads `skills/implement/fold-and-reframe.md` | The preload carries the same sentence, which the framer then reads as it reads it today | rejected: preloading changes when the text is read, not what the reader looks for; the agent definitions are #1772's subject in this release |
| A9. `agentic fold` as the instrument | It checks each policy document's size and its row in the index, and reads no record of a work item | rejected: it reads nothing the copies stood in |
| A10. Replace the structure: a check holds every record to citing a fact another record holds, so no copy can go stale | The check would have to tell a copy from a record that states its own fact in the same words: `changelog.md` says what changed for a user, a `chosen` row names the fact it decides, and *Scope* states what is built, each about one change | rejected: the premise that keeps the search and the read is checked. `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the paragraph opening **A fact of a work item has one record**, already has each record cite another's fact and gives each record its own fact, so the words of one change recur across records that each own a fact, and telling the two apart is meaning, which no script decides |
| A11. Rewrite `skills/implement/fold-and-reframe.md` for the row of #1671 r1 f1, as the issue's table places it | A fold rule rewritten for a copy no fold wrote | rejected: the first frame wrote the copy, and its sources predate it (design G2, *Scope* item 0); `agents/framer.md`, the rule opening **A design states its rule changes**, states what the framer missed, and #1772 audits that file in this release |
| A12. Place the lesson of #1689 r2 f5 in `skills/implement/fix-pass.md`, as the issue's table places it | A rule in the fix pass's file that a records commit of the orchestrator never opens | rejected: the sentence was inserted by a `records:` commit, and both reads that follow such a change, the builder's closing read and the orchestrator's read after its own commit, are bound by rule 19, which *Scope* item 1 rewrites; `skills/implement/fix-pass.md` cites the closing read and states none of it |
| A13. Rewrite a sentence for the row of #1712 r1 f2 | A second statement of the closing read's rule on a frame line HEAD contradicts | rejected: the tree catches it already (design *Scope* item 0), with the search #1763 added after the copy |
| A14. A fix pass rewrites each sentence of a phase record its fix makes false | A paragraph half rewritten to the present, as in #1689 r2 f1, and every fix pass reads every phase record | rejected: the round reads no phase record (design G5), and a phase record dated by its Status cell's commit reads one way; the close block's `answer:` holds the difference (*Scope* item 5) |
| A15. Point the paragraph of `skills/implement/orchestration.md` that holds the orchestrator's `grep -rn -i` at rule 19's search, in place of its own command | None for this work: the paragraph agrees with *Scope* item 1 | rejected: it states the directory, the moment and the account of the orchestrator's search, which rule 19 does not, and #1772's later part reads `skills/implement/` after this item merges |
| A16. One phase | A round reads the three files and their cases at once | chosen: the rewrites are one change to one rule set, each a few sentences, and no part hands another a value |
| A17. The rule changes are two `add` operations on `docs/running/the-agent-set.md` (design `## Rule changes`) | The settle meets no operation on the paragraphs on rule 19 it would otherwise leave as they stand | chosen: the document's paragraphs on rule 19 hold as they read beside the rewrite, and the reasons this work adds belong after them |
| A18. The words of each rewritten sentence of *Scope* items 1 to 5 | A wording that drops a kind of sentence item 1 names, or the reader a sentence binds, which the round reads | left to the build: no program reads these words; the cases of *Scope* item 6 hold the meaning each item states, and H1 fixes the only citations another work item stands on |
| A19. Each further place outside the policy root that states, cites or reads what *Scope* items 1 to 5 rewrite, beyond the places design G7 and G8 name, a case's comment or docstring among them | A place that keeps the old reading sends its reader to a rule that no longer reads so | left to the build: the proofer of the round after the phase stands on the list, and reads it in `trail/phases/phase-1.md` under `## What this phase found`, where the build names the search it ran and each place it changed |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 7 of `frame/design.md`; H1 | `bin/test tests/text tests/behaviour -q`, and `bin/test <files> -q` over each test module outside those two directories that `git grep -l -e agent-contract -e fold-and-reframe -e fix-pass -- tests ':!tests/text' ':!tests/behaviour'` lists. For the first item of the issue's *Done when*, the cases of *Scope* item 6, which read `skills/agent-contract/SKILL.md`, `skills/implement/fold-and-reframe.md` and `skills/implement/fix-pass.md` in the tree, and the inspector's read of *Scope* item 0 against the issue. The second item is the next settle's reading (`frame/questions.md` Q1). No run starts an agent: an agent spawned in this repository reads the installed release's texts | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1772, read at `285d06725` on 2026-12-03 (design G10) | `skills/implement/fold-and-reframe.md`: this item rewrites its first rule (*Scope* item 4), and #1772's phase 3 re-points three citations in it, which H1 keeps as they read. Rule 19 of `skills/agent-contract/SKILL.md`, which this item rewrites and #1772's text is written under. The cases under `tests/text`, `tests/text/test_a_moved_rule_leaves_its_definition.py` among them, which #1772's phase 1 changed and which holds the `check:` of `skills/implement/fix-pass.md` *The close blocks, last* | #1718 | #1772's own plan orders it so and builds its phase 3 after this merge, so its re-pointing reads the file as this item leaves it once; a case file both change is merged once, in the later item's merge of the release branch |

## Operational impact

This work changes text files that agents and the orchestrator read, and the cases that read them. It adds no migration, no environment variable and no dependency, and it carries no version move: the item that carries the release's move is a pull request of its own. An agent reads the rewritten rules from the release that ships them; until a repository installs it, its agents read the earlier texts.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
