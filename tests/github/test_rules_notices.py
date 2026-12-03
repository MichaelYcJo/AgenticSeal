"""`.github/scripts/rules_notices.py`, one class per function.

The hygiene step *the check lines rules.py did not read* prints each line of
a rule file that opens like a check line and is not one as a notice (#1167).
Its `sed` re-read the line `agentic rules --check` printed, a grammar that
cannot tell a path holding `:<digits>: ` from the fields after it, and that
ended a `file=` value at a comma (#1740). The module takes the fields from
`rules.py`'s readers and escapes them through `lib/console.py`.
"""

import os
import subprocess
import sys

import pytest
from conftest import ROOT, census_case
from conftest import load_module as load

TARGET = ".github/scripts/rules_notices.py"

SCRIPT = os.path.join(ROOT, ".github", "scripts", "rules_notices.py")

UNREAD = "# A\n\n## The heading\n\n**A rule.** Its why.\nCheck: tests/gone.py\n"


def notices_module():
    return load(SCRIPT, "agentic_rules_notices_for_tests")


def run(root):
    return subprocess.run(
        [sys.executable, SCRIPT, str(root)], capture_output=True, encoding="utf-8"
    )


def tree(tmp_path, *names, text=UNREAD):
    (tmp_path / "docs").mkdir()
    for name in names:
        (tmp_path / "docs" / name).write_text(text, encoding="utf-8")
    return tmp_path


MESSAGE = (
    "not read: The heading: `Check: tests/gone.py` opens like a check "
    "line and is not one, so it was not read: write `check: <targets>`"
)
# A name holding `:` is a file on POSIX and, on NTFS, a stream of the file
# before it, so the tree this case builds holds no such document there.
NO_COLON_IN_A_NAME = pytest.mark.skipif(
    os.name == "nt", reason="NTFS reads `c:d.md` as a stream of `c`, not a file"
)


class Test_notices:
    def test_accepts_a_path_holding_a_comma_by_its_escaped_value(self, tmp_path):
        """S5 of #1740, the `,` half, on every platform. The notice's `file=`
        value is the document's path escaped, and its message holds the heading's `%` as
        `%25`. Seen red against the step's `sed`, which named `docs/a,b.md`
        as `docs/a`."""
        text = UNREAD.replace("The heading", "The 100%0A heading")
        tree(tmp_path, "a,b.md", text=text)
        assert notices_module().notices(str(tmp_path)) == [
            "::notice file=docs/a%2Cb.md,line=6::"
            + MESSAGE.replace("The heading", "The 100%250A heading")
        ]

    @NO_COLON_IN_A_NAME
    def test_accepts_a_path_holding_a_colon_by_its_escaped_value(self, tmp_path):
        """S5 of #1740, the `:` half, where a file can hold one. Seen red
        against the step's `sed`, which printed nothing for `docs/c:d.md`."""
        tree(tmp_path, "c:d.md")
        assert notices_module().notices(str(tmp_path)) == [
            "::notice file=docs/c%3Ad.md,line=6::" + MESSAGE
        ]

    def test_refuses_to_name_a_line_where_no_line_is_unread(self, tmp_path):
        tree(tmp_path, "a.md", text="# A\n\n## H\n\nA rule.\ncheck: tests/gone.py\n")
        assert notices_module().notices(str(tmp_path)) == []


class Test_main:
    def test_accepts_a_tree_and_prints_its_notices_alone_at_exit_0(self, tmp_path):
        tree(tmp_path, "a,b.md", "c.md")
        done = run(tmp_path)
        assert done.returncode == 0, done.stderr
        lines = done.stdout.splitlines()
        assert len(lines) == 2, done.stdout
        assert all(line.startswith("::notice file=docs/") for line in lines), lines

    def test_queues_its_notices_where_the_wrapper_names_a_queue(self, tmp_path):
        """S7 of #1770. With `AGENTIC_WORKFLOW_COMMANDS` naming a file, each
        notice is appended there and stdout is empty. Seen red with the
        loop printing as before."""
        tree(tmp_path, "a.md", "c.md")
        queue = tmp_path / "queue"
        queue.write_text("", encoding="utf-8")
        done = subprocess.run(
            [sys.executable, SCRIPT, str(tmp_path)],
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, "AGENTIC_WORKFLOW_COMMANDS": str(queue)},
        )
        assert done.returncode == 0 and done.stdout == "", done
        lines = queue.read_text(encoding="utf-8").splitlines()
        assert [x[:23] for x in lines] == [
            "::notice file=docs/a.md",
            "::notice file=docs/c.md",
        ], lines

    def test_refuses_a_tree_rules_cannot_read_with_a_reason_and_no_notice(
        self, tmp_path
    ):
        """S6 of #1740. A policy root whose index `rules.py` cannot read as
        text is reported on stderr at exit 2, and no notice is printed, even
        beside a document that holds an unread line."""
        tree(tmp_path, "a.md")
        (tmp_path / "docs" / "README.md").write_bytes(b"\xff\xfe\x00")
        done = run(tmp_path)
        assert done.stdout == "", done
        assert done.returncode == 2, done
        assert "docs/README.md could not be read as text" in done.stderr, done


test_census = census_case(TARGET)
