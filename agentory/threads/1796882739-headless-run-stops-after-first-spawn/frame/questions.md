# Questions for the planner: an orchestrator under `claude -p` does not end its turn while a spawned agent runs (#1927)

The judgments the issue left open that the tree and the probes answered, each standing where its grounds are:

- What ends the headless run after its first spawn: `frame/design.md` *Grounding* G1 and G2.
- Whether the orchestrator waits for the hand-back or the run's driver resumes it, and whether a text rule, a `Stop` hook or the driving command holds it (Asked 2): `frame/plan.md` *Alternatives considered*, its rows from the chosen `Stop` hook to the foreground spawn.
- How the hook tells a session nobody attends from one a person attends: `frame/design.md` *Grounding* G5.
- Whether a refusal loops, and what bounds a hung agent: `frame/plan.md` *Alternatives considered*, the row on `stop_hook_active`, and `frame/design.md` *User scenarios & acceptance* S5 and S6.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | which hosts report an attended session as unattended | Does any host that runs Claude Code with a person present, such as an IDE extension or a desktop app driving the SDK, set `CLAUDE_CODE_SESSION_ATTENDED` to `0` in its hooks' environment? Probes D and G showed `0` under `claude -p` and this framer's own shell showed `1` under an attended desktop session, but no other host can be started from a subagent, and a plain terminal session needs a terminal no probe here has | a measurement | **reads 0 only unattended**: the hook as framed holds only headless sessions, and nothing changes. **some attended host reads 0**: that host's orchestrator waits inside its turn for its agent's hand-back, and the person interrupts it to talk; the hook would then also need a second fact that tells that host apart, chosen by a fold | The hook reads `0` as unattended, as `frame/design.md` H2 states | open |
