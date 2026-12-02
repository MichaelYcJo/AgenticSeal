"""`.github/scripts/release_mark.py` spells the escape of a workflow
command's message inline, and `lib/console.py#workflow_command` is its owner
(#1740, S9).

The mark loads the tree's modules only when asked, so that an absent module
ends in its note and an exit of 0, and it escapes without loading
`lib/console.py`. Two spellings of one answer stay one answer by this case:
a change to the escape that leaves the copy turns it red.
"""

import os

import pytest
from conftest import ROOT, load_lib_module
from conftest import load_module as load

# No TARGET: its one case holds a property across two modules, `release_mark.py` and `lib/console.py`.

SCRIPT = os.path.join(ROOT, ".github", "scripts", "release_mark.py")

console = load_lib_module("console.py", "console_for_the_mark_escape")


@pytest.mark.parametrize(
    "message",
    [
        "plain",
        "100%0A::error::x",
        "a\r\nb\nc\rd",
        "path/a,b:c%d",
        "%%25%250A",
        "\u2028 unicode, é and 한글: 100%",
        "",
    ],
)
def test_the_inline_escape_returns_what_the_console_owner_returns(message):
    """The inline copy's `::warning::` line is the owner's for every message,
    each of `%`, carriage return, line feed, `:` and `,` among them. Seen red
    with the order of `%` in the inline copy moved after the line feed."""
    mark = load(SCRIPT, "agentic_release_mark_for_the_escape")
    assert mark.workflow_warning(message) == console.workflow_command(
        "warning", message
    )
