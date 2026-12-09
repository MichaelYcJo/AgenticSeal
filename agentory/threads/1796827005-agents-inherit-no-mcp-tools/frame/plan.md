# Implementation Plan: 1796827005-agents-inherit-no-mcp-tools

## Technical context

The tree as read at `1501dc5d6d2a73bca84c4b7db8a7fe260c8c15ac`.

- `agents/crafter.md`, `agents/framer.md`, `agents/proofer.md`,
  `agents/inspector.md` and `agents/tracer.md`: the frontmatter each one
  gains a `tools:` line in (`frame/design.md` G1). That Claude Code honours
  the line in a plugin's definition is G2.
- `tests/text/test_every_agent_reads_the_contract.py`: the shape case, the
  one case that reads a definition's frontmatter (G14).
- `skills/verify/scripts/payload_meter.py#frontmatter`: reads `name:` and
  `skills:` and passes over a `tools:` line (G14).
- `README.md` *How it works* and `README.ko.md` *동작 방식*: where a person
  setting up a repository reads what an agent holds (G15 for the editions).
- `docs/running/the-agent-set.md` *What a spawn costs*: the section the
  design's `## Rule changes` adds to.
- `hooks/spawn-marks-orchestrator.py`: marks a spawn whose `subagent_type`
  opens with `agentic:` (G9), which every spawn keeps under H2.
- `agents/inspector.md` *Job* and *Order of work* step 2, and
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request*: where the inspector reads the issue
  body, and the spawn that hands it the issue (G13), which H3 changes.
