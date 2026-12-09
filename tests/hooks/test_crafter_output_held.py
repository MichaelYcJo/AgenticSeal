"""`hooks/crafter-output-held.py`: a crafter's `Bash` output past 6,000
bytes waits in a file under the clone's common git directory, and the
crafter receives the output's first and last lines under a line naming the
file (#1917, `frame/design.md` H1 and H2).

The cases run the hook's command as `hooks/hooks.json` spells it, through
`tests/hooks/test_core_start.py#start`, at the `PostToolUse` entry matched
to `Bash`, in repositories git made, with no stand-in for git. The
registration is held by `tests/behaviour/test_chain_hooks_hardening.py`.
Each scenario named below is a row of the work item's *User scenarios &
acceptance*.
"""

import json
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

import pytest
from conftest import ROOT, census_case, git_repo, symlink_or_skip
from test_core_start import command, start

TARGET = "hooks/crafter-output-held.py"

EVENT = "PostToolUse"
MATCHER = "Bash"
CRAFTER = "agentic:crafter"
AGENT = "a1b2c3d4e5f6a7b8c"
TOOL = "toolu_01ABCDEFGHIJKLMNOPQRSTUV"

# H1's threshold and the bytes kept, and H2's age, as the frame states them.
THRESHOLD = 6_000
KEPT = 2_000
DAY = 24 * 60 * 60
AGE = 7 * DAY

# H1's first line: the whole output's byte count and the held file's path.
FIRST = re.compile(r"Output held: ([0-9]+) bytes at (.+)")
# The line between the first and the last lines, which counts what it left
# out; its wording is the build's.
LEFT_OUT = re.compile(r"\[([0-9]+) lines?, ([0-9]+) bytes, left out here; .*\]")


def ran(cwd, stdout, stderr="", **more):
    """The `PostToolUse` payload of a crafter's `Bash` call run from CWD
    whose output was STDOUT and STDERR, with MORE replacing its fields."""
    body = {
        "session_id": "11111111-aaaa-2222-bbbb-333333333333",
        "hook_event_name": EVENT,
        "agent_id": AGENT,
        "agent_type": CRAFTER,
        "cwd": str(cwd),
        "tool_name": "Bash",
        "tool_use_id": TOOL,
        "tool_input": {"command": "bin/test tests -q", "description": "d"},
        "tool_response": {
            "stdout": stdout,
            "stderr": stderr,
            "interrupted": False,
            "isImage": False,
            "noOutputExpected": False,
        },
    }
    body.update(more)
    return json.dumps(body)


def run(body, cwd=None, env=None):
    """The hook's stdout for BODY. `start` asserts the exit code 0 and an
    empty stderr; ENV, where given, is the whole environment."""
    if env is None:
        return start(body, event=EVENT, matcher=MATCHER, cwd=cwd)
    done = subprocess.run(
        command(ROOT, EVENT, MATCHER),
        input=body,
        capture_output=True,
        encoding="utf-8",
        timeout=60,
        env=env,
    )
    assert (done.returncode, done.stderr) == (0, ""), (done.returncode, done.stderr)
    return done.stdout


def updated(out):
    """The `updatedToolOutput` of the object OUT holds whole, and nothing
    else."""
    said = json.loads(out)
    assert list(said) == ["hookSpecificOutput"], said
    held = said["hookSpecificOutput"]
    assert sorted(held) == ["hookEventName", "updatedToolOutput"], held
    assert held["hookEventName"] == EVENT, held
    return held["updatedToolOutput"]


def where(repo, agent=AGENT, tool=TOOL):
    """H2's path for the call TOOL of AGENT in the clone at REPO."""
    common = os.path.realpath(str(repo / ".git"))
    return os.path.join(common, "agentic-held", agent, tool + ".txt")


def held_files(repo):
    """Every file under REPO's `agentic-held/`, as paths under it."""
    root = repo / ".git" / "agentic-held"
    found = []
    for at, _, files in os.walk(str(root)):
        found += [os.path.relpath(os.path.join(at, f), str(root)) for f in files]
    return sorted(found)


def numbered(count):
    """COUNT lines `line <n>`, each ending in a newline."""
    return "".join(f"line {n}\n" for n in range(1, count + 1))


def parts(text):
    """H1's TEXT as `(n, path, head, left, tail)`: the first line's count
    and path, the lines before the line that counts what was left out, its
    two counts, and the lines after it."""
    first, rest = text.split("\n", 1)
    m = FIRST.fullmatch(first)
    assert m, first
    lines = rest.split("\n")
    (at,) = [i for i, line in enumerate(lines) if LEFT_OUT.fullmatch(line)]
    counts = LEFT_OUT.fullmatch(lines[at])
    head = "\n".join(lines[:at]) + "\n"
    tail = "\n".join(lines[at + 1 :])
    return int(m[1]), m[2], head, (int(counts[1]), int(counts[2])), tail


