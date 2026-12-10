# Closing memo: 1796882739-headless-run-stops-after-first-spawn

## Not verified

| Item | Who must answer |
|---|---|
| closed `frame/design.md` S1 on the real path, and G8: that under `claude -p` the hook holds the session in its turn while one of the plugin's agents runs, and that a `background_tasks` entry spells the agent's type `agentic:<name>` | executed 2026-12-10 by the orchestrator, Claude Code 2.1.340, `--model sonnet`, in scratch repositories holding a marked `agentory/` root, each session spawning `agentic:tracer` in the background on a 150-second foreground wait and then ending its turn, under `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=60000 claude -p … --plugin-dir <plugin> --settings '{"enabledPlugins":{"agentic@agenticseal":false}}'`. With the plugin at `fb6d08757` (seen red), session `7d591fe4` exited at 66 seconds, 2 turns, with stderr `Background tasks still running 1m after the last turn (subagent "Probe harness waiting"); stopping them.` and the result `I will be notified when it finishes.` With the plugin at `6201f536d`, session `b47f37fb` exited at 200 seconds, 9 turns, USD 0.23, with no such line, its result naming the agent's `DONE` after about 154 seconds; the hook's refusal is what held it, so the entry's type read `agentic:tracer`. An earlier session `10ccf04b`, at `0ea4bd98f`, whose refusal set no length on the wait, also took `DONE` but exited at 556 seconds after one 540-second wait. With the plugin at `8e8b4df94`, whose refusal names no example command, session `a62e611d` exited at 186 seconds, 8 turns, USD 0.20, with no such line and the agent's `DONE` after about 155 seconds |
| `frame/design.md` S9, the *Done when*: `claude -p` with the plugin runs one work item from `routing.md` to the inspector's verdict with no resume, measured once on an Owlery issue | the repository owner, who starts the re-measurement of #1922 once asked, as `routing.md` *Why this way* states |
| `frame/questions.md` Q2: whether a wait longer than a minute before each try to end the turn trades the lateness of reading a hand-back better against the orchestrator's turns that `frame/design.md` `## Removes` counts | the repository owner, at the re-measurement of #1922 |
| `frame/questions.md` Q1: whether a host that runs Claude Code with a person present sets `CLAUDE_CODE_SESSION_ATTENDED` to `0` | the repository owner, on an IDE extension or another host running the release that carries this work |
| The hook on Linux and Windows, and the `py -3` half of its command: every run of this phase was on one macOS machine | the pull request's CI for the cases; the repository owner for a real session |
| The suite over the whole tree, the repository-wide lint and the typecheck | the orchestrator, in the broad gate |

## Not done

nothing
