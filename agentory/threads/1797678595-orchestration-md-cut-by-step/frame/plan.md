# Implementation Plan: `skills/implement/orchestration.md` cut by the step that opens each part (#2032)

## Technical context

The tree as read at `111cd3fa6`.

The work builds on these files, and each assumption about one is a row of
`frame/design.md` *Grounding*:

- `skills/implement/orchestration.md` and `skills/code-review/orchestration.md`,
  the files the work cuts (G1, G3, G4, and the two tables under G5).
- `lib/core.py`, whose closing line sends a session to the first of them
  and to its heading *Orchestrator: the order inside a ticket* (G2).
- `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, which lists
  a citation left behind once a heading leaves its file (G6).
- `tests/text/test_a_moved_rule_leaves_its_definition.py`, whose cases on
  the proofer's and the inspector's supporting files are the form the new
  files' cases take (G9).
- `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, which names
  a paragraph that stands in two rule documents (G10).
- The documents of the policy root that cite a part the work moves (G8,
  G12, G13).
- `skills/code-review/scripts/chain_check.py` and
  `skills/code-review/scripts/pr_merge.py`, each with a message that cites
  the section the merge paragraphs stand in (G14).

## Alternatives considered

Each row is cited by the name its `Approach` cell opens with, `A<n>`.

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. `skills/implement/orchestration.md` stays the file a session opens before its first edit, and each part that another step, another condition or another party alone opens moves to a file of its own | A ticket that runs every step opens more files than before, each with a title and an opening of its own | chosen: the premise that keeps the file is that the session is sent to it and to its heading *Orchestrator: the order inside a ticket* by `lib/core.py` (G2, read), and that the parts kept are read before the first edit or at each reply (the first table under G5, read). What a ticket pays for falls where it skips a step, and a part read at a late step is held through fewer of the run's calls |
| A2. A moved section's heading stays in the old file over one sentence that points at the new file, so no citation changes | A party that follows a citation, the inspector at its step 4 among them (G17), opens the whole old file to find a pointer and then opens the new file. The case of G6 passes on the pointer, so a citation is never shown as stale | rejected |
| A3. The file is replaced by an index of the steps, and each section, the routing's among them, stands in a step's file | Each ticket opens the index and the routing's file before its first edit and pays the same bytes over one more read. The closing line of `lib/core.py`, the cases that pin steps 1 and 2 (G16) and each citation of *Orchestrator: the order inside a ticket* change, for no byte a ticket stops paying | rejected |
| A4. *Under agentic* moves whole to a file of its own | A ticket routed under `agentic` opens one more file before its first edit, for the same bytes | chosen: a ticket answered `complete` or `manual` does not read the section, and the inspector reads it at its step 4 without the rest of the file (G17), so the part opened before the first edit holds what each ticket needs, as the issue's first *Done when* line asks |
| A5. *Under agentic* stays, because a ticket under `agentic` reads it before its first edit | Each ticket of another answer, and each inspector sent to the section, pays for it inside the larger file | rejected |
| A6. *A small change* moves to a file of its own, as a test two parties read | The section is read at the routing, after a fix pass and at the inspection (the first table under G5), and it holds 1,573 bytes (G3). The move adds a file and a read to each routing, and changes the lead of a rule of `docs/running/the-agent-set.md` that holds the citation | rejected: the inspector that confirms a small fix opens the orchestrator's file for it, which this work leaves as it is |
| A7. The batch, the rows of the declaration and the ladder move to a file the routing opens | Each ticket reads them before its first edit, so each ticket opens that file too. A session that takes a run over is the one reader that would skip it | rejected: those sections are what each ticket needs before its first edit |
| A8. A check refuses either file past a size | The issue's count shows the file doubled after an earlier cut (the issue's *Why*). A limit cannot tell which step a new rule belongs to, it refuses a correct rule at the pull request, and its number is a count kept beside the tree, which `skills/core/SKILL.md` *The rule a mechanism is kept against* rules out | rejected: after the cut a rule of one step has that step's file to stand in |
| A9. A moved heading and a moved lead keep their spelling, and each citation changes its path, in the phase that moves the part | A citation under a heading that stays is not listed by the case of G6, so a missed one is found by a reader | chosen: the change of each citation is its path alone, a search for the heading's or the lead's words finds the part at its new home, and `frame/design.md` *Where each moved lead is named* lists the files a round reads for the citations the case does not list |
| A10. The rules of the runs on the real path and the drain of the rows stand in a file of their own | One more file at the step | chosen: `skills/code-review/gate-to-pull-request.md` is opened again at each repair of an open pull request (G15), and those parts are read once, before the preflight |
| A11. Those parts move into `skills/code-review/gate-to-pull-request.md`, which the orchestrator opens at the same moment | Each repair of an open pull request pays for them again (G15) | rejected |
| A12. The paragraphs on `pr.md` move into `skills/code-review/gate-to-pull-request.md`, whose first step has `pr.md` written | The same: each repair of an open pull request pays for the form of `pr.md`, which only a rewritten quote needs | rejected |
| A13. The routes of a regression, the stop row, the chain's third finding and the mechanism whose edges were chased each move to a file opened on its signal | The orchestrator weighs those signals at each round, and it recognises a signal only from text it holds at that round | rejected: they stay in `skills/code-review/orchestration.md` |
| A14. Each sentence of `skills/implement/orchestration.md` that states again a rule of another file that it cites is cut down to the citation. The reading found these: in step 1, that the orchestrator's commits rewrite no commit and its pushes are never forced; in *What the answer writes*, the sentence opening "It goes as every commit does"; in *Under agentic*, the sentences of the paragraph opening **No route drops the inspection, the broad run or the records the checks read.** that say what each work item keeps and what its pull request opens on | The orchestrator acts on the rule at that step only after a read of the cited file, and the case of `tests/behaviour/test_waiver_decided_at_start.py` on what no route drops reads fewer words of its paragraph | chosen: the issue's third *Asked* item reads "A sentence that restates another file's rule cites that file instead", which decides it. The cases of the first two sentences read the citation, which stays, and `frame/design.md` `## Removes` names the case the third narrows and what holds its behaviour. The orchestrator proposed this at its reading of the frame, against a first frame that left the sentences standing and asked a person |
| A22. The sentence of the **Review** bullet of *Under agentic* that opens "The one review caps nothing" is cut down to a citation too, as the first frame listed it beside the sentences of A14 | The sentence names the core's row *No fix that no round reads* for the reader a fix pass keeps and states none of the row's text, so it is the citation already, and its other clause, that a `must` keeps its fix pass, cites no file | rejected: nothing of it restates a rule its citation gives, so the bullet moves as it stands |
| A15. The sentences on how a merge driver, a `merge.*` setting and a merge of more than two parents change what the merge's command prints leave for the docstring of `lib/merge_resolution.py`, which states them | The orchestrator acts on the difference between its own run of the command and the check's, in the paragraph opening **A merge after the inspector's verdict** | rejected: the paragraphs move whole (`frame/design.md` *Scope* item 6) |
| A16. The sentences on what a row of *Judgments of the run* states of a commit and of a change stay in `skills/implement/orchestration.md`, under a lead of their own | The paragraph they leave is split, and a citation of its lead for those sentences changes | chosen: each work item writes the prefix row, so each orchestrator would otherwise open the file of the decisions for one rule (`frame/design.md` H3) |
| A17. The paragraph opening **Two parties read the row.** stays in `skills/implement/orchestration.md` | A reader of the kept correction's form finds its readers in another file | chosen: the orchestrator of each run searches for kept rows before its batch, and that search is the paragraph's |
| A18. The figures the issue's second *Done when* line asks for stand in the work item's `changelog.md` | The release note carries figures of two commits | chosen: `agentic pr-body` writes the fragment whole above the fold, and `pr.md` holds quotes and no sentence of the orchestrator's own, as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* states it at the commit above |
| A19. Each further place outside the policy root that cites, names or reads a moved part and that `frame/design.md` *Scope* item 10 does not list | A place is missed and cites an old home | left to the build: the reader is the proofer of the round that reads the phase, which reads the phase record `trail/phases/phase-N.md` under `## What this phase found` for each such place the phase changed and the search that listed it |
| A20. The words of each new file's title and opening beyond those `frame/design.md` H1 gives, of the sentence that names the file in the text H1's last column places it in, of step 2 once the rules of the runs have left it, and of the two openings *Scope* item 8 names | none | left to the build: each wording that names the path and the conditions H1 states, and that keeps what H2 states, sends the same reader to the same file at the same step, and the cases of *Scope* item 11 read the path and the conditions and no other word |
| A21. Whether the figures of `frame/design.md` H4 stand as a table or as sentences | none | left to the build: the person who reads the pull request body reads the same figures either way |

