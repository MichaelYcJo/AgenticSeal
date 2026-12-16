# Design: <work item>

## Grounding

The tree as read at `<commit>`.

| Policy clause | What it fixes for this work |
|---|---|
| <the backticked path, then the heading in italics, and no line number> | <the *Scope* edge, the decision or the phase's order of this work that stands on the clause, as `skills/implement/framing.md` *Order of work* step 4 states> |

<each fact a *Scope* edge, a decision or a phase's order stands on, labelled executed or read, with the command or the file that gave it; each structural assumption of the plan is such a fact and a row of its own, as `skills/implement/framing.md` *Order of work* step 4 states; an account of the code as it stands is no such fact>

## Scope

<what is in, and what is out with why, citing by its row of *User scenarios & acceptance* each result a person or another program sees rather than stating it again. What a frame states, what it leaves to the build and where each fact stands once are `agents/framer.md` *A frame states the plan and leaves the code to the build*'s>

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| <a short name> | <a result a person or another program sees, the cases of failure, concurrent runs, interruption and older builds among them> | <the case or the reader that holds it> |

## User flow

<one sentence saying the work changes no flow a user follows; otherwise prose naming the user, the flow the work changes, and that the work owes `user-flow.md`>

## Data & interfaces

<each handover, as `agents/framer.md` *A frame states the plan and leaves the code to the build* names one, a row stating it exactly and who reads it. A handover's number is `H<n>`, `<n>` counted from 1 in the order of the rows, and a phase's `Stands on` and *Delivers* cells and every other place cite it in that spelling. Where the work has none, one line saying so in place of the table>

| # | Handover | Read by |
|---|---|---|
| H1 | <the handover, stated exactly> | <the later phase, the program or the person that reads it> |

## Rule changes

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| <a copy, a reader, a rule sentence, a test pin> | <the backticked path, then the heading in italics, or `path#unit` for a unit of code> | <the file or record that now owns it, or why nothing needs to> |

Framed <date> by <who>, before the build.
