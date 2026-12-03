# Design: a rule reaches the copies it names (#1718)

## Grounding

The tree as read at `9a8378d52`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A change rewrites the text it amends in place, so each lesson is a rewrite of the sentence that already states the rule (*Scope* items 1 to 5), and the issue's "Add no rule beside it" is that clause. Each mechanism weighed beside the text rules is weighed by it (`frame/plan.md` *Alternatives considered*, A3 to A9) |
| `skills/agent-contract/SKILL.md` rule 19 | The rule three of the issue's rows name; *Scope* items 1 to 3 rewrite its three paragraphs. #1772 changes no contract rule (G10) |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | The work's subject is the plugin's texts and not the policy root, so the rules it changes go into `## Rule changes` |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the paragraph opening **A fact of a work item has one record** | The premise A10 checks before it keeps the search and the whole read in place of a check that refuses a copy |
| `agents/proofer.md` *Rules*, the rule opening **A round reads the records a later step acts on** | Which of the issue's rows a round still raises today (G5), read in *Scope* item 0 |
| `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* | The issue's second *Done when* item is that step's reading at the next settle (*Scope*, Out; `frame/questions.md` Q1) |

- **G1, the records of the issue's rows** (executed). The four work items' directories are gone from the tree; each stands at a release tag: #1689 as `1795946400-clean-base-merge-keeps-inspection` and #1671 as `1795849901-number-read-at-cut` at `v0.43.0`, #1702 as `1796021870-a-frame-states-the-plan` and #1712 as `1796076730-a-frame-says-what-it-leaves-to-the-build` at `v0.44.0` (`git ls-tree -r --name-only <tag> agentory/threads/<dir>`). Each finding of the table was read whole from `git show <tag>:agentory/threads/<dir>/trail/rounds/round-<n>.md`. The branch commits each finding names still resolve (`git cat-file -t`).
- **G2, the commit that wrote each copy** (executed, `git log --reverse --format=%h -S '<the copy's words>' <the fix's commit> -- <the record>`, first line):

  | Row | Words searched | Commit, and its subject's party |
  |---|---|---|
  | #1689 r1 f5 | `resolved as` (A1); the fold the finding names | `624fdaa23`, the first frame; `98412482e`, a `records:` commit, "the fold of what phase 1 built", which left them |
  | #1689 r1 f8 | `#1690, which carries` | `95488e92a`, the routing commit |
  | #1689 r2 f1 | `BASE_UNSEEN` in `trail/phases/phase-1.md` | `c4ed8bdd7`, phase 1; made false by the fix pass's `e363ac539` |
  | #1689 r2 f5 | `says the same`; the sentence inserted before it | `98412482e`, the `records:` commit that wrote the fragment; the sentence before it inserted by `805e52b8c`, a `records:` commit (`-S 'whose commit would lapse'`) |
  | #1712 r1 f2 | `none of them breaks on` | `6bd8638f7`, the first frame, and `84e41f28d`, phase 2's changelog |
  | #1712 r1 f5 | `the three rows on a gap` | `6bd8638f7`, the first frame |
  | #1671 r1 f1 | `never fails the job` | `ae7aca715`, the first frame |
  | #1671 r2 f1 | `two sections` | `c7825eb0f`, the framer's fold of round 1 |
  | #1671 r3 f1 | `phase 3 confirms`; `only from a base that holds` | `ae7aca715`, the first frame; `d18253a21`, phase 3's `gaps.md` |
  | #1702 r1 f8 | `labels paragraph`; `no paragraph of its own on labels` | `d2486d64a`, the framer's second fold, which wrote both |
  | #1702 r2 f6 | `clause is kept`; `narrows it` | `722a72b34`, the first fold; `8d88306cb`, the third fold |

