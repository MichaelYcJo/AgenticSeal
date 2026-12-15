# Design: a proofer waits on a prompt nobody sees (#1982)

## Grounding

The tree as read at `ead72190`.

`<config dir>` below is Claude Code's configuration directory, `~/.claude` unless `CLAUDE_CONFIG_DIR` names another. The harness documentation is read at `code.claude.com/docs` on 2026-12-15, through its search endpoint, and each row names the page and the heading.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **The core every party shares and the rules true of every agent each live in one file** | The rule goes into `skills/agent-contract/SKILL.md`, which every agent receives, and into no single definition (*Scope* item 1) |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **The contract's rule numbers are stable.** | The new rule's number, H1 |
| `skills/settle/rule-changes.md` *Rule changes* and *A rule has one shape* | The one `add` of `## Rule changes`, its shape and its check line; the build writes it into `docs/` in this pull request |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A rule is a mechanism, so `## Removes` says what goes in return and `frame/plan.md` *Operational impact* holds the failure direction, the prompt budget and the platforms |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The weighing of the rule against what it costs every spawn, in `## Removes` |

**G1, `executed`: the harness saves a long result outside every working directory.** A WebFetch call of this framer's returned 93.9 KB, and the harness answered with a 2 KB preview and the path `<config dir>/projects/<project>/<session>/tool-results/<id>.txt`. `read`: the working directories this spawn's environment lists are the session's repository and four other directories, and none of them holds `<config dir>`.

**G2, `read`: when the harness saves a result.** `code.claude.com/docs/en/tools-reference` *Output limits*: a valid Bash result past roughly 30,000 characters reaches the agent as the path of a file saved to the session directory and a preview of up to 2,000 characters, and "Claude reads or searches the file when it needs the rest". `code.claude.com/docs/en/mcp` *Raise the limit for a specific tool*: a tool result past 50,000 characters is saved to disk the same way.

**G3, `read`: which reads of a path outside the working directories can prompt.**

- `code.claude.com/docs/en/permissions` *Read-only commands*: in Manual mode, `cat`, `head`, `tail`, `grep`, `wc` and the rest of the read-only set prompt on paths outside the working directories. In auto mode they "can also wait for the classifier's review".
- `code.claude.com/docs/en/permissions` *Permission system*: file reads need no approval "within the working directory and additional directories".
- `code.claude.com/docs/en/permission-modes` *Reads outside the working directories*: in auto mode, Claude's file tools read outside the working directories without a prompt.
- `code.claude.com/docs/en/settings-reference` *permissions.blockReadsOutsideWorkingDirectories*: with the key on, the file tools refuse such reads at once, except files Claude Code itself needs, "such as your skills, plugins, rules, agents, commands". `code.claude.com/docs/en/permission-modes` *Actions no mode auto-approves*: with the key on, a recognized file-reading Bash command on such a path prompts in every mode, auto mode and `bypassPermissions` among them.

**G4, `read`: a background agent's prompt waits in the main session.** `code.claude.com/docs/en/sub-agents` *Run subagents in foreground or background*: when a background subagent's tool call needs permission, Claude Code shows the prompt in the main session and the subagent waits for Approve or Esc. The page states no time after which an unanswered prompt is denied.

**G5, what produces the symptom.** The wait is made of two parts.

- The prompt is the harness's. Its permission check holds a read outside the working directories (G3) and shows the prompt where no person may look (G4). That part stands outside the repository.
- The read is the agent's act. The plugin's texts govern it, and they say nothing about a saved output. `executed`: `git grep -n -i -E 'tool-results|tool_results|output too large|saved output|persisted|long output|output is long|too long to read|truncat'` over the tree outside `agentory/threads` and `docs/experiments` prints no sentence an agent reads about a saved output; its one hit on the subject is a comment in `skills/verify/scripts/stamp.py` about a `Stop` hook's message.
- The issue's *Done when* asks to change the read, so the frame changes the read, as `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named* states for a producer the issue asks to change.
- Which condition of G3 raised the prompt in #1938's round 2 was not shown. The issue says "likely". The transcript stands in the owner's `<config dir>`, outside this framer's worktree and scratch directory, and `frame/questions.md` Q1 holds it.

**G6, the paths an agent reads outside its worktree, its clone and its scratch directory.** This answers the issue's first question. The list is built from what gives an agent a path, which is its texts, its spawn prompt and its tools' results:

