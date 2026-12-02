"""`lib/console.py`: a console a script cannot encode to must not turn
it into a silent pass.

The failure this holds is not "a message came out wrong". It is that a
script which raises while reading or printing dies with **stdout empty**, and
empty stdout is how a script run for its output says "nothing to see here".
The case of the stamp's drawer on such a console, the script the plugin's
`Stop` hook runs, is
`tests/skills/test_stamp.py#Test_main.test_the_plugins_stop_command_draws_on_a_console_it_cannot_encode_to`.
"""

import io
import os
import sys

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/console.py"

# `annotate` came here from `unverified_check.py` (#1482), and its cases
# with it.
console = load_lib_module("console.py", "console_for_its_own_file")


def cp949_stream():
    """A text stream a Korean Windows console would hand the process."""
    return io.TextIOWrapper(io.BytesIO(), encoding="cp949", errors="strict")


class Test_to_utf8:
    def test_accepts_each_of_the_three_streams_and_makes_it_utf8(self, monkeypatch):
        """The streams are stand-ins, so the verdict is the same whatever
        console the case runs under."""
        console = load_lib_module("console.py", "console_for_to_utf8")
        streams = {name: cp949_stream() for name in ("stdin", "stdout", "stderr")}
        for name, stream in streams.items():
            monkeypatch.setattr(sys, name, stream)
        console.to_utf8()
        said = {name: (s.encoding, s.errors) for name, s in streams.items()}
        assert said == {
            "stdin": ("utf-8", "replace"),
            "stdout": ("utf-8", "replace"),
            "stderr": ("utf-8", "backslashreplace"),
        }

    def test_refuses_to_raise_on_a_stream_that_is_absent_or_cannot_reconfigure(
        self, monkeypatch
    ):
        console = load_lib_module("console.py", "console_for_absent_streams")
        stderr = cp949_stream()
        monkeypatch.setattr(sys, "stdin", None)
        monkeypatch.setattr(sys, "stdout", io.StringIO())
        monkeypatch.setattr(sys, "stderr", stderr)
        console.to_utf8()
        assert (stderr.encoding, stderr.errors) == ("utf-8", "backslashreplace")


class Test_annotate:
    def test_accepts_a_path_as_git_spells_it_in_ci_and_plain_elsewhere(
        self, monkeypatch
    ):
        monkeypatch.setenv("GITHUB_ACTIONS", "true")
        assert (
            console.annotate("error", "a/b.md", 3, "m")
            == "::error file=a/b.md,line=3::m"
        )
        monkeypatch.delenv("GITHUB_ACTIONS")
        assert console.annotate("error", "a/b.md", 3, "m") == "a/b.md:3  m"

    def test_accepts_a_path_and_a_message_escaped_as_the_runner_reads_them(
        self, monkeypatch
    ):
        """Round 1's finding 2 of #1727: in CI a path holding `%`, `,`, `:`,
        a carriage return or a line feed stays one `file=` property of one
        line, each of the five escaped as GitHub's runner unescapes a
        property, and the message keeps its `:` and `,` and escapes the
        other three. Outside CI both print as given. Seen red against
        `annotate` as phase 3 of #1727 left it, which printed both raw."""
        monkeypatch.setenv("GITHUB_ACTIONS", "true")
        said = console.annotate("error", "src/a,b:c%d\r\ne.py", 0, "1%: a,\nb")
        assert said == "::error file=src/a%2Cb%3Ac%25d%0D%0Ae.py,line=0::1%25: a,%0Ab"
        monkeypatch.delenv("GITHUB_ACTIONS")
        plain = console.annotate("error", "src/a,b.py", 0, "1%: a,\nb")
        assert plain == "src/a,b.py:0  1%: a,\nb"

    def test_accepts_a_windows_path_as_git_spells_it_before_it_is_escaped(
        self, monkeypatch
    ):
        r"""Round 1's finding 2 of #1727: the escapes stand on the path as
        `lib/gitcmd.py#git_path` spells it, so a path `agentic unverified`
        builds with `\` on Windows names its file with `/`. `os.sep` is
        monkeypatched, as `tests/lib/test_gitcmd.py` does, so the Windows
        branch runs on every leg. Seen red with the call of `git_path` taken
        out of `annotate`, which the escape case leaves green."""
        monkeypatch.setattr(os, "sep", "\\")
        monkeypatch.setenv("GITHUB_ACTIONS", "true")
        said = console.annotate("error", "src\\a,b.py", 0, "m")
        assert said == "::error file=src/a%2Cb.py,line=0::m"

    @pytest.mark.parametrize("in_ci, line", [(True, "::notice::m"), (False, "m")])
    def test_refuses_to_name_a_path_it_was_not_given(self, monkeypatch, in_ci, line):
        if in_ci:
            monkeypatch.setenv("GITHUB_ACTIONS", "true")
        assert console.annotate("notice", None, 1, "m") == line


