# Design: 1796827005-agents-inherit-no-mcp-tools

## Grounding

The tree as read at `1501dc5d6d2a73bca84c4b7db8a7fe260c8c15ac`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-agent-set.md` *What a spawn costs* | A spawn's payload is paid on every spawn and is measured. The rule that a definition names the tools its agent holds belongs in this section, as the operation of `## Rule changes` adds it |
| `skills/implement/SKILL.md` *Document layout* | This work's subject is the code, the agent definitions, so the policy text it changes is stated in `## Rule changes` for the settle and not edited in `docs/` directly |
| `skills/agent-contract/SKILL.md` *6 You return a report* | Rule 6 withholds spawning an agent from every agent, so no list holds `Agent` (*Alternatives considered* in `plan.md`) |
| `skills/agent-contract/SKILL.md` *21 Write each command so Claude Code's parser can read it* | Every agent runs its commands through a POSIX shell tool, so each list keeps the shell tools a platform gives |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The list allows an agent less than it held, so `plan.md` *Operational impact* states the failure direction, the prompt budget and the platforms not tested |

Every probe below was run on 2026-12-09 on this machine, with Claude Code
2.1.340 and the MCP servers and claude.ai connectors the machine holds,
by `claude -p "<prompt>" --plugin-dir <clone> --settings
'{"enabledPlugins":{"agentic@agenticseal":false}}' --model sonnet
--max-budget-usd 2 --output-format json`, from an empty git repository
under the framer's scratch directory. `<clone>` is a `git clone
--no-local` of this branch at the commit above, whose
`.claude-plugin/plugin.json` names the plugin `probe`, loaded as
`docs/experiments/2026-11-28-disable-model-invocation-blocks-preload.md`
*Method* loads a clone. Each agent's figures were read from its transcript
under `~/.claude/projects/<working directory>/<session_id>/subagents/`: the
tools are the names of the transcript's first `prompt_snapshot` attachment,
the deferred tools those of its `deferred_tools_delta` attachments, and the
context of a call is the sum of the three input counts of the call's
`usage`.

- **G1, the producer.** `agents/crafter.md`, `agents/proofer.md`,
  `agents/framer.md`, `agents/inspector.md` and `agents/tracer.md` carry no
  `tools:` line (read). The harness gives an agent whose definition names no
  list every tool of the session (executed, G2). The symptom the issue
  reports is produced in the repository, by these five frontmatters, and
  the work changes them.
- **G2, a plugin agent honours `tools:`, and the list drops the MCP
  tools.** The crafter's definition as read, renamed `crafter_bare`, held
  10 tools loaded and 158 deferred, 141 of them `mcp__` tools, and a
  `skill_listing` attachment of 24,564 bytes; its first call read 34,710
  tokens (session `0df3a9da`) and 34,723 (`6fe7df7e`). The same definition
  with `tools: [Bash, Read, Edit, Write, Grep, Glob, Monitor, TaskStop,
  ToolSearch, WebFetch, WebSearch]` held `Bash`, `Read`, `Edit`, `Write`,
  `ToolSearch` and `SubagentHandback` loaded and `Monitor`, `TaskStop`,
  `WebFetch` and `WebSearch` deferred, no `mcp__` tool and no skill listing;
  its first call read 19,671 (`825d14b0`), 19,682 (`13506712`) and 19,694
  (`71ad6e6b`) tokens (executed).
- **G3, the MCP servers' instructions still reach a listed agent from its
  second call.** A listed crafter that made two calls received, between
  them, one system message of 9,742 bytes naming the servers that require
  authentication and holding the servers' instructions (`13506712`); with
  `disallowedTools: [mcp__*]` beside the list it received the same message,
  9,732 bytes (`d780d38b`); the unlisted crafter received 16,009 bytes there
  (`6fe7df7e`) (executed). No frontmatter field the plugin sets removed it,
  so its producer is the harness, which stands outside the repository.
  After the message, the listed crafter's second call read 23,122 tokens
  against 19,682 at its first (`13506712`), and the unlisted crafter's
  40,288 against 34,723 (`6fe7df7e`) (executed). The difference per call
  is thus 15,041 at the first call and 17,166 at the second, from one run
  of each, each second call also holding one `Bash` result.
- **G4, what the harness hands an agent survives the list.**
  `SubagentHandback` stood in the tools of every listed agent, and each
  called it, in the foreground and in the background (`825d14b0`,
  `f2641f1b`, `a300f02f`, `b470355d`, `6f5d8658`, `71ad6e6b`, `13506712`,
  `d780d38b`). The background crafter's report reached the session as an
  agent message, then a `<task-notification>` with
  `<status>completed</status>` arrived (`f2641f1b`, the session transcript)
  (executed). The `skills:` preload arrived under a list that does not name
  `Skill`: the listed crafter's transcript holds the phrases `The rule a
  mechanism is kept against` (3 lines) and `Read exit codes directly, never
  through a pipe` (2 lines) (`825d14b0`, executed by `grep -c`).
- **G5, `ToolSearch` keeps the other tools deferred.** The framer's
  definition with the list above less `ToolSearch` held `Monitor`,
  `TaskStop`, `WebFetch` and `WebSearch` loaded in full and read 26,237
  tokens at its first call (`a300f02f`); with `ToolSearch` and one more
  entry it held them deferred and read 22,806 (`6f5d8658`) (executed).
- **G6, `Skill` brings the session's skill listing.** The inspector's
  definition with `Skill` in its list received a `skill_listing`
  attachment, and the listed crafter without `Skill` received none
  (`b470355d`, `825d14b0`, executed).
- **G7, an entry that resolves to nothing costs nothing.** `Grep` and `Glob`
  stood in the crafter's list and are absent from its tools on this machine,
  whose session holds neither, and the agent launched (`825d14b0`); the
  framer's entry `mcp__agentic-framer__*` with no such server launched and
  handed back (`6f5d8658`) (executed). Whether `Grep`, `Glob` and
  `PowerShell` resolve on Windows and Linux is `unverified`; no machine of
  the run is either, and the inspector or a person running there answers it.
- **G8, a server named for one agent reaches that agent alone.** With a
  local stdio server registered as `agentic-framer` through
  `--mcp-config`, the framer whose list ends with `mcp__agentic-framer__*`
  held its one tool deferred, loaded it through `ToolSearch`, called it and
  handed back `ECHO-PROBE hi`; the crafter of the same session held no
  `mcp__` tool and its `ToolSearch` found none (`71ad6e6b`, executed). The
  server was the framer's probe `test_tmp_mcp_server.py` in its scratch
  directory.
- **G9, a project definition does not take a plugin agent's spawn.** With
  `.claude/agents/framer.md` in the working repository, a spawn of
  `probe:framer` ran the plugin's definition (`a300f02f`), and a spawn of
  `framer` ran the project's, which held the `mcp__notion__*` tools it
  listed, loaded in full (`4f36c7c6`) (executed).
  `hooks/spawn-marks-orchestrator.py` marks a spawn only where its
  `subagent_type` opens with `agentic:` (read). Plugin subagents ignore
  `mcpServers` (the Claude Code subagents documentation,
  `https://code.claude.com/docs/en/sub-agents`, read on 2026-12-09).