- **G3, every rule the rows broke stood before the copies were made** (executed, `git show <tag>:<path> | tr '\n' ' ' | tr -s ' ' | grep -o -e '<phrase>'` at `v0.42.1`, `v0.43.0`, `v0.44.0` and `HEAD`). Each phrase prints at all four: the fold reads `frame/design.md`, `frame/plan.md` and `frame/questions.md` whole, and writes no count contract rule 19 refuses, and names each statement it contradicts "in a file you do not write" (`skills/implement/fold-and-reframe.md`); the fix pass runs a finding's listing command again, and "the build's phases keep their records" (`skills/implement/fix-pass.md`); rule 19 asks a search "with `git grep` on its words", lets a count stand "beside the list", and names "what another work item has branched, framed or been ordered to do" as a state outside the branch; the builder names a frame line HEAD contradicts, and reads whole the records "that states the present" (`skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD*). So each row is a rule that reached its party and was not acted on, and the cause is what the reader looked for, not whether the file was opened.
- **G4, the rules on the table's path that changed after its rows** (executed, `git log --reverse --format=%h -S '<phrase>' -- <path>`, then `git tag --contains`): `0491b6eca` (#1763, in the release pull request #1767, `v0.46.1`) has the orchestrator search the work item's directory with `grep -rn -i` before a commit of its own; `6183c7341` (#1794) spawns a fresh framer per fold and `9d407f185` (#1795) narrows a fix pass's read of `routing.md` and the frame files to its hunks, both in #1798, `v0.49.0`. Four more stand on the same path: `c5f5454fb` (#1702, `v0.44.0`) has the orchestrator close the `gaps.md` row of each run it takes; `393d5078e` (#1728, `v0.44.1`) prints each hunk with its paragraph; `2c37fcda3` (#1729, `v0.44.1`) narrows a round to the records a later step acts on; `eb875c8e7` (#1742, `v0.45.0`) adds **A name is not folded**.
- **G5, which rows a round raises today** (read, `agents/proofer.md` *Rules*, the rule opening **A round reads the records a later step acts on**, and `skills/code-review/SKILL.md` *What a round does not review*). The list names *Scope*, the acceptance rows, *Data & interfaces*, `## Rule changes`, `## Removes`, the `chosen` and `left to the build` rows, *Phases*, *Overlap with the release*, *Operational impact*, *Judgments of the run*, the rows of `frame/questions.md`, keep files, the rows of `gaps.md` `## Not verified`, `changelog.md` and `routing.md`. It leaves out the phase records, *Grounding*, *Technical context* and the head of `frame/questions.md`.
- **G6, the hook that already looks for copies** (read, `hooks/edit-leaves-copies.py`'s docstring, `hooks/hooks.json`, `agentory/follow-up.md`). On each `Edit` of a record outside `trail/` it prints the places that still hold a span of the replaced words; "a copy in other words is not found". It keeps no record of what it caught. The row of `agentory/follow-up.md` that #1612 sent holds its weighing for the repository owner, and the row #1633 sent holds the weighing of rule 19's paragraph on a state outside the branch, with a ref-name arm of the hook that #1633 rejected.
- **G7, the other places that state the search's form** (executed, `git grep -n -i -e "fact's words" -e 'on its words' -e 'name and word the fact carries' -e 'other words escapes' -- . ':!agentory/threads'`): `agents/framer.md` (the checklist item on another place that states what the work changes), `agents/inspector.md` (a command searching `'<the fact's words>'`), `docs/forms/the-round-record.md`, `hooks/edit-leaves-copies.py`, `skills/code-review/SKILL.md` *A paste-ready fix reaches every statement of the fact it repairs, or names where it stops*, `skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD*, and `skills/implement/orchestration.md`, the paragraph opening **One fold reaches every statement of the fact it changes**. Each names the fact's words or names, not one sentence's wording, so each holds as it stands beside *Scope* item 1.
- **G8, the words *Scope* items 2, 4 and 5 replace stand nowhere else** (executed, `git grep -n -F -e 'beside the list' -e 'phases keep their records' -e 'any defect in it' -e 'contradicts in a file you do not' -- . ':!agentory/threads'`): `beside the list` prints rule 19 and a docstring of `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py` on another list; each other phrase prints its own file alone.
- **G9, the cases that read the three files** (executed, `git grep -l -e agent-contract -e fold-and-reframe -e fix-pass -- tests`): under `tests/text` and `tests/behaviour`, and outside them `tests/hooks/test_edit_leaves_copies.py`, `tests/skills/test_agentic.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_range_read.py` and `tests/skills/test_session_cost.py`. `tests/text/test_the_rules_have_one_owner.py` holds the citations of rule 19 from `skills/implement/fix-pass.md` and `skills/implement/fold-and-reframe.md`, and is the `check:` of the fold's first rule. `tests/text/test_a_moved_rule_leaves_its_definition.py` is the `check:` of `skills/implement/fix-pass.md` *The close blocks, last*.
- **G10, the other work item of the release** (executed on 2026-12-03, `git show origin/refactor/1772-the-agent-texts-grew-with-no-audit-of-agreement-or-step:<path>` at `285d06725`, and `git log --oneline 51ae0aa89..285d06725`). #1772's frame, first committed at `51ae0aa89` and amended after, re-points three citations inside `skills/implement/fold-and-reframe.md` in its phase 3, which its *Overlap with the release* has wait for this item's merge, and changes no contract rule (its design, *Scope*, Out). Its phase 1, built by `285d06725`, changed `agents/inspector.md`, `agents/crafter.md`, `skills/core/SKILL.md`, `skills/code-review/orchestration.md` and `tests/text/test_a_moved_rule_leaves_its_definition.py`.
- **G11, a statement of `routing.md` that rule 19 refuses** (read, `routing.md` *Why this way*, the bullet opening **Order.**). "#1772's frame waits for this merge in its last phase" states what another work item has framed, which rule 19's third paragraph names a state outside the branch. The framer does not write `routing.md`; the report names it for the orchestrator.

## Scope

In:

0. **The account of each row of the issue's table.** The table below answers the issue's first *Done when* item: the party and the step that should have caught each copy, why the rule did not reach it, and the sentence that catches it now, either one the tree holds at `9a8378d52` or the one an item below rewrites. The writer of each copy is G2's.

   | Row | Party and step that should have caught it | Why the rule did not reach it | What catches it now |
   |---|---|---|---|
   | #1689 r1 f5 | The fold of what phase 1 built: its reading of the frame whole (`skills/implement/fold-and-reframe.md`, the rule opening **You have two routes back**) | The fold rewrote the sentences in the decision's words, *Scope* item 1 and D1. G13's right cell said the same in other words, and A1 and *Technical context* named the fact by `resolve_base` and `agentic gate --base`, names no search ran on | Items 1 and 4. Under G5 only A1 is a round's finding today |
   | #1689 r1 f8 | The orchestrator, writing `routing.md` (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 1, which binds its text to rule 19) | Rule 19 named what another item has been ordered to do, and stood (G3). The sentence stated the order the run itself had chosen for two other items, which reads as a decision of the work item. The merge of #1688 made no commit on #1689's branch | Item 3 |
   | #1689 r2 f1 | The fix pass whose fix made the phase record's sentence false (`skills/implement/fix-pass.md` *The close blocks, last*) | "The build's phases keep their records" did not say which moment a phase record states, so a records commit rewrote one sentence of the paragraph to the present and left the next | Item 5. Under G5 a round no longer raises it |
   | #1689 r2 f5 | The party of `805e52b8c`, the `records:` commit that fixed round 1's findings 5 to 8 and inserted a sentence, at the read of `changelog.md` whole that follows such a change: the builder's closing read (`skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD*), or the orchestrator's read after a commit of its own (`skills/implement/orchestration.md`, the paragraph opening **One fold reaches every statement of the fact it changes**) | "Says the same" points at its neighbour and carries none of the fact's words, so neither a search nor a read for the fact's words meets it | Item 1 |
   | #1712 r1 f2 | Phase 1's crafter at its closing read, naming the *Scope* sentence its own bound made false; the orchestrator's fold of it; phase 2's builder reading `changelog.md` against HEAD | Phase 1 wrote the bound as its own decision in the phase record and named no frame line, so no fold ran and the changelog was written from the frame | The tree already: `skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD*, the sentence on a frame line the builder does not write, and the `grep -rn -i` of the paragraph opening **One fold reaches every statement of the fact it changes**, added after the copy (G4), which prints the changelog's copy. Item 1 for the read against HEAD |
   | #1712 r1 f5 | The framer, which wrote the counts at framing (rule 19's second paragraph), and each later fold's whole read | Rule 19 refused the counts and stood (G3). A later fold read the frame for its decision's words, and a count holds none of them | Rule 19 at writing; G5 makes the head of `frame/questions.md` no round's finding today; items 1 and 4 for the fold |
   | #1671 r1 f1 | The framer at framing (`agents/framer.md`, the rule opening **A design states its rule changes**, which reads the policy in force with the unsettled designs' `## Rule changes`) | No source changed after the copy: the code and the released, unsettled design that make a note of settles alone fail predate the frame, so the sentence was wrong when written. It is no fold's copy, so `skills/implement/fold-and-reframe.md`, the issue's column, is not where it belongs | The tree already: that rule of `agents/framer.md`. The changelog half reached round 1 and its fix pass as the chain gives it. No rewrite (`frame/plan.md` A11) |
   | #1671 r2 f1 | The framer's fold that wrote the count beside the row (`skills/implement/fold-and-reframe.md`, its sentence on a count rule 19 refuses) | Rule 19 let a count stand "beside the list", and the paragraph stood beside the table, so the fold read the count as allowed, and it was wrong when written | Item 2 |
   | #1671 r3 f1 | The framer writing *Operational impact*, and phase 3's builder writing its `gaps.md` row (rule 19's third paragraph); the orchestrator once it took the run | Rule 19 stood. "Phase 3 confirms it after the merge of `main`" reads as the plan of a phase, and it predicts a state of `main` that a later act sets. No rule then had the party that took the run close its row | Item 3; and the tree already: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, the sentence that has the orchestrator close the row of each run it takes, added after the copy (G4) |
   | #1702 r1 f8 | The framer's fold, reading the orchestrator's row for its decision (`skills/implement/fold-and-reframe.md`) | "Name any defect in it" sent the framer to the row's own grounds. A row restating a scope fact the fold changed stands in `frame/plan.md`, which the framer writes, so "a file you do not write" did not reach it | Item 4 |
   | #1702 r2 f6 | The third fold, which narrowed G9 (`skills/implement/fold-and-reframe.md`) | The row named the fact by `G9`, a name no search ran on, and the whole read looked for the decision's words | Items 1 and 4 |

1. **Rule 19's first paragraph: the search runs on the fact's names, and a whole read finds what no name does.** The paragraph keeps that what stood on the old fact is every other sentence, case and citation stating it, and that a search is a sample. It says the search runs on each name and word the fact carries, such as an identifier, a path, a value, a heading and the number of the row or clause that states it, such as `G9`, and not on the wording of the one sentence the change amends. It names the sentences such a search does not print: one that states the fact in other words, such as a conclusion; a count of the list the fact changes; and one that points at the amended sentence, such as one that says *the same*. It says that a reader finds these in the whole read its procedure asks of the records that state the present, by reading each sentence there for the fact.
2. **Rule 19's second paragraph: a count stands only in the sentence that opens its list.** The clause "or beside the list, where a change to the list meets it" goes, and the sentence says a count stands only in the sentence that opens the list it counts, the one its members follow. The rest of the paragraph stands.
3. **Rule 19's third paragraph names two more states outside the branch, in its list of examples.** The order in which the release's other work items merge, which the run decides and a later decision changes with no commit on this branch, even where this run decided it; and a phase's result that waits on such a state, such as a check a phase runs against the base after a merge. The order this work item states between itself and another, as `frame/plan.md` *Overlap with the release* states it, stays the work item's decision. The paragraph's remedy stands: name each thing by its role, and name the file or the command that reads the value, or the `gaps.md` row whose answerer takes the run when the state holds.
4. **The fold searches the fact's names before its whole read, and reads the orchestrator's row against the frame it leaves.** The rule is the one of `skills/implement/fold-and-reframe.md` opening **You have two routes back**. (a) Before the fold rewrites, it lists each name and word the fact of each decision carries, as item 1 names them, and runs rule 19's search for them over the work item's directory, `agentory/threads/<work-item-id>/`, with `grep -rn -i` and one `-e` for each. It rewrites in place each sentence of the frame's files, and each line of a keep file, that the decision changes: each the search prints, and each its whole read of `frame/design.md`, `frame/plan.md` and `frame/questions.md` finds that states the fact under none of those names. Its hand-back quotes the search as it ran it. (b) The sentence that has the framer read the orchestrator's *Judgments of the run* row and "name any defect in it", and the sentence that has it name "each statement the fold contradicts in a file you do not write", become one: the framer reads each such row against the frame as its fold leaves it, and its hand-back names each statement the fold contradicts that the framer does not write, a *Judgments of the run* row, `routing.md`, `gaps.md` and `changelog.md` among them, with the fact the frame now states. The citations H1 names stand as they read.
5. **`skills/implement/fix-pass.md` *The close blocks, last*: a phase record states its commit.** The sentence "The build's phases keep their records." becomes what it means: a phase record states what its phase found at the commit its `frame/plan.md` Status cell names, so a sentence of it that a fix makes false of HEAD stays as it reads, and the `answer:` of the close block of the finding whose fix made it false names that sentence and what HEAD holds. A sentence of a phase record that was false of its own commit is no such sentence, and a repair may correct it, as `skills/implement/orchestration.md`, the paragraph opening **One fold reaches every statement of the fact it changes**, has the orchestrator's repair do.
6. **Each rewritten sentence is held by a case that reads the tree's file.** For items 1 to 5, a case holds the new sentence's words in its file, and for items 2, 4(b) and 5, that the replaced words are gone from it. Each new case is shown red before it is committed (contract rule 15).
7. **`changelog.md`**, the fragment of this work item.

Out:

- **`agents/framer.md`, for the row of #1671 r1 f1.** Its rule opening **A design states its rule changes** already states what the framer missed, and #1772 audits and moves that file's text in the same release (G10).
- **The other places that state the search's form** (G7). Each names the fact's words, which item 1 keeps, so none contradicts the rewrite. The paragraph of `skills/implement/orchestration.md` that holds the orchestrator's `grep -rn -i` keeps its scope and its account (`frame/plan.md` A17).
- **`agents/inspector.md` step 3**, which re-runs a sample of a phase record's claims. Item 5 changes no reading of it, and #1772 changes that file (G10).
- **`hooks/edit-leaves-copies.py`.** Weighed and left (`frame/plan.md` A3, A4); its own weighing is the repository owner's row of `agentory/follow-up.md` (G6).
- **The statement G11 names in `routing.md`**, which is the orchestrator's to repair.
- **The issue's second *Done when* item.** The next settle's count reads it, by the step the policy clause above names; this work builds nothing for it (`frame/questions.md` Q1).
- **The release's version move**, which a pull request of its own carries.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 A search by the fact's names | Given a change to a fact that a record names by an identifier or a row's number, when its writer reads rule 19, then the rule asks the search on each name and word the fact carries, not on the amended sentence's wording | A case reading `skills/agent-contract/SKILL.md` in the tree |
| S2 A sentence no search prints | Given a sentence that states the fact in other words, counts its list, or says *the same* of the amended one, when the writer reads rule 19, then the rule names it as what the whole read of the records finds | The same case |
| S3 A count beside its list | Given a count written in a paragraph beside the list it counts, when its writer reads rule 19, then the rule lets it stand only in the sentence that opens the list | A case that holds the new sentence and that "or beside the list" is gone |
| S4 An order the run chose for other items | Given a record that states which of the release's other items merges first, or what a phase will confirm once the base has moved, when its writer reads rule 19, then the rule names it a state outside the branch, and the item's own order against another stays its decision | A case reading rule 19's third paragraph |
| S5 A fold searches before it reads | Given a fold, when the framer opens `skills/implement/fold-and-reframe.md`, then the file has it run rule 19's search over the work item's directory for the fact's names before its whole read, and quote the search in its hand-back | A case reading `skills/implement/fold-and-reframe.md` in the tree |
| S6 A fold reads the orchestrator's row | Given an orchestrator's *Judgments of the run* row that restates a fact the fold changes, when the framer folds, then its hand-back names the row's statement with the fact the frame now states | A case that holds the merged sentence and that "any defect in it" is gone |
| S7 A fix that a phase record no longer matches | Given a fix that makes a sentence of a phase record false of HEAD, when the fix pass closes the finding, then it leaves the sentence and its `answer:` names it and what HEAD holds | A case reading `skills/implement/fix-pass.md` *The close blocks, last* |
| S8 Each row of the issue | Given the issue's table, when the inspector reads it against this design and the diff, then each row names its party, its step and the sentence that catches it (*Scope* item 0) | The inspector's read; the cases of S1 to S7 |
| S9 An agent of an earlier release | Given an agent spawned from the release installed before the one that ships this, when it works, then it reads the earlier texts, and this work changes nothing it reads | No case: *Operational impact* of `frame/plan.md` |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The three citations inside `skills/implement/fold-and-reframe.md` that #1772 re-points stand in the file as they read at `9a8378d52`: "as `agents/framer.md` *An orchestrator's reading of the frame is answered in one exchange* has you answer a proposal", the citation of steps 4 and 5 of `agents/framer.md` *Order of work* in the sentence opening "Spawned for a fold", and "as `agents/framer.md` *A mark is not the answer to a blocked step* asks". *Scope* item 4 rewrites no part of those sentences | #1772's phase 3, built after this item merges (G10) |

## Rule changes

- add
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  to: **Contract rule 19 has the search for what stood on an old fact run
    on each name the fact carries, and leaves to a whole read what no name
    finds.** The settle of the work items released after 0.40.1 found 11
    stale copies among the 22 records-alone findings of the four items
    with the most, and each rule those copies broke stood when they were
    made (#1718). A fold and a fix searched the words of the sentence a
    finding named, or read the frame for those words, so a copy that
    named the fact by an identifier, a value or a row's number such as
    `G9` stood, and so did a sentence that stated it under none of its
    names. The search now runs on the fact's names, and the whole read
    reads each sentence for the fact: a conclusion in other words, a count
    of the list and a sentence that points at the amended one are found
    there. The same rule lets a count stand only in the sentence that
    opens its list, and names as states outside the branch the order in
    which the release's other items merge, even where the run chose it,
    and a phase's result that waits on such a state. Whether a sentence
    states the fact is the reader's judgment, so no script reads for one.
- add
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  to: **A phase record states what its phase found at the commit that
    closed it, and a fold reads the orchestrator's rows against the frame
    it leaves.** A fix that makes a sentence of a phase record false of
    HEAD leaves the sentence, and the close block's `answer:` names it and
    what HEAD holds, so no record of a moment is half rewritten to the
    present. A framer's fold searches the work item's records for each
    name of the fact it changes before it reads the frame whole, and its
    hand-back names each statement the fold contradicts that the framer
    does not write, a *Judgments of the run* row among them (#1718).

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The search "with `git grep` on its words" as rule 19's whole statement of the search | `skills/agent-contract/SKILL.md` *19 A change rewrites the text it amends in place, and writes nothing that goes stale* | The same paragraph, rewritten in place (*Scope* item 1) |
| The clause "or beside the list, where a change to the list meets it" | `skills/agent-contract/SKILL.md` *19 A change rewrites the text it amends in place, and writes nothing that goes stale* | Nowhere: a count stands only in the sentence that opens its list (*Scope* item 2) |
| The sentence that has the framer "name any defect in it", and the clause "each statement the fold contradicts in a file you do not write" | `skills/implement/fold-and-reframe.md` *implement, the framer's fold and reframe* | The one sentence *Scope* item 4(b) writes in their place |
| The sentence "The build's phases keep their records." | `skills/implement/fix-pass.md` *The close blocks, last* | The sentence *Scope* item 5 writes in its place |

The work adds no mechanism: it rewrites text rules in place and adds a case for each.

Framed 2026-12-03 by framer, before the build.
