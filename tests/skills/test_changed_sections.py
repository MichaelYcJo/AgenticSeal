"""`skills/settle/scripts/changed_sections.py`, one class per function.

The sections of the policy root that each released work item's commits
changed, which the dry run of `skills/settle/scripts/settle.py` lists as its
groups. `Test_read` holds the scenarios of `frame/design.md` S7 and S8 over a
real history: what a commit's places are, which commits are a work item's,
and what a `git` that fails does. `Test_section_lines`, `Test_overlapping` and
`Test_group` read the texts and places of one document in memory. Merge order
and the ancestry `unordered` reads are facts only git holds, so the cases that
read them run `settle` over a repository and are in
`tests/skills/test_settle.py`.
"""

import os

import pytest
from conftest import DOC, ROOT, census_case, git_out, load_module, run_git

TARGET = "skills/settle/scripts/changed_sections.py"

sections = load_module(
    os.path.join(ROOT, "skills", "settle", "scripts", "changed_sections.py"),
    "agentic_changed_sections",
)

SPECS = "agentory/threads"
A = "1700000001-a"
B = "1700000002-b"
POLICY = "docs"


def commit(repo, subject, files=None, trailers=(), remove=()):
    """A commit on the branch REPO is on that writes FILES, `{path: text}`,
    removes REMOVE and carries TRAILERS; its full hash."""
    for path, text in (files or {}).items():
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    for path in remove:
        (repo / path).unlink()
    git_out(repo, "add", "-A")
    body = subject + ("\n\n" + "\n".join(trailers) if trailers else "")
    git_out(repo, "commit", "-q", "--allow-empty", "-m", body)
    return git_out(repo, "rev-parse", "HEAD")


def routed(work_item_id):
    return (f"AICD-Routing: {work_item_id}",)


def item_file(work_item_id):
    return {f"{SPECS}/{work_item_id}/frame/design.md": f"# {work_item_id}\n"}


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    git_out(root, "init", "-q", "-b", "main")
    git_out(root, "config", "user.email", "x@example.com")
    git_out(root, "config", "user.name", "x")
    commit(root, "base", {"docs/a.md": DOC, "docs/g/b.md": DOC})
    return root


def places(repo, ids=(A,), merged=None, runner=run_git, policy=POLICY):
    return sections.read(repo, "HEAD", list(ids), SPECS, policy, runner, merged)


class Test_headings:
    def test_accepts_a_heading_with_its_closing_hashes_and_none_in_a_fence(self):
        lines = ["# P", "", "## S ##", "", "```", "## Nope", "```", "### C"]
        assert [(n, lv, t) for n, lv, t in sections.headings(lines)] == [
            (0, 1, "P"),
            (2, 2, "S"),
            (7, 3, "C"),
        ]

    def test_refuses_a_heading_in_a_comment(self):
        assert sections.headings(["<!--", "## Hidden", "-->", "# Shown"]) == [
            (3, 1, "Shown")
        ]


class Test_heading_of:
    @pytest.mark.parametrize(
        "line, held",
        [
            (1, "A policy"),
            (3, "S"),
            (5, "S"),
            (6, "S"),
            (9, "S child"),
            (11, "T"),
            (20, "U"),
        ],
        ids=[
            "its own heading",
            "a heading",
            "a line",
            "the line above a child",
            "a child",
            "a sibling",
            "last",
        ],
    )
    def test_accepts_the_innermost_heading_that_holds_a_line(self, line, held):
        marks = sections.headings(sections.BLOCKS.gfm_lines(DOC))
        assert sections.heading_of(marks, line) == held

    def test_refuses_a_heading_that_stands_below_the_line(self):
        marks = sections.headings(["", "text", "# P"])
        assert sections.heading_of(marks, 2) is None
        assert sections.heading_of(marks, 3) == "P"

    def test_accepts_none_for_a_line_above_the_first_heading(self):
        marks = sections.headings(["", "text", "# P"])
        assert sections.heading_of(marks, 2) is None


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
        assert sections.section_lines(DOC, section) == (span, None)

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
        assert sections.section_lines(text, section) == (None, why)


