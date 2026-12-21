# Design: <work item>

The tree as read at `<commit>`.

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

<one row for each rule the work adds, changes or removes, in the form `skills/settle/rule-changes.md` *Rule changes* gives. A work that changes no rule writes one sentence saying so in place of the table>

| Rule | Document |
|---|---|
| <the decision in one sentence, with no text of the document> | <the backticked path of the document, then the heading the build writes it into in italics> |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| <a copy, a reader, a rule sentence, a test pin> | <the backticked path, then the heading in italics, or `path#unit` for a unit of code> | <the file or record that now owns it, or why nothing needs to> |

Framed <date> by <who>, before the build.
