"""`lib/session_context.py`: the context of a transcript's newest model call
(#2118 H1, S6, S11, S14). A model call is a stamped message whose input side
is above zero, and every failure reads as no figure."""

import json

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/session_context.py"

session_context = load_lib_module("session_context.py", "agentic_session_context")


def usage(fresh=0, written=0, read=0, output=999):
    return {
        "input_tokens": fresh,
        "cache_creation_input_tokens": written,
        "cache_read_input_tokens": read,
        "output_tokens": output,
    }


def row(block, stamp="2026-12-22T00:00:00Z", **more):
    return json.dumps(
        {"timestamp": stamp, "message": {"id": "m", "usage": block}, **more}
    )


def transcript(tmp_path, *lines):
    path = tmp_path / "s.jsonl"
    path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
    return str(path)


def test_the_context_is_the_input_side_of_the_newest_model_call(tmp_path):
    """The three input fields are summed and the output is not, and the
    newest call wins over an older, larger one."""
    path = transcript(tmp_path, row(usage(read=900)), row(usage(1, 20, 300)))
    assert session_context.newest(path) == 321


@pytest.mark.parametrize(
    "later",
    [
        row(usage()),
        row(usage(read=5), stamp=None),
        row(None),
        json.dumps({"timestamp": "t", "message": "text"}),
        "[1]",
        "not json",
        "",
    ],
    ids=["zeros", "no-stamp", "no-usage", "no-message", "no-object", "text", "blank"],
)
def test_a_later_row_that_is_no_model_call_is_passed_over(tmp_path, later):
    """S6. A refused request's message of zeros, a row with no stamp and a
    row that holds no usage are no model call."""
    path = transcript(tmp_path, row(usage(read=300)), later)
    assert session_context.newest(path) == 300


@pytest.mark.parametrize("value", ["12", None, True, 1.5])
def test_a_field_that_is_no_whole_number_counts_nothing(value):
    assert session_context.context_of(usage(fresh=value, read=10)) == 10


@pytest.mark.parametrize("path", [None, 7, "", "a\0b"], ids=repr)
def test_a_path_that_names_no_file_gives_no_figure(path):
    """S11. A number is a file descriptor to `open`, so it is refused before
    the open."""
    assert session_context.newest(path) is None


def test_an_absent_file_and_a_directory_give_no_figure(tmp_path):
    """S11."""
    assert session_context.newest(str(tmp_path / "absent.jsonl")) is None
    assert session_context.newest(str(tmp_path)) is None


def test_a_transcript_with_no_model_call_gives_no_figure(tmp_path):
    """S11."""
    assert session_context.newest(transcript(tmp_path, row(usage()))) is None


test_census = census_case(TARGET)
