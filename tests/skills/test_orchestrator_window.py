"""`skills/verify/scripts/orchestrator_window.py`, one class per function.

The calls of an orchestrating session that belong to one work item, and what
they cost (#2118). Each case lays out a config directory under `tmp_path`,
named by `CLAUDE_CONFIG_DIR`, with a session's transcript beside the
`<session>/subagents/` directory its segment stands under. The meter the module
takes is the real `session_cost.py`.
"""

import datetime as dt
import json
import os

import pytest
from conftest import ROOT, census_case, load_module

TARGET = "skills/verify/scripts/orchestrator_window.py"

WINDOW = load_module(os.path.join(ROOT, *TARGET.split("/")), "window_under_test")
SESSION_COST = load_module(
    os.path.join(ROOT, "skills", "verify", "scripts", "session_cost.py"),
    "session_cost_for_window",
)
METER = SESSION_COST.meter()

NAME = "1790000000-a-work-item"
BRANCH = "feat/12-a-work-item"
OTHER = "1790000001-another-item"
OTHER_BRANCH = "feat/13-another-item"
KEYS = [NAME, BRANCH]


def stamp_at(second):
    stamp = dt.datetime(2026, 8, 24, 10, 0, 0, tzinfo=dt.UTC) + dt.timedelta(
        seconds=second
    )
    return stamp.isoformat().replace("+00:00", "Z")


def use(uid, tool="Bash", **fields):
    return {"type": "tool_use", "id": uid, "name": tool, "input": fields}


def spawn(uid, prompt):
    return use(uid, "Agent", prompt=prompt, description="a spawn")


