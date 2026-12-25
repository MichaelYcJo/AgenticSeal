"""`skills/settle/scripts/earlier_counts.py`, one class per function.

The counts by document of the judgments earlier settles removed (#2159,
`frame/design.md` H1 and H2). The printed section and the flags are
`tests/skills/test_settle.py`'s.
"""

import os

import pytest
from conftest import ROOT, census_case, load_module

TARGET = "skills/settle/scripts/earlier_counts.py"

counts = load_module(
    os.path.join(ROOT, "skills", "settle", "scripts", "earlier_counts.py"),
    "agentic_earlier_counts",
)


class Test_documents:
    @pytest.mark.parametrize(
        "cell, named",
        [
            pytest.param("`docs/a.md`", ["docs/a.md"], id="a-path"),
            pytest.param(
                "`docs/a.md`, a heading, and `lib/b.md#s`",
                ["docs/a.md", "lib/b.md"],
                id="two-and-a-fragment",
            ),
            pytest.param(
                "`docs/a.md::unit`, `docs/a.md:12` and `docs/a.md:12-20`",
                ["docs/a.md"],
                id="each-part-dropped-and-named-once",
            ),
        ],
    )
    def test_accepts_the_backticked_markdown_paths(self, cell, named):
        assert counts.documents(cell) == named

    @pytest.mark.parametrize(
        "cell",
        [
            pytest.param("contract rule 22", id="words"),
            pytest.param("`lib/x.py` and `agentic settle`", id="no-markdown"),
            pytest.param("`see docs/a.md`", id="white-space"),
            pytest.param("`a b`c.md`", id="between-two-spans"),
        ],
    )
    def test_refuses_a_cell_that_names_no_document(self, cell):
        assert counts.documents(cell) == []


class Test_count_lines:
    def test_accepts_releases_newest_first_by_number_and_no_release_tag_last(self):
        lines = counts.count_lines(
            [
                ("`a.md`", None, 1),
                ("`a.md`", "v0.9.0", 2),
                ("`a.md`", "v0.10.0", 3),
            ]
        )
        assert lines == ["a.md  6 rows: v0.10.0 3, v0.9.0 2, no release tag 1"]

    def test_accepts_documents_by_releases_then_total_then_path(self):
        """`no release tag` is no release, and the line of the rows naming no
        document is last whatever it holds."""
        lines = counts.count_lines(
            [
                ("none", "v0.1.0", 9),
                ("none", "v0.2.0", 9),
                ("none", "v0.3.0", 9),
                ("`c.md`", "v0.1.0", 5),
                ("`c.md`", None, 5),
                ("`b.md`", "v0.1.0", 2),
                ("`a.md`", "v0.1.0", 2),
                ("`d.md`", "v0.1.0", 1),
                ("`d.md`", "v0.2.0", 1),
            ]
        )
        assert [line.split("  ")[0] for line in lines] == [
            "d.md",
            "c.md",
            "a.md",
            "b.md",
            "no document named",
        ]

    def test_accepts_the_rows_of_two_cells_on_one_line(self):
        lines = counts.count_lines(
            [("`a.md`", "v0.1.0", 2), ("`a.md` *S*", "v0.1.0", 3)]
        )
        assert lines == ["a.md  5 rows: v0.1.0 5"]

    def test_refuses_to_count_a_row_twice_for_a_document_its_cell_names_twice(self):
        lines = counts.count_lines(
            [("`a.md` and `a.md#s` and `b.md`", "v0.1.0", 2), ("the same", None, 1)]
        )
        assert lines == [
            "a.md  2 rows: v0.1.0 2",
            "b.md  2 rows: v0.1.0 2",
            "no document named  1 row: no release tag 1",
        ]


class Test_named:
    GROUPS = (("`a.md`", 1), ("`a.md` `b.md`", 2), ("words", 3))

    @pytest.mark.parametrize(
        "wanted, kept",
        [
            pytest.param(["b.md"], [2], id="one"),
            pytest.param(["a.md", "b.md", "a.md"], [1, 2], id="a-row-once"),
            pytest.param([None], [1, 2, 3], id="no-value"),
        ],
    )
    def test_accepts_the_groups_whose_cell_names_a_value(self, wanted, kept):
        groups, missed = counts.named(self.GROUPS, wanted)
        assert [members for _cell, members in groups] == kept
        assert missed == []

    @pytest.mark.parametrize(
        "wanted, kept",
        [
            pytest.param([None, "z.md"], [1, 2, 3], id="beside-no-value"),
            pytest.param(["z.md", "z.md"], [], id="missed-once"),
        ],
    )
    def test_refuses_a_value_no_cell_names(self, wanted, kept):
        groups, missed = counts.named(self.GROUPS, wanted)
        assert [members for _cell, members in groups] == kept
        assert missed == ["z.md"]


test_census = census_case(TARGET)
