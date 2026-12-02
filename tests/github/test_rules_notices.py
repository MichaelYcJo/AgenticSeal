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

from conftest import ROOT, census_case

TARGET = ".github/scripts/rules_notices.py"

SCRIPT = os.path.join(ROOT, ".github", "scripts", "rules_notices.py")

UNREAD = "# A\n\n## The heading\n\n**A rule.** Its why.\nCheck: tests/gone.py\n"


def run(root):
    return subprocess.run(
        [sys.executable, SCRIPT, str(root)], capture_output=True, encoding="utf-8"
    )


def tree(tmp_path, *names, text=UNREAD):
    (tmp_path / "docs").mkdir()
    for name in names:
        (tmp_path / "docs" / name).write_text(text, encoding="utf-8")
    return tmp_path


class Test_notices:
    def test_names_a_path_holding_a_comma_or_a_colon_by_its_escaped_value(
        self, tmp_path
    ):
        """S5 of #1740. Each unread line is one notice whose `file=` value is
        the document's path escaped, and whose message holds `%` as `%25`.
        Seen red against the step's `sed`, which named `docs/a,b.md` as
        `docs/a` and printed nothing for `docs/c:d.md`."""
        text = UNREAD.replace("Its why.", "Its 100%0A why.")
        tree(tmp_path, "a,b.md", "c:d.md", text=text)
        done = run(tmp_path)
        assert done.returncode == 0, done.stderr
        message = (
            "not read: The heading: `Check: tests/gone.py` opens like a check "
            "line and is not one, so it was not read: write `check: <targets>`"
        )
        assert done.stdout.splitlines() == [
            f"::notice file=docs/a%2Cb.md,line=6::{message}",
            f"::notice file=docs/c%3Ad.md,line=6::{message}",
        ], done.stdout

    def test_prints_nothing_for_a_tree_with_no_unread_line(self, tmp_path):
        tree(tmp_path, "a.md", text="# A\n\n## H\n\nA rule.\ncheck: tests/gone.py\n")
        done = run(tmp_path)
        assert (done.returncode, done.stdout) == (0, ""), done


class Test_main:
    def test_prints_a_reason_and_no_notice_for_a_tree_rules_cannot_read(self, tmp_path):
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
