"""`skills/implement/scripts/record_replace.py`, `agentic replace`.

A case writes a work item's records under its `tmp_path` and runs the
command's `main` with stdin handed as bytes. A record is read back as bytes, so
a case holds every byte (#2119, A2 to A11 of its design).
"""

import io
import json
import os
import pathlib

import conftest
import pytest
from conftest import census_case, load_module, mark_root, symlink_or_skip
from test_core_start import start

TARGET = "skills/implement/scripts/record_replace.py"

ROOT = pathlib.Path(conftest.ROOT)
REPLACE = load_module(ROOT / TARGET, "record_replace_under_test")

ITEM = "1780000000-a-work-item"

BEFORE = (
    "The quote check refuses a line of pr.md whose words no longer stand "
    "in the file it names."
)
AFTER = BEFORE.replace("no longer stand", "do not stand")
SPAN = "pr.md whose words no longer stand in the"


def design_record(sentence):
    """A `frame/design.md` whose fifth line is SENTENCE."""
    return f"# Design\n\n## Scope\n\n{sentence}\n"


def quoted(sentence):
    """A `frame/plan.md` whose third line holds SENTENCE."""
    return f"# Plan\n\n- {sentence}\n"


def item(where, files, marked=True):
    """A repository at WHERE whose `agentory/` root holds `ITEM`, its records
    FILES, a mapping of `/`-joined paths under the item's directory to text or
    bytes. The item's directory."""
    home = where / "agentory"
    if marked:
        mark_root(home)
    else:
        home.mkdir(parents=True)
    directory = home / "threads" / ITEM
    directory.mkdir(parents=True, exist_ok=True)
    for rel, text in files.items():
        path = directory.joinpath(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
    return directory


def stdin_of(old, new):
    """Stdin as a quoted heredoc hands it: the two texts around the line."""
    return f"{old}\n<<< with >>>\n{new}\n".encode()


def snapshot(directory):
    """The bytes of each file under DIRECTORY."""
    return {
        str(p.relative_to(directory)): p.read_bytes()
        for p in sorted(directory.rglob("*"))
        if p.is_file()
    }


def run(capsys, record, body):
    """`(exit code, stdout, stderr)` of the command over RECORD with BODY on
    stdin."""
    code = REPLACE.main([str(record)], stdin=io.BytesIO(body))
    out = capsys.readouterr()
    return code, out.out, out.err


@pytest.fixture
def records(tmp_path):
    """A work item whose design states `BEFORE` once and whose plan quotes it."""
    return item(
        tmp_path,
        {"frame/design.md": design_record(BEFORE), "frame/plan.md": quoted(BEFORE)},
    )


class Test_main:
    def test_accepts_one_place_writes_it_and_names_the_copy_left(self, records, capsys):
        """A2: exit 0, only the one place changes, and the plan's line is named
        with the words that stand there."""
        record = records / "frame" / "design.md"
        code, out, err = run(capsys, record, stdin_of(BEFORE, AFTER))
        assert (code, err) == (0, ""), err
        assert record.read_bytes() == design_record(AFTER).encode()
        assert (records / "frame" / "plan.md").read_bytes() == quoted(BEFORE).encode()
        lines = out.split("\n")
        assert lines[0] == (
            f"agentic replace: replaced one text in `frame/design.md` of work item {ITEM}"
        )
        assert lines[1].startswith(
            "agentic replace: words this replacement took out of `frame/design.md`"
        ), out
        assert f'- `frame/plan.md` line 3: "{SPAN}"' in lines, out

    def test_accepts_and_names_the_places_the_hook_names(self, tmp_path, capsys):
        """A3: over two copies of one set of records, the hook after an `Edit`
        and the command name the same places in the same order."""
        files = {
            "frame/design.md": design_record(BEFORE),
            "frame/plan.md": quoted(BEFORE),
            "pr.md": quoted(BEFORE) + quoted(BEFORE),
        }
        by_command = item(tmp_path / "command", files)
        by_hook = item(
            tmp_path / "hook", {**files, "frame/design.md": design_record(AFTER)}
        )
        code, out, _ = run(
            capsys, by_command / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert code == 0
        payload = {
            "hook_event_name": "PostToolUse",
            "tool_name": "Edit",
            "tool_input": {
                "file_path": str(by_hook / "frame" / "design.md"),
                "old_string": BEFORE,
                "new_string": AFTER,
            },
        }
        said = json.loads(start(json.dumps(payload), event="PostToolUse"))
        context = said["hookSpecificOutput"]["additionalContext"]
        named = [line for line in context.split("\n") if line.startswith("- ")]
        assert len(named) == 3, named
        assert [line for line in out.split("\n") if line.startswith("- ")] == named

    def test_accepts_and_says_the_look_found_no_place(self, tmp_path, capsys):
        """A4: the line says what the look searched and what it does not look
        for, and does not say that no copy is left."""
        directory = item(tmp_path, {"frame/design.md": design_record(BEFORE)})
        code, out, err = run(
            capsys, directory / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert (code, err) == (0, "")
        assert out.split("\n")[1] == REPLACE.NONE, out
        assert "the look found no place" in REPLACE.NONE
        assert "in other words or beside other words is not looked for" in REPLACE.NONE
        assert "no record" not in REPLACE.NONE

    @pytest.mark.parametrize(
        ("text", "old", "times"),
        [
            (design_record(BEFORE), "words that stand nowhere", 0),
            (design_record(BEFORE) + design_record(BEFORE), BEFORE, 2),
            ("# T\n\naaa\n", "aa", 2),
        ],
        ids=["no place", "two places", "two overlapping places"],
    )
    def test_refuses_a_text_that_does_not_stand_once(
        self, tmp_path, capsys, text, old, times
    ):
        """A5: exit 1, the count on stderr, nothing written."""
        directory = item(tmp_path, {"frame/design.md": text})
        before = snapshot(directory)
        code, out, err = run(
            capsys, directory / "frame" / "design.md", stdin_of(old, "new")
        )
        assert (code, out) == (1, "")
        assert f"stands at {times} places in `frame/design.md`" in err, err
        assert snapshot(directory) == before

    @pytest.mark.parametrize(
        ("body", "why"),
        [
            (b"old\nnew\n", "no line that is exactly"),
            (b"a\n <<< with >>>\nb\n", "no line that is exactly"),
            (b"a\n<<< with >>>\nb\n<<< with >>>\nc\n", "holds 2 lines"),
            (b"<<< with >>>\nnew\n", "the old text is empty"),
            (b"Design\n<<< with >>>\nDesign\n", "are the same"),
        ],
        ids=["no line", "indented line", "two lines", "empty old", "old equals new"],
    )
    def test_refuses_another_form_of_stdin(self, records, capsys, body, why):
        """A6: exit 1, the cause on stderr, nothing written."""
        before = snapshot(records)
        code, out, err = run(capsys, records / "frame" / "design.md", body)
        assert (code, out) == (1, "")
        assert why in err, err
        assert snapshot(records) == before

    @pytest.mark.parametrize(
        ("rel", "why"),
        [
            ("trail/phases/phase-1.md", "under the work item's `trail/`"),
            ("inspection.md", "the inspector's `inspection.md`"),
            ("frame/notes.txt", "does not end in `.md`"),
            ("../../follow-up.md", "stands in no `threads/<id>/`"),
        ],
        ids=["trail", "inspection", "not markdown", "outside a work item"],
    )
    def test_refuses_a_file_the_look_does_not_read(self, records, capsys, rel, why):
        """A7: exit 1, why on stderr, nothing written."""
        path = records.joinpath(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(design_record(BEFORE), encoding="utf-8")
        before = path.read_bytes()
        code, out, err = run(capsys, path, stdin_of(BEFORE, AFTER))
        assert (code, out) == (1, "")
        assert why in err, err
        assert path.read_bytes() == before

    def test_refuses_a_root_that_does_not_open_with_the_marker(self, tmp_path, capsys):
        """A7: a `threads/` under an unmarked directory is no work item."""
        directory = item(
            tmp_path, {"frame/design.md": design_record(BEFORE)}, marked=False
        )
        record = directory / "frame" / "design.md"
        code, _, err = run(capsys, record, stdin_of(BEFORE, AFTER))
        assert code == 1 and "opens with the marker" in err, err
        assert record.read_bytes() == design_record(BEFORE).encode()

    def test_refuses_a_path_through_a_link(self, records, capsys):
        """A7: a link on the way down to the file, nothing written."""
        link = records / "linked"
        symlink_or_skip(records / "frame", link)
        code, _, err = run(capsys, link / "design.md", stdin_of(BEFORE, AFTER))
        assert code == 1 and "a link stands on the path" in err, err
        assert (records / "frame" / "design.md").read_bytes() == design_record(
            BEFORE
        ).encode()

    def test_accepts_a_relative_path(self, records, capsys, monkeypatch):
        """A7: a relative path is read from the directory the command runs in."""
        monkeypatch.chdir(records / "frame")
        code, _, err = run(capsys, "design.md", stdin_of(BEFORE, AFTER))
        assert (code, err) == (0, "")
        assert (records / "frame" / "design.md").read_bytes() == design_record(
            AFTER
        ).encode()

    def test_refuses_a_record_that_is_not_there(self, records, capsys):
        """A8: exit 2, the file named."""
        missing = records / "frame" / "gone.md"
        code, _, err = run(capsys, missing, stdin_of(BEFORE, AFTER))
        assert code == 2 and "gone.md could not be read" in err, err
        assert not missing.exists()

    @pytest.mark.parametrize("rel", ["frame/design.md", "frame/plan.md"])
    def test_refuses_a_record_that_is_not_utf8(self, records, capsys, rel):
        """A8: the edited record or another record of the item: exit 2, the
        file named, every record as it stood."""
        path = records.joinpath(*rel.split("/"))
        path.write_bytes(b"\xff\xfe " + BEFORE.encode())
        before = snapshot(records)
        code, out, err = run(
            capsys, records / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert (code, out) == (2, "")
        assert f"{os.path.basename(rel)} could not be read" in err, err
        assert snapshot(records) == before

    def test_refuses_stdin_that_is_not_utf8(self, records, capsys):
        """A8."""
        before = snapshot(records)
        code, _, err = run(capsys, records / "frame" / "design.md", b"\xff\n")
        assert code == 2 and "stdin could not be read" in err, err
        assert snapshot(records) == before

    def test_refuses_a_record_it_cannot_write(self, records, capsys, monkeypatch):
        """A8: exit 2, the file named, every record as it stood."""

        def denied(*_args):
            raise PermissionError("denied")

        monkeypatch.setattr(os, "replace", denied)
        before = snapshot(records)
        code, out, err = run(
            capsys, records / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert (code, out) == (2, "")
        assert "design.md could not be written" in err, err
        assert snapshot(records) == before

    def test_refuses_to_leave_a_record_cut_where_the_write_stops(
        self, records, capsys, monkeypatch
    ):
        """A10: the write raises part way, and the record stands whole, with
        no file left beside it."""
        real = os.fdopen

        def stopping(handle, *args, **kwargs):
            out = real(handle, *args, **kwargs)
            write = out.write

            def part(text):
                write(text[: len(text) // 2])
                raise OSError("the disk is full")

            out.write = part
            return out

        monkeypatch.setattr(os, "fdopen", stopping)
        before = snapshot(records)
        code, _, err = run(
            capsys, records / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert code == 2 and "the disk is full" in err, err
        assert snapshot(records) == before

    def test_refuses_arguments_argparse_refuses(self, capsys):
        """A8: exit 2."""
        with pytest.raises(SystemExit) as stopped:
            REPLACE.main([], stdin=io.BytesIO(b""))
        assert stopped.value.code == 2

    def test_accepts_crlf_records_and_keeps_every_other_byte(self, tmp_path, capsys):
        """A9: a two-line old text is matched and written with the record's
        `\\r\\n`."""
        text = b"# Design\r\n\r\nfirst line\r\nsecond line\r\ntail\r\n"
        directory = item(tmp_path, {"frame/design.md": text})
        record = directory / "frame" / "design.md"
        code, _, err = run(
            capsys, record, stdin_of("first line\nsecond line", "one\ntwo\nthree")
        )
        assert (code, err) == (0, ""), err
        assert record.read_bytes() == (
            b"# Design\r\n\r\none\r\ntwo\r\nthree\r\ntail\r\n"
        )

    def test_accepts_stdin_with_crlf_line_ends(self, records, capsys):
        """H2: each `\\r\\n` of stdin is read as `\\n`."""
        record = records / "frame" / "design.md"
        body = stdin_of(BEFORE, AFTER).replace(b"\n", b"\r\n")
        code, _, err = run(capsys, record, body)
        assert (code, err) == (0, ""), err
        assert record.read_bytes() == design_record(AFTER).encode()

    def test_accepts_and_counts_the_places_over_the_limit(self, tmp_path, capsys):
        """A11: the places that fit are listed and the rest counted."""
        directory = item(
            tmp_path,
            {
                "frame/design.md": design_record(BEFORE),
                "frame/plan.md": quoted(BEFORE) * 300,
            },
        )
        code, out, _ = run(
            capsys, directory / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert code == 0
        listed = [line for line in out.split("\n") if line.startswith("- `")]
        counted = [line for line in out.split("\n") if line.endswith("not listed")]
        assert len(counted) == 1, out[-500:]
        assert counted[0] == f"- and {300 - len(listed)} more places, not listed"


class Test_split:
    @pytest.mark.parametrize(
        ("text", "old", "new"),
        [
            ("a\n<<< with >>>\nb\n", "a", "b"),
            ("a\n\n<<< with >>>\nb\n\n", "a\n", "b\n"),
            ("a\n<<< with >>>\n", "a", ""),
            ("a\n<<< with >>>\n\n", "a", ""),
            ("a\n<<< with >>>\nb", "a", "b"),
        ],
        ids=["plain", "kept line ends", "delete", "delete after a blank", "no end"],
    )
    def test_accepts_the_texts_on_each_side_of_the_line(self, text, old, new):
        """H2: which line end belongs to the form and which to a text."""
        assert REPLACE.split(text) == (old, new, "")

    def test_refuses_a_stdin_with_no_line_between_the_texts(self):
        assert REPLACE.split("a\nb\n") == (None, None, REPLACE.NO_WITH)


class Test_standing:
    def test_accepts_and_counts_overlapping_places(self):
        assert REPLACE.standing("aaaa", "aa") == [0, 1, 2]

    def test_refuses_to_find_a_text_that_does_not_stand(self):
        assert REPLACE.standing("aaaa", "b") == []


test_census = census_case(TARGET)
