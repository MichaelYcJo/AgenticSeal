# Implementation Plan: the readings leave the rolling log (#1546)

## Technical context

The tree as read at `d7bdf3efc`.

- `skills/verify/scripts/session_cost.py`, the posting part from the comment *posting the reading to the flow log* down to `main`: `open_log`, `post`, `emit`, `work_item`, `log_comments` and `posted_names`. The label path stays for `--label` (H2). The run's reading is posted after its pull request exists (`frame/design.md` G4), and a branch can hold several (G5).
- `.github/scripts/publish_release_note.py`, whose `merged_pulls` already reads each pull request of the tag's range and whose `release_body` composes the note (G10). Comments carry `author_association` (G6). Sizes fit the limit in every release read (G7).
- `.github/workflows/close-issues-on-release.yml` and `.github/workflows/publish-release.yml`, both run from the pushed commit's tree (G13).
- `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, whose heading stays (G11).
- `docs/releasing/issues-and-milestones.md`, `docs/running/measuring-a-run.md`, `docs/releasing/release-checklist.md` and `docs/releasing/branch-and-release.md`, changed by `## Rule changes` alone. The policy in force at `docs/releasing/release-checklist.md` *The release pull request* also holds the unsettled change of `agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table`, which quotes the release table's paragraph. Operation 12 quotes the catch-up paragraph, so the two meet in no sentence.
- The checks of the tree a phase's commit meets are G14 and G18.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Each work item's reading is a comment on its own pull request, and the publish step gathers the release's readings into the note | A work item with no pull request has no reading anywhere; S3 says so, as the label path says so of a repository with no log today | chosen: a pull request exists in every repository that runs the chain, ends when it closes, and already exists when the run's reading is posted (G4). The publish step already reads each pull request of the range (G10), so the gathering adds a read and no new walk |
| Keep the rolling log, its roll and `log: measurement` as they are | The milestone can never close, a person tidying it fails the next release, and the roll script, its two test files and its workflow step are kept for a container | rejected: the premise that keeps it is that the readings caught, and G1 shows they did, but what caught is the readings' content, which moves. G2 shows the container's own record holds only its own failures |
| The release pull request takes the readings, as the issue weighs | The run's reading is posted when the run ends, before the release pull request exists; another repository that merges each pull request into its default branch has no release pull request at all | rejected: the destination would not exist at the moment the reading is posted |
| The orchestrator writes the readings into the work item's `changelog.md`, which the note already reads | The reading is taken after the inspection and often after the merge (G4), so it needs a commit on a merged branch and another pull request, and a commit after the inspection reopens the chain | rejected: the reading would cost a pull request of its own |
| The orchestrator edits the published note to add the readings | A publication is an act that waits for the person (`docs/running/the-run.md` *The run*), and the publish step never republishes | rejected |
| Readings are found by the `# <file name>.jsonl` lines inside their fence, with no new line | A reading whose work item no transcript names prints "no segment transcript on this machine names …" and no such line (`session_cost.py#report_work_item`), so the note would leave it out | rejected: H1 marks every reading in one spelling |
| The note gathers every comment that opens with H1, whoever wrote it | Anyone can comment on a public pull request, and the workflow would publish their text in the release note | rejected: only `OWNER`, `MEMBER` and `COLLABORATOR` are gathered (S12) |
| Several pull requests on one branch are refused, and the post names them | G5 shows a branch with two merged pull requests, so every run on such a branch would end at exit 1 | rejected: H2 picks the newest open, else merged, else closed one, which needs no person |
| The pull request lookup stands in `session_cost.py`, beside the label lookup | `session_cost.py` answers for reading transcripts and for posting, and a third subject grows it again | rejected: the selection is a new subject and lives in `skills/verify/scripts/reading_pull.py` (*Scope* item 1) |
| The gathering stands in `publish_release_note.py` | The script answers for composing the note, and the readings are one kind of input with their own failure cases (S12 to S15) | rejected: it lives in `.github/scripts/release_readings.py` (*Scope* item 4) |
| The section *Measure the run, and feed the flow log* is renamed | Five files and one test cite the heading (G11), and `docs/running/the-run.md` would cite a missing heading until the settle | rejected: the heading stays, and "the flow log" reads as the run's readings wherever they are posted |
| The docs are edited in this pull request, so the issue's second *Done when* item holds at the merge | This work's subject is the code, and `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* has such a work item state its rule changes, so work items running side by side do not each rewrite a section | rejected: the operations of `## Rule changes` carry the docs, and the settle writes them |
| A `remove` with a `from` takes out only the rolling log's paragraphs of *A label answers what it is about* | A pending `remove` with a `from` excuses no `check:` line (G8), so the two test files, and the script they import, would stay until the settle | rejected: operation 8 removes the section whole, operation 9 states its kept rules, and G18 shows the excuse |
| The ledger moves to a `log:` milestone of its own, or to a `backlog:` milestone | A `log:` milestone holding an issue open by design never closes, which is the defect #1546 names; a `backlog:` milestone holds work, and the ledger is none | rejected: the ledger carries no milestone (operation 7) |
| The publish workflow reads the comments with the token's present scope | That read works only while the repository is public, and a failure shows first at a release's publish run, after every review | rejected: `publish-release.yml` grants `pull-requests: read` (*Scope* item 4) |
| A note past GitHub's limit fails the publish job, or is cut short | A failed job at the tag is a release that stops after `main` moved, and a cut-short note drops readings without a word | rejected: each reading becomes its link alone (S14) |
| `--post` with no `--work-item` and no `--label` posts to some default | With no work item there is no branch to find a pull request by, and the old default was the rolling log | rejected: the command line is refused, exit 2 (H2) |
| A one-time workflow step closes #1799 and the milestone at the next release | A step written for one release stays in the workflow after it, and closing issues is an act no plugin document orders of a run | rejected: Q1 holds the acts for the person |
| How the gathering reads each pull request's comments: a `comments` field added to `merged_pulls`'s one `gh pr view`, or a `gh api` call per pull request | Either gives the body, the `author_association` and the URL H3 needs | left to the build: H3 states what the note holds, and no other program or person reads the call |
| Each further place, outside the policy root, that states the rolling log, the roll or its invariant, beyond the places *Scope* items 1 to 6 name | A sentence left stating the roll is false once phase 3 lands | left to the build: the frame's search is a sample (contract rule 12). The proofer reads what each phase took in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1, 2 and 3; H1 and H2 | `bin/test tests/skills/test_session_cost.py tests/skills/test_reading_pull.py tests/text/test_a_segment_feeds_the_flow_log.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`. For the first half of the issue's third *Done when* item, the readings posted, the real path is the tree's command with no stand-in: `bin/agentic cost --work-item agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records` prints #1803 as the destination, and `bin/agentic cost --work-item agentory/threads/1796274095-the-readings-leave-the-rolling-log`, run before this work's pull request opens, prints that the branch has none. The comment itself is the orchestrator's post at the run's end, because contract rule 6 withholds a post from the crafter, which is neither cause *A phase is verified by its suites* names. The `tests` workflow's Windows legs need a platform the build's machine lacks: the orchestrator dispatches the workflow on the branch | |
| 2 | H1 | *Scope* item 4; H3 | `bin/test tests/github/test_release_readings.py tests/github/test_publish_release_note.py tests/behaviour/test_a_release_publishes_its_note.py tests/behaviour/test_the_release_mark_is_drawn.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`. For the issue's third *Done when* item, the real path is the publish script over a real tag with no stand-in: `DRY_RUN=1 TAG=v0.49.0 REPO=MichaelYcJo/AgenticSeal python3 .github/scripts/publish_release_note.py` prints a note whose last block is H3's line for no reading. A note that carries readings exists first at the publish run of the release carrying this work, after the inspection: `frame/questions.md` Q2 | |
| 3 | H2 | *Scope* items 5 and 6; the first five rows of `## Removes` | `bin/test tests/behaviour/test_a_declared_label_reaches_the_tracker.py tests/behaviour/test_release_hygiene.py tests/skills/test_session_cost.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`. Phase 3's search, below the table, prints nothing (`frame/design.md` G17 gives each kept line's kind). For the issue's second *Done when* item, the real path is `bin/agentic rules --check` over the tree: exit 0, with the two lines of G8 printed as excused. The section *Where a reading goes* names the new destinations when the settle writes operations 1 to 3. The first *Done when* item is the person's acts of Q1 | |

