# Implementation Plan: the orchestrator tells the person where each issue of a run stands, in words that name no record, check or verdict (#1869)

## Technical context

The tree as read at `79174268e`.

- `skills/implement/orchestration.md`, the orchestrator's half of the
  implement skill, read whole by the orchestrator (G6): its opening
  paragraph, *Orchestrator: the order inside a ticket* for where a work
  item stands, and *Under agentic* for what waits on the person (G7). The
  home is a section of its own here (*Scope* item 1, H1).
- `skills/code-review/orchestration.md`, `skills/code-review/gate-to-pull-request.md`
  and `skills/verify/orchestration.md`, whose openings take the citation of
  *Scope* item 3 (G6, G7).
- `skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는
  것*, which the home cites and does not restate (G5).
- `skills/code-review/scripts/run_path.py` and
  `skills/code-review/gate-to-pull-request.md`, read for the steps of a run
  (G10); neither changes.
- `docs/running/the-run.md` *The run* and
  `docs/running/the-review-and-parity-arms.md` *The declaration, and where
  the check went*, changed through `## Rule changes` (G12).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A section of its own in `skills/implement/orchestration.md` that states what the person is told during a run (H1, H2), with the steps' words, the words left out, the shape of a failed step's report and an example | A report the orchestrator writes against the text can still slip a record's word in; the person asks back once, and the case of *Scope* item 5 holds only the text, so the run on the real path of *Phases* row 1 is what reads a report | chosen: the issue asks for one home the orchestrator works from, and the orchestrator already reads this file whole in every run (G6); what failed is a judgment of meaning, which a text guides and a script cannot make (`skills/core/SKILL.md` *The first value: efficient development through the IADD process*) |
