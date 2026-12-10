"""`skills/settle/scripts/rule_changes.py`, one class per function.

The grammar of a spec's `## Rule changes` is `skills/settle/rule-changes.md` *Rule
changes*, and this module is its one reader (#953). `Test_parse` asks the
reader directly; `Test_pattern`, `Test_section_lines` and `Test_group` read
the texts and places a settle shows over one document in memory (#1033).
Merge order and the ancestry `unordered` reads are facts only git holds, so
the cases that read them run `settle` over a repository and are in
`tests/skills/test_settle.py`.

#942's phase 6 placed these cases from
`tests/behaviour/test_settle_applies_rule_changes_in_place.py`, which keeps the case
that reads the skill's example.
"""

import os

import pytest
from conftest import DOC, ROOT, census_case, line_of, load_module, op, spec

TARGET = "skills/settle/scripts/rule_changes.py"

rules = load_module(
    os.path.join(ROOT, "skills", "settle", "scripts", "rule_changes.py"),
    "agentic_rule_changes",
)


def parse(text):
    """The section of TEXT, read against a policy root of `docs/`."""
    return rules.parse(text, "docs")


ALL_SHAPES = """\
- change
  file: docs/a.md
  section: S
  from: old sentence.
  to: New rule.
- add
  file: docs/a.md
  section: S
  to: **Rule.** Its grounds
    run on.
    check: tests/test_x.py
- remove
  file: docs/a.md
  section: T
- remove
  file: docs/a.md
  section: S
  from: x.
- add
  file: docs/new.md
  to: # New"""


