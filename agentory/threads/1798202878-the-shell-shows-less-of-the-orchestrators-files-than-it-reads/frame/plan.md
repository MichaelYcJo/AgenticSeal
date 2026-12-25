# Implementation Plan: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. Cut the files at the step that opens each piece (H1, H2) | A rule moves to a piece that no step opens | chosen: the length of the files is what produces the symptom (`frame/grounding.md` F2). Each piece is named in the text of its step, and a case holds that |
| D2. Keep the path `skills/implement/orchestration.md` and `skills/code-review/orchestration.md` for the piece most texts cite, and take the path `gate-to-pull-request.md` out of the tree | A citation keeps a path that resolves and no longer holds the rule | chosen: the section heading a citation names has left the kept files, so the citation check fails on it. The gate file had one heading for everything, so only its removal shows each stale citation |
| D3. What binds both settings of `Test runner` stays in a file every orchestrator opens | Text of the broad run still meets a repository that takes none, such as the gate's command in `preflight.md` | chosen: H2 divides the one mixed paragraph by sentence, and its paragraph for the other setting reads as before. A rule lost to one setting costs more than a sentence it does not use |
| D4. A table of parts and steps for both `SKILL.md` files past the bound (H5) | The table leaves out a part added later | chosen: the orchestrator's texts have it read `skills/code-review/SKILL.md` too, which is past the bound, so the issue's first *Done when* line covers it. The check fails where a part is missing from the table |
| D5. The check reads every supporting file under `skills/` (H4) | It also holds files only another party opens | chosen: those files stand under the bound today, a party opens each of them whole, and no list has to follow the tree |
| D6. A comparison of sentences run at the build and at the round, and no committed one (H2) | A later edit drops a rule | chosen: that is a change the round of that edit reads. The program was run on a cut made in a clone and printed what the cut left out and no more (F5) |
| D7. The rule on a token table binds a table wherever one is posted, and asks for no post (H7) | An orchestrator posts none | chosen: `agentic cost --work-item --post` already puts the orchestrator's block on the pull request (F11). The gap is in the table written by hand |
| D8. The compaction paragraph moves to `the-rounds.md` | An orchestrator with no round never opens it | chosen: its text acts before a finding is routed or a report verified, and its other act, a spawn prompt, opens the round record, which such a run lacks |
| D9. The check comes in the last phase | A piece grows past the bound between two phases | chosen: before the last cut the tree holds files past the bound, so the check would fail each earlier phase's commit |
| The wording of the new files' openings, of the sentences J12 and J29 add and of the steps in the tables of H5, and where a line wraps | None | left to the build: H1, H3 and H5 fix the file, the condition and the part, and no reader matches the words. The cases that hold them are the same phase's |
| Which test holds each re-pointed path, beyond the files the searches of `frame/design.md` print | None | left to the build: the citation check and the suites of the phase name each case that reads a file at its old place |
| Each further statement of R1 to R6 the searches do not print, outside the policy root | A sentence still says that a rule stands in the old file | left to the build: the proofer of the first round stands on it and reads each such place in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

