# Phase 1: 1796312032-the-settle-and-remaining-skills-audited

## What this phase found

**The frame held for this phase, with one departure from H2.** Each sentence F1 to F12 quotes stood at `3aa3d9d2c` as quoted, the case G8 names (`tests/text/test_settle_reads_before_it_removes.py`) read step 5 as G8 says, and `frame/keep-1.txt` held the one line of `skills/settle/rule-changes.md` S2 keeps (read). Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Departure: F1 rewrites words inside a bold lead that H2 holds as spelt.** The words "every check in your repository" that F1 names under *Answer every check that reads the corpus* stand inside that section's bold lead, and H2's list of the leads a row rewrites does not name it. The build kept F1's reading, since the row names those words and states what they become, so the lead now reads **A settle is not finished until every check in the repository being settled that carries a population floor over `agentory/threads/` has been answered.** Its opening words stand. `git grep -n -e 'A settle is not finished' -- .` printed only the lead itself, so no file cites it, and G8 names no case that reads it (executed). The reader is the framer, through the orchestrator, who decides whether H2 names the lead among its exceptions.

**F4: each fact of the removed sentences stands in a docstring, so no docstring was written (L3).** Read in `skills/settle/scripts/settle.py` and `skills/settle/scripts/no_item_commits.py` at `3aa3d9d2c`:

| Fact the skill stated | Docstring that holds it |
|---|---|
| one `git log -z --no-renames --full-history --diff-filter=D` over the whole history lists the deletions, and why `-z` and `--no-renames` | `settle.py#deleted_plans` |
| the plans' texts in one `git cat-file --batch` | `settle.py#blobs`, and `settle.py#earlier_judgments` for the call count |
| the adding commits in one `git log`, the oldest that adds the plan under any name | `settle.py#adding_plans` |
| the tags in one list, one peel each that follows a tag of a tag on every git, and one walk | `settle.py#versions` |
| the calls do not grow with the plans read, with or without `--all-earlier` | `settle.py#earlier_judgments`, whose EVERY reads all removing commits under the same batched calls |
| one `git log` of the range reads each commit's added files | `no_item_commits.py#log_of` |
| git's own trailer parser reads the trailers | the module docstring of `no_item_commits.py` |

**F4: two kept sentences were rewritten so that what a reader acts on stays.** Judged against F4's last cell, which keeps what each section lists and the limits no guard covers. (1) The removed range was the one place that said which adding commit a work item's line is dated by, the oldest that adds its plan under any name, so that qualifier moved into the kept sentence: "the lowest `vX.Y.Z` tag that holds the oldest commit adding its plan under any name". (2) The limit "because the query reads non-merge diffs" named the removed `git log` as "the query", so it now says that a deletion is read from the diff of the commit that made it and that a merge commit shows no diff of its own.

**F8: "outside it" had no antecedent once the sentences were split.** The sentence that follows F8's three statements said "every path outside it", and in the new order "it" could read as the dry run. It now names `agentory/threads/`, which is the place the dry run's bullet *What `--apply` removes* names for the same citations (read).

**Wording choices taken from L1** (`frame/plan.md` *Alternatives considered*, L1): F3's step 7 keeps the imperative the rest of the procedure uses, "take a default and write it down for the pull request body", since the procedure's heading names the settling session as the party that acts. F5 reads "a commit made before the trailer took the name `IADD-Routing`, which carries `Seal-Routing: no work item`". F12's second sentence reads "it cannot read, and review reads them". F11 cites `skills/commit-pr-convention/SKILL.md` *Branch names*, whose first bullet gives the branch cut from an issue its number. F7 cites `templates/setup/config.md` *Reference specs*, whose paragraph **What it governs.** has `agentic settle --from` read a reference root only where a person names it, whatever the key says (G20, read).

**The title's rename (R1) is a rename and adds no behaviour, so no case was written and no mutation run is owed.** Census: `git grep -n "section's latest decision" -- . ':!agentory/threads'` printed only the new title, and `git grep -n 'settle — write' -- . ':!agentory/threads'` printed nothing (executed). The case of S1, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, passed in the run below. No other unit of the phase adds behaviour: each change is prose (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*, the *Prose only* row).

**The case of *Scope* item 5 still holds its anchors.** `test_step_5_sends_the_session_to_the_section_for_the_released_routes` asserts the words "A settle's commit and a commit that moves the version stand in it and are no route", which F1's rewrite of step 5 kept whole, so the case was not changed (executed, below).

**No keep file line was added, changed or removed.** The kept line of `skills/settle/rule-changes.md` stands as it read.

**The runs (executed, at the working tree that `d9afb2f36` committed, before this record was written).**

- S2, the keep file's search of `frame/plan.md` *Phases*, printed nothing and exited 0. Before the build, at `3aa3d9d2c`, it printed `< skills/settle/SKILL.md:# settle — write each section's latest decision` and exited 1, so it could fail.
- S3, the command of G5, printed nothing and exited 1, `git grep`'s exit for no match. Before the build it printed `skills/settle/SKILL.md:262:   carries #1651, ...`, so it could fail.
- `bin/test tests/text tests/behaviour -q`: 1 failed, 1080 passed, 19 skipped. The failure was `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which names this work item for having no `gaps.md`. This phase writes `gaps.md` in its record commit `2bea27464`, and the same command at that commit passed: 1081 passed, 19 skipped.
- `bin/test <files> -q` over the files `git grep -l -e 'skills/settle' -e '"settle"' -- tests ':!tests/text' ':!tests/behaviour'` lists: 1287 passed.
- The same run of `tests/behaviour` printed one warning, `skills/code-review/SKILL.md:387 reads as a contract citation in a spelling the citation check does not read`. That file belongs to the part on `skills/code-review/` and stands as the base holds it, so this phase left it.
