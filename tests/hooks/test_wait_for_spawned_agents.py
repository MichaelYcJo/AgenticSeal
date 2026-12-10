"""`hooks/wait-for-spawned-agents.py`: an unattended session's turn does not
end while one of the plugin's agents it spawned runs (#1927 S1 to S8), and the
hook exits 0 on every path.

The cases run the hook's command as `hooks/hooks.json` spells it, at the
`Stop` entry that names the script, through
`tests/hooks/test_core_start.py#command`, with the payload on stdin and
`CLAUDE_CODE_SESSION_ATTENDED` set as each case says.
"""

import json
import os
import shutil
import subprocess

import pytest
from conftest import ROOT, census_case, git_repo, mark_root
from test_core_start import command
from test_spawn_marks_orchestrator import opted_in

TARGET = "hooks/wait-for-spawned-agents.py"

EVENT = "Stop"
SCRIPT = "wait-for-spawned-agents.py"
ATTENDED = "CLAUDE_CODE_SESSION_ATTENDED"


def agent(kind="agentic:framer", status="running", ident="a1", what="Frame #1"):
    """A `background_tasks` entry for an agent, as the harness lists one."""
    return {
        "id": ident,
        "type": "subagent",
        "status": status,
        "description": what,
        "agent_type": kind,
    }


def stopped(cwd, tasks=None, **more):
    """The `Stop` payload of a main session in CWD whose `background_tasks`
    is TASKS, one running framer where TASKS is None."""
    body = {
        "session_id": "s1",
        "cwd": str(cwd),
        "hook_event_name": EVENT,
        "stop_hook_active": False,
        "background_tasks": [agent()] if tasks is None else tasks,
    }
    body.update(more)
    return json.dumps(body)


def run(body, attended="0", argv=None):
    """The hook's stdout for BODY, with `CLAUDE_CODE_SESSION_ATTENDED` set to
    ATTENDED, or unset where ATTENDED is None. It writes nothing to stderr
    and exits 0."""
    env = {
        k: v for k, v in os.environ.items() if k not in ("CLAUDE_PLUGIN_ROOT", ATTENDED)
    }
    if attended is not None:
        env[ATTENDED] = attended
    r = subprocess.run(
        argv or command(ROOT, EVENT, script=SCRIPT),
        input=body,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
        env=env,
    )
    assert (r.returncode, r.stderr) == (0, ""), (r.returncode, r.stderr)
    return r.stdout


def refusal(out):
    """The reason of the refusal OUT prints, after checking its shape."""
    got = json.loads(out)
    assert set(got) == {"decision", "reason"}, got
    assert got["decision"] == "block"
    return got["reason"]


def test_an_unattended_session_is_held_while_an_agent_of_the_plugin_runs(tmp_path):
    """S1. The reason names each running agent of the plugin by its `id` and
    `description`, and the act it asks of the orchestrator; a second agent of
    another kind is not named."""
    repo = opted_in(tmp_path / "repo")
    tasks = [
        agent(ident="a7", what="Frame #1927"),
        agent(kind="agentic:proofer", ident="a8", what="Round 1"),
        agent(kind="general-purpose", ident="a9", what="Look around"),
    ]
    reason = refusal(run(stopped(repo, tasks)))
    for named in ("a7", "Frame #1927", "a8", "Round 1"):
        assert named in reason, (named, reason)
    assert "a9" not in reason and "Look around" not in reason
    assert "docs/running/the-run.md" in reason
    # The wait is short, so a hand-back is taken soon after it arrives: the
    # real path of 2026-12-10 spent 540 seconds in one wait on a 155-second
    # agent under a reason that set no length.
    assert "foreground" in reason and "a minute at most" in reason


@pytest.mark.parametrize("attended", [None, "1", "", "true"])
def test_an_attended_session_is_never_held(tmp_path, attended):
    """S2. Only `0` reads as unattended."""
    repo = opted_in(tmp_path / "repo")
    assert run(stopped(repo), attended=attended) == ""


@pytest.mark.parametrize(
    "tasks",
    [
        [],
        None,
        [{"id": "b1", "type": "shell", "status": "running", "command": "sleep 9"}],
        [agent(kind="general-purpose")],
        [agent(kind="other:xxframer")],
        [agent(kind="agentic:nobody")],
        [agent(kind="agentic:")],
        [agent(status="completed")],
        [agent(status="killed")],
        [{**agent(), "type": "shell"}],
    ],
    ids=[
        "empty",
        "absent",
        "shell",
        "general-purpose",
        "another-plugin",
        "no-definition",
        "bare-prefix",
        "completed",
        "killed",
        "not-a-subagent",
    ],
)
def test_no_running_agent_of_the_plugin_holds_nothing(tmp_path, tasks):
    """S3, and S5 once a stopped agent leaves `running` or the list: an
    empty list, an absent one, a shell task, an agent of another type or
    plugin, a name no definition under `agents/` holds, and an agent that
    no longer runs each let the stop through."""
    repo = opted_in(tmp_path / "repo")
    body = json.loads(stopped(repo))
    if tasks is None:
        del body["background_tasks"]
    else:
        body["background_tasks"] = tasks
    assert run(json.dumps(body)) == ""


