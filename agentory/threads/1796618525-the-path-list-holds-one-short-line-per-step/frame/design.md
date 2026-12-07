# Design: the path list holds one short line per step (#1873)

## Grounding

The tree as read at `0f789d149`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/forms/the-inspection.md` *The inspection*, the paragraph opening **Where a work item holds a round record, its body draws the path the work item took** | The list under the drawing holds what each step's record says "whole and as the record spells it", and a change of the frame "copies whole each handover, question, scenario and phase it changed" (#1842, #1852). This work reverses those two clauses, so `## Rule changes` items 1 and 2 rewrite them and *Scope* item 11 keeps the document out of the diff |
| `docs/running/what-a-script-gates.md` *The checks*, the rows of `agentic path` and of `agentic pr-body` | The `agentic path` row says the command "copies whole into a list" each record's cells, and the `agentic pr-body` row lists what the command reads and refuses. `## Rule changes` items 3 and 4 rewrite both rows for the one-line list and the new refusal |
| `docs/running/the-run.md` *The run*, the paragraph on an act that leaves the machine | It names the cells the orchestrator fills in a row it leaves for the person. A row with no `Summary` cell is refused by this work's check, so `## Rule changes` item 5 names that cell there too |
| `skills/implement/SKILL.md` *Document layout* | This work's subject is code, `agentic path` and `agentic pr-body`, so the policy documents above change through `## Rule changes` and not in the diff (*Scope* item 11) |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, the paragraph opening **The workflow runs the check from the release that the gate record of the branch's work item names** | A pull request whose gate record names an earlier release is checked by that release, so a body composed under an earlier release meets this work's refusal only where a session composes it with this release (scenario *Older template*) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The new refusal of `agentic pr-body` is a change to a gate. `frame/plan.md` *Operational impact* states its failure direction, prompt budget, platforms and what it reads, and `## Removes` says why no mechanism goes for it |

**G1, executed: the list as it stands runs to paragraphs.** `python3
skills/code-review/scripts/run_path.py <dir>`, run at `0f789d149` in a
`git clone --no-local` under the framer's scratch directory, over the
records of #1853's work item
(`agentory/threads/1796460291-the-run-section-draws-steps-and-lists-their-content/`)
as `8b937562f^` holds them, copied out by `git show`, exited 0 and printed 76
lines. The question Q1 stood under the line `- Q1 ` followed by its whole
`Question` cell, 733 characters, then `  - open`. The `routing` step held six
nested lines, one per routing row. Three phases' `Delivers` lines ran 341 to
510 characters, the judgments' lines up to 483, and a withheld inspection's
reason 358. The history was not read there (outside a git checkout), so the
questions and judgments stood after the steps.

**G2, executed: a question's cell is a paragraph, and no answered `Status`
names an option in bold.** Over the 55 `frame/questions.md` files that
`8b937562f` removed, read at `8b937562f^` with `git show`, the 46 lines
opening `| Q` hold a `Question` cell of 62 to 823 characters. 23 of their
`Options & what each implies` cells hold a `**` span. Of the 46 `Status`
cells, 37 read `open` and 9 read `answered ...`, and none of the 9 holds a
`**` span: they name the choice in words, such as `the default`, `take it`
or `"B"`. So a row's option has no spelling a script reads today, and every
answered row from now on is written to the form of H2.

**G3, read: the two drawing points the issue names already hold.** In
`skills/code-review/scripts/run_path.py`, a question's node is labelled
`question` and its `#` cell, as `3 question Q1`, and the edge that leaves a
question carries no label, while a round's `findings?` and an inspection's
`cleared?` carry the answer that chose the next step. The case
`test_refuses_a_questions_number_and_answer_as_themselves_in_the_block` of
`tests/skills/test_run_path.py` pins both. *Scope* keeps the drawing as it
stands.

