# Design: the settle reads earlier roots and squash routes

## Grounding

The tree as read at `8e07c2625`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a fact it reads exactly and keeps nothing beside the tree to stay in step with it. The root names are read from the history, and no list of names is kept (`frame/plan.md` *Alternatives considered*, rows 1 to 4). The same section asks what a new mechanism takes out in return, which `## Removes` answers. |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | What a script answers exactly stays a script. Which commits of a range add no file under a path is such a fact, so the dry run prints it and step 5 does not ask the settling session to compose the query (*Scope* items 4 to 6). |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | This work item's subject is the code and the settle's skill text, so the one policy sentence it changes is an operation of `## Rule changes`, and the build edits no file under `docs/`. |
| `docs/running/what-a-script-gates.md` *The checks* | The row of `agentic settle` states what the script reads, and the work adds a read to it (`## Rule changes`). |

Each fact below is labelled, with the command or the file that gave it.

**What the issue's first item stands on.**

- read: `skills/settle/scripts/settle.py`. The reader of the plans that earlier settles removed asks one `git log` for the deletions under `agentory/threads`, the name of the standing root, and reads a deleted path only where it is `agentory/threads/<id>/frame/plan.md`. It reads each path once, at the newest commit that deleted that path. The adding commits, which give each plan its release, are asked under the same one name. Every `git` of the script runs with `--literal-pathspecs`.
- executed, in this repository at `origin/release/next` (`1ce7000ec`): `git log --no-renames --full-history --diff-filter=D --name-only --format= origin/release/next`, its lines ending `plan.md` grouped by shape. The deleted plans stand under five shapes: `agentory/threads/<id>/frame/plan.md`, `iadd/threads/<id>/frame/plan.md`, `seal/threads/<id>/frame/plan.md`, `seal/specs/<id>/plan.md` and `specs/<id>/plan.md`.
- executed, same commit, by the probe `test_tmp_shapes.sh` in the framer's scratch directory, which reads each deleted plan at its deleting commit's parent and searches it for the line `## Judgments of the run`: every deleted plan that holds the section has the shape `<name>/threads/<id>/frame/plan.md`. Of the 253 deleted plans of the shapes `seal/specs/<id>/plan.md` and `specs/<id>/plan.md`, none holds it. Of the 193 under `seal/threads/`, 158 hold it, and the script reads none of the 193.
- executed, same commit, by a loop of `git show 235d41ff2^:<path>` over the plans `235d41ff2` deleted under `seal/threads/`: each of the 59 holds a dated row under the section's heading, so the run on the real path of phase 1 has rows to print.
- executed, same commit: `git log --reverse --format='%h %cs' -S'Judgments of the run' origin/release/next -- templates` gives `96c11614f` of 2026-10-31 as the first commit that puts the section into a template, and `git log --reverse --diff-filter=A --format='%h %cs' origin/release/next -- seal/threads` gives `ab14194b1` of 2026-10-28 as the first commit that adds a file under `seal/threads/`. The section is younger than the layout `<name>/threads/<id>/frame/`, so no template of the plugin wrote it into a plan of an older layout.
- executed, same commit, by the probe `test_tmp_removing.py` in the same directory: with the path's first directory free and each deleted path read once, the commit `be18441c6` (#1660), which renamed the root from `iadd/` to `agentory/`, counts as a commit that removed a plan, because with renames off it deletes `iadd/threads/<id>/frame/plan.md`. With each work item read once, at the newest commit that deleted its plan under any name, `be18441c6` counts as none, and the thirteen commits left are the settles.
- executed, in the clone of Owlery this machine holds, at its `origin/main` (`e57c5483`), by the same two commands: 79 deleted plans have the shape `seal/threads/<id>/frame/plan.md`, each holding the section, and the settles of its releases 0.0.1 to 0.2.0 are the commits that deleted them. The clone is behind its remote, so the issue's count of 78 is not checked against it. One deleted plan there stands at `agentory/threads/<id>/framer-run/plan.md` and holds the section (*Scope*, out of scope).
- executed, Owlery at `e57c5483`: the shape listing above printed no deleted plan of the shape `<name>/specs/<id>/plan.md` or `specs/<id>/plan.md`, so its history holds no removed plan of an older layout. The orchestrator's reading of the frame reports the same from `git log origin/main --diff-filter=D --name-only` there, filtered for those paths.
- executed, Owlery: `git ls-tree --name-only e57c5483 agentory/threads/` prints nothing, and the same command at `33f57033`, the parent of the 0.3.0 settle `6b6a5ccf`, prints 28 directories. `agentory/README.md` read with `git show` at `33f57033` opens with the marker `lib/optin.py#MARKER` holds, and `33f57033` holds `agentory/config.json`. The dry run ends at its settled line where the root holds no work item, so a run in a clone of Owlery reads the history only from a checkout of `33f57033`, and not from `e57c5483`.
- executed, Owlery: the two newest commits before `33f57033` that deleted a plan are `62d7602b`, under `agentory/threads/`, and `02d1bb73`, under `seal/threads/`; `f9f87436` and the ones before it deleted under `seal/threads/`.
- executed, same commit of this repository: the whole-history form of the deletions' `git log`, with no pathspec, ran in 0.06 seconds and printed 684 kB.
- executed, this repository at `dacbfe286` and Owlery at `e57c5483`: `git log --no-renames --diff-filter=A --name-only --format=` of the ref, each path of the shape `<top>/threads/<dir>/...` cut to its `<dir>`. Here it printed 246 names under the top directories `agentory`, `iadd` and `seal`, and in Owlery 150 under `agentory` and `seal`. Each name opens with one or more digits and a dash. Owlery's history adds no file under a `threads/` at another depth.
- executed, this repository: `git show 801465cb0^:seal/README.md`, the root's `README.md` before the commit that deleted it, opens with `# What AgenticSeal maintains in seal/`, and `lib/optin.py#MARKER` holds `# What IADD keeps in agentory/`. The marker changed with the root's name.

