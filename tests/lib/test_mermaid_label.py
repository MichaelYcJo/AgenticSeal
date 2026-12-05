"""`lib/mermaid_label.py`, one class per function.

The text of a Mermaid label made from text a record holds: `escaped`
gives what stands between the quotes of a Mermaid node or edge. The
readers are `skills/code-review/scripts/run_path.py` and, through it, the
body's path section.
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


test_census = census_case(TARGET)