class Test_overlapping:
    def test_accepts_a_section_and_its_sub_section_as_one_text(self):
        same = sections.overlapping({"docs/a.md": DOC}.get)
        assert same(("docs/a.md", "S"), ("docs/a.md", "S child"))
        assert same(("docs/a.md", "S child"), ("docs/a.md", "S"))

    def test_refuses_sections_that_hold_neither_the_other(self):
        same = sections.overlapping({"docs/a.md": DOC}.get)
        assert not same(("docs/a.md", "S"), ("docs/a.md", "T"))

    def test_refuses_to_join_two_documents(self):
        same = sections.overlapping({"docs/a.md": DOC, "docs/b.md": DOC}.get)
        assert not same(("docs/a.md", "S"), ("docs/b.md", "S"))

    def test_refuses_to_join_a_place_with_no_heading_to_a_section(self):
        """A line above the first heading is not the document's every
        section, so it joins another place with no heading and no section."""
        same = sections.overlapping({"docs/a.md": DOC}.get)
        assert same(("docs/a.md", None), ("docs/a.md", None))
        assert not same(("docs/a.md", None), ("docs/a.md", "S"))

    def test_accepts_a_heading_the_document_no_longer_holds_as_its_own_lineage(self):
        same = sections.overlapping({"docs/a.md": DOC}.get)
        assert same(("docs/a.md", "Gone"), ("docs/a.md", "Gone"))
        assert not same(("docs/a.md", "Gone"), ("docs/a.md", "S"))


class Test_group:
    def test_accepts_places_at_one_section_as_one_group_in_the_order_handed(self):
        """A section's range holds its sub-sections, so they are one group,
        a section beside them is another, and a work item with places in
        both is in both."""
        handed = [
            ("a", [("docs/a.md", "S")]),
            ("b", [("docs/a.md", "T"), ("docs/a.md", "S child")]),
            ("c", [("docs/a.md", "S")]),
        ]
        groups = sections.group(handed, sections.overlapping({"docs/a.md": DOC}.get))
        assert groups == [
            ([("docs/a.md", "S"), ("docs/a.md", "S child")], ["a", "b", "c"]),
            ([("docs/a.md", "T")], ["b"]),
        ], groups

    def test_refuses_to_join_another_documents_place(self):
        handed = [("a", [("docs/a.md", "S")]), ("b", [("docs/b.md", "S")])]
        groups = sections.group(
            handed, sections.overlapping({"docs/a.md": DOC, "docs/b.md": DOC}.get)
        )
        assert [members for _, members in groups] == [["a"], ["b"]], groups

    def test_accepts_a_work_item_once_in_a_group_whatever_its_places(self):
        handed = [("a", [("docs/a.md", "S"), ("docs/a.md", "S child")])]
        groups = sections.group(handed, sections.overlapping({"docs/a.md": DOC}.get))
        assert [members for _, members in groups] == [["a"]], groups


