# Design: 1797857753-absence-pins-become-presences

The tree as read at `49dd3153a`.

## Scope

1. **Each of the fourteen is judged at the tree, one by one.** The fourteen are the added lines of `git diff 671b0812e c17c5f702 -- tests` that hold ` not in ` or `assert not `: ten in `tests/behaviour/test_the_inspector_inspects.py`, one each in `tests/behaviour/test_waiver_decided_at_start.py`, `tests/evals/test_rule_cases.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/text/test_review_axes.py`. Each is found at the tree by its text, since later work may have moved or rewritten it, and judged against the row of `docs/running/what-a-script-gates.md` *The checks* on the cases that read prose: an absence is a fact a reader acts on only where a rule of that text itself forbids the text there.
2. **The three outcomes.** Where a rule of the text forbids what the assertion's absence holds, the assertion stays, and the record names the rule. Where the case already pins the replacing sentence's presence, the absence line goes. Where the absence is the only fact the case pins, the case pins the replacement's presence, or goes where the replacement is already pinned by another case, which the record names.
3. **Nothing else.** An absence assertion outside the fourteen is not this work's; the build names any it meets that takes the same judgment, as a candidate for a later issue, and edits none.

Out: the texts the cases read. No sentence of `agents/`, `skills/` or `docs/` changes.

## User scenarios & acceptance *(mandatory)*

- **S1.** After the build, each of the fourteen stands, goes, or is replaced by a presence, as *Scope* item 2 gives, and `trail/phases/phase-1.md` names, for each, its outcome and the rule or the presence that carries its fact.
- **S2.** Each fact the replaced sentences carried stays pinned as a presence: each presence the build adds or relies on is seen red with its sentence deleted, with `agentic mutate` over the text it reads.

## User flow

No flow changes: the change is to test cases.

## Data & interfaces

No interface changes: only this repository's suite runs the cases.

## Rule changes

The work changes no rule: it brings fourteen cases to the rule `docs/running/what-a-script-gates.md` already states.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| each absence assertion that no rule of its text forbids | the fourteen of *Scope* item 1 | the presence of the replacing sentence, pinned in the same case or named in another, as *Scope* item 2 gives |

Framed 2026-12-21 by the orchestrator, before the build.
