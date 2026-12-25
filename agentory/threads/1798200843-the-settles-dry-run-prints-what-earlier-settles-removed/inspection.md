# Inspection: 1798200843-the-settles-dry-run-prints-what-earlier-settles-removed

`<clone>` is a clone of the branch at the audited commit, and `<base>` one at 17474b9565e6c342dbf8175023aaf6b1c17be708.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The settle cases on the counts, on `--earlier-rows` and on local mode were seen red against the script as the frame's commit holds it | `trail/phases/phase-1.md`, the `agentic red` block | that block's command, in `<clone>` | holds: exit 1 with the old script, 16 cases failing, and exit 0 at the audited commit. The cases on the counts and on the older commits' line are among the failures |
| 14 breaks of `skills/settle/scripts/earlier_counts.py` each fail a case | `trail/phases/phase-1.md`, the first `agentic mutate` block | that block's command, in `<clone>` | holds: 14 red, none survived |
| 13 breaks of `skills/settle/scripts/settle.py`, its two calls into the new module among them, each fail a case | `trail/phases/phase-1.md`, the second `agentic mutate` block | that block's command, in `<clone>` | holds: 13 red, none survived |
| S11's case was seen red against the skill as phase 1 left it | `trail/phases/phase-2.md`, the `agentic red` block | that block's command, in `<clone>` | holds: exit 1 on the sentence that says when the earlier rows are printed, exit 0 at the audited commit |
| The dry run prints under 60,000 bytes for the work items released at `7d05d32ad` | `trail/phases/phase-1.md`, the line on S3; `trail/rounds/round-1.md` `## Probes` | `bin/agentic settle --released-at 7d05d32ad` in `<clone>` | holds: exit 0, 54,271 bytes. The section is 2,165 of them, against 146,907 at the base, and holds no row |
| The rows `--earlier-rows` prints are the rows the base prints, and every other section of the dry run is unchanged | `trail/rounds/round-1.md` `## Confirmations` | `<base>/bin/agentic settle --root <clone> --released-at 7d05d32ad`, compared by `diff` and `cmp` with the audited commit's dry run and with its `--earlier-rows` output | holds: 173 rows with their cells, releases and grounds equal and in the same order, and the text outside the section equal |
| `--earlier-rows` prints a document's rows, names a value no row names, and is refused beside `--apply` and `--from`; `--all-earlier` alone prints counts and no row | `trail/rounds/round-1.md` `## Probes` | `bin/agentic settle --released-at 7d05d32ad` in `<clone>`, with `--earlier-rows skills/core/SKILL.md`, `--earlier-rows docs/none.md`, `--earlier-rows --apply`, `--earlier-rows --from docs` and `--all-earlier` | holds: 5 rows, as many as the count line gives; one line for the value no row names; exit 2 with one sentence for each refusal; 62,991 bytes and no row under `--all-earlier` |
| No statement of the old output stands outside the places the frame lists | `trail/phases/phase-2.md`, the account of the search | that account's first and third searches, and a search of the documents, skills, templates and libraries for the settle beside its judgments | holds, as a sample: each hit states the counts, or a fact that did not change |
| `## Removes`: the edge cases left *What the dry run shows* | `frame/design.md` `## Removes` | `git diff <base>...HEAD -- skills/settle`, and a search of `docs` and `skills` for the words of the edge cases that moved | holds: the skill states none of them, and the docstring of `skills/settle/scripts/settle.py`, or of its reader `history`, does |
| `## Removes`: the rows left the default dry run | `frame/design.md` `## Removes` | the dry run of the fifth row | holds: the section prints no judgment, grounds or coordinate |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Direction: by default one line for each document judged against, with its count of rows in each release | `skills/settle/scripts/earlier_counts.py#count_lines`, called by `skills/settle/scripts/settle.py#report` | holds |
| Direction: a flag prints the rows | `skills/settle/scripts/settle.py#report_earlier_rows` | holds: `--earlier-rows`, for a document or for every row |
| Direction: the parts of *What the dry run shows* that only describe the output's edge cases move to the script's docstring | `skills/settle/SKILL.md` *What the dry run shows*; the docstring of `skills/settle/scripts/settle.py` | holds |
| What it could lose: the counts still show the document a judgment recurs on, and the rows are one flag away | the dry run at `7d05d32ad` | holds: the lines are ordered by the number of releases, and each names its releases |
| Done when: the default output of the block grows with the documents judged against and not with the rows | `skills/settle/scripts/earlier_counts.py#count_lines` | holds: a further row changes a figure and adds no text of its own |
| Done when: the rows can still be printed, and the settling session's procedure says when it prints them | `skills/settle/SKILL.md` *The settling session's procedure* step 5 | holds: before a section is rewritten, or would be if the kind also stood in an earlier release, with the command for a document, for no document and for the older settles |
| Done when: the dry run in this repository prints less than 60 KB for the work items released at `7d05d32ad` | the dry run at `7d05d32ad` | holds: 54,271 bytes |
| The release note | `changelog.md` | holds: each sentence agrees with what the script printed and with the issue |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `gaps.md` row 2, closed for the cases phase 1 adds or rewrites on Windows | In run 51788191312 the Windows job skipped two of the rewritten cases of `tests/skills/test_settle.py`: `test_a_path_opening_with_the_commit_marker_is_no_commit`, and both forms of `test_a_removed_plan_whose_path_holds_a_newline_is_named_and_the_rest_read`. Windows or its git cannot hold the paths they build, so they are not verified there. The other rewritten and added cases ran |

```aicd
target: 1d36a7277dea748ef971defe4dd100897a636f13 against 17474b9565e6c342dbf8175023aaf6b1c17be708
Verdict: cleared
```
