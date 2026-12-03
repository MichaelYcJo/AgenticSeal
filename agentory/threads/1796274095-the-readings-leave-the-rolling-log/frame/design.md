# Design: the readings leave the rolling log (#1546)

## Grounding

The tree as read at `d7bdf3efc`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The readings stay, because G1 shows they caught; the rolling log, its roll and the `log: measurement` milestone go, because G2 shows they caught only their own failures. *Scope* items 1 and 5 stand on it |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | The subject of this work is the code that posts and gathers a reading, so each rule it changes in `docs/` is an operation of `## Rule changes`, and the settle after the release writes it. The issue's second *Done when* item is met for `docs/running/measuring-a-run.md` when the settle writes operations 1 to 3 (*Scope* item 7) |
| `skills/settle/rule-changes.md` *What this plugin checks, and what it does not* | A `check:` line naming a deleted file is excused only inside a section that a pending `remove` with no `from` takes out. So operation 8 removes *A label answers what it is about* whole and operation 9 states its kept rules again, and phase 3 can delete the two test files it cites (G8) |
| `docs/running/the-run.md` *The run* | An act that leaves the machine waits for the person unless a plugin document orders it of a run. A comment on the work item's own pull request is such an ordered write, so the run posts the reading. The acts on the tracker that end the log are ordered by no document, so they are a person's row (`frame/questions.md` Q1) |
| `docs/releasing/issues-and-milestones.md` *A milestone answers when, and takes four shapes* | A milestone answers *when*. The durable ledger is no work, so it leaves `log: measurement` for no milestone. #1554 is work with no release yet, so it goes to a `backlog:` milestone; #1718 went to the goal milestone 143 by the owner's answer of 2026-12-03, which schedules it with that goal. Q1 holds the acts |
| `docs/releasing/release-checklist.md` *The release pull request* | The release still posts what no session posted, before the owner merges. The reason changes: the merge's push publishes the note that gathers the readings (operation 12) |
| `README.md` *What runs on your machine* and `CONTRIBUTING.md` *House rules* | `agentic cost --post` is a network write a person or a session starts. Its row names what it reads and writes, and nothing it sends carries repository contents, paths or prompts. *Scope* item 3 rewrites the row for the new destination |

**G1, the readings caught (executed).** Each `flow-measurement` issue's timeline was listed with `gh api repos/MichaelYcJo/AgenticSeal/issues/<n>/timeline --paginate`, keeping the `cross-referenced` events, on 2026-12-03. These issues cite a rolling log's comment as the evidence they were filed on, and each closed as completed:
- #637 to #642, filed 2026-09-28 from a sweep of every log from #89 to #629 (each body ends "Derived from the 2026-09-28 sweep of every flow-measurement log").
- #1440, #1441, #1442, #1443 and #1444, filed 2026-11-08 from the readings on #1298, #1380, #1414 and #1424.
- #1459, from #1424's reading of a six-line fix that cost four agents.
- #1723, from the comments on #1665, #1670, #1687 and #1700, which held no count of the reading at the spawn.

So the issue's sentence that no record shows a comment leading to a change does not hold. What caught is the reading's content, read across releases. Where it is read from is free to change.

**G2, the container caught only itself (executed, same listing).** The issues that cite a rolling log about the log itself are #136 (two logs, one deleted at each release), #155 (the roll guessed the next version), #198 (a log closed empty), #515 and #524 (a label description failed the roll's job), #1439 and #1451 (logs closed with no reading), #1479 (a reading posted twice) and #1546. Each is a cost of keeping the container, and none is a defect of the work the readings measure.

**G3, the milestone's open issues (executed).** `gh issue list --milestone "log: measurement" --state all` on 2026-12-03 lists six open issues: #1799 (the rolling log after 0.49.0), #1464 (the ledger, labels `flow-baseline` and `measurement`), #1734, #1718, #1555 and #1554. The milestone is number 8, with 6 open and 117 closed. The owner's comments of 2026-12-02 on #1734 and #1555 move them there and say "A case is added only where a real run shows a failure that the review chain missed. A judge that scores records is not built." #1718 and #1554 were milestoned there on 2026-12-01 at 07:13 with no comment (`gh api repos/MichaelYcJo/AgenticSeal/issues/<n>/timeline`).

**G4, the readings land after the pull request merges (read).** The four comments on #1799 of 2026-12-03 each name their work item's merged pull request (#1801, #1802 and #1803 among them). The run's reading is posted when its pull request already exists.

