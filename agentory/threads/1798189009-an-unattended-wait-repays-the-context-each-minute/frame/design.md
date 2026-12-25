# Design: an unattended session waits for its agents without repaying its context each minute (#2148)

The tree as read at `6b2388334`.

## Scope

An *unattended session* is one where `CLAUDE_CODE_SESSION_ATTENDED` reads `0`, in the orchestrator's shell and in a hook's environment alike. A *foreground call* is an `Agent` call with `run_in_background` set to `false`: it returns at the agent's hand-back. An agent runs *in the background* where its spawn left that field out or set it to `true`, or where `SendMessage` resumed it.

In:

1. **An unattended orchestrator spawns each of the plugin's agents in a foreground call** (H1): the framer, the crafter, the proofer and the inspector. The exception is a spawn during which the run has a step of its own to take, such as another work item's; that agent runs in the background. The gate's run is no such step. The rule stands in `docs/running/the-run.md` *The handoff*. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* sends the orchestrator to it in a paragraph of its own, directly after the one opening **Each spawn runs on the model the agent set states for its agent**.
2. **For an agent that still runs in the background, the hook's refusal gives one wait that ends at the hand-back** (H2, H3), in `hooks/wait-for-spawned-agents.py`, in place of the wait of a minute at most. A resumed agent is the usual case, since a resume has no foreground form.
3. **`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* says the same, and says what a failed gate does there** (H4).
4. **The texts that tell a person what the hook reads** name the agents' transcripts: `README.md` *What runs on your machine*, `README.ko.md` *내 컴퓨터에서 도는 것*, and the hooks' item of `SECURITY.md`.
5. **The cases** that hold S1 to S9, S11, S12 and S13, and the policy documents of `## Rule changes`.

Out:

- **An attended session.** The hook refuses it nothing today, and the person there reads the hand-back when it arrives.
- **Whether a later round, fix pass or inspection resumes its agent.** `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* keeps that rule. Item 2 covers the wait it causes.
- **`agents/inspector.md`.** Its step 5 already waits for the gate's end and hands back with nothing written where the gate recorded no run, which is what S7 needs.
- **A new hook, a new command and a file that marks an agent's end.** `frame/grounding.md` *Alternatives dropped* gives the reasons.
- **The orchestrator's own waits on a test run or on CI.** `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* already gives them one bounded call.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a foreground spawn | Given an unattended session, when the orchestrator spawns an agent of the plugin and has no other step to take, then the call is a foreground call, and the orchestrator makes no model call between the spawn and the hand-back | cases that read the rule in the three texts of *Scope* items 1 and 3; the orchestrator's headless run |
| S2 a background agent | Given an unattended session whose agent runs in the background with a readable transcript, when the orchestrator tries to end its turn, then the refusal holds the command of H3 and the timeout to give the call, and no wait of a minute | a case of the hook |
| S3 the wait ends at the hand-back | Given the command of S2 running, when the agent hands back, then the command ends at its next look, at most 5 seconds later | a case that takes the command from the hook's output, runs it, and adds a hand-back line to the transcript meanwhile; the orchestrator's headless run |
| S4 a resumed agent | Given a transcript that holds an earlier hand-back and, after it, the `user` record a resume writes, when the command runs, then the earlier hand-back does not end it | the same case, with those two lines in the transcript |
| S5 several agents | Given two of the plugin's agents running, then the one command watches both transcripts and ends at the first hand-back | a case of the hook |
| S6 no readable transcript | Given a payload with no `transcript_path`, as another build of Claude Code may send, or a running agent whose transcript is missing or cannot be read, then the refusal holds no command and asks for a wait of a minute at most, as today. The same holds where only one of several agents has no readable transcript | cases of the hook |
| S7 a gate that fails beside the inspector | Given an unattended session, when the gate fails while the inspector runs, then the orchestrator does not stop the inspector. The inspector hands back with nothing written, and the orchestrator then reads `gate.exit` and takes the path of a failed gate | a case that reads the paragraph of `skills/code-review/gate-to-pull-request.md` |
| S8 an agent that ends with no hand-back | Given a background agent that is stopped or fails, then the command ends at its bound of 540 seconds, and the next try to end the turn passes, since the agent is no longer listed as running | a case that reads the bound in the command, and the present case of a list with no running agent |
| S9 an attended session | Given `CLAUDE_CODE_SESSION_ATTENDED` absent or not `0`, then the hook prints nothing, as today | the present cases |
| S10 the next unattended run | Given an unattended run of a whole work item on a release that holds this work, when its session's transcript is read, then there are 0 polling turns at each foreground spawn, and at each background agent at most two for each 540 seconds it ran, begun or full, and one more. A *polling turn* is a model call of the orchestrator between a spawn or resume and that agent's hand-back that only waits or tries to end the turn | the reading of `frame/plan.md` *Phases*, taken after the release |
| S11 a hand-back that lands before the hook counts | Given a payload that still lists an agent as running, and a transcript whose last hand-back line has no `user` record after it, when the orchestrator runs the refusal's command, then the command ends at its first look, with no sleep, since that hand-back is not counted as an earlier one. The same holds where the transcript holds an earlier hand-back that a resume followed | a case that runs the command from the hook's output over each of the two transcripts, with nothing added meanwhile, and gives the run a limit below one sleep of 5 seconds |
| S12 an agent that has read the hook's file | Given a running agent whose last `user` record holds the text of `hooks/wait-for-spawned-agents.py` or of its case module, when the orchestrator runs the refusal's command, then the command does not end before the agent's own hand-back | a case of the hook, whose hand-back line has the form of `frame/grounding.md` F16 |
| S13 a command a model copies | Given a refusal whose agents' transcripts are readable, then its command holds no backslash where no transcript's path holds one, and the command ends the wait at a hand-back line of the form of `frame/grounding.md` F16 | a case of the hook, and the wait of S1 to S4 on the real path, which ends at the hand-back |