class Test_workflow_command:
    """`workflow_command` is the one spelling of a workflow command, and the
    one owner of its escape (#1740). It reads no environment variable, so the
    line is the same in CI and outside it."""

    def test_accepts_a_message_escaped_as_the_runner_unescapes_it(self, monkeypatch):
        monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
        assert (
            console.workflow_command("warning", "100%0A::error::x\r\ny: a,b")
            == "::warning::100%250A::error::x%0D%0Ay: a,b"
        )

    def test_accepts_a_file_and_a_line_with_the_property_escaped(self):
        said = console.workflow_command("notice", "m:1,2", "d/a,b:c%d\r\n.md", 7)
        assert said == "::notice file=d/a%2Cb%3Ac%25d%0D%0A.md,line=7::m:1,2"

    def test_refuses_to_name_a_file_it_was_not_given(self):
        assert console.workflow_command("error", "m") == "::error::m"
        assert console.workflow_command("error", "m", None, 3) == "::error::m"


class Test_write_output:
    """`write_output` came here from `.github/scripts/publish_release_note.py`
    (#1573), so that `tag_release.py` reads it without loading the release
    note's script."""

    def test_accepts_a_pair_appended_to_the_file_the_runner_names(
        self, monkeypatch, tmp_path
    ):
        out = tmp_path / "github_output"
        out.write_text("tag=\n", encoding="utf-8")
        monkeypatch.setenv("GITHUB_OUTPUT", str(out))
        console.write_output("created", "true")
        assert out.read_text(encoding="utf-8") == "tag=\ncreated=true\n"

    def test_refuses_to_write_without_a_file_or_to_raise_on_one_it_cannot_write(
        self, monkeypatch, tmp_path, capsys
    ):
        """No `$GITHUB_OUTPUT`, as on a laptop: nothing is written. One that
        cannot be written is printed and ignored, since the act it reports
        on already happened."""
        monkeypatch.delenv("GITHUB_OUTPUT", raising=False)
        console.write_output("created", "true")
        assert list(tmp_path.iterdir()) == []
        monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path))
        console.write_output("created", "true")
        assert "could not write created=true to $GITHUB_OUTPUT: " in (
            capsys.readouterr().out
        )


class Test_plural:
    """`plural` came here from five scripts (#1575), each of which printed
    `1 <word>` or `<count> <word>s`, and one of which also needed
    `directories`."""

    @pytest.mark.parametrize(
        "count, word, many, said",
        [
            (1, "file", None, "1 file"),
            (2, "file", None, "2 files"),
            (0, "issue", None, "0 issues"),
            (1, "directory", "directories", "1 directory"),
            (3, "directory", "directories", "3 directories"),
        ],
    )
    def test_accepts_one_as_the_word_and_any_other_count_as_its_plural(
        self, count, word, many, said
    ):
        assert console.plural(count, word, many) == said

    def test_refuses_to_add_an_s_to_a_plural_it_was_given(self):
        assert console.plural(2, "director", "directories") == "2 directories"


test_census = census_case(TARGET)
