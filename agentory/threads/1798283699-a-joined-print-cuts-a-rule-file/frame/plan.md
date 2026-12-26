# Implementation Plan: 1798283699-a-joined-print-cuts-a-rule-file

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The rule stands in `skills/core/SKILL.md`, over the contract and over the line the hook prints | Every party carries about 510 more characters on each call, and about 300 characters of room stay under the hook's cap for a clone's core, whose output is the longer | chosen: the core is the one text that both a session and an agent hold before their first command, and both meet the defect (`frame/grounding.md` F1, F5 to F7) |
| A2. A sentence, and no hook, command or setting beside it | A party joins two files all the same, as a sentence at one step did not stop it before | chosen: a hook before the command would guess from shell text, one after it would tell the model what the result already says, a command meets the same limit, and the plugin cannot set the limit (`frame/grounding.md` F4, F10, F11) |
| A3. H1 covers each file whose rules the party follows, and not the plugin's files alone | A party takes a code file for a rule file and spends one command more | chosen: one of the cut commands the issue counts held the user's commit convention |
| A4. A session whose context does not hold the core is told to print it before any supporting file, by an order in the openings of `implement`, `code-review` and `settle` and in `skills/implement/orchestration.md` | The order stands in four files, and one that is edited alone can drift from the others | chosen: the Skill tool puts a `SKILL.md` whole into the context before any supporting file (`frame/grounding.md` F13), so the order reaches the session in time with no output of the hook and no second statement of H1. `skills/implement/orchestration.md` keeps it for a session that opens that file by its path, which the two copies served (F8) |
| A6. The order stands in no other skill | A session outside the process comes in by one of them and joins its supporting file with another | chosen: `frame/grounding.md` F14 gives the ground for each skill, and the case is the second row of `frame/design.md` *Cases left out* |
| A5. Contract rule 10 and `skills/implement/framing.md` say *message* where they mean several calls together | A reader who knew the old lead looks for "Bound each call" | chosen: "in one call" can be read as one command that joins the files, against H1, in a text each agent preloads (`frame/grounding.md` F3) |
| The wording of H1 in the core | The words differ from the draft the framer measured | left to the build: H1 fixes each part, and the cap's case holds the length |
| The wording of H2 and H3 in their places | The words differ | left to the build: each handover fixes what is said and in which order |
| Which test file holds the cases of S1, S6 and S8 | A reader looks in another file | left to the build: no person, program or later phase reads a case by its file |
| A further statement of R1, R2 or R3 that the searches did not print | A copy outside the searches keeps the old fact | left to the build: the proofer stands on it, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The rule that each rule file is printed in a command of its own stands once, in the core that every session and agent holds from its start; the two copies are gone, a session that does not hold the core is told to print it by itself before any supporting file, and the batching rule no longer reads as an order to join files. *Scope* items 1 to 4; H1, H2, H3; R1, R2, R3; and the `### Process changes` rows of `changelog.md` | `bin/test tests/lib/test_core.py tests/hooks/test_core_start.py tests/skills/test_payload_meter.py -q`; `bin/test tests/text tests/behaviour -q`; the command of the `Fast checks` key. *Done when* 1: the new case reads the core in the tree for each part of H1, and the builder runs the tree's `hooks/core-start.py` with `CLAUDE_PLUGIN_ROOT` set to the tree and a payload whose `cwd` is the tree, whose output opens `AICD core from` and holds the rule. Its run on the real path is the orchestrator's, because it spawns an agent: a session whose plugin directory is a clone of the branch is asked for work that opens two rule files, and spawns one agent whose step opens two; the transcripts show, for each, the rule in the context before the first command and whether each file went out in a command of its own. A second run is the orchestrator's too, because a session started on the branch's tree takes it: a session with the same plugin directory, in a repository with no `agentory/` root, is asked to work an issue; its transcript holds no output opening `AICD core from`, and shows by which skill it came in and that `skills/core/SKILL.md` went out in a command that opens nothing else, before the first supporting file. *Done when* 2: `git grep -nE 'in a call of\|shell shows 30,000' -- agents skills docs templates hooks lib bin ':!skills/core/SKILL.md'` prints nothing (the `\|` is the table's escape for the bar), and `git grep -nE 'coordinate names in one call\|Where one call can open\|in one call whatever\|Bound each call' -- agents skills docs templates tests` prints nothing. *Done when* 3: the cap's case in `tests/lib/test_core.py`, and the builder's measure of S3 for a clone's core | f79422a09 |

## Overlap with the release

The spawn names no other open work item of the release. The settle's pull request #2183, open on 2026-12-26 into the same base, changes `docs/releasing/release-checklist.md`, `skills/implement/decisions-after-the-frame.md` and released directories under `agentory/threads/`. This work changes none of these, so it does not meet it and either may merge first.

## Operational impact

No migration, environment variable or dependency. Every session in a repository with an `agentory/` root and every spawned agent holds a few hundred characters more of the core.

- **Failure direction.** No gate changes. The rule is a sentence that nothing enforces: where a party does not follow it, the output is cut as before and the party is told so by the harness.
- **Prompt budget.** None: no question is added.
- **Platforms not tested.** The limit of 30,000 bytes was measured on macOS under Claude Code alone. The work changes text and cases that read it, and no code that depends on a platform.
- **What it removes.** `frame/design.md` `## Removes`: the two copies of the rule, which reached one party at one step.
- **What a session without the core pays.** One that takes up an issue, a review or a settle opens the core once, before the other files. In an issue it opened the core before this work too, one step later.

This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-26 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | The frame as the framer first handed it back, before its first commit, read against the issue and its three *Done when* items | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-26 | Which cases left out are decided as built? One: a session into which the hook printed no core, in the first command by which it opens a supporting file | The harm the issue describes comes in it, which bars a deferral. The Skill tool puts a `SKILL.md` whole into the context before any supporting file, so an order there reaches the session with no output of the hook and no second statement of the rule | `skills/implement/frame-reading.md` *Each case left out is decided before the build* |
| 2026-12-26 | Which prefix the pull request's title takes: `fix:`. | A rule meant to stop a joined print stood at one step of files a party opens too late, so sessions and agents went on cutting the rule files they had to follow; the change puts it where each holds it from the start. It adds no command, key or option | `skills/commit-pr-convention/SKILL.md` |
