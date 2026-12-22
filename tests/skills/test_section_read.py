"""`skills/implement/scripts/section_read.py`, `agentic section`, the command
contract rule 24 has an agent open a file's section with (#2095).

The shell form it replaced ended a section at a `## ` line quoted inside a
fenced block, so each case here puts such a line where the form stopped.
"""

import os
import subprocess
import sys

import pytest
from conftest import ROOT, census_case, load_module

TARGET = "skills/implement/scripts/section_read.py"

SECTION = load_module(os.path.join(ROOT, *TARGET.split("/")), "section_read_under_test")
test_census = census_case(TARGET)

FENCED = [
    "# Title",
    "",
    "## A",
    "",
    "```markdown",
    "## Example",
    "### Deeper example",
    "```",
    "",
    "after the fence",
    "",
    "### B",
    "",
    "under B",
    "",
    "<!--",
    "## Commented",
    "-->",
    "",
    "## C",
    "",
    "under C",
    "",
    "### D",
    "under D",
]


@pytest.fixture
def document(tmp_path):
    path = tmp_path / "doc.md"
    path.write_bytes(("\n".join(FENCED) + "\n").encode("utf-8"))
    return str(path)


def ran(capsysbinary, *argv):
    code = SECTION.main(list(argv))
    said = capsysbinary.readouterr()
    return code, said.out.decode("utf-8"), said.err.decode("utf-8")


def block(first, last):
    """The fixture's lines from FIRST to the one before LAST, as the file
    holds them."""
    end = len(FENCED) if last is None else FENCED.index(last)
    return "".join(line + "\n" for line in FENCED[FENCED.index(first) : end])


class Test_headings:
    def test_accepts_each_heading_outside_a_fence_and_a_comment(self):
        found = SECTION.headings(FENCED)
        assert [line for _i, line in found] == [
            "# Title",
            "## A",
            "### B",
            "## C",
            "### D",
        ]

    def test_refuses_a_fenced_and_a_commented_heading_line(self):
        lines = [line for _i, line in SECTION.headings(FENCED)]
        for quoted in ("## Example", "### Deeper example", "## Commented"):
            assert quoted not in lines


class Test_spans:
    def test_accepts_a_section_past_a_fenced_and_a_commented_heading_line(self):
        assert SECTION.spans(FENCED, "## A") == [
            (FENCED.index("## A"), FENCED.index("## C"))
        ]

    def test_accepts_a_lower_level_to_the_next_of_its_level_or_higher(self):
        assert SECTION.spans(FENCED, "### B") == [
            (FENCED.index("### B"), FENCED.index("## C"))
        ]
        assert SECTION.spans(FENCED, "### D") == [(FENCED.index("### D"), len(FENCED))]

    def test_refuses_a_line_that_opens_with_other_words(self):
        assert SECTION.spans(FENCED, "## Nowhere") == []


class Test_asked:
    def test_accepts_a_run_of_hashes_a_space_and_words(self):
        for heading in ("# A", "## What is wrong", "###### F"):
            assert SECTION.asked(heading), heading

    def test_refuses_any_other_argument(self):
        for heading in ("A", "##A", "## ", "####### A", "## A\n## C", "  # A"):
            assert not SECTION.asked(heading), heading
        assert not SECTION.asked("##\tA")


class Test_main:
    def test_accepts_a_section_and_writes_every_line_of_it(
        self, capsysbinary, document
    ):
        code, out, err = ran(capsysbinary, document, "## A")
        assert (code, out, err) == (0, block("## A", "## C"), "")
        assert "### B\n" in out

    def test_accepts_each_heading_opening_with_the_words(self, capsysbinary, tmp_path):
        path = tmp_path / "two.md"
        # Bytes, so that Windows writes no CR the expected text does not hold.
        path.write_bytes(
            b"## Fix one\nfirst\n## Other\nnot asked\n  ## Fix two\nsecond\n"
        )
        assert ran(capsysbinary, str(path), "## Fix")[:2] == (
            0,
            "## Fix one\nfirst\n  ## Fix two\nsecond\n",
        )

    def test_accepts_the_files_line_ends_and_a_byte_order_mark(
        self, capsysbinary, tmp_path
    ):
        path = tmp_path / "crlf.md"
        path.write_bytes(b"\xef\xbb\xbf## A\r\none\r\ntwo")
        assert ran(capsysbinary, str(path), "## A")[:2] == (0, "## A\r\none\r\ntwo")

    def test_accepts_no_heading_and_lists_line_numbers(self, capsysbinary, document):
        code, out, _err = ran(capsysbinary, document)
        assert code == 0
        expected = [
            f"{FENCED.index(line) + 1}:{line}"
            for line in ("# Title", "## A", "### B", "## C", "### D")
        ]
        assert out.splitlines() == expected

    def test_accepts_a_lone_cr_and_numbers_each_heading_by_its_line_feeds(
        self, capsysbinary, tmp_path
    ):
        # `Read` and `git grep -n` end a line at a line feed alone, so a lone
        # CR above a heading moves no number the listing gives (#2095's
        # first inspection withheld on it).
        path = tmp_path / "cr.md"
        path.write_bytes(b"## A\rx\n## B\ny\r\n## C\n")
        assert ran(capsysbinary, str(path))[:2] == (0, "1:## A\n2:## B\n4:## C\n")

    @pytest.mark.parametrize(
        "asked", ["## Example", "## Commented", "## Nowhere", "# A"]
    )
    def test_refuses_a_heading_not_found_at_exit_1(self, capsysbinary, document, asked):
        code, out, err = ran(capsysbinary, document, asked)
        assert (code, out) == (1, "")
        assert asked in err and err.count("\n") == 1

    def test_refuses_an_argument_that_is_no_heading_line_at_exit_2(
        self, capsysbinary, document
    ):
        code, out, err = ran(capsysbinary, document, "##A")
        assert (code, out) == (2, "")
        assert "is not one to six" in err and err.count("\n") == 1

    def test_refuses_a_file_that_cannot_be_read_as_utf_8_at_exit_2(
        self, capsysbinary, tmp_path
    ):
        latin = tmp_path / "latin.md"
        latin.write_bytes(b"## A\n\xff\n")
        for path in (str(latin), str(tmp_path / "absent.md")):
            code, out, err = ran(capsysbinary, path, "## A")
            assert (code, out) == (2, "")
            assert "could not be read as UTF-8" in err and err.count("\n") == 1

    def test_accepts_the_command_through_agentic(self, document):
        agentic = os.path.join(ROOT, "skills", "implement", "scripts", "agentic.py")
        done = subprocess.run(
            [sys.executable, agentic, "section", document, "## A"],
            capture_output=True,
            check=False,
        )
        assert done.returncode == 0, done.stderr
        assert done.stdout.decode("utf-8").replace("\r\n", "\n") == block(
            "## A", "## C"
        )
