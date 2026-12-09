"""`hooks/crafter-reads-in-a-row.py`: a crafter whose third batch in a row
holds one call that only reads receives the line `Reads in a row:` once
(#1917, `frame/design.md` H3).

The cases run the hook's command as `hooks/hooks.json` spells it, through
`tests/hooks/test_core_start.py#start`, at the `PostToolBatch` entry, in
repositories git made, with no stand-in for git. The registration is held by
`tests/behaviour/test_chain_hooks_hardening.py`. Each scenario named below is
a row of the work item's *User scenarios & acceptance*.
"""

import json
import os
import subprocess
import time

import pytest
from conftest import ROOT, census_case, git_repo, symlink_or_skip
from test_core_start import command, start

TARGET = "hooks/crafter-reads-in-a-row.py"

EVENT = "PostToolBatch"
CRAFTER = "agentic:crafter"
AGENT = "a1b2c3d4e5f6a7b8c"
DAY = 24 * 60 * 60

# H3's opening words, which the A/B reading counts.
OPENS = "Reads in a row:"


def call(tool="Read", **given):
    """One entry of a batch's `tool_calls`: TOOL with the input GIVEN, or
    the input each tool's read takes."""
    inputs = {
        "Read": {"file_path": "/r/a.py"},
        "Grep": {"pattern": "x", "path": "/r"},
        "Glob": {"pattern": "**/*.py"},
        "Bash": {"command": "sed -n 1,40p a.py"},
        "Edit": {"file_path": "/r/a.py", "old_string": "a", "new_string": "b"},
        "Write": {"file_path": "/r/b.py", "content": "b\n"},
    }
    return {
        "tool_name": tool,
        "tool_input": given or inputs[tool],
        "tool_use_id": "toolu_01",
        "tool_response": "1\tx\n",
    }


def bash(text):
    """One `Bash` entry whose command is TEXT."""
    return call("Bash", command=text)


def batch(cwd, *calls, **more):
    """The `PostToolBatch` payload of a crafter's batch CALLS made from CWD,
    with MORE replacing its fields."""
    body = {
        "session_id": "11111111-aaaa-2222-bbbb-333333333333",
        "transcript_path": "/x/11111111-aaaa-2222-bbbb-333333333333.jsonl",
        "hook_event_name": EVENT,
        "permission_mode": "default",
        "agent_id": AGENT,
        "agent_type": CRAFTER,
        "cwd": str(cwd),
        "tool_calls": list(calls),
    }
    body.update(more)
    return json.dumps(body)


def run(body, cwd=None):
    """The hook's stdout for BODY. `start` asserts the exit code 0 and an
    empty stderr."""
    return start(body, event=EVENT, cwd=cwd)


def said(out):
    """H3's text in the object OUT, which holds that and nothing else: no
    `decision`, `continue` or `stopReason`."""
    told = json.loads(out)
    assert list(told) == ["hookSpecificOutput"], told
    inner = told["hookSpecificOutput"]
    assert sorted(inner) == ["additionalContext", "hookEventName"], inner
    assert inner["hookEventName"] == EVENT, inner
    return inner["additionalContext"]


def lines_over(repo, batches, agent=AGENT):
    """What the hook printed for each batch of BATCHES, each a list of calls,
    in order, as AGENT in REPO."""
    return [run(batch(repo, *calls, agent_id=agent)) for calls in batches]


def counts(repo):
    """Every file under REPO's `agentic-reads/`."""
    root = repo / ".git" / "agentic-reads"
    return sorted(os.listdir(str(root))) if root.is_dir() else []


