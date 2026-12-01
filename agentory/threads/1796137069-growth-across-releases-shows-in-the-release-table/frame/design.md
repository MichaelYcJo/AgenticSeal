# Design: 1796137069-growth-across-releases-shows-in-the-release-table

## Grounding

The tree as read at `e1ded605a`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/releasing/release-checklist.md` *The release pull request* | Who reads the table and what the weighing in the release pull request's body reads. The rule this work changes there (`## Rule changes`), and the reason the job's own run waits for the release pull request (Q2) |
| `docs/running/measuring-a-run.md` *What a measurement must survive, and what it must not invent* | A grown row is weighed by a judgment, and no band or number decides it. So the new column holds no number to fail on (*Scope*, out) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script reads only an exact fact, and nothing is kept beside the tree to stay in step with it. These two sentences reject the `flow-baseline` reading and a tag name written into the workflow (`frame/plan.md` *Alternatives considered*) |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | This work's subject is the code. So the checklist's sentence changes through `## Rule changes` for the settle, and the pull request does not edit it |

- **G1, executed.** The proofer's growth is split across two releases as the issue states. From a `git clone --no-local` at `e1ded605a`, with each tag checked out by `git worktree add --detach`, `python3 .github/scripts/release_report.py --against <tag> --at <tag's tree>` printed the proofer's preload as 35,638 bytes at `v0.44.0`, 37,990 at `v0.44.1` and 40,811 at `v0.45.0` and now. That is +6.6% and then +7.4%, and +14.5% against `v0.44.0`. The same runs printed the framer's preload as +18.2% from `v0.43.0` to `v0.44.0` in one release.
- **G2, read.** The step *the release against the last release tag* of the `release-report` job in `.github/workflows/test.yml` resolves the last tag with `git describe --tags --abbrev=0 origin/main`. It checks that tag out whole as a worktree and hands the script the directory. `.github/scripts/release_report.py` reads directories and job lists only, and resolves no tag itself (its module docstring and its arguments).
- **G3, executed.** On 2026-12-02, after `git fetch origin --tags`, `git tag --merged origin/main --list 'v*' --sort=-v:refname` printed `v0.45.1` first, the tag `git describe --tags --abbrev=0 origin/main` printed. `git tag --merged origin/main | grep -v '^v'` printed nothing. The repository holds two `fixture/…` tags, and `origin/main` holds neither.
- **G4, executed.** The script at `e1ded605a` read the tree at `v0.43.0`, four releases before `v0.45.1`, and exited 0. The same run as G1 read it.
- **G5, executed.** `gh issue view 1464 --json body,comments` shows that no `flow-baseline` comment names its measured tag in a line of one form. The body names its baseline in a heading, "the process at 0.27.2 against 0.21.x", with the commit it was read at. The comments name versions inside sentences of several shapes, such as "The settle of 0.37.0 counts …" and "the runs of 0.44.1 against the runs of 0.45.0". The body's preload row also names `sealer`, and `agents/` defines no such agent at `e1ded605a`.
- **G6, read.** The `release-report` job runs only on a pull request into `main` (its `if:`), and `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py` holds that condition. So the step first runs on the release pull request, after this work has merged into the release branch.
- **G7, read.** `tests/github/test_release_report.py` parses the printed table by rows of four cells. `tests/behaviour/test_every_shipped_agent_and_document_is_measured.py` imports that parser and prints the table with this tree's reading on both sides.
- **G8, executed.** `origin/main` holds 16 `v*` tags whose commits are dated 2026-11-25 to 2026-12-01 (`git log -1 --format=%cs <tag>` for each tag `git tag --merged origin/main --list 'v*'` lists). Q1's default stands on this count.
- **G9, executed.** `git grep -n -i 'release table\|last release tag\|against the last tag\|release-report'` finds what the table holds stated in `CONTRIBUTING.md` *Running the checks*, `evals/README.md` *The behaviour suite — `behaviour/<agent>/`*, `docs/releasing/release-checklist.md` *The release pull request*, the comment above the `release-report` job in `.github/workflows/test.yml`, and the script's own docstring. `skills/verify/scripts/payload_meter.py` and `lib/console.py` name the script but not what the table holds. The index `docs/README.md` names no `.ko.md` edition of the checklist (read).

## Scope

In:

1. `.github/scripts/release_report.py` reads a third tree, an older release tag's, where the step hands it one, and prints the fifth column of H1 from it. Where none is handed, it prints the table it prints today (S1 to S5).
2. The step *the release against the last release tag* of `.github/workflows/test.yml` resolves the older tag as H2 states, checks it out whole as a second worktree beside the last tag's, and hands it and its name to the script. Where H2 finds no tag, it hands none (S6).
3. `tests/github/test_release_report.py` holds a case where two small steps add up to a growth that the fifth column shows and the `Change` column does not, the issue's second *Done when* line (S1). It also holds the cases of S2 to S5.
4. `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py` holds that the step resolves the older tag, checks its whole tree out and hands it to the script (S6).
5. The texts that state what the table holds are rewritten in place to state the fifth column: the script's module docstring and the header sentence it prints, the comment above the `release-report` job in `.github/workflows/test.yml`, the sentence of `CONTRIBUTING.md` *Running the checks* and the sentence of `evals/README.md` *The behaviour suite — `behaviour/<agent>/`* (G9). The checklist's sentence changes through `## Rule changes`.

