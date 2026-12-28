# Design: <work item>

The tree as read at `<commit>`.

## Scope

<what is in, and what is out with why, citing by its row of *User scenarios & acceptance* each result a person or another program sees rather than stating it again. What a frame states, what it leaves to the build and where each fact stands once are `agents/framer.md` *A frame states the plan and leaves the code to the build*'s. A case the frame leaves out stands in the table of *Cases left out* below and in no other item of *Scope*>

### Cases left out

| The issue's words | Case left out | What the base gives in it, and what shows it | What the tree gives in it once the work is built | Why it is left out | What handling it would take | Decision |
|---|---|---|---|---|---|---|
| <one row for each case the frame leaves out. A case is an input, a state, an order of two events, or one of several members the change handles together. The frame leaves it out where the issue's words cover it, or the harm the issue describes can come in it, and the built work does not give there what the issue asks, whether the frame does so on purpose or a row of *User scenarios & acceptance* says less than the issue. The first cell quotes the issue. The third says what a person or another program gets at the base, the commit named under the title, after the same events as the fourth cell states, then what shows it: the command that ran them there with what it gave, or the file and the quoted line. For a case in what the work first adds, it says what they get at the base instead, with what shows that. A third cell that cannot be shown says so and why. The fourth says what a person or another program gets once the work is built, so that a reader sees whether the harm comes, from a read of the tree or a probe. The fifth gives a reason that holds for this work: a reason taken from an earlier work item is checked against this one first. The sixth names what handling the case would add: the units, the calls to another program, the states and the cases. The seventh reads `open` until the orchestrator decides the row, as `skills/implement/frame-reading.md` *Each case left out is decided before the build* states. A case listed here stands in no other item of *Scope*. The finding round runs each row, as `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it* states. Where the frame leaves out no such case, one sentence saying so stands in place of the table> | <the case> | <what the base gives, and what shows it> | <what a person or another program gets> | <the reason> | <what handling it would add> | `open` |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| <a short name> | <a result a person or another program sees, the cases of failure, concurrent runs, interruption and older builds among them> | <the case or the reader that holds it; and, where the row says, by "as today" or other words, that what stands after a failure, an interruption or a race stays as it was, `at the base:` and what `skills/implement/framing.md` *A result that a later act brings is stated with the state in which that act does not come* asks for> |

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

## Statements of a rewritten fact

<one block for each rewritten fact, which is a fact of the tree that a *Scope* item, a handover, a `## Rule changes` row or a `## Removes` row changes, moves or removes. Each block opens with a `### R<n>` heading, `<n>` counted from 1 in the order of the headings, and a phase's *Delivers* cell and every other place cite the fact in that spelling. Under the heading stand, in this order, the line naming what changes the fact, the fenced search and the table. A row's *Statement* cell names one statement the search printed, the one the changing item writes among them: its backticked path, then the heading it stands under in italics where the file has headings, then the sentence's opening words in quotes. Its *The build* cell opens with one of three words: `rewritten`; `removed`, followed by the coordinate of its `## Removes` row; or `stands`, followed by why the statement holds once the work leaves the fact as it does. Where the search printed no statement but the one the changing item writes, the line `The search printed no other statement.` stands in place of the table. Where the work rewrites no fact, the section holds the no-change block of `skills/settle/rule-changes.md` *The no-change block* alone>

### R1 <what the fact is about>

<the *Scope* item, handover or row that changes the fact, in one line>

```
<each search command as it ran from the repository's top at the commit this file names>
```

| Statement | The build |
|---|---|
| <the backticked path, then the heading in italics, then the opening words in quotes> | <`rewritten`, or `removed` or `stands` with what follows it> |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| <a copy, a reader, a rule sentence, a test pin> | <the backticked path, then the heading in italics, or `path#unit` for a unit of code> | <the file or record that now owns it, or why nothing needs to> |

Framed <date> by <who>, before the build.