class Test_parse:
    def test_accepts_each_shape_as_one_operation_with_its_line(self):
        text = spec(ALL_SHAPES)
        parsed = parse(text)
        assert parsed.errors == [] and parsed.unread == [], parsed
        got = [(o.kind, o.file, o.section, o.old, o.new) for o in parsed.ops]
        assert got == [
            ("change", "docs/a.md", "S", "old sentence.", "New rule."),
            (
                "add",
                "docs/a.md",
                "S",
                None,
                "**Rule.** Its grounds\nrun on.\ncheck: tests/test_x.py",
            ),
            ("remove", "docs/a.md", "T", None, None),
            ("remove", "docs/a.md", "S", "x.", None),
            ("add", "docs/new.md", None, None, "# New"),
        ]
        assert [o.line for o in parsed.ops] == [
            i + 1 for i, line in enumerate(text.split("\n")) if line.startswith("- ")
        ]

    def test_reads_a_file_in_one_group_directory_of_the_root(self):
        """#1312 S5: a `file` names a document of the policy root or of one
        group directory directly in it, so a grouped root parses; a deeper
        path, `.` or `..` as the group, is refused with the others below."""
        text = spec("- add\n  file: docs/forms/a.md\n  section: S\n  to: x")
        parsed = parse(text)
        assert parsed.errors == [], parsed
        assert [o.file for o in parsed.ops] == ["docs/forms/a.md"], parsed

    @pytest.mark.parametrize(
        "to, lines",
        [
            (
                "  to: **Rule.** Its grounds.\n    check: tests/test_x.py",
                [(0, "**Rule.** Its grounds."), (1, "check: tests/test_x.py")],
            ),
            (
                "  to:\n    **Rule.** Its grounds.\n    check: tests/test_x.py",
                [(1, "**Rule.** Its grounds."), (2, "check: tests/test_x.py")],
            ),
            (
                "  to: **Rule.**\n\n    check: tests/test_x.py\n",
                [(0, "**Rule.**"), (1, ""), (2, "check: tests/test_x.py")],
            ),
            (
                "  to: **Rule.**  \n    check: tests/test_x.py  ",
                [(0, "**Rule.**  "), (1, "check: tests/test_x.py")],
            ),
        ],
        ids=[
            "on-the-field-line",
            "on-the-line-below",
            "holding-a-blank-line",
            "trailing-spaces",
        ],
    )
    def test_each_value_line_carries_its_line_in_the_design(self, to, lines):
        """#1215, *Scope* item 1: `Op.lines` maps each field to its value's
        lines, each with its line in the design, the leading and trailing
        empty lines dropped as `field_values` drops them, so the texts joined
        are the field's value. A `to:` with its value on the line below starts
        one line down, which an offset from `Op.line` would miss; the blank
        line before the next item is the value's trailing one, and the last
        line's trailing spaces leave as the value's do."""
        text = spec(
            f"- add\n  file: docs/a.md\n{to}\n- add\n  file: docs/b.md\n  to: B."
        )
        parsed = parse(text)
        assert parsed.errors == [], parsed
        first, second = parsed.ops
        at = line_of(text, to.split("\n")[0])
        assert first.lines["to"] == [(at + k, said) for k, said in lines]
        assert "\n".join(said for _, said in first.lines["to"]) == first.new
        assert first.lines["file"] == [(at - 1, "docs/a.md")]
        assert second.lines == {
            "file": [(line_of(text, "  file: docs/b.md"), "docs/b.md")],
            "to": [(line_of(text, "  to: B."), "B.")],
        }

    @pytest.mark.parametrize(
        "body",
        [
            "- nothing\n  why: this item changes no rule.",
            "- nothing\n  why: this item changes\n    no rule.",
            "- nothing",
        ],
        ids=["one line", "continued", "no why"],
    )
    def test_the_no_change_block_is_a_section_with_no_operation(self, body):
        """S10. `- nothing` is a section that changes no rule: no operation
        and no error. Its field `why` is optional and its reason is returned
        to no caller, since the settle and the check use only the absence of
        operations, and the proofer reads the reason (#1319)."""
        parsed = parse(spec(body))
        assert parsed == rules.Parsed([], [], []), parsed

    def test_a_spec_with_no_section_is_told_apart_from_an_empty_one(self):
        """A spec written before the section existed joins no group and is
        read whole; an empty section is a frame nobody filled in, and it is
        refused."""
        assert parse("# old\n\n## Scope\n\nIn.\n").ops is None
        assert parse(spec("")).errors

    @pytest.mark.parametrize(
        "heading",
        [
            "## Rule Changes",
            "### Rule changes",
            "# Rule changes",
            "## Rule changes:",
            "## Rule-changes",
            "## RULE CHANGES.",
        ],
    )
    @pytest.mark.parametrize(
        "beside", [False, True], ids=["alone", "beside-the-heading"]
    )
    def test_a_near_miss_of_the_heading_is_another_section_named_at_its_line(
        self, heading, beside
    ):
        """#1167, *Scope* item 7: a heading at any level whose letters, case
        folded, are those of `Rule changes` and that is not `## Rule changes`
        is another section. Nothing of it is read and nothing is refused for
        it: it is named in `unread` at its line, naming the one heading read.
        Alone, the design has no section; above the heading, it stands
        outside the section at every level, and the section under the
        heading is read. A level-3 one inside the section is the next case.
        Seen red against the refusal at its line."""
        body = "- nothing\n  why: a reason.\n\n"
        text = (
            f"# a work item\n\n{heading}\n\n{body}"
            + (f"## Rule changes\n\n{body}" if beside else "")
            + "## Open questions\n\nNone.\n"
        )
        parsed = parse(text)
        ((line, why),) = parsed.unread
        assert line == line_of(text, heading), (line, why)
        assert f"`{heading}`" in why and "`## Rule changes`" in why, why
        if beside:
            assert parsed.ops is not None, parsed
        else:
            assert parsed == rules.Parsed(None, [], [(line, why)]), parsed

    @pytest.mark.parametrize("heading", ["### rule changes", "#### Rule Changes"])
    def test_a_near_heading_inside_the_section_is_a_line_of_it_and_not_named(
        self, heading
    ):
        """Round 6 of #1167, finding 2: the section runs to the next heading
        of level 2 or higher, so a heading below level 2 inside it is a line
        of the section, read and refused as the items refuse a line outside
        them, and not named as another section. One above the section, or
        one that ends it, is another section and is named (the case above).
        Seen red against the naming of every near heading."""
        text = spec(f"{heading}\n- remove\n  file: docs/a.md\n  section: S")
        parsed = parse(text)
        assert parsed.unread == [], parsed
        assert parsed.errors == [(line_of(text, heading), "a line outside an item")]
        # The same heading under `## Scope`, above the section, or under
        # `## Open questions`, below the heading that ends it, is named.
        block = spec("- nothing\n  why: a reason.")
        for outside in (
            block.replace("In.", f"{heading}\n\nIn."),
            block.replace("None.", f"{heading}\n\nNone."),
        ):
            assert [n for n, _ in parse(outside).unread] == [line_of(outside, heading)]

    def test_a_heading_with_other_letters_is_no_near_miss(self):
        """The class is the letters of `Rule changes`; a heading with other
        letters is another section, and a spec holding only it has none and
        names nothing."""
        for heading in ("## Rules changes", "## Rule changes made", "## Changes"):
            assert parse(f"# x\n\n{heading}\n\nText.\n") == rules.Parsed(None, [], [])

    def test_a_section_quoted_in_a_fence_is_not_read(self):
        """A heading inside a fence is no heading, so neither the section nor
        a near miss of its heading is read, and nothing is named."""
        for heading in ("## Rule changes", "## Rule Changes"):
            fenced = f"# x\n\n```\n{heading}\n\n- remove\n  file: docs/a.md\n```\n"
            assert parse(fenced) == rules.Parsed(None, [], []), heading

    @pytest.mark.rule("record-comment-line-refused")
    def test_a_comment_line_in_the_section_is_refused_at_its_line(self):
        """S7 of #1012: the reader keeps no comment state, so a section line
        that begins with `<!--` is refused at its line and the spec applies
        nothing. The reader that skipped it read the block below as the
        section."""
        opener = "<!-- the grammar is the skill's"
        commented = spec(
            f"{opener}\n- remove\n  file: docs/a.md -->\n- nothing\n  why: a reason."
        )
        parsed = parse(commented)
        said = rules.fields().COMMENT_LINE
        assert parsed.errors == [(line_of(commented, opener), said)]
        assert parsed.ops == []

    def test_an_opener_nobody_closes_above_the_section_hides_no_operation(self):
        """S7 of #1012: a `<!--` later in a line above the section is text,
        so the heading and every operation below it are read. The reader that
        kept a comment state read the section as absent."""
        text = (
            "# a work item\n\nProse quoting a bare <!-- opener.\n\n"
            "## Rule changes\n\n- add\n  file: docs/a.md\n  to: A rule.\n"
            "- add\n  file: docs/b.md\n  to: Another.\n\n## Open questions\n\nNone.\n"
        )
        parsed = parse(text)
        assert parsed.errors == [], parsed.errors
        assert [o.file for o in parsed.ops] == ["docs/a.md", "docs/b.md"]

    def test_a_line_that_begins_inside_a_code_span_is_refused_at_its_line(self):
        """Round 1 of #988, finding 2. A value's code span opened at the end of
        one line and closed on the next leaves the second line beginning inside
        the span, which the shared reader reads as not live. The reader dropped
        such a line as it dropped a comment, so the section parsed clean and
        settle wrote the value without it. It is refused at its line, and the
        spec applies nothing."""
        wrapped = "    the review chain` carries one line."
        text = spec(
            "- add\n  file: docs/a.md\n  section: S\n"
            "  to: **Rule.** A branch declaring `through\n"
            f"{wrapped}"
        )
        parsed = parse(text)
        assert parsed.ops == [], parsed
        [(line, why)] = parsed.errors
        assert line == line_of(text, wrapped), (line, why)
        assert "begins inside a code span" in why, why
        # The same value with the span closed on the line that opens it.
        closed = text.replace("`through\n", "`through the review chain`\n").replace(
            "    the review chain` carries", "    carries"
        )
        parsed = parse(closed)
        assert parsed.errors == [], parsed.errors
        assert parsed.ops[0].new.endswith(
            "`through the review chain`\ncarries one line."
        )
        # Round 3 of #988: the line inside the span opens with `<!--`, which the
        # span makes text, so it is refused as the span's, not as a comment.
        opener = "    <!-- the review chain` carries"
        commented = text.replace(f"\n{wrapped}", f"\n{opener}\n    one line. -->")
        [(line, why)] = parse(commented).errors
        assert line == line_of(commented, opener), (line, why)
        assert "begins inside a code span" in why, why

    def test_a_comment_opener_inside_a_fence_above_the_section_hides_no_operation(self):
        """Round 2 of #988, finding 1. A comment opener inside a fenced block is
        code, not a comment, as `live_lines` reads it. The reader that refused a
        wrapped span read it as a comment that ran to the next closer, so a
        section after such a fence parsed as empty (shape A), or kept only the
        operations after a later comment closed it, with no error (shape B).
        Since #1012 the reader keeps no comment state, and the shapes hold
        what it reads."""
        fence = "# a work item\n\n```html\n<!-- an example of a comment\n```\n\n"
        adds = [f"- add\n  file: docs/{name}.md\n  to: A rule." for name in "abc"]
        shape_b = (
            f"{fence}## Rule changes\n\n{adds[0]}\n{adds[1]}\n"
            f"{adds[2]}\n\n## Open questions\n\nNone.\n"
        )
        parsed = parse(shape_b)
        assert parsed.errors == [], parsed.errors
        assert [o.file for o in parsed.ops] == ["docs/a.md", "docs/b.md", "docs/c.md"]
        shape_a = (
            f"{fence}## Rule changes\n\n{adds[0]}\n\n## Open questions\n\n"
            "None. <!-- a note -->\n"
        )
        parsed = parse(shape_a)
        assert parsed.errors == [], parsed.errors
        assert [o.file for o in parsed.ops] == ["docs/a.md"]
        # Below such a fence a wrapped span is still refused at its line, and
        # not skipped as part of a comment that is not there.
        wrapped = "    the review chain` carries one line."
        shape_c = shape_a.replace(
            "  to: A rule.", f"  to: A branch declaring `through\n{wrapped}"
        )
        [(line, why)] = parse(shape_c).errors
        assert line == line_of(shape_c, wrapped) and "code span" in why, (line, why)
        # A fenced block inside the section is read as lines, so it is refused
        # as no field of the item above, never skipped.
        shape_d = shape_a.replace(
            "  to: A rule.\n",
            "  to: A rule.\n\n```\n- remove\n  file: docs/b.md\n```\n",
        )
        lines = shape_d.split("\n")
        opener = lines.index("```", lines.index("## Rule changes")) + 1
        assert parse(shape_d).errors == [
            (opener, "a line that is not a field of the item above")
        ]

    @pytest.mark.parametrize(
        "body, bad, reason",
        [
            ("- rename\n  file: docs/a.md\n  to: x", "- rename", "`rename`"),
            (
                "- add\n  file: docs/a.md\n  heading: S\n  to: x",
                "  heading: S",
                "`heading`",
            ),
            (
                "- change\n  file: docs/a.md\n  section: S\n  to: y",
                "- change",
                "`from`",
            ),
            (
                "- add\n  file: docs/a.md\n  file: docs/b.md\n  to: x",
                "  file: docs/b.md",
                "twice",
            ),
            (
                "A sentence.\n- remove\n  file: docs/a.md\n  section: S",
                "A sentence.",
                "item",
            ),
            ("- remove\n  file: src/a.md\n  section: S", "- remove", "docs/"),
            (
                "- remove\n  file: docs/a/b/c.md\n  section: S",
                "- remove",
                "`docs/a/b/c.md` is not a `.md` of docs/ or of one group "
                "directory in it",
            ),
            ("- remove\n  file: docs/../a.md\n  section: S", "- remove", "docs/"),
            ("- remove\n  file: docs/./a.md\n  section: S", "- remove", "docs/"),
            ("- add\n  file: docs/..\\..\\evil.md\n  to: x", "- add", "docs/"),
            ("- add\n  file: docs/C:\\x\\evil.md\n  to: x", "- add", "docs/"),
            ("- add\n  file: docs/\\evil.md\n  to: x", "- add", "docs/"),
            ("- add\n  file: docs/sub\\b.md\n  to: x", "- add", "docs/"),
            ("- add\n  file: docs/a.md\n  section: S\n  to:", "  to:", "empty"),
            ("nothing — a reason.", "nothing — a reason.", "a line outside an item"),
            ("nothing - a reason.", "nothing - a reason.", "a line outside an item"),
            ("Nothing — a reason.", "Nothing — a reason.", "a line outside an item"),
            ("- nothing\n  why:", "  why:", "`why` is empty"),
            (
                "- nothing\n  why: a reason.\n  file: docs/a.md",
                "  file: docs/a.md",
                "`file` is not a field of `nothing`",
            ),
            (
                "- nothing\n  why: a reason.\n- remove\n  file: docs/a.md\n  section: S",
                "- remove",
                "`- nothing` is the section's one item",
            ),
            (
                "- remove\n  file: docs/a.md\n  section: S\n- nothing\n  why: a reason.",
                "- nothing",
                "`- nothing` is the section's one item",
            ),
        ],
        ids=[
            "unknown-op",
            "unknown-field",
            "missing-field",
            "field-twice",
            "outside-an-item",
            "outside-the-root",
            "below-one-group",
            "the-parent-as-a-group",
            "the-root-as-a-group",
            "windows-parent",
            "windows-drive",
            "windows-root",
            "windows-subdirectory",
            "empty-value",
            "the em-dash form",
            "the em-dash form with a hyphen",
            "the em-dash form capitalised",
            "the block with an empty why",
            "the block with another field",
            "the block beside an operation",
            "the block after an operation",
        ],
    )
    def test_refuses_a_block_that_does_not_match_whole_at_its_line(
        self, body, bad, reason
    ):
        """Never skipped and never half-read: one error at the line, and the spec
        applies nothing."""
        text = spec(body)
        parsed = parse(text)
        assert parsed.errors, parsed
        line, why = parsed.errors[0]
        assert line == line_of(text, bad), (line, why)
        assert reason in why, why

    @pytest.mark.parametrize(
        "first", ["nothing — a reason.", "Nothing — a reason.", "- Nothing"]
    )
    def test_a_line_that_opens_like_the_block_is_named_beside_its_refusal(self, first):
        """#1167, *Scope* item 9: a first line that opens like the no-change
        block and is not it is read as no block, so the section is refused as
        any line outside the grammar is, and the line is named in `unread`
        through `lib/items.py#unread_block`, the reason built there.
        Seen red against the refusal naming the block, with nothing named."""
        text = spec(f"{first}\n")
        parsed = parse(text)
        line = line_of(text, first)
        assert parsed.errors and parsed.errors[0][0] == line, parsed
        assert parsed.unread == [rules.grammar().unread_block([(line, first)])], parsed

    def test_a_second_block_is_refused_at_its_own_line(self):
        """The block stands alone, so a second `- nothing` is refused at its own
        line rather than passed unread behind the first; its unknown field would
        otherwise reach nobody."""
        text = spec("- nothing\n  why: a reason.\n- nothing\n  bogus: x")
        parsed = parse(text)
        lines = text.split("\n")
        second = lines.index("- nothing", lines.index("- nothing") + 1) + 1
        assert parsed.errors, parsed
        assert parsed.errors[0][0] == second, parsed.errors
        assert "`- nothing` is the section's one item" in parsed.errors[0][1]
        assert parsed.ops == []

    def test_refuses_a_second_section_at_its_heading(self):
        """Guards r4 of #1017: a spec holds one `## Rule changes`, so a second
        is refused at its heading rather than left unread behind the first,
        whose no-change block would otherwise pass for the spec's answer."""
        text = (
            "# x\n\n## Rule changes\n\n- nothing\n  why: a reason.\n\n"
            "## Rule changes\n\n- remove\n  file: docs/a.md\n  section: S\n"
        )
        lines = text.split("\n")
        second = lines.index("## Rule changes", lines.index("## Rule changes") + 1)
        assert parse(text) == rules.Parsed(
            [], [(second + 1, "a second `## Rule changes`")], []
        )