class Test_read:
    def test_accepts_a_line_under_a_heading_as_that_headings_place(self, repo):
        """S7: the place is the document and the innermost heading."""
        commit(
            repo,
            "a",
            {**item_file(A), "docs/a.md": DOC.replace("Child text.", "Child new.")},
        )
        assert places(repo).places == {A: [("docs/a.md", "S child")]}

    def test_accepts_a_work_item_that_changed_two_sections_in_both(self, repo):
        text = DOC.replace("Child text.", "Child new.").replace("Last.", "End.")
        commit(repo, "a", {**item_file(A), "docs/a.md": text})
        assert places(repo).places == {
            A: [("docs/a.md", "S child"), ("docs/a.md", "U")]
        }

    def test_accepts_two_work_items_that_changed_lines_of_one_section(self, repo):
        commit(repo, "a", {**item_file(A), "docs/a.md": DOC.replace("Last.", "One.")})
        commit(repo, "b", {**item_file(B), "docs/a.md": DOC.replace("Last.", "Two.")})
        found = places(repo, (A, B)).places
        assert found == {A: [("docs/a.md", "U")], B: [("docs/a.md", "U")]}

    def test_accepts_a_document_a_commit_adds_as_a_place_with_no_heading(self, repo):
        commit(repo, "a", {**item_file(A), "docs/new.md": "# New\n\nText.\n"})
        assert places(repo).places == {A: [("docs/new.md", None)]}

    def test_accepts_a_document_a_commit_deletes_as_a_place_with_no_heading(self, repo):
        commit(repo, "a", item_file(A), remove=["docs/a.md"])
        assert places(repo).places == {A: [("docs/a.md", None)]}

    def test_accepts_a_line_above_the_first_heading_as_a_place_with_no_heading(
        self, repo
    ):
        commit(repo, "a", {**item_file(A), "docs/a.md": "Intro.\n\n" + DOC})
        found = places(repo).places
        assert ("docs/a.md", None) in found[A], found

    def test_accepts_a_removed_line_under_the_heading_its_parent_held_it_under(
        self, repo
    ):
        """The heading the text after the commit holds the line under is
        gone, so the parent's text is the one that names it."""
        commit(
            repo, "a", {**item_file(A), "docs/a.md": DOC.replace("## U\n\nLast.\n", "")}
        )
        found = places(repo).places
        assert ("docs/a.md", "U") in found[A], found

    def test_accepts_a_deleted_heading_line_as_the_section_its_parent_held_it_in(
        self, repo
    ):
        """A one-line hunk has no count on its old side, which git reads as
        one line, and nothing is added, so the place is the removed line's
        alone."""
        commit(repo, "a", {**item_file(A), "docs/a.md": DOC.replace("## U\n", "")})
        assert places(repo).places == {A: [("docs/a.md", "U")]}

    def test_accepts_the_places_of_two_commits_of_one_work_item_oldest_first(
        self, repo
    ):
        commit(repo, "a", {**item_file(A), "docs/a.md": DOC.replace("Last.", "One.")})
        commit(
            repo,
            "a again",
            {"docs/a.md": DOC.replace("Last.", "One.").replace("x.", "y.")},
            trailers=routed(A),
        )
        assert places(repo).places == {A: [("docs/a.md", "U"), ("docs/a.md", "T")]}

    def test_names_a_commit_two_work_items_hold_once(self, repo):
        """A commit that carries two trailers is a commit of both work items,
        and a failure to read it is named once, at the first."""
        first = commit(
            repo,
            "a",
            {
                **item_file(A),
                **item_file(B),
                "docs/a.md": DOC.replace("Last.", "One."),
            },
        )

        def refusing(root, *args):
            if args[:1] == ("diff-tree",) and args[args.index("--") - 1] == first:
                raise RuntimeError("bad object")
            return run_git(root, *args)

        found = places(repo, (A, B), runner=refusing)
        assert found.unread == [(A, f"{first[:9]} was not read: bad object")]

    def test_accepts_a_line_put_in_with_no_line_taken_out(self, repo):
        """A pure insertion of one line has a count on its old side only, and
        the new side's absent count is one: the place is the line's section."""
        lines = DOC.split("\n")
        at = lines.index("## T") + 1
        lines.insert(at, "Extra.")
        commit(repo, "a", {**item_file(A), "docs/a.md": "\n".join(lines)})
        assert places(repo).places == {A: [("docs/a.md", "T")]}

    def test_refuses_a_file_that_is_named_as_the_work_item_and_is_no_directory(
        self, repo
    ):
        """A file at `<specs>/<id>` is no file inside the work item's
        directory, so it is no commit of the work item."""
        commit(
            repo, "a", {f"{SPECS}/{A}": "x\n", "docs/a.md": DOC.replace("Last.", "Z.")}
        )
        assert places(repo).places == {}

    def test_accepts_the_places_of_a_root_commit(self, tmp_path):
        root = tmp_path / "solo"
        root.mkdir()
        git_out(root, "init", "-q", "-b", "main")
        git_out(root, "config", "user.email", "x@example.com")
        git_out(root, "config", "user.name", "x")
        commit(root, "first", {**item_file(A), "docs/a.md": DOC})
        assert places(root).places == {A: [("docs/a.md", None)]}

    def test_accepts_a_group_deep_document_and_a_ko_edition_each_as_its_own(self, repo):
        commit(
            repo,
            "a",
            {
                **item_file(A),
                "docs/g/b.md": DOC.replace("Last.", "One."),
                "docs/a.ko.md": "# 정책\n\n## 절\n\n글.\n",
            },
        )
        assert places(repo).places == {
            A: [("docs/a.ko.md", None), ("docs/g/b.md", "U")]
        }

    def test_refuses_to_list_a_file_that_is_no_policy_document(self, repo):
        commit(
            repo,
            "a",
            {
                **item_file(A),
                "docs/notes.txt": "x\n",
                "docs/g/h/deep.md": "# Deep\n",
                "elsewhere/a.md": "# E\n",
            },
        )
        assert places(repo).places == {}

    def test_accepts_a_commit_that_carries_the_trailer_and_adds_no_file(self, repo):
        commit(repo, "a", item_file(A))
        commit(
            repo,
            "b",
            {"docs/a.md": DOC.replace("Last.", "One.")},
            trailers=routed(A),
        )
        assert places(repo).places == {A: [("docs/a.md", "U")]}

    def test_refuses_to_read_a_commit_of_no_work_item(self, repo):
        commit(repo, "a", item_file(A))
        commit(repo, "other", {"docs/a.md": DOC.replace("Last.", "One.")})
        assert places(repo).places == {}

    def test_refuses_to_read_a_merge_commit(self, repo):
        """A merge shows no diff of its own, so the other branch's change that
        the merge brought in is not the work item's."""
        git_out(repo, "checkout", "-q", "-b", "side")
        commit(repo, "side", {"docs/a.md": DOC.replace("Last.", "Side.")})
        git_out(repo, "checkout", "-q", "main")
        commit(repo, "a", {**item_file(A), "docs/a.md": DOC.replace("x.", "y.")})
        git_out(
            repo,
            "merge",
            "-q",
            "--no-ff",
            "side",
            "-m",
            "merge\n\n" + routed(A)[0],
        )
        assert places(repo).places == {A: [("docs/a.md", "T")]}

    def test_accepts_a_local_work_items_merge_commit_against_its_first_parent(
        self, repo
    ):
        commit(repo, "side", {"docs/a.md": DOC.replace("Last.", "One.")})
        tip = git_out(repo, "rev-parse", "HEAD")
        found = places(repo, merged={A: (1, tip)})
        assert found.places == {A: [("docs/a.md", "U")]}

    def test_names_a_commit_git_could_not_read_and_reads_the_rest(self, repo):
        first = commit(
            repo, "a", {**item_file(A), "docs/a.md": DOC.replace("Last.", "One.")}
        )
        commit(
            repo,
            "b",
            {
                **item_file(B),
                "docs/a.md": DOC.replace("Last.", "One.").replace("x.", "y."),
            },
        )

        def refusing(root, *args):
            if args[:1] == ("diff-tree",) and args[args.index("--") - 1] == first:
                raise RuntimeError("`git diff-tree` exited: bad object")
            return run_git(root, *args)

        found = places(repo, (A, B), runner=refusing)
        assert found.places == {B: [("docs/a.md", "T")]}
        assert found.unread == [
            (A, f"{first[:9]} was not read: `git diff-tree` exited: bad object")
        ]

    def test_names_a_log_git_could_not_read_and_lists_no_place(self, repo):
        commit(repo, "a", item_file(A))

        def refusing(root, *args):
            if args[:1] == ("log",):
                raise RuntimeError("`git log` exited: bad ref")
            return run_git(root, *args)

        found = places(repo, runner=refusing)
        assert found.places == {}
        assert found.unread == [
            (None, "the commits of HEAD were not read: `git log` exited: bad ref")
        ]

    def test_lists_no_place_where_the_root_has_no_policy_root(self, repo):
        commit(repo, "a", {**item_file(A), "docs/a.md": DOC.replace("Last.", "One.")})
        assert places(repo, policy="nowhere").places == {}


test_census = census_case(TARGET)
