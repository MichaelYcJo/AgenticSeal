"""`docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py`,
run over fixture transcripts.

The script reads a crafter's transcript for what its tool results held
before its first edit (#2057's design, handover H2). The main fixture is one
session's directory with one crafter and one proofer. The crafter's turns
are set so that each figure H2 names comes from one turn: a whole read of
the installed plugin's file, reads of the tree's files in whole and in part,
a shell call that names two more trees with `git -C`, one inside the other,
a read outside every tree, a turn that edits, a hand-back, and a resume, a
compaction and a second hand-back after it. A second crafter, named by its
file, never edits, never hands back and ran under a plugin directory outside
the cache. Two more crafters read the files of the plugin directory their
preloads name: one outside their tree, and one that is their tree. Another
reads the skills of its project and of its user under `.claude/skills/`,
which name no plugin directory.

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


# Turn 1 reads the installed skill whole. Turn 2 is one message in three
# entries: a whole read of the work item's design, whose text is two-byte
# characters, and two reads of parts of the tree's skill, one by offset and
# one by limit. Turn 3 runs a shell call that names two more trees, the
# second inside the session's own, reads a file of each and a file outside
# every tree. Turn 4 edits, and its other read counts after the edit. Turn 5
# reads after the edit, turn 6 hands back, and turn 7 follows a resume and a
# compaction and hands back again.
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
        _call("t3", "Read", file_path="/w/skills/verify/SKILL.md", offset=10),
    ),
    _turn(
        "m2",
        _usage(1, 200, 9),
        _call("t4", "Read", file_path="/w/skills/verify/SKILL.md", limit=5),
    ),
    _results(("t2", "é" * 100), ("t3", "v" * 40), ("t4", "w" * 20)),
    _turn(
        "m3",
        _usage(2, 300, 0),
        _call("t5", "Bash", command="git -C /elsewhere/wt status && git -C /w/wt2 log"),
        _call("t6", "Read", file_path="/elsewhere/wt/lib/x.py"),
        _call("t7", "Read", file_path="/w/wt2/lib/y.py"),
        _call("t8", "Read", file_path="/scratch/probe-out.txt"),
    ),
    _results(
        ("t5", "s" * 300),
        ("t6", [{"type": "text", "text": "x" * 60}]),
        ("t7", "y" * 3),
        ("t8", "o" * 7),
    ),
    _turn(
        "m4",
        _usage(3, 400, 50),
        _call("t9", "Edit", file_path="/w/lib/a.py"),
        _call("t10", "Read", file_path="/w/lib/b.py"),
    ),
    _results(("t9", "ok"), ("t10", "b" * 999)),
    _turn("m5", _usage(1, 500, 0), _call("t11", "Write", file_path="/w/lib/c.py")),
    _results(("t11", "c" * 50)),
    _turn("m6", _usage(1, 600, 0), _call("t12", "SubagentHandback", message="done")),
    _user("The coordinator sent a message while you were working: fix", isMeta=True),
    {"type": "system", "subtype": "compact_boundary", "cwd": "/w"},
    _user("This session is being continued.", isCompactSummary=True),
    _turn("m7", _usage(1, 50, 900), _call("t13", "SubagentHandback", message="fixed")),
]

# A crafter that reads and never edits or hands back, loaded from a plugin
# directory outside the cache, with one line that is no transcript entry.
READER = [
    _user("You build phase 1 of one work item."),
    _user(
        "Base directory for this skill: /Users/x/branch/plugin/skills/core",
        isMeta=True,
    ),
    "not json",
    _turn("r1", _usage(5, 10, 0), _call("u1", "Read", file_path="/w/lib/a.py")),
    _results(("u1", "a" * 30)),
    _turn("r2", _usage(5, 20, 0), _call("u2", "Bash", command="ls")),
    _results(("u2", "l" * 12)),
]

# A crafter whose records root stands in the git directory.
LOCAL = [
    _turn(
        "l1",
        _usage(1, 1, 1),
        _call("v1", "Read", file_path=f"/g/.git/{ITEM}/frame/plan.md"),
        _call("v2", "Read", file_path="/g/lib/z.py"),
    ),
    _results(("v1", "p" * 8), ("v2", "z" * 4)),
]


PLUGIN = "/p/branch"

# A crafter whose preload names a plugin directory outside its tree and
# outside the cache, as #2057's design H4 sets up its S5 run. Before it
# edits, it reads a part of two files of that directory that share a
# basename, a third whole, the tree's own copy of one of them, and a file of
# a tree that `git -C` names inside the plugin directory.
LOADED = [
    _user(f"Base directory for this skill: {PLUGIN}/skills/core", isMeta=True),
    _turn(
        "p1",
        _usage(1, 1, 1),
        _call("w1", "Read", file_path=f"{PLUGIN}/skills/implement/SKILL.md", offset=9),
        _call("w2", "Read", file_path=f"{PLUGIN}/skills/verify/SKILL.md", limit=5),
        _call("w3", "Read", file_path=f"{PLUGIN}/skills/legacy-parity/SKILL.md"),
        _call("w4", "Read", file_path="/w/skills/implement/SKILL.md"),
        _call("w5", "Bash", command=f"git -C {PLUGIN}/inner status"),
        _call("w6", "Read", file_path=f"{PLUGIN}/inner/lib/q.py"),
    ),
    _results(
        ("w1", "i" * 40),
        ("w2", "v" * 20),
        ("w3", "l" * 10),
        ("w4", "t" * 25),
        ("w5", "s" * 3),
        ("w6", "q" * 2),
    ),
    _turn("p2", _usage(1, 1, 1), _call("w7", "Edit", file_path="/w/lib/a.py")),
]

# A crafter whose preload names the tree it works in as the plugin directory.
SELF_LOADED = [
    _user("Base directory for this skill: /w/skills/core", isMeta=True),
    _turn(
        "s1",
        _usage(1, 1, 1),
        _call("x1", "Read", file_path="/w/skills/implement/SKILL.md"),
    ),
    _results(("x1", "t" * 4)),
]

# A crafter whose preloads name the plugin's cache, a skill of its own tree
# under `.claude/skills/` and a skill of the user under `.claude/skills/`,
# neither of which is a plugin directory. Before it edits, it reads the
# project's skill, the tree's `.claude/settings.json`, the user's skill and
# a file of the tree.
PROJECT_SKILL = [
    _user(f"Base directory for this skill: {CACHE}/skills/core", isMeta=True),
    _user("Base directory for this skill: /w/.claude/skills/deploy", isMeta=True),
    _user("Base directory for this skill: /h/.claude/skills/notes", isMeta=True),
    _turn(
        "k1",
        _usage(1, 1, 1),
        _call("y1", "Read", file_path="/w/.claude/skills/deploy/SKILL.md"),
        _call("y2", "Read", file_path="/w/.claude/settings.json"),
        _call("y3", "Read", file_path="/h/.claude/skills/notes/SKILL.md"),
        _call("y4", "Read", file_path="/w/lib/a.py"),
    ),
    _results(("y1", "k" * 4), ("y2", "j" * 3), ("y3", "n" * 2), ("y4", "a")),
]


def _write(path, entries, agent=None):
    with open(path, "w", encoding="utf-8") as handle:
        for entry in entries:
            line = entry if isinstance(entry, str) else json.dumps(entry)
            handle.write(line + "\n")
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


def _reader(tmp_path):
    """The reading crafter's transcript, in a directory of its own."""
    lone = tmp_path / "lone"
    lone.mkdir()
    path = str(lone / "agent-r1.jsonl")
    _write(path, READER, "crafter")
    return path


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
            "| 500 | 44.2% | 1 | `skills/implement/SKILL.md` | whole | installed 0.64.0 |",
            f"| 200 | 17.7% | 1 | `{ITEM}/frame/design.md` | whole | the tree |",
            "| 60 | 5.3% | 2 | `skills/verify/SKILL.md` | in part | the tree |",
            "| 300 | 26.5% | 1 | (Bash) | - | - |",
            "| 60 | 5.3% | 1 | `lib/x.py` | whole | the tree |",
            "| 3 | 0.3% | 1 | `lib/y.py` | whole | the tree |",
            "| 7 | 0.6% | 1 | `probe-out.txt` | whole | outside the tree |",
            "| 1,130 | | 8 | all | | |",
        ):
            assert row in rows, row
        assert "lib/b.py" not in out and "(Edit)" not in out
        assert "(Write)" not in out
        assert (
            "Model `claude-test`. Skills loaded from: installed 0.64.0. "
            "A compaction fell after turn 6."
        ) in rows
        assert "Transcripts of other agents passed over: 1." in out
        assert "Medians" not in out and "## Every crafter" not in out
        assert "## Not read" not in out

    def test_a_plugin_directory_outside_the_tree_keeps_each_file_apart(
        self, tmp_path, capsys
    ):
        """round-1#2 of #2057: a crafter loaded from a plugin directory
        outside its tree and the cache had each `skills/<name>/SKILL.md` it
        read merged into one row by basename. Each file of that directory is
        a row of its own, by its path from the directory and marked as the
        plugin directory's copy, while the tree's copy and a tree inside the
        plugin directory stay the tree's."""
        path = str(tmp_path / "agent-l1.jsonl")
        _write(path, LOADED, "crafter")
        code, out = _main(capsys, [path])
        assert code == 0
        rows = _rows(out)
        for row in (
            "| 40 | 40.0% | 1 | `skills/implement/SKILL.md` | in part "
            "| the plugin directory |",
            "| 20 | 20.0% | 1 | `skills/verify/SKILL.md` | in part "
            "| the plugin directory |",
            "| 10 | 10.0% | 1 | `skills/legacy-parity/SKILL.md` | whole "
            "| the plugin directory |",
            "| 25 | 25.0% | 1 | `skills/implement/SKILL.md` | whole | the tree |",
            "| 2 | 2.0% | 1 | `lib/q.py` | whole | the tree |",
        ):
            assert row in rows, row
        assert "`SKILL.md`" not in out and "outside the tree" not in out

    def test_a_plugin_directory_that_is_the_tree_stays_the_tree(self, tmp_path, capsys):
        """A preload that names the tree the crafter works in as its plugin
        directory leaves the tree's files marked as the tree's."""
        path = str(tmp_path / "agent-s1.jsonl")
        _write(path, SELF_LOADED, "crafter")
        code, out = _main(capsys, [path])
        assert code == 0
        assert (
            "| 4 | 100.0% | 1 | `skills/implement/SKILL.md` | whole | the tree |"
            in _rows(out)
        )

    def test_a_skill_of_the_project_or_the_user_names_no_plugin_directory(
        self, tmp_path, capsys
    ):
        """round-2#1 of #2057: a preload of a skill under the tree's
        `.claude/skills/` made the tree's files under `.claude/` print as the
        plugin directory's. A skill of the project or of the user names no
        plugin directory, so the tree's files stay the tree's, by their paths
        from the tree, and the user's file stays outside the tree."""
        path = str(tmp_path / "agent-k1.jsonl")
        _write(path, PROJECT_SKILL, "crafter")
        code, out = _main(capsys, [path])
        assert code == 0
        rows = _rows(out)
        for row in (
            "| 4 | 40.0% | 1 | `.claude/skills/deploy/SKILL.md` | whole | the tree |",
            "| 3 | 30.0% | 1 | `.claude/settings.json` | whole | the tree |",
            "| 2 | 20.0% | 1 | `SKILL.md` | whole | outside the tree |",
            "| 1 | 10.0% | 1 | `lib/a.py` | whole | the tree |",
        ):
            assert row in rows, row
        assert "the plugin directory" not in out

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

    def test_a_transcript_it_cannot_read_past_its_meta_is_named(self, tmp_path, capsys):
        """A crafter's transcript with no assistant turn, and transcripts
        whose `.meta.json` is not JSON or holds no object, are each named
        with why, and the exit is 2."""
        session = _session(tmp_path)
        subagents = os.path.join(session, "subagents")
        silent = os.path.join(subagents, "agent-n1.jsonl")
        _write(silent, [_user("You build phase 1.")], "agentic:crafter")
        broken = os.path.join(subagents, "agent-b1.jsonl")
        _write(broken, CRAFTER)
        listed = os.path.join(subagents, "agent-b2.jsonl")
        _write(listed, CRAFTER)
        for path, text in ((broken, "not json"), (listed, "[]")):
            with open(
                path[: -len(".jsonl")] + ".meta.json", "w", encoding="utf-8"
            ) as f:
                f.write(text)
        code, out = _main(capsys, [session])
        assert code == 2
        not_read = out.split("## Not read", 1)[1]
        assert f"`{silent}`: it holds no assistant turn" in not_read
        assert f"`{broken}`: its `.meta.json` cannot be read" in not_read
        assert f"`{listed}`: its `.meta.json` holds no object" in not_read

    def test_a_transcript_with_no_edit_is_read_to_its_end(self, tmp_path, capsys):
        """A crafter named by its file that never edits and never hands
        back is read to its last turn, its first edit reads `no edit`, its
        figures at the first edit and the hand-back are its last turn's, and
        the text says both, with the plugin directory it ran under and the
        line it could not read."""
        code, out = _main(capsys, [_reader(tmp_path)])
        assert code == 0
        rows = _rows(out)
        assert (
            "| agent-r1 | Build #1 phase 1 | 2026-12-20T10:00 | 2 | 2 | no edit "
            "| 15 | 25 | 25 | 25 | 30 | 30 | none |"
        ) in rows
        assert (
            "Model `claude-test`. Skills loaded from: /Users/x/branch/plugin. "
            "It holds no edit, so it is read to its end. It holds no hand-back "
            "call, so it is read to its end. Lines of it that are no transcript "
            "entry, and were not read: 1."
        ) in rows
        assert "| 30 | 71.4% | 1 | `lib/a.py` | whole | the tree |" in rows
        assert "| 42 | | 2 | all | | |" in rows

    def test_two_crafters_give_medians_and_a_sum_by_file(self, tmp_path, capsys):
        """Over two crafters the probe prints the medians of their figures
        and the bytes summed by file, the work item's directory written
        `<item>`."""
        code, out = _main(capsys, [_session(tmp_path), _reader(tmp_path)])
        assert code == 0
        rows = _rows(out)
        assert (
            "Medians over 2 crafters: context at the first edit 239, turns to the "
            "first hand-back 4, turns 4.5, cache-read to the first hand-back "
            "1,065, cache-read 1,090."
        ) in rows
        summed = out.split("## Every crafter read, before its first edit", 1)[1]
        summed_rows = set(summed.split("\n"))
        for row in (
            "| 200 | 17.1% | 1 | `agentory/threads/<item>/frame/design.md` "
            "| whole | the tree |",
            "| 312 | 26.6% | 2 | (Bash) | - | - |",
            "| 1,172 | | 10 | all | | |",
        ):
            assert row in summed_rows, row

    def test_a_records_root_in_the_git_directory_gives_its_tree(self, tmp_path, capsys):
        """A crafter whose work item's records stand in `<repo>/.git/` reads
        them and the repository's other files as the tree's."""
        code, out = _main(capsys, [_session(tmp_path, crafter=LOCAL)])
        assert code == 0
        rows = _rows(out)
        assert f"| 8 | 66.7% | 1 | `{ITEM}/frame/plan.md` | whole | the tree |" in rows
        assert "| 4 | 33.3% | 1 | `lib/z.py` | whole | the tree |" in rows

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