**G4, read: one reader reads the questions' table for both commands.**
`lib/questions.py` is loaded by `run_path.py` and by `pr_body.py`, and finds
the table by a header whose first cell is `#` and that holds a `Question`
and a `Status` cell, in any order and beside any other cell. A header with
a `Summary` cell added is found by it as it stands, and so by an earlier
release's copy. Its `HEADER` constant spells the template's header, which
names the table where none is found.

**G5, read: how `agentic pr-body` names a record's line.** A cause is
`(where, line, why)` and prints as `refused: <path under the root>:<line>:
<why>`, with exit 1, both where the command writes the body and under
`--check`, which composes the body the same way
(`skills/code-review/scripts/pr_body.py`, its `Refused` class and `main`). A
note that refuses nothing prints on a line opening `agentic pr-body:`.

**G6, read: what a round's and a fix's line can be built from.** A
finding's `severity:` value is any words after the key (`lib/fields.py`,
the `SEVERITY` spec), and the form names `must` and `should`
(`docs/forms/the-round-record.md` *The round record*). A close's verdict word
is one of `fixed`, `rejected` and `deferred`, with a home after `deferred`,
and a finding with no close is `open` (`skills/code-review/scripts/chain_check.py`).

**G7, executed: the inspector cases are regenerated cleanly.** `python3
evals/scripts/rule_cases.py --out <scratch>` at `0f789d149` exited 0, and
`diff -rq` against `evals/behaviour/` named no generated file that differs;
the 8 lines it printed are the record cases no script writes.
`tests/behaviour/test_evals_layout.py`, its case
`test_the_inspector_cases_are_the_generators_output`, holds
`evals/behaviour/inspector/` byte for byte to that output, and each
inspector case's scaffold writes a body holding the path's section, its
`PATH_FROM` line and the `routing` step's lines among it.

**G8, executed: the places that state the whole copy or the row's form.**
`grep -rn -e 'listed whole' -e 'whole and cut nowhere' -e 'as the record
spells it' -e 'whole and reworded' -e 'copies whole' -e 'beside its id and
whole' -e 'say of it, whole'` over `tests evals/scripts skills lib agents
templates docs README.md README.ko.md CONTRIBUTING.md` printed
`skills/code-review/scripts/run_path.py`, `skills/code-review/scripts/pr_body.py`,
`docs/forms/the-inspection.md`, `docs/running/what-a-script-gates.md`,
`README.md` and a body line of `tests/skills/test_pr_body.py`.
`README.ko.md` states the same row in Korean. `grep -rn -e 'answered
<date>' -e 'Options & what each implies' -e 'Default until answered' -e
'Who can answer'` over the same paths printed the template, the `HEADER` of
`lib/questions.py`, `skills/implement/SKILL.md` *3. The SDD file set*, which
alone spells a `Status` cell as `answered <date> by <who>`,
`agents/framer.md`, `skills/code-review/orchestration.md` and
`docs/running/the-run.md`, and the cases that build a questions' table.
*Scope* names each place this work changes; the orchestration file's quote
of a person's row reads cells this work keeps, so it holds as it stands.

**G9, read: no file length limit applies.** `agentory/config.json` holds no
`File length` key, so no check of the tree holds a file this work grows to a
count of lines.

**G10, executed: no other item of the release.** `gh issue list --milestone
"release: 0.51.5" --state all` printed #1873 alone on 2026-12-07, and `gh
issue view 1872` printed it open in the milestone `backlog: review chain &
agents`, with no frame.

## Scope

In:

1. `templates/records/sdd-questions.md`: the table's header is H1, a
   `Summary` cell after `#`. Its row's cells say that the `Summary` cell holds
   the question as one phrase on one line, that each option of the
   `Options & what each implies` cell opens with its name in bold, and that a
   `Status` other than `open` names the chosen option as H2 spells it.
2. `skills/implement/SKILL.md` *3. The SDD file set*: the sentence that
   spells the `Status` cell as `answered <date> by <who>` spells it as H2
   does, and says that an answerer whose choice is no option of the row adds
   it to the `Options & what each implies` cell with its name in bold, then
   names it.
3. `agents/framer.md`: the bullet of *Job* that names `frame/questions.md`
   says the framer writes each row's `Summary` cell and opens each option
   with its name in bold, as the template gives them.