class Test_main:
    """*Reads line* and *Reads line, other parties*, each through the hook's
    command. The pairs differ by the batches the case sends and the clone its
    fixture builds."""

    def test_accepts_the_third_single_read_in_a_row_with_h3_once(self, tmp_path):
        """*Reads line*: the first two batches of one read print nothing, the
        third prints H3, and the fourth and fifth print nothing, since H3
        comes once in a run."""
        repo = git_repo(tmp_path / "repo")
        out = lines_over(repo, [[call()]] * 5)
        assert out[:2] == ["", ""], out
        assert said(out[2]).startswith(OPENS + " "), out[2]
        assert out[3:] == ["", ""], out

    def test_accepts_h3_as_one_or_two_sentences_citing_contract_rule_10(self, tmp_path):
        """H3: its text opens exactly `Reads in a row:` and cites the rule it
        states, by the path and number the crafter knows it by."""
        repo = git_repo(tmp_path / "repo")
        text = said(lines_over(repo, [[call()]] * 3)[2])
        assert text.startswith(OPENS + " "), text
        assert "`skills/agent-contract/SKILL.md` rule 10" in text, text
        assert 1 <= text.count(". ") + 1 <= 2, text
        assert text.endswith("."), text

    @pytest.mark.parametrize(
        "tool,given",
        [
            ("Read", {}),
            ("Grep", {}),
            ("Glob", {}),
            ("Bash", {"command": "cat a.py"}),
        ],
    )
    def test_accepts_each_kind_of_read_as_a_step_of_the_run(
        self, tmp_path, tool, given
    ):
        """*Reads line*: a `Read`, a `Grep`, a `Glob` and a `Bash` command
        that only reads each count, so three in a row of any one of them
        bring H3."""
        repo = git_repo(tmp_path / "repo")
        out = lines_over(repo, [[call(tool, **given)]] * 3)
        assert out[:2] == ["", ""], out
        assert said(out[2]).startswith(OPENS), out[2]

    @pytest.mark.parametrize(
        "breaker",
        [
            [call(), call()],
            [call("Edit")],
            [call("Write")],
            [bash("bin/test tests -q")],
            [call("SubagentHandback", message="done")],
        ],
        ids=["two-reads", "edit", "write", "runs", "other-tool"],
    )
    def test_refuses_to_count_on_across_a_batch_that_ends_the_run(
        self, tmp_path, breaker
    ):
        """*Reads line*: a batch of two calls, an edit, a write, a command
        that runs, and any other tool end the run, so two reads before it and
        two after print nothing, and the third after prints H3, the run's
        own once. The crafter's file is gone once the run ends."""
        repo = git_repo(tmp_path / "repo")
        out = lines_over(repo, [[call()], [call()], breaker])
        assert out == ["", "", ""], out
        assert counts(repo) == []
        out = lines_over(repo, [[call()], [call()], [call()]])
        assert out[:2] == ["", ""], out
        assert said(out[2]).startswith(OPENS), out[2]

    def test_accepts_two_crafters_in_one_clone_each_with_its_own_run(self, tmp_path):
        """*Reads line*, the count kept per crafter: two crafters whose
        single reads interleave in one clone each reach H3 at their own
        third, and each count stands in its own file."""
        repo = git_repo(tmp_path / "repo")
        one, two = "agent-one", "agent-two"
        out = []
        for agent in (one, two, one, two, one, two):
            out += lines_over(repo, [[call()]], agent=agent)
        assert out[:4] == ["", "", "", ""], out
        assert said(out[4]).startswith(OPENS) and said(out[5]).startswith(OPENS)
        assert counts(repo) == [one, two]

    def test_accepts_a_linked_worktree_with_its_count_under_the_common_directory(
        self, tmp_path
    ):
        """The count of a crafter working in a linked worktree stands under
        the clone's common git directory, as H2's held files do."""
        repo = git_repo(tmp_path / "repo")
        linked = tmp_path / "linked"
        subprocess.run(
            ["git", "-C", str(repo), "worktree", "add", "-q", "-b", "b", str(linked)],
            check=True,
            capture_output=True,
        )
        out = lines_over(linked, [[call()]] * 3)
        assert said(out[2]).startswith(OPENS), out
        assert counts(repo) == [AGENT]

    @pytest.mark.parametrize(
        "text",
        [
            "cat a.py",
            "sed -n '1,40p' a.py",
            "grep -n x a.py | head -20",
            "rg -n 'def x' lib/",
            "git -C /r log --oneline -5 | cat",
            "git show HEAD:a.py",
            "git --no-pager diff HEAD~1 -- a.py",
            "cd /r && git status --short",
            "ls -la; wc -l a.py",
            "grep -q x a.py >/dev/null 2>&1; echo $?",
            "find . -name '*.py' -newer a.py",
            "FOO=1 head -5 a.py",
            "/usr/bin/tail -n 5 a.py",
            "grep -n 'a -> b' a.py",
            "cat a.py\n",
        ],
    )
    def test_accepts_a_bash_command_whose_words_only_read(self, tmp_path, text):
        """*Reads line*: a command whose every part names a program that
        reads, git's reading subcommands among them, and whose output goes
        to the crafter or to `/dev/null`, is a read."""
        repo = git_repo(tmp_path / "repo")
        out = lines_over(repo, [[bash(text)]] * 3)
        assert out[:2] == ["", ""], out
        assert said(out[2]).startswith(OPENS), (text, out[2])

    @pytest.mark.parametrize(
        "text",
        [
            "bin/test tests/hooks -q",
            "python3 -c 'print(1)'",
            "sed -i 's/a/b/' a.py",
            "sed --in-place 's/a/b/' a.py",
            "sed -i.bak 's/a/b/' a.py",
            "echo x > a.py",
            "cat a.py >> b.py",
            "cat > a.py <<'EOF'\nx\nEOF",
            "git commit -m x",
            "git -C /r add a.py",
            "git",
            "find . -name '*.pyc' -delete",
            "find . -exec rm {} +",
            "cat a.py; rm b.py",
            "cat a.py\nrm b.py",
            "echo $(rm b.py)",
            "cat 'a.py",
            "",
        ],
        ids=[
            "runner",
            "python",
            "sed-i",
            "sed-in-place",
            "sed-i-suffix",
            "redirect",
            "append",
            "heredoc",
            "git-commit",
            "git-add",
            "git-alone",
            "find-delete",
            "find-exec",
            "then-rm",
            "newline-rm",
            "substitution",
            "unbalanced",
            "empty",
        ],
    )
    def test_refuses_a_bash_command_that_writes_or_runs(self, tmp_path, text):
        """*Reads line*: a command with a part that writes, runs a program
        that is no reader, or cannot be split into words ends the run, so two
        reads before it and the command itself print nothing, and the count
        starts again."""
        repo = git_repo(tmp_path / "repo")
        out = lines_over(repo, [[call()], [call()], [bash(text)], [call()], [call()]])
        assert out == ["", "", "", "", ""], (text, out)

    @pytest.mark.parametrize(
        "agent_type", [None, "agentic:proofer", "probe:crafter", "agentic:crafter2"]
    )
    def test_refuses_a_batch_of_another_party_or_no_agent_type(
        self, tmp_path, agent_type
    ):
        """*Reads line, other parties*: the main session's batch carries no
        `agent_type`, nor does an older harness's, and another agent's names
        itself; each prints nothing on its third read and leaves no count."""
        repo = git_repo(tmp_path / "repo")
        bodies = []
        for _ in range(3):
            body = json.loads(batch(repo, call()))
            if agent_type is None:
                del body["agent_type"]
            else:
                body["agent_type"] = agent_type
            bodies.append(json.dumps(body))
        assert [run(b) for b in bodies] == ["", "", ""]
        assert not (repo / ".git" / "agentic-reads").exists()

    @pytest.mark.parametrize("body", ["not json", "[1]", "null", "", "{}"])
    def test_refuses_a_payload_that_is_not_an_object(self, body):
        """*Reads line, other parties*: a payload the hook cannot read.
        `start` asserts exit 0 and an empty stderr."""
        assert run(body) == ""

    @pytest.mark.parametrize(
        "case",
        [
            "calls-text",
            "calls-empty",
            "call-text",
            "input-text",
            "command-list",
            "agent-path",
            "agent-none",
            "cwd-relative",
            "cwd-none",
        ],
    )
    def test_refuses_a_field_of_another_shape(self, tmp_path, case):
        """*Reads line, other parties*: a `tool_calls` that is no list or is
        empty, a call or a `tool_input` of another shape, a `command` that is
        a list, an `agent_id` that cannot name a file, and a `cwd` that is
        relative or no string each print nothing on the third batch and leave
        no count. The process starts in the repository's parent, where a
        relative `cwd` would be read."""
        repo = git_repo(tmp_path / "repo")
        body = json.loads(batch(repo, call()))
        if case == "calls-text":
            body["tool_calls"] = "Read"
        elif case == "calls-empty":
            body["tool_calls"] = []
        elif case == "call-text":
            body["tool_calls"] = ["Read"]
        elif case == "input-text":
            body["tool_calls"] = [{"tool_name": "Bash", "tool_input": "cat a.py"}]
        elif case == "command-list":
            body["tool_calls"] = [bash(["cat", "a.py"])]
        elif case == "agent-path":
            body["agent_id"] = "../x"
        elif case == "agent-none":
            body["agent_id"] = None
        elif case == "cwd-relative":
            body["cwd"] = "repo"
        else:
            body["cwd"] = 7
        text = json.dumps(body)
        assert [run(text, cwd=tmp_path) for _ in range(3)] == ["", "", ""]
        assert not (repo / ".git" / "agentic-reads").exists()
        assert not (repo / ".git" / "x").exists()

    def test_refuses_a_cwd_in_no_repository(self, tmp_path):
        """*Reads line, other parties*: a `cwd` in no git repository, and one
        that is not there, print nothing and write nothing there."""
        outside = tmp_path / "outside"
        outside.mkdir()
        for cwd in (outside, tmp_path / "gone"):
            assert [run(batch(cwd, call()), cwd=outside) for _ in range(3)] == [
                "",
                "",
                "",
            ]
        assert os.listdir(str(outside)) == []

    @pytest.mark.parametrize("at", ["reads", "file"])
    def test_refuses_a_link_on_the_counts_path(self, tmp_path, at):
        """A link at `agentic-reads/` can name a place outside the clone, so
        the hook writes and removes nothing through it, a batch that ends
        the run among them, and prints nothing. A link at the crafter's own
        file is removed as a link, never followed, and the count starts
        again from a file of its own."""
        repo = git_repo(tmp_path / "repo")
        outside = tmp_path / "outside"
        outside.mkdir()
        reads = repo / ".git" / "agentic-reads"
        if at == "reads":
            symlink_or_skip(str(outside), str(reads), directory=True)
            (outside / AGENT).write_text("1\n", encoding="utf-8")
            batches = [[call()]] * 3 + [[call(), call()]]
            assert lines_over(repo, batches) == ["", "", "", ""]
            assert (outside / AGENT).read_text(encoding="utf-8") == "1\n"
        else:
            reads.mkdir()
            target = outside / "n"
            target.write_text("2\n", encoding="utf-8")
            symlink_or_skip(str(target), str(reads / AGENT))
            out = lines_over(repo, [[call()]] * 3)
            assert out[:2] == ["", ""], out
            assert said(out[2]).startswith(OPENS), out
            assert not os.path.islink(str(reads / AGENT))
            assert target.read_text(encoding="utf-8") == "2\n"
        assert sorted(os.listdir(str(outside))) == ([AGENT] if at == "reads" else ["n"])

    def test_accepts_a_count_that_removes_each_count_older_than_7_days(self, tmp_path):
        """A crafter whose run never ended, as one stopped between two reads,
        leaves its count; a count of 8 days goes when another crafter's count
        is written, and one of 6 days stays."""
        repo = git_repo(tmp_path / "repo")
        reads = repo / ".git" / "agentic-reads"
        reads.mkdir()
        now = time.time()
        for name, days in (("old-agent", 8), ("young-agent", 6)):
            (reads / name).write_text("1\n", encoding="utf-8")
            then = now - days * DAY
            os.utime(str(reads / name), (then, then))
        assert lines_over(repo, [[call()]]) == [""]
        assert counts(repo) == [AGENT, "young-agent"]

    def test_refuses_to_take_a_count_it_cannot_read_as_a_run(self, tmp_path):
        """A count file that holds no number reads as no run, so the next
        read starts the run at one."""
        repo = git_repo(tmp_path / "repo")
        reads = repo / ".git" / "agentic-reads"
        reads.mkdir()
        (reads / AGENT).write_text("two\n", encoding="utf-8")
        out = lines_over(repo, [[call()]] * 3)
        assert out[:2] == ["", ""], out
        assert said(out[2]).startswith(OPENS), out

    def test_refuses_where_git_does_not_start(self, tmp_path):
        """*Reads line, other parties*: no `git` on the `PATH`."""
        repo = git_repo(tmp_path / "repo")
        bare = tmp_path / "bare"
        bare.mkdir()
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PLUGIN_ROOT"}
        env["PATH"] = str(bare)
        for _ in range(3):
            done = subprocess.run(
                command(ROOT, EVENT),
                input=batch(repo, call()),
                capture_output=True,
                encoding="utf-8",
                timeout=60,
                env=env,
            )
            assert (done.returncode, done.stderr, done.stdout) == (0, "", "")
        assert counts(repo) == []


test_census = census_case(TARGET)