class Test_held:
    """*Long output held*, *Last lines kept* and *Concurrent calls*."""

    def test_a_crafters_long_output_waits_in_the_file_and_the_crafter_gets_h1(
        self, tmp_path
    ):
        """*Long output held*. The result's `stdout` opens with H1's first
        line, naming the byte count of `stdout` and `stderr` together and
        H2's path; the file holds `stdout` then `stderr`; the result's
        `stderr` is empty and its other fields keep their values."""
        repo = git_repo(tmp_path / "repo")
        out, err = numbered(500), "warning: x\n" * 300
        size = len((out + err).encode("utf-8"))
        assert out.encode("utf-8") and size > THRESHOLD
        body = json.loads(ran(repo, out, err))
        body["tool_response"]["interrupted"] = True
        result = updated(run(json.dumps(body)))
        n, path, _, _, _ = parts(result["stdout"])
        assert (n, path) == (size, where(repo))
        with open(path, "rb") as f:
            assert f.read() == (out + err).encode("utf-8")
        assert result["stderr"] == ""
        assert {k: v for k, v in result.items() if k not in ("stdout", "stderr")} == {
            "interrupted": True,
            "isImage": False,
            "noOutputExpected": False,
        }

    def test_the_first_and_last_lines_stay_within_2000_bytes_and_the_count_is_whole(
        self, tmp_path
    ):
        """*Last lines kept*. The command ends in `echo $?`, so its last line
        is the exit code, which stands last; the first line stands first;
        the lines shown hold at most 2,000 bytes, and the line between
        them counts the lines and bytes left out, which with the lines
        shown make the whole."""
        repo = git_repo(tmp_path / "repo")
        out = numbered(3000) + "0\n"
        body = json.loads(ran(repo, out))
        body["tool_input"]["command"] = "bin/test tests -q >/dev/null 2>&1; echo $?"
        n, _, head, (lines, size), tail = parts(
            updated(run(json.dumps(body)))["stdout"]
        )
        assert head.startswith("line 1\nline 2\n"), head
        assert tail.endswith("line 3000\n0\n"), tail
        shown = len(head.encode("utf-8")) + len(tail.encode("utf-8"))
        assert shown <= KEPT, shown
        assert shown > KEPT - 20, shown
        assert size + shown == n
        assert lines + head.count("\n") + tail.count("\n") == out.count("\n")

    def test_a_line_longer_than_what_is_kept_is_cut_at_a_character(self, tmp_path):
        """*Last lines kept*, a line no budget holds whole: a run of
        three-byte characters with no newline keeps its start and its end,
        cut where a character begins, within 2,000 bytes."""
        repo = git_repo(tmp_path / "repo")
        out = "가" * 2_100
        n, _, head, (_, size), tail = parts(updated(run(ran(repo, out)))["stdout"])
        assert n == 6_300
        assert set(head) == {"가", "\n"} and set(tail) == {"가"}, (head, tail)
        shown = len(head.rstrip("\n").encode("utf-8")) + len(tail.encode("utf-8"))
        assert KEPT - 6 <= shown <= KEPT, shown
        assert size == n - shown

    def test_the_threshold_counts_bytes_not_characters(self, tmp_path):
        """*Long output held* at its edge: 6,000 bytes pass whole, 6,001
        are held, and 2,001 three-byte characters, 6,003 bytes, are held."""
        repo = git_repo(tmp_path / "repo")
        assert run(ran(repo, "x" * 5_999 + "\n")) == ""
        assert held_files(repo) == []
        assert FIRST.match(updated(run(ran(repo, "x" * 6_000 + "\n")))["stdout"])
        other = json.loads(ran(repo, "가" * 2_001))
        other["tool_use_id"] = "toolu_02"
        n, _, _, _, _ = parts(updated(run(json.dumps(other)))["stdout"])
        assert n == 6_003

    def test_a_linked_worktree_holds_under_the_clones_common_directory(self, tmp_path):
        """H2: a crafter working in a linked worktree holds its output under
        the common git directory, not under the worktree's `.git` file."""
        repo = git_repo(tmp_path / "repo")
        linked = tmp_path / "linked"
        subprocess.run(
            ["git", "-C", str(repo), "worktree", "add", "-q", "-b", "b", str(linked)],
            check=True,
            capture_output=True,
        )
        (linked / "sub").mkdir()
        _, path, _, _, _ = parts(
            updated(run(ran(linked / "sub", numbered(1000))))["stdout"]
        )
        assert path == where(repo)

    def test_calls_at_once_each_hold_their_own_file(self, tmp_path):
        """*Concurrent calls*: parallel calls of one crafter and calls of two
        crafters in one clone each write the file of their own `agent_id`
        and `tool_use_id`, and each result names its own."""
        repo = git_repo(tmp_path / "repo")
        calls = [
            (a, f"toolu_{n:02d}") for a in ("agent-one", "agent-two") for n in range(4)
        ]
        bodies = []
        for agent, tool in calls:
            body = json.loads(ran(repo, f"{agent} {tool}\n" + numbered(1000)))
            body.update(agent_id=agent, tool_use_id=tool)
            bodies.append(json.dumps(body))
        with ThreadPoolExecutor(8) as pool:
            results = list(pool.map(run, bodies))
        for (agent, tool), out in zip(calls, results, strict=True):
            _, path, head, _, _ = parts(updated(out)["stdout"])
            assert path == where(repo, agent, tool)
            assert head.startswith(f"{agent} {tool}\n"), head
        assert held_files(repo) == sorted(os.path.join(a, t + ".txt") for a, t in calls)


