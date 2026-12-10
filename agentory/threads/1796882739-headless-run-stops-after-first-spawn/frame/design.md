# Design: an orchestrator under `claude -p` does not end its turn while a spawned agent runs (#1927)

## Grounding

The tree as read at `fb6d08757`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The hook this work adds names what it removes, or why nothing can go, in `## Removes` |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The failure direction, the prompt budget, the platforms not tested and what the hook reads stand in `frame/plan.md` *Operational impact*; the case of *Scope* item 3 is seen red |
| `CONTRIBUTING.md` *House rules*, the item opening **The plugin's hooks write nothing outside the repository.** | Its sentence that no hook returns the exit 2 that keeps a turn going stays true, since the new command exits 0; the item names the new entry and how it keeps a turn going (*Scope* item 6) |
| `docs/running/the-run.md` *The handoff*, the paragraph opening **While an agent runs, the orchestrator reads the age of its transcript at least every 30 minutes** | The stall signal and the stop of a stalled agent that bound scenario S5; the rule this work adds lands after this paragraph (`## Rule changes`) |
| `docs/running/the-run.md` *The run*, the paragraph opening **After the batch asked before the first edit** | A run whose `Automation` row does not read `no` has nobody to answer after its batch, which is the run this work holds |
| `skills/implement/SKILL.md` *Document layout* | `docs/` is the policy root and this work's subject is the code, so the two policy documents change through `## Rule changes` and not in the diff |

**G1. What produces the symptom: Claude Code's print mode waits ten minutes after the last turn for a background agent, then stops it and exits.** `executed`, probe C, `claude -p` 2.1.340 in a scratch repository, whose orchestrator spawned one background `general-purpose` agent that ran three foreground waits of 290 seconds and then ended its turn. The `Stop` hook fired 7 seconds in, with the agent `running`. The process exited 608 seconds in, `num_turns` 2, and wrote to stderr: `Background tasks still running 10m after the last turn (subagent "Run three sleep commands"); stopping them. Set CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 to wait indefinitely.` The agent's transcript ends with `[Request interrupted by user for tool use]`. The producer has two parts. The ceiling stands outside the repository, in Claude Code. The orchestrator ending its turn while its agent runs is what the issue asks to change (Asked 1), so the frame changes that.

**G2. The benchmark's Claude Code carries the same ceiling.** `read`: `docs/experiments/2026-12-10-iadd-against-vanilla.md` states its runs were measured on Claude Code 2.1.335. `executed`: `LC_ALL=C grep -a -c 'CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS'` over the installed 2.1.335 binary counts 9 matches, and over 2.1.340 counts 3. The framer of owlery#1130 ran 10 minutes (#1922's comment of 2026-12-10, *IADD by step*), which is the ceiling's length.

**G3. Under the ceiling, print mode waits for the agent and starts the orchestrator's next turn on its hand-back.** `executed`, probe B on 2.1.340 and probe E on 2.1.335, each an agent running one foreground wait of 150 seconds: the `Stop` hook fired 7 to 9 seconds in with the agent `running`, `SubagentStop` fired at 162 to 164 seconds, a second turn ran, and the process exited at 163 to 166 seconds with the agent's `DONE` in its result.

**G4. A `Stop` hook's payload names each background task that still runs.** `executed`, probes A, B and E, on 2.1.335 and 2.1.340: the payload holds `hook_event_name`, `session_id`, `transcript_path`, `cwd`, `permission_mode`, `prompt_id`, `effort`, `stop_hook_active`, `last_assistant_message`, `session_crons` and `background_tasks`. `background_tasks` is a list. An entry for an agent holds `id`, `type` reading `subagent`, `status` reading `running`, `description` and `agent_type`. An entry for a command holds `type` reading `shell` and `command`. A finished agent is no longer listed (probe B's second `Stop`, `background_tasks` empty).