## User flow

The work changes no flow a user follows: it changes how an unattended session waits.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The `Agent` call of an unattended orchestrator carries `run_in_background: false`, with the exception *Scope* item 1 gives. The orchestrator reads which kind of session it is in with `echo "$CLAUDE_CODE_SESSION_ATTENDED"`, where `0` means unattended | the orchestrator, from the three texts; Claude Code, which returns the call at the hand-back |
| H2 | The hook reads what it reads today, and two things more: the payload's `transcript_path`, and the transcript of each running agent it names. That transcript is `<transcript_path without its .jsonl>/subagents/agent-<id>.jsonl`, with `<id>` the entry's `id`. A hand-back line there is one the basic regular expression `:[^ ][^ ]Report delivered to your caller` matches: the text Claude Code writes when an agent's `SubagentHandback` call succeeds, with the colon and the two characters, a backslash and a quotation mark, that stand before it in the transcript. The expression holds neither character, since a model that copies the command can drop a backslash (S13, `frame/grounding.md` F17). The hook's count and the wait's `grep` read the same expression. The hook's own file and its case module, read by an agent, stand there in other forms, so neither makes such a line (S12, `frame/grounding.md` F16). A text that holds the phrase with a colon and any two characters other than a space before it, as the transcript writes them, does make one, a colon and a plain quotation mark among them: `frame/grounding.md` and `trail/rounds/round-1.md` of this work item hold it, and an agent whose last `user` record is a read of one ends the waits at once until its next `user` record. That limit is accepted, since no file a user's repository holds has that text. The hook counts the earlier hand-backs: the hand-back lines after which a later line of the file is a JSON object whose `type` is `user`. A resume writes such a line, and none follows the last hand-back of an agent that has ended (S4, S11). A line that does not parse is no such object. A `transcript_path` that is no string or does not end in `.jsonl`, an `id` that is no string or holds a path separator, and a file that cannot be read each make that transcript unreadable (S6). When and whom it refuses, that it writes nothing and that it exits 0 on every path do not change | Claude Code; the person who reads the texts of *Scope* item 4 |
| H3 | The refusal's `reason`. With `<agents>` as today, where every named agent's transcript is readable it reads: "Nobody attends this session (Claude Code reports CLAUDE_CODE_SESSION_ATTENDED=0), and its print mode stops a background agent still running some time after the last turn ends, then exits. These agents of the plugin still run: `<agents>`. Do not end the turn yet: wait inside it with this one foreground Bash call, its timeout set to 600000: `<command>` It ends when one of these agents hands back, or after 540 seconds. Then act on the hand-back you received, or, where none came, try to end the turn again. Stop an agent whose transcript has not moved for 30 minutes, as docs/running/the-run.md *The handoff* says. Spawn the plugin's next agent with run_in_background set to false, unless the run has a step of its own to take while it runs: that call returns at the hand-back and needs no wait." `<command>` is `i=0; until <test> \|\| [ "$i" -ge 540 ]; do sleep 5; i=$((i+5)); done`. `<test>` is, for each agent, `[ "$(grep -c ':[^ ][^ ]Report delivered to your caller' <transcript> 2>/dev/null)" -gt <count> ]`, joined by ` \|\| ` (each `\|` here is this table's escape for one bar), with `<transcript>` quoted for a POSIX shell and `<count>` the count of H2. Where a transcript is not readable, the two sentences from "wait inside it with this one" to "after 540 seconds." give way to "wait inside it with one short foreground command, a minute at most." and the rest is the same | the orchestrator |
| H4 | `skills/code-review/gate-to-pull-request.md` gains two statements. In the paragraph opening **Run `agentic pr-body <item> --records` on the working tree**, after the sentence on the spawn once `gate.pid` stands: where nobody attends the session, the inspector's spawn is a foreground call and a resumed inspector is waited for with the call the `Stop` hook gives, both as `docs/running/the-run.md` *The handoff* states, and no call of the orchestrator waits on the gate meanwhile. In the paragraph opening **On the broad run's exit 1 spawn nothing more.**, before the sentence opening "Where a failing file reads `new?`": where nobody attends the session, the orchestrator stops no inspector, on exit 1 or on exit 2, reads `gate.exit` once the inspector has handed back, and then goes on as this section gives for that exit | the orchestrator |

## Rule changes

| Rule | Document |
|---|---|
| Where nobody attends the session, the orchestrator spawns each of the plugin's agents in a foreground call, unless the run has a step of its own to take while the agent runs, since each poll of a background agent pays for the orchestrator's whole context again (#2148) | `docs/running/the-run.md`, the heading *The handoff*, a paragraph of its own before the one opening **Where nobody attends the session, the orchestrator ends no turn** |
| Where one of the plugin's agents runs in the background of an unattended session, the orchestrator tries to end its turn, and waits with the one foreground call the `Stop` hook's refusal gives, which ends at the hand-back or after 540 seconds; where the hook cannot read the agent's transcript it waits a minute at most, as before (#2148) | `docs/running/the-run.md`, the heading *The handoff*, in place of the sentence on the wait of a minute in the paragraph opening **Where nobody attends the session, the orchestrator ends no turn** |
| The reading of a running agent's transcript at least every 30 minutes holds for an agent in the background; a foreground call leaves the orchestrator no turn to read it in, and Claude Code's own stall timeout for subagents ends an agent that stalls | `docs/running/the-run.md`, the heading *The handoff*, in the paragraph opening **While an agent runs, the orchestrator reads the age of its transcript** |
| The `Stop` hook also reads the payload's `transcript_path` and, in each running agent's transcript, how many hand-backs the agent has gone on after, and asks for a wait of a minute at most where it cannot read one | `docs/running/what-a-script-gates.md`, the heading *The checks*, the row of `hooks/wait-for-spawned-agents.py` |

## Statements of a rewritten fact

### R1 How long an unattended orchestrator waits, and how

*Scope* items 1 to 3; H3; the first two rows of `## Rule changes`.

```
git grep -n -i -e 'a minute at most' -e 'between its calls' -e 'between calls, and' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `docs/running/the-run.md` *The handoff*, "The orchestrator waits with one foreground command of a minute at most" | rewritten |
| `hooks/wait-for-spawned-agents.py`, the refusal's "wait inside it with one short foreground command, a minute at most, then try to end the turn again; each agent's hand-back reaches you between calls" | rewritten as H3 gives it |
| `tests/hooks/test_wait_for_spawned_agents.py`, the case on the refusal, "The wait is short, so a hand-back is taken soon after it arrives", with the assertion under it | rewritten: the case's payload names no transcript, so its assertion holds S6, and the comment says so |

### R2 What the hook reads

H2; the last row of `## Rule changes`.

```
git grep -n -i -e 'background_tasks' -e 'background tasks' -e '백그라운드 작업' -e 'reads exactly these' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `hooks/wait-for-spawned-agents.py`, the docstring's "The hook reads exactly these and nothing else" | rewritten |
| `README.md` *What runs on your machine*, "It reads the turn's list of background tasks and the `CLAUDE_CODE_SESSION_ATTENDED` variable" | rewritten |
| `README.ko.md`, the same item, "그 턴의 백그라운드 작업 목록과" | rewritten |
| `SECURITY.md`, "which reads the turn's background tasks and refuses the end of a turn only where" | rewritten |
| `docs/running/what-a-script-gates.md` *The checks*, the hook's row, "the payload's `hook_event_name`, `agent_id`, `cwd` and `background_tasks`" | rewritten |
| `hooks/wait-for-spawned-agents.py`, the line that reads `background_tasks`, and the fixtures of `tests/hooks/test_wait_for_spawned_agents.py` that hold the field | stands: the list is read as before |

### R3 The inspector beside a failed gate is stopped

*Scope* item 3; H4.

```
git grep -n -i -e 'stop the inspector' -e 'inspector beside it is stopped' -e 'reached its$' -e 'before the stop writes' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/code-review/gate-to-pull-request.md`, "Stop the inspector beside it: the run recorded nothing at the audited commit" and "An inspector that reached its step 5 before the stop writes nothing" | stands: an attended session still stops it, and H4's sentence after them states the unattended one |
| `skills/code-review/gate-to-pull-request.md`, "On the broad run's exit 2 nothing ran, and the inspector beside it is stopped as at exit 1" | stands: H4's sentence names exit 2 too |
| `tests/behaviour/test_the_inspector_inspects.py`, "Stop the inspector beside it" | stands: the sentence it pins stands |

### R4 The orchestrator reads a running agent's transcript every 30 minutes

The third row of `## Rule changes`.

```
git grep -n -i -e 'While an agent runs' -e 'at least every 30' -e 'has not moved for 30' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `docs/running/the-run.md` *The handoff*, "While an agent runs, the orchestrator reads the age of its transcript at least every 30 minutes" | rewritten: an agent in the background |
| `docs/running/the-run.md` *The handoff*, "stops an agent whose transcript has not moved for 30 minutes; once no agent of the plugin runs" | stands: its paragraph is about an agent in the background |
| `hooks/wait-for-spawned-agents.py`, the docstring's and the refusal's "has not moved for 30 minutes" | stands: the hook speaks of background agents alone |
| `tests/text/test_the_handoff_before_round_one.py`, "The section the orchestrator reads while an agent runs" | stands: it names the section and no interval |

## Removes

- nothing
  why: The work adds no mechanism. It rewrites the wait of a minute in the hook's refusal and in the rule, and the minute stays for a transcript the hook cannot read. The hook itself stays: it refused the end of a turn while an agent ran in four of the six headless runs of `frame/grounding.md` F1.

Framed 2026-12-25 by framer, before the build.
