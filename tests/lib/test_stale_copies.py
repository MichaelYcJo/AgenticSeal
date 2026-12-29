"""`lib/stale_copies.py`, the look for the words an edit of a work item's
record replaced: why `read_as` reads no record in a path, which records
`records` lists, where `places` finds the replaced words and how `context`
names them.

`skills/implement/scripts/record_replace.py`, `agentic replace`, is the
look's caller, and `tests/skills/test_record_replace.py` holds what the
command does with it. The look's constants are read where they stand.
"""

import types

import pytest
from conftest import census_case, load_lib_module, mark_root, symlink_or_skip

TARGET = "lib/stale_copies.py"

look = load_lib_module("stale_copies.py", "agentic_stale_copies")

ITEM = "1780000000-a-work-item"

# A sentence a work item's design states, and the same sentence after an
# edit replaced two of its words. The span the edit replaced, with three
# words on each side, is `SPAN`.
BEFORE = (
    "The quote check refuses a line of pr.md whose words no longer stand "
    "in the file it names."
)
AFTER = BEFORE.replace("no longer stand", "do not stand")
SPAN = "pr.md whose words no longer stand in the"


def item(where, files, marked=True):
    """A repository at WHERE whose `agentory/` root holds `ITEM`, its records
    FILES, a mapping of `/`-joined paths under the item's directory to their
    text, or to bytes written as they are. The root's `README.md` opens with
    the marker where MARKED, and holds another first line otherwise. The
    item's directory."""
    home = where / "agentory"
    if marked:
        mark_root(home)
    else:
        home.mkdir(parents=True)
        (home / "README.md").write_text(
            "# Our own agentory package\n", encoding="utf-8"
        )
    directory = home / "threads" / ITEM
    directory.mkdir(parents=True, exist_ok=True)
    for rel, text in files.items():
        path = directory.joinpath(*rel.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            path.write_bytes(text)
        else:
            path.write_text(text, encoding="utf-8")
    return directory


def quoted(sentence):
    """A `pr.md` whose third line quotes SENTENCE from `frame/design.md`."""
    return f'# Body\n\n- "{sentence}" (`frame/design.md` *Scope*)\n'


def design(sentence):
    """A `frame/design.md` whose fifth line is SENTENCE."""
    return f"# Design\n\n## Scope\n\n{sentence}\n"


def found(directory, rel, old, new):
    """`places` of the edit of REL, which stands edited under DIRECTORY."""
    return look.places(str(directory), rel, old, new)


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


class Test_read_as:
    """The pairs differ by the root, the links and the files the fixture
    writes, and by the path it reads."""

    def test_accepts_a_record_and_gives_no_reason(self, tmp_path):
        """#2119. A record the look reads comes with an empty reason."""
        real = item(tmp_path / "real", {"frame/design.md": design(AFTER)})
        path = real / "frame" / "design.md"
        assert look.read_as(str(path)) == ((str(real), "frame/design.md"), "")

    def test_accepts_a_root_that_is_no_link_once_it_reads_the_roots_marker(
        self, tmp_path, monkeypatch
    ):
        """A9's precondition. The root is a directory, so `#read_as` asks
        `optin.marked` about it, and answers the item's directory and the
        record's path under it."""
        real = item(tmp_path / "real", {"frame/design.md": design(AFTER)})
        asked = stub(monkeypatch)
        path = real / "frame" / "design.md"
        assert look.read_as(str(path)) == ((str(real), "frame/design.md"), "")
        assert asked == [str(real.parent.parent)]

    def test_refuses_a_root_that_is_a_link_before_it_reads_the_roots_marker(
        self, tmp_path, monkeypatch
    ):
        """A10, round 3's finding 1. The root is a link, and `#read_as`
        answers that without asking `optin.marked` about it, which would
        open the root's `README.md` through the link. The stub records each
        root it is asked about, so the order shows with no FIFO."""
        real = item(tmp_path / "real", {"frame/design.md": design(AFTER)})
        via_root = tmp_path / "via-root"
        via_root.mkdir()
        symlink_or_skip(
            str(real.parent.parent), str(via_root / "agentory"), directory=True
        )
        asked = stub(monkeypatch)
        path = via_root / "agentory" / "threads" / ITEM / "frame" / "design.md"
        assert look.read_as(str(path)) == (None, look.ROOT_IS_LINK)
        assert asked == []

    def test_refuses_a_relative_path_and_says_it_is_not_absolute(self, tmp_path):
        """#2119, A7. The command names why a path is no record."""
        item(tmp_path, {"frame/design.md": design(AFTER)})
        rel = "agentory/threads/" + ITEM + "/frame/design.md"
        assert look.read_as(rel) == (None, look.NOT_ABSOLUTE)

    def test_refuses_a_file_that_is_a_link(self, tmp_path):
        """A10, round 2's Probe D1. `frame/design.md` is a link to a file
        outside the repository, whose words would widen an old text into a
        span a record holds. The path names no record."""
        outside = tmp_path / "outside.md"
        outside.write_text(design(AFTER), encoding="utf-8")
        directory = item(tmp_path / "repo", {})
        (directory / "frame").mkdir()
        symlink_or_skip(str(outside), str(directory / "frame" / "design.md"))
        path = directory / "frame" / "design.md"
        assert look.read_as(str(path)) == (None, look.LINKED)

    def test_refuses_a_work_items_directory_that_is_a_link(self, tmp_path):
        """A10, round 2's Probe D2. The item's directory under `threads/`
        is a link to a directory outside the repository. Its records are
        neither opened nor walked."""
        outside = tmp_path / "outside"
        (outside / "frame").mkdir(parents=True)
        (outside / "frame" / "design.md").write_text(design(AFTER), encoding="utf-8")
        home = tmp_path / "repo" / "agentory"
        mark_root(home)
        (home / "threads").mkdir()
        symlink_or_skip(str(outside), str(home / "threads" / ITEM), directory=True)
        path = home / "threads" / ITEM / "frame" / "design.md"
        assert look.read_as(str(path)) == (None, look.LINKED)

    def test_refuses_a_link_at_the_threads_or_at_a_directory_in_the_item(
        self, tmp_path
    ):
        """A10. A link at the `threads/` over the item, or at a directory
        inside it, on the way down to the file."""
        real = item(tmp_path / "real", {"frame/design.md": design(AFTER)})
        via_threads = tmp_path / "via-threads" / "agentory"
        mark_root(via_threads)
        symlink_or_skip(str(real.parent), str(via_threads / "threads"), directory=True)
        via_frame = item(tmp_path / "via-frame", {})
        symlink_or_skip(str(real / "frame"), str(via_frame / "frame"), directory=True)
        for path in (
            via_threads / "threads" / ITEM / "frame" / "design.md",
            via_frame / "frame" / "design.md",
        ):
            assert look.read_as(str(path)) == (None, look.LINKED), path

    @pytest.mark.parametrize(
        ("rel", "why"),
        [
            ("trail/phases/phase-1.md", "IN_TRAIL"),
            ("inspection.md", "IS_INSPECTION"),
            ("frame/design.txt", "NOT_MARKDOWN"),
        ],
    )
    def test_refuses_a_file_of_the_item_it_does_not_read(self, tmp_path, rel, why):
        """A10. A file under `trail/`, `inspection.md` and a file that is
        no `.md` are no record."""
        directory = item(tmp_path, {rel: design(AFTER)})
        path = directory.joinpath(*rel.split("/"))
        assert look.read_as(str(path)) == (None, getattr(look, why))

    def test_refuses_a_path_outside_a_marked_roots_work_item(self, tmp_path):
        """A10. The root's `README.md` does not open with the marker, the
        file stands directly under `threads/` or beside it, or the item's
        directory stands under the root outside `threads/`."""
        unmarked = item(
            tmp_path / "unmarked", {"frame/design.md": design(AFTER)}, marked=False
        )
        directory = item(tmp_path / "marked", {})
        aside = directory.parent.parent / "archive" / ITEM
        for path in (
            unmarked / "frame" / "design.md",
            directory.parent / "notes.md",
            directory.parent.parent / "x.md",
            aside / "frame" / "design.md",
        ):
            assert look.read_as(str(path)) == (None, look.NO_WORK_ITEM), path


class Test_records:
    def test_accepts_every_record_of_the_item_at_each_depth(self, tmp_path):
        """A9. Every `.md` file of the item is searched, the ones in a
        directory among them, by its `/`-joined path."""
        directory = item(
            tmp_path,
            {"gaps.md": "a\n", "frame/design.md": "a\n", "frame/deep/x.md": "a\n"},
        )
        assert sorted(look.records(str(directory))) == [
            "frame/deep/x.md",
            "frame/design.md",
            "gaps.md",
        ]

    def test_refuses_the_trail_the_inspection_another_file_and_a_link(self, tmp_path):
        """A10. A round record under `trail/` and `inspection.md` quote what
        their party read, a file that is no `.md` is no record, and a `.md`
        name that is a link to a file outside the repository is none."""
        outside = tmp_path / "outside.txt"
        outside.write_text(BEFORE + "\n", encoding="utf-8")
        directory = item(
            tmp_path / "repo",
            {
                "gaps.md": "a\n",
                "trail/rounds/round-1.md": "a\n",
                "inspection.md": "a\n",
                "notes.txt": "a\n",
            },
        )
        symlink_or_skip(str(outside), str(directory / "leak.md"))
        assert look.records(str(directory)) == ["gaps.md"]


class Test_places:
    """The pairs differ by the records the fixture writes or the words the
    edit replaced."""

    def test_accepts_a_quote_that_still_holds_the_replaced_words(self, tmp_path):
        """A9. `frame/design.md` no longer holds the sentence its `pr.md`
        quotes on line 3."""
        directory = item(
            tmp_path, {"frame/design.md": design(AFTER), "pr.md": quoted(BEFORE)}
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == [
            ("pr.md", 3, SPAN)
        ]

    def test_accepts_each_place_in_every_record_it_reads_with_its_line(self, tmp_path):
        """A9. A copy in `gaps.md`, one in `frame/questions.md`, one in a
        `pr.<lang>.md` and one left in the edited file itself are each
        named, by the path under the item's directory and the line, in
        path order."""
        text = design(AFTER) + "\nAgain: " + BEFORE + "\n"
        directory = item(
            tmp_path,
            {
                "frame/design.md": text,
                "gaps.md": "# Gaps\n\n" + BEFORE + "\n",
                "frame/questions.md": "# Q\n\n| Q1 | " + BEFORE + " |\n",
                "pr.ko.md": "# 본문\n\n- " + BEFORE + "\n",
            },
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == [
            ("frame/design.md", 7, SPAN),
            ("frame/questions.md", 3, SPAN),
            ("gaps.md", 3, SPAN),
            ("pr.ko.md", 3, SPAN),
        ]

    def test_accepts_every_place_in_one_record(self, tmp_path):
        """A9. A record that holds the words on two lines is named at each
        of them."""
        directory = item(
            tmp_path,
            {
                "frame/design.md": design(AFTER),
                "gaps.md": BEFORE + "\n" + BEFORE + "\n",
            },
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == [
            ("gaps.md", 1, SPAN),
            ("gaps.md", 2, SPAN),
        ]

    def test_accepts_a_quote_whose_words_cross_a_line_break(self, tmp_path):
        """A9. The record holds the words with a line break where the edit
        held a space, and a run of spaces where it held one: whitespace is
        collapsed on both sides, and the line is where the words open."""
        wrapped = BEFORE.replace("words no", "words\nno").replace(" in ", "   in ")
        directory = item(
            tmp_path,
            {"frame/design.md": design(AFTER), "gaps.md": "# Gaps\n\n" + wrapped},
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == [
            ("gaps.md", 3, SPAN)
        ]

    def test_accepts_the_words_around_an_insertion(self, tmp_path):
        """A9. An edit that only inserts words replaces the run they split:
        the three words on each side of the point."""
        old = "alpha bravo charlie delta echo foxtrot golf hotel india"
        new = old.replace("delta echo", "delta and then echo")
        directory = item(
            tmp_path,
            {
                "frame/plan.md": "# Plan\n\n" + new + "\n",
                "gaps.md": "# Gaps\n\n" + old + "\n",
            },
        )
        around = "bravo charlie delta echo foxtrot golf"
        assert found(directory, "frame/plan.md", old, new) == [("gaps.md", 3, around)]

    def test_accepts_a_copy_where_the_old_text_ends_at_the_change(self, tmp_path):
        """A13. The old text holds one word before the change and none
        after it, too few to make a span alone. The words beside it come
        from the edited file after the edit, around the place the new text
        stands, so the copy in `gaps.md` is named."""
        sentence = (
            "The settle reads each record and the next round finds {} copy it left."
        )
        directory = item(
            tmp_path,
            {
                "frame/design.md": design(sentence.format("each")),
                "gaps.md": "# Gaps\n\n" + sentence.format("every") + "\n",
            },
        )
        around = "next round finds every copy it left."
        assert found(directory, "frame/design.md", "finds every", "finds each") == [
            ("gaps.md", 3, around)
        ]

    def test_accepts_a_copy_where_a_word_is_cut_at_an_edge(self, tmp_path):
        """A13. The old text opens inside a word, or ends inside one, beside
        the change: the part of the word the file holds past the edge is
        joined to the string it touches, so the word is compared whole."""
        sentence = "The settle reads each record {} time and the next round finds it."
        for old, new, around in (
            ("cord every", "cord each", "reads each record every time and the"),
            ("every ti", "each ti", "reads each record every time and the"),
        ):
            directory = item(
                tmp_path / old.replace(" ", "-"),
                {
                    "frame/design.md": design(sentence.format("each")),
                    "gaps.md": "# Gaps\n\n" + sentence.format("every") + "\n",
                },
            )
            assert found(directory, "frame/design.md", old, new) == [
                ("gaps.md", 3, around)
            ], old

    def test_accepts_a_deletion_by_the_words_of_the_old_text(self, tmp_path):
        """A13's fallback. An edit whose new text is empty leaves no place
        in the file to read the words beside it from, so the span is the
        words of the old text alone, and the copy in `gaps.md` that holds
        them is named."""
        old = "alpha bravo charlie delta echo foxtrot"
        directory = item(
            tmp_path,
            {
                "frame/plan.md": "# Plan\n\nkept words here\n",
                "gaps.md": "# Gaps\n\n" + old + "\n",
            },
        )
        assert found(directory, "frame/plan.md", old, "") == [("gaps.md", 3, old)]

    def test_accepts_a_span_of_six_words_and_thirty_characters(self, tmp_path):
        """A9, the floor. A span of `MIN_WORDS` words and `MIN_CHARS`
        characters is kept, so a copy of it is named."""
        old = "alpha beta gamma CHANGED ep zz"
        assert len(old.split()) == look.MIN_WORDS, old
        assert len(old) == look.MIN_CHARS, old
        new = old.replace("CHANGED", "delta")
        directory = item(
            tmp_path,
            {"frame/plan.md": new + "\n", "gaps.md": old + "\n"},
        )
        assert found(directory, "frame/plan.md", old, new) == [("gaps.md", 1, old)]

    def test_refuses_a_span_under_six_words_or_thirty_characters(self, tmp_path):
        """A10. A span of five words, and one of six words under thirty
        characters, are not kept, though a copy of each stands in
        `gaps.md`."""
        short = "alpha beta CHANGED gamma epsilon"
        narrow = "a bb cc CHANGED dd ee"
        assert len(narrow.split()) == look.MIN_WORDS, narrow
        assert len(narrow) < look.MIN_CHARS, narrow
        for old in (short, narrow):
            new = old.replace("CHANGED", "delta")
            directory = item(
                tmp_path / str(len(old)),
                {"frame/plan.md": new + "\n", "gaps.md": old + "\n"},
            )
            assert found(directory, "frame/plan.md", old, new) == [], old

    def test_refuses_words_that_stand_nowhere_else(self, tmp_path):
        """A10. The replaced words stand in no record of the item."""
        directory = item(
            tmp_path, {"frame/design.md": design(AFTER), "pr.md": "# Body\n"}
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == []

    def test_refuses_an_edit_that_changes_only_whitespace(self, tmp_path):
        """A10. An edit that rewraps the sentence replaces no words, though
        the sentence stands in `pr.md` and in the edited file."""
        wrapped = BEFORE.replace("words no", "words\nno")
        directory = item(
            tmp_path, {"frame/design.md": design(wrapped), "pr.md": quoted(BEFORE)}
        )
        assert found(directory, "frame/design.md", BEFORE, wrapped) == []

    def test_refuses_words_that_stand_only_in_trail_or_inspection(self, tmp_path):
        """A10. The words stand only in a round record, in `inspection.md`
        and in a file that is no `.md` record."""
        directory = item(
            tmp_path,
            {
                "frame/design.md": design(AFTER),
                "trail/rounds/round-1.md": "# Round 1\n\n" + BEFORE + "\n",
                "inspection.md": "# Inspection\n\n" + BEFORE + "\n",
                "notes.txt": BEFORE + "\n",
            },
        )
        assert found(directory, "frame/design.md", BEFORE, AFTER) == []

    def test_refuses_a_record_that_is_not_utf8_or_not_there(self, tmp_path):
        """A10. `gaps.md` holds a byte that is not UTF-8, or the edited
        record is gone: the look raises, and reads neither as no place."""
        directory = item(
            tmp_path,
            {
                "frame/design.md": design(AFTER),
                "pr.md": quoted(BEFORE),
                "gaps.md": b"# Gaps\n\n\xff\n",
            },
        )
        with pytest.raises(UnicodeDecodeError):
            found(directory, "frame/design.md", BEFORE, AFTER)
        with pytest.raises(FileNotFoundError):
            found(directory, "frame/gone.md", BEFORE, AFTER)


class Test_context:
    """The pair of long texts differ by the places handed to it."""

    def test_accepts_places_and_says_what_the_writer_does_with_each(self):
        """A9. The text opens with the head it is handed, names each place by
        path, line and words, cites the rule, and says a place stating
        another fact stays."""
        said = look.context("the head line:", [("pr.md", 3, SPAN)])
        assert said.startswith("the head line:\n\n"), said
        assert f'- `pr.md` line 3: "{SPAN}"' in said, said
        assert "skills/agent-contract/SKILL.md` rule 19" in said, said
        assert "A place that states another fact" in said, said

    def test_accepts_a_long_span_and_cuts_it_where_it_names_the_place(self):
        """A9. A span longer than `SHOWN` characters is shown to its first
        `SHOWN` characters and ` ...`, and its place is still named."""
        old = " ".join(f"word{n}" for n in range(80))
        assert len(old) > look.SHOWN, len(old)
        said = look.context("head", [("gaps.md", 1, old)])
        assert f'- `gaps.md` line 1: "{old[: look.SHOWN]} ..."' in said, said
        assert old not in said, said

    def test_refuses_to_run_past_the_limit_and_says_what_it_left(self):
        """A9, G15's limit. Where the places would run past `LIMIT`
        characters, the text names as many as fit, says how many it left,
        and still ends with what the writer does with each place."""
        places = [("gaps.md", n, BEFORE) for n in range(1, 1001)]
        said = look.context("head", places)
        assert len(said) < look.LIMIT, len(said)
        assert "- `gaps.md` line 1:" in said, said
        assert "- `gaps.md` line 1000:" not in said, said
        named = said.count("- `gaps.md` line ")
        assert f"and {1000 - named} more places, not listed" in said, said
        assert said.rstrip().endswith("stays as it is."), said[-200:]


test_census = census_case(TARGET)