**Phase 3's search**, run from the repository's top level, compares with `frame/keep-3.txt`:

```
git grep --no-color --no-line-number -P 'roll_flow_measurement|ROLLING_LABEL|roll the flow-measurement issue|_roller' -- . ':!agentory/threads/1796274095-the-readings-leave-the-rolling-log' | LC_ALL=C sort | diff - agentory/threads/1796274095-the-readings-leave-the-rolling-log/frame/keep-3.txt
```

## Overlap with the release

The release's other work items are #1778, #1770, #1732 and #1584, as the spawn names them. `git log --oneline -5 d7bdf3efc` (executed on 2026-12-03) shows each merged into the release branch below this item's branch: #1778 as `78ea6452b`, #1770 as `1ce7000ec`, #1732 as `4325dafae` and #1584 as `303a6c096`. #1778 changes `skills/verify/scripts/stamp.py` and #1732 the settle's reads, and neither meets this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1770 | `.github/workflows/close-issues-on-release.yml`: #1770 wraps the roll step in `lib/stop_commands.py`, and phase 3 removes the step whole. #1770's census `tests/behaviour/test_every_run_step_runs_through_the_stop.py` reads every step, and this work adds none | #1770 | It merged before this item was branched, so phase 3 removes the wrapped step and the census runs in this item's own phases |
| #1584 | `README.md` and `README.ko.md` *What runs on your machine*, where #1584 changed another row and *Scope* item 3 rewrites the `agentic cost --post` row. #1584's unsettled operation changes `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, and operation 14 changes *Cutting a release* | #1584 | It merged before this item was branched, so phase 1 edits the READMEs as #1584 left them, and the two operations name different sections |

## Operational impact

- **Until a release carrying this work is installed, the orchestrator in this repository runs the release branch's own `bin/agentic cost`.** The installed `agentic` posts to the labelled log (`frame/design.md` G12). That holds for this work item's reading at the end of its run, and for the release's catch-up before the owner merges the release pull request. The catch-up posts the readings of #1778, #1770, #1732, #1584 and #1546 on their pull requests, since no comment there names their transcripts, so the note of the release carrying this work gathers them (S17, Q2).
- **`agentic cost --post` posts on pull requests in every repository that installs the plugin.** A run's reading, which went nowhere in a repository with no labelled log, now stands on the work item's pull request (H2, S9). `--label` loses its default, so a command typed as `agentic cost <transcript> --post --says <file>` with neither `--work-item` nor `--label` is refused with exit 2.
- **`publish-release.yml` gains the `pull-requests: read` scope.** No secret and no dependency is added.
- The tracker acts of Q1 follow the publish of the release carrying this work.
- This pull request carries no version move: the release's version moves in a pull request of its own (`routing.md` *Why this way*).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