**What the issue's second item stands on.**

- read: `skills/settle/SKILL.md` *The settling session's procedure*, step 5. It lists the released `direct` routes by `git log --grep` on the trailer `IADD-Routing: no work item`, and on `Seal-Routing: no work item` for a release before the one that carries #1651.
- read: `skills/code-review/scripts/pr_merge.py`. `agentic pr-merge` runs `gh pr merge <N> --squash --match-head-commit <HEAD>` and passes no body, so GitHub writes the squash commit's message by the repository's own setting.
- executed, Owlery at `e57c5483`: `git log -1 --format=%B` of `84985880` and of `18282b4f`, two squash commits of pull requests routed `direct`. Each body holds one `Co-authored-by` line and no routing trailer.
- executed, Owlery at `e57c5483`, by a loop of `git diff-tree --no-commit-id --name-only -r --diff-filter=A <commit> -- agentory/threads seal/threads` over `git log --no-merges v0.2.2..v0.3.0`: of the 33 commits, five add no file under a `threads` directory. Four are the `direct` changes the issue names (`0c559d50`, `18282b4f`, `84985880`, `d475473f`), and the fifth is the settle of 0.3.0 (`6b6a5ccf`). None of the five carries a routing trailer.
- executed, Owlery: the same loop over `git log --no-merges 62d7602b..33f57033`, whose lower end is the newest commit before `33f57033` that removed a plan. The commits that add no file under a `threads` directory are `0c559d50`, `d475473f`, `84985880` and `18282b4f`, and no other.
- executed, this repository: the same loop over `git log --no-merges 1d1d9b1f8..origin/release/next`, whose lower end is the newest commit that removed a plan. Of the 35 commits, nine add no file under a `threads` directory, `0a3c5fa2b` among them. Each of the nine moves the version. One of them, `d7b7d9c98`, carries `IADD-Routing: no work item`.
- executed: the framer's first two tries at this listing, one with `git log -1 --diff-filter=A <commit> -- <path>` and one with `awk` over `git log --name-only`, printed nothing where commits qualified. The listing is the complement of a path-limited log, which no single `git log` gives.

**Structural assumptions of the plan.**

| Assumption | Where it holds | Shown by |
|---|---|---|
| The history of a ref holds each removed plan under the root name it was deleted at, so the names need no other source. | the history of `origin/release/next` in this repository, and of `origin/main` in Owlery | executed: the shape listing above |
| One reader reads the judgments of a standing plan and of a removed plan, and it takes a plan's text and no path, so a plan of any root name is read by it unchanged. | `skills/settle/scripts/settle.py` | read |
| The dry run returns before it reads any history where the root holds no work item. | `skills/settle/scripts/settle.py` | read |
| A new module beside `settle.py` is loaded by path through `lib/sibling.py`, as `settle.py` loads `rule_changes.py`. | `skills/settle/scripts/settle.py` | read |
| `git` parses a commit's trailers itself, through `%(trailers:key=...)` of a log format. | `git log` on this machine | executed: the loop above printed `d7b7d9c98`'s trailer value through that format |

**Other places that state what the work changes**, searched at `8e07c2625` with `git grep -n` on `log --grep`, on `git log -z --no-renames --full-history`, on ``over `agentory/threads` `` and on `removing commit`, outside `agentory/threads`:

- `skills/settle/SKILL.md` *What the dry run shows* and *The settling session's procedure*: changed by *Scope* items 3 and 6.
- `skills/settle/scripts/settle.py`, its module docstring, its comments and the docstrings of its units: changed by *Scope* item 3.
- `tests/skills/test_settle.py`: a docstring names the `git log` over `agentory/threads`. Changed with *Scope* item 1 where the build changes the query it describes.
- `docs/running/what-a-script-gates.md` *The checks*: changed by `## Rule changes`.
- `docs/releasing/release-checklist.md`: it says the section holds the plans of the two newest removing commits and that `--all-earlier` reads the older ones. Both hold as they stand, because the work changes which paths are read and not the window.
- `skills/settle/local-mode.md` *In local mode*: its bullet on the judgments earlier settles removed holds as it stands. It gains a bullet by *Scope* item 6.
- `skills/commit-pr-convention/SKILL.md`, `skills/implement/routing-question.md`, `skills/implement/orchestration.md`, `docs/method/iadd.md`, `docs/checks/the-routing-check.md`, `docs/checks/the-fold.md` and `docs/releasing/branch-and-release.md` say which commit carries the trailer. Each holds as it stands: the work changes how the settle lists such commits, not which commit carries the trailer.

**Checks that read the whole tree**, read in `CONTRIBUTING.md` *The test layout* and `tests/behaviour/test_this_repository_passes_its_own_checks.py`: `agentic layout --check` refuses a shipped module with no test file of its own, so *Scope* item 4 places the module and its test file in one phase. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a passage two rule documents share. No check read holds `skills/settle/SKILL.md` or `skills/settle/scripts/settle.py` to a size.

## Scope

In scope:

1. **The plans an earlier records root held are read.** In `skills/settle/scripts/settle.py`, the reading of the plans that earlier settles removed reads a deleted path of the shape `<name>/threads/<id>/frame/plan.md`, where `<name>` is one directory at the repository's top, of any name, and `<id>` is a work item's directory name, `<unix-epoch-seconds>-<slug>` as `skills/implement/SKILL.md` names it: one or more digits, a dash, then one or more characters other than `/` (`frame/plan.md` *Alternatives considered*, row 22). A directory under `<name>/threads/` whose name has another shape is no work item. It reads each work item once, at the newest commit that deleted its plan under any name. The rule holds for the default dry run and for `--all-earlier` alike (rows S1 to S3, S5 to S7, S18).
2. **A removed plan's release is read from the oldest commit that adds the work item's plan under any name** (row S4).
3. **The texts that state the reading say the new rule**: the bullet **The judgments earlier settles removed** of `skills/settle/SKILL.md` *What the dry run shows*, with its sentence on the one `git log`, its coordinate and its limits, and the module docstring, the comments and the unit docstrings of `skills/settle/scripts/settle.py` that state the path read. The bullet also says which shape is read and that an older layout is not.
4. **The commits that add no work item are listed by a module of their own**, `skills/settle/scripts/no_item_commits.py`, with its test file `tests/skills/test_no_item_commits.py`. The module answers one question: which commits of a range of a ref add no file under `<name>/threads/<id>/`, `<name>` and `<id>` as item 1 gives them, and carry no routing trailer that names a work item (rows S8 to S14, S18).
5. **The dry run prints the section *The commits that add no work item***, after *The judgments earlier settles removed* and before the named directories. `settle.py` wires the module's answer into the dry run and decides nothing of it (rows S8 to S16).
6. **The skill's text names the section.** `skills/settle/SKILL.md` *What the dry run shows* gains the bullet **The commits that add no work item**, with the section's rule, its range and its limits. Step 5 of *The settling session's procedure* sends the settling session to the section for the released routes and no longer to `git log --grep` on the trailer (`## Removes`). `skills/settle/local-mode.md` *In local mode* gains a bullet saying the section is not printed there and why (row S17).

Out of scope, each with why:

- **A plan of an older layout**, `<name>/specs/<id>/plan.md` or `specs/<id>/plan.md`. It is neither read nor named. No plan of those layouts holds the section in this repository, and the section is younger than the layout that replaced them (*Grounding*). Naming each would print a line for a file that holds no judgment.
- **A deleted file named `plan.md` at another path of a removed work item**, as Owlery's `agentory/threads/<id>/framer-run/plan.md` is. Its cause is a file away from its place, not a root's name, which is what the issue reports. The dry run names such a file only in a directory that stands. The orchestrator decided on 2026-12-03 that it stays out of scope and that no follow-up issue is opened: it is one record at the wrong path in another repository and not a records root the history renamed, and a settle that searched each `plan.md` under a removed work item would read scratch copies as judgments.
- **The listing under `--all-earlier`.** The flag widens the judgments of removed plans, as its refusals beside `--apply` and `--draft` say. The issue asks for the released routes of the settle at hand.
- **Local mode.** No ref holds a local root, so every commit adds no file under it, and a local-mode commit carries no trailer. Nothing in git tells a `direct` commit from another there (row S15).
- **A directory of the project's own under `<name>/threads/` whose name has a work item's id shape**, such as `src/threads/1-x/`. It is read as a work item. No fact of the path tells it from one, and holding `<name>` to a directory that opens with the records root's marker would refuse the plans removed under `seal/threads/`, which the issue asks to read (`frame/plan.md` *Alternatives considered*, rows 22 and 24).
- **A root that holds no work item.** The dry run returns its settled line before it reads the history (*Grounding*), and this work keeps that.
- **A routing trailer in the squash commit's body.** `frame/plan.md` *Alternatives considered* row 9 drops it.
- **What a merge commit's own resolution added or deleted.** The listing reads non-merge commits, as the reading of removed plans does, and the bullet of *Scope* item 6 states the limit.
- **The version.** The release moves it in a pull request of its own.

## User scenarios & acceptance *(mandatory)*

