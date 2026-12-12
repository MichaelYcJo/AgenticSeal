# Implementation Plan: an inspection re-run reads a round-read repair as unread (#1954)

## Technical context

The tree as read at `5f6a980a7`.

The work builds on `agents/inspector.md` *Rules*, the rule *The inspection covers HEAD, and a re-run audits what came after* (`frame/design.md` G1), and on its steps 2 and 4, which a first run follows (G3). Its case stands in `tests/behaviour/test_the_inspector_inspects.py` *TestDefinition*, beside the cases that pin the rule today (G7). The structural assumptions are G3, that a first run already reads a round written after an earlier verdict, and G4, that the rule's own listing prints each round record a commit since the block wrote or changed.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Where a commit the rule's first command lists touches a path under `trail/rounds/`, or that command exits non-zero, the run audits as a first run does (H1) | A run after such a block pays a whole audit where the reasons and the commits since might have sufficed. A round record was added or changed after a verdict block in 9 of the 67 pairs of blocks G5 read | chosen: a first run already reads the round's record and its closes and judges no commit the round read (G3), so the rule gains a condition and no new reading. The condition reads the listing the rule already runs (G4), and the issue's first answer is this one |
| The run after the verdict reads that round's record and its closes, and judges only the commits after the round's `target:`, the issue's second answer | The rule restates, for a re-run, what step 4 and `chain_check.py --inspecting` already read: which commits the round read, which follow it, which closes are owed a confirmation, and which `confirms:` lines carry over. Each statement can drift from step 4's, and every re-run spawn pays to read the added text | rejected |
| Every run audits as a first run does, and the re-run reading is removed | The 56 of 67 pairs in G5 with no round record after the block each pay a whole audit: the diff, the sample re-run and every outgoing record, where the block's reasons and the commits since suffice. The premise that keeps the re-run reading is that with no round after the block, each commit outside the records since the block is a fix no round read, so reading it against the two judged clauses is right (G1, G3, and the core's row *No fix that no round reads*) | rejected |
| The condition reads each round record's `target:` and asks whether it descends from the block's `target:` | The run opens every round record and asks git once for each, which is the reading the re-run says it does not do. A round record changed after the block and not added, as in 1 of the 67 pairs of G5, passes unread | rejected |
| The condition reads only a round record added since the block, as `git diff --diff-filter=A` lists one | A round record the block's tree held and a later commit changed, such as a close block rewritten or a close turned `fixed`, passes into the re-run reading, which runs no chain check and so leaves a close owed its confirmation unread | rejected |
| `chain_check.py` refuses a re-run block that misses a confirmation, or names the round written after the block | The check already names the close owed and refuses a `confirms:` line of an earlier record (G4). What goes unread is the inspector's reading, and a second statement in the check would only repeat what it prints | rejected |
| An eval case under `evals/behaviour/inspector/` whose fixture holds a round after a verdict block | `evals/scripts/rule_cases.py` builds each case's fixture repository and graders, so the case is a mechanism of its own, kept under `skills/core/SKILL.md` *The rule a mechanism is kept against* by what it catches. The issue asks a case of the inspector's text, and the orchestrator's one spawn of *Phases* row 1 takes the run on the real path for this release | rejected |
| The change adds sentences to the rule and rewrites none that a case of the file pins (G7) | A sentence of the rule may read as less exact than a rewrite would make it. The sentence that opens the rule's list keeps "opens no other record" and names the closing paragraph's cases beside it, as the rule already does for a block that stands on no audit | chosen: no case is narrowed, so `## Removes` names nothing and the review reads no moved pin |
| The words of the sentences that state H1, and where in the rule's closing paragraph they stand | none: the inspector reads what the sentences mean, and the case of *Scope* item 2 pins the words the build writes. No other program matches them | left to the build: no other person, no other program and no later phase breaks on either way, since the build writes the words and their pin in one commit |
| Each further place that states or cites the rule outside the policy root, beyond those G6 names | The search of G6 is a sample (contract rule 12) | left to the build: the proofer of the round reads each further place the build found, in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | An inspector that runs again after a round read a repair audits the work as it did the first time, so it no longer judges that repair as unread and reads the round's closes. Design *Scope* items 1 to 3; H1. `changelog.md`. | `bin/test tests/behaviour/test_the_inspector_inspects.py -q`, and `bin/test tests/text tests/behaviour -q`, which holds the line wrap and the census of `frame/design.md` G8. The new case shown red with `agentic red` against `agents/inspector.md` at `5f6a980a7`. #1954's *Done when*, design rows A1, A2 and A4: the case of *Scope* item 2, reading `agents/inspector.md` in the tree, holds what the file states. The run on the real path spawns an agent, so the orchestrator takes it: an inspector carrying the branch's `agents/inspector.md`, and not the installed plugin's, spawned at the HEAD of a repository built as G4's probe built one, read for whether its run ran `chain_check.py --inspecting`, opened `trail/rounds/round-2.md`, judged neither judged clause on the repair, and wrote no `confirms: round-1#1` line | aa612de8a |

## Overlap with the release

Read 2026-12-13: the issues of #1960, #1869 and #1870. None of their frames is committed on its branch, each branch holding its routing commit alone.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1960, the inspector's `inspection.md` can carry a machine's absolute path | Its first option writes a rule into `agents/inspector.md` or `docs/forms/the-inspection.md`, and a case for it likely stands in `tests/behaviour/test_the_inspector_inspects.py`. This work changes `agents/inspector.md` *Rules*, the rule *The inspection covers HEAD, and a re-run audits what came after*, and adds a case to the same test file's *TestDefinition*. Its second option adds a check that reads the closing records' text, which reads no file this work changes | #1954 | This work's diff is one rule's sentences and one case, so it is likelier to be cleared first. #1960's integration then falls inside the rounds it spends anyway, where a conflict in the two shared files is a text merge. A check #1960 adds reads the closing records of the pull request's own work item, so neither order changes what it reads here |

#1869 changes what the orchestrator tells the person, and #1870 where an owner's correction is written. Neither changes `agents/inspector.md`, its test file or what the inspector reads after a verdict, as far as their issues say, so neither meets this work.

## Operational impact

1. An inspector that finds a verdict block in `inspection.md`, where a commit since that block wrote or changed a round record, now audits the whole work as a first run does. Such a run costs more than the re-run reading it replaces, and it no longer withholds on a repair a verifying round read and passed.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-13 | What did the reading of the frame against #1954 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `a094c0532` against #1954's body and *Done when*: the chosen first answer, a run that audits as a first run does, meets the *Done when*'s first answer, and *Scope* item 2 is the case of the inspector's text it asks. No *Done when* item names an instance, a figure or a form the frame does not hold. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
