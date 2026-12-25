# Implementation Plan: an unattended session waits for its agents without repaying its context each minute (#2148)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Both of the issue's ways, each where it works: a foreground call for a spawn, and for an agent in the background one long wait that ends at the hand-back | An orchestrator that leaves `run_in_background` out still gets a background agent, and pays one refused stop and one wait for each 540 seconds | chosen: the foreground call costs no turn, and a resumed agent has no foreground form (`frame/grounding.md` F1, F4, F5) |
| The foreground rule covers every agent of the plugin, not the inspector alone | A crafter of an hour cannot be watched meanwhile. Nobody is there to be told | chosen: run 1807 polled its framer and proofer as it did its inspector (`frame/grounding.md` F3) |
| The wait ends on the hand-back line in the agent's transcript, against the count of the hand-backs the agent has gone on after, which the hook takes at the refusal | A build of Claude Code that words the line otherwise lets the wait run to its bound, so a hand-back is read up to nine minutes late | chosen: the line arrives with the hand-back, and the count keeps an earlier hand-back of a resumed agent from ending the wait, and leaves one that lands before the hook reads the file to end it at once (`frame/grounding.md` F7, F8, F15) |
| Where nobody attends, a failed gate stops no inspector | The rest of the inspection is spent, and the failure is learnt when it ends | chosen: `frame/grounding.md` F12 |
| The command is built in `hooks/wait-for-spawned-agents.py`, with no module of its own | The file holds the reading of a transcript beside the reading of the payload | chosen: the hook's one subject is holding the turn and saying how to wait, and nothing else reads the count |
| The wait of a minute stays where a transcript cannot be read | That session polls as today | chosen: it is the behaviour without the signal, and a long blind wait is what #1927 left (`frame/grounding.md` F9) |
| The wording of the texts of *Scope* items 1, 3 and 4 beyond what H1, H2 and H4 state | none: the orchestrator reads the same act in either wording | left to the build: no reader breaks on either wording, since H1, H2 and H4 state what each text says |
| Which file each new case stands in, outside the hook's own case module, and how a case shortens the wait of S3 | none: each case holds its scenario wherever it stands | left to the build: no other person, program or phase reads the place |
| Each further statement of R1 to R4 outside the policy root that the searches of `frame/design.md` did not print | A text still says a minute, or that the hook reads the list alone | left to the build: the proofer reads what the build took in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A session nobody attends waits for the plugin's agents without polling: it spawns them in a call that returns at the hand-back, and waits for a resumed one with one command that ends there too. *Scope* items 1 to 5; H1, H2, H3, H4; R1, R2, R3, R4; the four rows of `## Rule changes` | The suites: `bin/test tests/hooks/test_wait_for_spawned_agents.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text -q`, and the command of the `Fast checks` key. Each new case is shown red first. *Done when* 1, "One of the two is chosen, with its reason, and the hook's text and `skills/code-review/gate-to-pull-request.md` agree on it": a case that reads both files in the tree, the first for `run_in_background` and the wait, the second for the foreground call and the hook's wait. S1 to S4 on the real path: the orchestrator's run, because it spawns agents. It starts one `claude -p` session on a cheap model, its `--plugin-dir` a clone of the branch, in a scratch repository with a marked `agentory/` root. The prompt has the session act as the orchestrator, open `docs/running/the-run.md` *The handoff*, spawn one agent of the plugin whose task is a wait of about three minutes, and then resume it with `SendMessage` for a second such wait. The session's transcript shows no model call between the spawn and the first hand-back. After the resume it shows one refused stop and one wait, which ends within 5 seconds of the second hand-back. *Done when* 2, "The next unattended run is read for its polling turns": a later act. The cases above hold the rule before the merge. The act is the next unattended run of a whole work item on a release that holds this work, such as the next plugin run of #1922's comparison, which the owner starts. The session that measures that run reads the orchestrator's transcript: for each spawn and each resume it counts S10's polling turns up to the hand-back, and adds up their share of the run's weight, as `frame/grounding.md` F1 does. It posts that table as a comment on #2148, beside F1's figures | a3ba348ad |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2147, its uncommitted frame read on 2026-12-25 | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: that work changes the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, and this one the two paragraphs H4 names | #2148 | The paragraphs differ, so either order merges with little work. This diff is the smaller and has one phase, so it is likelier to be cleared first, and #2147 takes the merge inside its own rounds |

#2146, its uncommitted frame read on the same day, meets this work in no file. This work puts no order between #2146 and #2147.

## Operational impact

- **Failure direction.** When the hook refuses, and whom, does not change. Where it cannot read an agent's transcript it asks for the wait of a minute, as before. Where Claude Code words the hand-back line otherwise, a hand-back is read at most 540 seconds late and nothing is lost. Where the foreground call is not made, the hook still holds the session.
- **A failed gate.** In a session nobody attends, a gate that fails beside the inspector is acted on once the inspector hands back, and that inspection is spent.
- **Prompt budget.** None: no question goes to a person.
- **Platforms not tested.** The runs and the probes were on macOS with Claude Code. The wait in Git Bash on Windows, with a transcript path that holds backslashes, was not run.
- **What it reads.** `frame/design.md` H2. The hook now opens the transcripts of the session's own running agents, on the user's machine, counts one phrase and the records after it, and sends and writes nothing.
- No migration, no new environment variable to set and no new dependency. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame against the issue propose? 1 proposal: 1 agree, 0 agree with a change, 0 reject | A hand-back that lands before the hook counts was counted as an earlier one, so the wait ran its whole 540 seconds for an agent that had ended. The framer took the second way proposed, on `frame/grounding.md` F15, and folded it into H2 and S11 before the frame's commit. The orchestrator corrected the figures in the issue's body from F1 | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which pattern the hook matches, where round 1's paste-ready fix and the kept transcripts differ: `:\"Report delivered to your caller`, with the escaped quotation mark. | The snippet's own precondition was unverified, and 26 of 39 kept hand-back lines do not hold its form, so those waits would run 540 seconds. | `frame/grounding.md` F16 |
| 2026-12-25 | Whether #2148 still merges before #2147: no, #2147 merged first, as #2149. | The overlap table put this work first because it was likelier to be cleared first, and its round 1 and a failing check then owed a fix pass. The base is merged into this branch before round 2, so the round reads the merged tree. | `skills/implement/merge-order.md` |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | An unattended session did the same work and paid for its context again at each poll; the change lowers that cost and adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What the hook matches after the second run on the real path: `:[^ ][^ ]Report delivered to your caller`, in place of the row above on the escaped quotation mark. | The session's model dropped the backslash from the command it copied, so the wait ran past the hand-back. A fix pass follows the clean round 2, and the run is taken again on it. | `frame/grounding.md` F17 |
| 2026-12-25 | What the merge of `release/next` at f3ee54b2c, which brought #2146, owes: a new dispatch of the repository's CI, no round and no broad run. | `git show --remerge-diff --name-only` on it printed no path, so git's own merge stands. | `skills/code-review/merge-of-the-base.md` |
| 2026-12-25 | Whether the second fix pass, taken after the clean round 2, owes a verifying round: no, the inspector reads it. | It changes one file outside the records and the tests, under 50 lines, so it is small by count and the chain check asks for no round. Its case S13 fails with the fix taken out. No finding stands behind it, so it leaves no close to confirm, and the orchestrator read its diff. | `skills/implement/orchestration.md` *A small change* |
