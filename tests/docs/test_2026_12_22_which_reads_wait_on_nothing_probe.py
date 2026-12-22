"""`docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py`, run
over a fixture transcript, and the document it stands under.

#2113's design gives the two cases here:

  S12  the document holds the sections `docs/experiments/README.md` names, in
       that order
  S13  the probe takes the transcripts' directory and the work items'
       directory names as arguments, counts a model call once for each
       `message.id`, gives a run only to reads whose names already stood in
       the context, and names no path of one machine
"""

import json
import os
import re
import subprocess
import sys

from conftest import ROOT, census_case

TARGET = "docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py"
test_census = census_case(TARGET)

EXPERIMENTS = os.path.join(ROOT, "docs", "experiments")
NAME = "2026-12-22-which-reads-wait-on-nothing"
SCRIPT = os.path.join(EXPERIMENTS, NAME, "probe.py")


def _lines(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read().splitlines()


def _call(message, millions, *blocks):
    """The transcript lines of one model call, one per content block, each
    repeating the call's usage as Claude Code writes them."""
    return [
        {
            "type": "assistant",
            "message": {
                "id": message,
                "usage": {"input_tokens": millions * 1_000_000},
                "content": [block],
            },
        }
        for block in blocks
    ]


def _read(use, path):
    return {"type": "tool_use", "id": use, "name": "Read", "input": {"file_path": path}}


def _result(use):
    block = {"type": "tool_result", "tool_use_id": use, "content": "text"}
    return {"type": "user", "message": {"content": [block]}}


def _transcripts(tmp_path):
    prompt = "Review 1700000000-an-item. Read docs/a.md and docs/b.md."
    lines = [
        {"type": "user", "message": {"content": prompt}},
        *_call("m1", 1, {"type": "text", "text": "Reading."}, _read("u1", "docs/a.md")),
        _result("u1"),
        *_call("m2", 2, _read("u2", "docs/b.md")),
        _result("u2"),
        *_call("m3", 3, _read("u3", "docs/unnamed.md")),
        _result("u3"),
    ]
    return _write(tmp_path, lines)


def _write(tmp_path, lines):
    session = tmp_path / "project" / "session" / "subagents"
    session.mkdir(parents=True)
    transcript = session / "agent-one.jsonl"
    transcript.write_bytes("".join(json.dumps(x) + "\n" for x in lines).encode())
    (session / "agent-one.meta.json").write_bytes(b'{"agentType": "agentic:proofer"}')
    return tmp_path / "project"


def _run(*args):
    return subprocess.run(
        [sys.executable, "-I", SCRIPT, *map(str, args)],
        capture_output=True,
        encoding="utf-8",
    )


def test_the_probe_reads_the_directory_and_the_work_items_it_is_given(tmp_path):
    done = _run(_transcripts(tmp_path), "1700000000-an-item", "--repo", tmp_path)
    assert done.returncode == 0, done.stderr
    # 3 model calls from 4 lines; the second read joins the first one's run,
    # and the third, whose path stood nowhere, does not.
    row = "| proofer (1) | 3 | 3 | 1.00 | 6.0 | 3 | 1 | 2 | 1 | 2.0 | 33.3 % |"
    assert row in done.stdout.splitlines(), done.stdout


def test_the_looser_count_splits_first_reads_from_the_rest(tmp_path):
    record = "agentory/threads/1700000000-an-item/"
    removal = {"type": "tool_use", "id": "x", "name": "Bash"}
    calls = [
        [_read("u1", record + "frame/design.md")],
        [removal | {"input": {"command": "rm x"}}],
        # first read, after a call that is no read and so outside any run
        [_read("u3", record + "frame/plan.md")],
        # read again
        [_read("u4", record + "frame/design.md")],
        # a call that also reads the tree: its read counts as seen
        [_read("u5", record + "frame/questions.md"), _read("u6", "lib/x.py")],
        [_read("u7", record + "frame/questions.md")],
        # a path a command that is no read names is not read yet
        [removal | {"input": {"command": f"rm {record}gaps.md"}}],
        [_read("u9", record + "gaps.md")],
    ]
    lines = [{"type": "user", "message": {"content": "Review 1700000000-an-item."}}]
    for n, blocks in enumerate(calls, 1):
        lines += _call(f"m{n}", n, *blocks)
    done = _run(_write(tmp_path, lines), "1700000000-an-item", "--repo", tmp_path)
    assert done.returncode == 0, done.stderr
    # Beyond the stretch's first: calls 3 and 8 read a new path (11 M), calls 4
    # and 6 do not (10 M).
    row = (
        "| proofer | all | 5 the work item records | 1 | 7 | 5 | 4 | 21.00 | 5250"
        " | 2 | 11.00 | 2 | 10.00 |"
    )
    assert row in done.stdout.splitlines(), done.stdout


def test_the_probe_says_so_where_no_transcript_names_a_work_item(tmp_path):
    done = _run(_transcripts(tmp_path), "1700000000-another", "--repo", tmp_path)
    assert done.returncode == 1
    assert "no agent transcript there names one of the work items" in done.stderr


def test_the_probe_refuses_no_work_item_and_a_name_that_is_not_one(tmp_path):
    none = _run(_transcripts(tmp_path))
    assert none.returncode == 2, none.stderr
    bare = _run(tmp_path / "project", "nodash")
    assert bare.returncode == 2, bare.stderr
    assert "`nodash` is not `<number>-<words>`" in bare.stderr


def test_the_probe_names_no_path_of_one_machine():
    source = "\n".join(_lines(SCRIPT))
    assert not re.search(r"/Users/|/home/|[A-Z]:\\\\|\.claude/projects/-", source)
    # Both arguments are required, so no default stands in for them.
    assert _run().returncode == 2


def test_the_document_holds_the_sections_the_directory_names():
    readme = _lines(os.path.join(EXPERIMENTS, "README.md"))
    named = [m[1] for x in readme if (m := re.match(r"\d\. \*\*(.+?)\*\*", x))]
    assert named, "the README names no section"
    document = _lines(os.path.join(EXPERIMENTS, NAME + ".md"))
    assert [x[3:] for x in document if x.startswith("## ")] == named
