# Design: a correction row is placed by a command that refuses it while a part it names stands unrewritten (#2049)

## Grounding

The tree as read at `5cfb10cd0`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Before a fix adapts to a structure, ask whether the structure should change, and a script holds a gate only on a fact it reads exactly. A1 to A6 of `frame/plan.md` *Alternatives considered* are weighed on both, and H2 reads a path, a heading of the file and git, never a row's prose |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Judgment is spent where meaning is the question** | Whether a part the row does not name states the decision's fact, and whether a rewritten part says what the row says, are judgments of meaning. *Scope*, *Out* item 1 leaves them to the orchestrator and the inspector |
| `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* | The rule this work changes: the orchestrator writes a correction row and, in the same commit, rewrites each statement of the fact in a part a script or a human output reads. *Scope* items 4 to 6 rewrite its paragraphs |
| `skills/implement/SKILL.md` *Document layout*, the paragraph opening **A correction row is what the frame states.** | Each reader of the frame reads the correction rows first, and the row is the statement over a sentence it corrects. The work keeps this reading, so H3 keeps the row's opening words and its table |
| `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **A decision made after the frame is committed stands as a correction row** | A rewrite of every sentence that stated a fact took a framer spawn of three to six minutes after each round, and seven of the eighteen folds read for #1939 changed no part a script reads. A4 is rejected on it |
| `docs/running/the-run.md` *The run*, the paragraph opening **The orchestrator's rows of *Judgments of the run* are text, and no script reads them.** | #1639 weighed a subcommand, a check, a hook and an agent field that read the rows, and set them aside. H2 reads no row, and `## Rule changes` states what the paragraph says after this work |
| `agents/inspector.md` *Order of work*, step 4 | A correction row that disagrees with a part of the frame a script reads is a `withheld` reason. The step stays as it stands (*Scope*, *Out* item 1), and its list of the frame's outgoing parts holds the prefix row, which the orchestrator's list lacks (G5) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what the command reads, and `## Removes` states what leaves |

The facts below were read or run on 2026-12-20. `<scratch>` is the framer's
scratch directory, `<root>` this repository and `<owlery>` the clone of
Owlery on the framer's machine. A probe ran from a `git clone --no-local`
of `<root>` under `<scratch>` or read git in `<root>` and `<owlery>`, wrote
under `<scratch>` alone, and ran no check of the repository's.

- **G1, what produces the symptom (read).** The issue reports withholds as
  a cost. `skills/implement/decisions-after-the-frame.md` *Orchestrator: a
  decision made after the frame is committed* has the orchestrator write
  one decision by hand twice, as a row of `frame/plan.md` *Judgments of the
  run* and as a rewrite of each part a script reads, and no step between
  the two writes and the inspection reads whether the second followed the
  first. The producer is what the issue asks to change.
