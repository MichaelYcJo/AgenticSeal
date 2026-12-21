<p align="center">
  <img src=".claude-plugin/icon.png" width="150"
       alt="The AICD emblem: a little owl pressed into a red wax seal">
</p>

# agentic

The plugin that runs AICD, AI-Certified Development: agents frame, build,
review and inspect a change, no agent approves its own work, and the run ends
in an inspection bound to a commit.

*Every change is built by one AI and certified by another before you merge it.*

*Zero Self-Approval: no AI approves its own work*

[![tests](https://github.com/MichaelYcJo/AgenticSeal/actions/workflows/test.yml/badge.svg)](https://github.com/MichaelYcJo/AgenticSeal/actions/workflows/test.yml) · [Website](https://aicd-workflows.pages.dev) · **English** · [한국어](./README.ko.md)

agentic is a Claude Code plugin. You hand the session an issue, and at
the start it asks you how the work should be routed. Answer
`agentic`, the answer it marks, and the session decides for each item which
agents it needs. Where an item needs them all, agents frame the change,
build it, review it and inspect it. Unless
the session made the change itself, as under `direct`, or you asked for the
branch back, the run ends at a pull request whose records carry an inspection: the
last agent's written verdict that the work agrees with the issue and the
tree at one commit. The run never merges into `main`: that merge is a
release, and always yours. It merges into a release branch only where you
delegated that merge at the outset, and only a pull request whose checks
passed and whose inspection is cleared.

Everything above, from the routing question to the final inspector's
verdict, is **the AICD process**, and the diagram below draws it.
Point at it by that name from another repository. It is the method's name and
is not translated. *Inspection* keeps one meaning, the last agent's verdict on the
work, and the stamp further down is a drawing of it. *The review chain* names only the
review rounds inside the process.

```mermaid
flowchart LR
    issue([Issue]) --> routing{{Routing question}}
    routing --> framer[framer: design and plan]
    framer --> crafter[crafter: builds each phase]
    crafter --> proofer[proofer: review round]
    proofer -- findings --> fix[crafter: fix pass]
    fix --> proofer
    proofer -- rounds settle --> gate[broad gate: full suite, once]
    proofer -- rounds settle --> inspector[inspector: inspection]
    gate -. its record .-> inspector
    inspector --> pr([Pull request])
```

## Install

```bash
claude
> /plugin marketplace add MichaelYcJo/AgenticSeal
> /plugin install agentic@agenticseal
```

You need `git` 2.30 or newer, and Python 3.12 or newer answering to `python3`
on your PATH. The `agentic` commands are Python scripts that start `git`, and
`python3` is the command they run with. Run `python3 -V` before you install:
macOS ships 3.9 as `/usr/bin/python3`, and a version manager answers with
whatever it was last told. On Windows, where the official installer creates
no `python3`, `agentic.cmd` runs `py -3`, and the plugin's hooks fall back to it.

That is the whole install. Nothing is written into your `CLAUDE.md` or your
settings, and the plugin's hooks come with it (*What runs on your
machine*). To uninstall, run `/plugin uninstall agentic`; nothing needs
undoing first.

The AICD process differs from asking one agent to review its own
work. An agent reviewing what it just wrote reads its own reasoning back and
tends to agree with it. Here the party that builds is never the party that
reviews or inspects, and each agent reads what the others wrote as claims to
check, not as facts (`skills/core/SKILL.md` *Each agent judges its own
target, independently of the others*).

Every report an agent hands back labels each claim `executed` (it ran the
command), `read` (it read the code or the text) or `unverified` (nobody ran
it), and an `unverified` claim names who answers it. A check that did not run
is never reported as passing.

### Updating

```
/agentic:update
```

It runs the two update commands in the right order, then names the
changelog entries between your version and the new one, and calls out each
one that changes behaviour or asks something of you. The session you are in
keeps the version it started with. Restart Claude Code to load the new
release for certain. `/reload-plugins` is not shown to load it, and
`docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.md` says
what it was measured to reload.

By hand, the same two commands, in this order:

```bash
claude plugin marketplace update agenticseal
claude plugin update agentic@agenticseal
```

The first refreshes the marketplace's copy and the second installs from it.
The second alone reports that you are at the latest version, against
whatever that copy last knew. A release reaches you only when the version in
`plugin.json` changes.

The pull-request checks `agentic pr-checks install` wrote run from the release
the gate record of the pull request's work item names, so an update moves
nothing you maintain, except in the two workflows this paragraph ends with.
A step of the workflow, run before the checks, reads that record and clones
the release it names. The release the file was written against, its pin,
decides only where no record names one, such as a pull request with no work
item. A workflow written before the release that added that step has none:
it runs its pin whatever a record names, and its check refuses the
`plugin:` line the gate writes. A workflow that holds the step and is
pinned to a release before v0.62.0 breaks too: its step reads a block
opened with `iadd` alone and the gate writes `aicd`, so that workflow runs
its pin, which refuses the round records. [The pull-request check's
document](docs/checks/the-pull-request-check.md) says why. For either one,
run `agentic pr-checks remove` and then `agentic pr-checks install`, and
commit the file, once; `agentic pr-checks` says whether your file holds the
step and which release it pins.

## Your first work item

Open Claude Code in your repository and ask for a change in your own words,
such as "fix #42". The session becomes the orchestrator: it reads the core,
asks what needs a person, spawns each agent, and keeps the run's records.
Those records make up the work item, one directory under `agentory/threads/` for
each piece of work. Answering the routing question is your consent to the
agents the run spawns and the tokens they spend. In a repository with a
`agentory/` root, the plugin's `SessionStart` hook prints the core into every
session, with a line naming where a request to change code and a request to
review each start. A session in an Owlery pane that carries its Owl Chain
receives no core from the hook, since Owlery's own text names that session's
first step (#1691). A plain request to change code reaches `implement`, which
sends the session to `skills/implement/orchestration.md`, and a request to
review reaches `code-review`. A session that opened neither
`skills/implement/orchestration.md` nor `code-review` declares nothing and
is outside the AICD process.

The first time a session works in a repository, it asks four questions in
one go: where the records should live (*Shared or local*, below), the
command the broad gate runs, the language of commits and pull requests, and
the language of the records. The answers become keys of `agentory/config.json`,
and `/agentic:config` changes any of them later. For each request you make,
whatever number of issues it names, the session asks one batch of questions
before the first edit. Where either language key is missing, the batch asks
for both. The batch also holds the routing question, asked on every request
and even for a typo fix, with the answer the session recommends marked.
The question has four answers, and `agentic` is the one marked:

- **agentic**: the session reads each item's issue and the repository, then
  picks which agents run. It makes a change itself, as under `direct`,
  where the change touches no code and no text that an agent or a check
  reads, such as a typo in a document. It writes down why it chose each
  route.
- **complete**: every party runs, and the run asks you nothing after this
  question. The top of the pull request names what the run decided for
  you and each act it left for you to take.
- **manual**: four boxes decide whether the run may stop to ask, whether
  the crafter builds, whether the proofer reviews, and whether a pull request
  opens.
- **direct**: the session makes the change itself, with no agent, no frame,
  no review and no inspection.

Where the request's pull requests go into a release branch rather than
`main`, the batch also asks whether the session may merge each of them
into that branch once its checks pass and its inspection is cleared. Neither
answer is marked, and the merge into `main` is always yours.

`skills/implement/routing-question.md` gives each answer, and
`skills/implement/orchestration.md` *Orchestrator: how the work is routed*
gives the rows an answer writes into
`agentory/threads/<id>/routing.md`, the file the pull request's check reads to
learn how the branch was routed. Once the batch is answered, the run stops
for no decision about the branch's content, unless you chose under `manual`
a run that may stop to ask, which writes that file's `Automation` row as
`no`. Where the repository or the framer does not answer a question, the
session builds on the question's default, writes the default into the work
item's `frame/questions.md`, and the pull request body names it for you to
overturn, or, where you asked for the branch back, the work item's
`frame/questions.md` on that branch does. An act that leaves your machine,
such as a deployment or a push to a branch other than the work item's own,
is prepared and left for you the same way, and the run goes on to its pull
request, or to the branch it hands back. The merge into a release branch you
delegated is not among those acts. The run does not wait to push its own branch, to open
its pull request, or for what the plugin's procedures have it write to
your own repository's pull requests, issues and CI, such as the body of
its pull request or a comment on the issue a deferred finding belongs to.
Whatever you say
during the run is taken up then, not saved for the pull request.

Then the parties work in turn. The framer reads the repository and writes
the design, the plan and the questions. A decision made after that, such as
your remark or a review finding that changes the frame, is written into
the frame in place before the next agent reads it, and each agent reads
the frame as it then stands. It goes back to the framer only
where it leaves a design choice open. The
crafter builds each phase,
commits it, and hands back what it ran and what it did not. The proofer
reviews the committed diff and writes its findings into a round record, and
the crafter answers each finding in a fix pass. Once the rounds settle, the
session starts the broad gate, the full suite, lint and typecheck, once, and
spawns the inspector beside it. The inspector re-runs the claims, reads the
change against the issue and the tree, and reads the
gate's record before its verdict; then the pull request opens. Where the
`Test runner` key of `agentory/config.json` names a check of your pull request
workflow, no session runs the broad gate: that check passing on the pull
request's head is the evidence, the inspector reads no gate record, and
`agentic pr-wait` reads the check.

When the inspector's verdict is `cleared`, the inspector queues the stamp, and the
plugin's `Stop` hook draws it in your terminal at the end of the session's
turn. It names the commit, the branch, the base, the work
item, the broad gate's commit and the number of review rounds:

![The stamp a cleared work item draws: the owl's red wax seal beside a panel reading SEALED, with the tree, base, item, gate and rounds](assets/seals/owl.png)

Where the hook could not draw it, the inspector's hand-back names
`agentic stamp --from <path>`, which draws it by hand.
`docs/checks/the-stamp.md` says when the stamp is drawn and when it is not.

### Shared or local

The first-setup question on where the records live has three answers:

| Answer | Where `agentory/` lives | What it gives up |
|---|---|---|
| shared, records only (the default) | `<repo>/agentory/`, committed | the pull-request checks, until you add them |
| shared, with pull-request checks | `<repo>/agentory/`, committed, and `.github/workflows/hygiene.yml` | nothing |
| local | `$(git rev-parse --git-common-dir)/agentory/`, under the git directory | CI, and every other machine and re-clone, which starts empty |

In local mode no pull-request check reads the records, so
the step of `agents/inspector.md` whose lead is **Read the gate's record.**
and the orchestrator's guidance alone hold the
four rows of `skills/core/SKILL.md` *Judgment is not licence to skip a
party*, and that is a limit.

Local mode fits a repository whose tree must not carry this plugin's files,
such as a company repository or a contribution to someone else's project.
`docs/layout/one-root-by-lifetime.md` *Shared or local* gives the whole
trade-off.

Where your repository already has an `agentory/` of its own, such as a Python
package, the plugin leaves it alone, and only local is offered.

**Switching is one command.** It moves the root and stages the move, and you
commit it.

```bash
agentic mode            # where the root is, and whether agentory/config.json agrees
agentic mode local      # move the root out of the tree
agentic mode shared     # move the root into the tree
agentic mode --check    # write nothing; exit non-zero when the two disagree
```

Going to shared puts the records into the history for good. The way back
before that commit is `skills/config/SKILL.md` *Before switching to shared,
say what cannot be undone*. The two moves by hand are in your root's own
`agentory/README.md`, which first setup writes from
`templates/setup/agentory-README.md`.

The pull-request checks are a command of their own:

```bash
agentic pr-checks           # whether .github/workflows/hygiene.yml is this plugin's
agentic pr-checks install   # write it, pinned to the release you run, and stage it
agentic pr-checks remove    # take out the file this plugin wrote
```

A workflow left behind after a move to local stays in the tree, and
`docs/layout/one-root-by-lifetime.md` *Shared or local* says which pin passes
there and how to move one that fails.

Local records reach another machine only as a copy you carry:

```bash
agentic export              # write the root to agentory-<repo>-<date>.zip beside the clone
agentic import <the zip>    # take a copy in, overwriting nothing
```

Where a file already stands with other bytes, the incoming copy lands beside
it, as `follow-up.incoming.md` beside `follow-up.md`, and the import lists
it. An import refuses, and writes nothing, where it cannot tell that the zip
came from this repository, and `agentic import --help` names the flag for each
case. `docs/layout/one-root-by-lifetime.md` *Shared or local* says why a
copy is not a sync.

## How it works

Every agent, and every session in a repository with an `agentory/` root, opens
with the core, `skills/core/SKILL.md`, the values every party judges by. The rest
loads at the step that needs it, as a skill, or runs outside the model's
context, as an `agentic` command or a pull request's check.
[A study of context files](https://arxiv.org/abs/2602.11988) found that they
generally do not improve task success, and that they add over 20% to the
cost of inference.

### The parties

| Who / what | Follows | What it is |
|---|---|---|
| **framer** (subagent) | `core`, `agent-contract` | Writes the work item's design, plan and questions before anybody builds, and writes no code ([`agents/framer.md`](agents/framer.md)) |
| **crafter** (subagent) | `core`, `agent-contract` | Builds one phase against the frame, or runs one fix pass over a review round ([`agents/crafter.md`](agents/crafter.md)) |
| **proofer** (subagent) | `core`, `agent-contract` | Reviews the committed diff, against the issue and the code first and against the frame second, and writes a round record for each round ([`agents/proofer.md`](agents/proofer.md)) |
| **tracer** (subagent) | `core`, `agent-contract` | Records what an original codebase does, as facts with coordinates and no verdicts, in a repository that declares `agentory/parity.json` ([`agents/tracer.md`](agents/tracer.md)) |
| **inspector** (subagent, Opus) | `core`, `agent-contract` | Reads the change against the issue and the tree beside the broad gate, and the gate's record before its verdict, or with no gate beside it where `Test runner` names a CI check, and writes the verdict, `inspection.md` ([`agents/inspector.md`](agents/inspector.md)) |
| Skills | — | The skills an agent holds from its first call are in the column to the left. These a session loads on its own when the work calls for them, and an agent opens each at the step that names it: `code-review`, `commit-pr-convention`, `implement`, `legacy-parity`, `settle`, `verify`, `writing-style`. The rest you invoke by name, under *Commands* |
| Core | — | `skills/core/SKILL.md`. Every agent preloads it, and the plugin's `SessionStart` hook prints it into each session in a repository with an `agentory/` root, except one whose environment holds Owlery's `OWLERY_CHAIN`, so nothing is written into your `CLAUDE.md`. It sets no response language |

### What an agent holds

Each agent's definition names the tools the agent holds, in its `tools:`
list: the shell, reading, writing, editing and searching files, editing
notebooks, the tools that watch and stop a background run, `ToolSearch`,
`WebFetch` and `WebSearch`. An agent
holds no other tool of your session. The MCP servers and connectors your
session loads stay the session's, so their tool names do not ride on every
call an agent makes. An agent spawns no other agent and loads no skill
through `Skill`: it opens each skill's file at the step that names it.

A ticket in an outside tracker reaches an agent through your session. The
session reads it with its own connector and hands the agent what the agent
needs, in the spawn prompt or in a file the prompt names.

To open one MCP server to one agent, register the server under the name
`agentic-<name>`, where `<name>` is `crafter`, `framer`, `proofer`,
`inspector` or `tracer`. Any MCP configuration your session loads will do:
the repository's `.mcp.json`, `claude mcp add` with `--scope project`,
`--scope local` or `--scope user`, or `--mcp-config`. Each definition's list
ends with the entry `mcp__agentic-<name>__*`, so that agent holds every tool
of the server, deferred until it searches for one, and no other agent of the
plugin holds them. Your session holds them as it holds every server it loads,
and Claude Code asks each person once to approve a server that `.mcp.json`
names. Where no server has the name, the entry resolves to nothing and costs
nothing.

### The review chain

A finding round's proofer starts cold. It is a fresh subagent, so the
conversation that built the change never reaches it: it reads the diff, the
work item's records whole (the frame, `gaps.md` and `changelog.md` among
them) and the earlier round records. A verifying round resumes the proofer
whose round it answers while that agent's context is small, and the resumed
proofer reaches each verdict again at the new target
(`skills/code-review/orchestration.md`). Each round writes `trail/rounds/round-N.md`, and the
crafter closes each finding as fixed, rejected with its grounds, or deferred
to a named home. The run ends with a verifying round, which reads the last
fixes and the work item's records again, unless those fixes touched the
records alone or are small by count, and the inspector reads them instead
(`skills/code-review/orchestration.md` *Orchestrator: the run ends with a
verifying round*). A `should` with a small fix is fixed in the
run, and the inspector reads that fix, or the verifying round of an open `must`
beside it; every other `should` goes to an issue, so no round stands only to
read a `should`'s fix.

After the rounds, the session runs the broad gate once: the full suite, lint
and typecheck, at the pull request's head commit or at one that only the work
item's records follow. No agent runs it,
because a full run taken mid-review is spent by the next fix
(`docs/running/the-broad-gate.md`). Where `Test runner` names a CI check, that
check is the broad gate and no session runs it. The inspector reads the gate's
record and the change against the issue, and writes `cleared`, `withheld` with
what the tree contradicts, or `undecided` with a question for you. The pull
request opens once the work item is cleared. Its body is a report of the
result, written after that verdict and read by no inspection: `pr.md`, the
records' own text, a link to each screenshot the work item committed and, for
a work item with review rounds, the drawing of its ended steps, with the
inspection mark where the `Pull request inspection mark` key reads `yes`. Where
the two language keys name different languages, the body opens with
`pr.<lang>.md`, written in the pull request language. Where the pull-request checks are
installed, they fail a ready pull request that lacks a cleared inspection at
its head commit, whose last fixes no round read, or whose body is not what
`agentic pr-body` composes at that commit (`skills/core/SKILL.md` *Judgment is
not licence to skip a party*). **The chain ends at a pull request, and a
merge comes after it: yours, or the run's into a release branch where you
delegated it.**

### Where the records live

The records live in the repository, not in the session, so the next session
starts from them. `agentory/`, the folder *Shared or local* above places, holds
what outlives a work item, such as `agentory/config.json`, and each work item
whole under `agentory/threads/<id>/`: its
routing answer, its frame, the trail of its phases and rounds, its closing
memo and its inspection. `docs/layout/the-record-layout.md` *agentory/* and
*agentory/threads/<work-item-id>/* name every file. How a work item's design
relates to the policy documents your repository keeps under `docs/` is
`skills/implement/SKILL.md` *Document layout*.

A rule a policy document states ends with a `check:` line naming the test
that holds it, and `agentic rules --check` exits non-zero on a target that does
not exist.

### Migrations

A repository that ports behaviour from an existing codebase declares
`agentory/parity.json`, naming the original and its baseline commit. Each
judgment then weighs the policy, the original and the new code, and the
original's behaviour is kept where the policy says nothing. The tracer
fetches the original's facts. The frame lists what the original sends from
each entry point the work ports, and the review walks from the original to
the port, so an item the original sends and the port leaves out is a
finding even where the design never named it. Your session asks about it
once, the first time it sets up a repository, and `/agentic:parity-setup`
decides it later.
Your checkout path of the original stays out of the committed file, in
`~/.claude/agentic/parity-paths.json`. `skills/legacy-parity/SKILL.md` is the
method.

## What runs on your machine

What runs on your machine is an `agentic` command you or the session starts,
and the plugin's hooks, which Claude Code runs at its own events.

**The plugin registers its hooks in `hooks/hooks.json`, and none writes into
your settings.**

- **`SessionStart`**, at a session's start and again after `/clear` or a
  compaction, runs `hooks/core-start.py`. Where the session's repository
  holds an `agentory/` root, it prints `skills/core/SKILL.md` into the session's
  context, under one line naming the plugin's version and above one line
  naming where work starts. Where the plugin's root is long enough that the
  output would pass the harness's limit on a hook's output, it prints one
  line naming the core's file for the session to open, above the same line
  naming where work starts. Anywhere else it prints nothing, and so it does
  in a session whose environment holds a non-empty `OWLERY_CHAIN`, the
  variable Owlery's desktop app sets in a pane that carries its Owl Chain
  (#1691).
- **`Stop`**, at the end of each turn of the main session, runs
  `stamp.py --stop`, which draws each stamp waiting in the clone the
  session works in, once, and says nothing where none waits.
- **`Stop`**, at the end of each turn of the main session, also runs
  `hooks/wait-for-spawned-agents.py`. It reads the turn's list of
  background tasks and the `CLAUDE_CODE_SESSION_ATTENDED` variable Claude
  Code sets. Where that variable reads `0`, which says nobody attends the
  session, as under `claude -p`, one of the plugin's agents is listed as
  running, and the repository holds an `agentory/` root, it refuses the end
  of the turn, so the session waits for the agent's hand-back instead of
  exiting and losing the agent (`docs/running/the-run.md` *The handoff*).
  It writes nothing, and a session a person attends is never refused.
  Anywhere else it prints nothing.
- **`PreToolUse`**, before each `AskUserQuestion` call, runs
  `hooks/ask-under-automation.py`. It reads the `routing.md` of the work
  item on the branch the session's own worktree has checked out. Where that
  file's `Automation` row does not read `no`, an absent row among them, and
  the work item's `inspection.md` does not read cleared at HEAD, which would
  say its run has ended, it refuses that one call unless each of its
  questions holds `No default:` and a reason on the same line. It reads
  another worktree of the clone only for a session that has spawned one of
  the plugin's agents (the next entry), and there only a work item whose
  `routing.md` holds the line `Answered <date> by the orchestrator, before
  the first edit.` once, whose `Automation` row does not read `no` and
  whose `inspection.md` does not read cleared at that worktree's HEAD. A
  call made where the checked-out work item reads `no` is refused on
  neither reading. A refusal tells the session the rule the run keeps
  (`docs/running/the-run.md` *The run*) and what lets the call through. It
  never ends a turn: the session reads the refusal and goes on. Anywhere
  else it prints nothing.
- **`PreToolUse`**, before each `Agent` call, runs
  `hooks/spawn-marks-orchestrator.py`. Where the main session spawns one of
  the plugin's agents in a repository that holds an `agentory/` root, it
  writes an empty file named for the session under
  `<git-common-dir>/agentic-session-marks/`, which the hook above reads by
  its presence. It prints nothing and refuses nothing.
- **`PostToolUse`**, after each `Edit` call of the session or a subagent,
  runs `hooks/edit-leaves-copies.py`. Where the edited file is a work
  item's record under an `agentory/` root, outside its `trail/` and other than
  its `inspection.md`, it looks for the words the edit replaced in the work
  item's such records, the edited one among them, and names each place
  that still holds them, with its line, to whoever made the edit, who
  decides whether that place states the same fact. It refuses nothing.
  Anywhere else, and where it finds no such place, it prints nothing.

Each command is `python3 "<script>" || py -3 "<script>" || exit 0`, with
the script under the plugin's own directory, so an update moves every hook
with it. The closing `exit 0` makes each command exit 0 whatever happens,
so no hook ends a turn: the `PreToolUse` hook refuses one call, after which
the session goes on, and the second `Stop` hook keeps an unattended turn
going through the refusal it prints.

No session stops another from switching the branch of a working tree it is
using, so give each concurrent session its own worktree.

The agents run their commands through Claude Code's Bash tool, under your
permission settings. A command line Claude Code's parser cannot read is held
for you to approve, and the run waits until you answer, so every agent
writes plain POSIX syntax that bash and zsh read the same way
(`skills/agent-contract/SKILL.md` rule 21). An agent keeps its scratch
files in a directory of its own under `<scratchpad>/<work-item-id>/`, and
the crafter keeps one for each phase and each fix pass. No agent removes its
directory or the session's scratchpad. The orchestrator removes the work
item's directory once the pull request is open, and again after each later
repair of it.

No hook sends your code, your paths or your prompts anywhere: what the
`SessionStart` hook prints, the reason the `PreToolUse` hook refuses a call
with, and the places the `PostToolUse` hook names, go into the session's
own context, as a file the session opens does. These side effects are
worth stating outright: the inspector's `agentic stamp --inspection`, run once on
an `inspection.md` reading `cleared`, writes the stamp's values under
`<git-common-dir>/agentic-stamp/`, which the stamp's hook renames once
drawn and nothing prunes, and a `cleared` refused because its audited commit
is not on the work item's branch leaves an empty file under
`<git-common-dir>/agentic-stamp-refused/`, in either mode, which nothing
prunes either. The `Agent` hook leaves one empty file for each session that
spawned one of the plugin's agents, under
`<git-common-dir>/agentic-session-marks/`, which nothing prunes either and
which holds no code, no path and no prompt.

No hook reaches a network. The places below do: each is a command or a
step of the AICD process, so it runs when you or the session starts
it, or, in the last row, in your CI on a pull request.

| What | Reaches | Sends | When |
|---|---|---|---|
| `/agentic:update` ([`skills/update/SKILL.md`](skills/update/SKILL.md)) | GitHub | `claude plugin marketplace update` pulls the marketplace's clone of this repository, and `claude plugin update` installs from that clone. Then one `curl`, with no token, reads the list of releases from GitHub's public API for the repository the clone came from | when you run the command |
| `agentic cost --post` ([`docs/running/measuring-a-run.md`](docs/running/measuring-a-run.md)) | your repository's pull requests and issues, through your `gh` login | with `--work-item`, `gh pr list` for the pull requests of the branch the work item's `routing.md` names, then one `gh pr comment` on the newest open one, else the newest merged, else the newest closed. With `--label`, `gh issue list` for the issues carrying that label, then one `gh issue comment` on the one open issue with it. The comment opens with the line `<!-- agentic-cost-reading -->` and holds the orchestrator's sentence and the agent's numbers, and names each transcript the numbers were read from by its file name, never by its path. With `--work-item`, it also names the work item's directory and branch, and the directory of each other work item a segment's spawn prompt also names, read from the records directory and from every local branch, pushed or not. It holds no command text: its slowest calls are listed by seconds and family alone. With `--work-item`, posting or not, it first reads every comment of that pull request or issue with `gh api --paginate`. It never opens an issue, and with neither `--work-item` nor `--label` it posts nowhere and is refused | with `--work-item`, when a work item's run ends, where the orchestrator runs it, and again at a release, before the release pull request merges, for each work item it ships; and whenever you type it. Nothing is posted where the branch has no pull request, where no issue of your repository has ever carried the label, or where `gh` is missing |
| `chain_check.py` run without `--inspecting`, as the orchestrator's and the proofer's `--worktree` reads run it ([`skills/code-review/scripts/chain_check.py`](skills/code-review/scripts/chain_check.py)) | your repository's pull request, through your `gh` login | `gh pr view --json isDraft`, to learn whether the branch's pull request is a draft. `agentic gate` runs the check with `--inspecting`, which reads no pull request's state and asks `gh` nothing | each such run outside GitHub Actions, where `gh` is on the PATH |
| `agentic settle` ([`skills/settle/SKILL.md`](skills/settle/SKILL.md)) | your repository's releases and pull requests, through your `gh` login | `gh api --paginate` of the repository's releases. In local mode, also `gh pr list --head <branch> --state merged`, once per branch | the releases, when a released work item's directory holds a changelog and is about to be removed, to find its release note. The pull requests in local mode, to learn which branches merged |
| the AICD process's own steps ([`skills/code-review/orchestration.md`](skills/code-review/orchestration.md), [`skills/code-review/gate-to-pull-request.md`](skills/code-review/gate-to-pull-request.md)) | your repository, through your `git` and your `gh` login | reads the issue with its comments, and the latest release note. Pushes the work item's branch, opens the pull request with `gh pr create`, rewrites its body, reads its state and checks, and may start a GitHub Actions workflow run. Where you delegated the merge into a release branch, `agentic pr-merge` reads the repository's default branch and GitHub's compare of the base with the head, and squash-merges the pull request into that branch with `gh pr merge`. Lists recent pull requests before a commit, and beside the two language questions. At a settle, may open an issue for a measurement | the issue is read in every run. The push and the pull request happen only where the routing answers that a pull request opens, and the merge only where the work item's `routing.md` reads `Merge` `the orchestrator` |
| the pull-request checks `agentic pr-checks install` writes (`.github/workflows/hygiene.yml`) | GitHub, from your CI runner | `git clone --depth 1` of this plugin's repository, at the release the file was written against, and a second one at the release the work item's gate record names where it names another | on each pull request, in a repository that installed the checks |

The plugin's hooks are the only things on your machine that run without you or
the session starting them. Each row above that goes through your own `gh`
login reaches the repository you work in and no other. The AICD
process's steps push your branch, with its code, and the pull request's text
there, because that is what they are for.

## Commands

These you run. The `agentic` commands are on the
PATH of Claude Code's Bash tool while the plugin is enabled, so you type one
after `!` in a session, or ask the session to run it.

| Command | Does |
|---|---|
| `agentic deferrals . [--kind all]` | names each CI file and hook line a runner word matches for the check an `unverified` row defers, and exits 0 whatever it matched; whether anything runs the check is read in the CI files themselves (`skills/verify/SKILL.md` *The answerer has to exist*) |
| `agentic unverified .` | lists the rows the `unverified` labels left open, in which work item, and who was named to answer each (`docs/checks/the-unverified-record.md`) |
| `agentic cost --latest` | says where a session's minutes went, from its transcript (`skills/verify/SKILL.md` *The cost of a run that repeats*) |
| `agentic cost --segments <transcript>` | gives one row per segment of a run, and one per slice of a resumed agent's transcript, read from that agent's own transcript (`docs/running/measuring-a-run.md`) |
| `agentic cost --work-item <dir>` | gives one row per segment of a work item that no comment on its pull request names, found by its spawn prompt naming the work item's directory or branch; with `--post --says <file>` it posts them (`skills/verify/orchestration.md` *Measure the run, and feed the flow log*) |
| `agentic settle [--apply]` | lists the sections of the policy documents the released work items' commits changed, by section and in merge order, and with `--apply` removes the settled directories (`skills/settle/SKILL.md` *The settling session's procedure*) |
| `agentic fold [--ceiling <n>]` | checks that each policy document is short enough to read whole and that its index names it, against the `Document token ceiling` and `Policy root` keys of `agentory/config.json` (`templates/setup/config.md` *The fold's values*) |
| `agentic rules <doc>` · `agentic rules --check` | prints a document's sections with the tests their `check:` lines name, or exits non-zero naming each line whose target is gone (`skills/settle/rule-changes.md` *A rule has one shape*) |
| `agentic pact [ROOT]` | checks, in the repository that holds a pact, that every repository signed to it still agrees with it (`docs/layout/the-pact.md`) |
| `agentic payload [--json] [--agent <name>] [--root <dir>]` | measures what a session's and each agent's startup context is made of, in bytes, with the tokens estimated from the bytes (`skills/verify/scripts/payload_meter.py`) |
| `agentic path [--mermaid] [<item>]` | draws the path a work item's run has taken from its records, so you read how far a run has got, which questions came up, what was chosen and what each step did without asking the session: a step for each of routing, frame, phases, rounds, fixes, each run of the gate and each inspection, standing in the order of the commits their records name, and a step for each question of `frame/questions.md`, each judgment of the run and each commit that changed `frame/design.md` or `frame/grounding.md`, standing right after the step whose commit it followed in the work item's git history, so a repair an inspection asked for stands after that inspection. A run of the gate and an inspection carry their own number, as `gate 1` and `inspection 2`, and every other step is numbered from 1 in the drawing's order, so a step of the pull request body's drawing carries the number this command gives it. The flowchart holds each step's number and kind, and a list under it holds one short line for each step, taken from what the record's writer wrote and never cut from longer text: the routing answers joined on one line, the design's title, each question by its `Summary` cell and the option its `Status` names in bold, or `open`, each judgment, each phase's `Delivers` cell, each round by its count of findings for each severity, each fix by the numbers of its findings under each close's word with the home of a deferral, a withheld inspection's reason, and, in place of the subject of each commit that changed `frame/design.md` or `frame/grounding.md`, the headings of the frame's files under which it changed a line that is not blank. It puts no commit hash and no count into the drawing, and copies no close's `answer:` line, where a fix pass names its commits; a hash an author wrote into other copied text stays in that text. The flowchart adds the answer each round and inspection gave and an edge back for each `regression:`, `reopens:` and `recurs:` line. Where the checked-out history is not the work item's own, as on a branch that holds its squash merge, the steps stand in the order of their kinds, the questions and the judgments are listed after them and stderr says so. `--mermaid` prints the flowchart as a fenced Mermaid block in place of text, drawn in lanes, one for the person and the orchestrator, one for the parties that build and one for the parties that check, each drawn only where it holds a step, with a decision's pass and refusal in two colours, with each character of a question's number or an edge's label that is no letter, digit or space written as an entity code, and the same list under it. It writes nothing and exits 0 whatever it read. It does not draw a decision that stands only in prose, such as which party a `regression:` was routed to, whether the rounds ended, a fold that changes no line of `frame/design.md` or `frame/grounding.md`, or the grounds of a judgment (`skills/code-review/scripts/run_path.py`) |
| `/agentic:parity-setup` | declares that this repository ports from another codebase (`skills/parity-setup/SKILL.md`) |
| `/agentic:config` | shows every key of `agentory/config.json`, which holds what this repository decided for itself, such as its two languages, where its records live and the command its broad gate runs, and changes any of it (`skills/config/SKILL.md`) |
| `/agentic:update` | takes the newest release and names what is in it (`skills/update/SKILL.md`) |

## Limits

- **Nothing refuses a session that declares nothing.** A session that never
  opened `skills/implement/orchestration.md` edits and commits as it would
  without the plugin,
  and a commit you make yourself in a terminal runs none of this plugin's
  code. The pull request's check judges a declared work item
  ([`docs/checks/the-routing-check.md`](docs/checks/the-routing-check.md)).
- **`agentic rules --check` proves that a named test exists, not that it asserts
  the rule.** It reads no rule without a `check:` line. In a policy document
  such a rule is held by review alone. The agent definitions and the contract
  carry no line at all, so the command reads none of their rules: a rule there
  is held by the cases that read it where any do, and by review alone where
  none does (`skills/settle/rule-changes.md` *A rule has one shape*).
- **Nothing refuses a merge typed outside `agentic pr-merge`.** The command
  refuses a pull request into `main`, one whose checks or inspection do not
  hold, and one you did not delegate. For the pull request that moves the
  version alone it reads the checks and the release's delegation and no
  inspection. A session that types `gh pr merge` itself is held by the rule in
  [`docs/running/the-run.md`](docs/running/the-run.md) *The run* alone.
- **"Broad and once" is a rule the agents follow, not a gate.** Nothing stops
  a session from running the full suite mid-round. `trail/gate.md` makes a
  repeat visible, and the proofer audits the crafter's labels.
- **An `original:` line says that someone compared, not that they compared
  well.** The pull-request check reads that a comparison was recorded, and
  a line written where nobody compared reads the same.
- **Windows was run on real hardware once.** The suite passes on a native
  Windows 11 tree, on a Korean cp949 console, with no `PYTHONUTF8=1`. The
  plugin's hooks have not run on Windows, and neither has their `py -3`
  fallback.
- **The behaviour evals run on the owner's account, not in CI.**
  `evals/behaviour/` holds the cases of a smoke run, through
  `claude plugin eval`, that catches a rewrite of an agent's definition
  breaking the shape of its output. CI checks their shape.

## Contributing

**Base your pull request on `release/next`, not on `main`.**
Work collects on that one release branch, and `main` moves once per release.
A contribution aimed at `main` that touches what the plugin ships is refused
by CI for leaving the version alone.

A change to a gate carries a higher bar than the rest of the tree, because a
gate decides whether someone's pull request or run goes ahead: a test seen
failing before the fix, a stated failure direction, a count of the questions
it puts to a person, honesty about the platforms you could not test, and the
existing mechanism it removes, or why none can go.
[CONTRIBUTING.md](./CONTRIBUTING.md) *What a change to
a gate must carry* is the whole of it, and *Opening a pull request* holds the
rest, including what a contribution is not asked for: none of the
AICD process this repository runs on itself applies to one.

## Language policy

Functional files (skills, agents, scripts) are English only, because they
load into the model's context and a translated copy would drift. Korean is
for documents people read, such as `README.ko.md`. The writing-style skill
is the one exception: it carries a section of prose rules for each language,
and the two are independent norms, not translations. The language Claude
answers you in follows your own `CLAUDE.md`. The language of the commits,
pull requests and records the AICD process writes in your repository
is that repository's own: the two language keys of `agentory/config.json`.

## License

MIT

The AICD name, its former name IADD, the owl emblem and its seal drawings are
not under the MIT License; [TRADEMARKS.md](TRADEMARKS.md) says what they are under.
