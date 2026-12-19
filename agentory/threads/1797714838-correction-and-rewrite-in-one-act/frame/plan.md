# Implementation Plan: a correction row is placed by a command that refuses it while a part it names stands unrewritten (#2049)

## Technical context

The tree as read at `5cfb10cd0`.

The work builds on these files, and each assumption about one is a row of
`frame/design.md` *Grounding*:

- `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed*, the rule the work rewrites (G1, G5).
- `skills/implement/scripts/agentic.py`, which lists the tools `bin/agentic`
  reaches, and `skills/implement/scripts/close_blocks.py`, the one command
  that places a record's form from a file outside the working tree (G6).
- `lib/items.py` and `skills/settle/rule-changes.md` *Rule changes*, the
  item grammar the correction file is written in (G6).
- `skills/settle/scripts/settle.py`, which holds the reader of the table
  under `## Judgments of the run` (G6).
- `docs/running/what-a-script-gates.md` *The checks*,
  `docs/running/the-run.md` *The run* and `docs/running/the-agent-set.md`
  *What each party writes, and when*, the policy sections the operations
  name (G8, G9).
- `tests/text/test_the_rules_have_one_owner.py`, which pins the paragraphs
  of the rule (G7, and `frame/design.md` `## Removes`).

## Alternatives considered