- `skills/code-review/orchestration.md` *Orchestrator: the pull request
  opens once the work item is cleared*: the spawn of the inspector after a
  merge from the base, which no line of the gate section gives (round 2
  finding 1), and which H3 reaches by a citation of the gate paragraph.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One list for every agent, H1, the union of what the roles called (G10) less the tools the rows below drop, plus the tools and the entry the rows below name | A role that never needs `WebSearch` holds its name deferred | chosen: a tool a role lacks stops it mid-run with no way to get it, while a deferred name costs a few tokens (G8: the framer's first call grew by 46 tokens with one more deferred tool, 22,806 against 22,852); one list is also one fact the shape case holds |
| A list per role, each the tools that role called in G10 | The inspector, which called no `WebFetch`, meets an issue that links a page and cannot read it; a role's list changes each time a run calls a new tool | rejected |
| No `tools:` list, and `disallowedTools: [mcp__*]` in each definition | The agent keeps the skill listing (24,564 bytes in G2) and every other inherited tool, and no repository can open a server to an agent, since `disallowedTools` applies before `tools` | rejected |
| Keep the inheritance and measure only | Every call of every agent keeps paying about 15,000 tokens per session's MCP servers (G2) | rejected |
| Leave `Agent` out of every list | An agent that would have handed a search to a sub-agent does it itself, as rule 6 already asks | chosen: contract rule 6 withholds spawning from every agent, and the five spawns of G10 broke it |
| Name `Agent` | The list offers a tool the contract forbids | rejected |
| Leave `Skill` out of every list | An agent that would have loaded a skill through `Skill` opens its file with `Read`, as each definition and the texts it opens already ask (G12) | chosen: `Skill` brings the session's skill listing into every spawn (G6), and the `skills:` preload arrives without it (G4) |
| Name `Skill` | Every spawn pays the skill listing, 24,564 bytes in G2 | rejected |
| Leave `SendMessage` out of every list | A crafter can no longer send its caller a note after its report | chosen: rule 6 makes the report an agent's one output, and the crafter's `SendMessage` calls of G10 copied or followed the report |
| Name `ToolSearch` | none found | chosen: with it the tools a call rarely needs stay deferred, 3,431 tokens fewer at the framer's first call (G5); without it a server H2 opens would load in full (G9) |
| Name `Grep`, `Glob` and `PowerShell` | none found where they do not resolve (G7) | chosen: a platform whose session holds them in place of what `Bash` gives here keeps them, and an entry that resolves to nothing costs nothing |
| Do not name `SubagentHandback` | A harness that hands an agent no such tool leaves the final message as the report, as before (`frame/design.md` A8) | chosen: the harness hands the tool to an agent under any list (G4), so naming it states twice what the harness does |
| A repository opens one server to one agent by the reserved server name H2, an entry of each agent's own list | A repository that needs two servers in one agent can open only one under the name; a person registers a second connection to the server under that name | chosen: it opens one named server to one named agent, which the owner's remark of 2026-12-09 asks, the plugin's spawns and hooks stay as they are, and a repository with no such server pays nothing (G7, G8) |
| A repository copies a definition into `.claude/agents/<name>.md` with its server in `tools:` | The orchestrator's spawn of `agentic:<name>` still runs the plugin's definition (G9); a spawn under the bare name is not marked by `hooks/spawn-marks-orchestrator.py` (G9); every release's change to the definition misses the copy | rejected |
| The plugin's definitions name the server in `mcpServers:` | Claude Code ignores `mcpServers` in a plugin's definition (G9) | rejected |
| One reserved server name, `agentic`, in every agent's list | The server reaches all five agents, where the owner's remark asks for one agent | rejected |
| No way for a repository to open a server | *Asked* item 3 of the issue goes unanswered | rejected |
| The orchestrator reads an outside ticket and writes it where the agents read it, by default | A session that has not read the ticket spawns the inspector with no file, and the inspector withholds for want of its reference | chosen: the owner's direction of 2026-12-09 on the issue, which the orchestrator took for round 1 finding 1. The framer's spawn already hands it the issue whole (G13), and the inspector's spawn names the file H3 states wherever `gh` cannot read the issue, so `README.md` *How it works* states it as the default |
| The orchestrator's texts stay as they are, and `README.md`, `README.ko.md` and `changelog.md` say instead that the inspector reads an outside ticket through `gh` or through a server H2 opens to it | A person whose tracker `gh` cannot read registers a second connection to it as `agentic-inspector` before any inspection can clear, though the session already reads the ticket | rejected |
| H3's file stands at `<scratchpad>/<work-item-id>/issue.md`, beside the `gate.log` the same section writes there | A spawn of the inspector in a later session names a file that session's scratchpad does not hold | chosen: the session that spawns the inspector holds the connector and reads the ticket, so it writes the file again in its own scratchpad; nothing of an outside tracker is committed. The write stands in the gate paragraph that states H3, as a step before each spawn where the spawning session's scratchpad lacks the file, since that paragraph is the one place every spawn of the inspector reads H3 from |
| The spawn after a merge from the base carries H3 by a clause of its own sentence in `skills/code-review/orchestration.md` that cites the gate paragraph | One more unit changes, a clause of one sentence | chosen: the orchestrator stands at that sentence when it spawns the inspector after a merge, and reads no line of the gate section there (round 2 finding 1); the clause cites the gate paragraph, so H3 stays stated once |
| The gate paragraph alone lists the spawn after a merge, citing `skills/code-review/orchestration.md`, and that file stays as it is | The orchestrator spawning after a merge reads `skills/code-review/orchestration.md` and meets no word of the file, so its inspector runs `gh issue view <N>` against a tracker `gh` cannot read | rejected |
| H3's file stands in the work item's directory, `agentory/threads/<work-item-id>/issue.md` | In shared mode the outside tracker's text is committed, so it reaches the repository's history and the pull request, where a private ticket of a public repository is published; the directory gains a file `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* does not name | rejected |
| The spawn prompt holds the body, with no file | Each spawn again after a repair or a merge copies the body anew, and the inspector's *Job* already reads a file for a session with no tracker, so two paths would carry one fact | rejected |
| H3's file stands under the git common directory | Nothing prunes it, and every session of the clone reads a body that belongs to one run | rejected |
| Name `NotebookEdit` | A role that never edits a notebook holds its name deferred | chosen: the orchestrator's decision on round 1, taken on the choice easiest to undo. A crafter in a user's repository edits a `.ipynb` file only through it, and a deferred name costs about what G8 measured (G16) |
| Leave `NotebookEdit` out | A crafter whose phase changes a notebook edits its JSON through `Edit` or `Bash`, or stops | rejected |
| The rule stands in `docs/running/the-agent-set.md` *What a spawn costs*, through `## Rule changes` | none found | chosen: the section owns what a spawn pays for, and the work's subject is the code (`frame/design.md` *Grounding*, the clause of `skills/implement/SKILL.md` *Document layout*) |
| The YAML spelling of the `tools:` line, a flow list on one line or a block list | none found | left to the build: Claude Code reads either, and the only other reader is the case the build writes beside it |
| How the shape case reads the `tools:` line, through `payload_meter.py#frontmatter` or a reading of its own | none found | left to the build: the meter's other readers read only `name:` and `skills:`, so neither way changes what they read |
| The heading and the words of the README section of *Scope* item 3 | none found | left to the build: no program reads the section's words, and `tests/behaviour/test_both_editions_carry_the_same_folds.py` reads both editions as the build writes them |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Every agent of the plugin holds only the tools its definition lists, a repository can open one MCP server to one agent by its name, and the README says how; where `gh` cannot read the issue, the inspector reads it from a file the orchestrator writes. *Scope* items 1 to 4; H1 and H2; and, folded from rounds 1 and 2 and built by their fix passes, *Scope* items 8 and 9 and H3 | `bin/test tests/text/test_every_agent_reads_the_contract.py -q`, `bin/test tests/behaviour/test_both_editions_carry_the_same_folds.py tests/behaviour/test_docs_line_wrap.py -q`, and `bin/test tests/skills/test_payload_meter.py -q` where the meter's reader changes. *Done when* item 1, the list, is held by the shape case reading `agents/` in the tree, and its measurement by the orchestrator, since the run spawns an agent: the G2 probe rerun against a clone of the branch at the phase's commit, each of the five agents spawned once in the foreground and the crafter once in the background, each asked to run one `Bash` command before it hands back so that it makes two calls, read as G2 reads them at the first call and as G3 reads them at the second, beside the crafter's definition at the release branch as the control, also run to two calls; the orchestrator writes the per-call difference at the first call and at the second where it closes the row of this run, as `skills/implement/SKILL.md` *3. The SDD file set* gives `gaps.md` to it. *Done when* item 2 is the orchestrator's, since the run spawns an agent: `python3 evals/scripts/noninferiority.py run --agent crafter` with `--tree` at the phase's commit and a baseline side at the merge base, then `compare`, for the phases; and one fix pass by the branch's crafter, loaded as G2 loads it, over a round record holding one finding against a phase that crafter committed in a scratch repository a crafter case's `scaffold.sh` built, read for a hand-back through `SubagentHandback` and for no call that failed for want of a tool. *Done when* item 3 is held by a case reading both README editions in the tree, and its trial by the orchestrator's run of `frame/design.md` A4, a server registered as `agentic-framer` through `--mcp-config` as G8 ran it, since the run spawns an agent. H3, `frame/design.md` A9, is the orchestrator's, since the run spawns an agent: a session with no tracker, started on a clone of the branch with its plugin loaded as G2 loads it and handed the ticket as text, spawns the branch's inspector for a work item of a scratch repository with no remote, read for the spawn naming `<scratchpad>/<work-item-id>/issue.md` and for the inspector reading its reference there and making no `gh` call. A case also holds H3, reading `agents/inspector.md` *Job* and *Order of work* step 2, `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* and `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* in the tree for the file `<scratchpad>/<work-item-id>/issue.md`, the condition that `gh` cannot read the issue, and the citation of the gate paragraph at the spawn after a merge, run by `bin/test <its file> -q` | 8102775c2 |

## Overlap with the release

Read on 2026-12-09. The spawn names #1917 and #1916; the milestone
`release: 0.55.0`, read by `gh api` on that date, puts #1918 first in merge
order. #1917's frame stood uncommitted in its worktree, a skeleton
`frame/design.md`; #1916's frame stood committed on its branch, and its
`plan.md` *Overlap with the release* says it shares no file with this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1917 | `agents/crafter.md`: this work its frontmatter, #1917 possibly its body. #1917 also reads H1: a design in which the crafter hands its reads to a sub-agent, a candidate its issue names, needs `Agent` in the crafter's list and a change of contract rule 6 | #1918 | This diff is a frontmatter line in five files, the README and a case, so it is likelier to clear first, and merging first lets #1917's frame read H1 on the release branch rather than a list still under review. A body edit and a frontmatter line do not touch one hunk, so the later merge costs at most a rebase without a conflict |
| #1916 | No file. #1916 changes `skills/settle/scripts/rule_changes.py#apply_op`, which applies this design's `add` operation at the settle after the release | #1918 | The settle runs after both have merged, so either order applies the operation with #1916's reader; the milestone's order is kept |

## Operational impact

- **Failure direction**: the list lets an agent call less than it could. A
  wrong list stops a role at the first call of a tool it lacks, until the
  definition is changed and the plugin updated; a list too wide only costs
  context. So H1 holds what the roles called (`frame/design.md` G10) less
  `Agent`, `Skill`, `SendMessage` and `SubagentHandback`, which the rows of
  *Alternatives considered* on each leave out, and adds the shell and
  search tools a platform gives, `NotebookEdit` and the agent's own entry
  `mcp__agentic-<name>__*`, because the stop is the dearer mistake.
- **Prompt budget**: the change asks a person nothing. A repository that
  registers a server under H2 in its `.mcp.json` meets Claude Code's own
  approval of the project's servers, once per person, at a session's start.
- **Platforms not tested**: Linux and Windows, where `Grep`, `Glob` and
  `PowerShell` may resolve (`frame/design.md` G7).
- **What it reads**: Claude Code reads the list at each spawn; no script of
  the plugin gates on it.
- **Compatibility**: an agent no longer holds `Agent`, `Skill`,
  `SendMessage`, the MCP tools of the session or the other built-in tools
  outside H1. A repository whose runs used one of them through an agent
  loses it, and H2 is the way back for an MCP tool.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against #1918 propose? 1 proposal; 0 agree, 1 agree with a change, 0 reject. | The frame at `6157c4dd4`. The proposal: the measurement rerun also reads each agent's second call, after the servers' instructions of design G3 arrive, since the issue's per-call saving rests on what every later call pays. The framer agreed and moved where the difference is written from the phase record to the run's `gaps.md` row, which the orchestrator closes; folded at `dfae7f963`. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-10 | Where does round 1 finding 1 go, and which of its two fixes is taken? To the framer's fold, then the fix pass; the first fix. Did the frame reach the build departing from the issue? No: the issue's *Asked* item 3 and the owner's remark were held for the framer, and the path missed was the inspector's. | The finding is `acted-on record`, located in the `chosen` row this plan held at line 43, which `skills/code-review/orchestration.md` *a phase is a fresh crafter, and a fix pass resumes the implementer* sends to the framer. The first fix follows the owner's remark of 2026-12-09 on #1918, that the orchestrator reads an outside ticket and writes it where agents read it. The same fold adds `NotebookEdit` to H1, the choice easiest to undo for a crafter that edits a notebook, which the round left for the owner; it is a row of `docs/running/the-run.md` *The run*'s default and is named in the report. Folded at `96423cc76`. The fix pass resumes the phase's crafter, whose largest per-turn context read 241,949 tokens, below the threshold. | `skills/code-review/orchestration.md`; `skills/implement/orchestration.md` *Under agentic* |
| 2026-12-10 | Where does round 2 finding 1, which reopens round 1 finding 1, go? To the framer's fold, then the fix pass. | Its fix needs a line in `skills/code-review/orchestration.md`, a unit the frame did not name, which `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold* sends to the framer. Folded at `b4c17861f`. The fix pass resumes the phase's crafter, whose largest per-turn context read 324,863 tokens, below the threshold this release still runs under. | `skills/code-review/orchestration.md` *a phase is a fresh crafter, and a fix pass resumes the implementer* |
| 2026-12-10 | Does the orchestrator take every run phase 1's *Verified by* gives it? Yes. It first left the fix pass by the branch's crafter in a scratch repository untaken; the inspection of `5cd561e21` withheld on that open row, and the orchestrator then took the run, from which `gaps.md` closes A3's fix-pass half. | First, the cost of a second scaffold run for a tool set the eval had exercised. Then the inspection's reason: the run is #1918 *Done when* item 2, and phase 1's *Verified by* cell gives it to the orchestrator before the pull request. | `skills/implement/orchestration.md` *Under agentic*; `agents/inspector.md` step 4 |
| 2026-12-10 | Which prefix the pull request's title takes: `feat:`. Every agent of the plugin now holds only the tools its definition lists, so the MCP servers a session connects reach none of them and each agent call carries about 15k fewer tokens, and a repository opens one server to one agent by naming it `agentic-<name>`; the inspector reads an issue `gh` cannot read from a file the orchestrator writes. A user whose agent called an MCP tool must now register the server under that name, a thing removed that its users must work around, which the table of `skills/commit-pr-convention/SKILL.md` gives `feat:` over `perf:`. | `git diff --stat 29025d4f6 HEAD` outside the records: `agents/crafter.md`, `agents/framer.md`, `agents/proofer.md`, `agents/inspector.md`, `agents/tracer.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `tests/text/test_every_agent_reads_the_contract.py`, `README.md`, `README.ko.md`. The issue's title takes `perf:`, so the orchestrator retitles it when it titles the pull request. | `skills/commit-pr-convention/SKILL.md` *Commit messages* prefix table |
| 2026-12-10 | Where do the four reasons of the inspection of `5cd561e21` go? The question for G7 off macOS, the reading and later act of A9, and *Operational impact* to the framer's fold; the fix-pass run of A3 and the case that holds H3 to the orchestrator, and round 4's three findings on that case and on two frame rows to a fix pass by a fresh crafter, the framer's fold and the orchestrator's rows. | The reasons that name a frame sentence, a row of `frame/questions.md` and a cell of *Phases* are the framer's sections; the open real-path row and the case that holds H3 before the merge are runs and a case the cell gives the orchestrator. Round 4 found the case the orchestrator wrote weaker than the cell states, so its repair goes to the crafter the routing names. | `agents/inspector.md` step 4; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| 2026-12-10 | Where does the second inspection's reason, A9 held open as a later act, go? To the orchestrator's run before the pull request, then the framer's fold of the cell and of A9's row. | The inspection read A9's spawn as one a session on a clone of the branch takes before the pull request, as the orchestrator took A4's trial and A3's fix-pass run; the run spawns agents, so it is the orchestrator's, and the cell and the row that called it a later act are the framer's. The row above routed A9 as a later act on the reading then, which this one replaces. | `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*; `agents/inspector.md` step 4 |