- **G2, the reading's list (executed).** A copy of
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py`
  ran as `python3 <scratch>/reading/test_tmp_probe.py <root> <owlery>` and
  wrote the verdicts with their `target:` commits. `kinds.tsv` of that
  directory sorts 21 grounds as `frame-cell`, the issue's 21. The frame
  names each by the reading's key: the repository, the work item, the `vid`
  of `kinds.tsv`, and the reason and ground numbers where a verdict holds
  several. Each target resolves but the one of this repository's
  `1797553874`, `4b398c1e`, whose plan was read as the tree holds it.
- **G3, the 21 by what stood at the verdict (read, on the rows G4 prints).**
  `python3 <scratch>/reading/test_tmp_rows.py <root> <owlery>` printed, for
  each target, each row of the plan whose `Judgment` cell opens with the
  correction row's words. Each ground was sorted by reading its reason
  against those rows:

  | Sort | Grounds |
  |---|---|
  | **Named and left.** A correction row names the part as a statement it corrects, and the part stands as it stood before the row | Owlery `1797232017` `3bd45f1b` grounds 1 and 2; `1797234240` `f0c6d542` grounds 1 and 2; `1797234243` `2d5f23f2`; `1797483315` `11e1c187` grounds 1 and 2; `1797573803` `1bdba6ea`; `1797642901` `642b134d`; `1797643241` `7fc66469` ground 3 |
  | **Not named.** A correction row names another statement, a scenario's row, a handover or a question's row, and the part states the same fact | this repository's `1797320446` `bfa935de` and `1797553874` `4b398c1e` ground 1; Owlery `1797233188` `cfdc8c09` reason 2; `1797573809` `0a008c26` |
  | **Written, and wrong.** The row and the rewrite reached the plan in one commit and say different things, or the rewrite states what HEAD contradicts | Owlery `1797457420` `deb07791`; `1797232017` `61a2ec3d` |
  | **No correction row.** A builder's cell or a framer's cell, with no row on it | Owlery `1797234242` `bff8bbe4` and `1797542348` `dd24fcfd`, which the records arm now refuses (G9 of `agentory/threads/1797694830-preflight-refuses-record-faults/frame/design.md`); this repository's `1797553874` `4b398c1e` ground 2 |
  | **The prefix row.** A correction row names the words of the row that grounds the title's prefix, which `agentic pr-body` quotes | Owlery `1797233188` `30e06195` |
  | **Half named.** A row names the phase's `Delivers` cell, which stands as before, and the same ground names a `Verified by` cell that the run contradicts and no row names | Owlery `1797483315` `11e1c187` ground 3 |

- **G4, the grounds of the first sort, by git (executed).**
  `python3 <scratch>/reading/test_tmp_named.py <owlery>` took each row the
  first sort stands on, found the first commit whose plan holds the row
  (`git log --reverse -S`), and compared the section the row names, the
  Status cells of *Phases* left out, at that commit's parent, at that
  commit and at the verdict's target. The section is the same at all three
  for each row of the first sort: the 13 rows of its 10 grounds. For
  `11e1c187` ground 3 the *Phases* section is the same at all three too.
  For `deb07791` the section changed in the row's commit. The rows, each
  by the words its cell holds after the colon, in the plan at the
  verdict's target:

  | Ground | Part the row names | The row's cell goes on |
  |---|---|---|
  | `3bd45f1b` ground 1 | `frame/plan.md` *Operational impact* | "`frame/design.md` *Grounding*, the sentence "The work changes no file under `pr-check/`."" |
  | `3bd45f1b` ground 2 | `frame/design.md` *Removes* | "`frame/design.md` `## Removes`, the row on the test pin that the chain stops as before" |
  | `f0c6d542` ground 1 | `frame/plan.md` *Phases* | "`frame/plan.md` *Phases*, phase 3's *Verified by* cell" |
  | `f0c6d542` ground 2 | `frame/plan.md` *Phases* | "`frame/plan.md` *Phases*, phase 1's *Verified by* cell" |
  | `2d5f23f2` | `frame/plan.md` *Phases* | three rows: "`frame/plan.md` *Phases*, phase 1's *Verified by* cell", the same of phase 3 and the same of phase 4 |
  | `11e1c187` ground 1 | `frame/design.md` *Rule changes* | two rows: "*Scope* item 1 of `frame/design.md`" and "the text this table's row of round 1's fix gave the `to`" |
  | `11e1c187` ground 2 | `frame/design.md` *Removes* | "*Removes* and S6 of `frame/design.md`" |
  | `1bdba6ea` | `frame/plan.md` *Operational impact* | "S8 of `frame/design.md` and *Operational impact* say only a branch" |
  | `642b134d` | `frame/design.md` *Rule changes* | "`frame/design.md` *Scope* item 2, "its row already records the scale (G10)"" |
  | `7fc66469` ground 3 | `frame/plan.md` *Operational impact* | "`frame/plan.md` *Operational impact*, which names one variable" |