## Phases

Each phase leaves the tree with no part stated in two files and no citation
of an old home, so a build stopped after a phase leaves a tree that reads
whole (`frame/design.md` S8).

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The route under `agentic` and the orchestrator's reading of the frame each move out of `skills/implement/orchestration.md` to a file of their own, and each text that cites them names the new file. *Scope* items 1 and 5, and for those files items 8, 10 and 11; the `## Removes` rows on those sections, on the clause of the **Implementation** bullet and on the sentences of the paragraph opening **No route drops the inspection**, with the case that row names; the operations of `## Rule changes` whose `to` names `skills/implement/frame-reading.md` or `skills/implement/agentic-route.md`. Delivers H1 rows 1 and 5 | `bin/test tests/text tests/behaviour -q`; `bin/test tests/skills tests/lib -q`. For the issue's first *Done when* line, the cases of S1 to S4 for those files, each reading the files in the tree | f481509a |
| 2 | H1 rows 1 and 5 | The rules on a decision made after the frame is committed move to a file of their own, and the rule on what a row of *Judgments of the run* states stays under a lead of its own. *Scope* item 2, and for that file items 8, 10 and 11; its `## Removes` row; the operations whose `to` names `skills/implement/decisions-after-the-frame.md` or the lead of H3. Each file it adds joins the list of `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, as the correction row on that list states. Delivers H1 row 2 and H3 | the same commands. For the first *Done when* line, the cases of S1 to S4 for the file, and a case that reads the lead of H3 in `skills/implement/orchestration.md` | 8fd637ad |
| 3 | H1 rows 1, 2 and 5; H3 | The rules of the orchestrator's runs on the real path and the drain of the rows move to one file opened before the preflight, the rules on a correction the person gives move to another, and the sentence on the hook's second reading goes. *Scope* items 3, 4 and 9, and for those files items 8, 10 and 11; their `## Removes` rows, the row on the hook's sentence, and the rows on the sentence of step 1 and on the sentence opening "It goes as every commit does". Each citation that phases 1 and 2 left pointing at step 2 for a rule of the runs, the one in `skills/implement/frame-reading.md` among them, names `skills/implement/before-the-preflight.md`. The opening of `skills/implement/orchestration.md` says what the file holds once phases 1 to 3 have moved their parts. Each file it adds joins the list of `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, as the correction row on that list states. Delivers H1 rows 3 and 4, and H2 | the same commands. For the first *Done when* line, the cases of S1 to S5 for those files | |
| 4 | H1 rows 1 to 5; H2 | The rules on a merge of the base and on the pull request body's first part move out of `skills/code-review/orchestration.md` to a file each, the messages that cite the merge's section name its new file, and the changelog gives each file's words and bytes before and after. *Scope* items 6, 7 and 12, and for those files items 8, 10 and 11; their `## Removes` rows; the operations whose `to` names `skills/code-review/merge-of-the-base.md` or `skills/code-review/pr-first-part.md`. The citations in `skills/implement/orchestration.md` and in the files of phases 1 to 3 of what this phase moves name the new files. Each file it adds joins the list of `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, as the correction row on that list states. Delivers H1 rows 6 and 7, and H4 | the same commands. For the first *Done when* line, the cases of S1 to S4 for those files, and the cases of S6. For the second, `bin/agentic pr-body 1797678595-orchestration-md-cut-by-step --records`, run from the worktree once the phase's records are written and read for the figures of H4 | |