@pytest.mark.parametrize(
    "agent_name", ["crafter", "framer", "proofer", "inspector", "tracer"]
)
def test_each_definition_of_the_plugin_holds_the_turn(tmp_path, agent_name):
    """S1. The names of the definitions under `agents/` are the ones the
    hook holds for, whichever one runs."""
    repo = opted_in(tmp_path / "repo")
    tasks = [agent(kind="agentic:" + agent_name)]
    assert refusal(run(stopped(repo, tasks)))


def test_a_repository_outside_the_process_is_held_by_nothing(tmp_path):
    """S4. A `cwd` in no repository, in a repository with no records root,
    and a `cwd` that is not a string each let the stop through."""
    plain = git_repo(tmp_path / "plain")
    outside = tmp_path / "outside"
    outside.mkdir()
    assert run(stopped(plain)) == ""
    assert run(stopped(outside)) == ""
    assert run(json.dumps({**json.loads(stopped(plain)), "cwd": 7})) == ""


def test_a_root_under_the_common_git_directory_holds_the_turn(tmp_path):
    """S1, local mode: the records root stands under the common git
    directory and none in the tree."""
    repo = git_repo(tmp_path / "repo")
    mark_root(repo / ".git" / "agentory")
    assert refusal(run(stopped(repo)))


def test_an_entry_it_cannot_read_leaves_the_running_agent_held(tmp_path):
    """S1 beside S7. An entry of another shape is passed over, and the
    running agent beside it still holds the turn."""
    repo = opted_in(tmp_path / "repo")
    reason = refusal(run(stopped(repo, ["agentic:framer", 7, agent(ident="a3")])))
    assert "a3" in reason


def test_a_repeated_stop_is_refused_again(tmp_path):
    """S6. `stop_hook_active` changes nothing: an orchestrator that tries to
    end its turn again while the agent runs is held again."""
    repo = opted_in(tmp_path / "repo")
    assert refusal(run(stopped(repo, stop_hook_active=True)))


@pytest.mark.parametrize(
    "case",
    [
        "not-json",
        "array",
        "null",
        "empty",
        "other-event",
        "subagent",
        "tasks-not-a-list",
        "entry-not-an-object",
        "fields-of-another-shape",
    ],
)
def test_a_payload_it_cannot_read_holds_nothing(tmp_path, case):
    """S7. A payload that is not a JSON object, another event, a payload a
    subagent's stop carries, a list or an entry of another shape each let
    the stop through."""
    repo = opted_in(tmp_path / "repo")
    body = json.loads(stopped(repo))
    raw = {
        "not-json": "not json",
        "array": "[1]",
        "null": "null",
        "empty": "",
    }.get(case)
    if raw is None:
        if case == "other-event":
            body["hook_event_name"] = "SubagentStop"
        elif case == "subagent":
            body["agent_id"] = "a1"
        elif case == "tasks-not-a-list":
            body["background_tasks"] = {"a1": agent()}
        elif case == "entry-not-an-object":
            body["background_tasks"] = ["agentic:framer"]
        else:
            body["background_tasks"] = [
                {"type": "subagent", "status": "running", "agent_type": 7}
            ]
        raw = json.dumps(body)
    assert run(raw) == ""


def test_a_script_that_raises_exits_0_and_prints_nothing(tmp_path):
    """S8. The script copied where no `lib/` stands beside it raises at its
    import, and the command still exits 0 with nothing printed; the run with
    `lib/` in place refuses, so the copy's silence is the raise."""
    repo = opted_in(tmp_path / "repo")
    alone = tmp_path / "plugin" / "hooks"
    alone.mkdir(parents=True)
    shutil.copy(os.path.join(ROOT, *TARGET.split("/")), alone / SCRIPT)
    shutil.copytree(os.path.join(ROOT, "agents"), tmp_path / "plugin" / "agents")
    argv = command(tmp_path / "plugin", EVENT, script=SCRIPT)
    assert run(stopped(repo), argv=argv) == ""
    assert refusal(run(stopped(repo)))


def test_a_git_that_does_not_start_holds_nothing(tmp_path):
    """S7. With no `git` on the path the hook cannot read the repository,
    and lets the stop through."""
    repo = opted_in(tmp_path / "repo")
    env = {
        k: v for k, v in os.environ.items() if k not in ("CLAUDE_PLUGIN_ROOT", ATTENDED)
    }
    env[ATTENDED] = "0"
    env["PATH"] = str(tmp_path / "empty")
    r = subprocess.run(
        command(ROOT, EVENT, script=SCRIPT),
        input=stopped(repo),
        capture_output=True,
        encoding="utf-8",
        timeout=30,
        env=env,
    )
    assert (r.returncode, r.stdout, r.stderr) == (0, "", "")


test_census = census_case(TARGET)
