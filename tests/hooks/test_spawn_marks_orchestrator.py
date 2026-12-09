"""`hooks/spawn-marks-orchestrator.py`: a session that spawns one of the
plugin's agents is marked for its clone (#1905 S9 to S11), and the hook
prints nothing and exits 0 on every path.

The cases run the hook's command as `hooks/hooks.json` spells it, through
`tests/hooks/test_core_start.py#start`, at the `PreToolUse` entry matched to
`Agent`. What the mark does is `tests/hooks/test_ask_under_automation.py`'s.
"""

import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

import pytest
from conftest import ROOT, census_case, git_repo, load, mark_root
from test_core_start import command, start

TARGET = "hooks/spawn-marks-orchestrator.py"

hook = load(TARGET, "agentic_spawn_marks_orchestrator")

EVENT = "PreToolUse"
MATCHER = "Agent"
SESSION = "11111111-aaaa-2222-bbbb-333333333333"


def spawned(cwd, kind="agentic:crafter", session=SESSION, **more):
    """The `PreToolUse` payload of an `Agent` call of SESSION from CWD."""
    body = {
        "session_id": session,
        "cwd": str(cwd),
        "hook_event_name": EVENT,
        "tool_name": "Agent",
        "tool_input": {"subagent_type": kind, "prompt": "p"},
    }
    body.update(more)
    return json.dumps(body)


def run(body):
    """The hook's stdout for BODY, which is nothing."""
    return start(body, event=EVENT, matcher=MATCHER)


def marks(repo):
    """The names of the marks under REPO's common git directory."""
    where = repo / ".git" / "agentic-session-marks"
    return sorted(os.listdir(where)) if where.is_dir() else []


def opted_in(where):
    """A repository at WHERE whose `agentory/` root is marked."""
    repo = git_repo(where)
    mark_root(repo / "agentory")
    return repo


@pytest.mark.parametrize(
    "agent", ["crafter", "framer", "proofer", "inspector", "tracer"]
)
def test_a_spawn_of_each_definition_marks_its_session(tmp_path, agent):
    """S9. The names of the definitions under `agents/` are the ones the
    hook accepts, whichever one is spawned."""
    repo = opted_in(tmp_path / "repo")
    assert run(spawned(repo, "agentic:" + agent)) == ""
    assert marks(repo) == [SESSION]


def test_a_spawn_from_a_linked_worktree_marks_the_clones_common_directory(tmp_path):
    """S9, on the real path: the mark stands where the clone's other
    worktrees read it, under the common git directory, not under the linked
    worktree's own `.git` file."""
    repo = opted_in(tmp_path / "repo")
    linked = tmp_path / "linked"
    subprocess.run(
        ["git", "-C", str(repo), "worktree", "add", "-q", "-b", "b", str(linked)],
        check=True,
        capture_output=True,
    )
    mark_root(linked / "agentory")
    assert run(spawned(linked)) == ""
    assert marks(repo) == [SESSION]


def test_a_spawn_marks_where_the_root_is_under_the_common_git_directory(tmp_path):
    """S9, local mode: the records root stands under the common git
    directory and none in the tree, and the spawn still marks its session.
    Seen red with the hook's root test reading only `<top>/agentory`."""
    repo = git_repo(tmp_path / "repo")
    mark_root(repo / ".git" / "agentory")
    assert not (repo / "agentory").exists()
    assert run(spawned(repo)) == ""
    assert marks(repo) == [SESSION]


@pytest.mark.parametrize(
    "case",
    ["subagent", "other-type", "no-type", "another-plugin", "no-agent-file", "bare"],
)
def test_a_payload_that_is_not_a_spawn_of_the_plugins_agent_marks_nothing(
    tmp_path, case
):
    """S10. An `agent_id`, another `subagent_type`, none, another plugin's,
    a name no definition under `agents/` holds, and the bare prefix each
    write no mark."""
    repo = opted_in(tmp_path / "repo")
    body = json.loads(spawned(repo))
    if case == "subagent":
        body["agent_id"] = "a1"
    elif case == "other-type":
        body["tool_input"]["subagent_type"] = "general-purpose"
    elif case == "no-type":
        del body["tool_input"]["subagent_type"]
    elif case == "another-plugin":
        # Eight characters before `crafter`, the length of the prefix, so a
        # hook that cut them without reading them would accept it.
        body["tool_input"]["subagent_type"] = "other:xxcrafter"
    elif case == "no-agent-file":
        body["tool_input"]["subagent_type"] = "agentic:nobody"
    else:
        body["tool_input"]["subagent_type"] = "agentic:"
    assert run(json.dumps(body)) == ""
    assert marks(repo) == []


@pytest.mark.parametrize("session", [None, "", "../x", "a/b", 7])
def test_a_session_id_that_cannot_name_a_file_marks_nothing(tmp_path, session):
    """S10."""
    repo = opted_in(tmp_path / "repo")
    body = json.loads(spawned(repo))
    body["session_id"] = session
    assert run(json.dumps(body)) == ""
    assert marks(repo) == []


def test_a_repository_with_no_root_or_no_repository_marks_nothing(tmp_path):
    """S10. A `cwd` in no repository, one in a repository with no records
    root, and a `cwd` that is not a string write no mark."""
    plain = git_repo(tmp_path / "plain")
    outside = tmp_path / "outside"
    outside.mkdir()
    assert run(spawned(plain)) == ""
    assert run(spawned(outside)) == ""
    assert run(json.dumps({**json.loads(spawned(plain)), "cwd": 7})) == ""
    assert marks(plain) == []


@pytest.mark.parametrize("body", ["not json", "[1]", "null", ""])
def test_a_payload_that_is_not_an_object_prints_nothing(body):
    """S10. The hook prints nothing, writes nothing to stderr and exits 0
    (`start` asserts the last two)."""
    assert run(body) == ""


def test_spawns_at_once_leave_one_mark_and_each_exits_0(tmp_path):
    """S11. Several payloads of one session arrive together, as the spawns
    of one message do: each exits 0 with no stderr and the mark stands
    once."""
    repo = opted_in(tmp_path / "repo")
    body = spawned(repo)
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PLUGIN_ROOT"}

    def one(_):
        done = subprocess.run(
            command(ROOT, EVENT, MATCHER),
            input=body,
            capture_output=True,
            encoding="utf-8",
            timeout=60,
            env=env,
        )
        return done.returncode, done.stdout, done.stderr

    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(one, range(8)))
    assert results == [(0, "", "")] * 8, results
    assert marks(repo) == [SESSION]


def test_the_hook_exits_0_where_the_marks_directory_cannot_be_made(tmp_path):
    """S10, the write fails: a file stands where the directory would."""
    repo = opted_in(tmp_path / "repo")
    (repo / ".git" / "agentic-session-marks").write_text("x", encoding="utf-8")
    assert run(spawned(repo)) == ""


test_census = census_case(TARGET)
