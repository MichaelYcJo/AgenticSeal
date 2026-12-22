# Design: the deferred last phase names its writer

The tree as read at `884ccd5a0`.

## Scope

A crafter writes the work item's `changelog.md`, its `### Process changes` table and the version's move only in the plan's last phase, and the plan's last phase is fixed by the rows of `frame/plan.md` *Phases* as they stand when the crafter is spawned. Where the orchestrator defers the last rows to an issue after the phase before them closed, no phase that ran was the last when its crafter was spawned, so no crafter wrote the fragment, and no sentence of the tree names who writes it then (`frame/grounding.md` F1 and F2). The tree already gives the orchestrator the two reads of that moment (F3). This work gives it the fragment, its table and the version's move too, and has every other statement of the fragment's writer agree.

In:

1. **The one sentence.** `skills/implement/sentences-against-the-code.md`, the paragraph opening "Where the orchestrator defers the last rows of *Phases* after the phase before them closed", gains the sentence that names the writer in that case. The orchestrator, as the builder, writes `changelog.md` before the two reads, so that the first read takes the fragment as the working tree holds it. It writes the `### Process changes` table with the fragment where `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* asks for one. It makes the version's move in the commit that adds the fragment, or, where the branch already holds a committed fragment without the move, in the commit that rewrites it, where `frame/plan.md` *Operational impact* names one. The moment is the paragraph's own: before the round that reads them, or, where no round runs, before the preflight. The sentence also says that the orchestrator writes these as the builder that closes the build, so the commit that adds the fragment is the build's and no commit after it. That keeps `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **Two commits after the build are the orchestrator's, not the crafter's**, true as it stands, and that paragraph gains no clause. The results are rows *Deferred after a closed phase*, *What the fragment states*, *A fragment already stands* and *Interrupted or older* of *User scenarios & acceptance*.
2. **The policy's list of writers.** `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, the sentence opening "The party that writes the fragment writes the table with it", keeps its two cases, the last phase's crafter and the orchestrator where the session builds. It adds the deferred case by citing item 1's paragraph, and it restates nothing that paragraph states. The result is row *Every statement agrees*.
3. **The policy's reason clause.** `docs/layout/the-record-layout.md` *A commit after the build brings its changelog fragment along*, the sentence "The build's last phase writes the fragment", names no party of its own. It names the writer by citing item 2's sentence, or names none. The result is row *Every statement agrees*.
4. **The version's move.** `skills/implement/orchestration.md` *Orchestrator: how the work is routed*, *What the answer writes*, the paragraph opening **The orchestrator decides which branch the pull request lands on**: its sentence opening "The party that writes that work item's changelog entry moves it" keeps the party's role, and names the commit that carries the move by citing item 1's paragraph for the deferred case, where it is the commit that rewrites a fragment already standing. Its list of two parties, the last phase's crafter and the orchestrator, gives way to a citation of item 2's sentence (`## Removes`). The result is row *Every statement agrees*.
5. **The cases.** A case reads each of items 1 to 4 in the tree and holds what its row of *User scenarios & acceptance* asks of the text.

Out:

- Who makes the two reads where the last rows are deferred. #2090 settled it: the orchestrator, as the builder (F3). This work adds to that paragraph and changes none of its reads.
- The crafter's own writes, `agents/crafter.md` *Job* and step 6 of its *Order of work*. They hold as they stand: a crafter spawned for a phase that a later row follows writes no fragment, and this work keeps that (F5).
- What the orchestrator writes into the frame when it defers rows: the Status cell `deferred #N`, and the phase *Operational impact* names as the carrier of a version move. `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* governs that rewrite (F5). #2101 changes how a crafter writes a Status cell.
- A check that refuses a judged work item with no fragment. The issue says the preflight's records arm refuses one, and it does not (F4). The issue's *Done when* asks for a sentence, and a refusal would be a mechanism no catch record asks for.
- The uncommitted work of a phase that stopped mid-build and was then deferred. What happens to its code is not this issue's. The fragment rule is the same for it, since that phase is one of the deferred rows.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| Deferred after a closed phase | Given a work item whose `routing.md` answers `Implementation` with `crafter`, whose phase before the last rows closed while a later row followed it at its spawn, and whose orchestrator then defers the last rows to an issue; when the orchestrator reaches the round that reads the build, or the preflight where no round runs; then the text names the orchestrator as the writer of `changelog.md`, of its `### Process changes` table where `docs/layout/the-record-layout.md` asks for one, and of the version's move in the commit that adds or rewrites the fragment where `frame/plan.md` *Operational impact* names one, and it orders the fragment before the two reads | a case reading `skills/implement/sentences-against-the-code.md` in the tree |
| What the fragment states | Given the same case; then the text has the fragment state what the phases that closed ship, and nothing of the deferred rows | the same case |
| A fragment already stands | Given the same case, where the working tree or the branch already holds a `changelog.md`, as an older build or a stopped phase can leave one; then the orchestrator rewrites that file in place to what the closed phases ship | the same case |
| Interrupted or older | Given an orchestrator that stops after it defers the rows and before it writes the fragment, or a work item that deferred its last rows under a release before this one and holds no fragment; when the run resumes; then the fragment is still owed at the paragraph's moment, before the round that reads the build or, where no round runs, before the preflight | the same case, which reads the moment in the paragraph |
| Every statement agrees | Given the tree after the change; then `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, its *A commit after the build brings its changelog fragment along*, and `skills/implement/orchestration.md` *What the answer writes* name, for the deferred case, only the writer item 1's paragraph names, each by citing it or the sentence of *Scope* item 2, and none names the last phase's crafter as the only writer where a crafter builds. `skills/code-review/orchestration.md`, the paragraph opening **Two commits after the build are the orchestrator's, not the crafter's**, still names the two commits it names, and item 1's sentence places the deferral's fragment as the build's close, so the two do not contradict each other | cases reading each of the three places in the tree, and a case reading that paragraph beside item 1's sentence in the tree |
| The last phase and the session, unchanged | Given a crafter spawned for the plan's last phase, or a work item whose `routing.md` answers `Implementation` with `the session`; then the writer is the last phase's crafter, or the orchestrator, as before | the existing case of `tests/text/test_a_change_reads_its_sentences_against_the_code.py` that reads `agents/crafter.md` step 6, and the case that reads *Scope* item 2's sentence |

## User flow

The work changes no flow a user follows: the person answers the same batch and meets the same pull request, and only who writes one record in one case changes.

## Data & interfaces

The work has no handover: its one phase writes sentences that the orchestrator and the builder read, and no format, field or grammar that a later phase or a program reads.

## Rule changes

| Rule | Document |
|---|---|
| Where the orchestrator defers the last rows of `frame/plan.md` *Phases* after the phase before them closed, the party that writes the fragment and its process table is the one `skills/implement/sentences-against-the-code.md` names for that case, cited and not restated | `docs/layout/the-record-layout.md`, the heading *A change writes fragments, never a shared file* |
| The reason a later commit brings the fragment along names the fragment's writer only through the list of *A change writes fragments, never a shared file*, so the clause no longer names the build's last phase as the writer | `docs/layout/the-record-layout.md`, the heading *A commit after the build brings its changelog fragment along* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The list of the two parties that write the changelog entry, in the sentence opening "The party that writes that work item's changelog entry moves it" | `skills/implement/orchestration.md` *Orchestrator: how the work is routed*, *What the answer writes* | `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, whose sentence names the writer in every case, the deferred one among them (*Scope* items 2 and 4) |

Framed 2026-12-22 by framer, before the build.
