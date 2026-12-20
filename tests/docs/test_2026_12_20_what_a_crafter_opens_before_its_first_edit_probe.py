"""`docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py`,
run over fixture transcripts.

The script reads a crafter's transcript for what its tool results held
before its first edit (#2057's design, handover H2). The fixture is one
session's directory with one crafter and one proofer. The crafter's turns
are set so that each figure H2 names comes from one turn: a whole read of
the installed plugin's file, reads of the tree's files in whole and in part,
a shell call that names a second tree with `git -C`, a read outside both
trees, a turn that edits, a hand-back, a resume and a compaction after it.

  S6  given a path that is no transcript, a subagent transcript with no
      `.meta.json` beside it, a transcript with no edit, or a transcript
      with a compaction, the probe prints no figure for a transcript it
      could not read and names it, reads a transcript with no edit to its
      end and says so, and exits 0 where it printed a reading for each
      transcript it was given and 2 where it could not read one
"""

import importlib.util
import json
import os
import subprocess
import sys

from conftest import ROOT, census_case

TARGET = (
    "docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py"
)

SCRIPT = os.path.join(
    ROOT,
    "docs",
    "experiments",
    "2026-12-20-what-a-crafter-opens-before-its-first-edit",
    "probe.py",
)

_spec = importlib.util.spec_from_file_location("experiment_crafter_probe", SCRIPT)
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)

CACHE = "/Users/x/.claude/plugins/cache/market/agentic/0.64.0"
ITEM = "agentory/threads/1700000000-an-item"


def _usage(fresh, read, wrote):
    return {
        "input_tokens": fresh,
        "cache_read_input_tokens": read,
        "cache_creation_input_tokens": wrote,
        "output_tokens": 1,
    }


def _turn(mid, usage, *blocks):
    return {
        "type": "assistant",
        "cwd": "/w",
        "timestamp": "2026-12-20T10:00:00.000Z",
        "message": {
            "id": mid,
            "model": "claude-test",
            "role": "assistant",
            "content": list(blocks),
            "usage": usage,
        },
    }


def _call(tid, name, **given):
    return {"type": "tool_use", "id": tid, "name": name, "input": given}


def _results(*pairs):
    return {
        "type": "user",
        "cwd": "/w",
        "message": {
            "role": "user",
            "content": [
                {"type": "tool_result", "tool_use_id": tid, "content": text}
                for tid, text in pairs
            ],
        },
    }


def _user(content, **flags):
    return {"type": "user", "cwd": "/w", "message": {"content": content}, **flags}


# Turn 1 reads the installed skill whole. Turn 2 is one message in two
# entries: a whole read of the work item's design, whose text is two-byte
# characters, and a read of a part of the tree's skill. Turn 3 runs a shell
# call that names a second tree, reads a file of it and a file outside every
# tree. Turn 4 edits, and its other read counts after the edit. Turn 5 reads
# after the edit, turn 6 hands back, and turn 7 follows a resume and a
# compaction.
CRAFTER = [
    _user("You build phase 1 of one work item."),
    _user(
        [
            {"type": "text", "text": "<command-name>core</command-name>"},
            {
                "type": "text",
                "text": f"Base directory for this skill: {CACHE}/skills/core",
            },
        ],
        isMeta=True,
    ),
    _turn(
        "m1",
        _usage(10, 100, 5),
        _call("t1", "Read", file_path=f"{CACHE}/skills/implement/SKILL.md"),
    ),
    _results(("t1", "a" * 500)),
    _turn(
        "m2",
        _usage(1, 200, 9),
        _call("t2", "Read", file_path=f"/w/{ITEM}/frame/design.md"),
    ),
    _turn(
        "m2",
        _usage(1, 200, 9),
        _call("t3", "Read", file_path="/w/skills/verify/SKILL.md", offset=10, limit=5),
    ),
    _results(("t2", "é" * 100), ("t3", "v" * 40)),
    _turn(
        "m3",
        _usage(2, 300, 0),
        _call("t4", "Bash", command="git -C /elsewhere/wt status"),
        _call("t5", "Read", file_path="/elsewhere/wt/lib/x.py"),
        _call("t6", "Read", file_path="/scratch/probe-out.txt"),
    ),
    _results(
        ("t4", "s" * 300),
        ("t5", [{"type": "text", "text": "x" * 60}]),
        ("t6", "o" * 7),
    ),
    _turn(
        "m4",
        _usage(3, 400, 50),
        _call("t7", "Edit", file_path="/w/lib/a.py"),
        _call("t8", "Read", file_path="/w/lib/b.py"),
    ),
    _results(("t7", "ok"), ("t8", "b" * 999)),
    _turn("m5", _usage(1, 500, 0), _call("t9", "Read", file_path="/w/lib/c.py")),
    _results(("t9", "c" * 50)),
    _turn("m6", _usage(1, 600, 0), _call("t10", "SubagentHandback", message="done")),
    _user("The coordinator sent a message while you were working: fix", isMeta=True),
    {"type": "system", "subtype": "compact_boundary", "cwd": "/w"},
    _user("This session is being continued.", isCompactSummary=True),
    _turn("m7", _usage(1, 50, 900), {"type": "text", "text": "fixed"}),
]

