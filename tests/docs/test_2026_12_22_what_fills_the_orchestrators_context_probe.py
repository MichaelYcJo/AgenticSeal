"""`docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py`,
run over a fixture transcript, and the document it stands under.

#2133's design gives the cases here:

  S1  the document holds the sections `docs/experiments/README.md` names, in
      that order
  S2  a model call that stands on several lines counts once, and a line that
      is no JSON is passed over
  S3  a hand-back counts for the calls that hold it until a compaction drops
      it, and the split sums to the `usage` figures
  S4  with no model call up to the timestamp, or without the arguments, the
      probe says which and prints no table
  S5  the probe names no path of one machine and quotes no transcript
"""

import json
import os
import re

import pytest
from conftest import ROOT, census_case, run_script

TARGET = "docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py"
test_census = census_case(TARGET)

EXPERIMENTS = os.path.join(ROOT, "docs", "experiments")
NAME = "2026-12-22-what-fills-the-orchestrators-context"
SCRIPT = os.path.join(EXPERIMENTS, NAME, "probe.py")
END = "2026-01-01T00:59:00"
SENTENCE = "the quick brown fox jumps over the lazy dog near the river bank"


def _request(name, *tail, keep=1):
    return {"type": "api-request", "id": name, "tail": list(tail), "keep": keep}


def _blob(name, text):
    message = {"role": "user", "content": [{"type": "text", "text": text}]}
    return {"type": "api-request-blob", "hash": name, "message": message}


def _call(n, size, request, output=100, *texts):
    """One model call, one transcript line for each content block, each
    repeating the call's usage as Claude Code writes them."""
    usage = {
        "input_tokens": 0,
        "cache_creation_input_tokens": size // 2,
        "cache_read_input_tokens": size - size // 2,
        "output_tokens": output,
    }
    return [
        {
            "type": "assistant",
            "requestRef": request,
            "timestamp": f"2026-01-01T00:0{n}:00.000Z",
            "message": {
                "id": f"m{n}",
                "model": "a-model",
                "usage": usage,
                "content": [{"type": "text", "text": text}],
            },
        }
        for text in texts or ["Working."]
    ]


def _compacted():
    """Four calls. A crafter's hand-back enters with the second and is held by
    the third; the fourth stands after a compaction, which dropped it."""
    handback = f'<agent-message from="a1">{SENTENCE}</agent-message>'
    return [
        _blob("h1", "Start the run."),
        _blob("h2", handback),
        _blob("h3", "This session is being continued from an earlier one."),
        _request("r1", "h1", keep=0),
        *_call(1, 1_000_000, "r1", 100_000),
        _request("r2", "h2"),
        *_call(2, 1_300_000, "r2", 100_000),
        _request("r3"),
        *_call(3, 1_400_000, "r3", 100_000),
        _request("r4", "h3", keep=0),
        *_call(4, 500_000, "r4", 100_000),
    ]


def _write(tmp_path, lines):
    path = tmp_path / "session.jsonl"
    path.write_bytes("".join(x + "\n" for x in lines).encode())
    agents = tmp_path / "session" / "subagents"
    agents.mkdir(parents=True)
    (agents / "agent-a1.meta.json").write_bytes(b'{"agentType": "agentic:crafter"}')
    return path


def _transcript(tmp_path, rows):
    return _write(tmp_path, [json.dumps(x) for x in rows])


def test_a_call_on_several_lines_counts_once(tmp_path):
    rows = [
        _blob("h1", "Start the run."),
        _request("r1", "h1", keep=0),
        *_call(1, 1_000_000, "r1", 100, "One.", "Two.", "Three."),
    ]
    lines = [json.dumps(x) for x in rows]
    done = run_script(
        SCRIPT, _write(tmp_path, [lines[0], "no JSON {", *lines[1:]]), END
    )
    assert done.returncode == 0, done.stderr
    assert "calls 1 context summed 1000000" in done.stdout.splitlines()[0]


def test_a_compaction_drops_the_hand_back_and_the_split_adds_up(tmp_path):
    done = run_script(SCRIPT, _transcript(tmp_path, _compacted()), END)
    assert done.returncode == 0, done.stderr
    out = done.stdout
    assert "sum of the split 4200000 against usage 4200000 difference" in out
    # 200,000 tokens came in with the second call: it and the third hold them.
    assert re.search(r"^ {3}crafter +1 +200000 +0\.40 M", out, re.M), out
    assert re.search(r"^stretch 2 .* calls 1 first context 500000 ", out, re.M), out


@pytest.mark.parametrize(
    "text",
    [
        "The user hasn't heard from you in a while: say what you're doing.",
        "Note: a/file.md changed on disk since you last read it.",
    ],
)
def test_a_reminder_of_the_harness_is_no_message_of_the_person(tmp_path, text):
    rows = [
        _blob("h1", "Start the run."),
        _blob("h2", text),
        _request("r1", "h1", keep=0),
        *_call(1, 1_000_000, "r1", 100_000),
        _request("r2", "h2"),
        *_call(2, 1_300_000, "r2", 100_000),
    ]
    done = run_script(SCRIPT, _transcript(tmp_path, rows), END)
    assert done.returncode == 0, done.stderr
    assert re.search(r"^ {3}reminders +1 +200000 ", done.stdout, re.M), done.stdout


def test_the_probe_says_so_where_no_call_stands_up_to_the_timestamp(tmp_path):
    done = run_script(
        SCRIPT, _transcript(tmp_path, _compacted()), "2025-12-31T00:00:00"
    )
    assert done.returncode == 1, done.stderr
    assert "no model call up to 2025-12-31T00:00:00" in done.stderr
    assert done.stdout == ""


def test_the_probe_says_how_it_is_run_where_an_argument_is_missing(tmp_path):
    for args in ((), (_transcript(tmp_path, _compacted()),)):
        done = run_script(SCRIPT, *args)
        assert done.returncode == 2, done.stderr
        assert done.stderr.startswith("usage: probe.py ")
        assert done.stdout == ""


def test_the_probe_names_no_path_of_one_machine():
    with open(SCRIPT, encoding="utf-8") as handle:
        source = handle.read()
    assert not re.search(r"/(Users|home)/|[A-Z]:\\\\|\.claude/projects/-", source)


def test_the_probe_prints_no_line_of_the_transcript(tmp_path):
    done = run_script(SCRIPT, _transcript(tmp_path, _compacted()), END)
    assert done.returncode == 0, done.stderr
    for words in (SENTENCE, "Start the run.", "Working.", "being continued"):
        assert words not in done.stdout, done.stdout


def test_the_document_holds_the_sections_the_directory_names():
    with open(os.path.join(EXPERIMENTS, "README.md"), encoding="utf-8") as handle:
        readme = handle.read().splitlines()
    named = [m[1] for x in readme if (m := re.match(r"\d\. \*\*(.+?)\*\*", x))]
    assert named, "the README names no section"
    with open(os.path.join(EXPERIMENTS, NAME + ".md"), encoding="utf-8") as handle:
        document = handle.read().splitlines()
    assert [x[3:] for x in document if x.startswith("## ")] == named