class Test_section_lines:
    @pytest.mark.parametrize(
        "section, span",
        [("S", (3, 9)), ("S child", (7, 9)), ("U", (17, 19)), (None, (1, 19))],
        ids=["a section and its sub-section", "a sub-section", "the last", "whole"],
    )
    def test_accepts_a_heading_and_spans_its_text(self, section, span):
        """The section runs to its last line of text before the next heading
        of its level or higher, so the coordinate a group opens with names
        the lines a person reads."""
        assert rules.section_lines(DOC, section) == (span, None)

    @pytest.mark.parametrize(
        "text, section, why",
        [
            (None, "S", "the document is not in the tree"),
            (DOC, "Nowhere", "no heading `Nowhere`"),
            (DOC + "\n## S\n\nAgain.\n", "S", "heading `S` appears 2 times"),
            ("# P\n\n```\n## S\n```\n", "S", "no heading `S`"),
        ],
        ids=["no document", "no heading", "twice", "in a fence"],
    )
    def test_refuses_a_place_that_is_not_there_once(self, text, section, why):
        assert rules.section_lines(text, section) == (None, why)


class Test_group:
    def test_accepts_specs_at_one_place_as_one_group_in_the_order_handed(self):
        """S1 in memory: the places a section's range holds are one group with
        it, a section beside them is another, and a spec with operations at
        both is in both."""
        specs = [
            ("a", parse(spec(op("change", "S", "old sentence.", "y."))).ops),
            (
                "b",
                parse(
                    spec(
                        op("add", "T", new="Rule.")
                        + "\n"
                        + op("add", "S child", new="R.")
                    )
                ).ops,
            ),
            ("c", parse(spec(op("change", "S", "y.", "z."))).ops),
        ]
        groups = rules.group(specs, rules.overlapping({"docs/a.md": DOC}.get))
        got = [(places, [(i, o.section) for i, o in ops]) for places, ops in groups]
        assert got == [
            (
                [("docs/a.md", "S"), ("docs/a.md", "S child")],
                [("a", "S"), ("b", "S child"), ("c", "S")],
            ),
            ([("docs/a.md", "T")], [("b", "T")]),
        ], got

    def test_refuses_to_join_another_files_place_to_a_whole_document(self):
        """An operation with no section names the whole document, which holds
        every section of it; another file is another group."""
        specs = [
            ("a", parse(spec(op("add", "T", new="Rule."))).ops),
            ("b", parse(spec(op("remove", "U", file="docs/b.md"))).ops),
            ("c", parse(spec(op("add", new="# New", file="docs/a.md"))).ops),
        ]
        groups = rules.group(specs, rules.overlapping({"docs/a.md": DOC}.get))
        assert [places for places, _ in groups] == [
            [("docs/a.md", "T"), ("docs/a.md", None)],
            [("docs/b.md", "U")],
        ], groups