Each count is of the 21 `frame-cell` grounds, made on the reading's
records as `frame/design.md` G3 and G4 give it, and names its grounds by
G3's sorts.

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. A command places the correction row from a correction file whose `corrects` lines name each corrected statement by its file and heading, and refuses the row while a part a script reads that a line names stands as the last commit holds it. The orchestrator rewrites the part with `Edit` before it runs the command (`frame/design.md` H1 to H3) | A part no line names is not compared, so the grounds of G3's second sort still reach the inspector. A builder's Status cell written and not yet committed makes *Phases* differ, and the command then places a row over an unrewritten cell. A row a hand writes passes unread | chosen: the tie is a fact git answers at the one moment the fault can still be repaired without a commit, before the row exists. It keeps the row and the rewrite as two statements on a premise G5 shows: the scripts and the pull request body read the parts and no row, and each agent reads the rows first. **Per correction** the orchestrator writes the same words into a file and runs one command, where it appended one row; a refusal costs one `Edit` and a second run. **A work item in flight** keeps its rows, and its next correction goes through the command where the session's plugin holds it. **Prevented: 10 of 21**, G3's first sort |
| A2. The issue's first option whole: the command also takes each rewrite, as operations in the grammar of *Rule changes*, and writes the row and the rewrites in one act | The rewrite of a *Phases* cell is a `from` and a `to` of a table row inside an item's indented value, a second grammar around text `Edit` already replaces and fails loudly on. The command makes no `Edit` call, so `hooks/edit-leaves-copies.py` no longer names the other places that hold the replaced words (G6). A fold's rewrites are the framer's and stand in the working tree before the row is written | rejected: it prevents the same 10 as A1 and no ground more, since what ties the row to the rewrite is the refusal and not who types the rewrite |
| A3. The issue's second option: the row names each part it rewrote by a coordinate, and the preflight reads whether the part changed in the row's commit | A branch is never rewritten, so a row whose commit left the part unchanged is refused at every later preflight, whatever a later commit repairs. Read as "changed since the row's commit", the read comes after the build and the rounds, and each refusal costs a repair commit and a second preflight. A row's cell as written today gives no such coordinate, and A2 of `agentory/threads/1797694830-preflight-refuses-record-faults/frame/plan.md` *Alternatives considered* found the reading of the cell's prose refusing records the inspector cleared | rejected: the same 10, each found one commit and one preflight later than A1 finds it. A1 takes this option's coordinate and reads it before the row is placed |
| A4. The issue's third option, the frame alone: every statement of the fact is rewritten in place, git is the history, and the row holds the decision's grounds only | The orchestrator rewrites each sentence of the frame that states the fact, in *Scope*, the scenarios and the handovers too. That rewrite took a framer spawn of three to six minutes after each round before #1939, and a sentence it misses contradicts the frame with no row to say which holds (`docs/running/the-agent-set.md` *What each party writes, and when*) | rejected: prevented 0 of 21. In each ground a part was left unrewritten, and this option adds parts to rewrite and removes the row that told the reader which statement holds |
| A5. The issue's third option, the row alone: no part is rewritten, and `agentic pr-body`, `agentic path`, `agentic pact` and the settle read the correction rows | Each reader would lay the row over its part: `agentic pr-body` over the lines of *Phases*, *Operational impact*, `## Removes` and `frame/questions.md` it copies, `agentic path` over a `Delivers` cell, `agentic pact` over an anchor row, and the settle over an operation's `to`. A script lays text over text only where the row holds the part's new text in a form, and a table cell holds no `to` of several lines. Of the 13 rows G4 read, one quotes its part's new text. A person who reads the plan itself still meets the old cell | rejected: on the records as they stand it prevents none, and with a form for the new text it is A2's input read by four readers in place of one writer |
| A6. The form stays, and the pull request says why | The 10 grounds of G3's first sort recur at the rate the reading measured, each after the build and the rounds have ended | rejected: G4 shows that in each of the 10 the orchestrator had named the part in the row it wrote, so the fact the refusal reads was on the page when the row was written |
| A7. The correction file is written in the item grammar of `skills/settle/rule-changes.md` *Rule changes* | A value of several lines needs its continuation lines indented four spaces, which a writer can get wrong; the grammar's reader names the line | chosen: the orchestrator and the framer already write this grammar in `## Rule changes` and `## Not verified`, and G6 shows the reader takes a field of several lines. An `aicd` block of `lib/fields.py` is rejected: each of its values is one line of a fixed shape |
| A8. The prefix row joins the rule's list of parts, and the command does not compare it | A correction that names the prefix row's words is placed while the row stands unrewritten, as at G3's fifth sort | chosen: the inspector's list already holds the row and the orchestrator's did not (G5), so the rule is made to agree. The row stands in the section every placed row changes, so no comparison of that section says whether the prefix row was rewritten |
| A9. After a fold, the orchestrator takes out the row it left uncommitted and places the correction row through the command | The decision as it was sent now reaches the plan only through the file's `grounds` field, so an orchestrator that leaves it out loses it | chosen: every correction row then passes H2's comparison, a fold's among them, where the framer's rewrites stand in the working tree. Keeping the hand-opened row of #1939 is rejected: it leaves the rows of a fold outside the refusal |
| A10. `agentic pr-body` stops copying the `Verified by` cells, so a correction row alone corrects them | The body's copy of *Phases* becomes a composed table where the command copies lines today, and a person who reads the body no longer sees how each phase was to be verified | rejected for this work: it changes what a person reads in every pull request body, which the issue does not ask. It is Q1 of `frame/questions.md`, with what it would have prevented |
| A11. This work item's `gaps.md` writes each open row's `Who must answer` cell in the openings of #2050's frame, before #2050 has merged | Were #2050 to change an opening before it merges, this memo's rows would be respelt once, at the merge of the release branch | chosen: #2050's frame leaves `lib/gaps.py`, `agentic unverified`, `agentic pr-body` and the settle reading a cell of either form, so the memo reads the same to this tree's readers, and it meets #2050's read with no respelling whichever item merges first. The orchestrator's reading of the frame at the spawn proposed it, and the framer agreed |
| Each further place, outside the policy root, that states how a correction row is written or lists the tools of `agentic`, beyond those `frame/design.md` G7 and *Scope* name | The searches of G7 are a sample by words | left to the build: the reader is the proofer, which reads each such place the build changed, in `trail/phases/phase-1.md` under `## What this phase found` |
| The count of the 21 grounds the built command refuses at S14's run | The frame's count, G4, was made by a probe that reads git, before the command exists | left to the build: the reader is the orchestrator, which writes the count into the first part of the pull request body, in `trail/phases/phase-1.md` under `## What this phase found`, with each ground counted named by its key in `kinds.tsv` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The orchestrator places each correction row through a new command, `agentic correct`, which refuses the row while a part of the frame that it names, and that a script reads, stands as the last commit holds it, and the orchestrator's rule says to rewrite the part first and to write no correction row by hand. *Scope* items 1 to 8 of `frame/design.md`; the three operations of `## Rule changes`; H1, H2, H3 and H4 | `bin/test tests/skills/test_correction.py tests/skills/test_agentic.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item, S14 of `frame/design.md`: the tree's `bin/agentic correct` run in a clone of Owlery under the builder's scratch directory, checked out at the parent of the first commit that holds each row of G4's table, with a correction file that names the part as the row names it, read for exit 1 and the line naming the part; then one of those runs again with the part edited, read for exit 0 and the row in the plan. Where the clone the build can read holds no such commit for a row, the phase record names the row, and the case of S2 for that part is its showing. The rule's text is held by the cases of S13, which read `skills/implement/decisions-after-the-frame.md` in the tree. For the second item, the count that run gives, which the phase record holds; the orchestrator writes it into the first part of the pull request body | 9e20ec590 |