- **G10, what each role called.** Over `~/.claude/projects`, the one
  transcript store the four configuration directories on this machine link
  to, from 2026-11-08 to 2026-12-09: the crafter (395 spawns) called `Bash`,
  `Edit`, `Read`, `Write`, `SubagentHandback`, `Monitor`, `ToolSearch`,
  `TaskStop`, `WebFetch`, `Skill`, `SendMessage` and `Agent`; the framer
  (236) `Bash`, `Edit`, `Read`, `Write`, `SubagentHandback`, `ToolSearch`,
  `WebFetch`, `Agent`, `TaskStop` and `Monitor`; the proofer (317) `Bash`,
  `Edit`, `Read`, `Write`, `SubagentHandback`, `ToolSearch`, `Monitor`,
  `WebFetch` and `WebSearch`; the inspector (121) `Bash`, `Edit`, `Read`,
  `SubagentHandback`, `Write`, `ToolSearch`, `Monitor` and `TaskStop`. No
  role called an `mcp__` tool, and the store holds no tracer spawn. The
  `Agent` calls were the crafter's one `general-purpose` spawn and the
  framer's two `Explore` and two `general-purpose` spawns; the crafter's
  `Skill` calls loaded `agentic:implement`, `agentic:writing-style` and
  `agentic:verify`; its `SendMessage` calls went to `main`, after or as a
  copy of its report (executed, the framer's probe `test_tmp_roletools.py`
  and `test_tmp_calls.py`).
