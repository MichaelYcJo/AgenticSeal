# Implementation Plan: 1796137069-growth-across-releases-shows-in-the-release-table

## Technical context

The tree as read at `e1ded605a`.

- `.github/scripts/release_report.py`, which prints the table from directories and job lists and resolves no tag (`frame/design.md` *Grounding* G2). It reads a tree four releases older at exit 0 (G4).
- `.github/workflows/test.yml`, the `release-report` job and its step *the release against the last release tag*, which resolves the last tag and checks it out (G2) and runs only on a pull request into `main` (G6). How the tags `origin/main` holds sort is G3.
- `tests/github/test_release_report.py` and `tests/behaviour/test_every_shipped_agent_and_document_is_measured.py`, which read the printed table by rows of four cells (G7).
- `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py`, which reads the step's text.
- The documents that state what the table holds (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The second reference is the release tag a fixed number of releases before the last one, which the step resolves from the tags `origin/main` holds (H2) | One large step stays on the page for every release pull request the span covers, so the weighing meets the same row more than once. The span in days moves with the release cadence (G8) | chosen: the issue's problem is counted in releases, since each release pull request weighed one step, and a count of releases spans the same number of weighings whatever the cadence. Git gives the tags exactly (G3), and nothing is kept beside the tree |
| The second reference is the tag the newest `flow-baseline` comment measured | No comment names its measured tag in a line of one form (G5), so a script would have to guess the tag from the sentence's words. The ledger's baseline also names an agent the tree no longer defines, and the job would need permission to read issues | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* lets a script read only an exact fact |
| The second reference is the newest release tag at least a fixed number of days older than the last one | In a slow month the window holds one release, so the second column repeats the first and growth split across releases reads as small again | rejected: the problem is counted in releases, not in days |
| A tag name written into the workflow, moved by hand when the owner wants a new baseline | The name goes stale when nobody moves it, and the column then measures from an ever older tree | rejected: a coordinate kept beside the tree to stay in step with it, which `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids |
| One column for each of the last several tags | The table widens with each tag, and the step checks out one tree per tag. Each step's change already stood on its own release pull request | rejected: the total is what no page showed, and one column shows it |
| Keep the structure: the step resolves the tags and checks the trees out, and the script reads directories | The step's shell grows by one tag's resolution and one worktree | chosen: the premise holds, since the script reads directories only (G2) and its cases build plain directories (G7), so the new case needs no repository with tags |
| Replace the structure: the script resolves both tags itself with git and checks the trees out | The script's cases need a git repository with tags and worktrees in place of plain directories. Two places, the step and the script, would then resolve tags | rejected |
| The fifth column for the preload rows and the document rows, and `—` for the suite and the legs (H1) | A suite that grew across releases shows only its last step | chosen: the issue asks for the preloads, and the documents are the same kind of reading, taken from the older tree at no extra run. The checklist weighs "a preload or a document that grew" |
| The fifth column for the preload rows alone | A document that grows a little in each release stays split the same way | rejected |
| The fifth column for every row, reading the older tag's push run for its job list and its durations union | One more run's job list for minutes that swing from run to run, and a union the workflow keeps for 90 days | rejected |
| With no older tree, the table keeps its four columns (H1) | A reader of two tables, one with the column and one without, meets two shapes | chosen: a table without an older reference says nothing of one, and the existing cases and their parser of four cells (G7) stand unchanged |
| With no older tree, a fifth column of `—` in every row | A column with no reading takes space and holds nothing | rejected |
| The script's options for the older tree and its name, and the code that computes the fifth cell | | left to the build: the step and the script are built in the same phase and read nothing else of each other, and the cases that read them are the build's |
| The command that lists the tags and picks the one H2 names, and where the step holds its count | | left to the build: H2 states which tag it is, and no other program reads the command |
| The step's name, and whether the parser in `tests/github/test_release_report.py` reads rows of five cells or a second parser does | | left to the build: no check and no document reads the step's name (G9), and the parser is read by the suite's cases alone |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 5; H1, H2 | The suite: `uv run --no-project tests/run_tests.py -q <the files the change falls in>`, `tests/github/test_release_report.py`, `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py` and `tests/behaviour/test_every_shipped_agent_and_document_is_measured.py` among them. The issue's first *Done when* line, on the real path: the step's lines, from the last tag's resolution to the script's call, run in a `git clone --no-local` of the branch whose `origin/main` and tags are GitHub's, with no `gh` token, so the job lists read `no run found`. Its output shows each preload row's change since the tag H2 names beside its change since the last tag. The job's own run on a pull request into `main` needs GitHub's runner, a platform the build's machine lacks, and stands as Q2. The issue's second *Done when* line: the new case of *Scope* item 3 | `e73f65dbf` |

## Overlap with the release

Milestone 138 orders #1747, then this work, then #1748, and its description says this work is independent of both. #1747's branch, read at `60b4972de` on 2026-12-01, changes `evals/scripts/noninferiority.py` and `tests/evals/test_noninferiority.py`, and its frame changes no rule and leaves `evals/README.md` as it stands. #1748, not branched on 2026-12-01, trims `agents/proofer.md`, `agents/inspector.md` and `agents/framer.md` (its issue). The table reads those definitions' bytes only when the release pull request runs it, and no case of this work reads them. So neither item meets this work.

## Operational impact

None. No dependency, environment variable or permission is added: the step reads tags the checkout already fetches whole (`fetch-depth: 0`). The plugin version moves in the release's own chore, not here.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What the reading of the frame against the issue proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `ea4a10f99` against the issue's two *Done when* lines and its two suggested reference points, and found the frame neither weaker than the issue nor departing from it, with no fact stated twice and no gap. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | Which prefix the pull request's title takes: `fix:`. | `docs/releasing/release-checklist.md` *The release pull request* already makes a preload that grew a row for the judgment, and a growth split across releases reached no such row because the table compared with the last tag alone; the column makes the table meet that rule. `feat:` came closest, since the column is new to read. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-02 | What the pull request states for `CONTRIBUTING.md` *What a change to a gate must carry*, since the change edits `.github/workflows/test.yml`: the change blocks more and allows nothing more, its prompt budget is 0, and it ran on macOS alone. | The `release-report` step now also fails where `git worktree add` of the older tag fails, and where the script cannot read the older tree, at exit 2 (`frame/design.md` S5); the job then reads red on the release pull request, and the table still holds no row to a number. A wrong deny costs one read of the job's log, where a fifth column read from a tree the script could not read would mislead the weighing, which nothing then catches. The step and the script ask nobody anything. The step's lines ran in a clone on macOS and never on GitHub's `ubuntu-latest` runner, the job's own platform (`frame/questions.md` Q2). | `CONTRIBUTING.md` *What a change to a gate must carry* |