# A section whose first sentence is wrapped over two lines, and which holds
# `old sentence.` twice.
WRAPPED = """\
# A policy

## S

First line of a
wrapped sentence here. old sentence. Then
old sentence. And again.
"""

# `DOC` with a table row of two cells, and two texts that touch, in its
# section `U`.
CELLS = DOC + "\n| left cell | right cell |\n\ncheck: a.py,b.py\n"


class Test_same_text:
    @pytest.mark.parametrize(
        "text, earlier, later, line",
        [
            (DOC, ("S", "Before. old sentence."), ("S", "old sentence. After."), 5),
            (WRAPPED, ("S", "First line of a wrapped"), ("S", "wrapped sentence"), 6),
            (DOC, ("S", "Child text."), ("S child", "Child text."), 9),
        ],
        ids=["one line", "the later match begins a line down", "a sub-section"],
    )
    def test_accepts_two_work_items_whose_froms_quote_one_text(
        self, text, earlier, later, line
    ):
        """#1916, design *Scope* item 1. Two operations of two work items
        whose `from`s match text of the document that both share are named,
        the earlier work item first, with the line where the shared text
        begins, read across the places of one group. Seen red with the
        reading absent, then with its offset of a place's lines left out."""
        ops = [
            ("a", one_op("change", earlier[0], earlier[1], "x.")),
            ("b", one_op("change", later[0], later[1], "y.")),
        ]
        found = rules.same_text(ops, {"docs/a.md": text}.get)
        assert found == [("a", "b", "docs/a.md", line)], found

    @pytest.mark.parametrize(
        "ops",
        [
            [("a", "S", "Before."), ("b", "S", "After.")],
            [("a", "U", "left cell"), ("b", "U", "right cell")],
            [("a", "U", "check: a.py,"), ("b", "U", "b.py")],
            [("a", "S", "Before. old sentence."), ("a", "S", "old sentence.")],
            [("a", "S", None), ("b", "S", "old sentence.")],
            [("a", "S", "words not there."), ("b", "S", "old sentence.")],
            [("a", "Nowhere", "old sentence."), ("b", "S", "old sentence.")],
        ],
        ids=[
            "two sentences of one line",
            "two cells of one row",
            "two texts that touch",
            "one work item",
            "no from",
            "a from not found",
            "a place not there",
        ],
    )
    def test_refuses_a_pair_where_no_character_of_the_document_is_shared(self, ops):
        """#1916, design *User scenarios* rows *One line, no shared text*,
        *One design's two operations* and *An operation with no `from`, or
        one not found*. An operation with no `from` is a `remove` of its
        whole section here. Two texts that touch, the one ending where the
        other begins, share no character."""
        built = [
            (i, one_op("remove", s) if old is None else one_op("change", s, old, "x."))
            for i, s, old in ops
        ]
        assert rules.same_text(built, {"docs/a.md": CELLS}.get) == []

    def test_refuses_a_pair_in_a_document_not_in_the_tree(self):
        ops = [
            ("a", one_op("change", "S", "old sentence.", "x.")),
            ("b", one_op("change", "S", "old sentence.", "y.")),
        ]
        assert rules.same_text(ops, {}.get) == []

    def test_accepts_any_occurrence_of_a_from_the_section_holds_twice(self):
        """#1916, design *User scenarios* row *A `from` the section holds
        twice*: the earlier `from` stands twice, and only its second
        occurrence shares text with the later one. Seen red with the first
        occurrence alone read."""
        ops = [
            ("a", one_op("change", "S", "old sentence.", "x.")),
            ("b", one_op("change", "S", "old sentence. And again.", "y.")),
        ]
        found = rules.same_text(ops, {"docs/a.md": WRAPPED}.get)
        assert found == [("a", "b", "docs/a.md", 7)], found
        # Where both `from`s stand at both places, the first place is given.
        ops[1] = ("b", one_op("change", "S", "old sentence.", "y."))
        found = rules.same_text(ops, {"docs/a.md": WRAPPED}.get)
        assert found == [("a", "b", "docs/a.md", 6)], found

    def test_refuses_a_pair_across_two_documents(self):
        """Two documents that hold one text are two texts."""
        ops = [
            ("a", one_op("change", "S", "old sentence.", "x.")),
            ("b", one_op("change", "S", "old sentence.", "y.", file="docs/b.md")),
        ]
        assert rules.same_text(ops, {"docs/a.md": DOC, "docs/b.md": DOC}.get) == []

    def test_accepts_two_work_items_once_at_one_line(self):
        """Two operations of one design that each share text with one of
        another design at one line give the two work items once."""
        ops = [
            ("a", one_op("change", "S", "Before. old sentence.", "x.")),
            ("a", one_op("change", "S", "old sentence. After.", "y.")),
            ("b", one_op("change", "S", "old sentence.", "z.")),
        ]
        found = rules.same_text(ops, {"docs/a.md": DOC}.get)
        assert found == [("a", "b", "docs/a.md", 5)], found