## Overlap with the release

The tree this frame read, at the commit *Technical context* names, holds
the work of #2041, #2042 and #2043. The spawn names one other open item of
the release, and it meets this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2050, `1797714839-gaps-answerer-has-a-spelling`, whose frame was read on 2026-12-20, first in its own worktree and then as its branch held it committed | `docs/running/what-a-script-gates.md` *The checks*: this work adds a row to the table and #2050 changes the row of `skills/verify/scripts/gate_records.py`. #2050 also adds to the records arm a read of each open row of a judged work item's `gaps.md`, which reads the memo this work's build writes. This work changes neither `skills/verify/scripts/gate_records.py`, `agents/inspector.md` nor `docs/running/the-broad-gate.md`, which #2050 changes | #2050 | #2050's plan states this order, its build had begun when this row was written, and its route holds one review, so it is the likelier to be cleared first. This work then merges the release branch inside its own rounds, keeps in the shared section both the row it adds and the row #2050 changed, and meets #2050's read at its preflight. Its memo is written in #2050's openings from its first row (`frame/design.md` *Scope* item 8, H4), so that read refuses nothing for the cell's spelling and no row is respelt |

## Operational impact

- **A new command.** `agentic correct <item> <correction file> [--since <commit>]` places the orchestrator's correction rows. It adds no dependency, no environment variable and no config key, and it reads `git` as the other tools do.
- **Failure direction: it refuses more.** A wrong refusal stops one correction row until the orchestrator rewrites the part, drops the `corrects` line or names `--since`; each repair is the orchestrator's own and none waits on a person. It refuses nothing on what it cannot read: a part whose file the compared commit does not hold, as under a records root in the common git directory, is named as not compared and the row is placed.
- **Prompt budget.** It asks a person nothing.
- **What it reads.** The correction file, in the item grammar of `skills/settle/rule-changes.md` *Rule changes*; the paths and level-2 headings of the work item's frame files; five parts of the frame against a commit's copy. It reads no row of *Judgments of the run* for what it says. Whether a part no line names states the fact stays the inspector's judgment, at step 4 of `agents/inspector.md` *Order of work*.
- **Work in flight, and older builds.** A plan written under an earlier release is taken as it stands, and its hand-written rows are neither changed nor refused. A session on an earlier release of the plugin has no such command and writes its rows as before; the rows read the same to every reader.
- **Platforms not tested by the build.** The build runs the cases on the one machine of the run. The pull request's checks run the suite on Linux and on Windows (`.github/workflows/test.yml`), and no party of the run runs the command on Windows by hand.
- **The version.** This pull request carries no version move: the release branch's version file already names the release, as `git show origin/<release branch>:.claude-plugin/plugin.json` prints.
- **The merge of the release branch.** Where the release branch holds #2050 when this branch merges it, the records arm reads this work item's `gaps.md` at the preflight, and the memo is written for that read (`frame/design.md` H4).
- **What it removes.** `frame/design.md` `## Removes`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-20 | What did the reading of the frame against the issue propose? 2 proposals: 2 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `5cfb10cd0`, read before this commit; the framer folded both proposals into the working tree before the frame's first commit, so this commit holds the frame with its fold. P1: #2050 merges first, since #2050's plan states that order for the pair and its build had started, and `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in* has the orchestrator choose where two plans disagree. P2: this work's `gaps.md` is written in #2050's openings from its first row, which removes the cost the frame gave for that order. The issue's options, their cost per correction, the work in flight and the count of the 21 grounds stand in *Alternatives considered* A1 to A6 and *Operational impact*. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
