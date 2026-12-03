# Implementation Plan: the settle reads earlier roots and squash routes

## Technical context

The tree as read at `8e07c2625`.

- `skills/settle/scripts/settle.py`: the dry run, the reading of the plans earlier settles removed, the adding commits and the tags. The structural assumptions the plan makes about it are the rows of `frame/design.md` *Grounding*, **Structural assumptions of the plan**.
- `skills/settle/SKILL.md` *What the dry run shows* and *The settling session's procedure*: the text the settling session acts on.
- `skills/settle/local-mode.md` *In local mode*: what changes where the root is local.
- `tests/skills/test_settle.py` and `tests/text/test_settle_reads_before_it_removes.py`: the cases that hold the script and the skill's text.
- `lib/sibling.py` and `lib/gitcmd.py`: how a module beside `settle.py` is loaded, and how each `git` is started.

## Alternatives considered

| # | Approach | Failure scenario | Verdict |
|---|---|---|---|
| 1 | Learn the root names from the history: read each deleted path of the shape `<name>/threads/<id>/frame/plan.md`, `<name>` one directory of any name at the repository's top. | A repository that deleted a file of that shape under a directory of its own, unrelated to the plugin. Its commit counts as a removing commit and can take one of the two places the default dry run reads; the file holds no section, so no row is printed for it. | chosen: the history is the one record of the names a root took, and it needs no upkeep at the next rename. `frame/design.md` *Grounding* shows that each plan holding the section has this shape in both repositories read. |
| 2 | Keep the history as the source of removed plans, as the script does at `8e07c2625`. | A shallow clone lists no plan deleted past its boundary, which the skill already states as a limit. | chosen: the premise that keeps it is that the history of the ref holds each removed plan under the name it was deleted at, shown by the shape listing of `frame/design.md` *Grounding*. |
| 3 | Replace the history read: `--apply` writes the judgments of each plan it removes into a file under the root, and the dry run reads that file. | The file is a copy kept beside the tree. It holds nothing of the plans removed before the release that adds it, which are the plans the issue reports as unread. | rejected |
| 4 | A list in the script of the names the plugin's root has taken. | The next rename of the root leaves the list one name short unless its author remembers the list, and the settle again reads none of the older plans, silently. | rejected |
| 5 | A flag or a config key by which a person names the earlier roots. | It asks a person for a fact the history holds, at each settle or once per repository. | rejected |
| 6 | Read each work item once, at the newest commit that deleted its plan under any name. | Two work items that share an id under two root names would be read as one. An id opens with the second its directory was made in, so the build does not guard this. | chosen: with each path read once, the commit that renames a root counts as a removing commit, as `be18441c6` does in this repository (`frame/design.md` *Grounding*), and takes one of the two places of the default dry run from a settle. |
| 7 | Read the plans of the older layouts too, `<name>/specs/<id>/plan.md` and `specs/<id>/plan.md`, or name each as not read. | In this repository at `origin/release/next` (`1ce7000ec`) that is 253 plans, none of which holds the section. Read, their commits count as removing commits and the line counting older commits grows with nothing to read behind it. Named, `--all-earlier` prints 253 lines that send the reader to no judgment. | rejected: the section is younger than the layout that replaced them (`frame/design.md` *Grounding*). |
| 8 | List the routes no work item holds from a fact a squash keeps: a non-merge commit that adds no file under `<name>/threads/<id>/`. The script prints the listing as a section of the dry run. | The section also lists a settle's commit and a commit that moves the version, which are no routes. Step 5 says so, and the settling session reads each line. | chosen: the fact stands in the commit's own diff, so no merge method and no repository setting can drop it. In Owlery `v0.2.2..v0.3.0` it finds the four `direct` changes the grep missed (`frame/design.md` *Grounding*). |
| 9 | A routing trailer that the squash commit's body carries. | GitHub writes a squash commit's message by the repository's setting, and `agentic pr-merge` passes no body. A person who merges on GitHub's page writes whatever message they choose. A `direct` pull request merged that way is again not listed, and nothing says so. | rejected |
| 10 | Step 5 names the `git` commands, and the settling session composes the listing. | The listing is the complement of a path-limited log, which no single `git log` gives. The framer's first two tries printed nothing where commits qualified (`frame/design.md` *Grounding*). A session that gets it wrong reads an empty listing as no `direct` route. | rejected |
| 11 | Leave out of the listing a commit whose routing trailer names a work item, read through git's own trailer parser under the keys `IADD-Routing` and `Seal-Routing`. | A commit whose message names a work item in prose and not in a trailer is listed. That is correct: only the trailer is the plugin's form. | chosen: where a repository merges without squashing, each commit of a work item's branch reaches the ref, and most add no file under the root. Without this rule the section would list them all. The two keys are the two the plugin has written, which step 5 names at `8e07c2625`. |
| 12 | Open the range at the newest removing commit, and where the ref has none, at the commit `git log` of the ref lists last among those adding a file under `<name>/threads/<id>/`. | Where a settle's pull request removed no directory, the range runs back to the settle before it, and the section lists commits an earlier settle already read. | chosen: the work items that stand are those released since the last removal, so their routes and the routes beside them share that range. The second bound keeps a repository's first settle from listing each commit made before it adopted the plugin. |
| 13 | Take out step 5's two `git log --grep` instructions on the trailer. | A session that settles at a root holding no work item gets no section, and no instruction to grep. Step 5 reads the judgments of released work items, and such a root has none. | chosen: the section lists each commit the grep listed in its range, with its trailer, and the ones the grep missed. Two ways to list one thing would leave the session to choose between them. |
| 14 | The arguments of `removing_commits` (`frame/design.md` *Data & interfaces*, H1). | | left to the build: phase 2 stands on what phase 1 takes, and reads it in `trail/phases/phase-1.md` under `## What this phase found`. |
| 15 | How the deletions and the adds are asked of git now that the path's first directory is free: one log of the whole history filtered by the shape, or another form. Every `git` of the script runs with `--literal-pathspecs`, so a glob pathspec is not read as one. | | left to the build: no other person, program or later phase breaks on either way, because the plans read are the same. The whole-history log ran in 0.06 seconds in this repository (`frame/design.md` *Grounding*). |
| 16 | The full text of the section's heading, of each line, of the line of S13 and of the line of S14, beyond what `frame/design.md` rows S8, S10, S13 and S14 state each holds; and the names and arguments of the units of `no_item_commits.py`. | | left to the build: no other program reads the dry run's text, and the cases that pin it are written in the same phase. |
| 17 | From where `no_item_commits.py` takes the helper that runs `git` and raises with what git said. | | left to the build: no other person, program or later phase breaks on either way. |
| 18 | Each further place outside the policy root that states what the work changes and that the search of `frame/design.md` *Grounding* did not print, a docstring, a comment, a message or a case among them. | | left to the build: the proofer and the inspector stand on what the build finds, and read it in `trail/phases/phase-N.md` under `## What this phase found`, of the phase that changes the fact. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1, 2 and 3, and H1. | `bin/test tests/skills/test_settle.py -q`; `bin/test tests/text/test_settle_reads_before_it_removes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`; `bin/agentic layout --check`. The issue's first *Done when* item, on the real path: `bin/agentic settle --all-earlier --released-at HEAD` at the repository's top exits 0, and *The judgments earlier settles removed* holds a row whose coordinate opens with a short hash followed by `^:seal/threads/`. | |
| 2 | H1 | *Scope* items 4, 5 and 6, and the two rows of `frame/design.md` *Removes*. | `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q`; `bin/test tests/text/test_settle_reads_before_it_removes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_a_moved_rule_leaves_its_definition.py -q`; `bin/agentic layout --check`. The issue's second *Done when* item, on the real path: `bin/agentic settle --released-at HEAD` at the repository's top exits 0 and prints the section *The commits that add no work item* with a line holding `0a3c5fa2b`; and the case of row S17, which reads step 5 in the tree's `skills/settle/SKILL.md`. | |

## Overlap with the release

The spawn names #1778 and #1770, which the base held merged at `1ce7000ec`, and #1584 and #1546, which were open with no branch on 2026-12-03. Read as their issues stood that day, #1584 changes the pin of the pull request checks and #1546 the place a release's measurements go; neither changes a file under `skills/settle/` or a case of `tests/skills/test_settle.py`, and neither adds a check that reads the files this work changes. None meets this work.

## Operational impact

No migration, no new environment variable and no new dependency. `agentic settle`'s dry run prints one more section where a commit qualifies, and with `--all-earlier` it prints the judgments of plans removed under an earlier root name, which it did not read before. A repository that pins an older release of the plugin for its checks is not affected: no check reads the dry run.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
