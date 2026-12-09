# Questions for the planner: 1796827005-agents-inherit-no-mcp-tools

The issue and the owner's remark of 2026-12-09 left these open, and the tree or a probe answered each, so none is a row:

- Which tools each agent's list names: one list for all five agents (`frame/plan.md` *Alternatives considered*, the rows on one list, `Agent`, `Skill`, `SendMessage`, `ToolSearch`, `Grep`, `Glob` and `PowerShell`, `SubagentHandback`, and `NotebookEdit`), from what the roles called (`frame/design.md` *Grounding* G10).
- Whether `SubagentHandback` still reaches an agent under a list, and whether a backgrounded run still notifies its session: both hold (`frame/design.md` *Grounding* G4).
- Whether the list removes the MCP servers' whole share: it removes their tool names, and their instructions still arrive from an agent's second call (`frame/design.md` *Grounding* G2 and G3, *Scope* item 5).
- Whether an outside ticket, such as one a Jira connector reads, makes the connector the orchestrator's alone: by default yes, and the way out opens one named server to one named agent (`frame/plan.md` *Alternatives considered*, the rows on the orchestrator's default, on the home of H3's file and on the reserved server name; `frame/design.md` *Data & interfaces* H2 and H3).
- Whether a repository's own copy of a definition could carry the server instead: it does not take the plugin's spawn (`frame/design.md` *Grounding* G9).
- Who takes the measurement rerun, the crafter's phase and fix pass, and the trial of the way out: the orchestrator, since each run spawns an agent (`frame/plan.md` *Phases*, phase 1).

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the list holds on Linux and Windows | On Linux and on Windows, do `Grep`, `Glob` and `PowerShell` of H1 resolve as `frame/design.md` G7 expects, and does an agent under the list launch, run its commands and hand back there? Every run of the frame and of the build was on one macOS machine, and no machine of the run is Linux or Windows, so no probe here can answer it | a person | **Keep the list**: the entries resolve to a platform's tools or to nothing, an agent works there, and nothing changes. **Drop an entry**: an entry makes an agent fail to launch, or hands it a tool it should not hold there, so a later change removes it from H1 and the shape case. **Add a tool**: an agent there lacks its shell or its search, so a later change adds the platform's tool name to H1 and the shape case | the list as H1 states it | open |
