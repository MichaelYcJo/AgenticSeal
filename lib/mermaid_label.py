"""The text of a Mermaid label made from a line a record holds.

`agentic path` copies lines of a work item's records into the steps of its
flowchart, and the pull request body carries the same flowchart in a fenced
`mermaid` block (`skills/code-review/scripts/run_path.py`). A copied line can
hold any character, and one character can end a label, the fence or the
block, or read to GitHub as a tag or a reference to an issue.

`cut` gives the line as a flow holds it: whole where it is `WIDTH`
characters or fewer, and otherwise its first `WIDTH` less three characters
followed by `CUT`. `escaped` writes each character that is no letter or
digit, as Unicode classes them, and no space, as `#`, its code point in base
10 and `;`, the entity code Mermaid's flowchart syntax reads inside a quoted
label. A set of characters that pass is closed, where a list of characters
that break would be a sample of the ones seen. `label` is the cut line
escaped, with the cut taken on the copied text before the escape, so `CUT`
is written as it stands.

Standard library only, and Python 3.9 syntax: `pr_body.py` reaches it on
whatever `python3` starts it.
"""

import unicodedata

# The most characters of a copied line a flow holds, its cut's dots among
# them.
WIDTH = 80
# What stands after a line's opening where the line was cut.
CUT = "..."


def cut(line):
    """LINE as a flow holds it: whole where it is no longer than `WIDTH`,
    else its first `WIDTH - len(CUT)` characters, then `CUT`."""
    if len(line) <= WIDTH:
        return line
    return line[: WIDTH - len(CUT)] + CUT


def _passes(char):
    """Whether CHAR stands as itself in a label: a letter or a decimal
    digit, as Unicode classes it, or a space."""
    if char == " ":
        return True
    category = unicodedata.category(char)
    return category.startswith("L") or category == "Nd"


def escaped(text):
    """TEXT with each character that is no letter, digit or space written
    as `#<code point in base 10>;`."""
    return "".join(char if _passes(char) else f"#{ord(char)};" for char in text)


def label(line):
    """LINE as a Mermaid label holds it: `cut`, with the opening it keeps
    escaped and its `CUT` written as it stands."""
    held = cut(line)
    if held == line:
        return escaped(line)
    return escaped(held[: -len(CUT)]) + CUT