Out:

- The suite's seconds and the legs' minutes against the older tag. These would need the older tag's push run, its job list and its durations union, which the workflow keeps for 90 days. A leg's minutes also swing from one run to the next on the same code, as the table's header says. The issue asks for the preloads. Their rows read `—` in the fifth column (S3).
- The test-file table under the release table, which stays as it is.
- Any number a row is held to. The table stays a report and fails nothing, as the issue states.
- A row for an agent or a document that only the older tree holds. The rows stay those of the last tag and now (H1).
- The plugin version, which this repository moves in a release chore of its own.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 two small steps | Given an agent whose preload grew by a small share from the older tree to the last tag's and again from there to now, when the table prints, then the `Change` cell shows the last step alone and the fifth column shows the growth since the older tree | the new case of `tests/github/test_release_report.py` (*Scope* item 3) |
| S2 documents, new and gone | Given a document that grew in each step, the cell of its row in the fifth column shows its change since the older tree. An agent or a document absent from the older tree reads `new` there, and one absent now reads `gone` | `tests/github/test_release_report.py` |
| S3 run rows | Given the older tree, when the table prints, then the suite's row and every leg's row read `—` in the fifth column | `tests/github/test_release_report.py` |
| S4 no older tree | Given no older tree, when the table prints, then it is the four-column table printed today, at exit 0 | `tests/github/test_release_report.py`, and the existing cases with their parser of four cells (G7) |
| S5 an older tree that cannot be read | Given an older tree that is no directory, or whose files cannot be read, when the script runs, then it exits 2, prints nothing on stdout and says on stderr that nothing was compared, as it does for the last tag's tree | `tests/github/test_release_report.py` |
| S6 the step | Given a pull request into `main`, when the step runs, then it resolves the older tag as H2 states, checks the tag's whole tree out and hands it to the script. Given fewer tags than H2 counts back, it hands no older tree and the table prints as in S4 | `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py`; the step's lines run in a clone (`frame/plan.md` *Phases*); the job's own run on the release pull request (Q2) |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The table under `### Against <TAG>`, its heading unchanged. Where the script is given an older tree, the header row is `\| What \| <TAG> \| Now \| Change \| Change since <OLDER> \|`, where `<OLDER>` is the older tag's name, and the delimiter row has five cells. The fifth cell of each preload row and each document row is the change from the older tree's reading to now, in the same form as the `Change` cell: `+<difference> (<share>)` with the share to one decimal as a percentage, `new` where the older tree has no reading, `gone` where now has none, and `—` where neither has one. The fifth cell of the suite's row and of each leg's row is `—`. The rows are the union of the last tag's readings and now's, as today, and the older tree adds no row. The header sentence above the table says that the fifth column compares the trees' readings alone. Where the script is given no older tree, the table is exactly the four-column table it prints today | the person preparing the release and the orchestrator weighing the table in the release pull request's body (`docs/releasing/release-checklist.md` *The release pull request*); `tests/github/test_release_report.py`; `tests/behaviour/test_every_shipped_agent_and_document_is_measured.py` |
| H2 | The older tag is found among the tags `origin/main` holds whose names start with `v`, in descending version order. It is the tag that stands 4 places after the last tag (the tag G2's command resolves), so the fifth column spans the release being prepared and the 4 before it. The count is set once, in the step, and Q1 may change it. Where the list holds no tag that many places after the last one, the step hands the script no older tree | the step and the script (`.github/workflows/test.yml`); the person who reads the column's header |

## Rule changes

- change
  file: docs/releasing/release-checklist.md
  section: The release pull request
  from: each leg's minutes and each document's bytes, beside the same reading
    at the last release tag, and under it each test file's priced cases
    and seconds at the tag and now. It fails nothing, and no row of it is
    a verdict. The table has no band, so a preload or a document that grew
    is a row for the judgment
  to: each leg's minutes and each document's bytes, beside the same reading
    at the last release tag. Each preload and each document also carries
    its change since an older release tag, a fixed number of releases
    before the last one, which the job's step sets and the column's header
    names. So growth split across releases in small steps shows as one
    total. Under the table stand each test file's priced cases and seconds
    at the tag and now. It fails nothing, and no row of it is a verdict.
    The table has no band, so a preload or a document that grew since
    either tag is a row for the judgment

## Removes

- nothing
  why: The work extends a report that fails nothing, with one column and the step's read of one more tag. Nothing in the tree reads growth across releases today, so nothing does what the column does and nothing can go in return (G9). The sentences that state what the table holds are rewritten where they stand (*Scope* item 5, `## Rule changes`).

Framed 2026-12-02 by framer, before the build.