- **G11, the orchestrator's measurements.** Rerunning its `rd.py` and
  `sub.py` over the files the spawn names gives the issue's six figures,
  28,959, 45,831, 8,529, 20,097, 5,332 and 5,332 (executed). Those subagents
  were defined through `--agents`, not loaded from a plugin; the snapshot of
  the one defined with `ToolSearch` holds no `ToolSearch`, since its list
  named no tool to defer (executed).
- **G12, the agents' texts name no tool this list leaves out.** A search of
  `agents/*.md`, `skills/agent-contract/SKILL.md`, `skills/core/SKILL.md`
  and the skills the agents open for `Skill`, `Agent`, `SendMessage`,
  `Monitor`, `TaskStop`, `ToolSearch`, `WebFetch` and `WebSearch` prints no
  line that asks an agent to call one; the texts name `Read`, `Edit` and
  `Write` (executed, `grep`).
- **G13, a ticket `gh` cannot read reaches the framer and not the
  inspector.** `skills/implement/orchestration.md` *Orchestrator: the order
  inside a ticket* has the framer's spawn hand it the issue whole, and
  `skills/implement/framing.md` *Order of work* step 2 reads the ticket as
  the spawn hands it (read). The inspector reads the issue body with
  `gh issue view <N>` (`agents/inspector.md` *Order of work* step 2), and a
  file the prompt names only where the session has no tracker
  (`agents/inspector.md` *Job*); the spawn
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request* states hands it the base, the work
  item's directory and the issue, and no orchestrator text writes such a
  file (read; round 1 finding 1's search, executed by the proofer at the
  build's commit). Under H1 the inspector holds no connector, so a session
  that reads its ticket through one leaves the inspector without its
  reference until H3 is built.
- **G14, the readers of a definition's frontmatter.**
  `tests/text/test_every_agent_reads_the_contract.py` holds every
  definition's shape, and its docstring says no other case reads a
  definition's frontmatter; `skills/verify/scripts/payload_meter.py`
  reads `name:` and `skills:` and passes over any other key (read).
- **G15, the limits a check of the tree holds this work to.**
  `docs/running/the-agent-set.md` is 21,860 bytes, under the
  `Document token ceiling` of 25,000 estimated tokens that
  `agentory/config.json` declares and the settle reports
  (executed, `wc -c`). `README.md` has a Korean edition, `README.ko.md`,
  whose headings `tests/behaviour/test_both_editions_carry_the_same_folds.py`
  reads (read).
- **G16, `NotebookEdit` is a deferred tool.** In the orchestrator's
  probe `949954a3`, the unlisted agent held `NotebookEdit` among its
  deferred tools, beside `Monitor`, `TaskStop`, `WebFetch` and `WebSearch`
  (executed, the framer's `test_tmp_toolnames.py`). Under a list that
  names `ToolSearch` it stays deferred, at the cost G8 measured for one
  deferred name (inferred from G5 and G8, not measured for this tool).
  G10 holds no call of it, since no run read there edited a notebook.

## Scope

1. In: each of `agents/crafter.md`, `agents/framer.md`, `agents/proofer.md`,
   `agents/inspector.md` and `agents/tracer.md` gains the `tools:` line H1
   states, beside its `skills:` list (G1, G2).
2. In: the case that holds a definition's shape holds each definition's
   `tools:` list to H1, so a definition with no list, a list that differs
   from the others, or a list whose own entry names another agent is red
   (G14).
3. In: `README.md` *How it works* and the matching section of
   `README.ko.md`, *동작 방식*, state the tools an agent holds, the default
   for an outside ticket (G13), and how a repository opens one MCP server
   to one agent with H2, naming where the server's name is set.
4. In: `## Rule changes` adds the rule to `docs/running/the-agent-set.md`
   *What a spawn costs*.
5. Out: the MCP servers' instructions that reach a listed agent from its
   second call (G3). No field of a plugin's definition removes them, and
   their producer is the harness. Filing it upstream is an act that leaves
   the machine, and it is the owner's.
6. Out: the orchestrator's own session, which keeps every tool of the
   session, and so every connector, as the default of H2 needs.
7. Out: a per-spawn choice of tools, which the issue does not ask.
8. In, folded from round 1 finding 1: H3. The units are
   `agents/inspector.md` *Job*, the sentence on a session with no tracker,
   and *Order of work* step 2, the reading of the issue body; and
   `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
   preflight to the open pull request*, the paragraph that spawns the
   inspector, which states H3 once for every spawn of the inspector the
   run makes and names where each one stands; and
   `skills/code-review/orchestration.md` *Orchestrator: the pull request
   opens once the work item is cleared*, the sentence that spawns the
   inspector after a merge from the base, which cites that paragraph for
   the file, since that spawn stands in no line of the gate section
   (round 2 finding 1). A case holds H3 in those three texts before the
   merge, as `frame/plan.md` *Phases* phase 1 states (inspection of
   `5cd561e21`). `README.md` and `README.ko.md` *How it works* and
   `changelog.md` change only where a sentence of theirs then differs from
   H3 (G13).
9. In, folded with round 1: `NotebookEdit` joins H1, so the five
   `tools:` lines, the shape case of *Scope* item 2, the README section of
   *Scope* item 3 where it names what an agent holds, and `changelog.md`
   where it lists the members change with it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 The list drops the MCP share | Given a session with MCP servers connected and no server named `agentic-<name>`, when the orchestrator spawns any agent of the plugin, then the agent holds no `mcp__` tool, and its context at its first call and at its second, after the servers' instructions arrive (G3), is lower than the same definition's without a list by about the shares G3 measured | the orchestrator's rerun of the G2 probe against the branch's definitions (`plan.md` phase 1) |
| A2 The hand-back survives the list | Given an agent under its list, when it is spawned in the foreground or in the background, then it hands back through `SubagentHandback`, and a background run's completion reaches the session as G4 records | the same run |
| A3 A crafter still builds | Given a crafter under its list, when it builds a phase and when it runs a fix pass, then each hands back as before, and no call fails for want of a tool | the orchestrator's eval and measured fix pass (`plan.md` phase 1) |
| A4 One server opened to one agent | Given a server registered under the name `agentic-framer`, when the framer and the crafter are spawned, then the framer can load and call that server's tools and the crafter holds none of them | the orchestrator's run with the server registered, as G8 ran it |
| A5 No server registered | Given no server named `agentic-<name>`, when that agent is spawned, then it launches and works as G7 records | the runs of A1 and A2 |
| A6 Each definition states its list | Given the tree, then each `agents/*.md` holds the list H1 states, with its own name in its last entry | the case of *Scope* item 2, reading `agents/` in the tree |
| A7 A person finds the way | Given a person whose repository needs an MCP tool in an agent, when they read `README.md` or `README.ko.md` *How it works*, then they find the default, the server name H2 gives and where it is set | a case that reads both editions in the tree, and the run of A4 |
| A9 An outside ticket reaches the inspector | Given a session that reads its ticket through a connector, or has no tracker, when the orchestrator spawns the inspector, then the spawn names `<scratchpad>/<work-item-id>/issue.md`, which holds the body as the session read it, and the inspector reads its reference there and not through `gh`; given a ticket `gh` reads, the spawn names no file | the orchestrator's run before the pull request, a session with no tracker on a clone of the branch spawning the branch's inspector (`frame/plan.md` *Phases* phase 1); and the case that holds H3 in the texts phase 1's cell names |
| A8 An older harness | Given a Claude Code that gives an agent no `SubagentHandback`, then the agent's final message is its report, as it was before the list, since the list does not name the tool | `unverified`: no older build runs on this machine; the inspector reads it as a claim of the design |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Each definition `agents/<name>.md` carries one frontmatter key `tools:` whose members are, in this order, `Bash`, `Read`, `Edit`, `Write`, `NotebookEdit`, `Grep`, `Glob`, `PowerShell`, `Monitor`, `TaskStop`, `ToolSearch`, `WebFetch`, `WebSearch` and `mcp__agentic-<name>__*`, where `<name>` is the definition's `name:`. The list names no other tool | Claude Code, which resolves the list at each spawn of `agentic:<name>`; the case of *Scope* item 2; the work item #1917, which reads the crafter's list |
| H3 | Where `gh` cannot read the issue, as where the session has no tracker or reads the ticket through a connector of its own, the orchestrator names `<scratchpad>/<work-item-id>/issue.md` in each spawn of the inspector the run makes, a spawn again after a repair or after a merge from the base among them. Before each such spawn where the scratchpad of the session that spawns does not hold that file, as before the first spawn and in a later session that resumes the run, the orchestrator writes the issue body there, as that session read it. The inspector then reads that file in place of `gh issue view <N>`. Where `gh` reads the issue, no file is written and the spawn names none | the inspector, at `agents/inspector.md` *Order of work* step 2; the orchestrator, at `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, and at the spawn after a merge from the base in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* |
| H2 | A repository opens one MCP server to one agent by registering it under the server name `agentic-<name>`, `<name>` one of `crafter`, `framer`, `proofer`, `inspector` and `tracer`, in any MCP configuration the session loads: the repository's `.mcp.json`, `claude mcp add --scope project`, `--scope local` or `--scope user`, or `--mcp-config`. The agent then holds every tool of that server, deferred behind `ToolSearch`; no other agent of the plugin holds them, and the session holds them as it holds every server it loads. With no such server the entry resolves to nothing | a person who sets up a repository, through `README.md` *How it works*; Claude Code |

## Rule changes

- add
  file: docs/running/the-agent-set.md
  section: What a spawn costs
  to: **What a spawn holds of the session's tools is what its definition's
    `tools:` list names.** An agent whose definition names no list inherits
    every tool of the session, so each MCP server a user connects adds its
    tool names to every call of every agent, though no agent called one in
    the runs #1918 read. Each definition names the built-in tools the
    agents call and the shell and search tools a platform gives in their
    place, `ToolSearch` so that the tools a call rarely needs
    stay deferred, and one entry of its own, `mcp__agentic-<name>__*`,
    `<name>` the definition's `name:`. A repository opens one MCP server to
    one agent by naming the server `agentic-<name>` in its MCP
    configuration, and no other agent holds that server's tools. No list
    names `Agent`, which contract rule 6 withholds, or `Skill`, whose
    listing every spawn would pay for while a definition opens each skill
    by its path.
    check: tests/text/test_every_agent_reads_the_contract.py

## Removes

- nothing
  why: the work adds a list to each definition and a check to the shape case that already reads a definition's frontmatter (G14); no gate, check, copy or sentence of the tree states the inheritance the list replaces, so nothing stands on it to go.

Framed 2026-12-09 by framer, before the build.
