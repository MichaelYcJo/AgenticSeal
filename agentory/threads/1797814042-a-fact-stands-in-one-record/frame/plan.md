# Implementation Plan: a fact decided after the frame stands in one record, a leftover in one record, and a memo line a script reads is written by a command (#2065)

## Technical context

The tree as read at `7616bad68`.

- `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* and `skills/implement/SKILL.md`
  *Document layout*: the rule of a decision after the frame and the
  reading of the frame (`frame/design.md` *Grounding*, G1 and G4).
- `skills/implement/scripts/correction.py`, registered in
  `skills/implement/scripts/agentic.py#TOOLS`: the command that goes (G4).
- `lib/answerer.py`, `lib/gaps.py`, `lib/closed_row.py`,
  `skills/verify/scripts/gate_records.py` and
  `skills/implement/scripts/close_row.py`: the memo's openings, its reader,
  the records arm and the command that closes a row (G7).
- `skills/settle/scripts/settle.py`: the settle reads every row of
  *Judgments of the run* alike and keeps a directory while its memo holds
  an open row (G5).
- `skills/code-review/pr-first-part.md` *Orchestrator: the pull request
  body's first part*: `pr.md` holds no leftover (G6).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The frame is rewritten in place after its commit, every statement of a decision's fact in every frame file, and no correction row stands (H1) | The orchestrator misses a sentence that states the fact in other words, and two statements of the frame disagree with no row to say which holds; a round or the inspector names it as a defect of the frame | chosen: the issue's item 1 and the owner's decision on #2064. Each of the 19 grounds of G2 on a correction row was a disagreement between the row and a cell, so the row never told a reader which held without a withhold first. The search of the paragraph opening **A commit that changes a statement reaches every statement of the fact** and the `PostToolUse` hook on `Edit` (G3) find the other statements before the commit |