class Test_pattern:
    def test_accepts_a_rewrapped_text_and_reads_non_ascii_as_itself(self):
        """The dry run says whether a `from` or a `to` is in its section, and
        a sentence a document wraps differently is still the same text."""
        found = rules.pattern("rule that wraps — here 🙂 now.").search(
            "A rule that\nwraps — here 🙂 now.\n"
        )
        assert found and found.group().startswith("rule that\nwraps")

    @pytest.mark.parametrize(
        "text, region",
        [("tex", "T's text."), ("e", "Before. old sentence.")],
        ids=["a word at the start of another", "a letter inside a word"],
    )
    def test_refuses_a_word_inside_another(self, text, region):
        assert rules.pattern(text).search(region) is None


# --- placing one operation in one document's text (#1217) ----------------------

# A section whose own text holds two tables, and whose sub-section holds a
# third: an `add` of one table row lands in the second.
TABLES = """\
# A policy

## S

Intro.

| A | B |
|---|---|
| 1 | 2 |

Between.

| C | D |
|---|---|
| 3 | 4 |

After.

### S child

| E | F |
|---|---|
| 5 | 6 |
"""


class Test_apply_op:
    @pytest.mark.parametrize(
        "kind, section, old, new, want",
        [
            (
                "change",
                "S",
                "old sentence.",
                "new sentence.",
                DOC.replace("old sentence.", "new sentence."),
            ),
            (
                "add",
                "S",
                None,
                "Rule.",
                DOC.replace("After.\n\n###", "After.\n\nRule.\n\n###"),
            ),
            ("remove", "S", "old sentence.", None, DOC.replace("old sentence. ", "")),
            ("remove", "S", "Before.", None, DOC.replace("Before. ", "")),
            ("remove", "S", "After.", None, DOC.replace(" After.", "")),
            ("remove", "T", "x.", None, DOC.replace("x.\n\n", "")),
            ("remove", "T", None, None, DOC.replace("## T\n\nx.\n\nT's text.\n\n", "")),
            ("remove", "U", None, None, DOC.replace("\n## U\n\nLast.\n", "")),
        ],
        ids=[
            "change",
            "add",
            "remove a from",
            "remove a from opening its line",
            "remove a from closing its line",
            "remove a from that is its line",
            "remove a section",
            "remove the last",
        ],
    )
    def test_places_each_kind_where_the_grammar_says(
        self, kind, section, old, new, want
    ):
        """S1: a `change`'s `from` becomes its `to` inside the section, an
        `add` stands at the end of the section's own text before its first
        sub-heading, a `from` is cut with the space beside it or the line it
        empties, and the whole
        section goes up to the next heading of its level or higher."""
        assert rules.apply_op(DOC, one_op(kind, section, old, new)) == (want, None)

    def test_accepts_an_add_with_no_section_as_a_new_document(self):
        assert rules.apply_op(None, one_op("add", new="# New")) == ("# New\n", None)

    def test_a_remove_that_empties_the_document_deletes_it(self):
        text = "## Only\n\nText.\n"
        assert rules.apply_op(text, one_op("remove", "Only")) == (None, None)

    def test_a_whole_section_remove_names_the_outer_of_two_alike_headings(self):
        """A title and the first section under it often read alike, and the
        outer range holds every other match, so the outer one goes."""
        text = "# A policy\n\n## Same\n\n### Same\n\nText.\n\n## Other\n\nKept.\n"
        assert rules.apply_op(text, one_op("remove", "Same")) == (
            "# A policy\n\n## Other\n\nKept.\n",
            None,
        )

    @pytest.mark.parametrize(
        "text, kind, section, old, why",
        [
            (None, "change", "S", "old sentence.", "docs/a.md does not exist"),
            (
                DOC,
                "add",
                None,
                None,
                "docs/a.md exists, and an add with no section creates one",
            ),
            (DOC, "change", "Nowhere", "x.", "no heading `Nowhere` in docs/a.md"),
            (
                DOC + "\n## S\n\nAgain.\n",
                "change",
                "S",
                "old sentence.",
                "heading `S` appears 2 times in docs/a.md",
            ),
            (
                DOC,
                "change",
                "S",
                "absent words.",
                "the `from` text is not in section `S` of docs/a.md",
            ),
            (
                DOC.replace("Child text.", "old sentence."),
                "change",
                "S",
                "old sentence.",
                "the `from` text appears 2 times in section `S` of docs/a.md",
            ),
        ],
        ids=[
            "no document",
            "a new document that exists",
            "no heading",
            "a heading twice",
            "no from",
            "a from twice",
        ],
    )
    def test_refuses_what_it_cannot_place_once_and_names_why(
        self, text, kind, section, old, why
    ):
        """S2: an operation that is not placed writes nothing, and its reason
        names the file and the section, for the settle to print."""
        found = rules.apply_op(text, one_op(kind, section, old, "New."))
        assert found == (None, why)

    @pytest.mark.parametrize(
        "text, new, want",
        [
            (
                TABLES,
                "| 7 | 8 |",
                TABLES.replace("| 3 | 4 |\n", "| 3 | 4 |\n| 7 | 8 |\n"),
            ),
            (
                TABLES,
                "| 7 |",
                TABLES.replace("| 3 | 4 |\n", "| 3 | 4 |\n| 7 |\n"),
            ),
            (
                DOC,
                "| 7 | 8 |",
                DOC.replace("After.\n\n###", "After.\n\n| 7 | 8 |\n\n###"),
            ),
            (
                TABLES,
                "| 7 | 8 |\n    | 9 | 0 |",
                TABLES.replace(
                    "After.\n\n###", "After.\n\n| 7 | 8 |\n| 9 | 0 |\n\n###"
                ),
            ),
            (
                "## S\n\n```\n| A | B |\n|---|---|\n| 1 | 2 |\n```\n",
                "| 7 | 8 |",
                "## S\n\n```\n| A | B |\n|---|---|\n| 1 | 2 |\n```\n\n| 7 | 8 |\n",
            ),
        ],
        ids=[
            "the last table",
            "a row of another width",
            "no table",
            "two rows",
            "a table in a fence",
        ],
    )
    def test_an_add_of_one_table_row_lands_in_the_sections_last_table(
        self, text, new, want
    ):
        """S3: a `to` that is one table row lands as the last row of the last
        table in the section's own text, whatever its width, and the
        sub-section's table is not the section's. Where no table stands
        there, or the `to` is two lines, it lands as any `add` does."""
        assert rules.apply_op(text, one_op("add", "S", new=new)) == (want, None)

    @pytest.mark.parametrize(
        "kind, section, old, new",
        [
            ("change", "S", "old sentence.", "new\n    sentence."),
            ("add", "S", None, "Rule\n    run on."),
            ("add", "S", None, "| 7 | 8 |"),
            ("remove", "S", "old sentence.", None),
            ("remove", "U", None, None),
        ],
        ids=["change", "add", "table row", "remove a from", "remove the last"],
    )
    def test_keeps_a_crlf_documents_line_ends(self, kind, section, old, new):
        """`questions.md` Q2: a document written with CRLF keeps CRLF on
        every line, the ones an operation writes among them."""
        text = TABLES.replace("Intro.", "Before. old sentence. After.")
        text = (text + "\n## U\n\nLast.\n").replace("\n", "\r\n")
        out, why = rules.apply_op(text, one_op(kind, section, old, new))
        assert why is None and out != text
        assert "\n" not in out.replace("\r\n", ""), out


