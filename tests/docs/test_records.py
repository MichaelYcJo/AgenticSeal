"""`docs/experiments/2026-12-10-iadd-against-vanilla/records.py`, run over a
fixture run.

The script reads a run's transcripts, and with `--clone` the run's clone, for
what the work item's records cost to write and to read, the figures #1938's
design gives in G3 to G6 (its handover H2). The fixture is one session that
spawns one proofer, and a clone whose range holds a commit of code and
records and a commit of records alone. Each figure the cases read is set in
the fixture so that one turn produces it: a turn's output tokens are charged
to what it wrote, the thinking tokens by their own count, and its model
minutes run from the entry before the turn to the turn's last entry.

  A7  given a transcript and its clone, the script prints H2's tables;
      given a transcript with no subagent directory, or a clone it cannot
      read, it prints the tables it can and names the one it left out; a
      transcript it cannot read is exit 2
"""

import importlib.util
import json
import os
import subprocess
import sys

from conftest import ROOT, census_case

TARGET = "docs/experiments/2026-12-10-iadd-against-vanilla/records.py"

SCRIPT = os.path.join(
    ROOT, "docs", "experiments", "2026-12-10-iadd-against-vanilla", "records.py"
)

_spec = importlib.util.spec_from_file_location("experiment_records", SCRIPT)
records = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(records)

ITEM = "agentory/threads/1700000000-an-item"
DAY = "2026-12-10T"


def _at(clock):
    return f"{DAY}{clock}.000Z"


def _prompt(clock, text="go"):
    return {
        "type": "user",
        "timestamp": _at(clock),
        "message": {"role": "user", "content": text},
    }


def _turn(clock, mid, out, think, blocks):
    return {
        "type": "assistant",
        "timestamp": _at(clock),
        "message": {
            "role": "assistant",
            "id": mid,
            "content": blocks,
            "usage": {
                "output_tokens": out,
                "output_tokens_details": {"thinking_tokens": think},
            },
        },
    }


def _call(tid, name, **inp):
    return {"type": "tool_use", "id": tid, "name": name, "input": inp}


def _result(clock, tid, text):
    return {
        "type": "user",
        "timestamp": _at(clock),
        "message": {
            "role": "user",
            "content": [{"type": "tool_result", "tool_use_id": tid, "content": text}],
        },
    }


def _write_jsonl(path, entries):
    with open(path, "w", encoding="utf-8") as handle:
        for entry in entries:
            handle.write(json.dumps(entry) + "\n")


# The session: a record write, a commit, a read of a record, a read of plugin
# text and a spawn. Each turn follows its entry before by a whole number of
# minutes, so each model minute below is exact. The commit names the record
# it commits, and its output is no read of the record.
COMMIT = f"git -C /w add {ITEM}/frame/design.md && git -C /w commit -m x"
SESSION = [
    _prompt("10:00:00"),
    _turn(
        "10:02:00",
        "m1",
        100,
        40,
        [
            {"type": "thinking", "thinking": ""},
            _call("t1", "Write", file_path=f"/w/{ITEM}/frame/design.md", content="x"),
        ],
    ),
    _result("10:02:05", "t1", "ok"),
    _turn("10:03:05", "m2", 50, 0, [_call("t2", "Bash", command=COMMIT)]),
    _result("10:03:10", "t2", "c" * 10),
    _turn(
        "10:04:10",
        "m3",
        30,
        0,
        [_call("t3", "Read", file_path=f"/w/{ITEM}/routing.md")],
    ),
    _result("10:04:11", "t3", "r" * 400),
    _turn(
        "10:05:11",
        "m4",
        20,
        0,
        [_call("t4", "Read", file_path="/p/skills/core/SKILL.md")],
    ),
    _result("10:05:12", "t4", "s" * 1000),
    _turn(
        "10:06:12",
        "m5",
        80,
        0,
        [_call("t5", "Agent", description="Review round 1", prompt="review")],
    ),
    _result("10:20:00", "t5", "handback"),
]

