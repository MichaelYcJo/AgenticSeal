# Design: 1795946401-routing-for-a-persons-eye

## Grounding

The tree as read at `03c98e14`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **`direct` is weighed on four signals** | the signals `direct` is weighed on, none of which is who decides the work is done or what a wrong result costs |
| `skills/implement/orchestration.md` *Under agentic*, the *Review* and *Automation* bullets | `straight to the PR` where the inspector's single reading is enough; `Automation` `no` where the item waits on a decision only a person can make that the build has to reveal first |
| `skills/core/SKILL.md` *The first value*, the paragraph opening **Asking a person is the most expensive step** | a design that stops to ask a person argues why its question is worth the cost; for taste, the person's look is the only reading that converges |

G1: the issue's three grounds are written where the orchestrator weighs `direct` and the rows, as two signals added to the list and one paragraph after it. The first two grounds, who decides the work is done and what a wrong result costs, are signals of the same kind as the four, so they join the list. The paragraph says what the signals decide for work whose done is a person's eye: `direct` with the person's look as the step that ends it, or, where a work item is needed, `Automation` `no` and no round for the taste. The third ground, small, specified and tested, closes the paragraph as the case for `straight to the PR`.

## Scope

In:

1. `skills/implement/orchestration.md` *Under agentic*: the list of signals gains who decides the work is done and what a wrong result costs, and a paragraph follows it on work whose done is a person's eye.
2. The work item's `changelog.md`.

Out: question 1's description in `skills/implement/routing-question.md` and the README's summary of `agentic`, which name a two-line fix as an example of what `direct` takes and state no list of the signals.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given an issue whose done is how a landing page reads, under `agentic`, when the orchestrator weighs the route, then *Under agentic* gives it grounds for `direct` with the person's look, or a work item with `Automation` `no` and no round for the taste | read: the inspector reads the paragraph against #1688's *Done when* |

## Data & interfaces

None.

## Rule changes

- nothing
  why: `skills/implement/orchestration.md` is the skill's supporting file, not the policy root, and the change adds grounds the orchestrator weighs there

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change adds two signals and one paragraph |

Framed 2026-11-29 by the session, before the build.
