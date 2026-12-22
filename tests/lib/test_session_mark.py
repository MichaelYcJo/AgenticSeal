"""`lib/session_mark.py`: the mark a session gets when it spawns one of the
plugin's agents (#1905 H1). Its presence is the whole signal, it names a file
only for a `session_id` that can, and every failure reads as no mark."""

import os

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/session_mark.py"

session_mark = load_lib_module("session_mark.py", "agentic_session_mark")


def test_a_marked_session_reads_marked_and_another_does_not(tmp_path):
    """The mark is an empty file named for the session under the common git
    directory, so a second session of the clone is not marked by it."""
    assert session_mark.mark(str(tmp_path), "abc-1")
    assert session_mark.marked(str(tmp_path), "abc-1")
    assert not session_mark.marked(str(tmp_path), "abc-2")
    path = tmp_path / session_mark.MARKS_DIR / "abc-1"
    assert path.read_bytes() == b""


def test_only_the_call_that_makes_the_mark_says_so(tmp_path):
    """#2118 S10. A second call leaves the mark as it is and says it did not
    make it, a mark an older build wrote among them."""
    assert session_mark.mark(str(tmp_path), "abc-1")
    assert not session_mark.mark(str(tmp_path), "abc-1")
    assert session_mark.marked(str(tmp_path), "abc-1")
    assert os.listdir(tmp_path / session_mark.MARKS_DIR) == ["abc-1"]


@pytest.mark.parametrize(
    "ident",
    [None, 7, "", "../x", "a/b", "a\\b", ".hidden", "-x", "a" * 129, "a b", "a\0b"],
    ids=lambda v: repr(v)[:20],
)
def test_a_session_id_that_cannot_name_a_file_marks_nothing(tmp_path, ident):
    """None, a non-string, an empty one, one with a separator, a leading dot
    or hyphen, one too long, a space and a NUL name no file: nothing is
    written, and nothing reads marked."""
    assert not session_mark.mark(str(tmp_path), ident)
    assert not session_mark.marked(str(tmp_path), ident)
    assert os.listdir(tmp_path) == []


def test_an_empty_common_directory_marks_nothing():
    """No common git directory names no place."""
    assert not session_mark.mark("", "abc")
    assert not session_mark.marked("", "abc")


def test_a_directory_that_cannot_be_written_leaves_no_mark(tmp_path):
    """The marks' directory stands as a file, so it cannot be made: False,
    no raise."""
    (tmp_path / session_mark.MARKS_DIR).write_text("x", encoding="utf-8")
    assert not session_mark.mark(str(tmp_path), "abc")
    assert not session_mark.marked(str(tmp_path), "abc")


test_census = census_case(TARGET)
