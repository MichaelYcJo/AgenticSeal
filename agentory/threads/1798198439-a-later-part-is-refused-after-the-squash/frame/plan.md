# Implementation Plan: a later part of a work item keeps the rounds its base already holds (#2145)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. A close stands by the same round record at a commit that HEAD and the base share, and never by the base's tip | An earlier part that a person merged over a red check is taken as judged | chosen: HEAD descends from that commit and the base holds it, so the fix is in the tree under review and the branch's own commits cannot make the evidence. A merge over a red check is the person's own act |
| D2. The comparison is of one finding: its number, its verdict with the commit as written, and the paths of both `location:` lines. The `answer:`, the severity and the prose are not compared | A later part rewrites an `answer:`, and the close stands | chosen: these are the values the check already decides a close by, and no script decides on the others |
| D3. The shared commits are all that `git merge-base --all` prints, and one that holds the record is enough | none found | chosen: `frame/grounding.md` F6 |
| D4. A later part owes what commits after a last round owe on one branch, over its own commits: a verifying round, or the inspector's `confirms:` lines where they are small by count | The inspector of a small later part confirms again what an earlier inspection confirmed | chosen: one rule for both, and the newest verdict block is the one the check reads |
| D5. A held close of the last record is a fix of the records alone by its `location:` paths, each of them, and not by what its commit changed | A fix whose finding also named a path outside the records owes a `confirms:` line that one branch would not ask | chosen: a clone that lacks the commit has to give the same answer |
| D6. The method stands in a file of its own, named in `skills/implement/orchestration.md` *What the answer writes* | An orchestrator that never opens that section cuts the branch without it | chosen: that section is where the `Branch` row is written, which a later part changes, and it already sends the orchestrator to `skills/implement/multi-repository.md` the same way |
| D7. The refusal of a `fixed` commit keeps its opening words and its last clause says both ways a commit can stand | none | chosen: a person who edited a close of an earlier part learns why it no longer stands |
| D8. `agentic path` is left as it is | It draws no step to come on a later part before its inspection | chosen: *Cases left out* of `frame/design.md` gives the reason |
| The names inside `lib/earlier_part.py` but `texts`, how it takes the reader of a record or a memo, and whether the chain check asks once or for each finding | none | left to the build: no other person, program or phase reads them, and each command already keeps git's answers for its run |
| The exact words of the refusal's last clause (D7), of the file of H4 and of the policy paragraphs, where the frame quotes none | none | left to the build: the frame states what each has to say, and a round reads whether it does |
| Each further statement of R1 or R2 outside the policy root that the searches did not print | A sentence in other words stays on the old rule | left to the build: the proofer stands on it, and reads what was found in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The pull request check takes a later part whose earlier part was squashed or rebased into the base, and still refuses a close the base does not hold. *Scope* items 1, 2 and 5, and item 6 for the first three rows of `## Rule changes` and for the row of `chain_check.py`; H1, H2, H5; R1. D7 is part of it. The build takes no judgment here that the frame does not name: H2 gives each comparison. | `bin/test tests/lib/test_earlier_part.py tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/lib/test_core.py -q`, then `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command of `agentory/config.json`. For the issue's first *Done when* item, a case for each of S1, S2, S3 and S5 that starts `chain_check.py` as a command over a repository git built, with a squash and with a rebase, and no reader replaced. The cases that S4, S6 to S10, S14 and S15 name stand beside them. Each case that a later part passes is seen red against the code before the change with `agentic red`; each case that a close is refused passes on that code, so it is seen red with its one comparison taken out, with `agentic mutate` | 1ff6b94d4 |
| 2 | H1 | The preflight takes the closed memo rows of an earlier part. *Scope* item 3, and item 6 for the fourth row of `## Rule changes` and for the row of `gate_records.py`; H3; R2. | `bin/test tests/skills/test_gate_records.py tests/lib/test_earlier_part.py tests/skills/test_close_row.py -q`, then `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command. For S11 and S12, cases that start `gate_records.py` as a command over a repository git built, S11 also in a clone that lacks the commit. Red as in phase 1 | 6a7c812d7 |
| 3 | H2, H3 | The method tells an orchestrator how a work item merged in parts goes on. *Scope* item 4; H4. The new file is named in the two lists of `frame/grounding.md` F11. The build also writes `changelog.md`, a `### Fixed` entry and the `### Process changes` table, since the work changes `skills/core/SKILL.md` and `skills/implement/orchestration.md`. | `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command. For the issue's second *Done when* item, a case that reads `skills/implement/merged-in-parts.md` in the tree for each of H4's seven statements, and `skills/implement/orchestration.md` for the sentence that names the file, each seen red with its sentence taken out | 868087b94 |

## Overlap with the release

The spawn names no other work item of the release, and the issue orders this work against none.

## Operational impact

- **Failure direction.** The two checks refuse less: a close, a `target:` and a closed row that the base already holds. The wrong allow is a close that an earlier pull request carried in over a red check. The wrong deny, today's, stops every later part of a work item until a session joins two histories by hand.
- **Prompt budget.** None: no question goes to a person.
- **What it reads.** The round records and `gaps.md` at each commit `git merge-base --all` prints for HEAD and the base, through the readers the checks already use. A record there with a line its reader refuses holds nothing, and the check does not name it. Whether an earlier fix holds is read by the next round or the inspector, as on one branch.
- **Platforms not tested.** The probes ran on macOS with git 2.54. The commands are `git merge-base --all` and `git cat-file blob <commit>:<path>`, since `git show` prints a directory too. Linux and Windows are the pull request's checks'.
- **Older builds.** A connected repository's workflow runs the check of the release its gate record names, so a later part is refused there until a session gates its work with a release that holds this. No record changes its form.
- No migration, no new environment variable and no new dependency. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. S1 to S3 with S5 hold the issue's first *Done when* item, and S13 with H4 the second. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `fix:`. | Two checks refused a branch whose earlier part the base already holds, and the change corrects what they read. It adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