The files a phase cuts are compared by the program of `frame/design.md` H2, with the lists its cell gives, each path under `skills/`. Each line it prints is one that H1, H3 or a title gives, and the phase record holds the output.

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The start of a run and the rules for reports and lessons each stand in a file of their own, opened at their step. *Scope* items 1 and 9; the rows of H1, H2 and H3 on `implement/orchestration.md`, `start-of-a-run.md` and `reports-and-lessons.md`, J27 and J28 among them; R1, with its `## Rule changes` places. It adds the sentences of J29 for these files and the sentence on one call for each file | The suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_settle.py tests/skills/test_gate_records.py -q`. Each rule in one piece: the comparison with old `implement/orchestration.md` and new `implement/orchestration.md`, `implement/start-of-a-run.md`, `implement/reports-and-lessons.md`. Named at its step: the entries for the two files in `tests/text/test_a_moved_rule_leaves_its_definition.py`, which read the tree. Each citation: `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and a read of the places of R1 that name no section | 71a6914cf |
| 2 | H1, H2, H3 | The review rounds, and the dispatch with the pull request's opening, each stand in a file of their own. *Scope* items 2 and 9; the rows of H1, H2 and H3 on `code-review/orchestration.md`, `the-rounds.md` and `dispatch-and-opening.md`, with their part of J28 and J29; R2, with its `## Rule changes` places | The suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_chain_check.py tests/skills/test_pr_body.py -q`. The comparison with old `code-review/orchestration.md` and new `code-review/orchestration.md`, `code-review/the-rounds.md`, `code-review/dispatch-and-opening.md`. The two new entries and the citation check as in phase 1 | a5fee7429 |
| 3 | H1, H2, H3 | The steps from the preflight to the open pull request stand in three files, and what only a repository that takes its own broad run needs stands in a fourth. *Scope* items 3, 4 and 9; J12 to J26 with their part of J28 and J29; R3, R4, R5, with their `## Rule changes` places, the list of `docs/layout/the-record-layout.md` in whole among them; the first two `## Removes` rows | The suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_chain_check.py tests/skills/test_gate_records.py tests/skills/test_pr_merge.py tests/skills/test_pr_body.py tests/skills/test_broad_gate.py tests/skills/test_session_cost.py -q`. The comparison with old `code-review/gate-to-pull-request.md`, `verify/orchestration.md`, `code-review/merge-of-the-base.md` and new `code-review/preflight.md`, `code-review/after-the-inspection.md`, `code-review/open-pull-request.md`, `code-review/broad-run.md`, `verify/orchestration.md`, `code-review/merge-of-the-base.md`. The search of R3 prints no line. The four new entries and the citation check as in phase 1, and the case of A7 | bc0a41ef0 |
| 4 | H1, H2 | A check holds every supporting file under what the shell shows, the two long skill files say which part the orchestrator opens at which step, and a posted token table holds the orchestrator's row. *Scope* items 5, 6, 7 and 8; H4, H5, H6, H7; R6; the bound's row and the first H6 row of `## Rule changes`; the last `## Removes` row; `changelog.md` with its `### Process changes` | The suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_session_cost.py tests/skills/test_orchestrator_window.py -q`. The comparison with `implement/routing-question.md` and `docs/running/the-routing-declaration.md` in both lists. Under the bound: the check on the tree, shown red with `agentic red --from 17474b956` over the cut files, and one shell call of the builder's that prints the largest supporting file and shows its last line. The orchestrator takes two runs. The first spawns an agent's session: a session on a clone of the branch as its plugin directory, asked to take a work item from its last round to the open pull request on paper, opens `preflight.md`, `after-the-inspection.md` and `open-pull-request.md`, and then the measurement in `skills/verify/orchestration.md`, each shown whole. The second needs the orchestrator's own transcript: it writes this work item's token table from `agentic cost --work-item <dir>` by the text of H7, and the table holds the orchestrator's row | 5fe32d586 |

## Overlap with the release

Read on 2026-12-25 in the worktrees of the items and in their issues. None of the three built branches changes a file this work cuts.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2154 | `CONTRIBUTING.md`, in other sections; the citation check reads what it adds | #2154 | It is in review, and its change is in the workflow. This work re-points two citations of that file |
| #2157 | `skills/implement/SKILL.md` and `skills/code-review/SKILL.md`, the body, where this work writes the openings; `agents/inspector.md`, in other sentences; the check of the bound reads `skills/verify/agentic-mutate.md` | #2157 | It is in review. The check of the bound reads the whole tree, so it merges after the items that change what it reads |
| #2159 | `skills/settle/SKILL.md`, `docs/running/the-run.md` and `docs/releasing/release-checklist.md`, in other sentences | #2159 | It is in review, and this work changes one citation in each |
| #2156 | `dispatch-and-opening.md`, `the-rounds.md`, `preflight.md` and step 2 of `skills/implement/orchestration.md` | this work | The issue orders it so: it changes the text this work moves |
| #2158 | The checks of the bound and of the citations read the files it adds. `skills/verify/SKILL.md` has 424 bytes under the bound once #2157 has merged | this work | Its files then meet the check from their first commit |

The orchestrator merges the base into this branch once the three have landed, before the first round. The comparison keeps its old commit, `17474b956`, after that merge, since none of the three changes a file it reads.

## Operational impact

- No migration, no new environment variable, no new dependency and no new configuration key.
- `skills/code-review/gate-to-pull-request.md` leaves the plugin. A repository whose own text cites it cites a path the plugin no longer holds.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: the new case blocks more. It fails a pull request to this repository whose supporting file is past 30,000 bytes. A wrong failure costs a cut at a step, and a wrong pass leaves a rule that a run does not see.
  - Prompt budget: no question is put to a person.
  - Platforms: the bound was measured on macOS alone. The check reads sizes of files as git stores them, so it gives one answer on every platform.
  - What it removes: `frame/design.md` `## Removes` names it.
  - What it reads: the size of a file, and in a `SKILL.md` past the bound the table H5 gives. Its failure names the file and the part. Whether a step names the right piece is the proofer's to read.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. A1 to A3 hold the issue's first *Done when* item, A4 and A5 the second, A6 the third and A8 the fourth. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `fix:`. | Runs missed rules at the end of a file they opened, since the shell shows 30,000 bytes of it, and the cut makes each file readable whole. No command, key or option is added. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What the frame takes from round 1? H1 gains the review-only session and `skills/verify/orchestration.md`; H5 opens *3. The SDD file set* before the work item's directory is created; R2, R4 and R5 re-point four citations; the rule on size covers supporting files. | Findings 1 to 5 of round 1 each trace to a row of the frame, and each was read against the tree and holds. | The issue's *Done when*, and `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