# A crafter that reads and never edits or hands back.
READER = [
    _user("You build phase 1 of one work item."),
    _turn("r1", _usage(5, 10, 0), _call("u1", "Read", file_path="/w/lib/a.py")),
    _results(("u1", "a" * 30)),
    _turn("r2", _usage(5, 20, 0), _call("u2", "Bash", command="ls")),
    _results(("u2", "l" * 12)),
]


def _write(path, entries, agent=None):
    with open(path, "w", encoding="utf-8") as handle:
        for entry in entries:
            handle.write(json.dumps(entry) + "\n")
    if agent is not None:
        meta = path[: -len(".jsonl")] + ".meta.json"
        with open(meta, "w", encoding="utf-8") as handle:
            json.dump({"agentType": agent, "description": "Build #1 phase 1"}, handle)


def _session(tmp_path, crafter=CRAFTER):
    """A session's directory holding one crafter and one proofer."""
    subagents = tmp_path / "abcdef1234-session" / "subagents"
    subagents.mkdir(parents=True)
    _write(str(subagents / "agent-c1.jsonl"), crafter, "agentic:crafter")
    _write(str(subagents / "agent-p1.jsonl"), READER, "agentic:proofer")
    return str(subagents.parent)


def _main(capsys, argv):
    code = probe.main(argv)
    return code, capsys.readouterr().out


def _rows(out):
    return set(out.split("\n"))


class Test_main:
    """The pair differs by the path the script is given: a session's
    directory with a crafter in it, or paths that hold no transcript."""

    def test_accepts_a_session_with_a_crafter(self, tmp_path, capsys):
        """The crafter's figures stop at its first hand-back where H2 says
        so and run to the end beside them, its results before the first
        edit are counted by file in UTF-8 bytes, each file marked whole or
        in part and by its copy, and the proofer is passed over."""
        code, out = _main(capsys, [_session(tmp_path)])
        assert code == 0
        rows = _rows(out)
        assert (
            "| abcdef12/agent-c1 | Build #1 phase 1 | 2026-12-20T10:00 | 6 | 7 | 4 "
            "| 115 | 453 | 601 | 951 | 2,100 | 2,150 | 6 |"
        ) in rows
        for row in (
            "| 500 | 45.2% | 1 | `skills/implement/SKILL.md` | whole | installed 0.64.0 |",
            f"| 200 | 18.1% | 1 | `{ITEM}/frame/design.md` | whole | the tree |",
            "| 40 | 3.6% | 1 | `skills/verify/SKILL.md` | in part | the tree |",
            "| 300 | 27.1% | 1 | (Bash) | - | - |",
            "| 60 | 5.4% | 1 | `lib/x.py` | whole | the tree |",
            "| 7 | 0.6% | 1 | `probe-out.txt` | whole | outside the tree |",
            "| 1,107 | | 6 | all | | |",
        ):
            assert row in rows, row
        assert "lib/b.py" not in out and "lib/c.py" not in out
        assert "Skills loaded from: installed 0.64.0." in out
        assert "A compaction fell after turn 6." in out
        assert "Transcripts of other agents passed over: 1." in out
        assert "## Not read" not in out

    def test_refuses_paths_that_hold_no_transcript(self, tmp_path, capsys):
        """A missing path, a directory with no `subagents/` and a file that
        holds no transcript entry are each named under `## Not read`, with
        no figure, and the exit is 2."""
        notes = tmp_path / "notes.txt"
        notes.write_text("hello\n", encoding="utf-8")
        plain = tmp_path / "plain"
        plain.mkdir()
        missing = str(tmp_path / "absent.jsonl")
        code, out = _main(capsys, [missing, str(plain), str(notes)])
        assert code == 2
        assert "No crafter transcript was read." in out
        not_read = out.split("## Not read", 1)[1]
        assert f"`{missing}`: no file or directory stands at it" in not_read
        assert f"`{plain}`: it is neither a transcript nor a directory" in not_read
        assert f"`{notes}`: it holds no transcript entry" in not_read
        assert "## The crafters" not in out


