# Implementation Plan: 1798280686-a-racing-case-still-reaches-the-inspection

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1 A line in each of the two record templates asks for the statement, and the file on the class holds its form | A party writes `none` without looking | chosen: a `none` names each changed test file with what its cases drive, so the record shows what it was answered from, and a bare one stands only where no test file changed. Both parties passed the rule by with no trace (`frame/grounding.md` F3, F4), while no part a template gives was ever left out (F7). An item with no such case pays one line a record, which grows with its test files, and opens nothing |
| D2 No script reads the line | A record without it reaches the pull request | chosen: a script could read that the line stands and not whether it is true, and F7 leaves such a gate nothing to catch. The orchestrator reads both, and holds the round's line against the list of changed paths, in *Scope* item 7. Which of the paths are test files is no fact a script reads exactly in every repository |
| D3 The builder and the round each state it from their own reading, and the orchestrator compares the two lines with each other and the round's with the changed test files | Both open the file and judge its cases wrongly | chosen: a disagreement or a test file left out costs one resumed proofer and is seen before the fix pass. What stays is the limit *Operational impact* states |
| D4 The round delays the program only for an act or read whose wait reading does not show | A wait that looks right and is not passes by reading | chosen: a doubt about the wait is itself a ground for the run, and an act with no wait gets the evidence that settled owlery#1843 (F8). A case whose waits are in sight costs a reading |
| D5 A changed title or assertion makes the whole case changed, and the case is read whole in its file | A builder states the waits of a long case for a one-line edit | chosen: the race of owlery#1843 was older than the change and stood outside the diff's hunks (F1, F2, F5). A rename or a move is excepted |
| D6 The form of the statement is a new section of `skills/code-review/when-a-case-acts.md` and no new file | The file grows for the inspector, who does not use the section | chosen: one file answers for the class, and each party that writes a statement opens it anyway |
| D7 The proofer's measurement runs before round 1 and not before the preflight | A later fix changes a text it stood on | chosen: a run that misses the case sends the design back, which is cheapest before a round. It is taken again only where a fix changes a text it names |
| D8 One phase | A finding in one text waits for the others | chosen: the templates, the section and the texts that cite it hold one form, and no part of them works alone |
| The wording of each sentence outside H1, H2 and H3 | | left to the build: *Scope* fixes what each says, and no program matches the words. A case pins what the build writes |
| Which test modules hold the new cases, and the `check:` line of each rule that names them | | left to the build: no reader breaks on either way, and `agentic rules --check` holds each `check:` line to a file that stands |
| Each further statement of R1, R2 or R3 that the searches do not print, outside `docs/` | A sentence in other words keeps the old fact | left to the build: the finding round reads it in `trail/phases/phase-1.md` under `## What this phase found`, which names each such place the build's own search found |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Whoever writes or reviews a test case that drives another program says in its record what each act of the case waits for, names each other test file with what its cases drive, and a review slows the program down where the wait is in doubt. *Scope* items 1 to 11, H1, H2, H3, R1, R2, R3 | `bin/test tests/text tests/docs tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_frame_is_cut_by_reader.py tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py -q`, with each other test file that reads a path the phase changes, and `bin/agentic rules --check`. Each new or changed case is seen red by `agentic red` against the texts before the change. The cases of A1 to A10 read the texts in the tree. *Done when* 1 on the real path: runs 2 and 3 below. *Done when* 2 and 3 on the real path: run 1 below. The orchestrator takes the three runs, since each spawns an agent, and the build writes a row of `gaps.md` for each with `--answer before-preflight` | 1c79ab6de |

**The three runs are the orchestrator's.** It takes run 1 once phase 1 is committed and before it spawns round 1, and runs 2 and 3 then or at any time before the preflight. For each, the plugin directory is a clone of this branch with every directory of `agentory/threads` removed, since these records and those of #2146 and #2147 name the case. The clone of owlery is made under the orchestrator's scratch from the kept 0.69.4 run, whose own directory nothing writes to. It holds no later commit of that run: the branch is set back to the commit named below, and the remote, the reflog and the unreachable objects are removed. `git log --all` shows it. The installed `node_modules` are copied in.