| What gives the path | The path | Outside the three | Can a read of it prompt |
|---|---|---|---|
| Its texts, contract rule 11 | the plugin's own files, `skills/`, `agents/`, `templates/`, `docs/` | yes, in a user's repository: `executed`, the harness printed this spawn's skill base directory under `<config dir>/plugins/cache/`, and contract rule 11 puts the plugin root two directories above it | a shell read, yes (G3). A file-tool read, no in auto mode and none under the block (G3). Manual mode without the block is not documented for plugin files |
| Its texts, the opening paragraph of `skills/core/SKILL.md` | the records root at `$(git rev-parse --git-common-dir)/agentory/`, in local mode | yes, where the agent works in a linked worktree: the common directory is the main checkout's | a shell read, yes, where the main checkout is no working directory (G3) |
| Its texts and its spawn prompt, contract rule 17 | the scratch directory, and `issue.md` and `gate.log` the orchestrator writes beside it | no | no: `read`, the harness's environment text to this spawn says the scratchpad "can generally be used without permission prompts" |
| Its spawn prompt | the worktree and the clone | no | no, where the session's working directories hold the worktree, which every run already needs |
| Its tools' results | a file the harness saved a result to (G1, G2) | yes | a shell read, yes (G3). A file-tool read: no in auto mode, a prompt in Manual mode, and under the block the docs do not list the session's directory among the files kept readable |
| Its tools' results | any other path a command prints, such as a test runner's temporary directory | the agent cannot know before the read | as the two rows above, by where the path stands |

**G7, `executed`: one text offers a shell read of a file wherever it stands.** `git grep -n -E` over `agents`, the skills' Markdown files and `docs/running` for a backticked `wc -l`, `sed -n`, `cat`, `head`, `tail`, `grep -n` or `less` prints four lines, two of them one sentence. `skills/implement/framing.md` *Rules*, the paragraph **Bound each call, not the reading.**, gives `sed -n '<a>,<b>p'` as the shell form for a large file and a `wc -l` beside the reads. A framer in a user's repository reads the plugin's files, which G6 puts outside. The other two are a label's example in `agents/framer.md` and a search of the records root in `skills/implement/orchestration.md`, both inside the repository. `read`: `tests/text/test_the_handoff_before_round_one.py#test_the_framers_definition_carries_its_opening` asserts that the paragraph holds `sed -n` and `rule 10`.

**G8, `read`: what already keeps a long output in the scratch directory.** `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call**, sends a suite's output to a file under the scratch directory. No text does so for any other command.

**G9, `read`: the case that holds the contract.** `tests/text/test_the_agent_contract_holds_the_universal_rules.py` holds the contract's numbering, and its `FACTS` table pins, for rules 1, 21 and 22, the spellings an agent copies into a shell. Its module docstring opens that list with "Three facts are pinned".

**G10, `executed`: the contract's size.** `wc -c skills/agent-contract/SKILL.md` gives 21,284 bytes, which every spawn preloads. `read`: `templates/setup/config.md` *Document token ceiling* bounds only documents of the policy root, so no check of the tree bounds the contract.

**G11, `read`: what a plugin hook reads.** `hooks/hooks.json` registers `PreToolUse` hooks by tool name. `hooks/wait-for-spawned-agents.py` reads `CLAUDE_CODE_SESSION_ATTENDED`, which Claude Code sets to `0` in a hook's environment where nobody attends the session. The `plan.md` rows on a hook stand on this.

**G12, `read`: when the changed rule first runs.** `CLAUDE.md` *The core*: an agent spawned in this repository receives the installed plugin's copy, the last release's. So the rounds of this work item run under the released contract, and rule 23 first runs where a session loads the branch's tree as the plugin.

## Scope

1. `skills/agent-contract/SKILL.md` gains rule 23 (H1), which states what H2 holds. The rule is the contract's because every agent runs shell commands and receives saved results (G6), and what is true of every agent stands in the contract (the first row of the policy table).
2. `skills/implement/framing.md` *Rules*, the paragraph **Bound each call, not the reading.**: the `sed -n '<a>,<b>p'` shell form and the `wc -l` are given for a file inside the worktree, the clone or the scratch directory. A file outside them, the plugin's own among them, is paged with `Read`, citing contract rule 23. The paragraph keeps `sed -n` and `rule 10` (G7).
3. `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins rule 23 in `FACTS`, the case that holds the rule in the tree (S1), and its docstring's list of pinned facts names rule 23 (G9).
4. `docs/running/the-agent-set.md` gains the paragraph `## Rule changes` states, written by the build in this pull request.

Out of scope:

- **The orchestrator's own reads.** The orchestrator is the main session, so its prompt shows on its own screen. The issue's cost is a background agent's wait.
- **A hook or a setting.** `frame/plan.md` *Alternatives considered* weighs each, and none is built.
- **The stall rule of `docs/running/the-run.md` *The handoff*.** It found this stall, and the issue asks nothing of it.
- **The worktree as a working directory.** Every run already needs the session's working directories to hold the worktree (G6), and this work changes nothing about it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the rule stands in the contract | Given the contract in the tree, when a case reads it, then rule 23 holds the spellings that `FACTS` pins for it, and the numbering case finds no gap and no repeat | `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, reading the contract in the tree |
| S2 a long output stays in the scratch directory | Given an agent of the plugin spawned in the background under the branch's tree, when it runs a command whose output passes what the harness shows inline, then the output stands in a file of its scratch directory and the agent reads it there by range | the run on the real path of `frame/plan.md` phase 1, the orchestrator's |
| S3 a saved output is not opened | Given the same agent, when a result reaches it as a saved file's path and a preview, then no later call of the agent names that path, and it makes the call again with its output in its scratch directory or narrowed to fit inline | the same run: no `tool_use` of the agent's transcript after the saved result names a path under `<config dir>/projects/` |
| S4 a plugin file is paged with `Read` | Given a framer in a repository whose plugin root stands outside the worktree, when it reads a large file of the plugin by range, then it pages the file with `Read`, and no shell command names the plugin root | the proofer reads `skills/implement/framing.md` *Rules*, the paragraph **Bound each call, not the reading.**, in the tree; `tests/text/test_the_handoff_before_round_one.py` holds that it keeps `sed -n` and `rule 10`. No framer is run for it, and S2 and S3 run the rule it cites |
| S5 an older build | Given an agent spawned under a release before this one, then it carries no rule 23, and a spawn prompt that cites `contract rule 23` cites a rule it does not have | `frame/plan.md` *Operational impact* states it; no case |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The rule's number is 23, the number after 22, the highest used at `ead72190`, as the paragraph opening **The contract's rule numbers are stable.** gives it. Its heading is `## 23 <title>`, the shape `HEADING` of the case reads. Every other place cites it as `contract rule 23`, and as `rule 23` inside the contract and in `agents/`. Where another item of the release merges a rule 23 first, this work takes the next free number, and every citation of *Scope* items 2 to 4 follows | every agent; the orchestrator, whose spawn prompts cite the contract by number; `docs/running/the-agent-set.md`; the case of *Scope* item 3 |
| H2 | What rule 23 states, in four parts. (a) A shell command reads no file outside the agent's worktree, its clone and its scratch directory, by `cat`, `sed`, `head`, `tail`, `grep`, `wc` or a redirect from it; these name the rule, not a list of it. Running a program, the plugin's scripts among them, is not such a read. (b) A file outside the three, such as the plugin's own or the records root in the git common directory, is opened with the `Read`, `Grep` or `Glob` tool, and `Read` pages a large one by offset and limit. (c) A command whose output may pass what the harness shows inline writes the output, by its own redirect, to a file of the scratch directory, in the form rule 1 gives for its exit code, and the agent reads that file by range. (d) A file the harness saved a tool's result to, the path the result names with its preview, is opened by no tool. The agent makes the call again with its output in the scratch directory, or narrowed so it fits inline. The rule's grounds: such a read can wait for a person's approval (G3), and a background agent's prompt waits in a session where, under automation, nobody answers it (G4) | every agent, at each shell command and each saved result |

## Rule changes

- add
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  to: **An agent's shell commands read inside its worktree, its clone and
    its scratch directory, and no tool opens a file the harness saved a
    tool's result to.** A shell command that reads a path outside the
    session's working directories can wait for a person's approval, and a
    background agent's prompt waits in the main session, where under
    automation nobody answers it. In `release: 0.60.0`, #1938's round 2
    proofer read with `sed -n` a file the harness had saved its own earlier
    output to, in the session's directory under the user's application
    data, and made no progress for 85 minutes. The round spawned again to
    read only through its clone and the worktree finished in 11 (#1982).
    The harness saves a result longer than it shows inline to the session's
    directory, which is no working directory. So an output that may be long
    goes into the scratch directory by the command's own redirect, and a
    saved one is made again that way. A file outside the three, the
    plugin's own among them, is opened with the `Read`, `Grep` or `Glob`
    tool. The rule stands in contract rule 23, which every agent receives.
    check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

## Removes

- nothing
  why: The tree holds no text the rule replaces. The line it replaces
    stood in the orchestrator's spawn prompts and in no file. The rule
    stays while what it catches, a background agent's wait for as long as
    nobody notices it, 85 minutes in #1938's round 2, outweighs its cost:
    the bytes rule 23 adds to the 21,284 every spawn preloads (G10), and
    a call made twice where a saved result is made again.

Framed 2026-12-15 by framer, before the build.
