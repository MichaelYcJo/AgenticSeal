"""`lib/finding_chain.py`, the chain of findings a work item's round records
join by `reopens:` and `recurs:` lines, one class per function (#1829).

The cases hand `chains` and `notices` rounds shaped as `chain_check.py` reads
them: a number, a path and findings, each finding with its number, its
heading's line and its `reopens:` and `recurs:` references as `(round,
finding)`. `tests/skills/test_chain_check.py` runs the same reading through
the check's entry point.
"""

import collections

from conftest import census_case, load_lib_module

TARGET = "lib/finding_chain.py"

chain = load_lib_module("finding_chain.py", "finding_chain_under_test")

Round = collections.namedtuple("Round", "path number findings")
Found = collections.namedtuple(
    "Found", "number heading_line reopens recurs regression", defaults=(None,) * 3
)


def found(n, reopens=None, recurs=None, regression=None, line=None):
    """A finding numbered N, its heading at LINE, 10 + N where it is None."""
    return Found(n, line or 10 + n, reopens, recurs, regression)


def rounds(*each):
    """The rounds whose findings are EACH, numbered from 1."""
    return [
        Round(f"round-{n}.md", n, list(findings)) for n, findings in enumerate(each, 1)
    ]


def named(read):
    """The chains of `read` as `{finding: [findings]}` in the reference's
    spelling, `(round, finding)`."""
    return chain.chains(read)


class Test_chains:
    def test_a_finding_joined_to_none_ends_a_chain_of_one(self):
        read = rounds([found(1)], [found(1)])
        assert named(read)[(2, 1)] == [(2, 1)]

    def test_a_reopens_line_joins_a_finding_to_the_one_it_names(self):
        read = rounds([found(1)], [found(1, reopens=(1, 1))])
        assert named(read)[(2, 1)] == [(1, 1), (2, 1)]

    def test_a_recurs_line_joins_a_finding_to_the_one_it_names(self):
        read = rounds([found(1)], [found(2, recurs=(1, 1))])
        assert named(read)[(2, 2)] == [(1, 1), (2, 2)]

    def test_a_chain_runs_through_reopens_and_recurs_lines_in_turn(self):
        read = rounds(
            [found(1)],
            [found(1, reopens=(1, 1))],
            [found(3, recurs=(2, 1))],
            [found(1, reopens=(3, 3))],
        )
        assert named(read)[(4, 1)] == [(1, 1), (2, 1), (3, 3), (4, 1)]

    def test_two_lines_naming_one_finding_join_once(self):
        read = rounds([found(1)], [found(1, reopens=(1, 1), recurs=(1, 1))])
        assert named(read)[(2, 1)] == [(1, 1), (2, 1)]

    def test_two_lines_naming_two_findings_take_the_longer_chain(self):
        read = rounds(
            [found(1), found(2)],
            [found(1, reopens=(1, 1))],
            [found(1, reopens=(1, 2), recurs=(2, 1))],
        )
        assert named(read)[(3, 1)] == [(1, 1), (2, 1), (3, 1)]

    def test_the_other_line_is_the_longer_where_it_names_the_longer_chain(self):
        read = rounds(
            [found(1), found(2)],
            [found(1, reopens=(1, 1))],
            [found(1, reopens=(1, 2), recurs=(2, 1))],
        )
        swapped = rounds(
            [found(1), found(2)],
            [found(1, reopens=(1, 1))],
            [found(1, reopens=(2, 1), recurs=(1, 2))],
        )
        assert named(read)[(3, 1)] == named(swapped)[(3, 1)]

    def test_a_tie_takes_the_reopens_line_first(self):
        read = rounds([found(1), found(2)], [found(1, reopens=(1, 1), recurs=(1, 2))])
        assert named(read)[(2, 1)] == [(1, 1), (2, 1)]

    def test_a_regression_line_joins_nothing(self):
        read = rounds([found(1)], [found(1, regression=(1, 1))])
        assert named(read)[(2, 1)] == [(2, 1)]

    def test_a_reference_to_a_finding_no_record_holds_joins_nothing(self):
        read = rounds([found(1)], [found(1, reopens=(1, 9), recurs=(7, 1))])
        assert named(read)[(2, 1)] == [(2, 1)]

    def test_a_reference_without_a_finding_number_joins_nothing(self):
        read = rounds([found(1)], [found(1, reopens=(1, None))])
        assert named(read)[(2, 1)] == [(2, 1)]

    def test_a_reference_to_the_same_or_a_later_round_joins_nothing(self):
        read = rounds([found(1, recurs=(2, 1))], [found(1, reopens=(2, 1))])
        assert named(read)[(1, 1)] == [(1, 1)]
        assert named(read)[(2, 1)] == [(2, 1)]

    def test_a_reference_to_the_same_round_joins_nothing(self):
        read = rounds([found(1), found(2, recurs=(1, 1))])
        assert named(read)[(1, 2)] == [(1, 2)]

    def test_records_written_before_recurs_join_by_reopens_alone(self):
        read = rounds(
            [found(1)], [found(1, reopens=(1, 1))], [found(1, reopens=(2, 1))]
        )
        assert named(read)[(3, 1)] == [(1, 1), (2, 1), (3, 1)]


class Test_notices:
    def test_a_chain_of_three_findings_is_named_at_its_third(self):
        read = rounds(
            [found(1)], [found(1, reopens=(1, 1))], [found(1, reopens=(2, 1))]
        )
        assert chain.notices(read) == [
            (
                "round-3.md",
                11,
                "`round-3#1` a chain of findings joined by reopens: or recurs: "
                "lines has reached its third finding: "
                "`round-1#1`, `round-2#1`, `round-3#1`",
            )
        ]

    def test_a_chain_of_two_findings_is_named_nowhere(self):
        read = rounds([found(1)], [found(1, reopens=(1, 1))], [found(2)])
        assert chain.notices(read) == []

    def test_a_chain_of_recurs_lines_alone_is_named(self):
        read = rounds([found(1)], [found(2, recurs=(1, 1))], [found(3, recurs=(2, 2))])
        assert [n[2][:11] for n in chain.notices(read)] == ["`round-3#3`"]

    def test_a_chain_of_four_names_its_third_and_its_fourth(self):
        read = rounds(
            [found(1)],
            [found(1, reopens=(1, 1))],
            [found(1, reopens=(2, 1))],
            [found(1, reopens=(3, 1))],
        )
        said = chain.notices(read)
        assert [(path, line) for path, line, _ in said] == [
            ("round-3.md", 11),
            ("round-4.md", 11),
        ]
        assert said[1][2].endswith("`round-1#1`, `round-2#1`, `round-3#1`, `round-4#1`")

    def test_each_notice_stands_at_its_findings_heading(self):
        read = rounds(
            [found(1)],
            [found(1, reopens=(1, 1))],
            [found(2, recurs=(2, 1), line=42)],
        )
        assert [(path, line) for path, line, _ in chain.notices(read)] == [
            ("round-3.md", 42)
        ]

    def test_a_regression_that_joins_nothing_names_no_chain(self):
        read = rounds(
            [found(1)],
            [found(1, reopens=(1, 1))],
            [found(1, regression=(2, 1))],
        )
        assert chain.notices(read) == []

    def test_no_rounds_name_nothing(self):
        assert chain.notices([]) == []


test_census = census_case(TARGET)