# The proofer: a shell read of a record, then its hand-back.
PROOFER = [
    _prompt("10:06:20", "review"),
    _turn(
        "10:08:20",
        "s1",
        200,
        100,
        [_call("u1", "Bash", command=f"cat {ITEM}/frame/plan.md")],
    ),
    _result("10:08:21", "u1", "p" * 300),
    _turn("10:10:21", "s2", 40, 0, [{"type": "text", "text": "handed back"}]),
]

ROUND = (
    "# Round 1\n"
    "\n"
    "## Findings\n"
    "\n"
    "Why it matters: the grounds\n"
    "on two lines.\n"
    "\n"
    "```iadd\n"
    "finding: 1\n"
    "```\n"
    "\n"
    "## Confirmations\n"
    "\n"
    "What matched: the first question of stage 1.\n"
    "What matched: the second question of stage 1.\n"
    "\n"
    "## Alternatives considered\n"
    "\n"
    "| Approach | Verdict |\n"
    "|---|---|\n"
    "| one | rejected: it costs more |\n"
    "| two | chosen: it costs less |\n"
)


def _run_dir(tmp_path, subagents=True):
    main = tmp_path / "session.jsonl"
    _write_jsonl(main, SESSION)
    if subagents:
        sub = tmp_path / "session" / "subagents"
        sub.mkdir(parents=True)
        _write_jsonl(sub / "agent-a1.jsonl", PROOFER)
        (sub / "agent-a1.meta.json").write_text(
            json.dumps(
                {"agentType": "agentic:proofer", "description": "Review round 1"}
            ),
            encoding="utf-8",
        )
    return str(main)


def _git(clone, *args):
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.com",
            "-c",
            "commit.gpgsign=false",
            "-C",
            str(clone),
            *args,
        ],
        check=True,
        capture_output=True,
    )


def _put(clone, rel, text):
    path = clone.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _clone(tmp_path):
    clone = tmp_path / "clone"
    clone.mkdir()
    _git(clone, "init", "-q")
    _put(clone, "README.md", "base\n")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "base")
    base = subprocess.run(
        ["git", "-C", str(clone), "rev-parse", "HEAD"],
        capture_output=True,
        encoding="utf-8",
        check=True,
    ).stdout.strip()
    _put(clone, "src/a.py", "a = 1\n")
    _put(clone, f"{ITEM}/routing.md", "# Routing\n")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "feat: the code and its routing")
    _put(clone, f"{ITEM}/trail/rounds/round-1.md", ROUND)
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "docs: record round 1")
    return str(clone), base


def _main(capsys, argv):
    code = records.main(argv)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