class Test_module:
    def test_a_subagent_transcript_with_no_meta_is_named_and_not_read(
        self, tmp_path, capsys
    ):
        """A transcript in a session's directory with no `.meta.json`
        beside it gets no figure: the crafter beside it is read, the
        transcript is named, and the exit is 2."""
        session = _session(tmp_path)
        orphan = os.path.join(session, "subagents", "agent-o1.jsonl")
        _write(orphan, CRAFTER)
        code, out = _main(capsys, [session])
        assert code == 2
        assert "| abcdef12/agent-c1 |" in out
        assert "agent-o1" not in out.split("## Not read", 1)[0]
        assert f"`{orphan}`: no `.meta.json` stands beside it" in out

    def test_a_transcript_with_no_edit_is_read_to_its_end(self, tmp_path, capsys):
        """A crafter that never edits and never hands back is read to its
        last turn, its first edit reads `no edit`, its figures at the first
        edit and the hand-back are its last turn's, and the text says
        both."""
        code, out = _main(capsys, [_session(tmp_path, crafter=READER)])
        assert code == 0
        assert (
            "| abcdef12/agent-c1 | Build #1 phase 1 | 2026-12-20T10:00 | 2 | 2 | no edit "
            "| 15 | 25 | 25 | 25 | 30 | 30 | none |"
        ) in _rows(out)
        assert "It holds no edit, so it is read to its end." in out
        assert "It holds no hand-back call, so it is read to its end." in out
        assert "| 42 | | 2 | all | | |" in _rows(out)

    def test_a_transcript_of_another_agent_given_by_name_is_not_read(
        self, tmp_path, capsys
    ):
        """A transcript named on the command line whose `.meta.json` names
        another agent is named with that agent, and the exit is 2."""
        session = _session(tmp_path)
        proofer = os.path.join(session, "subagents", "agent-p1.jsonl")
        code, out = _main(capsys, [proofer])
        assert code == 2
        assert f"`{proofer}`: its `.meta.json` names `agentic:proofer`" in out

    def test_since_leaves_out_an_earlier_crafter(self, tmp_path, capsys):
        """`--since` after the crafter's first stamp leaves it out and
        counts it, with exit 0."""
        code, out = _main(capsys, [_session(tmp_path), "--since", "2026-12-21"])
        assert code == 0
        assert "No crafter transcript was read." in out
        assert (
            "Crafter transcripts left out because their first stamp falls "
            "before 2026-12-21: 1."
        ) in out

    def test_the_command_writes_nothing_and_exits_by_what_it_read(self, tmp_path):
        """The script run as its command prints the reading with exit 0 and
        leaves the session's directory as it found it; a missing path is
        exit 2."""
        session = _session(tmp_path)
        before = sorted(os.listdir(os.path.join(session, "subagents")))
        done = subprocess.run(
            [sys.executable, SCRIPT, session],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0, done.stderr
        assert "## The crafters" in done.stdout
        assert sorted(os.listdir(os.path.join(session, "subagents"))) == before
        missing = subprocess.run(
            [sys.executable, SCRIPT, str(tmp_path / "absent.jsonl")],
            capture_output=True,
            encoding="utf-8",
        )
        assert missing.returncode == 2


test_census = census_case(TARGET)
