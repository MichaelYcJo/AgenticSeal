# Grounding: an unattended session waits for its agents without repaying its context each minute (#2148)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-run.md` *The handoff* | The home of both rules, and the 30-minute reading that a foreground call takes from the orchestrator (`frame/design.md` `## Rule changes`) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | No new hook while no run has shown that the text at the spawn fails |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | The bound of 540 seconds and the form of the wait: one foreground call below the 600,000 ms one call may run |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The failure direction, the platforms and what the hook reads, in `frame/plan.md` *Operational impact* |

## Facts

The six runs are the plugin's side of #1922 on Owlery, one transcript folder each, read on 2026-12-25. Weights are in input-token units: cache read 0.1, cache write 1.25 for five minutes and 2 for an hour, output 5. A run's weight is its orchestrator plus its agents, each model call counted once.

**F1. What produces the cost: the orchestrator's own model calls while an agent runs in the background.** `executed`, a script over the six transcripts that takes each spawn or resume up to its hand-back and counts the model calls in between that only sleep, look, or try to end the turn:

| Run | Agent | How it ran | Seconds | Polling turns | Share of the run's weight |
|---|---|---|---|---|---|
| 1767 | framer | foreground | 350 | 0 | 0 % |
| 1767 | proofer | background | 266 | 1 | 0.5 % |
| 1767 | inspector | background | 703 | 13 | 5.1 % |
| 1767 | proofer, resumed | background | 95 | 4 | 1.7 % |
| 1767 | inspector, resumed | background | 651 | 14 | 6.2 % |
| 1807 | framer | background | 422 | 11 | 5.5 % |
| 1807 | proofer | background | 887 | 15 | 6.7 % |
| 1807 | inspector | background | 911 | 10 | 5.0 % |
| 1829 | proofer | foreground | 144 | 0 | 0 % |
| 1829 | inspector | background | 745 | 8 | 12.8 % |
| 1831 | framer, proofer, inspector | foreground | 328, 296, 663 | 0 | 0 % |
| 1840 | framer, proofer | foreground | 152, 166 | 0 | 0 % |
| 1840 | inspector | background | 1648 | 17 | 19.6 % |
| 1843 | inspector, then a second one | foreground | 634, 90 | 0 | 0 % |

**F2. The issue's body holds F1's figures.** The body was corrected with them on 2026-12-25. Its first text gave other figures for some of the runs, from a review nobody had computed again.

**F3. Every polled agent ran in the background, and every inspector spawned in the background had left `run_in_background` out.** `executed`, the same script. The four agents of the plugin are therefore one case: 1807 polled its framer and its proofer too.

**F4. A foreground call held for as long as the agent ran and ended at its hand-back.** `executed`: the longest in the six runs is 663 seconds, and the hand-back stands in the call's own result.

**F5. A resumed agent runs in the background.** Claude Code's documentation of subagents says a message to a finished subagent resumes it in the background. `executed`: `SendMessage` returned at once in both resumes of 1767.

**F6. A call that is already running does not end when an agent hands back.** `executed`: in 1767 the inspector handed back at 13:01:47 and the orchestrator read it at 13:02:07, when its `sleep` ended.

**F7. An agent's transcript shows its hand-back at once.** `executed`: over the 18 hand-backs of the 16 agent transcripts, the line `Report delivered to your caller` carries a time within 0.011 seconds of the hand-back's arrival in the session's queue. A resumed agent goes on in the same file, which then holds one such line for each hand-back. The files stand at `<session>/subagents/agent-<id>.jsonl` beside `<session>.jsonl`, and `<id>` is the id the hook's refusal named.

**F15. What follows a hand-back line tells an agent that ended from one that was resumed.** `executed`, a script over the 16 transcripts. After the last hand-back line of each stand three `attachment` records and no `user` record. In both resumes of 1767 a `user` record follows the earlier hand-back line, and it carries a time 12 to 14 ms before the `SendMessage` call returned, so it stands before the orchestrator can try to end its turn. No kept run shows a refused stop inside that window itself.

**F8. The command of H3 works in bash and zsh.** `executed`, a script on a file whose path holds a space and which already held one hand-back line: it ended 10 seconds in, at the first look after a second line was added at 7 seconds. On a missing file it went on to its bound.

