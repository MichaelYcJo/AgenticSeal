"""`hooks/spawn-marks-orchestrator.py`: a session that spawns one of the
plugin's agents is marked for its clone (#1905 S9 to S11), the call that
makes the mark prints the session's context once (#2118 S9 to S14), and the
hook exits 0 on every path.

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
    """The hook's stdout for BODY."""
    return start(body, event=EVENT, matcher=MATCHER)


def transcript(where, *contexts):
    """A session transcript at WHERE holding one model call per entry of
    CONTEXTS, in that order, then a user row."""
    rows = [
        {
            "timestamp": f"2026-12-22T00:00:0{n}Z",
            "message": {
                "id": f"m{n}",
                "role": "assistant",
                "usage": {
                    "input_tokens": 1,
                    "cache_creation_input_tokens": 2,
                    "cache_read_input_tokens": context - 3,
                },
            },
        }
        for n, context in enumerate(contexts)
    ]
    rows.append({"timestamp": "2026-12-22T00:01:00Z", "message": {"role": "user"}})
    where.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return str(where)


def line_for(context):
    return (
        f"agentic: this session's context is {context} tokens at its first spawn "
        "of one of the plugin's agents. This line asks nothing and refuses nothing."
    )


def printed(context):
    """The object the hook prints for CONTEXT, written as a count is."""
    return {
        "systemMessage": line_for(context),
        "hookSpecificOutput": {
            "hookEventName": EVENT,
            "additionalContext": line_for(context),
        },
    }


def files_under(where):
    return {
        os.path.relpath(os.path.join(top, name), where)
        for top, _, names in os.walk(where)
        for name in names
    }


def marks(repo):
    """The names of the marks under REPO's common git directory."""
    where = repo / ".git" / "agentic-session-marks"
    return sorted(os.listdir(where)) if where.is_dir() else []


def opted_in(where):
    """A repository at WHERE whose `agentory/` root is marked."""
    repo = git_repo(where)
    mark_root(repo / "agentory")
    return repo


@pytest.mark.parametrize("agent", ["crafter", "framer", "proofer", "inspector"])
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
    """S10, the write fails: a file stands where the directory would. No line
    is printed for a mark that was not made (#2118 S11)."""
    repo = opted_in(tmp_path / "repo")
    (repo / ".git" / "agentic-session-marks").write_text("x", encoding="utf-8")
    path = transcript(tmp_path / "s.jsonl", 500)
    assert run(spawned(repo, transcript_path=path)) == ""


def test_the_first_spawn_prints_the_context_of_the_newest_model_call(tmp_path):
    """#2118 S9, S12, S13, S14. One object, two members, no permission
    decision; the newest call's context, from a transcript that does not yet
    hold the spawning message; and no new file but the mark."""
    repo = opted_in(tmp_path / "repo")
    path = transcript(tmp_path / "s.jsonl", 900_000, 198_203)
    held = (tmp_path / "s.jsonl").read_bytes()
    before = files_under(tmp_path)
    out = run(spawned(repo, transcript_path=path))
    assert out.count("\n") == 1, out
    assert json.loads(out) == printed("198,203")
    assert files_under(tmp_path) - before == {
        os.path.join("repo", ".git", "agentic-session-marks", SESSION)
    }
    assert (tmp_path / "s.jsonl").read_bytes() == held


def test_a_later_spawn_of_the_session_prints_nothing(tmp_path):
    """#2118 S10. And another session of the clone is printed its own."""
    repo = opted_in(tmp_path / "repo")
    path = transcript(tmp_path / "s.jsonl", 500)
    assert run(spawned(repo, transcript_path=path))
    assert run(spawned(repo, "agentic:proofer", transcript_path=path)) == ""
    other = spawned(repo, session="other", transcript_path=path)
    assert json.loads(run(other)) == printed("500")


def test_a_session_an_earlier_release_marked_prints_nothing(tmp_path):
    """#2118 S11. The mark an older build wrote is an empty file."""
    repo = opted_in(tmp_path / "repo")
    where = repo / ".git" / "agentic-session-marks"
    where.mkdir()
    (where / SESSION).write_bytes(b"")
    path = transcript(tmp_path / "s.jsonl", 500)
    assert run(spawned(repo, transcript_path=path)) == ""


@pytest.mark.parametrize("case", ["none", "number", "absent", "directory", "no-call"])
def test_a_transcript_that_gives_no_figure_prints_nothing_and_marks(tmp_path, case):
    """#2118 S11. The mark stands as it did before the hook printed."""
    repo = opted_in(tmp_path / "repo")
    more = {
        "none": {},
        "number": {"transcript_path": 7},
        "absent": {"transcript_path": str(tmp_path / "absent.jsonl")},
        "directory": {"transcript_path": str(tmp_path)},
        "no-call": {"transcript_path": transcript(tmp_path / "s.jsonl")},
    }[case]
    assert run(spawned(repo, **more)) == ""
    assert marks(repo) == [SESSION]


@pytest.mark.parametrize("case", ["subagent", "other-type", "no-root"])
def test_a_call_that_marks_nothing_prints_nothing(tmp_path, case):
    """#2118 S11, with a transcript that holds a figure."""
    build = git_repo if case == "no-root" else opted_in
    repo = build(tmp_path / "repo")
    path = transcript(tmp_path / "s.jsonl", 500)
    body = json.loads(spawned(repo, transcript_path=path))
    if case == "subagent":
        body["agent_id"] = "a1"
    elif case == "other-type":
        body["tool_input"]["subagent_type"] = "general-purpose"
    assert run(json.dumps(body)) == ""
    assert marks(repo) == []


def test_of_spawns_at_once_one_prints(tmp_path):
    """#2118 S10. The spawns of one message arrive together: one prints the
    line, the others print nothing, and each exits 0."""
    repo = opted_in(tmp_path / "repo")
    body = spawned(repo, transcript_path=transcript(tmp_path / "s.jsonl", 500))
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
    assert [(code, err) for code, _, err in results] == [(0, "")] * 8, results
    outputs = [out for _, out, _ in results if out]
    assert [json.loads(out) for out in outputs] == [printed("500")], results
    assert marks(repo) == [SESSION]


test_census = census_case(TARGET)