| A line of `agentic path`'s output carries the status, as the issue's *Asked* offers to weigh | After a refused merge, which leaves no record (G3), the line says the merge is the step in progress and that nothing waits on the person, while the run waits on them. The drawing names steps by their records' kinds (G2), so plain words need a second vocabulary in the script and its pins beside the one the body's section and `docs/forms/the-inspection.md` number steps by. After a held-back final check, the line can only copy the reason in the record's own words, so the issue's second *Done when* line fails. And the line reaches the person only where the orchestrator runs the command for each issue and copies it into each reply, which a text has to say anyway | rejected |
| A `Stop` hook that prints each issue's status after the reply, as the stamp is drawn (`docs/checks/the-stamp.md`) | The hook reads records alone, so it has G3's blind spot. It fires at the end of every turn of every session in a repository that holds the records root, a run or not, and it would have to find the request's issues across the worktrees of the clone, since no record names a request. It cannot say what failed in plain words, for the reason of the row above | rejected |
| The home in `docs/running/the-run.md`, through `## Rule changes` | The settle after the release writes it, so no run of this release works from it, and the issue's first *Done when* line is unmet when the pull request opens. Editing it in place is for a work item whose subject is the policy root (`skills/implement/SKILL.md` *Document layout*), and this one's subject is the orchestrator's procedure in `skills/` | rejected |
| A file of its own, such as `skills/implement/reporting.md`, by `agents/framer.md` *A new subject lives in a module of its own* | The orchestrator reports in every reply of every run, so the file is opened in every run beside the half it already reads whole: one more read and one more pointer, for text that the reports of *Under agentic* stand beside today | rejected |
| A fixed sentence for each moment, as AI-DLC's reviewer protocol gives one (G8) | A run holds several issues at different steps at once, and a sentence for one moment says where one issue stands; the person still pieces the run together. A failed step's report has to name what failed, which no fixed sentence holds. The home keeps AI-DLC's once per round, never once per finding (H2 part 5) | rejected |
| One citation in the opening of each other file outside the policy root (*Scope* item 3) | A reader who meets a report sentence deep in a file, such as a row of `agentic pr-wait`'s exit table, has no pointer at that row; the orchestrator, which reads each such file whole (G6), meets the opening first | chosen: it reaches every report sentence of the file with one sentence, and adds no second pointer that each later edit of a sentence has to keep |
| A citation at each report sentence of G7 | Rows of `skills/code-review/gate-to-pull-request.md`'s exit table and sentences that cases under `tests/text/` pin take a clause each, and each new report sentence needs its own clause or reads as outside the home | rejected |
| G5's section stays the home of the rule against the repository's own words in a conversation, and the home cites it for the words of a run (H2 part 4) | A reader of the home alone meets the list of a run's words without the general test G5's section gives | chosen: the premise is that G5's section governs every answer to the user, a run or not, which the skill's `description` states (G5, read); moving the rule into the orchestrator's half would leave every other conversation without it |
| G5's section moves into the home | A conversation outside a run, such as `/agentic:update`'s answer, loses the rule | rejected |
| The step that ended last and the step in progress read only from the records, as `agentic path` marks one (G2) | While a crafter builds part 2, the records still show part 1 as the last step closed and no record of part 2, which agrees; but after a refused merge the records show nothing waiting (G3) | rejected: H2 part 2 reads the records beside the spawns the orchestrator has running and what it was refused |
| Where the home stands among the sections of `skills/implement/orchestration.md` | | left to the build: each citation names it by H1, and no reader reads it by its position |
| Each further place outside the policy root that tells the person something during a run, which G7's search, a sample, did not print | | left to the build: the proofer reads, in `trail/phases/phase-1.md` under `## What this phase found`, each such place the build met and whether it took the citation of *Scope* item 3; a further place inside the policy root is no such row, and reaches the frame as a gap |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The orchestrator's text that says what the person is told at each step of a run, each other text that reports to the person pointing at it, and the case that holds both. *Scope* items 1, 2, 3 and 5; H1 and H2. *Scope* item 4 is the frame's `## Rule changes`, and the build writes neither of its files | Suites: `bin/test <the case's file> -q`; `bin/test tests/text -q`; `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`; `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q`; `uvx ruff check <the case's file>` and `uvx ruff format --check <the case's file>`. The issue's first *Done when* line: the case of *Scope* item 5, reading `skills/implement/orchestration.md` and each file of *Scope* item 3 in the tree; for the two places of *Scope* item 4, the round that reads the operations of `## Rule changes` holds the rule before the merge, the settle after the release that carries this work first applies it, and the settling session takes that act. The issue's second *Done when* line: the case reading H2 part 7 against H2 part 4 in the tree, and a run on the real path, a session started on the branch's tree with the plugin loaded from it, given a work item whose newest final check held the work back, writing its report to the person, which is read for each kind of word H2 part 4 lists and for what failed and what comes next. That run starts a session, so the orchestrator takes it | dc14dc274 |

## Overlap with the release

The spawn names #1870, #1960 and #1954 as the release's other work items,
read from their issues on 2026-12-13; no frame of theirs was committed then.
#1954 changes what the inspector's re-run reads, in `agents/inspector.md`,
which this work neither changes nor reads, so it does not meet this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1870 | `skills/implement/orchestration.md`: its *Done when* asks that the orchestrator's text say which correction is kept and how often the person is asked, which may take a section of this file and its opening paragraph, where *Scope* item 2 adds the home; and `docs/running/the-run.md` *The run*, whose paragraph on a remark the owner raises during the run is #1870's subject and whose merge paragraph *Scope* item 4 changes. What #1870 has the orchestrator tell the person about a kept correction is a report under H2 | #1869 | This work's diff is a section and three sentences in known places. Merged first, its home is in the release branch when #1870's rounds run, so a report sentence #1870 writes cites it inside rounds #1870 spends anyway; in the other order this work's rounds would have to find and cite #1870's sentences after it merged |
| #1960 | `skills/code-review/gate-to-pull-request.md`, whose opening *Scope* item 3 changes, where the issue's second option puts a read of the closing records before the pull request opens; that option is a check on the text of every work item's closing records, which reads the records this work adds | #1869 | An item that adds a check reading what other items add merges after them, so its rounds read the release's records as they stand. Where #1960 takes its first option, a sentence of the inspector's definition, the two do not meet and the order costs nothing |

