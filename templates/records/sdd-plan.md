# Implementation Plan: <work item>

## Technical context

The tree as read at `<commit>`.

<the files the work builds on, each as its backticked path with the heading in italics where it has one, and no line number, and for each structural assumption the plan makes about one, the *Grounding* row of `frame/design.md` that shows it, cited and not restated. The failure scenario of each approach stands in its row of *Alternatives considered*>

## Alternatives considered

<one row for each decision the build does not take again, each alternative dropped, and each choice left to the build, as `agents/framer.md` *A frame states the plan and leaves the code to the build* names them. A *Verdict* cell opens with one of three words, in lower case: `chosen` for a decision, followed by its reason; `rejected` for an alternative dropped; `left to the build` for a choice or a fact the build takes, followed by one of two grounds, as that section gives them: why no other person, program or later phase breaks on either way; or the reader that stands on what the build takes, and the record where it reads it, which is the phase record `trail/phases/phase-N.md` under `## What this phase found`. The reader is one that section names, never another program or a person outside the run. Where the frame leaves no choice to the build, the line `No choice is left to the build.` stands under the table>

| Approach | Failure scenario | Verdict |
|---|---|---|
| | | |

## Phases

<one row per phase, each a vertical slice, in the order the phases wait for each other. *Stands on* cites each handover of an earlier phase that the phase builds on, by its number in the design's *Data & interfaces*, or reads `nothing`. *Delivers* opens with what the slice is, in words a person who has not opened the design reads, because `agentic path` and the pull request body copy the cell as the phase's step; then it cites the design's *Scope* items by number, and the handovers the phase delivers by number. *Verified by* names the command of each suite the phase's change can fall in, and for each promise the phase delivers, a *Done when* item of the issue or, where it lists none, a row of the design's *User scenarios & acceptance*, one run on the real path with no stand-in: for a promise that a file of the tree states, a case reading that file in the tree and no copy of it, and for what a party or a program does under that file, a run that starts it. Where that run spawns an agent or needs a platform the build's machine lacks, the cell says which, and the orchestrator takes it, as `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* states. Where a later act first applies the promise, which is an act that runs only after the pull request merges, the cell names the reading that holds the rule before the merge, that act and the party that takes it, as the same paragraph states>

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | | | | |

## Overlap with the release

<each other open work item of the release that this work meets, as the spawn names them and as the issue orders this work against them, and as their frames stand where committed. What another item has branched, framed or merged is stated with the date it was read at, as contract rule 19 states, and a commit is named beside the date only as the item **A commit the work item's own branch does not hold.** of `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words* allows; the *Merges first* cell is this work's conclusion and carries no date. When two items meet is defined once, in `skills/implement/framing.md` *Order of work* step 2. A row names the file and the section both change, or the rule or check and what of the other's change it reads; the item that merges first, by its issue number; and why that order costs less. Where none meets, one sentence naming the items read and saying none meets this work; where neither the spawn nor the issue names one, one sentence saying so>

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| | | | |

## Operational impact

<migrations, new environment variables, new dependencies and compatibility breaks a deployer must not miss; where this pull request carries the release's version move, that it does, the phase whose commit adding `changelog.md` carries it, and the file or the command that phase reads the version from, with a version number stated only of a named moment, as contract rule 19 states; what the repository's contribution guide and its pull request template ask a pull request to state, where no other record `agentic pr-body` copies holds it; `agentic pr-body` copies the section whole into the body, above the fold>

## Judgments of the run

<the orchestrator's row for each judgment it makes in the run: each reading of the frame at the spawn, one that proposed nothing among them, and each defect found after the spawn whose cause is a frame that departs from the issue, as `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* gives both rows their cells; a round spawned past the default or the run ended, a regression's route, a leftover's home, a decision made after the frame is committed, as a correction row whose `Judgment` cell opens with "Which frame statement this corrects:", spelt so, in the form `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* gives it, the orchestrator's answer to a question that arose after the batch, as the paragraph opening **After the batch, no question for the person holds an `agentic` run** of `skills/implement/agentic-route.md` *Under agentic* gives it, why the pull request title takes its prefix, which `agentic pr-body` quotes from the one row whose `Judgment` cell opens with "Which prefix the pull request's title takes:", spelt so, a correction the person gave that holds for the runs after this one, as a row whose `Judgment` cell opens with "Which correction the person gave holds for the next run:", spelt so, in the form `skills/implement/kept-corrections.md` *Orchestrator: a correction the person gives is kept* gives, the stop at a chain of findings' third finding, as a row whose `Judgment` cell opens with "Which chain of findings stops the fixes:", spelt so, and holds that finding as `` `round-<N>#<n>` ``, and the round a new design starts the chain's count again at, as a row whose `Judgment` cell opens with "Which round starts the chain's count again:", spelt so, and holds that round as `` `round-<N>` ``, both of which `agentic close` reads, as `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* gives them; the `Judgment` cell names the question the judgment answers, then its answer, as "Which prefix the pull request's title takes: `fix:`." does, in every row, since `pr.md` may quote any of them; the grounds in one or two sentences, and the document judged against as its backticked path and italic heading>

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
