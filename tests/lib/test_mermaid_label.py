"""`lib/mermaid_label.py`, one class per function.

The text of a Mermaid label made from a line a record holds: `cut` gives
the line as a flow holds it, and `label` and `escaped` give what stands
between the quotes of a Mermaid node or edge. The readers are
`skills/code-review/scripts/run_path.py` and, through it, the body's path
section.
"""

import os
import re

from conftest import ROOT, census_case, load_module

TARGET = "lib/mermaid_label.py"

LABEL = load_module(os.path.join(ROOT, *TARGET.split("/")), "mermaid_label_under_test")

# S2 of #1842: each character the design names as one that would break the
# block or the body, in one line.
TROUBLE = 'a "quote" [b] {c} d|e `f` ``` <details> #3 Closes #12'


def unescaped(text):
    """TEXT with each `#<base 10>;` read back as its character, as Mermaid
    reads an entity code."""
    return re.sub(r"#([0-9]+);", lambda m: chr(int(m[1])), text)


class Test_cut:
    """The two cases differ by the line's length against `WIDTH`."""

    def test_accepts_a_line_of_the_width_or_shorter_whole(self):
        """S3: a line of exactly 80 characters, and a shorter one, stand
        whole."""
        line = "x" * LABEL.WIDTH
        assert LABEL.cut(line) == line
        assert LABEL.cut("short") == "short"

    def test_refuses_a_line_longer_than_the_width_past_its_cut(self):
        """S3: a line of 81 characters holds its first 77, then `...`, 80
        in all."""
        line = "abcdefghij" * 8 + "z"
        held = LABEL.cut(line)
        assert held == line[:77] + "..."
        assert len(held) == LABEL.WIDTH


class Test_escaped:
    """The two cases differ by whether a character is a letter, a digit or
    a space."""

    def test_accepts_letters_digits_and_spaces_as_they_stand(self):
        """H3: letters and digits of any script, and spaces, are written as
        themselves."""
        assert LABEL.escaped("Phase 2 단계 Ünïcode 9") == "Phase 2 단계 Ünïcode 9"

    def test_refuses_every_other_character_as_itself(self):
        """S2, H3: each character that is no letter, digit or space is
        written as `#`, its code point in base 10 and `;`, so none of the
        characters that end a label, a fence or the block, or read to GitHub
        as a tag or a reference, stands as itself, and reading the codes
        back gives the line."""
        said = LABEL.escaped(TROUBLE)
        for char in '"[]{}|`<>':
            assert char not in said, char
        assert "#" not in re.sub(r"#[0-9]+;", "", said)
        assert "Closes #12" not in said
        assert "#34;quote#34;" in said
        assert "#35;3" in said
        assert unescaped(said) == TROUBLE
        assert LABEL.escaped("a\tb") == "a#9;b"


class Test_label:
    """The two cases differ by the line's length against `WIDTH`."""

    def test_accepts_a_short_line_escaped_whole(self):
        """S2, S3: a line no longer than the width is escaped whole."""
        assert LABEL.label(TROUBLE) == LABEL.escaped(TROUBLE)

    def test_refuses_a_long_line_past_its_cut_and_writes_the_dots_as_they_stand(
        self,
    ):
        """S3, H3: the cut is taken on the copied text before it is
        escaped, so a long line's label is its first 77 characters escaped,
        then `...` as it stands."""
        line = "[" + "y" * 90
        held = LABEL.label(line)
        assert held == "#91;" + "y" * 76 + "..."
        assert unescaped(held) == LABEL.cut(line)


test_census = census_case(TARGET)