class Test_main:
    """The pair differs by the transcript the script is given: a run's
    transcript with its subagents and its clone, or a path that holds no
    transcript."""

    def test_accepts_a_run_and_its_clone(self, tmp_path, capsys):
        """Each table of H2 holds the fixture's figures: the writing by what
        each turn wrote and by record, the reading by segment, the commits
        of the range and the records at HEAD by section."""
        clone, base = _clone(tmp_path)
        code, out, _err = _main(
            capsys, [_run_dir(tmp_path), "--clone", clone, "--base", base]
        )
        assert code == 0
        rows = set(out.split("\n"))
        for row in (
            "| the session | thinking | 40 | 14.3% | 0.8 |",
            "| the session | a record of a work item, by Write or Edit | 60 | 21.4% | 1.2 |",
            "| the session | git commit | 50 | 17.9% | 1.0 |",
            "| the session | spawn prompts and messages to agents | 80 | 28.6% | 1.0 |",
            "| proofer: Review round 1 | thinking | 100 | 41.7% | 1.0 |",
            "| proofer: Review round 1 | other shell commands | 100 | 41.7% | 1.0 |",
            "| proofer: Review round 1 | a hand-back, a report or a note | 40 | 16.7% | 2.0 |",
            "| the run | thinking | 140 | 26.9% | 1.8 |",
            "| the session | frame/design.md | 60 | 1.2 |",
            "| the run | frame/design.md | 60 | 1.2 |",
            "| the session | 1,420 | 400 | 28.2% | 1,000 |",
            "| proofer: Review round 1 | 300 | 300 | 100.0% | 0 |",
            "| the run | 1,720 | 700 | 40.7% | 1,000 |",
        ):
            assert row in rows, row
        commits = [
            line
            for line in out.split("\n")
            if "the code and its routing" in line or "record round 1" in line
        ]
        assert len(commits) == 2
        assert "| no | routing.md |" in commits[0]
        assert "| yes | trail/rounds/round-1.md |" in commits[1]
        assert "2 commits, 1 of them touching the work item's records alone." in rows
        iadd = len(b"```iadd\nfinding: 1\n```\n")
        why = len(b"Why it matters: the grounds\non two lines.\n")
        matched = len(
            b"What matched: the first question of stage 1.\nWhat matched: the second question of stage 1.\n"
        )
        rejected = len(b"| one | rejected: it costs more |\n")
        name = "1700000000-an-item/trail/rounds/round-1.md"
        assert (
            f"| {name} | (the whole file) | {len(ROUND.encode()):,} | {iadd} | {matched} | {why} | {rejected} |"
            in rows
        )
        assert any(
            line.startswith(f"| {name} | Findings |")
            and f"| {iadd} | 0 | {why} | 0 |" in line
            for line in rows
        )
        assert any(
            line.startswith(f"| {name} | Confirmations |")
            and f"| 0 | {matched} | 0 | 0 |" in line
            for line in rows
        )
        assert "## Left out" not in out

    def test_refuses_a_transcript_it_cannot_read(self, tmp_path, capsys):
        """A path that is no file, and a file that holds no assistant
        message, are exit 2, named on stderr, with nothing printed."""
        missing = str(tmp_path / "absent.jsonl")
        code, out, err = _main(capsys, [missing])
        assert (code, out) == (2, "")
        assert "absent.jsonl" in err
        empty = tmp_path / "empty.jsonl"
        empty.write_text('{"type": "user"}\nnot json\n', encoding="utf-8")
        code, out, err = _main(capsys, [str(empty)])
        assert (code, out) == (2, "")
        assert "no assistant message" in err


class Test_module:
    def test_a_run_with_no_subagents_prints_the_session_and_names_what_it_left_out(
        self, tmp_path, capsys
    ):
        """A transcript with no subagent directory gives the session's
        tables and a line naming the subagents' segments as left out."""
        code, out, _err = _main(capsys, [_run_dir(tmp_path, subagents=False)])
        assert code == 0
        assert "| the session | thinking | 40 | 14.3% | 0.8 |" in out.split("\n")
        assert "proofer" not in out
        left = out.split("## Left out", 1)[1]
        assert "subagent" in left

    def test_a_clone_it_cannot_read_leaves_out_the_commits_and_the_records(
        self, tmp_path, capsys
    ):
        """A clone git cannot read gives the transcript's tables, no
        commit table, and a line naming the two tables left out."""
        not_a_clone = tmp_path / "plain"
        not_a_clone.mkdir()
        code, out, _err = _main(
            capsys,
            [_run_dir(tmp_path), "--clone", str(not_a_clone), "--base", "HEAD~1"],
        )
        assert code == 0
        assert "| the run | thinking | 140 | 26.9% | 1.8 |" in out.split("\n")
        assert "## The commits of" not in out
        assert "## The records at HEAD" not in out
        left = out.split("## Left out", 1)[1]
        assert "commits" in left and "records at HEAD" in left

    def test_the_command_writes_nothing_and_exits_by_what_it_printed(self, tmp_path):
        """The script run as its command prints the tables with exit 0 and
        leaves the run's directory as it found it; a missing transcript is
        exit 2."""
        main = _run_dir(tmp_path)
        before = sorted(os.listdir(tmp_path))
        done = subprocess.run(
            [sys.executable, SCRIPT, main],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0, done.stderr
        assert (
            "## Output tokens and model minutes by what the turn wrote" in done.stdout
        )
        assert sorted(os.listdir(tmp_path)) == before
        missing = subprocess.run(
            [sys.executable, SCRIPT, str(tmp_path / "absent.jsonl")],
            capture_output=True,
            encoding="utf-8",
        )
        assert missing.returncode == 2


test_census = census_case(TARGET)