# --- what an operation takes out of a test and repeats of a document (#1216) ---

PLANTED = '''\
"""A module docstring of more than four words."""


def test_x():
    """A function docstring of more than four words."""
    assert "the rule says   this\\nhere" in text
    assert "three words only" in text
    assert b"the bytes say this here" in data
    assert ("joined across two "
            "lines by the parser") in text
'''


def one_op(kind, section=None, old=None, new=None, file="docs/a.md"):
    """The one operation of a section holding `op(...)`'s item."""
    (found,) = parse(spec(op(kind, section, old, new, file))).ops
    return found


class Test_literals:
    def test_accepts_each_string_of_four_words_at_its_line_collapsed(self):
        """A docstring, a shorter string and a bytes constant are no literal;
        an implicit concatenation is one, at its first line."""
        assert rules.literals(PLANTED) == [
            (6, "the rule says this here"),
            (9, "joined across two lines by the parser"),
        ]

    def test_refuses_a_source_that_does_not_parse(self):
        with pytest.raises(SyntaxError):
            rules.literals("def test_x(:\n")


FOUND = [
    ("tests/test_a.py", 7, "the rule says this here"),
    ("tests/test_b.py", 3, "a sentence nobody takes out"),
]


class Test_pins:
    def test_accepts_a_literal_the_from_holds_and_the_to_drops(self):
        """The `from` holds the literal wrapped across two lines, and still
        holds it."""
        o = one_op("change", "S", "Then the rule says this here.", "A new rule.")
        assert rules.pins(o, "Then the rule says\n  this here.", FOUND) == [FOUND[0]]

    def test_refuses_a_literal_the_to_keeps_or_nothing_taken(self):
        o = one_op(
            "change",
            "S",
            "Then the rule says this here.",
            "So the rule says this here.",
        )
        assert rules.pins(o, o.old, FOUND) == []
        assert rules.pins(one_op("add", new="A rule."), None, FOUND) == []

    def test_accepts_a_section_a_remove_takes_out_whole(self):
        o = one_op("remove", "S")
        section = "## S\n\nWhere the rule says this\nhere, it stands.\n"
        assert rules.pins(o, section, FOUND) == [FOUND[0]]


