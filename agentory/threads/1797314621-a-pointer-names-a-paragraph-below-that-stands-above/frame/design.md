# Design: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

## Grounding

The tree as read at `16eade50`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/agent-contract/SKILL.md` *19 A change rewrites the text it amends in place, and writes nothing that goes stale* | The sentence is rewritten in place, and the pointer names the paragraph by its opening words, which stay true wherever the two paragraphs move, rather than by a direction alone. |
| `skills/agent-contract/SKILL.md` *12 A defect belongs to a class, so enumerate the class* | The other pointers by direction in the same file are read for the same defect, as Scope item 2 states. |

- read: `templates/setup/config.md` *What the gate reads when a test fails*, the sentence on a second run that counts no stopped session ends "which the paragraph below on a recorded run states", and the paragraph it means opens **A run that failed only in files that fail at the base is recorded, and passes the gate's exit.** and stands above that sentence in the same section.
- executed: `grep -n -E -i '(paragraph|section|table|sentence)s? (below|above)|(below|above) (on|opening)' templates/setup/config.md` printed four lines. Besides the sentence of Scope item 1, the line under *Mode* points to the example above it, the line under *What is refused, and what stays allowed* points to the table below it, and the line in *What the gate reads when a test fails* that reads `new` "as the table below" points to the table of words that stands below it; each was read and points the right way.

## Scope

1. The sentence of `templates/setup/config.md` *What the gate reads when a test fails* that ends "which the paragraph below on a recorded run states" points to the paragraph above it, named by its opening words **A run that failed only in files that fail at the base is recorded** (S1).
2. Every other pointer by direction in `templates/setup/config.md` is read for the same defect at the build, by the command of *Grounding* or one that lists more, and a wrong one is corrected in the same commit. Pointers in other files are out: #1999 names this file's sentence, and no other file was found to hold the defect.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the pointer leads to the paragraph | Given a reader of the sentence on a second run that counts no stopped session, when they follow its pointer, then the paragraph it names stands where the pointer says and opens with the words it gives. | the build reads the section at HEAD and quotes the pointer and the paragraph's first line in its phase record; the review round reads it |

## Data & interfaces

The work has no handover.

## Rule changes

- nothing
  why: the work corrects where one sentence of `templates/setup/config.md` points, a template outside the policy root `docs/`, and the rule both paragraphs state does not change.

## Removes

- nothing
  why: no case, check or rule sentence is removed; the sentence keeps every condition it states and only its pointer changes.

Framed 2026-12-15 by the session, before the build.
