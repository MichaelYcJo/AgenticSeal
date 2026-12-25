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
`transcript_path` and, for each agent it names, that agent's transcript,
`<transcript_path without .jsonl>/subagents/agent-<id>.jsonl`; the payload's
`hook_event_name`, which must read `Stop`; the absence of `agent_id`, which
only a subagent's stop carries; the `background_tasks` list, keeping each
entry whose `type` reads `subagent`, whose `status` reads `running` and
whose `agent_type` reads `agentic:` followed by the name of a definition
under the plugin's `agents/`; the environment's
`CLAUDE_CODE_SESSION_ATTENDED`, which must read `0`; and whether the
repository the `cwd` stands in holds a records root
(`lib/optin.py#home_at`). Where all hold and an entry is kept, it prints one
JSON object, `{"decision": "block", "reason": ...}`, which Claude Code reads
as a refusal of the stop. The refusal gives one foreground command that ends
when one of the named agents hands back, or after `BOUND` seconds, so the
orchestrator does not pay for its context again each minute (#2148). A
hand-back line of a transcript is one `HANDED_BACK` matches. The command
waits for a count above the one the hook takes here: the hand-back lines
after which the file holds a later `user` record, which a resume writes and
which none follows where the agent has ended. A hand-back that lands before
the hook reads the file is therefore not counted, and ends the wait at its
first look. Where a transcript cannot be read, the refusal holds no command
and asks for a wait of a minute at most. `stop_hook_active` changes nothing: an orchestrator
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
import re
import shlex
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

# A basic regular expression, read alike by `re` and by `grep`, for the line
# Claude Code writes into an agent's transcript when the agent's hand-back call
# succeeds. The two characters between the colon and the phrase there are a
# backslash and a quotation mark. The expression spells neither, since a model
# that copies the command can drop a backslash (S13). A tool result that holds
# this file or its cases is escaped once more, so an agent that has read one
# writes no matching line by that (S12).
HANDED_BACK = ":[^ ][^ ]Report delivered to your caller"

# How long one wait runs before it ends on its own, and how often it looks,
# both in seconds. The bound is under the 600 s one Bash call may run.
BOUND = 540
LOOK = 5

REASON = (
    "Nobody attends this session (Claude Code reports {variable}={value}), "
    "and its print mode stops a background agent still running some time "
    "after the last turn ends, then exits. These agents of the plugin still "
    "run: {agents}. Do not end the turn yet: {wait} Then act on the "
    "hand-back you received, or, where none came, try to end the turn "
    "again. Stop an agent whose transcript has not moved for 30 minutes, as "
    "docs/running/the-run.md *The handoff* says. Spawn the plugin's next "
    "agent with run_in_background set to false, unless the run has a step of "
    "its own to take while it runs: that call returns at the hand-back and "
    "needs no wait."
)

# The wait the refusal gives where every named agent's transcript is read, and
# where one is not.
LONG_WAIT = (
    "wait inside it with this one foreground Bash call, its timeout set to "
    "600000: `{command}` It ends when one of these agents hands back, or "
    "after {bound} seconds."
)
SHORT_WAIT = "wait inside it with one short foreground command, a minute at most."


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


def transcript(path, ident):
    """The transcript of the agent IDENT under the session transcript PATH,
    or None where either names no file the way the harness lays one out."""
    if not isinstance(path, str) or not path.endswith(".jsonl"):
        return None
    if not isinstance(ident, str) or "/" in ident or "\\" in ident:
        return None
    return "{}/subagents/agent-{}.jsonl".format(path[: -len(".jsonl")], ident)


def _is_user_record(line):
    """Whether LINE is a JSON object whose `type` reads `user`."""
    try:
        record = json.loads(line)
    except (ValueError, RecursionError):
        return False
    return isinstance(record, dict) and record.get("type") == "user"


def earlier_hand_backs(path):
    """How many hand-back lines of the transcript at PATH have a `user` record
    after them, or None where the file cannot be read. Lines are split on the
    newline alone, as `grep -c` in the wait counts them."""
    if path is None:
        return None
    try:
        with open(path, "rb") as handle:
            lines = handle.read().split(b"\n")
    except (OSError, ValueError):
        return None
    # The last `user` record, searched from the end so that the lines before
    # it are not parsed.
    last = next(
        (i for i in range(len(lines) - 1, -1, -1) if _is_user_record(lines[i])), 0
    )
    line_of_a_hand_back = re.compile(HANDED_BACK.encode())
    return sum(bool(line_of_a_hand_back.search(line)) for line in lines[:last])


def wait(path, kept):
    """The sentences of the refusal that say how to wait for the agents KEPT
    of the session whose transcript is PATH."""
    tests = []
    for task in kept:
        file = transcript(path, task.get("id"))
        count = earlier_hand_backs(file)
        if count is None:
            return SHORT_WAIT
        tests.append(
            f'[ "$(grep -c {shlex.quote(HANDED_BACK)} {shlex.quote(file)} 2>/dev/null)" -gt {count} ]'
        )
    command = (
        'i=0; until {} || [ "$i" -ge {bound} ]; do sleep {look}; i=$((i+{look})); done'
    ).format(" || ".join(tests), bound=BOUND, look=LOOK)
    return LONG_WAIT.format(command=command, bound=BOUND)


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
    reason = REASON.format(
        variable=ATTENDED,
        value=UNATTENDED,
        agents=named,
        wait=wait(payload.get("transcript_path"), kept),
    )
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