def message(second, *blocks, context=1000, output=10, key=None):
    """An assistant row: CONTEXT spread over the three input fields, so a sum
    that drops one of them is seen."""
    return json.dumps(
        {
            "timestamp": stamp_at(second),
            "message": {
                "id": key or f"m{second}",
                "content": list(blocks),
                "usage": {
                    "input_tokens": context - 2 * (context // 4),
                    "cache_creation_input_tokens": context // 4,
                    "cache_read_input_tokens": context // 4,
                    "output_tokens": output,
                },
            },
        }
    )


def result(second, uid):
    return json.dumps(
        {
            "timestamp": stamp_at(second),
            "message": {"content": [{"type": "tool_result", "tool_use_id": uid}]},
        }
    )


@pytest.fixture
def config(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    return tmp_path / "config" / "projects" / "-x-repo"


def lay(config, session, rows):
    """The session's transcript with ROWS, where ROWS is not None, and one
    segment under it, whose path is returned."""
    segment = config / session / "subagents" / "agent-a.jsonl"
    segment.parent.mkdir(parents=True, exist_ok=True)
    segment.write_text("{}\n", encoding="utf-8")
    if rows is not None:
        (config / f"{session}.jsonl").write_text(
            "\n".join(rows) + "\n", encoding="utf-8"
        )
    return str(segment)


def run_of():
    """A call before the window, the first spawn, two calls and a text answer
    inside it, the last call naming the work item, and a call after it."""
    return [
        message(0, use("t0", command=f"cat {NAME}/routing.md"), context=100),
        result(1, "t0"),
        message(10, spawn("t1", f"Records:\n{BRANCH}\n"), context=200, output=1),
        result(12, "t1"),
        message(20, use("t2", command="git status"), context=300, output=2),
        result(21, "t2"),
        message(30, {"type": "text", "text": "thinking"}, context=400, output=4),
        message(40, use("t3", command=f"ls {NAME}"), context=500, output=8),
        result(41, "t3"),
        message(50, use("t4", command="git log"), context=600, output=16),
        result(51, "t4"),
    ]


def read(segments, others=None):
    return WINDOW.read(METER, segments, KEYS, others or {})


def shown(config, rows, others=None):
    """The one block's lines, joined."""
    _rows, lines = read([lay(config, "s1", rows)], others)
    return "\n".join(lines)


class Test_session_of:
    def test_accepts_the_directory_above_subagents_as_the_session(self, tmp_path):
        root = str(tmp_path)
        segment = os.path.join(root, "-p", "s1", "subagents", "in", "a.jsonl")
        assert WINDOW.session_of(segment, root) == os.path.join(root, "-p", "s1.jsonl")

    def test_refuses_a_path_with_no_subagents_directory(self, tmp_path):
        root = str(tmp_path)
        for parts in (
            ("-p", "s1.jsonl"),
            ("-p", "s1", "subagents"),
            ("subagents", "a.jsonl"),
        ):
            assert WINDOW.session_of(os.path.join(root, *parts), root) is None


class Test_names:
    def test_accepts_a_key_read_from_each_string_by_itself(self):
        """A key that opens a line is named: read from a JSON dump, the `n` of
        the escaped newline would join it."""
        value = {"prompt": f"Records:\n{BRANCH}", "nested": [{"a": 1}]}
        assert WINDOW.names(value, METER, KEYS)
        assert WINDOW.names({"l": [{"k": NAME}]}, METER, KEYS)

    def test_refuses_a_longer_token(self):
        assert not WINDOW.names({"prompt": f"{BRANCH}-b and x{NAME}"}, METER, KEYS)
        assert not WINDOW.names(7, METER, KEYS)
        assert not WINDOW.names(None, METER, KEYS)


class Test_bounds:
    def test_accepts_the_first_spawn_and_the_last_call_as_the_bounds(self, config):
        """S2. The Bash call naming the item before the first spawn is
        outside, and so is the call after the last one naming it."""
        rows, lines = read([lay(config, "s1", run_of())])
        text = "\n".join(lines)
        assert "window 2026-08-24T10:00:10Z to 2026-08-24T10:00:40Z" in text, text
        assert "model calls 4" in text, text
        assert "context 200 at the first spawn, 350 mean, 500 largest" in text, text
        assert "output 15, cache write 350, cache read 350" in text, text
        assert len(rows) == 1
        assert rows[0]["numbers"]["calls"] == 3, rows
        assert rows[0]["numbers"]["call_turns"] == 3, rows
        assert rows[0]["largest_context"] == 500

    def test_a_call_with_no_result_does_not_close_the_window(self, config):
        rows = [
            message(0, spawn("t1", NAME)),
            result(1, "t1"),
            message(10, use("t2", command=NAME)),
        ]
        assert "model calls 1" in shown(config, rows)

    def test_an_unanswered_first_spawn_is_the_whole_window(self, config):
        text = shown(config, [message(0, spawn("t1", NAME), context=900)])
        assert "model calls 1" in text, text
        assert "900 at the first spawn" in text, text

    def test_refuses_a_window_with_no_spawn_naming_the_item(self, config):
        """S5's second case: the block says which of the two holds."""
        rows = [message(0, use("t1", command=NAME)), result(1, "t1")]
        table, lines = read([lay(config, "s1", rows)])
        assert table == []
        assert lines == [
            "  orchestrator 1  s1.jsonl: it holds no `Agent` call naming this "
            "work item, so there is no window to read"
        ]


class Test_messages_of:
    def test_refuses_a_row_with_no_timestamp(self, config):
        """A request the harness wrote down holds the conversation's calls and
        no stamp. Read as messages, its spawn would open the window."""
        blob = json.dumps(
            {
                "type": "api-request-blob",
                "message": {"role": "assistant", "content": [spawn("b1", NAME)]},
            }
        )
        rows = [blob, message(10, spawn("t1", NAME), context=700), result(11, "t1")]
        text = shown(config, rows)
        assert "700 at the first spawn" in text, text
        assert "window 2026-08-24T10:00:10Z" in text, text

    def test_accepts_a_message_split_over_rows_once_at_its_largest(self, config):
        rows = [
            message(0, spawn("t1", NAME), context=400, output=9, key="one"),
            message(1, use("t2", command="ls"), context=400, output=1, key="one"),
            result(2, "t1"),
        ]
        text = shown(config, rows)
        assert "model calls 1" in text, text
        assert "output 9, cache write 100, cache read 100" in text, text

    def test_an_unreadable_row_is_passed_over(self, config):
        rows = [
            "not json",
            "[1]",
            json.dumps({"timestamp": stamp_at(0), "message": "text"}),
            message(1, spawn("t1", NAME)),
        ]
        assert "model calls 1" in shown(config, rows)


class Test_context_of:
    def test_accepts_the_three_input_fields_as_the_context(self):
        held = {
            "usage": {
                "input_tokens": 1,
                "cache_creation_input_tokens": 2,
                "cache_read_input_tokens": 4,
                "output_tokens": 8,
            }
        }
        assert WINDOW.context_of(held, METER) == 7

    def test_refuses_output_tokens_as_context(self):
        assert WINDOW.context_of({"usage": {"output_tokens": 8}}, METER) == 0


class Test_figures:
    def test_refuses_a_message_of_zeros_as_a_model_call(self, config):
        """S6: a refused request is written with a usage of zeros."""
        rows = [
            message(0, spawn("t1", NAME), context=400),
            message(5, {"type": "text", "text": "refused"}, context=0, output=0),
            message(10, use("t2", command=NAME), context=800),
            result(11, "t2"),
        ]
        text = shown(config, rows)
        assert "model calls 2" in text, text
        assert "600 mean" in text, text

    def test_a_window_with_no_model_call_prints_dashes_and_no_zero(self, config):
        rows = [message(0, spawn("t1", NAME), context=0, output=0)]
        table, lines = read([lay(config, "s1", rows)])
        text = "\n".join(lines)
        assert "window — to —" in text, text
        assert "model calls —" in text, text
        assert "context — at the first spawn, — mean, — largest" in text, text
        assert "output —, cache write —, cache read —" in text, text
        assert table[0]["tokens"] is None
        assert table[0]["largest_context"] is None

    def test_accepts_another_item_a_spawn_in_the_window_names(self, config):
        """S3: by its directory name, whichever key named it, and only from a
        spawn inside the window."""
        others = {OTHER: [OTHER_BRANCH], "1790000002-third": ["feat/14-third"]}
        rows = [
            message(0, spawn("t0", "1790000002-third")),
            result(1, "t0"),
            message(10, spawn("t1", NAME)),
            result(11, "t1"),
            message(20, spawn("t2", f"on {OTHER_BRANCH}")),
            result(21, "t2"),
            message(30, use("t3", command=f"echo feat/14-third {NAME}")),
            result(31, "t3"),
        ]
        text = shown(config, rows, others)
        assert text.endswith(f"other work items in the window: {OTHER}"), text

    def test_no_other_item_named_says_so(self, config):
        text = shown(config, run_of(), {OTHER: [OTHER_BRANCH]})
        assert text.endswith("no other work item is named by a spawn in the window")


class Test_lines_of:
    def test_accepts_lines_that_open_with_the_label_and_name_the_file_alone(
        self, config, tmp_path
    ):
        """S8: no path, and no prompt or command text."""
        _rows, lines = read([lay(config, "s1", run_of())])
        assert len(lines) == 6, lines
        assert all(line.startswith("  orchestrator 1  ") for line in lines), lines
        assert lines[0].endswith("session s1.jsonl"), lines
        text = "\n".join(lines)
        assert str(tmp_path) not in text
        assert "git status" not in text and "Records" not in text

    def test_refuses_a_line_that_reads_as_a_posted_segment_name(self, config):
        _rows, lines = read([lay(config, "s1", run_of())])
        assert not [s for s in lines if SESSION_COST.POSTED_NAME.fullmatch(s.strip())]


class Test_read:
    def test_accepts_sessions_in_the_order_their_windows_open(self, config):
        """S4: the file that sorts first opens later, and the session with no
        window follows both."""
        late = [message(100, spawn("t1", NAME)), result(101, "t1")]
        early = [message(10, spawn("t1", NAME)), result(11, "t1")]
        segments = [
            lay(config, "a-late", late),
            lay(config, "b-early", early),
            lay(config, "0-absent", None),
        ]
        rows, lines = read(segments)
        assert [r["agent"] for r in rows] == ["orchestrator 1", "orchestrator 2"]
        heads = [s for s in lines if "  session " in s]
        assert heads[0].endswith("b-early.jsonl"), lines
        assert heads[1].endswith("a-late.jsonl"), lines
        assert lines[-1].startswith("  orchestrator 3  0-absent.jsonl: "), lines
        assert "absent or cannot be opened" in lines[-1]

    def test_two_segments_of_one_session_give_one_block(self, config):
        first = lay(config, "s1", run_of())
        second = os.path.join(os.path.dirname(first), "agent-b.jsonl")
        rows, _lines = read([first, second])
        assert len(rows) == 1

    def test_refuses_a_session_transcript_that_is_a_directory(self, config):
        segment = lay(config, "s1", None)
        (config / "s1.jsonl").mkdir()
        rows, lines = read([segment])
        assert rows == []
        assert "cannot be opened" in lines[0], lines


test_census = census_case(TARGET)
