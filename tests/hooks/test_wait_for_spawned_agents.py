"""`hooks/wait-for-spawned-agents.py`: an unattended session's turn does not
end while one of the plugin's agents it spawned runs (#1927 S1 to S8), and the
hook exits 0 on every path.

The refusal gives a wait that ends at the hand-back (#2148 S2 to S6, S8 and
S11). Those cases lay the transcripts out as the harness does and run the
command the hook printed through a POSIX shell.

The cases run the hook's command as `hooks/hooks.json` spells it, at the
`Stop` entry that names the script, through
`tests/hooks/test_core_start.py#command`, with the payload on stdin and
`CLAUDE_CODE_SESSION_ATTENDED` set as each case says.
"""

import json
import os
import re
import shlex
import shutil
import subprocess
import threading

import pytest
from conftest import ROOT, census_case, git_repo, mark_root, posix_row_shell_or_skip
from test_core_start import command
from test_spawn_marks_orchestrator import opted_in

TARGET = "hooks/wait-for-spawned-agents.py"

EVENT = "Stop"
SCRIPT = "wait-for-spawned-agents.py"
ATTENDED = "CLAUDE_CODE_SESSION_ATTENDED"
SELF = os.path.basename(__file__)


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
    # #2148 S6: the payload names no transcript, so nothing can end a wait at
    # the hand-back, and the wait stays short. The real path of 2026-12-10
    # spent 540 seconds in one blind wait on a 155-second agent under a reason
    # that set no length.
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


@pytest.mark.parametrize("agent_name", ["crafter", "framer", "proofer", "inspector"])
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


def compact(value):
    """VALUE as JSON with no space after a colon or a comma, as a transcript
    holds it."""
    return json.dumps(value, separators=(",", ":"))


def tool_result(text):
    """A `user` record holding TEXT as a tool call's result."""
    part = {"type": "tool_result", "content": [{"type": "text", "text": text}]}
    return compact({"type": "user", "message": {"content": [part]}})


# The line Claude Code writes when an agent's hand-back succeeds, whose result
# is JSON held in a string, and the record a resume writes.
HAND_BACK = tool_result(
    compact({"success": True, "message": "Report delivered to your caller."})
)
RESUME = json.dumps({"type": "user", "message": "one more thing"})
ASSISTANT = json.dumps({"type": "assistant", "message": "working"})


def session(tmp_path):
    """The session transcript's path, under a directory whose name a shell
    must be given quoted."""
    return tmp_path / "it's a project" / "s1.jsonl"


def transcript(tmp_path, ident, *lines):
    """The agent IDENT's transcript beside `session`, holding LINES."""
    path = session(tmp_path).parent / "s1" / "subagents" / f"agent-{ident}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
    return path


def held(tmp_path, *idents, **more):
    """The reason of the refusal for the running agents IDENTS of `session`."""
    repo = opted_in(tmp_path / "repo")
    more.setdefault("transcript_path", str(session(tmp_path)))
    tasks = [agent(ident=i) for i in idents or ("a1",)]
    return refusal(run(stopped(repo, tasks, **more)))


def command_of(reason):
    """The one command the reason gives."""
    (found,) = re.findall(r"set to 600000: `(.+?)` It ends", reason)
    return found


def waited(command, meanwhile=None, limit=30):
    """Run COMMAND to its end within LIMIT seconds. Where MEANWHILE is a
    (file, line) pair, append the line to the file one second in, and check
    that the command did not end before it."""
    shell = posix_row_shell_or_skip()
    added = threading.Event()

    def add():
        with open(meanwhile[0], "a", encoding="utf-8") as handle:
            handle.write(meanwhile[1] + "\n")
        added.set()

    timer = threading.Timer(1, add)
    if meanwhile:
        timer.start()
    try:
        done = shell(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=limit,
        )
        assert done.returncode == 0, done.returncode
        assert added.is_set() or not meanwhile, "ended before the hand-back"
    finally:
        timer.cancel()


def test_the_refusal_gives_one_wait_that_ends_at_the_hand_back(tmp_path):
    """#2148 S2 and S8. The command, the timeout to give the call, and the
    bound that ends the wait where an agent ends with no hand-back; no wait
    of a minute. The next spawn is named a foreground call."""
    transcript(tmp_path, "a1", ASSISTANT)
    reason = held(tmp_path)
    assert '[ "$i" -ge 540 ]' in command_of(reason)
    assert "after 540 seconds" in reason
    assert "a minute" not in reason
    assert "run_in_background set to false" in reason


def test_the_command_holds_no_backslash_a_model_could_drop(tmp_path):
    """#2148 S13. A session that copied the command dropped a backslash from
    it and waited past the hand-back. The transcript's path is left out of
    the check, since on Windows it holds backslashes of its own."""
    path = transcript(tmp_path, "a1", ASSISTANT)
    command = command_of(held(tmp_path))
    stem = str(session(tmp_path))[: -len(".jsonl")]
    file = shlex.quote(f"{stem}/subagents/agent-a1.jsonl")
    assert file in command
    assert "\\" not in command.replace(file, "")
    waited(command, meanwhile=(path, HAND_BACK))


