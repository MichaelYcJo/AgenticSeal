# Grounding: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* | The cut follows the step (H1). A supporting file names its reader and step, and the text of that step names the file. The check of H4 takes every supporting file from this rule and needs no list |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A kept list of the files the check reads is dropped, and a moved text leaves no copy behind (H2) |
| `skills/agent-contract/SKILL.md` rule 23 | A result past what the harness shows is not opened from where the harness saved it, so an orchestrator that prints a longer file has no second way to its end |
| `docs/layout/the-record-layout.md` *The size a reader takes whole* | The rule of the bound has its home there, beside the one for a policy document |

## Facts

| # | Fact | Shown by |
|---|---|---|
| F1 | The shell shows an output of 30,000 bytes and saves one of 30,001 to a file with a preview. 16,000 two-byte characters, 32,000 bytes, were saved too, so the bound counts bytes and not characters. `BASH_MAX_OUTPUT_LENGTH` was unset. | executed on 2026-12-25 under Claude Code 2.1.358 on macOS: `python3 -c "print('x'*30000,end='')"`, the same with 30001, and with `'é'*16000` |
| F2 | What produces the symptom is the length of the files. `skills/implement/SKILL.md` holds 57,472 bytes, `skills/code-review/orchestration.md` 49,799, `skills/implement/orchestration.md` 46,593, `skills/code-review/gate-to-pull-request.md` 41,651 and `skills/code-review/SKILL.md` 37,832, which the issue does not name and the orchestrator's texts have it read. | executed: `wc -c skills/*/*.md` |
| F3 | The rest of the supporting files under `skills/` stand under the bound. `skills/verify/SKILL.md` holds 29,484 bytes, which leaves 516. `skills/settle/SKILL.md` holds 37,051, and no `orchestration.md` stands beside it. | executed: the same |
| F4 | The cut of H2 gives these sizes in bytes before the openings and the joints are written: `implement/orchestration.md` 16,586, `start-of-a-run.md` 21,974, `reports-and-lessons.md` 8,098, `code-review/orchestration.md` 15,020, `the-rounds.md` 21,540, `dispatch-and-opening.md` 13,259, `preflight.md` 13,812, `after-the-inspection.md` 8,395, `open-pull-request.md` 12,368, `broad-run.md` 16,587, `verify/orchestration.md` 17,163, `merge-of-the-base.md` 9,445. | executed: a program that made the cut in a clone |
| F5 | The comparison of H2 prints nothing for the files against themselves. For the cut of F4 it printed the old gate file's title, heading and opening, and the new files' titles, and nothing else. So the placement of H2 carries every sentence. | executed: the program of H2 in the clone at `17474b956` |
| F6 | The joints J1 to J26 are the references the cut of F4 left naming a text that is no longer in the same file, and the sentences whose *above*, *below* or *this section* then pointed at nothing. | executed: a program over the cut, then a read of each line it printed |
| F7 | `skills/implement/SKILL.md` *Procedure* is 47,147 bytes, and every numbered part under it is under 15,000. Of the sections the orchestrator's files cite, that one and the gate file's one section are past the bound. | executed: a program that measured each cited section |
| F8 | The citation check reads a path followed by a heading or a bold lead in italics. It reads no path that stands alone, and no heading named without a path. | `tests/behaviour/test_a_cited_section_stands_in_its_file.py` |
| F9 | `tests/text/test_a_moved_rule_leaves_its_definition.py` already holds an earlier cut of the same files: each lead stands once in its new file and not in the old one, the file names its reader and condition, and the step's text names the file. | the file |
| F10 | The `SessionStart` hook sends a session to *Orchestrator: the order inside a ticket* by its heading, so a session can start there without the file's opening. | `lib/core.py` |
| F11 | `agentic cost --work-item` prints the orchestrator's block with the figures H7 names. The comment it posts on a pull request holds that block. The table posted on #2148 was written by hand and says that it leaves the orchestrating session out. No text of the tree asks for a table on an issue. | executed: the command on this work item's directory; `gh issue view 2148 --json comments`; `gh pr view 2150 --json comments`; a search of the tree for the table |
| F12 | The branches of #2154, #2157 and #2159 change none of the six files that this work cuts or takes text from. | executed on 2026-12-25: `git diff --stat origin/release/next...HEAD` in each worktree |

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Keep the files whole and have the orchestrator page them with `Read` or by section | The run of milestone 187 and five of the six Owlery runs printed the file through the shell and did not come back for the rest | It leaves the length, which produces the symptom, and rests on the party noticing what it did not see |
| Keep `gate-to-pull-request.md` as the name of one of the pieces | A citation nobody re-pointed still resolves and reaches a file that no longer holds the rule | With the path gone, each stale citation fails the check |
| Put the broad run's steps in `skills/verify/orchestration.md` | Three returns and the measurement bind every repository, and the file would again mix them with text one setting never uses | The issue asks for one file for that case |
| Move *Three returns and stop* and the read of the base's tip with the broad run | An orchestrator whose `Test runner` names a check never opens the file, and both bind it | They stay where it opens them |
| A list of the files the check reads, in the test or in a configuration key | A new piece is added and not listed, and grows past the bound unseen | The tree already tells a supporting file from a `SKILL.md` |
| Read which files the orchestrator opens from the openings' words | An opening worded another way is not read | A script does not guess from words; the check reads every supporting file, the orchestrator's among them |
| A bound below 30,000 as a margin | A file is cut for a size no reader misses | The bound measured is exact, and the largest piece stands about 7,000 bytes under it |
| Split `skills/implement/SKILL.md` or `skills/code-review/SKILL.md` | The crafter, the framer and the proofer open their parts by heading, and each citation of them moves | The issue keeps the first whole, and the table of H5 serves both |
| A committed test that compares the pieces with the files before the cut | It needs the old commit in every checkout, and fails at the first later edit of a rule | The comparison is run at the build and at the round, and the case on the leads holds afterwards |
| Rewrite the list of files in `docs/layout/the-record-layout.md` as a pattern | Files the list leaves out today would owe a process row | It changes a rule this work does not touch |
| Have the orchestrator post the table on every work item's issue | Each user's repository gets a second comment that repeats the pull request's | The issue asks that a posted table hold the row, not for a new post |
