"""`lib/stale_copies.py`, the look for the words an edit of a work item's
record replaced: `located`'s order of reads, and why `read_as` reads no record
in a path.

What the look finds and how it names the places is held through the hook's
command, by `tests/hooks/test_edit_leaves_copies.py`. The pair of
`Test_located` differ by whether the root is a link, and a stub of
`lib/optin.py` records each root `marked` is asked about.
"""

import types

from conftest import census_case, load_lib_module, mark_root, symlink_or_skip

TARGET = "lib/stale_copies.py"

look = load_lib_module("stale_copies.py", "agentic_stale_copies")

ITEM = "1780000000-a-work-item"


def design(where):
    """A marked `agentory/` root at WHERE whose `ITEM` holds
    `frame/design.md`. The item's directory."""
    mark_root(where / "agentory")
    directory = where / "agentory" / "threads" / ITEM
    (directory / "frame").mkdir(parents=True)
    (directory / "frame" / "design.md").write_text("# Design\n", encoding="utf-8")
    return directory


def stub(monkeypatch):
    """The roots `optin.marked` is asked about, the module's `optin` being a
    stub that answers yes to each."""
    asked = []
    monkeypatch.setattr(
        look,
        "optin",
        types.SimpleNamespace(
            WORK_ITEMS="threads", marked=lambda root: asked.append(root) or True
        ),
    )
    return asked


class Test_located:
    def test_accepts_a_root_that_is_no_link_once_it_reads_the_roots_marker(
        self, tmp_path, monkeypatch
    ):
        """A9's precondition. The root is a directory, so `#located` asks
        `optin.marked` about it, and returns the item's directory and the
        record's path under it."""
        real = design(tmp_path / "real")
        asked = stub(monkeypatch)
        path = real / "frame" / "design.md"
        assert look.located(str(path)) == (str(real), "frame/design.md")
        assert asked == [str(real.parent.parent)]

    def test_refuses_a_root_that_is_a_link_before_it_reads_the_roots_marker(
        self, tmp_path, monkeypatch
    ):
        """A10, round 3's finding 1. The root is a link, and `#located`
        returns None without asking `optin.marked` about it, which would
        open the root's `README.md` through the link. The stub records each
        root it is asked about, so the order shows with no FIFO."""
        real = design(tmp_path / "real")
        via_root = tmp_path / "via-root"
        via_root.mkdir()
        symlink_or_skip(
            str(real.parent.parent), str(via_root / "agentory"), directory=True
        )
        asked = stub(monkeypatch)
        path = via_root / "agentory" / "threads" / ITEM / "frame" / "design.md"
        assert look.located(str(path)) is None
        assert asked == []


class Test_read_as:
    def test_accepts_a_record_and_gives_no_reason(self, tmp_path):
        """#2119. A record the look reads comes with an empty reason."""
        real = design(tmp_path / "real")
        path = real / "frame" / "design.md"
        assert look.read_as(str(path)) == ((str(real), "frame/design.md"), "")

    def test_refuses_a_relative_path_and_says_it_is_not_absolute(self, tmp_path):
        """#2119, A7. The command names why a path is no record."""
        design(tmp_path)
        rel = "agentory/threads/" + ITEM + "/frame/design.md"
        assert look.read_as(rel) == (None, look.NOT_ABSOLUTE)

    def test_refuses_a_root_that_is_a_link_and_says_so(self, tmp_path):
        """#2119, A7."""
        real = design(tmp_path / "real")
        via_root = tmp_path / "via-root"
        via_root.mkdir()
        symlink_or_skip(
            str(real.parent.parent), str(via_root / "agentory"), directory=True
        )
        path = via_root / "agentory" / "threads" / ITEM / "frame" / "design.md"
        assert look.read_as(str(path)) == (None, look.ROOT_IS_LINK)


test_census = census_case(TARGET)