**G5. Claude Code tells a hook whether a person attends the session.** `executed`, probes D and G: a `Stop` hook under `claude -p` reads `CLAUDE_CODE_SESSION_ATTENDED` as `0` and `CLAUDE_CODE_ENTRYPOINT` as `sdk-cli`, though the shell that started `claude -p` held `1` and `cli`. `executed`, `env` in this framer's own shell, under an attended session: `CLAUDE_CODE_SESSION_ATTENDED=1`. The value in a plain terminal session was not measured (`frame/questions.md` Q1).

**G6. A `Stop` hook's printed refusal keeps a print-mode session in its turn until the agent hands back.** `executed`, probe F, 2.1.340, the agent of probe B: a `Stop` hook printed `{"decision": "block", "reason": ...}` where `background_tasks` held a running `subagent` and `CLAUDE_CODE_SESSION_ATTENDED` read `0`. It refused once. The session then waited inside its turn with one foreground `Bash` loop, took the agent's hand-back, and exited at 168 seconds: 4 turns and USD 0.153, against probe B's 1 turn and USD 0.138 with no hook. The `Stop` after the refusal carried `stop_hook_active` `true`.

**G7. A plugin's `Stop` entries run under `claude -p --plugin-dir`, each of two entries.** `executed`, probe G: a scratch plugin whose `hooks/hooks.json` held two objects under `Stop`, each with no matcher and one command, logged both at the one `Stop` of a `claude -p` session.

**G8. How the harness spells a plugin agent's type.** `read`: the harness's metadata of this framer's own spawn, `~/.claude/projects/<project>/<session>/subagents/agent-<id>.meta.json`, holds `"agentType":"agentic:framer"`, the spelling `hooks/spawn-marks-orchestrator.py` reads in `subagent_type`. That a `background_tasks` entry spells `agent_type` the same way is `unverified`: no probe here spawned one of the plugin's agents. Phase 1's run on the real path answers it, taken by the orchestrator.

**G9. No text of the tree governs whether the orchestrator ends its turn while an agent runs.** `executed`, `grep -rn -i 'run_in_background\|in the background\|background agent\|completion notice\|notification' skills agents docs/running CONTRIBUTING.md` at `fb6d08757` prints three lines: the paragraph of `docs/running/the-run.md` *The handoff* cited above, which says a completion notice is never waited on alone; a row of `skills/verify/orchestration.md` that counts segments from the completion notices; and a comment of `skills/verify/scripts/session_cost.py` on splitting a transcript. None says whether the orchestrator may end its turn, so the fix adds a rule and replaces none.

**G10. The places that enumerate the plugin's hooks.** `executed`, `git grep -n -l "spawn-marks-orchestrator" fb6d08757 -- . ':!agentory'` lists `CONTRIBUTING.md`, `README.ko.md`, `README.md`, `docs/running/what-a-script-gates.md`, `hooks/ask-under-automation.py`, `hooks/hooks.json`, `lib/routing.py`, `lib/session_mark.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` and `tests/hooks/test_spawn_marks_orchestrator.py`. The ones that list every hook are named in *Scope* items 2 and 4 to 7. `hooks/ask-under-automation.py`, `lib/routing.py`, `lib/session_mark.py` and `tests/hooks/test_spawn_marks_orchestrator.py` name the `Agent` hook for the mark it writes, which this work does not read, and hold as they stand. `executed`, a second search for what states or reads the `Stop` registration, `git grep -n -i "Stop\` entry\|Stop\` hook\|Stop hook\|\"Stop\"" fb6d08757 -- . ':!agentory' ':!docs/experiments'`: of what it prints, three places state or read one `Stop` entry and change with a second, `docs/checks/the-stamp.md` *The stamp*, whose paragraph opening **The stamp's `Stop` hook is the plugin's, and it follows every update.** says `hooks/hooks.json` registers one `Stop` entry (`## Rule changes`), `tests/skills/test_stamp.py`, whose `stop_command` unpacks the `Stop` array as one entry (*Scope* item 4), and `SECURITY.md` *What this project is, and where its risk actually sits*, whose list of the plugin's hooks names each (*Scope* item 5). Every other line it prints names the stamp's `Stop` hook as the drawer of the stamp, or a payload's `hook_event_name`, which stays true beside a second entry.