4. `lib/questions.py`: it reads, for each row of the questions' table, the
   row's summary and the option its `Status` names, as H2 and H3 state, and
   gives the facts each row lacks. It stays the one reader of the table for
   both commands.
5. `skills/code-review/scripts/pr_body.py`: it refuses each row that lacks a
   summary or whose `Status` names no option, and names a table its reader
   refuses, as the scenarios *A row with no summary*, *An answer that names
   no option* and *A table its reader refuses* state. Its docstring says so.
6. `skills/code-review/scripts/run_path.py`: each step of the list holds at
   most one line, in `agentic path` and in the body's section, as the
   scenarios *A question in the list*, *An open question*, *A round in the
   list*, *A fix in the list*, *A change of the frame in the list*, *The
   routing step*, *The other steps* and *Steps the history places nowhere*
   state, with the lines `agentic path` gives in *A row with no summary* and
   *An answer that names no option*. Its
   docstring's paragraphs on what each step holds and on the list are
   rewritten to that.
7. `lib/frame_parts.py`: a change of the frame gives the file's line of each
   frame file it changed, with its headings, and no row's line (`## Removes`).
   Its docstring says so, and the sentence of `lib/closing.py`'s docstring
   that says `lib/frame_parts.py` leaves out "a cell `misread` reads anything
   in" names what it leaves out once rows are gone, a heading.
8. `skills/code-review/scripts/pr_body.py`: `PATH_FROM` and the docstring's
   paragraph on the path's section say the list holds one short line for
   each step, and no longer that it lists what each record says whole.
9. `README.md` and `README.ko.md`: the row of `agentic path [--mermaid]
   [<item>]` says what each step's line holds, in both editions.
10. `evals/behaviour/inspector/`: regenerated by `python3
    evals/scripts/rule_cases.py --out evals/behaviour`, so each case's body
    holds the section this work composes (G7).
11. The policy documents of *Grounding* change through `## Rule changes`
    items 1 to 5, and no file under `docs/` is in the diff.
12. This work item's own `frame/questions.md` is written by the framer in the
    form of H1 and H2, since the pull request's check runs this tree's
    `agentic pr-body` over it. No phase writes it.

Out:

- The drawing's renderer, its layout and its lanes: #1872 keeps them. The
  two drawing points the issue names already hold (G3), so the flowchart
  does not change.
- A short form of its own for a phase, a judgment, a withheld inspection's
  reason or the design's title. The issue names four kinds of step; each of
  these is already one cell its writer wrote and stays one line, whole.
  Whether they get a short form too is `frame/questions.md` Q1.
- The body's `## Questions` section, which copies `frame/questions.md`
  whole, and `## Review rounds`, which copies the findings' headings: both
  keep what the list no longer copies.
- The quote lines `pr.md` holds for a person's row
  (`skills/code-review/orchestration.md` *Orchestrator: the pull request
  opens once the work item is cleared*): they quote the `Question`, `Default
  until answered` and `Status` cells, which this work keeps.
- `.claude-plugin/plugin.json`: the version moves at the release in a pull
  request of its own, as the owner decided in the batch of 2026-12-07.

## User scenarios & acceptance *(mandatory)*