## Operational impact

In every repository that installs the plugin, an orchestrator that reads
this release's `skills/implement/orchestration.md` ends each reply during a
run with one line per issue of the request, in plain words (H2). No
migration, no configuration key and no dependency. The rule refuses and
lets through nothing: a report that breaks it costs the person a question
back, and no gate reads it. It puts no question to the person, so its
prompt budget is none. It is text, and no platform was left untested. No
script reads the form it adds.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-13 | What did the reading of the frame against #1869 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `df6002ba7` against #1869's body, its *Asked* and its *Done when*. The home is one text the orchestrator works from (*Scope* item 1), the other texts cite it (*Scope* items 3 and 4), `agentic path` was weighed (*Alternatives considered*), and the second *Done when* line's report after a withheld inspection is held by H2 part 7 and the run of *Phases* row 1. Row Q1 of `frame/questions.md` waits on the person's look, so the merge of this item is left to the person while it stays open, as *Under agentic* states. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-13 | Which frame statement this corrects: `frame/design.md` *Data & interfaces* H2, part 3, the table of the words for the steps. What holds in its place: the table is closed, so a report gives a step no other name, and it holds, beside the rows H2 part 3 lists, these rows: the orchestrator's runs on the real path, "trying the change as it will be used", and the fix a failing one causes, "fixing what that try found"; the drain of the rows, the preflight and the body's dry run before the final check, "getting ready for the final check"; the repair after the final check held the work back or could not decide, "fixing what the final check found"; the repair after the full test run failed, "fixing what the full test run found"; and the repair after a check of the pull request failed, "fixing what the pull request's checks found". The home's example names its step in progress by the row for the repair after the final check. Each of these words is a default of row Q1 of `frame/questions.md`, as the other rows' words are. | Round 1's finding 1 (`round-1#1`, committed at `72bccea03`, `frame gap`): the steps of a run the table lacks are listed there from `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 and the exits of `skills/code-review/gate-to-pull-request.md`, and the home's example already names one of them. The words a person reads are row Q1's to settle, so the orchestrator gives the missing rows defaults in the form of the rows H2 part 3 gives, and sends no framer: the choice between words is the person's through Q1, and closing the table keeps the rule the build wrote. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-13 | Which frame statement this corrects: `frame/plan.md` *Technical context*, the bullet naming `skills/code-review/scripts/run_path.py` and `skills/code-review/gate-to-pull-request.md` as read for the steps of a run and saying neither changes. What holds in its place: `skills/code-review/scripts/run_path.py` is read for the steps of a run and does not change; `skills/code-review/gate-to-pull-request.md` is read for the steps of a run, and its opening takes the citation of *Scope* item 3. | A nit of round 1 (`round-1.md` *Nits*, committed at `72bccea03`): the bullet contradicts *Scope* item 3, whose citation the build wrote into that file's opening. | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **A nit obtains no fix pass, no round and no spawn** |
| 2026-12-13 | Which prefix the pull request's title takes: `feat:`. | The orchestrator gains a rule for what it tells the person at each step of a run, a behaviour no text gave it before | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-13 | Which order #1869, #1870 and #1960 merge in, where this plan's *Overlap with the release* puts #1869 first: #1870 merged first (pull request #1963), #1960 merges as soon as it is cleared, and #1869 merges after both, once the person has answered row Q1 of `frame/questions.md`; the person answered it on 2026-12-13 and gave this item's merge to the orchestrator. | #1870's plan states #1870 first, the opposite order for that pair; and #1869 cannot be merged before the others, because row Q1 waits on the person's look, and the orchestrator runs no merge while that row stays open (`skills/implement/orchestration.md`, its paragraph opening "Work whose done is a person's eye"). #1960's plan leaves its order free, and its check reads only the directory of the work item `agentic pr-body` runs on, so it reads none of this item's records before this item's own run, and the grounds of this plan's row on #1960 do not hold. This branch merges the base once both have landed, before its next broad run. | `skills/implement/merge-order.md`, its paragraph opening "Where several work items of the release run side by side" |
