# Implementation Plan: 1797904837-the-deferred-last-phase-names-its-writer

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Where the orchestrator defers the last rows of *Phases* after the phase before them closed, the orchestrator, as the builder, writes `changelog.md`, its `### Process changes` table and the version's move, before the two reads it already makes then (`frame/design.md` *Scope* item 1) | The orchestrator writes the fragment from the closed phases' commits and records, not from building them, so it can say less than a crafter would, or say something of a deferred row. Its own first read takes the fragment against HEAD, a round reads it, and the inspector reads it against HEAD and the issue, so a sentence HEAD contradicts is caught before the pull request | chosen: the orchestrator is the party at that moment, since it defers the rows and makes both reads as the builder (`frame/grounding.md` F3). It writes the fragment wherever the session builds, so the act is one it already takes. A crafter spawned for the fragment alone is a row of `frame/grounding.md` *Alternatives dropped* |
| A2. The one sentence stands in `skills/implement/sentences-against-the-code.md`, in the paragraph that gives the orchestrator the reads in the deferred case, and `docs/layout/the-record-layout.md` cites it (*Scope* items 1 and 2) | A reader of the policy alone meets a citation for one case and opens a skill to learn its writer | chosen: the orchestrator opens that file at the step it defers the rows (F3), so the writer, the order before the reads and the moment stand where it acts. The policy's list stays whole by its citation. The home in the policy is a row of *Alternatives dropped* |
| A3. `skills/implement/orchestration.md`'s sentence on the version's move keeps the party's role and the commit, and its list of two parties gives way to a citation of the policy's list (*Scope* item 4, `## Removes`) | The orchestrator, reading *What the answer writes*, opens `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* to learn who the party is | chosen: the list was a copy of the policy's (F2), and a copy is what left this case unnamed in two places at once. A third list beside the two is a row of *Alternatives dropped* |
| A4. The structure stays: a crafter's writes at the build's close follow from the phase's place in *Phases* as the rows stand at its spawn | A deferral after a phase closed leaves that phase's crafter with no fragment to write, which is the case this issue names | chosen: the premise that keeps it is that the plan's last phase holds what the build ships, and F1 shows the crafter writes the fragment from that phase in every case but this one. The edge takes one sentence (A1). Replacing the structure, with the orchestrator writing every fragment, is a row of *Alternatives dropped* |
| A5. *Scope* item 3: the reason clause of *A commit after the build brings its changelog fragment along* cites the list of *A change writes fragments, never a shared file*, or names no writer | Neither breaks: each leaves the list of *Scope* item 2 as the only place that names the writer | left to the build: no other person, program or later phase reads the clause for a writer, so either way leaves the tree with one list |
| A6. A further place outside the policy root that states the fragment's writer and that the search of `frame/grounding.md` F5 did not print | A place left naming the last phase's crafter alone where a crafter builds is two sentences of the tree saying different things | left to the build: the proofer of the round and the inspector stand on what the build takes, and read it in `trail/phases/phase-1.md` under `## What this phase found`, in the account of the search that `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed* asks of the plan's last phase. A further place in a document of the policy root is not left: it reaches the frame as a gap |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The texts name who writes the changelog fragment, its process table and the version's move when the orchestrator hands the last phases to an issue after the phase before them closed, and every other statement of that writer agrees with it. `frame/design.md` *Scope* items 1 to 5 and both rows of `## Rule changes`; no handover | `bin/test <each test file the phase changed> -q`, the suite's command for one module (`CONTRIBUTING.md` *Running the checks*), and the command of the `Fast checks` key. The promise is the issue's *Done when* item 1, a statement of files of the tree, so its run on the real path is the cases of *Scope* item 5, each reading `skills/implement/sentences-against-the-code.md`, `docs/layout/the-record-layout.md`, `skills/implement/orchestration.md` or `skills/code-review/orchestration.md` in the tree, with no copy, each seen red with the sentence it pins deleted | |

## Overlap with the release

The release's other open work item is #2101, which the spawn names. As read on 2026-12-22, its branch held its `routing.md` alone and no frame (`frame/grounding.md` F7). Its issue changes how a crafter fills the Status cell of `frame/plan.md` *Phases* at a phase's close, and none of the files *Scope* items 1 to 4 name is a file that issue names. So none meets this work as the issue reads. Where #2101's frame comes to change `skills/implement/sentences-against-the-code.md`, `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* or *A commit after the build brings its changelog fragment along*, or `skills/implement/orchestration.md` *What the answer writes*, the two meet, and the orchestrator orders them as `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in* states.

## Operational impact

None. This pull request carries no version move. Where the orchestrator gives the release's move to this work item, it writes the move into this section as `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* states.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