Each step of the list is one item opening `- ` and its label as the
flowchart numbers it, as now, and under it at most one nested item, `  - `
and the step's line. A step with no line holds its label alone.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A question in the list | Given a row whose `Summary` cell reads `Which reader reads the table?` and whose `Status` reads `answered 2026-12-07 by the owner: **One reader**`, where `**One reader**` opens an option of its `Options & what each implies` cell; when `agentic path` draws the work item, and when `agentic pr-body` writes the body of one that holds a round record; then the question's step is `- <n> question Q1` with the one nested line `Which reader reads the table?: **One reader**`, the summary, a colon and a space, and the option's name in bold as the `Status` spells it. No word of the `Question` cell stands in the list | a case of each command, and the run of phase 2's *Verified by* cell |
| An open question | Given a row whose `Status` reads `open`; then its line is its summary, `: ` and `open` | a case |
| A row with no summary | Given a row whose `Summary` cell is empty, or a table whose header holds no `Summary` cell; when `agentic pr-body` writes or checks the body of the work item, whether or not it holds a round record; then it exits 1 with one `refused:` line for each such row, naming `frame/questions.md` and the row's line, and saying the row's `#` cell and that it holds no summary; and `agentic path`, which refuses nothing, gives the row the line `no summary: ` followed by the option or `open` | a case of each command, and the run of phase 1's *Verified by* cell |
| An answer that names no option | Given a row whose `Status` is not `open` and holds no `**` span whose text is the text of a `**` span of the row's `Options & what each implies` cell, as a `Status` written in words today does (G2) or one whose bold name differs from the option's in a letter's case; then `agentic pr-body` exits 1 with a `refused:` line naming the row's line and its `#` cell and saying its `Status` names no option of the row; and `agentic path` gives the line `<summary>: no option named`. A row that lacks both is named for each | a case of each command |
| Older template | Given a `frame/questions.md` written from the template before this work, under the header with no `Summary` cell; then this release's `agentic pr-body` names every row as *A row with no summary* does, so the session that composes the body adds the cell and the summaries, a commit of the records alone. A pull request whose gate record names an earlier release is checked by that release (*Grounding*, `docs/checks/the-pull-request-check.md`), which composes the earlier list and refuses nothing new | a case of the older header |
| A table its reader refuses | Given a questions' table `lib/questions.py` refuses, such as one whose delimiter row is of another width; then `agentic pr-body` refuses no row for a summary or an option and prints one line opening `agentic pr-body:` that names `frame/questions.md` and the reader's sentence, its exit code otherwise unchanged; `agentic path` prints its stderr line as it does now. A file with no table line names nothing | a case |
| A round in the list | Given a round record whose findings carry the `severity:` values `must`, `should` and `must`, in that order; then the round's line is `2 must, 1 should`: for each value, in the order of the first finding that carries it, the count of findings that carry it and the value as written, joined by `, `. A round with no finding has the line `no finding`. No finding's heading stands in the list | a case |
| A fix in the list | Given a round whose findings 1 and 3 close `fixed`, 2 closes `deferred #45` and 4 has no close; then the fix's line is `fixed 1, 3; deferred 2 #45; open 4`: each verdict word, in the order of the first finding that carries it, then the numbers of the findings that carry it joined by `, `, each `deferred` number followed by its home, the groups joined by `; `. No commit and no word of an `answer:` line stands in it | a case |
| A change of the frame in the list | Given a commit that changed lines under `## Scope` and `## Data & interfaces` of `frame/design.md` and rows of `frame/plan.md` *Phases*; then the step's line names each frame file it changed with its headings, as each file's line is written now, joined by `; `, as `` `frame/design.md`: `Scope`, `Data & interfaces`; `frame/plan.md`: `Phases` ``, and no row's id or words. A change git does not show keeps the line `not read` and its stderr line | a case of `lib/frame_parts.py` and of the path |
| The routing step | Given a `routing.md` of seven rows; then the step's line holds each row but `Branch` as `<axis>: <answer>`, in the file's order, joined by `; ` | a case |
| The other steps | The `frame` step's line is the design's title, a judgment's its `Judgment` cell, a phase's its `Delivers` cell, and a withheld inspection's the text after `reason:`, each whole as now. A phase with no phase record has its `Delivers` cell followed by `; no phase record stands`, or those words alone where the cell is empty. A run of the gate has no line, and a step whose record was refused has the line `not read` | the cases that hold these steps now, kept |
| Steps the history places nowhere | Where the history is not read, the questions follow the steps under `QUESTIONS_LINE`, each as `- ` and its `#` cell with the line of *A question in the list* nested under it, and the judgments under `JUDGMENTS_LINE` as now | a case |
| A copied short form a page would misread | Given a summary, a severity value or a deferral's home that opens a fence or holds `<!--`, a `details` tag or a closing keyword before an issue number; then `agentic pr-body` refuses the list's line naming the record it came from, as it refuses a copied line now | the existing refusal's cases, with a summary among them |
| The drawing | The flowchart is unchanged: a question's node is `question` and its `#` cell, the edge leaving it carries no label, and a round's and an inspection's answers stand on their edges (G3) | the case G3 names, kept |
| The form's text | `templates/records/sdd-questions.md` holds the header H1 and says where the summary and the chosen option are written; `agents/framer.md` says the framer writes them; `skills/implement/SKILL.md` *3. The SDD file set* spells the `Status` as H2 does | a case that reads each file in the tree |
| Two runs at once | Neither command writes a record: `agentic path` writes nothing and `agentic pr-body` writes only the body file it is given, so two runs over one work item read the same records and print the same list | no case: nothing changes here |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The questions' table's header, exactly: `\| # \| Summary \| Question \| Who can answer \| Options & what each implies \| Default until answered \| Status \|`, with a delimiter row of seven cells. A row's `Summary` cell holds the question as one phrase on one line, written by whoever writes the row | the framer and the orchestrator, who write rows from the template; `lib/questions.py`, whose `HEADER` spells it; a person reading `## Questions` |
| H2 | An option's name is the text between a pair of `**` in the row's `Options & what each implies` cell, and each option opens with its name so written. A `Status` other than `open` is written `answered <date> by <who>: **<name>**`, `<name>` exactly the text of an option's name. The script reads only the bold span: the row's chosen option is the first `**` span of its `Status` whose text is the text of a `**` span of its options cell, compared exactly. A `Status` that reads `open` names no option and lacks none | whoever answers a row: the orchestrator relaying a person's answer and a builder closing a row given to `the work`; `lib/questions.py`; `agentic pr-body`; `agentic path` |
| H3 | `lib/questions.py` gives, for each row of the questions' table in its order: the `#` cell; the summary, or none where the header holds no `Summary` cell or the cell is empty; the chosen option's name of H2, or none; the `Status` cell; the row's 1-based line in the file; and which of the two facts the row lacks, a summary and, for a `Status` other than `open`, an option. Where its walker refuses the table it gives no row and the walker's sentence, as `rows` does now | phase 2's `run_path.py`; `pr_body.py` |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: and the list under it, in the same block
    and keyed by the same numbers, holds what the forms of each step's record
    say of it, whole and as the record spells it. A reader who sees only
    keywords and counts learns how many steps a run took and not what
    happened at any of them (#1842), and a sentence inside a flowchart's node
    is wrapped into a tall narrow box, and cut short tells nothing (#1852). A
    change of the frame names the level-2 headings of the frame's files under
    which its commit changed a line that is not blank, and copies whole each
    handover, question, scenario and phase it changed, in the cell the
    template gives the row's words in, because a commit's subject, and a
    row's number alone, say nothing of what changed in the frame (#1852).
  to: and the list under it, in the same block
    and keyed by the same numbers, holds one short line for each step, taken
    from a short form the record's writer wrote and never from text a script
    cut: a question's `Summary` cell and the option its `Status` cell names in
    bold, a round's count of findings by severity, the findings a fix closed
    under the word of each close, the headings a change of the frame changed,
    the routing's answers, and the design's title, a phase's `Delivers` cell,
    a judgment's `Judgment` cell and a withheld inspection's reason, each
    whole. A question's whole row copied into the list ran it to a paragraph
    a step, and the body's `## Questions` and `## Review rounds` sections
    already hold those rows whole (#1873). A sentence inside a flowchart's
    node is wrapped into a tall narrow box, and cut short tells nothing
    (#1852). A change of the frame names the level-2 headings of the frame's
    files under which its commit changed a line that is not blank, and copies
    no row it changed, because a commit's subject says nothing of what
    changed in the frame (#1852) and the frame's files hold the rows.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: and its list holds each round's findings and each fix's verdicts,
    which the round records' copy holds too (#1852).
  to: and its list is one short line for each step (#1852, #1873).
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: draws in the flowchart each step's number and kind, and copies whole
    into a list under it, keyed by the same labels, what each step's
    record's forms hold: a routing row's answer, the design's title, a
    question's cell and its `Status` cell, a phase's `Delivers` cell, a
    finding's heading and severity, a close's `verdict:` word and the home of
    a `deferred`, a withheld inspection's reason or an undecided one's
    question, and the `Judgment` cell of each row of `frame/plan.md`
    *Judgments of the run*, a cell of the plan through `lib/tables.py`, and
    for a commit that changed the frame, the level-2 headings of the frame's
    files under which it changed a line that is not blank and, for each row
    it changed of the handovers', the questions', the scenarios' and the
    phases' tables, the row's id and the cell the template gives its words
    in, whole;
  to: draws in the flowchart each step's number and kind, and lists under it,
    keyed by the same labels, one line for each step from what its record's
    forms hold: the routing rows' answers, the design's title, a question's
    `Summary` cell and the option its `Status` cell names in bold, a phase's
    `Delivers` cell, a round's count of findings for each `severity:` value,
    the numbers of a fix's findings under each close's `verdict:` word with
    the home of a `deferred`, a withheld inspection's reason or an undecided
    one's question, and the `Judgment` cell of each row of `frame/plan.md`
    *Judgments of the run*, a cell of the plan through `lib/tables.py`, and
    for a commit that changed the frame, the level-2 headings of the frame's
    files under which it changed a line that is not blank;
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: refuses where a language key is absent, where the keys differ and the
    work item holds no `pr.<lang>.md` or more than one, and at each line of
    `pr.md` whose quote the file its path names does not hold;
  to: refuses where a language key is absent, where the keys differ and the
    work item holds no `pr.<lang>.md` or more than one, at each line of
    `pr.md` whose quote the file its path names does not hold, and at each
    row of `frame/questions.md` that holds no `Summary` cell or an empty one,
    or whose `Status` other than `open` holds no `**` span that is the name
    of an option of its `Options & what each implies` cell, naming the row's
    line and its `#` cell; where `lib/questions.py` refuses the table, names
    it on a line opening `agentic pr-body:` and refuses no row;
- change
  file: docs/running/the-run.md
  section: The run
  from: its `Question` cell names the act,
  to: its `Summary` cell names the act in one phrase and its `Question` cell
    names it whole,

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The list's copy of a question's whole `Question` cell and its whole `Status` cell, in `agentic path` and in the body's section | `skills/code-review/scripts/run_path.py` | The row stays whole in `frame/questions.md` and in the body's `## Questions` section, which copies the file; the list holds the row's summary and chosen option |
| The list's line for each finding of a round, its number, severity and heading, and the line for each finding of a fix | `skills/code-review/scripts/run_path.py` | Each heading stays in the round record and in the body's `## Review rounds` section; the list holds the counts by severity and the numbers by verdict |
| The routing step's line for each routing row | `skills/code-review/scripts/run_path.py` | One line holds the same answers |
| A change of the frame's line for each row it changed, the row's id and its cell of words, and the tables it read them from | `lib/frame_parts.py#TABLES_OF`, `lib/frame_parts.py#_rows` and `lib/frame_parts.py#_row_line` | The rows stay in the frame's files and, for the questions, in `## Questions`; the change names the headings it changed |
| The cases that pin a changed row's line in a change of the frame | `tests/lib/test_frame_parts.py` | The behaviour they pin goes; the cases of the headings' line stay |

The refusal this work adds to `agentic pr-body` takes out no other check.
The one check the list's lines meet now, `pr_body.py#_listed_causes`, still
reads every copied line, a summary among them, so it cannot go. The new
refusal has caught nothing yet, since the form it reads is new (G2), and it
costs one commit of the records where a row lacks a summary or a named
option; the next settle reads its record by the rule of
`skills/core/SKILL.md` *The rule a mechanism is kept against*.

Framed 2026-12-07 by framer, before the build.