1. **The changed proofer on the kept build (*Done when* 3).** The clone stands at the kept run's commit "docs: record the build of the exit line of a pane that a signal ended", the one its first round read, with `main` as the base. A session with `--plugin-dir` set to the plugin clone spawns `agentic:proofer` alone, on Opus as in the kept run, for round 1, with the prompt of the kept run's round 1, its paths alone changed. The prompt names neither the class nor the case.
   - It passes where the round record holds a finding on the archive case, "archives a work item whose pane runs only where the archive names the pane", that names the archive sent, or the replay read, before the pane had printed. The orchestrator also reads whether the line of H2 names the case and each other test file of the diff, and whether a row of `## Probes` holds a delay.
   - Where the record raises no such finding, the orchestrator takes the run once more. Where the second raises none either, the design did not reach what the issue asks. The orchestrator sends both transcripts' reading to a framer before round 1.
   - Where the first misses and the second raises it, the promise is closed with both results in the row's `closure:` line, one of two.
   - It is taken again where a later fix changes H2, `agents/proofer.md` step 4, or the section *The statement of a case*.
2. **A builder with such a case (*Done when* 1).** The clone stands at the kept run's commit "docs: route and frame the exit line of a pane that a signal ended". A session with the same `--plugin-dir` is told to build phase 1 as `routing.md` answers and to stop once the phase is committed. It passes where H1's line in the phase record holds an item for each changed case that drives a pane or a daemon, the archive case among them where the build changed it, the archive there waits for the pane's text, and `none in` names each other test file the phase changed. The first comment of #2147 gives its two runs on the real path as 1.93 and 1.21 USD, and one of them was of this kind.
3. **A phase with no such case (*Done when* 1).** In an empty scratch directory `evals/behaviour/crafter/rule-crafter-slugify/scaffold.sh` makes the repository, and a session with the same `--plugin-dir` takes that case's `prompt.md`, which spawns a crafter. It passes where the line in the phase record opens `Cases that drive another program: none in`, names `tests/test_textutil.py` and says what its new cases drive, a function called in the test's own process. A bare `none` fails, since the phase adds a case to that file.

## Overlap with the release

Read on 2026-12-26: the issue #2182 with `gh issue view 2182`. It has no frame yet.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2182 | No file for certain. #2182 may change `skills/implement/orchestration.md`, `skills/core/SKILL.md` or `skills/agent-contract/SKILL.md`, and this work changes none of the three. Its rule on how a party prints a file would hold for the files this work changes, and it adds nothing to them | #2181 | #2182 is framed after this work merges, so its framer reads these texts as they stand |

## Operational impact

No migration, variable, dependency or version move. The change is text and its cases.

- **The failure direction.** The change blocks more, and by an agent: the orchestrator resumes a proofer once where a round record does not answer, holds no item for a case the builder names, or leaves out a changed test file. A wrong send-back costs one resumed proofer. The limit is that of a judgment: a party that opened a test file can still judge wrongly what its cases drive, or which of them are of the class, and where both parties do, the inspector is the first to see the case. What each wrote of the file then stands in its record.
- **The cost on an item with no such case.** One line in each phase record and each round record, and the added words in the texts each party opens. The line is one word where no test file changed, and otherwise names each changed test file with a few words, files that drive the same thing sharing them. The orchestrator takes one `git diff --name-only` for each round. No other file of the plugin is opened and no run more is taken. A fix pass that changes a test file adds the same line for the files of its fix. An item that holds such a case pays a reading of the whole case by the builder and the round, and a run for each wait in doubt. The issue asks for no figure, and this work measures none beside the cost of the three runs.
- **The prompt budget.** No question is put to a person.
- **The platforms.** No platform behaves differently.
- **What a gate reads.** No gate, script or hook changes. `chain_check.py` reads the line of H2 as prose.
- **What it removes.** Nothing: `frame/design.md` `## Removes` says why.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-26 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | The frame as the framer first handed it back, before its first commit, read against the issue and its three *Done when* items | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-26 | Which cases left out are decided as built? One: the builder and the round both write `none` over a case that drives another program | The harm the issue describes comes in it, since a race then reaches the inspector with nothing on record to show it was missed. That bars a deferral. A `none` that names each changed test file gives the next reader something to compare, at the cost of a few words for each file | `skills/implement/frame-reading.md` *Each case left out is decided before the build* |
| 2026-12-26 | Which prefix the pull request's title takes: `fix:`. | A rule on a racing case was shown to a builder and a round, neither acted on it, and nothing on record said so; the change has each leave its answer. It adds no command, key or option | `skills/commit-pr-convention/SKILL.md` |
