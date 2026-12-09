#!/usr/bin/env python3
"""PreToolUse on `Agent`: mark the session that spawns one of the plugin's
agents, so `hooks/ask-under-automation.py` can tell the session that
orchestrates a run from one that opens a new request.

A run puts its batch before it spawns a framer or a crafter
(`agents/framer.md` *Rules*), so a session that spawns one of the plugin's
agents has its batch behind it. The mark is `lib/session_mark.py`'s: an empty
file for the session under the clone's common git directory, which the other
hook reads by its presence. This hook reads exactly three things of the
payload and nothing else: that it holds no `agent_id`, which only a hook
that fires inside a subagent carries, so a subagent's own spawn marks
nothing; the `tool_input`'s `subagent_type`, which must read `agentic:`
followed by the name of a definition under the plugin's `agents/`; and the
`session_id`, which must name a file (`lib/session_mark.py#NAMEABLE`). It
writes the mark only where the `cwd` stands in a repository that holds a
records root.

**It refuses nothing, and prints nothing, on any path.** A payload that is
not a JSON object, a field of another shape, a `cwd` in no repository, a
repository with no root, a git that does not start and a directory that
cannot be written each write no mark, and so does anything that raises: the
`__main__` block turns every raise into exit 0. Its command in
`hooks/hooks.json` ends with ` || exit 0`, so the command exits 0 whatever
happens, a file its interpreter cannot load among them. A session that began
under a release with no such hook has no mark until its next spawn.

The hook starts one `git rev-parse --show-toplevel` per call, plus the one
`lib/optin.py#home_at` asks from a linked worktree. It reaches no network.
"""

import json
import os
import sys

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

# The plugin root this file stands in, read where `CLAUDE_PLUGIN_ROOT` is not
# set: the harness sets it, and a hand run may not.
OWN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The plugin's name as a `subagent_type` opens with it, then the agent's.
PREFIX = "agentic:"

# The directory of the agents' definitions under the plugin root, and the
# extension of each file.
AGENTS = "agents"
DEFINITION = ".md"


def _agents(root):
    """The names of the definitions under ROOT's `AGENTS`, or [] where the
    directory cannot be listed."""
    try:
        names = os.listdir(os.path.join(root, AGENTS))
    except OSError:
        return []
    return [n[: -len(DEFINITION)] for n in names if n.endswith(DEFINITION)]


def main():
    """Write the mark for the payload on stdin where it asks for one. A
    payload that is not a JSON object raises here, and the `__main__` block
    turns every raise into exit 0."""
    sys.path.insert(0, LIB)
    import optin
    import session_mark

    payload = json.load(sys.stdin)
    if not isinstance(payload, dict) or "agent_id" in payload:
        return
    given = payload.get("tool_input")
    kind = given.get("subagent_type") if isinstance(given, dict) else None
    if not isinstance(kind, str) or not kind.startswith(PREFIX):
        return
    root = os.environ.get("CLAUDE_PLUGIN_ROOT") or OWN_ROOT
    if kind[len(PREFIX) :] not in _agents(root):
        return
    cwd = payload.get("cwd")
    if not isinstance(cwd, str):
        return
    top = optin.repo_root(cwd)
    if not top or not optin.home_at(top):
        return
    session_mark.mark(optin.git_common_dir(top), payload.get("session_id"))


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
