# Implementation Plan: the settle's dry run counts what earlier settles removed

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The default prints one line for each document with its counts by release (H1) | a kind that recurs is seen only as a number until the rows are printed | chosen: the lines grow with the documents and the releases read, and step 5 says when to print the rows |
| A document is a backticked `.md` path of the cell, and a row that names two is counted on both lines | the totals of the lines add up to more than the rows read | chosen: a kind that stands on either document shows on its line, and the heading says that a row can be counted twice |
| `--earlier-rows [DOCUMENT]` prints the section alone, for one document, several or all (H2) | a session that asks for every row still gets about 150 KB | chosen: the rows of one document are 39 KB at most today (`frame/grounding.md` F4), and the form with no value is what reaches a row that names no document |
| `--all-earlier` widens what is read and prints no row by itself | a person used to it for the rows gets counts | chosen: the counts name `--earlier-rows`, and the counts over every release can then be read alone |
| The window stays at the two newest removing commits | a kind that recurred only before them is not counted by default | chosen: H3's line names the flag, and the default does not grow with each release |
| The counting stands in `skills/settle/scripts/earlier_counts.py` | a module for a small count is one file more to open | chosen: which documents a cell names is a judgment of its own, and the script's other sections have such modules |
| The names, arguments and return shapes between the two modules, and how the count gets the release's tag | two spellings of one internal call | left to the build: no other program calls them |
| The sentences of the two headings, the refusals, the help text and the lines for a value no row names | a sentence that says less than the design asks | left to the build: a person reads what they say, which H1, H2 and S10 state, and no program reads their words; the cases that pin them are written with them |
| Any further statement of R1 or R2 outside `docs/` that the searches do not print | a sentence that states the old fact in other words stays | left to the build: the reader is the proofer, and the record is `trail/phases/phase-N.md` of the phase that rewrites the statement, under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The dry run prints counts, and `--earlier-rows` prints the rows. *Scope* items 1 to 4, H1 to H3; of *Scope* item 6, the docstring's usage text, its paragraphs on this section, and the help text; the statements of R1 in `skills/settle/scripts/settle.py` and `tests/skills/test_settle.py`. No choice is open but those the `left to the build` rows name | `uv run --no-project tests/run_tests.py -q tests/skills/test_settle.py tests/skills/test_earlier_counts.py`, and the test files that read a changed path and the tree-wide ones under the same runner. On the real path: `bin/agentic settle --released-at 7d05d32ad`, whose output is less than 60,000 bytes and holds no row of an earlier settle (S1, S3); `bin/agentic settle --released-at 7d05d32ad --earlier-rows skills/core/SKILL.md`, which prints the rows of that document alone, as many as its line counted (S6); the same command with no value (S7). None of these runs takes `--apply` | 307856fb2 |
| 2 | H1, H2, H3 | The settle's texts say what the counts are and when the rows are printed, and the edge cases stand in the docstring. *Scope* items 5 and 7, and of item 6 the skill's command list and step 5; the statements of R1 in the documents and in `skills/settle/SKILL.md`, and R2; the rows of `## Rule changes`. What stays and what moves is the design's table, bullet by bullet, and the builder decides none of it. A sentence that stays keeps its words unless the table or H1 to H3 change what it says | `uv run --no-project tests/run_tests.py -q tests/text/test_settle_reads_before_it_removes.py tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py tests/behaviour/test_docs_line_wrap.py tests/skills/test_settle.py`. For S11, a new case in `tests/text/test_settle_reads_before_it_removes.py` reads step 5 in the tree and holds the command `agentic settle --earlier-rows` and the condition it is run on. The next settle after the release is the act that first applies S11, and the settling session takes it | 0ae0c0fa2 |

## Overlap with the release

Read on 2026-12-25: the issues of #2145, #2154, #2155, #2156, #2157 and #2158, the list of files the branch of #2145 changes, and its change to `docs/running/what-a-script-gates.md`. The frames of #2154 and #2157 were unwritten templates then. #2156, #2157 and #2158 do not meet this work by their issues.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2145 | `docs/running/what-a-script-gates.md` *The checks*, in different rows of one table | #2145 | its build is done and in review, and this work changes one row, which it can keep through a merge of the base |
| #2154 | `docs/releasing/release-checklist.md`: its issue names the document for where two CI legs run, and this work rewrites one paragraph of *Settle what earlier releases left behind* | #2159 | #2154 waits on three consecutive CI runs before it is done, and the two change different paragraphs |
| #2155 | `skills/settle/SKILL.md` *The settling session's procedure* step 5, which cites a section of `skills/implement/orchestration.md` that #2155 moves | #2159 | #2155 starts later and re-points each citation of what it moves, so it reads step 5 as this work leaves it |

## Operational impact

- `agentic settle --all-earlier` prints counts where it printed rows. `agentic settle --all-earlier --earlier-rows` prints the rows.
- No gate changes. The dry run refuses nothing it did not refuse, puts no question to a person, and `--apply` removes what it removed.
- No migration, environment variable or dependency. The new module runs on the standard library.
- This pull request does not move the version.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. S2 holds the issue's first *Done when* item, S6, S7 and S11 the second, and S3 the third with its figure. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | The dry run prints less for the same reading, and the rows it no longer prints by default are printed on request. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What did the build's returns change in the frame? The row of `skills/settle/local-mode.md` in R1 reads rewritten, the table *What stays and what moves* names three details it had in no cell, and S11 has the counts read beside *The judgments*. | `--earlier-rows` prints a heading where the dry run prints no section, and the counts hold no kind of judgment to read. | `skills/settle/scripts/settle.py#report_earlier_rows` and `trail/phases/phase-2.md` |
| 2026-12-25 | On a line of counts, `no release tag` counts as no release where the lines are ordered. | The order puts the documents that recur across releases first, and a row with no tag names no release. | `frame/design.md` H1 |