- **G5, which script reads which part (executed, read).**
  `git grep -n -e "Verified by" -e "Delivers" -e "Operational impact" -- 'lib/*.py' 'skills/*/scripts/*.py'`
  and the module docstrings. `agentic pr-body` copies the plan's
  `## Phases` section, `## Removes` and `## Operational impact` whole and
  every line of `frame/questions.md`, and quotes the prefix row.
  `agentic path` reads the rows of `## Phases`. The settle reads the
  operations of `## Rule changes` and prints the rows of *Judgments of the
  run*. `agentic pact` reads the anchor table. No script reads a correction
  row for what it corrects. The list of parts in
  `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* holds no prefix row, and the
  inspector's list at step 4 holds it.
- **G6, what the tree already holds (read; two facts executed).**
  `lib/items.py` reads an item of the grammar of
  `skills/settle/rule-changes.md` *Rule changes*, and a field of it takes
  several lines. `skills/settle/scripts/settle.py` holds the reader of the
  table under `## Judgments of the run`. A probe,
  `python3 <scratch>/test_tmp_items.py <scratch>/clone`, read an item with
  a `corrects` field of two lines, one naming a heading that holds
  asterisks, and read back through the settle's reader a row whose cell
  holds an escaped `|`. `skills/implement/scripts/close_blocks.py` is the
  one command that places a record's form from a file outside the working
  tree. `hooks/edit-leaves-copies.py` names, at each `Edit` of a record,
  the other places of the work item's records that still hold the replaced
  words. Nothing in the tree places a row of *Judgments of the run* or
  compares a part of the frame with a commit's copy of it.
- **G7, the places that state what the work changes (executed).**
  `git grep -n -e "agentic close" -e "close_blocks"`,
  `git grep -n -i -l "correction row"` and
  `git grep -n -i -e "rewrit[a-z]* in place" -e "a script reads"`, the work
  items' records left out. *Scope* items 2 to 6 and `## Rule changes` name
  the places that change. These hold as they stand: `templates/records/sdd-plan.md`
  *Judgments of the run* and `skills/implement/SKILL.md` *Document layout*
  cite the row's form by its home; `skills/implement/fold-and-reframe.md`
  says what the framer rewrites and names in its hand-back;
  `agents/inspector.md` step 4, `docs/forms/the-inspection.md` and
  `skills/code-review/gate-to-pull-request.md` say how the row is read and
  repaired. `README.md` names the row and no command.
- **G8, the checks that read the whole tree (read).** The `Fast checks` key
  of `agentory/config.json`, which holds `bin/agentic layout --check tests`
  and `bin/agentic rules --check`; `bin/test tests/text tests/behaviour -q`,
  which `CONTRIBUTING.md` names for the tree-wide files, the case that
  refuses a passage pasted into a second file among them. The config
  declares no `File length` key. `Document token ceiling` reads 25000, a
  document's bytes halved: `wc -c` gives `docs/running/what-a-script-gates.md`
  42,469 bytes, `docs/running/the-agent-set.md` 25,194 and
  `docs/running/the-run.md` 18,481, and the operations of `## Rule changes`
  keep each under 50,000: a probe,
  `python3 <scratch>/test_tmp_ops.py <scratch>/clone <root>`, parsed the
  section through `skills/settle/scripts/rule_changes.py`, which refused no
  line, and placed each operation in its document, the largest coming to
  43,886 bytes.
- **G9, the three documents have one edition (executed).**
  `grep -n "ko.md" docs/README.md` names no Korean edition of
  `docs/running/what-a-script-gates.md`, `docs/running/the-run.md` or
  `docs/running/the-agent-set.md`.
- **G10, the records are held by no `main` or release ref (executed).**
  `git for-each-ref --contains` in `<owlery>`, over the commits G4 found,
  lists no `main` and no release branch. The frame names each record by the
  reading's key, and the probes print the commits.

## Scope

In:

1. **The command.** A module of its own,
   `skills/implement/scripts/correction.py`, answers for one effect: it
   places correction rows into `frame/plan.md` *Judgments of the run* from
   a correction file, or refuses and writes nothing (H1 to H3, S1 to S11).
   Its cases stand in `tests/skills/test_correction.py`.