**G12. The new script runs on whatever `python3` starts it, and a check holds it to that floor.** `read`: `ruff.toml` lints `hooks/*.py` at `py39`, and `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` derives the set of files the commands of `hooks/hooks.json` run, with the modules each loads, and holds it to that table, with the `floor_syntax` census of `tests/censuses.py` over each. The new module falls under the existing `hooks/*.py` line, so the build writes Python that a 3.9 interpreter runs.

**G13. The policy documents the rule changes grow stay under the `Document token ceiling`.** `executed`, `git show fb6d08757:<file> | wc -c` halved: `docs/running/the-run.md` 7736, `docs/running/what-a-script-gates.md` 17259 and `docs/checks/the-stamp.md` 6389 estimated tokens, against the 25000 of `agentory/config.json`. The settle writes the operations, and this diff changes none of the three.

**G11. The *Done when* rules out a driver that resumes.** `read`, #1927's body: "`claude -p` with the plugin runs one work item from `routing.md` to the inspector's verdict with no resume".

## Scope

In:

1. **The hook, a module of its own:** `hooks/wait-for-spawned-agents.py`, the `Stop` hook that refuses the end of a turn of an unattended session while one of the plugin's agents it spawned runs. It reads and prints what H2 states, and gives the results S1 to S8.
2. **Its registration** in `hooks/hooks.json`, as H1 states.
3. **Its cases** in `tests/hooks/test_wait_for_spawned_agents.py`, the module the rule's check line names (H3). They hold S1 to S8 through the hook's script, run as the harness runs it, with the payload on stdin and the variable in its environment.
4. **The cases that hold the set of hooks:** `tests/behaviour/test_chain_hooks_hardening.py`, whose list of the registered entries and of the files under `hooks/` gains the new ones, and whose list of what a removal of the hooks undoes gains the new module and its case module; `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, whose list of the facts each README edition names gains the new script's path; and `tests/skills/test_stamp.py`, whose `stop_command` takes the stamp's `Stop` entry out of an array that holds two.
5. **The texts that list the plugin's hooks for a person:** `README.md` *What runs on your machine*, `README.ko.md` *내 컴퓨터에서 도는 것* and `SECURITY.md` *What this project is, and where its risk actually sits* each gain an entry for the new `Stop` hook: when it runs, what it reads, that it refuses a stop only where Claude Code reports nobody attends the session and one of the plugin's agents runs, and that it writes nothing.
6. **The house rule:** `CONTRIBUTING.md` *House rules*, the item opening **The plugin's hooks write nothing outside the repository.**, names the new `Stop` entry with what it does, and says it keeps a turn going through the refusal it prints while its command still exits 0, as the item says of the `PreToolUse` deny.
7. **The rule and the hook's row** in the policy root, through `## Rule changes`.

Out:

- **Claude Code's ceiling.** It stands outside the repository (G1). A plain `claude -p` keeps it, and the hook keeps the orchestrator inside its turn, so the ceiling never starts.
- **`skills/implement/orchestration.md`.** The rule's home is `docs/running/the-run.md` *The handoff*, beside the stall rule it leans on, and the hook's refusal puts it in front of the orchestrator at the moment it would end its turn. `skills/implement/orchestration.md` *Under agentic* is #1929's to rewrite.
- **A driver that resumes, and the scripts under `docs/experiments/2026-12-10-iadd-against-vanilla/`.** The *Done when* rules out a resume (G11), and those scripts are the dated record of the benchmark.
- **The measurement of the *Done when*.** The owner gave it to the re-measurement of #1922 (`routing.md` *Why this way*), as `frame/plan.md` *Phases* states.
- **`.claude-plugin/plugin.json`.** The version moves at the release in a pull request of its own.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 headless run with an agent running | Given a `claude -p` session in a repository with a records root, whose `background_tasks` holds one of the plugin's agents `running`, when its turn ends, then the hook refuses the stop, its reason names each such agent by `id` and `description`, and the session goes on inside its turn until the agent hands back | case of *Scope* item 3; phase 1's run on the real path |
| S2 attended session | Given the same payload where `CLAUDE_CODE_SESSION_ATTENDED` is absent or reads any value but `0`, when the turn ends, then the hook prints nothing and the turn ends | case of *Scope* item 3 |
| S3 no agent of the plugin running | Given `background_tasks` empty, absent, holding only `shell` entries, only agents whose `agent_type` is not `agentic:` followed by the name of a definition under the plugin's `agents/`, or agents whose `status` is not `running`, when the turn ends, then the hook prints nothing | case of *Scope* item 3 |
| S4 a repository outside the process | Given the payload of S1 with a `cwd` in no repository, or in one that holds no records root, then the hook prints nothing | case of *Scope* item 3 |
| S5 an agent that hangs | Given the agent of S1 never hands back, then the hook refuses each stop while the agent is listed `running`; the orchestrator waits in its turn, reads the transcript's age, and stops an agent whose transcript has not moved for 30 minutes, as the rule of `## Rule changes` says; once the stopped agent leaves `background_tasks`, the next stop goes through | case of *Scope* item 3 for the listed and the unlisted agent; the rule's text, read at the round |
| S6 a refusal repeated | Given `stop_hook_active` reads `true`, the payload of S1 is refused as S1 is. The orchestrator tries again to end its turn after each wait the refusal asks for (H2), so it is held again at each try until the agent leaves `running`; what each try costs is stated in `## Removes` | case of *Scope* item 3 |
| S7 a payload it cannot read, and an older Claude Code | Given stdin that is not a JSON object, a `hook_event_name` other than `Stop`, a payload holding `agent_id`, `background_tasks` or an entry of another shape, or a build of Claude Code whose payload holds no `background_tasks`, then the hook prints nothing and exits 0 | case of *Scope* item 3 |
| S8 a script that cannot run | Given the script cannot be opened or raises, then the command exits 0 and the turn ends as it does today | `tests/behaviour/test_chain_hooks_hardening.py`, its case over every registered command; case of *Scope* item 3 for a raise |
| S9 the *Done when* | `claude -p` with the plugin runs one work item from `routing.md` to the inspector's verdict with no resume | the re-measurement of #1922, as `frame/plan.md` *Phases* states |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `hooks/hooks.json` holds, as a second object of its `Stop` array after the stamp's, an object with no matcher whose `hooks` list holds one hook, `{"type": "command", "command": "python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/wait-for-spawned-agents.py\" \|\| py -3 \"${CLAUDE_PLUGIN_ROOT}/hooks/wait-for-spawned-agents.py\" \|\| exit 0"}` | Claude Code, at the end of each turn of a main session |
| H2 | The hook reads exactly these: the payload's `hook_event_name`, which must read `Stop`; the absence of `agent_id`; the `background_tasks` list, keeping each entry whose `type` reads `subagent`, `status` reads `running` and `agent_type` reads `agentic:` followed by the name of a definition under the plugin's `agents/`; the environment's `CLAUDE_CODE_SESSION_ATTENDED`, which must read `0`; and whether the repository the `cwd` stands in holds a records root, as `lib/optin.py#home_at` reads it. Where all hold and at least one entry is kept, it writes to stdout one JSON object, `{"decision": "block", "reason": <text>}`. The reason names each kept agent by its `id` and `description`; says that Claude Code reports nobody attends the session and that its print mode stops a background agent still running some time after the last turn ends, and exits; and tells the orchestrator to wait for the hand-back inside its turn with one foreground command of a minute at most and then to try again to end the turn, and to stop an agent whose transcript has not moved for 30 minutes as `docs/running/the-run.md` *The handoff* says. Otherwise it writes nothing. It exits 0 on every path, `stop_hook_active` changes none of this, and it writes no file | Claude Code, which keeps the turn going on the object; the orchestrator, which reads the reason |
| H3 | The hook's case module is `tests/hooks/test_wait_for_spawned_agents.py`, the target of the check line of the rule `## Rule changes` adds | `agentic rules --check` and `chain-check`, which refuse a check line naming no file of the repository |