class Test_passed:
    """*Short output, other parties*, *A held file read again*, *Hold fails
    open* and *Older harness*: the hook prints nothing and writes no file."""

    @pytest.mark.parametrize(
        "agent_type", [None, "agentic:proofer", "probe:crafter", "agentic:crafter2"]
    )
    def test_another_party_or_no_agent_type_gets_its_output_whole(
        self, tmp_path, agent_type
    ):
        """*Short output, other parties* and *Older harness*: a payload with
        no `agent_type`, as the main session's and an older harness's are,
        and one of another agent, print nothing."""
        repo = git_repo(tmp_path / "repo")
        body = json.loads(ran(repo, numbered(2000)))
        if agent_type is None:
            del body["agent_type"]
        else:
            body["agent_type"] = agent_type
        assert run(json.dumps(body)) == ""
        assert held_files(repo) == []

    def test_a_command_that_names_a_held_file_gets_its_output_whole(self, tmp_path):
        """*A held file read again*: the crafter reads the file H1 named,
        and its output reaches it whole, so a read of a held file never
        yields a second held file."""
        repo = git_repo(tmp_path / "repo")
        _, path, _, _, _ = parts(updated(run(ran(repo, numbered(2000))))["stdout"])
        body = json.loads(ran(repo, numbered(2000)))
        body["tool_use_id"] = "toolu_02"
        body["tool_input"]["command"] = "sed -n '1,2000p' " + path
        assert run(json.dumps(body)) == ""
        assert held_files(repo) == [os.path.join(AGENT, TOOL + ".txt")]

    @pytest.mark.parametrize("body", ["not json", "[1]", "null", "", "{}"])
    def test_a_payload_that_is_not_an_object_prints_nothing(self, body):
        """*Hold fails open*. `start` asserts exit 0 and an empty stderr."""
        assert run(body) == ""

    @pytest.mark.parametrize(
        "case",
        [
            "other-tool",
            "response-text",
            "stdout-none",
            "no-stderr",
            "image",
            "command-list",
            "agent-path",
            "tool-path",
            "agent-none",
            "cwd-none",
            "cwd-relative",
        ],
    )
    def test_a_field_of_another_shape_prints_nothing(self, tmp_path, case):
        """*Hold fails open*: a field of another shape, an image result, an
        `agent_id` or `tool_use_id` that cannot name a file, and a relative
        `cwd`, read from where the process starts, which is the repository's
        parent here."""
        repo = git_repo(tmp_path / "repo")
        body = json.loads(ran(repo, numbered(2000)))
        if case == "other-tool":
            body["tool_name"] = "PowerShell"
        elif case == "response-text":
            body["tool_response"] = numbered(2000)
        elif case == "stdout-none":
            body["tool_response"]["stdout"] = None
            body["tool_response"]["stderr"] = numbered(2000)
        elif case == "no-stderr":
            del body["tool_response"]["stderr"]
        elif case == "image":
            body["tool_response"]["isImage"] = True
        elif case == "command-list":
            body["tool_input"]["command"] = ["bin/test", "tests"]
        elif case == "agent-path":
            body["agent_id"] = "../x"
        elif case == "tool-path":
            # Two levels up from the crafter's directory: the common git
            # directory itself, which stands there to be written in.
            body["tool_use_id"] = "../../x"
        elif case == "agent-none":
            body["agent_id"] = None
        elif case == "cwd-none":
            body["cwd"] = 7
        else:
            body["cwd"] = "repo"
        assert run(json.dumps(body), cwd=tmp_path) == ""
        assert held_files(repo) == []
        assert not (repo / ".git" / "x").exists()
        assert not (repo / ".git" / "x.txt").exists()

    def test_a_cwd_in_no_repository_prints_nothing(self, tmp_path):
        """*Hold fails open*: a `cwd` in no git repository, and one that is
        not there. The process starts outside any repository too, so a hold
        against no common git directory would show there."""
        outside = tmp_path / "outside"
        outside.mkdir()
        assert run(ran(outside, numbered(2000)), cwd=outside) == ""
        assert run(ran(tmp_path / "gone", numbered(2000)), cwd=outside) == ""
        assert os.listdir(str(outside)) == []

    def test_a_git_that_does_not_start_prints_nothing(self, tmp_path):
        """*Hold fails open*: no `git` on the `PATH`."""
        repo = git_repo(tmp_path / "repo")
        bare = tmp_path / "bare"
        bare.mkdir()
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PLUGIN_ROOT"}
        env["PATH"] = str(bare)
        assert run(ran(repo, numbered(2000)), env=env) == ""
        assert held_files(repo) == []

    @pytest.mark.parametrize("at", ["held", "agent"])
    def test_a_directory_that_cannot_be_made_prints_nothing(self, tmp_path, at):
        """*Hold fails open*: a file stands where `agentic-held/`, or the
        crafter's directory under it, would."""
        repo = git_repo(tmp_path / "repo")
        held = repo / ".git" / "agentic-held"
        if at == "held":
            held.write_text("x", encoding="utf-8")
        else:
            held.mkdir()
            (held / AGENT).write_text("x", encoding="utf-8")
        assert run(ran(repo, numbered(2000))) == ""

    def test_a_held_file_already_there_is_not_written_over(self, tmp_path):
        """*Hold fails open*: the file of the call stands already, so the
        call prints nothing and leaves the file as it was."""
        repo = git_repo(tmp_path / "repo")
        path = where(repo)
        os.makedirs(os.path.dirname(path))
        with open(path, "w", encoding="utf-8") as f:
            f.write("before\n")
        assert run(ran(repo, numbered(2000))) == ""
        with open(path, encoding="utf-8") as f:
            assert f.read() == "before\n"

    @pytest.mark.parametrize("at", ["held", "agent", "file"])
    def test_a_link_on_the_held_path_is_not_followed(self, tmp_path, at):
        """*Hold fails open*: a link at `agentic-held/`, at the crafter's
        directory or at the call's file can name a place outside the clone,
        so the hook writes nothing through it and prints nothing."""
        repo = git_repo(tmp_path / "repo")
        outside = tmp_path / "outside"
        outside.mkdir()
        held = repo / ".git" / "agentic-held"
        if at == "held":
            symlink_or_skip(str(outside), str(held), directory=True)
        else:
            held.mkdir()
        if at == "agent":
            symlink_or_skip(str(outside), str(held / AGENT), directory=True)
        elif at == "file":
            (held / AGENT).mkdir()
            symlink_or_skip(str(outside / "t.txt"), str(held / AGENT / (TOOL + ".txt")))
        assert run(ran(repo, numbered(2000))) == ""
        assert os.listdir(str(outside)) == []


