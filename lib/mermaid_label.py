"""The text of a Mermaid label made from text a record holds.

`agentic path` writes a question's `#` cell into its step's node and a
`regression:`, `reopens:` or `recurs:` line onto an edge back, and the pull
request body carries the same flowchart in a fenced `mermaid` block
(`skills/code-review/scripts/run_path.py`). Copied text can hold any
character, and one character can end a label, the fence or the block, or
read to GitHub as a tag or a reference to an issue.

`escaped` writes each character that is no letter or digit, as Unicode
classes them, and no space, as `#`, its code point in base 10 and `;`, the
entity code Mermaid's flowchart syntax reads inside a quoted label. A set of
characters that pass is closed, where a list of characters that break would
be a sample of the ones seen.

Standard library only, and Python 3.9 syntax: `pr_body.py` reaches it on
whatever `python3` starts it.
"""

import unicodedata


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