| A2. The frame is frozen at the spawn, and every later decision is appended to one log | Each reader of a part lays the log over the frame: `agentic pr-body` over the sections it copies, `agentic path` over a `Delivers` cell, the records arm over `## Rule changes`, the crafter over each cell it builds to. A person who reads the plan meets the old cell | rejected: it is A5 of `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` *Alternatives considered*, rejected there because a script lays text over text only where the log holds the part's new text in a form, and it keeps the pair the issue removes |
| A3. The correction row and `agentic correct` stay as they are | The two groups of G2 recur, each after the build and the rounds | rejected: #2064's table shows 8 of 12 Owlery work items with two verdicts or more after `v0.64.0`, which shipped `agentic correct`; refusing the pair sooner did not lower the rate (G3) |
| A4. Correction rows go, and the orchestrator rewrites only the parts a script reads | A sentence of *Scope*, a scenario or a handover keeps the old fact, and nothing says it no longer holds | rejected: it leaves the frame contradicting itself in the parts an agent reads |
| A5. A decision's grounds stand in the record it came from and in the rewrite's commit body, and a choice between approaches in the frame's own row of *Alternatives considered* (H1) | A decision with no record of its own, such as a remark the owner made in the session, has its grounds only in a commit body, which the settle's dry run does not print | chosen: `skills/core/SKILL.md` *The rule a mechanism is kept against* sends history to git, and the orchestrator's commit body already holds the account of its search. The round record, the phase record and the issue comment already hold the grounds of the other kinds of decision |
| A6. Each decision after the frame keeps a row of *Judgments of the run*, without the correction row's opening, holding its grounds | The row states the decision a second time beside the rewritten cell, and the two drift | rejected: it is the pair the issue removes, renamed |
| A7. Each leftover stands in the one record of whom it waits on: the memo for a run or a later act, `frame/questions.md` for a person, its close block for a finding (H2) | A reader that wants every leftover reads two files and the close blocks; `agentic unverified` lists no person's item | chosen: each leftover is written once, and the issue's *Done when* item 1 holds. It removes the opening `a person, Q<n>` and its resolution, and changes no reader of `frame/questions.md`: `agentic pr-body` already quotes each person's row above the changelog (G6) |
| A8. The memo is the one file of every leftover, a person's act and run among them, and `frame/questions.md` holds questions alone | A memo row for a person keeps the released directory at every settle until someone closes it in the tree (G5), which the person, acting outside the run, rarely does; `agentic pr-body`, the merge rule of `docs/running/the-run.md` *The run* and the act rule all move to the memo | rejected: it moves more readers than it removes, and holds directories open on acts nobody closes in the tree |
| A9. A new file holds every leftover, and the memo, `frame/questions.md` and the close blocks cite it | `agentic unverified`, the settle, the records arm and `agentic pr-body` all move to read a fourth kind of record | rejected: a new record and four moved readers to state facts that each already stand once under A7 |
| A10. The records arm reads the old opening `a person, Q<n>` as a second spelling of a kind that may stay open | A memo row for a person keeps standing beside its row of `frame/questions.md`, the pair A7 removes | rejected: no memo of this tree holds the opening (G8), and a memo of a work item in flight closes the row `` recorded in `frame/questions.md` `` once (H2) |
| A11. A command writes each memo line the three readers read exactly: `agentic open-row` and the two new forms of `agentic close-row` (H3, H4) | A party edits a memo line by hand after the command wrote it, and the records arm refuses it at the preflight as it does today | chosen: the memo's lines stand on 26 withhold grounds since `v0.60.0` (G2) and on the issue's item 4, which removes the hand-spelled openings where a command writes them. The command composes the opening from a kind and a coordinate it resolves, as `agentic close-row` does for a closed row, which is the issue's own model |
| A12. A command also writes each other line the three readers read exactly: `routing.md`, the frame's mark and `## Rule changes`, a round record, `inspection.md` and `pr.md` | Each command writes a record its one writer composes whole at one step, and the words of a finding, a rule or a verdict stay that writer's; `inspection.md`'s form changes under #2066 | rejected: G2 shows no ground on such a line's form since `v0.60.0`, so each command would be a mechanism with nothing caught to its name, which `skills/core/SKILL.md` *The rule a mechanism is kept against* refuses to keep. H5 names each such line with its writer |
| A13. Commands that place a party's hand-written line and refuse it before the record holds it, as `agentic correct` placed a row | The party still spells the line, and the refusal only comes sooner | rejected: #2064's reading of 0.64.0 shows refusing sooner did not lower the rate; H3 and H4 compose the spelling from their arguments |
| A14. `agentic open-row` is a module of its own, `skills/implement/scripts/open_row.py` | Its memo writing repeats what `close_row.py` already does | chosen: opening a row judges a kind and resolves a coordinate, a subject `close_row.py` does not answer for. What both share is the build's (the first row of `left to the build` below) |
| A15. `agentic close-row`'s `--record` and `--taken-at` forms join `skills/implement/scripts/close_row.py` | The module grows past one form | chosen: each form closes a memo row and writes one of the two closing openings, which is the module's one subject. Rejected beside it: a module of its own for the two forms, which would repeat the row's search, the memo's read-back and the replacement of the file |
| A16. `agentic close-phase` writes each Status cell of `## Phases` | A builder leaves a Status cell empty or breaks the table, and the records arm refuses it at the preflight | rejected on the orchestrator's reading of the frame at the spawn: the cell stands on two grounds of G2, and the records arm's `phases` and `status` reads already refuse both before the inspector reads them, so a module, its cases, a `TOOLS` entry and agent text would buy nothing the preflight does not hold |
| A17. `agentic judgment` writes each row of *Judgments of the run*, the prefix, stop and restart rows through flags that compose their openings | The orchestrator misspells an opening a script reads, and `agentic pr-body` or `agentic close` names it | rejected on the same reading: no ground of G2 names a row of the table by its form (the prefix row's one ground names what it said), and phase 1 takes the correction rows, the homes of findings moved out of the run and the answers after the batch out of the table |
| A18. `agentic question` adds a row of `frame/questions.md` and writes an answer | A writer misnumbers a row or names no option, and `agentic pr-body` refuses it | rejected on the same reading: no ground of G2 names a row of `frame/questions.md` |
| A19. This work item follows H1 from its frame's commit: no correction row is written for it | The orchestrator's tree rule changes at phase 1's commit while the installed plugin it spawns from still teaches the row | chosen: the issue's *Done when* item 1 reads "the frame has no correction rows", and this frame is one. The orchestrator reads this repository's tree as its rule (`CLAUDE.md`), so the rewrite in place is its act from the start |
| A20. The settle's dry run prints the commits that changed a released frame after its commit | A new reader for what no settle has asked for | rejected: `agentic path` already draws each commit that changed the frame, with the headings it changed, in the pull request body, and the settle reads the records it removes in git |
| A21. The memo's refusals stay once the commands write its lines | A refusal now catches only a hand edit after the command | chosen: nothing stops an `Edit` of a record, and each command reads its row back through that same reader, so the reader is one piece of code with two callers. Rejected beside it: dropping the refusals, which leaves a hand edit to the inspector |
| A22. A frame's `## Rule changes` `to` and its document stay two statements | A round changes the document's sentence, and the `to` must be rewritten in place | chosen: the settle reads the operation and the records arm compares it with the document, so the pair is the form; H1's rewrite in place reaches the `to` like any frame statement |
| A23. After the frame's commit, a cell of the frame's tables is rewritten in place with `Edit`, as every frame statement is (H1), and no command writes it | An `Edit` drops a cell separator, and the records arm refuses the table at the preflight, as at the one such ground of G2 | chosen: a rewritten cell holds the decision's own words, which no command can compose, and a command that took the words would be A2 of `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` *Alternatives considered*, rejected there |
| The unit that reads and writes a row of the memo's table, and whether `open_row.py` and `close_row.py` share one under `lib/` | The two commands escape a pipe differently | left to the build: each command reads its row back through `lib/gaps.py` and refuses a row it does not return as written (H3, H4), so no reader breaks on where the unit stands |
| The text and the order of each command's refusal lines | A person reads a refusal worded otherwise | left to the build: no script reads the lines, and the exit code is what H3 and H4 state |
| Each place outside the policy root, beyond the files G8 printed, that states a fact this work changes, and each census case that lists the commands, such as `tests/skills/test_agentic.py`'s and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py#READERS` | A sentence keeps the old fact, or a census misses the new command | left to the build: the proofer reads what the build took, in `trail/phases/phase-N.md` under `## What this phase found` of the phase that changes the place |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A decision made after the frame's commit is written into the frame in place, with no correction row and no `agentic correct`, and a leftover finding's home and an answer after the batch take no row of *Judgments of the run*. *Scope* items 1 to 6 and 13; operations 1 to 12 of `## Rule changes`; H1 | `bin/test tests/text tests/behaviour -q`; `bin/test tests/skills/test_agentic.py tests/skills/test_close_blocks.py -q`; the `Fast checks` key's command. `git grep --no-color --no-line-number -F -e 'Which frame statement this corrects' -e 'agentic correct' -e 'correction.py' -e 'correction file' -- . ':!agentory/threads' ':!tests'` prints nothing. For the issue's *Done when* item 1 and S1 to S7: cases reading `skills/implement/decisions-after-the-frame.md`, `skills/implement/SKILL.md`, `agents/*.md` and `templates/records/sdd-plan.md` in the tree; the tree's `bin/agentic --help`, read for no `correct` line, and `bin/agentic correct a b`, read for exit 2. The orchestrator takes the run of what a party does under the text, since the party is the orchestrator itself: each decision it makes for this work item after the frame's commit stands rewritten in place, and `git grep -n -P '^\x7c \d{4}-\d{2}-\d{2} \x7c Which frame statement this corrects' -- agentory/threads/1797814042-a-fact-stands-in-one-record/frame/plan.md`, which reads the rows of *Judgments of the run* and not the frame's own quotes of the words, prints nothing at its preflight | d2ce3b601 |
| 2 | H1 | A person's item stands in `frame/questions.md` alone, and the memo no longer takes the opening `a person, Q<n>`. *Scope* items 7 and 8; operations 13 to 15; H2 | `bin/test tests/lib/test_answerer.py tests/skills/test_gate_records.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. `git grep --no-color --no-line-number -F 'a person, Q' -- . ':!agentory/threads' ':!tests'` prints nothing. For S8 on the real path: in a clone under the builder's scratch directory, checked out at the phase's commit, this work item's memo given an open row whose cell opens `a person, Q1`, then `python3 skills/verify/scripts/gate_records.py --base <the release branch's commit>` run there, read for a non-zero exit naming the row; then the row closed `` recorded in `frame/questions.md` ``, and the same run read for no line that names the row | bb6d0a781 |
| 3 | H2 | The builder opens each memo row through `agentic open-row`, and the orchestrator closes each through `agentic close-row`, so no memo line a script reads is spelt by hand. *Scope* items 9 to 12; operations 16 to 19; H3 and H4 | `bin/test tests/skills/test_open_row.py tests/skills/test_close_row.py tests/skills/test_agentic.py tests/skills/test_gate_records.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's *Done when* item 2 and S9 to S14: the builder writes this phase's own rows of this work item's memo with the tree's `bin/agentic open-row`; in a clone under its scratch directory it closes one row with `bin/agentic close-row --record` and one with `--taken-at`, then runs `python3 skills/verify/scripts/gate_records.py --base <the release branch's commit>` there, read for exit 0. The issue's *Done when* item 3 is a promise a later act first applies: the reading before the merge is `git ls-files docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py`, which prints the probe; the later act is its run over this repository and Owlery after the release; the party that takes it is the owner | 7c20cd5e2 |

## Overlap with the release

The other items of the release were read with `gh issue view` on
2026-12-21, and no frame of theirs was committed then (`routing.md` *Why
this way*).

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2066 | `agents/inspector.md` step 4, which this work rewrites for the correction rows and the memo's kinds, and `docs/running/the-broad-gate.md` *What the gate runs*, where operations 10, 13, 14, 16 and 17 state what the records arm reads and what stays the inspector's | #2065 | #2066 moves to the preflight the record forms that remain after this work, so it reads this work's forms; the milestone's description orders it so |
| #2067 | `docs/running/the-broad-gate.md` and `agents/inspector.md`, where #2067 changes the broad run's evidence | #2065 | This work changes no line of the broad run's record, which H5 leaves to `agentic gate`, so the later item merges the release branch over text this work has already settled |
| #2068 | `docs/running/the-run.md` *The run*, where operation 1 puts a finding's home in its close block, `skills/code-review/orchestration.md` and `agents/proofer.md` | #2065 | #2068 closes a `should` `deferred` by default, and the home H2 gives such a finding is its close block alone |

## Operational impact

- **New commands.** `agentic open-row`, and the `--record` and
  `--taken-at` forms of `agentic close-row`. They add no dependency, no
  environment variable and no config key, and read `git` as the other
  tools do.
- **A removed command.** `agentic correct` is gone. A session that calls it
  meets `agentic`'s refusal of an unknown subcommand, at exit 2.
- **Failure direction.** `agentic open-row` and the new forms refuse
  before they write: a wrong refusal stops one row until its writer
  repairs the argument, and no refusal waits on a person. The records arm
  refuses one thing it passed before, a memo row whose cell opens
  `a person, Q<n>`, and the repair is the closing of H2. `agentic
  correct`'s refusal is gone, so nothing refuses a rewrite that misses a
  statement before the round reads it.
- **Prompt budget.** None of the changes asks a person anything.
- **What each command reads.** `frame/design.md` H3 and H4, and the rows of
  `docs/running/what-a-script-gates.md` *The checks* that operations 18
  and 19 write. Whether a row's kind is the item's stays the inspector's.
- **Work in flight, and older builds.** A plan written under an earlier
  release keeps its correction rows; the orchestrator of this release
  rewrites in place each statement a row corrects before its next spawn,
  and leaves the rows. A memo holding `a person, Q<n>` meets the records
  arm's refusal at its next preflight, and closes the row as H2 states. A
  session on an earlier release has none of the new commands and writes
  each line by hand, which every reader reads as before.
- **Platforms not tested by the build.** The build runs the cases on the
  run's one machine. The pull request's checks run the suite on Linux and
  Windows (`.github/workflows/test.yml`), and no party of the run runs the
  commands on Windows by hand.
- **The version.** This pull request carries no version move: the release
  moves its version in a pull request of its own (`routing.md` *Why this
  way*).
- **What it removes.** `frame/design.md` `## Removes`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | What did the reading of the frame against the issue propose? 3 proposals: 1 agreed, 2 agreed with a change, 0 rejected. | The frame read is the framer's first hand-back, read uncommitted in the worktree; the framer folded the three proposals before this work item's first commit, which holds the frame as folded, so no commit holds the frame the reading read, which departs from the order of the commits the section gives. The proposals: drop `agentic question`, since no withhold ground named a row of `frame/questions.md` (A18); weigh `agentic judgment` and `agentic close-phase` by the same test (A16, A17); cut `frame/design.md` to what the build and the rounds act on. The issue's body was folded to the memo's lines before this commit, as its comment of 2026-12-21 records. The issue's *Done when* item 1 is held by S1 to S8 and phases 1 and 2, its item 2 by S9 to S14 and phase 3, its item 3 by phase 3's *Verified by* cell as a later act of the owner. `## Removes` removes tests, so the route keeps the default of three. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-21 | Which prefix the pull request's title takes: `feat:`. | The builder and the orchestrator meet a new command, `agentic open-row`, and two new forms of `agentic close-row`, and `agentic correct` goes, so a party that ran it meets a refused command; something new to meet and something removed are a change to what an agent does, whatever the issue's `refactor:` title. | `skills/commit-pr-convention/SKILL.md` |