**G5, a branch can hold several pull requests (executed).** `gh pr list --head <branch> --state all --json number,state` printed `#1803 MERGED` for `feat/1584-the-checks-clone-the-release-that-composed-the-records`, `#1674 MERGED` and `#1684 MERGED` for `feat/1583-merge-owes-what-it-can-catch`, and `#987 MERGED` and `#983 CLOSED` for `docs/978-the-placeholder-s-emblem-has-no-assets-entry`. It printed `[]` for this work item's branch on 2026-12-03. The selection in H2 answers each of these shapes.

**G6, a comment says who wrote it (executed).** `gh api repos/MichaelYcJo/AgenticSeal/issues/1799/comments` gives each comment an `author_association`, `OWNER` for every reading posted so far. The same endpoint answers for a pull request's conversation: it printed `[]` for #1803.

**G7, the sizes (executed).** Summing the comment bodies of sixteen logs: the largest was #1458, 41 comments and 48,235 characters; the others held 453 to 19,555. `gh release view <tag> --json body` gave notes of 6,110 to 31,199 characters for v0.42.1 to v0.49.0. A note and its readings fit GitHub's limit on a release body in every release read, and *User scenarios & acceptance* row S14 answers the release that would not fit.

**G8, the two test files are cited only in one section (executed).** `git grep -n 'test_roll_flow_measurement_issue\|test_a_release_rolls_the_flow_measurement_issue' -- docs` prints two `check:` lines of `docs/releasing/issues-and-milestones.md` *A label answers what it is about, and survives the move*. `agentic rules --check` gates inside `tests/behaviour/test_this_repository_passes_its_own_checks.py` (`.github/workflows/hygiene.yml`'s comment) and excuses a refused line only under a pending `remove` with no `from` (`skills/settle/scripts/rules.py` docstring).

**G9, the illustrative version's argument stands in the rolling log's paragraph (read).** `docs/releasing/issues-and-milestones.md`'s paragraph that opens **A rolling log is titled after the version it rolled from** argues the illustrative `1.2.3`. `tests/behaviour/test_release_hygiene.py` points its refusal's message and comments at that paragraph. `docs/releasing/release-checklist.md` *What a release pull request is held to* names the exemption and says it is "argued where the rule is". Operation 13 moves the argument there, and *Scope* item 6 points the test at that section, which names the exemption already at `d7bdf3efc`.

**G10, the publish step already reads each pull request of the release (read).** `.github/scripts/publish_release_note.py#merged_pulls` asks `gh pr view` once per `(#N)` squash subject of the tag's range. Its docstring says the summary adds no way to fail and the note is never republished. The workflow's permissions block grants `contents: write` alone.

**G11, the section heading stays (read).** *Measure the run, and feed the flow log* in `skills/verify/orchestration.md` is cited by `docs/running/the-run.md`, `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`, `skills/commit-pr-convention/SKILL.md` and `skills/implement/orchestration.md`, and pinned as `SECTION_HEADING` in `tests/text/test_a_segment_feeds_the_flow_log.py`. "The flow log" reads as the run's readings wherever they are posted, so those citations hold. `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written* says "the log … names", which picks between two logs, so *Scope* item 2 rewrites that row.

**G12, the installed command posts to the old log (read).** `agentic` on the session's PATH is the installed plugin's `bin/agentic`. Until a release carrying this work is installed, it posts to the labelled log. The tree's `bin/agentic` runs the tree's script (`bin/agentic`'s header). `frame/plan.md` *Operational impact* states what the orchestrator runs in this repository until then.

**G13, both workflows run the pushed commit's tree (read).** `.github/workflows/publish-release.yml` and `.github/workflows/close-issues-on-release.yml` check out the pushed commit and run its scripts. The push that ships the release carrying this work publishes with the new gathering and runs no roll.

**G14, what the checks of the tree hold a phase to (read).** `agentic fold` reports a document past `Document token ceiling` and fails nothing (`skills/settle/scripts/fold_check.py` docstring). No check bounds a script's length. Each module file under `tests/` ends with `test_census = census_case(TARGET)` (`tests/censuses.py` docstring), so each new module gets a test file that names it as `TARGET`. #1770's census `tests/behaviour/test_every_run_step_runs_through_the_stop.py` reads each workflow step. This work adds no step, and it removes one.

**G15, places that state the rolling log and stay (read).** `docs/running/the-run.md` *The run* names "the run's measurement comment on the flow log" by the section, which holds (G11). `skills/code-review/orchestration.md` and `skills/commit-pr-convention/SKILL.md` say the run's table "goes to the flow log's comment alone", which holds. `docs/running/what-a-script-gates.md` has no row for `agentic cost`. `.github/scripts/finding_counts.py` and `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* post to the `flow-baseline` ledger, which stays.

**G16, pins on the text the rule changes rewrite (read).** `tests/text/test_a_release_milestone_names_the_release.py#test_accepts_the_four_shapes_a_milestone_takes` pins the heading "takes four shapes" and the `log:` row. It stands until the settle writes operations 4 to 7, and the settle changes it then (`skills/settle/SKILL.md` step 10). `tests/behaviour/test_a_declared_label_reaches_the_tracker.py#test_the_document_names_what_spends_the_label` pins "`.github/workflows/close-issues-on-release.yml` removes `size: now`", which operation 9 keeps.

**G17, the search phase 3 runs (executed).** `git grep --no-color --no-line-number -P 'roll_flow_measurement|ROLLING_LABEL|roll the flow-measurement issue|_roller' -- . ':!agentory/threads/1796274095-the-readings-leave-the-rolling-log'` at `d7bdf3efc` prints 63 lines. Each is accounted for:

| Lines | Where they go |
|---|---|
| `.github/scripts/roll_flow_measurement_issue.py`, `tests/github/test_roll_flow_measurement_issue.py`, `tests/behaviour/test_a_release_rolls_the_flow_measurement_issue.py` | removed with their files (`## Removes`) |
| `.github/workflows/close-issues-on-release.yml`, two lines | removed with the step (`## Removes`) |
| `tests/behaviour/test_a_declared_label_reaches_the_tracker.py`, one line | removed with A14 (`## Removes`) |
| `skills/verify/scripts/session_cost.py`, three lines, and `tests/skills/test_session_cost.py`'s two `ROLLING_LABEL` lines | *Scope* item 1, phase 1 |
| `tests/skills/test_session_cost.py`'s `_roller` line in `_cost`'s docstring | *Scope* item 5, phase 3 |
| `docs/releasing/issues-and-milestones.md`, two lines | kept: the policy root changes at the settle, by operation 8 |
| `agentory/threads/1796257577-a-printed-value-carries-no-workflow-command/frame/design.md` and `frame/plan.md`, one line each | kept: another work item's records, which leave with it at its settle |

**G18, the excuse holds for this design (executed).** In a `git clone --no-local` at `d7bdf3efc` under the framer's scratch directory, with this `frame/design.md` copied in and the roll script and its two test files deleted, `python3 skills/settle/scripts/rules.py --check --root .` exited 0 and printed both `check:` lines of G8 as `excused`, naming this work item as the one that removes the section at the settle. So phase 3's commit passes `agentic rules --check` with the files gone.

## Scope

1. **The run's reading goes to the work item's pull request.** `skills/verify/scripts/session_cost.py` posts `--work-item`'s reading on the pull request H2 selects, opens every posted body with H1, and leaves the labelled issue to `--label`, which loses its default. The selection of the pull request is a new subject and lives in `skills/verify/scripts/reading_pull.py`, with its cases in `tests/skills/test_reading_pull.py`. The usage lines of `session_cost.py`'s docstring, its `--post` and `--label` help, and each message or comment of its label path that states the roll's invariant ("the next release fails on two or more") change with it. Rows S1 to S9.
2. **The orchestrator's instructions follow.** `skills/verify/orchestration.md` *Measure the run, and feed the flow log* keeps its heading and states one destination for a run's reading, the work item's pull request, and the durable ledger by `--label flow-baseline` for a reading that spans versions. Its paragraph on the two logs and its list of exits are rewritten to H2, and the file's opening paragraph stops saying a reading goes to "the flow log" as an issue. `tests/text/test_a_segment_feeds_the_flow_log.py` pins what the section now says. `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written* names "the place" that section names for a reading of what a run cost (G11).
3. **The READMEs say where the command writes.** `README.md` *What runs on your machine* and `README.ko.md`'s matching table give `agentic cost --post` the reads and the write of H2, and the commands table's `agentic cost --work-item <dir>` row says the work item's pull request in place of the open measurement log.
4. **A release's note gathers the readings.** The gathering is a new subject and lives in `.github/scripts/release_readings.py`, with its cases in `tests/github/test_release_readings.py`. `.github/scripts/publish_release_note.py` puts its block into the note as H3 places it, and its docstring says so. `.github/workflows/publish-release.yml` gains `pull-requests: read` beside `contents: write`, and its header comment and permissions comment name the read. Rows S10 to S15.
5. **The roll leaves.** Phase 3 removes what the first five rows of `## Removes` name. `tests/skills/test_session_cost.py#_cost`'s docstring states its own reason for importing the script in place of citing `tests/github/test_roll_flow_measurement_issue.py#_roller`. The docstring of `tests/behaviour/test_a_declared_label_reaches_the_tracker.py` drops A14. Row S16.
6. **The version guard points at the rule's new home.** `tests/behaviour/test_release_hygiene.py`'s refusal message, its case that pins the message, and its two comments point at `docs/releasing/release-checklist.md` *What a release pull request is held to* in place of the rolling log's paragraph (G9).
7. **The policy changes at the settle.** `## Rule changes` states each rule this work adds, changes or removes in `docs/`. `docs/` is not edited in this work.

**Out of scope, with why:**
- The acts on the tracker: closing #1799 and `log: measurement`, moving #1464, #1734, #1555 and #1554 (#1718 moved to the goal milestone 143 on 2026-12-03 by the owner's answer), and editing #1464's body sentence on the rolling logs. No plugin document orders them of a run, so they wait for the person (`frame/questions.md` Q1).
- The `flow-measurement` label. The closed logs keep it as history, and nothing reads it once *Scope* item 1 lands.
- A wiki for the ledger. The owner decided on 2026-12-03 that #1464 stays a pinned issue.
- Another repository's release note. Its composition is that repository's own, so it stops at the pull request comment (row S9).
- The content of #1734, #1555, #1718 and #1554. Only their place is this work's.
- `docs/running/the-run.md`, `skills/code-review/orchestration.md` and `skills/commit-pr-convention/SKILL.md`, which hold as they stand (G15).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a run's reading | Given a work item whose `routing.md` branch has a pull request, when the orchestrator runs `agentic cost --work-item <dir> --post --says <file>`, then one comment stands on that pull request: H1's line, the sentence, and the fenced reading that names each transcript on a `# <file name>` line. The exit is 0 | `tests/skills/test_session_cost.py`; phase 1's real-path read; the orchestrator's post at the run's end |
| S2 a segment already posted | Given comments on that pull request that name some of the work item's transcripts, when the command posts, then it leaves those segments out, and where none is left it posts nothing and exits 0 | `tests/skills/test_session_cost.py` |
| S3 no pull request | Given a branch with no pull request, as in a run that hands the branch back, then nothing is posted, one line says the branch has none, and the exit is 0 | `tests/skills/test_reading_pull.py`; phase 1's real-path read of this work item before its pull request opens |
| S4 several pull requests | Given a branch with several, then the reading goes to the newest open one, else the newest merged one, else the newest closed one, as H2 states | `tests/skills/test_reading_pull.py`, with G5's shapes |
| S5 no `gh` | Given a `gh` that cannot run or fails the listing, then nothing is posted and the exit is 0, as with a label today | `tests/skills/test_reading_pull.py` |
| S6 comments unreadable, or the post fails | Then nothing is posted, the exit is 1, and the line says which | `tests/skills/test_session_cost.py` |
| S7 the durable ledger | Given `--label flow-baseline`, then the reading goes to the one open issue with that label, with each state named as today, and it also opens with H1 | `tests/skills/test_session_cost.py` |
| S8 no destination | Given `--post` with neither `--work-item` nor `--label`, then the command line is refused before any lookup, exit 2 | `tests/skills/test_session_cost.py` |
| S9 another repository | Given a repository that installs the plugin and composes its notes its own way, then a run's reading stands on its pull request and nothing looks for a labelled issue unless `--label` asks | the README row; `tests/skills/test_session_cost.py` |
| S10 a release's note | Given the pull requests the tag's range merged, where some hold a comment whose first line is H1 and whose author is the owner, a member or a collaborator, then the note's last block is H3's fold, holding each such comment's body under a link to the comment, by pull request number and then by comment time | `tests/github/test_release_readings.py`; the 0.50.0 publish run (`frame/questions.md` Q2) |
| S11 no reading | Given no such comment on any pull request of the range, a range of settles alone among them, then the note's last block is H3's line saying so | `tests/github/test_release_readings.py`; phase 2's dry run over `v0.49.0`, with `release_exists` answering no |
| S12 an outside author | Given a comment that opens with H1 from any other `author_association`, then the note leaves it out and the job log names it with its pull request | `tests/github/test_release_readings.py` |
| S13 comments unreadable | Given a pull request whose comments cannot be read, then the note is published, H3's line names that pull request, and the job's exit is what it would be without the readings | `tests/github/test_release_readings.py` |
| S14 too long | Given a note whose readings would carry it past GitHub's limit on a release body, then each reading is its link alone | `tests/github/test_release_readings.py` |
| S15 a tag inside a reading | Given a reading whose text holds a `<details>` or `</details>` tag anywhere, in prose, in a code span or in a fenced block, or leaves a fence or another block open, then it opens and closes no fold of the note: the block holds one fold, and the next reading's link and the line after the block stand outside the reading. A tag inside code shows as `&lt;` | `tests/github/test_release_readings.py`: a case that holds H3's escaping and quoting line by line, and a case that renders the block over such bodies as GitHub's Markdown and counts one `<details>` and one `</details>` |
| S16 the roll is gone | When a release reaches `main`, then no step rolls a log, `close-issues-on-release.yml` holds its one close step, and `agentic rules --check` exits 0, printing the two `check:` lines G8 names as excused by operation 8 | phase 3's search and `bin/agentic rules --check` |
| S17 an older build | Given a session on the installed 0.49.0 after this work merges, then its reading still goes to #1799 while #1799 is open, and the release's catch-up, run with the release branch's `bin/agentic`, posts that work item's segments on its pull request, since no comment there names them | `frame/plan.md` *Operational impact*; Q2 |
| S18 two runs at once | Given two sessions posting one work item at once, then both read no name and both post, and the note carries both comments. No guard is added: the same race stands on the log today | read by the proofer |
| S19 a publish run cut short | Given a publish run that created the note and stopped before the readings could be read, then a re-run leaves the note as it is, since it never republishes, and a person adds the readings by one edit | `publish_release_note.py`'s docstring, read by the proofer |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Every body `agentic cost --post` posts opens with this line, alone, as its first line: `<!-- agentic-cost-reading -->`. The body then follows as `comment_body` writes it today: the sentence, a blank line, and the fenced reading. A comment is a reading when its first line, with trailing whitespace removed, is exactly that line, and in no other case | phase 2's `.github/scripts/release_readings.py`; a person sweeping readings across releases |
| H2 | `agentic cost --post` picks one destination. With `--label <label>`, it is the one open issue carrying `<label>`, with the states and exits that label path has today. Without `--label` and with `--work-item <dir>`, it is a pull request of the branch `<dir>/routing.md` names, as `gh pr list --head <branch> --state all --json number,state` lists them: the highest-numbered `OPEN` one, else the highest-numbered `MERGED` one, else the highest-numbered `CLOSED` one. The comments are read with `gh api --paginate repos/{owner}/{repo}/issues/<n>/comments`, and the comment is written with `gh pr comment <n> --body-file <file>`. Exits: 0 for a comment posted, nothing due, no pull request, or a `gh` that cannot run or fails the listing; 1 for comments that cannot be read, a comment that fails, or an empty `--says`; 2 for `--post` without `--says`, `--post` with neither `--work-item` nor `--label`, or `--work-item` beside another reading. `--label` has no default. Without `--post`, `--work-item` prints the same selection's state on a line of its own | the orchestrator through `skills/verify/orchestration.md`; the release's catch-up (operation 12); a person through the README rows; phase 1, which removes the label's old default from the cases |
| H3 | The readings block is the note's last block, after the changelog fold. Where at least one reading stands, it is a fold: `<details>`, a summary line `<summary>📏 Readings — what each work item's run cost (<n>)</summary>` with `<n>` the readings it holds, then for each reading a link to the comment followed by its body written as text inside a quote, by pull request number and then by comment time. The body's first line, H1's mark, stands as it is. Each line after it is quoted with `> `, and a blank line is `>`. Each `<` that no backslash escapes is written `&lt;`, inside code as well, and nothing else of the body's Markdown is read, so no tag and no block a reading holds reaches past its quote. Where none stands, it is one line, `📏 No pull request of this release carries a reading.` Where some pull request's comments could not be read, or the pull requests themselves could not be, a line after the block says so and names each pull request it could not read. The header `release_mark.py` replaces is untouched | a person reading the note; a person sweeping readings with `gh release view`; `.github/scripts/release_mark.py`, which reads the header alone |

## Rule changes

- change
  file: docs/running/measuring-a-run.md
  section: Where a reading goes
  from: **A measurement nobody posted is a measurement nobody has.** The session that ran a work item measures its segments when the run ends and posts what they say, with the run's table, as one comment on the repository's rolling measurement log, by label rather than by number, so the destination survives the log being rolled. The transcript stays on the machine that ran the segment after the session ends. So before the release rolls the log, the release posts what no session posted, one work item at a time. Where no segment transcript on that machine names a work item, the comment says so, and the log does not close empty because a session forgot. A repository with no such log gets nothing and is told so; the instruction is unconditional prose and the posting is conditional on a place to post to.
  to: **A measurement nobody posted is a measurement nobody has.** The session that ran a work item measures its segments when the run ends and posts what they say, with the run's table, as one comment on the work item's own pull request, so no issue is kept open to receive it. The transcript stays on the machine that ran the segment after the session ends. So before the release pull request merges, the release posts what no session posted, one work item at a time, on each work item's pull request. Where no segment transcript on that machine names a work item, the comment says so. A work item with no pull request gets no comment and is told so; the instruction is unconditional prose and the posting is conditional on a place to post to.

    **A release's note carries the readings its pull requests hold.** The publish workflow reads the comments of each pull request the tag's range merged and puts each reading among them, written by the repository's owner, a member or a collaborator, into the note's last fold, under a link to the comment. Where no pull request of the release holds one, the note says so. The readings of a release are taken while it is built, after the previous release shipped, so the note that gathers them is that release's own. A repository whose notes this workflow does not compose stops at the comment, which stays on its pull request.
    check: tests/github/test_release_readings.py
- change
  file: docs/running/measuring-a-run.md
  section: Where a reading goes
  from: Two readings are kept apart because they answer different questions: the rolling log holds what this version's runs cost, and the durable log holds findings that outlive a version. A repository declares its durable one with a second label, since the instruction ships to repositories that have no such issue at all, and **a repository that never measured and one that stopped are told apart**, so neither reads as the other's silence.
  to: Two readings are kept apart because they answer different questions: a work item's pull request holds what that run cost, and the durable log holds findings that outlive a version. A repository declares its durable log with a label on one open issue, since the instruction ships to repositories that have no such issue at all, and **a repository that never measured and one that stopped are told apart**, so neither reads as the other's silence. The durable log carries no milestone, because it is no work (`docs/releasing/issues-and-milestones.md` *A milestone answers when, and takes three shapes*).
- change
  file: docs/running/measuring-a-run.md
  section: Where a reading goes
  from: **Posting a run's reading is one command, and the release runs it again for every work item it ships.** `agentic cost --work-item <dir> --post --says <path|->` posts to the one open log its label resolves to. It refuses without `--says`, because the numbers are the script's and what they say is the session's judgment, and a command that wrote that sentence itself would be posting one nobody wrote. The label is resolved rather than a number, and every state is answered: no issue has ever carried it, or `gh` cannot run, and nothing is posted and nothing fails; a history with nothing open, or more than one open log, is named and posts nothing; exactly one open log takes the comment. **It never opens a log**, because opening one is not a session's act: two sessions posting at once would both read zero and both create one. A posted reading names each transcript it was read from, by file name, on a `# <file name>` line inside its fence. It reads those lines on the open log and posts the readings of the work item's segments that no comment names, so the release's run after the run's own comment posts nothing unless a segment ran after that comment. It finds a segment by its spawn prompt naming the work item's directory or its branch. A segment whose prompt names several work items is counted for each, and the reading names it beside the other work items it names, because which run it belongs to is a judgment about the prompt and not a match a script reads.
    check: tests/skills/test_session_cost.py
  to: **Posting a run's reading is one command, and the release runs it again for every work item it ships.** `agentic cost --work-item <dir> --post --says <path|->` posts on a pull request of the branch the work item's `routing.md` names: the newest open one, else the newest merged one, else the newest closed one. It refuses without `--says`, because the numbers are the script's and what they say is the session's judgment, and a command that wrote that sentence itself would be posting one nobody wrote. Every state is answered: a branch with no pull request, or a `gh` that cannot run, and nothing is posted and nothing fails; comments that cannot be read, or a comment that fails, and nothing is posted and the exit says so. With `--label <label>` it posts instead to the one open issue that label declares, the durable log's way: a label no issue has carried posts nothing and fails nothing, and a history with nothing open, or more than one open issue, is named and posts nothing. **It never opens an issue**, because opening one is not a session's act: two sessions posting at once would both read zero and both create one. A posted reading opens with the line `<!-- agentic-cost-reading -->`, which the release note's gathering reads, and names each transcript it was read from, by file name, on a `# <file name>` line inside its fence. It reads those lines on the destination's comments and posts the readings of the work item's segments that no comment names, so the release's run after the run's own comment posts nothing unless a segment ran after that comment. It finds a segment by its spawn prompt naming the work item's directory or its branch. A segment whose prompt names several work items is counted for each, and the reading names it beside the other work items it names, because which run it belongs to is a judgment about the prompt and not a match a script reads.
    check: tests/skills/test_session_cost.py tests/skills/test_reading_pull.py
- change
  file: docs/releasing/issues-and-milestones.md
  section: A milestone answers when, and takes four shapes
  from: ## A milestone answers when, and takes four shapes
  to: ## A milestone answers when, and takes three shapes
- remove
  file: docs/releasing/issues-and-milestones.md
  section: A milestone answers when, and takes four shapes
  from: | `log:` | **not work**: a record that is kept rather than finished | never closed: a log of each kind is always open in it |
- change
  file: docs/releasing/issues-and-milestones.md
  section: A milestone answers when, and takes four shapes
  from: nothing schedules from either, and no script reads a goal, a `backlog:` or a `log:` milestone for a release's number.
  to: nothing schedules from either, and no script reads a goal or a `backlog:` milestone for a release's number.
- change
  file: docs/releasing/issues-and-milestones.md
  section: A milestone answers when, and takes four shapes
  from: `log:` is the shape that surprises people, and there is one of it: `log: measurement`. What it holds are not tasks. The open `flow-baseline` issue is the durable performance log whose body is the current state, and the open `flow-measurement` issue is this version's rolling log. Either issue can close: the rolling log is closed and replaced when a release ships, and the durable log is a ledger that can roll to a new issue. One of each kind is always open, so the milestone never closes.
  to: **The durable performance log carries no milestone.** It is the open `flow-baseline` issue, whose body is the current state, and it is a record kept rather than work finished, so no *when* applies to it: it is found by its label and pinned. It can roll to a new issue, and the new one carries the label and no milestone. An issue the log's readings send to be built goes to a goal or `backlog:` milestone like any other work.
- remove
  file: docs/releasing/issues-and-milestones.md
  section: A label answers *what it is about*, and survives the move
- add
  file: docs/releasing/issues-and-milestones.md
  section: A release milestone names the release while it is built
  to: ## A label answers *what it is about*, and survives the move

    GitHub gives an issue one milestone. That field is spent on *when*, so a concern that outlives a schedule needs a label instead: `measurement` is carried by the open `flow-baseline` issue and by the scheduled work that came out of the readings, whichever milestone each one sits in. Query the concern by label and the release by milestone; neither substitutes for the other.

    **`from-review` marks an issue a review round filed.** A round that hands a finding to the tracker puts it on the new issue, and nothing reads the label; it exists for one query. `--label from-review --state all` beside `--state closed` gives the share of filed findings anybody went on to act on, and that share is why the filing decision is a ladder rather than a reflex. **Quote the date with the number.** The label set moves, so a share written without its as-of date goes false quietly, and a reader re-taking the query cannot tell which of the two changed. `docs/running/the-run.md` *The run* owns where a filed finding goes; this section owns what the label means.

    **`flow-baseline` is a label that is not a topic.** It is the lookup key `agentic cost --label flow-baseline` and the settle's finding counts (`docs/releasing/release-checklist.md` *Settle what earlier releases left behind*) find the durable log by, and it carries one invariant: exactly one open. A reading of `--label measurement` finds everything and answers no lookup.

    **`size: now` says this ticket has to be in effect before the next work item starts.** It is where the sizing judgment above is written down, so the next release is cut without re-reading every open issue body. Two states and no more: a ticket carries it or it does not, and not carrying it means the ticket rides the next release that happens to carry it. There is no second level and no scale, because the sizing question has two answers and a taxonomy with four levels is one nobody maintains.

    **The prefix is what keeps it inside the rule this section opens with.** A label answers *what it is about*, and this one is about sizing, a concern that outlives every schedule, since every release is sized. What the release spends is the value, `now`, and not the subject. Two states means the subject never appears on the tracker carrying a second value, so a spent label is removed whole rather than re-valued. So the subject sits in the prefix and the verdict in the value, which is the shape `chain: capped` already has here, and `flow-baseline` above stays the one label that is not a topic at all. A bare `now` would be a schedule answer with no subject, and it reads as the ordinary adverb.

    **Nothing schedules from this label**: no workflow, no check and no script reads it to decide what happens next, so a stale one costs a reader a wrong answer about what has to go next and costs no automation anything.

    **One thing reads it, and only to spend it.** `.github/workflows/close-issues-on-release.yml` removes `size: now` from each issue it closes when the release reaches `main`. The removal rides the close rather than preceding it, so a label write that fails cannot cost an issue its close.

    **The judgment is made at filing, and again when an issue moves milestone.** Those are the two moments somebody is already reading the body, which is the whole argument for the label: the reading is cheap while it is happening anyway and expensive when it has to be repeated from scratch at a cut. A ticket filed without it is not a ticket judged *not now*: it is one nobody has judged, and the absence reads the same either way, which is the price of two states.

    **No sweep of the standing backlog is owed, and none should be done.** The judgment is cheap at filing and expensive in a batch; a sweep is the batch, performed once, by the very party the label exists to spare. An old ticket gets the label the next time somebody opens it for another reason. **`merged: next` goes on earlier inside that same release**, at the squash onto `release/next`: *A label says a ticket is already in, before the release ships* is that mechanism. It answers *is this in yet* while the release is being assembled; this one is spent only once the work is out. A label is the right home for the judgment for exactly that reason: it makes the answer durable without making it a gate anybody has to satisfy.

    **What it does not decide is which release the ticket lands in.** The criterion answers *now or not now*; ordinary scheduling answers the rest, and a ticket without the label can still be the next thing somebody picks up.
    check: tests/behaviour/test_a_declared_label_reaches_the_tracker.py
- remove
  file: docs/releasing/issues-and-milestones.md
  section: Closing one of these by hand breaks the next release
- change
  file: docs/releasing/issues-and-milestones.md
  section: An issue is its body and its comments together
  from: An issue that is a **log rather than a ticket**, the open `flow-baseline` issue and the rolling `flow-measurement` log, keeps its body the same way with different comments:
  to: An issue that is a **log rather than a ticket**, the open `flow-baseline` issue, keeps its body the same way with different comments:
- change
  file: docs/releasing/release-checklist.md
  section: The release pull request
  from: For each directory listed, it runs `agentic cost --work-item <that directory> --post --says <file>`. The file holds its sentence on what that work item's readings say, read against the work item's records. The command leaves out each segment a comment on the open `flow-measurement` log already names, the run's own comment among them, posts the rest, and posts nothing where no segment is left. Where no segment transcript on this machine names the work item, the comment says so. It runs before the merge because the merge's push rolls the log, and the roll says a log closed empty when it holds no comment (#198). It runs at the release and not at the settle, because a settle can cover several releases whose logs have already closed.
  to: For each directory listed, it runs `agentic cost --work-item <that directory> --post --says <file>`. The file holds its sentence on what that work item's readings say, read against the work item's records. The command posts on the work item's pull request, leaves out each segment a comment there already names, the run's own comment among them, posts the rest, and posts nothing where no segment is left. Where no segment transcript on this machine names the work item, the comment says so. It runs before the merge because the merge's push publishes the release note, which gathers the readings the release's pull requests hold at that moment and is never published again. It runs at the release and not at the settle, because a settle can cover several releases whose notes are already published.
- change
  file: docs/releasing/release-checklist.md
  section: What a release pull request is held to
  from: Three exemptions, each argued where the rule is: the illustrative version this repository already writes, records of a moment under `docs/experiments/`, and a version belonging to another product.
  to: Three exemptions, each argued where the rule is: the illustrative version, records of a moment under `docs/experiments/`, and a version belonging to another product. **The illustrative version is `1.2.3`, and a document that needs a version as an example writes it**, saying beside it that the number is not real. A real version written into a loaded file is the timer this rule refuses, and `1.2.3` is one this repository has neither shipped nor is shipping, so it is exempt in every loaded file. A version below the running one, or one this repository has tagged, is history and is kept, and the tag decides, never `plugin.json`.
- change
  file: docs/releasing/branch-and-release.md
  section: Cutting a release
  from: and how to update. The fragments follow, folded, each under a link to the pull request that added it.
  to: and how to update. The fragments follow, folded, each under a link to the pull request that added it. The readings come last: one fold holding each comment of the release's pull requests that opens with `<!-- agentic-cost-reading -->` and that the repository's owner, a member or a collaborator wrote, each under a link to the comment, or one line saying that no pull request of the release carries one (`docs/running/measuring-a-run.md` *Where a reading goes*).

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the roll script | `.github/scripts/roll_flow_measurement_issue.py` | nothing replaces it: no issue is kept open for readings once *Scope* item 1 lands, and its catches were its own (G2) |
| the roll's unit cases | `tests/github/test_roll_flow_measurement_issue.py` | go with the script they test |
| the roll's document cases | `tests/behaviour/test_a_release_rolls_the_flow_measurement_issue.py` | go with the script and the paragraph they read; operation 8 excuses its `check:` line until the settle |
| the roll's workflow step and its comment | `.github/workflows/close-issues-on-release.yml#roll the flow-measurement issue to the next version` | go with the script the step runs |
| A14, the case that the roll runs after a failed step | `tests/behaviour/test_a_declared_label_reaches_the_tracker.py#test_a_failed_step_cannot_skip_the_independent_steps_after_it` | its one step goes; the close step is the job's only step after the checkout, so no independent step is left to hold |
| the rolling log's label as `--label`'s default | `skills/verify/scripts/session_cost.py#ROLLING_LABEL` | H2: `--work-item` names the pull request, and `--label` names the durable log |
| the pin of that default | `tests/skills/test_session_cost.py#test_the_default_label_is_the_rolling_log` | a case of S8 holds the command line with no destination |
| the rules on the rolling log, the `log:` shape and the tidying hazard | operations 4 to 11 of `## Rule changes` | written by the settle after the release |
| `log: measurement`, #1799 and the six issues' places in it | the tracker, not the tree | `frame/questions.md` Q1 |

**What this work adds in return.** It adds one line grammar, H1, and one block of the note, H3, read by the new gathering, and one module that selects a pull request. What goes for them is the roll script, its two test files, its workflow step, the A14 case, the label default, the rules of the rolling log and the milestone's hazard. The mechanism that goes caught only its own failures (G2), and the readings it held move with their catches (G1).

Framed 2026-12-03 by framer, before the build.
