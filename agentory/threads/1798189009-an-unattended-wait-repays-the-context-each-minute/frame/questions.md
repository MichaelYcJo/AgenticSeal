# Questions for the planner: an unattended session waits for its agents without repaying its context each minute (#2148)

The judgments the issue left open that the tree and the probes answered:

- Which of the two ways, and for which agents: `frame/plan.md` *Alternatives considered*, its first two rows.
- Whether an agent's end can end a wait at once: `frame/grounding.md` F4, F6 and F7.
- What a failing gate does beside the inspector: `frame/grounding.md` F12.
- Why the refusal says a minute, and #1927's open question on a longer wait: `frame/grounding.md` F9.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | whether Claude Code's stall timeout ends a foreground agent | Does the stall timeout of `frame/grounding.md` F11 end an agent that stalls inside a foreground call? The documentation says "for subagents" and names no kind. A probe would need an agent whose model stream stalls, which no command here can cause. The transcript of the first foreground agent that stalls in an unattended run answers it | a measurement | **it does**: a stalled agent costs at most that timeout, and nothing changes. **it does not**: such an agent holds the run until its process is stopped from outside, and a later work item weighs the background with H3's wait for the agents that run longest | it does, so the spawns are foreground calls | open |