In each row the ref is `--released-at`, `<short>` is a commit's short hash, `<name>` and `<id>` are as *Scope* item 1 gives them, and a removing commit is a commit at which a removed plan is read.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a plan removed under an earlier name is read | Given a commit on the ref that deleted `seal/threads/<id>/frame/plan.md`, a plan holding rows of *Judgments of the run*, and no directory `<id>` under the standing root. When `agentic settle --all-earlier` runs. Then each row is printed in the group of its `Judged against` cell, at the coordinate `<short>^:seal/threads/<id>/frame/plan.md:<line>`. The default dry run prints the same where that commit is one of the two newest removing commits. | a case of `tests/skills/test_settle.py`; the run on the real path of phase 1 |
| S2 a renamed root is no removal | Given a commit that deletes `<old>/threads/<id>/frame/plan.md` and adds `<new>/threads/<id>/frame/plan.md`, and a later commit that deletes the plan under `<new>`. Then the plan is read once, at the later commit's parent. The renaming commit is no removing commit: it takes no place among the two the default dry run reads, and the line counting older commits does not count it. | a case of `tests/skills/test_settle.py` |
| S3 a moved plan whose directory stands | Given the renaming commit of S2 and a directory `<id>` under the standing root. Then no row of that plan is printed under *The judgments earlier settles removed*. | a case of `tests/skills/test_settle.py` |
| S4 the release of a moved plan | Given a plan added under `<old>` by a commit that tag `v1.0.0` holds, moved to `<new>` by a commit only `v2.0.0` holds, and removed under `<new>`. Then its work item's line reads `released in v1.0.0`. A plan no commit on the ref adds under any name keeps the sentence that says so. | a case of `tests/skills/test_settle.py` |
| S5 a history with one root name | Given a history whose deleted plans all stand under the standing root's name. Then the section prints what it printed before this work. | the cases `tests/skills/test_settle.py` holds at `8e07c2625`, unchanged and green |
| S6 a plan the reader cannot read, under any name | Given a deleted plan under an earlier name whose path holds a newline, or whose text git does not hold at the removing commit's parent, or that holds a heading near the section's. Then it is named as not read at `<short>^:<path>`, with the reason the section gives such a plan under the standing name. | a case of `tests/skills/test_settle.py` |
| S7 a `git` that fails | Given the deletions' `git log` exits non-zero. Then the section names the command with what git said, reads no row, and the dry run goes on and exits 0. | the case `tests/skills/test_settle.py` holds for it, run against the new query |
| S8 a commit that adds no work item is listed | Given a removing commit R on the ref, and after R on the ref a commit D that adds no file under `<name>/threads/<id>/` and carries no routing trailer. When `agentic settle` runs. Then the section *The commits that add no work item* lists D with its short hash, its commit date and its subject. | a case of `tests/skills/test_no_item_commits.py`; a case of `tests/skills/test_settle.py` for the printed section; the run on the real path of phase 2 |
| S9 a work item's commit is not listed | Given after R a commit that adds a file under `<name>/threads/<id>/`, and a commit that adds none and carries `IADD-Routing: <id>`. Then neither is listed. | a case of `tests/skills/test_no_item_commits.py` |
| S10 a commit whose trailer reads `no work item` | Given after R a commit that adds no file under `<name>/threads/<id>/` and carries `IADD-Routing: no work item`. Then it is listed, and its line says it carries that trailer. A commit carrying one trailer that names a work item and one that reads `no work item` is not listed. | a case of `tests/skills/test_no_item_commits.py` |
| S11 the trailer of an older build | Given the commits of S9 and S10 with the key `Seal-Routing` in place of `IADD-Routing`. Then each is read as S9 and S10 state. | a case of `tests/skills/test_no_item_commits.py` |
| S12 the range | Then R, each commit R descends from, and each merge commit are not listed. The listed commits stand newest first, in the order `git log` of the range gives. | a case of `tests/skills/test_no_item_commits.py` |
| S13 a ref with no removing commit | Given a ref on which no commit removed a plan. Then the range's lower end is the commit that `git log` of the ref lists last among the commits adding a file under `<name>/threads/<id>/`, and where the range lists a commit, the section's first line names that commit as the one the range opened after. Where it lists none, no line names it and S16 holds. Given a ref with no such commit either. Then the section says in one line that it found no commit to start from, and lists none; the section is printed for that line though it lists nothing (`frame/plan.md` *Alternatives considered*, row 19). | a case of `tests/skills/test_no_item_commits.py` |
| S14 a `git` that fails | Given the listing's `git log` exits non-zero. Then the section names the command with what git said, lists no commit, and the dry run goes on and exits 0. | a case of `tests/skills/test_no_item_commits.py` |
| S15 local mode | Given a root under the common git directory. Then the section is not printed. | a case of `tests/skills/test_settle.py` |
| S16 nothing to list, and the other flags | Given a range in which each commit is one of S9 or S12, whether the range opened after a removing commit or after the commit of S13's first clause. Then the section is not printed. The section is printed with no commit listed only for the line of S13 that says it found no commit to start from, and for the line of S14. Under `--all-earlier` the section prints what the default dry run prints. `--apply` and `--draft` print none of it. | a case of `tests/skills/test_settle.py` |
| S17 step 5 names the section | Given `skills/settle/SKILL.md` in the tree. Then step 5 of *The settling session's procedure* names *The commits that add no work item* as where the settling session reads the released routes that no work item holds, and says that a settle's commit and a commit that moves the version stand in it and are no route. | a case of `tests/text/test_settle_reads_before_it_removes.py` that reads the file in the tree |
| S18 a project's own directory under `<name>/threads/` | Given a commit that deletes `src/threads/pool/frame/plan.md`. Then it is no removing commit. Given after R a commit that adds `src/threads/pool/worker.c` and carries no routing trailer. Then it is listed as S8 lists D. Given a ref with no removing commit whose oldest commit adding a file under a `threads/` adds `src/threads/pool/worker.c`. Then the range does not open after that commit. | a case of `tests/skills/test_settle.py`; cases of `tests/skills/test_no_item_commits.py` |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `skills/settle/scripts/settle.py` holds a public function named `removing_commits`. It returns the removing commits of a ref under the rule of *Scope* item 1, newest first, each with its full hash, before the window of the default dry run is applied, and it returns none where no commit removed a plan. It raises `RuntimeError` with what git said where its `git` fails. The reading of removed plans takes its removing commits from it, so the two cannot differ. Its arguments are left to the build (`frame/plan.md` *Alternatives considered*, row 14). | phase 2, whose range opens at the first commit it returns |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: of the plans the two newest removing commits deleted, or of every removed plan under `--all-earlier`
  to: of the plans the two newest removing commits deleted under a records root of any name, or of every removed plan under `--all-earlier`; and, through one more `git log`, the commits since the newest removing commit that add no file under a records root's `threads/` and whose routing trailer names no work item

## Removes

The work adds one printed section to the dry run. In return it takes out the two instructions of step 5 that had the settling session compose a `git log --grep`, which found no `direct` route in Owlery 0.3.0 (the issue, and *Grounding*).

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The instruction to list each released commit whose trailer reads `IADD-Routing: no work item` by `git log --grep` | `skills/settle/SKILL.md` *The settling session's procedure* | The section of *Scope* item 5 lists such a commit, with its trailer, whether or not a squash kept the trailer. |
| The instruction to list a commit of a release before the one that carries #1651 by `git log --grep` on `Seal-Routing: no work item` | `skills/settle/SKILL.md` *The settling session's procedure* | The section reads both keys (row S11), and the bullet of *Scope* item 6 says so. |

Step 5's sentence on `git log --grep` of a commit's short hash stays: it lists the later commits that name a route, which is another read.

Framed 2026-12-03 by framer, before the build.