def run_of(n):
    """N placeholder words."""
    return " ".join(f"w{i}" for i in range(n))


WINDOW = rules.passages().WINDOW


class Test_copies:
    def test_accepts_a_run_the_to_shares_with_another_rule_document(self):
        texts = {
            "docs/a.md": f"Here {run_of(WINDOW)} stands.\n",
            "skills/b/SKILL.md": f"Its own words, then {run_of(WINDOW + 1)} and on.\n",
            "agentory/x.md": f"{run_of(WINDOW + 1)} and on\n",
        }
        o = one_op("change", "S", "old words.", f"New {run_of(WINDOW + 1)} rule.")
        assert rules.copies(o, texts) == [
            ("skills/b/SKILL.md", 2, run_of(WINDOW)),
        ]

    @pytest.mark.parametrize(
        "file, shared",
        # Fourteen is written out, not `WINDOW - 1`: a run read from the
        # module's own constant moves with it, and pins no window length.
        [("docs/a.md", 14), ("docs/a.ko.md", WINDOW)],
        ids=["fourteen-words", "a-korean-edition"],
    )
    def test_refuses_a_shorter_run_and_a_to_outside_the_corpus(self, file, shared):
        texts = {"skills/b/SKILL.md": f"Then {run_of(shared)} and on.\n"}
        o = one_op("add", new=f"New {run_of(shared)} rule.", file=file)
        assert rules.copies(o, texts) == []
        assert rules.copies(one_op("remove", "S"), texts) == []

    def test_refuses_a_run_that_stands_only_in_text_the_design_takes_out(self):
        """A design that moves a passage from `docs/a.md` to `docs/b.md` takes
        it out of the first, wrapped as the document holds it, so no copy is
        left there after the settle (round 1, finding 1)."""
        passage = f"Then {run_of(WINDOW)} and on."
        texts = {"docs/a.md": "## S\n\n" + passage.replace(" w7 ", "\nw7 ") + "\n"}
        o = one_op("add", new=passage, file="docs/b.md")
        assert rules.copies(o, texts, {"docs/a.md": [(passage, None)]}) == []

    def test_accepts_a_run_the_document_still_holds_after_what_is_taken_out(self):
        """The passage stands twice in `docs/a.md` and the design takes one
        out, so the other is still a copy."""
        passage = f"Then {run_of(WINDOW)} and on."
        texts = {"docs/a.md": f"{passage}\n\nWords between.\n\n{passage}\n"}
        o = one_op("add", new=passage, file="docs/b.md")
        assert rules.copies(o, texts, {"docs/a.md": [(passage, None)]}) == [
            ("docs/a.md", 4, f"then {run_of(WINDOW - 1)}")
        ]

    def test_accepts_a_run_a_change_keeps_in_its_to(self):
        """Round 2, finding 1: a `change` replaces its `from` with its `to`,
        and one that rewrites the passage in `docs/a.md` and keeps 15 of its
        words leaves a copy there after the settle. A backslash in the `to` is
        text, not a group reference."""
        passage = f"Then {run_of(WINDOW)} and on."
        kept = f"Then {run_of(WINDOW)} and see the other file \\1."
        texts = {"docs/a.md": f"## S\n\n{passage}\n"}
        o = one_op("add", new=passage, file="docs/b.md")
        found = rules.copies(o, texts, {"docs/a.md": [(passage, kept)]})
        assert found == [("docs/a.md", 3, f"then {run_of(WINDOW - 1)}")]

    def test_names_a_run_another_add_of_the_design_puts_in(self):
        """Round 3, finding 1: an `add` of the same design puts its `to` into
        `docs/a.md`, which holds the passage after the settle though the tree
        does not yet."""
        passage = f"Then {run_of(WINDOW)} and on."
        texts = {"docs/a.md": "## S\n\nOther words.\n"}
        o = one_op("add", new=passage, file="docs/b.md")
        found = rules.copies(o, texts, {"docs/a.md": [(None, passage)]})
        assert found == [("docs/a.md", 4, f"then {run_of(WINDOW - 1)}")]

    def test_names_a_run_a_change_puts_in_where_its_from_is_not_yet_there(self):
        """A `change` whose `from` stands in another pending design's `to`, not
        in the tree, still leaves its `to` in its document after the settle,
        so the `to` is put in though nothing is found to replace."""
        passage = f"Then {run_of(WINDOW)} and on."
        texts = {"docs/a.md": "## S\n\nOther words.\n"}
        o = one_op("add", new=passage, file="docs/b.md")
        found = rules.copies(o, texts, {"docs/a.md": [("words not there", passage)]})
        assert found == [("docs/a.md", 4, f"then {run_of(WINDOW - 1)}")]


test_census = census_case(TARGET)