**F9. Why the refusal says "a minute at most".** `hooks/wait-for-spawned-agents.py` has one commit, `7937740c6` (#1927). That work item's records at `v0.56.0` say that a first refusal set no length, and that session `10ccf04b` then spent 540 seconds in one wait on an agent that had handed back after 155. The minute bounded how late a hand-back is read, since a wait then had no way to see the agent's end. Its question Q2 left to the owner whether a longer wait trades better. F1 gives the cost of the minute, and F7 gives the wait an end, so the reason for the minute is gone where the transcript can be read.

**F10. The orchestrator can tell that nobody attends.** `executed`, one `claude -p` call on Claude Code 2.1.357 that spawned no agent and printed the variable from its shell: `0`. The shell of this framer's attended session reads `1`.

**F11. Claude Code ends a subagent that stalls.** Its documentation of environment variables gives `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS` as the "Stall timeout in milliseconds for subagents", 600000 by default. Whether it covers a foreground call is `unverified`: `frame/questions.md` Q1.

**F12. A failed gate costs less than the polling.** `executed`, F1's script: the polling of one background inspector weighed 292,000 to 485,000 units, against 316,000 to 588,000 for one whole run of the same inspector, 1767's two runs of 1,062,000 halved. So stopping an inspector early would pay only if more than half the gates failed, even where the stop saved the whole inspection. No gate of the runs failed, by the issue's reading. A failed gate is learnt later by at most the rest of the inspection.

**F13. The structure the plan stands on.** The `Stop` payload holds `transcript_path` and, for each running agent, its `id` (#1927's records at `v0.56.0`, `frame/design.md` G4). `agents/inspector.md` step 5 waits for the gate's process to end, and writes nothing where the gate recorded no run.

**F14. `docs/running/what-a-script-gates.md` already stands past the `Document token ceiling` by half its bytes, 25275 against 25000.** `executed`, `wc -c`. `agentic fold` names such a document and refuses nothing.

**F16. Every hand-back line holds `:\"Report delivered to your caller`, and not every one holds `:"Report delivered to your caller`.** `executed` on 2026-12-25, a script over the agent transcripts of the six kept runs, of this release's run and of its headless sessions, on Claude Code 2.1.356 and 2.1.357. It took a line as a hand-back where it holds the result of a `SubagentHandback` call. All 39 hold the first form, in the call's result, a JSON string inside a JSON string. 13 hold the second too, in a field that a headless session does not write. A pattern with the second form would let every other wait run to its bound. 12 of 52 other lines hold the first form: they are of agents that built or probed this hook with lines of their own.

**F17. A model that copies the command can drop a backslash from it.** `executed`, a `claude -p` session on Sonnet at `ccd8e9319`, 2026-12-25. The hook gave `grep -cF ':\"Report delivered to your caller'` and the session ran it without the backslash. The agent handed back after 169 seconds and the wait went on, since no line held the copied text. The same wait ran past 180 seconds in the foreground, so Claude Code did not move it to the background there, as it did with two calls of an attended session's agent. The expression `:[^ ][^ ]Report delivered to your caller` counted the same lines as the escaped form in each of the 605 agent transcripts of the seven days before that hold a hand-back, 1,284 lines.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The foreground spawn alone | Each later round, fix pass and inspection resumes its agent, and a resume runs in the background (F5): 1767 polled its two resumed agents 18 times | Half of that run's polling would stay |
| The long wait alone | An agent of an hour costs a wait and a refused stop for each 540 seconds, and each spawn at least one of each | A foreground call costs none and needs no text of the harness to be matched |
| A longer wait with no signal, only the minute raised | A hand-back is read up to nine minutes late, as in session `10ccf04b` (F9) | It trades time for cost, and F7 needs no trade |
| A wait on the file an agent writes, such as `inspection.md` | The file differs for each agent, and a framer or a crafter has no last file. In 1829 `inspection.md` stood 9 seconds before the hand-back, so one more wait followed | The transcript is one signal for every agent, and it is the hand-back itself |
| The hook counts every hand-back line as an earlier one | A hand-back that lands after Claude Code built the payload and before the hook reads the file is counted, and the command waits its 540 seconds for an agent that has ended | It is the late reading #1927's minute bounded (F9), and F15 tells the two states apart |
| The refusal tells the orchestrator to wait only where no hand-back of a named agent reached it with the refusal | The orchestrator has to compare each name before each wait, and one slip costs the 540 seconds | F15 settles it in the hook, exactly, and the refusal gains no condition |
| A `SubagentStop` hook of the plugin that writes a file the wait looks for | It starts a process at every subagent's end in every repository and leaves files to clean up | Claude Code already writes the signal (F7) |
| The `Stop` hook itself waits for the hand-back, for up to its timeout | No turn at all is spent, but nobody has measured whether Claude Code delivers a hand-back past a hook that runs for minutes, and a run cut in that state shows nothing to the orchestrator | Two measured ways reach nearly the same cost |
| A `PreToolUse` hook on `Agent` that refuses or rewrites a background spawn where nobody attends | It holds what the text only asks, and it stops the background spawn a run needs beside another step, which a script cannot tell apart | No text has asked for the foreground yet, so no run shows that asking fails. S10's reading shows it, and this is the next step if it does |
| `background` in the agents' definitions | The field can only force the background | It cannot express the rule |
| The orchestrator waits for the gate first, then spawns the inspector | The gate and the inspection run one after the other, about ten minutes more in 1767 | It costs time on every run to save an inspection on a rare one |
| The wait for a resumed inspector also ends at `gate.exit` | One more turn at every such inspection, to stop an inspector that ends by itself after the gate | F12, and one rule for both kinds of wait |
| Keeping #1927's reason against the foreground, that an agent that hangs holds the run | A stalled agent holds the session until Claude Code's own timeout | F11 names a timeout #1927 did not know of, and F1 the cost of the alternative; Q1 holds what is left |
| The phrase with a plain quotation mark before it, `:"Report delivered to your caller`, which round 1 proposed | 26 of 39 hand-back lines do not hold it, so those waits run 540 seconds | F16 |
| The phrase with a colon and an escaped quotation mark before it, matched as a fixed string | The session's model dropped the backslash when it copied the command, so the wait went on past the hand-back | F17 |