## Overlap with the release

Read on 2026-12-19: issue #2034 with `gh issue view 2034`, and its branch
with `git diff --name-only` against the commit above, which lists
`lib/record_history.py`, `tests/lib/test_record_history.py`,
`tests/behaviour/test_every_tracked_file_meets_every_census.py` and that
item's records; issue #2033 with `gh issue view 2033`. Neither item had a
committed frame of `frame/design.md` then. #2033 asks for a reading posted
on two issues and, as the spawn states it, adds a record under
`docs/experiments/` alone, so it changes no file this work changes and no
rule or check this work reads, and it does not meet this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2034 | No file. Its census sweep, `tests/behaviour/test_every_tracked_file_meets_every_census.py`, reads every tracked file, the files this work adds among them | #2034 | `routing.md` *Why this way* has it built first, because each later pull request's broad run runs the suite it shortens. This branch merges the release branch once that item has landed, before its next round, or before its broad run where no round is to follow, so the sweep reads the new files in a round already owed |

## Operational impact

No migration, no new environment variable, no new dependency and no
compatibility break. A session reads the files of the plugin release it has
installed, so the cut reaches a run with the release that carries it. The
work adds no gate, check or hook, changes the decision of none, and puts no
question in front of a person. The refusal of `agentic pr-merge` over a base
whose tip HEAD does not hold, and the chain check's line on a merge that owes
a round, cite `skills/code-review/merge-of-the-base.md` in place of
`skills/code-review/orchestration.md`. This pull request does not carry the
release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-19 | What did the reading of the frame against the issue propose? 1 proposal: 0 agreed, 1 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `111cd3fa6`, before the routing commit. The proposal was that the issue's third *Asked* item decides Q1, so A14 is built; the framer agreed and cut three of the four sentences, keeping the **Review** bullet's sentence as already a citation (A22). | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-19 | Which party builds the work item: `crafter`. | The frame holds four phases, each moving parts of the two files and the citations of them across the tree and verified before the next; `routing.md` was written with `crafter` before its first commit. | `skills/implement/orchestration.md` *Under agentic* |
| 2026-12-19 | Which prefix the pull request's title takes: `perf:`. | The work moves text so that each step opens fewer bytes, and changes no rule an agent follows; the three sentences `## Removes` cuts each keep the citation of the rule they restated. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-19 | Which frame statement this corrects: `frame/design.md` *Scope*, the list of files whose change is a process change, which the frame did not name. `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* lists each file cut from an orchestration file, and each new file of `frame/design.md` H1 joins that list in the phase that adds it: phase 1 added `skills/implement/agentic-route.md` and `skills/implement/frame-reading.md`, and phases 2 to 4 add theirs. `## Rule changes` holds one `change` operation for the list, whose `to` names all seven files. | A gap of the frame the phase 1 crafter filled, named in its hand-back: a file cut from an orchestration file that the list leaves out ends a work item's `changelog.md` with no process row. | `skills/implement/decisions-after-the-frame.md`, whose rule is still `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* at `f2e415a1c` |
| 2026-12-19 | Which frame statement this corrects: `frame/design.md` *Scope*, the text that names each new file, which named no change to the crafter's bar. The opening of `skills/implement/SKILL.md` names `skills/implement/agentic-route.md` among the files the crafter does not open, beside the two orchestration files, so the crafter opens no file it did not open before. | A gap the phase 1 crafter filled: the file-set table of `skills/implement/SKILL.md` *Document layout* cites `skills/implement/agentic-route.md`, and without its name in the bar a crafter would read that citation as a file to open. | the same |
| 2026-12-19 | Which frame statement this corrects: `plan.md` *Alternatives considered* A9, that a moved part keeps its words. In the paragraph `skills/implement/frame-reading.md` holds on a platform, the words "that needs a platform" read "whose platform", so no 15-word run stands in that file and in `skills/implement/orchestration.md` alike; the rule reads as before. | A gap the phase 1 crafter filled: `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the shared run. | the same |
| 2026-12-19 | Which frame statement this corrects: `frame/design.md` `## Removes`, the row on the sentence from "Every work item keeps the records" to "holds them". The sentence after it, whose "owes the two" named what the removed sentence named, reads "owes the broad run and the inspector's cleared inspection". | A gap the phase 1 crafter filled: with the sentence removed, "the two" named nothing. | the same |
| 2026-12-19 | Which frame statement this corrects: `frame/design.md` `## Removes`, its closing paragraph, rewritten in place. Two cases that asserted where a moved section stood assert its new place: `tests/text/test_the_rules_have_one_owner.py`'s reading of the order section ends at *Orchestrator: what needs a person is asked in one batch, before the first edit*, and the case on *A small change* in `tests/behaviour/test_waiver_decided_at_start.py` asserts the file it stands in. | The phase 1 crafter named the closing paragraph as a statement HEAD contradicts: it said the one test narrowed is the one the last row names. | the same |
| 2026-12-19 | Which frame statement this corrects: `plan.md` *Phases* row 2, *Delivers*, rewritten in place. The citations of *Under agentic* and of *The frame is read against the issue at the spawn* inside the paragraphs phase 2 moves already name the files of phase 1, which phase 1 did so that no citation named an old home, so phase 2 owes no such change. | The phase 1 crafter's hand-back named the difference. | the same |