2. **`agentic` reaches it.** `skills/implement/scripts/agentic.py` lists
   `correct` among its tools, and the cases that list the shipped tools
   take it: those of `tests/skills/test_agentic.py` and of
   `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`
   (S12).
3. **The command's row in the policy.** The first operation of
   `## Rule changes`.
4. **The orchestrator's rule.** In
   `skills/implement/decisions-after-the-frame.md` *Orchestrator: a
   decision made after the frame is committed*, the paragraph that opens
   **A decision made after the frame is committed stands as a correction
   row** says, in this order: the orchestrator first rewrites in place each
   statement of the decision's fact in the parts the paragraph lists; it
   then writes the decision as a correction file outside the working tree
   and runs `agentic correct`, and writes no correction row into the table
   by hand; a `corrects` line is spelt as H2 gives it; and where the
   command refuses a part as unchanged, the repair is one of three, each
   named: the part is rewritten, the line goes where the part does not
   state the fact, or `--since` names the commit before an earlier commit
   of the orchestrator's that already holds the rewrite. The paragraph's
   lead sentence, the row's opening words and each part its list names
   today keep their wording, since other files and cases cite them (S13).
5. **The prefix row joins the list.** The same paragraph's list of the
   parts a script or a human output reads gains the row of `frame/plan.md`
   *Judgments of the run* that grounds the pull request title's prefix,
   which `agentic pr-body` quotes (G5, A8).
6. **The row after a fold.** The paragraph that opens **The orchestrator
   writes its row before it sends a decision, and commits the fold before
   the spawn or the resume.** says that once the framer agrees, the
   orchestrator takes out the row it left uncommitted and places the
   correction row through `agentic correct`, with the decision as it was
   sent in the file's `grounds`. A decision the framer rejects keeps its
   hand-written row, which corrects nothing (A9, S13).
7. **The policy documents.** The second and third operations of
   `## Rule changes`.
8. **This work item's own memo.** Each open row of this work item's
   `gaps.md` `## Not verified`, the builder's and the orchestrator's, opens
   its `Who must answer` cell with one of the five openings #2050's frame
   gives, from the memo's first row (H4, S15, A11). The builder of this
   run works from a definition that writes the cell as prose, so this
   item is where it learns the openings.

Out:

1. **A check after the write.** `skills/verify/scripts/gate_records.py`,
   `skills/code-review/scripts/chain_check.py` and `agents/inspector.md`
   are unchanged (A3). Whether a part no line names states the fact,
   whether the row names each statement the decision corrects, and whether
   a rewritten part says what the row says stay the orchestrator's when it
   writes and the inspector's at step 4. The grounds of G3's second, third
   and sixth sorts are of these.
2. **The rewrite itself.** The orchestrator rewrites a part with `Edit`,
   as today (A2).
3. **The parts the command does not compare.** The pact anchor table
   stands under no heading a coordinate names. A keep file's lines are
   written from a command's output by the party
   `skills/verify/SKILL.md` *An absence claim is only as good as the search
   behind it* names. The prefix row stands in the section every placed row
   changes. Each stays in the rule's list, and its rewrite stays the
   inspector's to read.
4. **The rows already written.** A row a hand wrote, in a work item in
   flight or a merged one, is not rewritten and not read (S10).
5. **The readers of the frame.** `agentic pr-body`, `agentic path`,
   `agentic pact` and the settle read what they read today (A5). Whether
   the body goes on copying the `Verified by` cells is Q1 of
   `frame/questions.md`.
6. **Two writers of one plan at once.** One orchestrator writes a work
   item's rows of *Judgments of the run*, so the command takes no lock.
