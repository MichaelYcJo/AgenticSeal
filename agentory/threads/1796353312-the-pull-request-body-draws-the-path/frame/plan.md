# Implementation Plan: the pull request body draws the path its work item took (#1805)

## Technical context

The tree as read at `0c8d802ce`.

The plan builds on no file of the tree, because it builds nothing. The files the decision was judged against are `skills/code-review/scripts/pr_body.py`, whose module docstring states what the body holds and how `--check` compares it; `lib/screenshots.py`, the one section of the body that no record holds; `lib/fields.py`, the grammar of a round record's blocks; `skills/implement/fold-and-reframe.md`; `docs/running/the-run.md` *The run*; and `skills/verify/orchestration.md` *Measure the run, and feed the flow log*. What each showed is `frame/design.md` *Grounding*, rows G1 to G7.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Build nothing, and close #1805 as not planned with the finding in one comment (`frame/design.md` *Scope* items 1 and 2). | A person who merges in a repository the frame could not read does act on a run's path, and the close leaves that person opening the fold's copy, the pull request's commit list or the run's reading, as today. `frame/questions.md` Q1 is where that person's answer reopens the work. | chosen: the issue makes the build wait on an act the diagram changes for the person who merges, and the frame finds none. The round facts of the path stand in the body already, behind the same one click the owner's comment gives the diagram (G1). The pull request keeps the whole path as its commit list and keeps the records at its head, after the squash and the settle (G2). The run's reading tells the path with its cause on the pull request and in the release's note, and it was first posted after the issue was written (G3). In this repository the merge of a work item's pull request is delegated, so no person's reading of the body stands before it (G5), and the acts taken on a path are the orchestrator's during the run and the settle's after it, each from the records (G6). The one part of the path that a pull request shows nowhere as a form, the folds, cannot be drawn exactly (G4). |
| A2. The issue's proposal without the folds: `agentic pr-body` composes one collapsed section holding a Mermaid flowchart of the phases, the rounds with their findings by severity, the close blocks' commits, the `regression:`, `reopens:` and `recurs:` edges, and the `Reframed` lines, each read through the readers the copy already uses. | The section restates in one body what the copy below it holds line for line (G1), so each round fact stands twice. It draws none of the four folds of the issue's own example, since a decision's fold writes no `Reframed` line (G4). Every body of every repository gains the section, a work item with no round among them, so a pull request whose gate record names an earlier release fails the body arm until its gate is run again (G7). The section competes with the records' copy for GitHub's length limit, and the command that today composes no line but fixed ones and the screenshots' links gains a second composed part. Nothing goes in return. | rejected |
| A3. A2, with each fold drawn from git's history: a commit that changes the frame's files after the frame's own commit, or a commit whose subject says `fold`. | The path rules either miss a fold or draw a *Status* cell, a judgment row and a reflow as folds, as #1806's history shows (G4). The subject's word is a list of spellings, which `skills/core/SKILL.md` *The rule a mechanism is kept against* gives to no script, and a subject's text placed in a node's label is record text that the diagram's grammar then has to survive. | rejected |
| A4. A2, with each fold drawn from the rows of `frame/plan.md` *Judgments of the run*. | The rows are text. Telling a fold's row from a row for a regression's route or a prefix needs a reading of what the row means. | rejected: `docs/running/the-run.md` *The run* records that a script reading these rows was weighed and set aside in #1639, for the same cause. |
| A5. A new form for a fold, such as a line under the frame's mark for each fold, which the diagram then reads. | Each fold gains a line to write and a check to hold it, in every frame in flight, for a diagram that A2's row already fails. | rejected: the issue asks for no new record field, and the form would have no other reader. |
| A6. No section in the body. A command prints the drawing for a work item and writes nothing, as the last sentence of the owner's comment of 2026-12-03 describes, for a run in flight. | The reader of a run in flight is the orchestrator, which opens the round records themselves and weighs the `regression:` and `recurs:` lines there (G6). #1829 gives the one act on a finding chain a rule of its own. A person who watches a run reads the same records, or the pull request's commit list once it is open (G2). The command would be kept with no act on record for it. | rejected |
| A7. A fixed line above the fold with counts: the rounds, and the findings that carry a `regression:` or a `recurs:` line. | The body would compose a count, which `agentic pr-body` composes of nothing today, and the run's table already gives these rows a home in the run's comment (`skills/verify/orchestration.md` *Measure the run, and feed the flow log*). The line changes every body, as A2 does (G7). | rejected |
| A8. Replace the copy of the round records with the diagram: the body draws the rounds and no longer copies their blocks. This is the alternative that replaces the structure A1 keeps. | The reader loses each finding's heading and its close block's `answer:`, which say what was found and what the fix did. A diagram's node says only that a finding stood. The inspector reads the body's copy against the records, and a drawing gives it nothing to read line by line. | rejected. A1 keeps the copy on the premise that the copy already holds each line the diagram would draw, which G1 checked in #1806's body. |

No choice is left to the build.

## Phases

The plan has no phase. Nothing is built (A1), so no crafter is spawned for this frame and no `trail/phases/` record is written. The close of the issue is `frame/design.md` *Scope* item 2 and its scenario S2, and what holds that nothing was built is its scenario S1.

## Overlap with the release

The spawn names #1829, #1830 and #1831. Read on 2026-12-04, the branch of #1829 at `574768d27` and the branch of #1830 at `8e75883d5` each held their work item's `routing.md` alone, and #1831 had no branch on the remote. None of them meets this work, which changes no file outside its own directory. #1829 is cited in `frame/design.md` G6 as a ground and not as an overlap.

## Operational impact

None. The work changes no file outside its own directory: no migration, no environment variable, no dependency and no compatibility break. It adds no mechanism, so `CONTRIBUTING.md` *What a change to a gate must carry* asks nothing of it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