## Rule changes

- add
  file: docs/running/the-run.md
  section: The handoff
  to: **Where nobody attends the session, the orchestrator ends no turn while one of the plugin's agents it spawned runs, and waits for the agent's hand-back inside its turn.** Claude Code's print mode, `claude -p`, waits ten minutes after a turn ends for the background agents still running, then stops them and exits, as measured on Claude Code 2.1.340 on 2026-12-10, so an orchestrator that ends its turn after a spawn loses the agent and the run with it (#1927). The orchestrator waits with one foreground command of a minute at most and then tries again to end its turn, since the agent's hand-back reaches it only between its calls. It reads the age of the agent's transcript as the paragraph above says, and stops an agent whose transcript has not moved for 30 minutes; once no agent of the plugin runs, the turn may end. The plugin's `Stop` hook, `hooks/wait-for-spawned-agents.py`, refuses the end of a turn where Claude Code reports through `CLAUDE_CODE_SESSION_ATTENDED` that nobody attends the session and the harness lists one of the plugin's agents as running, in a repository that holds a records root. An attended session is refused nothing, since the person there reads the hand-back when it arrives. `docs/running/what-a-script-gates.md` *The checks* states what the hook reads.
    check: tests/hooks/test_wait_for_spawned_agents.py
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | the `Stop` hook (`hooks/wait-for-spawned-agents.py`) | the end of each turn of a main session | the payload's `hook_event_name`, `agent_id`, `cwd` and `background_tasks`, and of each entry of that list its `type`, `status` and `agent_type`, against `agentic:` followed by the name of a definition under the plugin's `agents/`; the environment's `CLAUDE_CODE_SESSION_ATTENDED`; whether the repository the `cwd` stands in holds a records root | prints nothing, and so refuses no stop, where the payload, the list, an entry, git or the root cannot be read, where the variable is absent or does not read `0`, and where no entry is a running agent of the plugin; exits 0 on every path | how to wait for the agent's hand-back, and whether to stop an agent that stalls: the orchestrator, by `docs/running/the-run.md` *The handoff* |
- change
  file: docs/checks/the-stamp.md
  section: The stamp
  from: `hooks/hooks.json` registers one `Stop` entry with no matcher, whose command is
  to: `hooks/hooks.json` registers the stamp's `Stop` entry first in its `Stop` array, with no matcher, beside the entry of `hooks/wait-for-spawned-agents.py` (`docs/running/the-run.md` *The handoff*), and the stamp's command is

## Removes

- nothing
  why: No mechanism holds today whether a headless orchestrator ends its turn while its agent runs (G9), so nothing does the hook's work and nothing can go. What it catches is the stop #1922's benchmark recorded on owlery#1130, which cost a manual resume (`docs/experiments/2026-12-10-iadd-against-vanilla.md`, its finding 8). What it costs is one process at the end of each turn of every main session where the plugin is enabled. In a headless run it also costs, for each minute one of the plugin's agents runs, one wait call and one refused stop of the orchestrator, each a turn of the model over the orchestrator's whole context, since the refusal asks for a wait of a minute at most and then another try to end the turn (H2). An agent that runs an hour thus costs the orchestrator on the order of a hundred and twenty turns of the model. On the real path, session `b47f37fb` held a 154-second agent with three refusals and four `Bash` calls (`gaps.md` *Not verified*, row 1; `trail/rounds/round-1.md` finding 1).

Framed 2026-12-10 by framer, before the build.
