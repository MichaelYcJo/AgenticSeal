#!/usr/bin/env python3
"""Stop: hold an unattended session in its turn while one of the plugin's
agents it spawned runs, so a headless run does not lose the agent (#1927).

Claude Code's print mode, `claude -p`, waits a bounded time after the last
turn ends for the background agents still running, then stops them and
exits. An orchestrator that ends its turn after a spawn therefore loses the
agent and the run with it. `docs/running/the-run.md` *The handoff* states
the rule this hook puts in front of the orchestrator at the moment it would
end its turn: it waits for the hand-back inside its turn.

The hook reads exactly these and nothing else: the payload's
`hook_event_name`, which must read `Stop`; the absence of `agent_id`, which
only a subagent's stop carries; the `background_tasks` list, keeping each
entry whose `type` reads `subagent`, whose `status` reads `running` and
whose `agent_type` reads `agentic:` followed by the name of a definition
under the plugin's `agents/`; the environment's
`CLAUDE_CODE_SESSION_ATTENDED`, which must read `0`; and whether the
repository the `cwd` stands in holds a records root
(`lib/optin.py#home_at`). Where all hold and an entry is kept, it prints one
JSON object, `{"decision": "block", "reason": ...}`, which Claude Code reads
as a refusal of the stop. `stop_hook_active` changes nothing: an orchestrator
that tries again while the agent runs is held again, and what bounds the hold
is the agent's own end, or its stop by the orchestrator once its transcript
has not moved for 30 minutes.

**It fails toward letting the stop through.** A payload that is not a JSON
object, a field of another shape, a variable that is absent or reads anything
but `0`, a `cwd` in no repository, a repository with no root and a git that
does not start each print nothing, and so does anything that raises: the
`__main__` block turns every raise into exit 0. Its command in
`hooks/hooks.json` ends with ` || exit 0`, so the command exits 0 whatever
happens. It writes no file. It starts one `git rev-parse --show-toplevel`
per stop where an agent of the plugin runs unattended, plus the one
`lib/optin.py#home_at` asks from a linked worktree, and none otherwise.
"""

import json
import os
import sys

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

# The plugin root this file stands in, read where `CLAUDE_PLUGIN_ROOT` is not
# set: the harness sets it, and a hand run may not.
OWN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The plugin's name as an `agent_type` opens with it, then the agent's.
PREFIX = "agentic:"

# The directory of the agents' definitions under the plugin root, and the
# extension of each file.
AGENTS = "agents"
DEFINITION = ".md"

# The variable Claude Code sets in a hook's environment, and the value that
# says nobody attends the session.
ATTENDED = "CLAUDE_CODE_SESSION_ATTENDED"
UNATTENDED = "0"

REASON = (
    "Nobody attends this session (Claude Code reports {variable}={value}), "
    "and its print mode stops a background agent still running some time "
    "after the last turn ends, then exits. These agents of the plugin still "
    "run: {agents}. Do not end the turn yet: wait inside it with one short "
    "foreground command, a minute at most, such as `sleep 60`, then try to "
    "end the turn again; each agent's hand-back reaches you between calls, "
    "and this hook lets the end through once none of them runs. Stop an "
    "agent whose transcript has not moved for 30 minutes, as "
    "docs/running/the-run.md *The handoff* says."
)


def _agents(root):
    """The names of the definitions under ROOT's `AGENTS`, or [] where the
    directory cannot be listed."""
    try:
        names = os.listdir(os.path.join(root, AGENTS))
    except OSError:
        return []
    return [n[: -len(DEFINITION)] for n in names if n.endswith(DEFINITION)]


def running(tasks, names):
    """The entries of TASKS that are agents of the plugin, one of NAMES,
    still running. TASKS that is not a list keeps none: a mapping iterates
    its keys, which are no entries, and anything else raises, which the
    `__main__` block turns into exit 0."""
    kept = []
    for task in tasks:
        if not isinstance(task, dict):
            continue
        kind = task.get("agent_type")
        if (
            task.get("type") == "subagent"
            and task.get("status") == "running"
            and isinstance(kind, str)
            and kind.startswith(PREFIX)
            and kind[len(PREFIX) :] in names
        ):
            kept.append(task)
    return kept


def main():
    """Print the refusal for the payload on stdin where it asks for one. A
    payload that is not a JSON object raises here, and the `__main__` block
    turns every raise into exit 0."""
    sys.path.insert(0, LIB)
    import optin

    payload = json.load(sys.stdin)
    if not isinstance(payload, dict) or "agent_id" in payload:
        return
    if payload.get("hook_event_name") != "Stop":
        return
    if os.environ.get(ATTENDED) != UNATTENDED:
        return
    root = os.environ.get("CLAUDE_PLUGIN_ROOT") or OWN_ROOT
    kept = running(payload.get("background_tasks"), _agents(root))
    if not kept:
        return
    cwd = payload.get("cwd")
    if not isinstance(cwd, str):
        return
    top = optin.repo_root(cwd)
    if not top or not optin.home_at(top):
        return
    named = "; ".join(
        "{} ({}, {})".format(t.get("description"), t.get("agent_type"), t.get("id"))
        for t in kept
    )
    reason = REASON.format(variable=ATTENDED, value=UNATTENDED, agents=named)
    sys.stdout.write(json.dumps({"decision": "block", "reason": reason}) + "\n")


if __name__ == "__main__":
    # A console that cannot encode what this prints kills it with stdout
    # empty, which is how a hook says "nothing to see here". `lib/console.py`
    # owns the reasoning and the three decisions behind these lines. They are
    # its loop rather than its `to_utf8()`, because they run before `lib/` is
    # imported, which this script survives the absence of.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