@pytest.mark.parametrize("mention", ["note: (Report", "at 10:5 Report"])
def test_a_mention_with_a_space_before_the_phrase_is_no_hand_back(tmp_path, mention):
    """#2148 S3. Of the two characters between the colon and the phrase
    neither is a space, so prose that mentions the phrase does not end the
    wait."""
    text = mention + " delivered to your caller"
    path = transcript(tmp_path, "a1", ASSISTANT, tool_result(text), ASSISTANT)
    waited(command_of(held(tmp_path)), meanwhile=(path, HAND_BACK))


def test_the_wait_ends_when_the_agent_hands_back(tmp_path):
    """#2148 S3."""
    path = transcript(tmp_path, "a1", ASSISTANT)
    waited(command_of(held(tmp_path)), meanwhile=(path, HAND_BACK))


def test_an_earlier_hand_back_of_a_resumed_agent_does_not_end_the_wait(tmp_path):
    """#2148 S4."""
    path = transcript(tmp_path, "a1", ASSISTANT, HAND_BACK, RESUME, ASSISTANT)
    waited(command_of(held(tmp_path)), meanwhile=(path, HAND_BACK))


def test_one_command_ends_at_the_first_of_several_hand_backs(tmp_path):
    """#2148 S5: the second agent hands back and the first does not."""
    transcript(tmp_path, "a1", ASSISTANT)
    second = transcript(tmp_path, "a2", ASSISTANT)
    command = command_of(held(tmp_path, "a1", "a2"))
    waited(command, meanwhile=(second, HAND_BACK))


@pytest.mark.parametrize("after", [(ASSISTANT,), (RESUME, ASSISTANT)])
@pytest.mark.parametrize("read_file", [TARGET, "tests/hooks/" + SELF])
def test_an_agent_that_read_the_hooks_file_has_not_handed_back(
    tmp_path, read_file, after
):
    """#2148 S12. A `user` record holds the text of the hook or of this module.
    Where it is the last one the command must not take it for a new hand-back,
    and where a later one follows the hook must not count it as an earlier
    one, or the command would miss the agent's own."""
    with open(os.path.join(ROOT, *read_file.split("/")), encoding="utf-8") as f:
        text = f.read()
    path = transcript(tmp_path, "a1", ASSISTANT, tool_result(text), *after)
    waited(command_of(held(tmp_path)), meanwhile=(path, HAND_BACK))


@pytest.mark.parametrize(
    "lines",
    [
        (ASSISTANT, HAND_BACK, ASSISTANT, '{"type": "us', "7", "[" * 100000),
        (ASSISTANT, HAND_BACK, RESUME, ASSISTANT, HAND_BACK),
    ],
    ids=["first-run", "after-a-resume"],
)
def test_a_hand_back_that_lands_before_the_hook_reads_ends_at_once(tmp_path, lines):
    """#2148 S11. No `user` record follows the last hand-back, so it is not
    counted as an earlier one, and the command ends at its first look. The
    limit is below the one sleep of 5 seconds. A line that does not parse, one
    that parses to no object and one nested too deep to parse are no `user`
    record."""
    transcript(tmp_path, "a1", *lines)
    waited(command_of(held(tmp_path)), limit=4)


@pytest.mark.parametrize(
    "case",
    [
        "no-transcript-path",
        "path-not-a-string",
        "path-not-jsonl",
        "path-with-a-nul",
        "id-not-a-string",
        "id-with-a-slash",
        "id-with-a-backslash",
        "missing-file",
        "not-a-file",
        "one-of-two-missing",
    ],
)
def test_an_unreadable_transcript_keeps_the_short_wait(tmp_path, case):
    """#2148 S6. The cases on the suffix and on the id put a file where the
    hook would look without its check."""
    path = transcript(tmp_path, "a1", ASSISTANT)
    idents, more = ["a1"], {}
    if case == "no-transcript-path":
        more["transcript_path"] = None
    elif case == "path-not-a-string":
        more["transcript_path"] = [str(session(tmp_path))]
    elif case == "path-not-jsonl":
        more["transcript_path"] = str(session(tmp_path).with_suffix(".trace"))
    elif case == "path-with-a-nul":
        more["transcript_path"] = "s\0.jsonl"
    elif case == "id-not-a-string":
        transcript(tmp_path, "7", ASSISTANT)
        idents = [7]
    elif case == "id-with-a-slash":
        (path.parent / "agent-x").mkdir()
        (path.parent / "b.jsonl").write_text(ASSISTANT, encoding="utf-8")
        idents = ["x/../b"]
    elif case == "id-with-a-backslash":
        (path.parent / "agent-b").mkdir()
        transcript(tmp_path, "b\\c", ASSISTANT)
        idents = ["b\\c"]
    elif case == "missing-file":
        idents = ["a2"]
    elif case == "not-a-file":
        path.unlink()
        path.mkdir()
    else:
        idents = ["a1", "a2"]
    reason = held(tmp_path, *idents, **more)
    assert "one short foreground command, a minute at most." in reason
    assert "600000" not in reason and "grep" not in reason


test_census = census_case(TARGET)