7. **The reading.** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`
   and its directory are a dated measurement and stay as they stand.

## User scenarios & acceptance *(mandatory)*

In each row the work item is a directory under `agentory/threads/` of a
git repository whose `frame/plan.md` holds the table of *Judgments of the
run*, and the correction file is as H1 gives it, unless the row says
otherwise.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A row is placed | Given a file with one item whose `corrects` lines name no part of H2's list, when the command runs, then the table's last row is the row H3 gives, the reader of H3 returns the four values, each other line of the plan is as it was with its line ends, and the exit is 0 | a case of `tests/skills/test_correction.py` |
| S2. A named part left as the commit holds it | Given an item with a `corrects` line that names a part of H2's list, and that part in the working tree equal to the part at HEAD, then the exit is 1, the plan is unchanged, and one line names the `corrects` line, the part and the commit compared | a case for each member of H2's list |
| S3. A named part rewritten | Given the same item after the part was edited in the working tree and not committed, as an `Edit` of the orchestrator's or a framer's fold leaves it, then the row is placed | a case |
| S4. A rewrite an earlier commit holds | Given the part rewritten in a commit and unchanged since, then the command refuses as S2, and with `--since <commit>` naming that commit's parent it places the row. A `--since` git does not resolve exits 2 and writes nothing | a case in a repository with two commits |
| S5. A coordinate the work item does not hold | Given a `corrects` line whose path names no file of the work item's directory, a line that opens with no code span, or a line naming `frame/design.md` or `frame/plan.md` with no heading after the path or with a heading that file does not hold at level 2, then the exit is 1 and nothing is written. A level-2 heading that holds asterisks is matched whole | cases, one with the heading `User scenarios & acceptance *(mandatory)*` |
| S6. A file the grammar refuses | Given a file with a line outside every item, an item of a kind other than `correct`, a field missing, empty, given twice or not H1's, or no item, then the exit is 1, the line is named and nothing is written | cases |
| S7. Several items | Given a file of several items, then each row is placed in the file's order, or none is where one item is refused | a case with a refused second item |
| S8. The same file twice | Given a file whose row the table already holds, with the same `Judgment` cell, then the exit is 1 and nothing is written | a case that runs the command twice |
| S9. A plan the reader does not read | Given a plan with no `## Judgments of the run`, with no table under that heading's exact header, or with a table the reader stops in, then the exit is 1, the reader's sentence is printed and nothing is written. Given no `frame/plan.md` or a correction file that cannot be read, the exit is 2 | cases |
| S10. A part git holds no copy of | Given a work item whose file the commit compared does not hold, as under a records root in the common git directory, or a git that does not answer, then one line names the part as not compared, the row is placed and the exit is 0. Given a plan that holds rows a hand wrote, then they are as they were and nothing is said of them | a case with an untracked work item, and a case with hand-written rows |
| S11. A write that stops | Given a write of the plan that fails, then the plan holds its old text and the exit is 2 | a case that makes the replacing write fail |
| S12. The tool is listed | `bin/agentic correct <item> <file>` hands its arguments to the module, and the list of tools `skills/implement/scripts/agentic.py` holds names `correct` | the cases of *Scope* item 2, and a run of `bin/agentic correct` |
| S13. The rule's text | Given the tree, then `skills/implement/decisions-after-the-frame.md` holds what *Scope* items 4 to 6 give: the command's line as H1 spells it, the rewrite before the run, no correction row by hand, the three repairs of a refusal, the prefix row in the list, and the row after a fold | cases of `tests/text/test_the_rules_have_one_owner.py`, each shown red with its sentence deleted |
| S14. The reading's records | Given a clone of Owlery checked out at the parent of the first commit that holds each row of G4's first sort, and a correction file whose `corrects` line names the part as that row names it, then `bin/agentic correct` exits 1 naming the part; and with the part edited, it places the row | the build's run on the real path, recorded as the `left to the build` row of the count gives |
| S15. This work item's memo | Given this work item's `gaps.md` at any commit of the branch that holds one, then the second cell of each open row of `## Not verified` opens with an opening of H4, followed by the cell's end or by a colon and the writer's words, and `lib/gaps.py` reads the memo as it reads any | the proofer's and the inspector's read of the memo, and, once the branch has merged a release branch that holds #2050's read, the records arm at the preflight |

