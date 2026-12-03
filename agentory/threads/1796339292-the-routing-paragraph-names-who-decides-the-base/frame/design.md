# Design: the routing paragraph names who decides the base

## Grounding

The tree as read at `8531f383c`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* | A sentence an agent acts on names the party that acts, so the opening sentence names the orchestrator (*Scope* item 1) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | Asking a person is the most expensive step, so the sentence says the base is not put to the person (*Scope* item 1) |

- **G1** (read, `skills/implement/orchestration.md` *Orchestrator: how the work is routed*). The paragraph opens "**Which branch the pull request lands on is decided with the routing question.**", which names no party; its later sentences give the choice to the orchestrator: "The release branch is the default. … the orchestrator takes `main` when …".
- **G2** (read, `skills/implement/routing-question.md`). No question of the batch asks the base: question 1 asks the mode, question 2 the boxes, and question 3 the merge, and question 3 is put only where the pull requests go into a branch other than the default branch, a fact the orchestrator already holds when it puts the batch.
- **G3** (executed, `git grep -n -i 'decided with the routing question\|which branch the pull request lands on'` outside `agentory/threads` at `8531f383c`). The paragraph's opening words are cited once, by step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, and no case or document under `docs/` states them.

## Scope

In:

1. The paragraph's opening sentence names the orchestrator as the party that decides the base, from the release branch the work item stands in, as the issue's *Done when* asks, or from the default branch where the repository keeps no release branch or a case the paragraph states takes `main`, and says the base is not put to the person (S1).
2. Step 1 of *Orchestrator: the order inside a ticket* cites the paragraph by its new opening words (S2).

Out:

- The paragraph's later sentences: they already give the choice to the orchestrator (G1).
- Owlery's chain command (MichaelYcJo/owlery#220): the issue names it as the reading that prompted this, and it changes nothing here.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a session that reads the paragraph's first sentence alone, when it starts a request, then the sentence tells it the orchestrator decides the base and the person is not asked it | the round reads the sentence against G1 and G2 |
| S2 | Given step 1 of *Orchestrator: the order inside a ticket*, when an orchestrator follows its citation, then the cited opening words are the paragraph's | `git grep -n -F 'The orchestrator decides'` over `skills/implement/orchestration.md` prints the paragraph's line and the citation's |

## Data & interfaces

No handover: the change is one sentence and its one citation.

## Rule changes

- nothing
  why: no document under `docs/` states who decides the base (G3), and the sentence states what the paragraph's later sentences already give the orchestrator.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the sentence "Which branch the pull request lands on is decided with the routing question." | `skills/implement/orchestration.md` *Orchestrator: how the work is routed* | the new opening sentence (*Scope* item 1) |

Framed 2026-12-04 by the session, before the build.