class Test_aged:
    """*Held files age out*."""

    def test_a_hold_removes_each_held_file_older_than_7_days_and_keeps_the_rest(
        self, tmp_path
    ):
        """Files of 8 days go, of 6 days stay, under any crafter's
        directory; a crafter's directory left empty whose own last change
        is older than the age goes, and a young one stays."""
        repo = git_repo(tmp_path / "repo")
        held = repo / ".git" / "agentic-held"
        now = time.time()
        ages = {
            "old-agent/t1.txt": 8,
            "old-agent/t2.txt": 6,
            "gone-agent/t3.txt": 8,
            "young-agent/t4.txt": 8,
        }
        for rel, days in ages.items():
            path = held.joinpath(*rel.split("/"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x\n", encoding="utf-8")
            os.utime(str(path), (now - days * DAY, now - days * DAY))
        for name, days in (("old-agent", 8), ("gone-agent", 8), ("young-agent", 1)):
            os.utime(str(held / name), (now - days * DAY, now - days * DAY))
        assert FIRST.match(updated(run(ran(repo, numbered(2000))))["stdout"])
        assert held_files(repo) == [
            os.path.join(AGENT, TOOL + ".txt"),
            os.path.join("old-agent", "t2.txt"),
        ]
        assert sorted(os.listdir(str(held))) == sorted(
            [AGENT, "old-agent", "young-agent"]
        )

    def test_a_call_that_holds_nothing_removes_nothing(self, tmp_path):
        """H2: the age is read when the hook next holds an output, so a
        short output leaves an old file where it stands."""
        repo = git_repo(tmp_path / "repo")
        old = repo / ".git" / "agentic-held" / "old-agent" / "t1.txt"
        old.parent.mkdir(parents=True)
        old.write_text("x\n", encoding="utf-8")
        then = time.time() - 8 * DAY
        os.utime(str(old), (then, then))
        assert run(ran(repo, "short\n")) == ""
        assert old.exists()


test_census = census_case(TARGET)