## User flow

The work changes no flow a user follows. It changes a step of the orchestrator's procedure, which no person walks through.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The command and its file.** `agentic correct <item> <correction file> [--since <commit>]`. `<item>` is the work item's directory, as `agentic pr-body` takes it. `<correction file>` is a text file outside the working tree. It holds one or more items in the item grammar of `skills/settle/rule-changes.md` *Rule changes*: the line `- correct`, then one field to a line indented two spaces, a value continuing on the lines below it indented four. Each item holds five fields, each once and none empty: `date`, `corrects`, `holds`, `grounds` and `against`. `corrects` holds one coordinate to a line of its value (H2). In each other field a line break of the value lands in the row as one space. `--since <commit>` names the commit H2 compares with, a revision git resolves in the work item's checkout, and HEAD is compared where it is absent. The command makes no commit. Exit codes: 0 each row placed; 1 a refusal, with one line for each cause and nothing written; 2 a file that cannot be read or written, or an argument it cannot use, with nothing written | the orchestrator, through the text of *Scope* items 4 and 6, which spells the command's line and the field names; a person who types the command |
| H2 | **A coordinate, and the parts compared.** A line of `corrects` opens with a code span holding a path from the work item's directory, joined with `/`, of a file that stands there. Where the path is `frame/design.md` or `frame/plan.md`, one space and then `*<heading>*` follow the span, `<heading>` being the whole text of a level-2 heading the file holds in the working tree. What follows is the writer's words for the item, the row or the handover, and no script reads it. A line of any other shape is refused. The parts compared are five: `frame/design.md` *Rule changes*, `frame/design.md` *Removes*, `frame/plan.md` *Phases*, `frame/plan.md` *Operational impact*, and the file `frame/questions.md`. A part under a heading is every line below the heading up to the next heading of level 2 or higher, or the file's end; `frame/questions.md` is compared whole. For each part a line names, the command compares the part in the working tree with the part in the commit of H1, line for line. Where they are equal the item is refused. Where that commit holds no such file, or git does not answer, the part is named as not compared and refuses nothing | the orchestrator, through the text of *Scope* item 4, which states the spelling; the settle, which reads the parts in the row of the first operation of `## Rule changes`; the inspector, which reads what the command left to it |
| H3 | **The row.** For each item the command appends one row as the last row of the table under `## Judgments of the run` of `frame/plan.md`, found through the reader of that table in `skills/settle/scripts/settle.py`. Its `Date` cell is `date`. Its `Judgment` cell is `Which frame statement this corrects: `, then the lines of `corrects` joined by `; `, then `. In their place: `, then `holds`. Its `Grounds` cell is `grounds` and its `Judged against` cell is `against`. Each value is written so that the same reader returns it as given. The plan is replaced whole through a file beside it | each reader of the frame, by `skills/implement/SKILL.md` *Document layout*; the settle's dry run |

| H4 | **The openings of this work item's memo.** The second cell of an open row of this work item's `gaps.md` `## Not verified` opens, in lower case and with single spaces, with one of: `a person, Q<n>`, for a person's item that row `Q<n>` of `frame/questions.md` holds; `a later act, phase <N>`, for a promise an act after the merge first applies, `<N>` the phase of *Phases* whose *Verified by* cell gives the run to that act; `the broad run`, for the broad gate of contract rule 2; ``the pull request checks, `<path>` ``, for a platform's cases the checks of this pull request run, `<path>` the workflow file from the repository's top, in backticks; and `before the preflight`, for a row of none of those, which its answerer closes before the preflight. The cell then ends, or a colon and the writer's words follow. A closed row's second cell takes no opening. The form is #2050's, read on 2026-12-20 in its frame's *Data & interfaces*, H1, and this row states what this work item's writers need of it | the builder and the orchestrator, as they write the memo; #2050's read of the records arm, once this branch holds it; the inspector |

## Rule changes

- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | `agentic correct` (`skills/implement/scripts/correction.py`) | the orchestrator, for each decision made after the frame is committed, once it has rewritten the parts of the frame that state the decision's fact and before it commits | the correction file it is given, in the item grammar of `skills/settle/rule-changes.md` *Rule changes*; each `corrects` line's path against the work item's directory and, for `frame/design.md` and `frame/plan.md`, its heading against the file's level-2 headings; each part a line names among `## Rule changes`, `## Removes`, `## Phases`, `## Operational impact` and `frame/questions.md`, in the working tree against the copy git holds at HEAD or at the commit `--since` names; the table of *Judgments of the run* through the settle's reader | refuses at exit 1, writing nothing, a file or a `corrects` line its grammar refuses, a path or a heading the work item does not hold, a named part that stands as the commit holds it, a plan whose table the reader does not read, a row the table already holds, and a row whose cells the reader does not return as written; names as not compared a part whose file the commit does not hold or git does not answer for, and places the row | whether a part no line names states the fact, whether the row names each statement the decision corrects, and whether a rewritten part says what the row says: the orchestrator as it writes, and the inspector at step 4 of `agents/inspector.md` *Order of work* |
- change
  file: docs/running/the-run.md
  section: The run
  from: A check of the records arm, an `agentic` subcommand, a hook and an agent field were weighed for these rows and set aside (#1639):
  to: `agentic correct` writes a correction row from a file the orchestrator gives it, and it reads that file, the parts of the frame the file names and git; of the table it reads the `Judgment` cell of each row, to refuse a row the table already holds, and the four cells of each row it placed, to confirm that the reader returns them as written, and it judges no row (#2049). A check of the records arm, a subcommand that reads the rows, a hook and an agent field were weighed for these rows and set aside (#1639):
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: changed no part a script reads. The orchestrator writes the row. The framer
  to: changed no part a script reads. The orchestrator places the row through `agentic correct`, which places no row that names `## Rule changes`, `## Removes`, `## Phases`, `## Operational impact` or `frame/questions.md` while that part stands as the commit it is compared with holds it. The row and the rewrite were two acts of one hand with nothing between them: of the 21 grounds the inspector withheld on for a part of the frame between `v0.60.0` and 2026-12-19 (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`), 10 were a row that named the part while the part stood as it had before the row (#2049). The framer

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The correction row written into the table by hand: the sentence that opens "The orchestrator writes each decision as one correction row" as it has the orchestrator write the row itself | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* | `agentic correct` composes the row from the correction file (H3), and the paragraph keeps the row's opening words and what its cell names and states |
| The row sent to a framer that the orchestrator opens with the correction row's words once the framer agrees: the sentence that opens "Once the framer agrees, with a change or without" | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* | *Scope* item 6: the uncommitted row goes and the command places the correction row, so a fold's row passes H2's comparison as every other does |
| The pins of that sentence, the strings that open "Once the framer agrees, with a change or without" and "keeps the decision as it was sent in the row's `Grounds` cell" | `tests/text/test_the_rules_have_one_owner.py#test_the_row_sent_to_a_framer_becomes_the_correction_row_once_it_agrees` | The pins held that an agreed fold leaves one correction row, with the decision as it was sent in its grounds. The same case pins the sentences of *Scope* item 6, which say the same of the row the command places, and its third pin, on a rejected decision, stays |

The work adds a refusal and takes no check out. The inspector's read of a
correction row against a part a script reads stays, because the command
reads only what the correction file names: on the reading's records that
is 10 of the 21 grounds, and the grounds of G3's second, third, fifth and
sixth sorts reached the verdict with nothing the command reads. That read
caught each of the 21 after the build and the rounds had ended, in the 16
`withheld` verdicts whose `vid` those rows of `kinds.tsv` carry.

Framed 2026-12-20 by framer, before the build.
