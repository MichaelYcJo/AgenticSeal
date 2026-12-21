"""`lib/frame_parts.py`, one class per function.

Which parts of a work item's frame files a commit changed, read from git:
the level-2 headings under which it changed a line, and no row's words
(#1873). The reader is `skills/code-review/scripts/run_path.py`, whose
`frame changed` step holds the lines in place of the commit's subject (#1852,
H3).

The cases build a repository of their own with the real git.
"""

from conftest import census_case, git, git_repo, load_lib_module, write
from test_record_history import commit

TARGET = "lib/frame_parts.py"

PARTS = load_lib_module("frame_parts.py", "frame_parts_under_test")

ITEM = "agentory/threads/1-x"
DESIGN = "frame/design.md"
GROUNDING = "frame/grounding.md"
PLAN = "frame/plan.md"
QUESTIONS = "frame/questions.md"


def design(handovers, scope="1. One thing.", scenario="S1 One"):
    """A `frame/design.md` in the template's shape: the commit line, a scope
    line, a scenarios table with SCENARIO's row and a handovers table with
    one row for each of HANDOVERS, `(id, cell)`."""
    out = ["# Design: the work", "", "The tree as read at `abc1234`.", ""]
    out += ["## Scope", "", scope, ""]
    out += ["## User scenarios & acceptance", ""]
    out += ["| Scenario | Given / When / Then | Verifiable how |", "|---|---|---|"]
    out += [f"| {scenario} | given | a case |", ""]
    out += ["## Data & interfaces", "", "| # | Handover | Read by |", "|---|---|---|"]
    out += [f"| {number} | {cell} | phase 2 |" for number, cell in handovers]
    return "\n".join(out) + "\n"


def grounding(fact="a fact"):
    """A `frame/grounding.md` in the template's shape with one fact."""
    return f"# Grounding: the work\n\n## Facts\n\n- {fact}\n"


def questions(question):
    """A `frame/questions.md` in the template's shape with one row, Q1."""
    return (
        "# Questions\n\n"
        "| # | Question | Who can answer | Options & what each implies | "
        "Default until answered | Status |\n|---|---|---|---|---|---|\n"
        f"| Q1 | {question} | a person | a or b | a | open |\n"
    )


def plan(delivers, approach="A1. One way"):
    """A `frame/plan.md` with one row of *Alternatives considered* and phase
    1, whose `Delivers` cell is DELIVERS."""
    return (
        "# Plan\n\n## Alternatives considered\n\n"
        "| Approach | Failure scenario | Verdict |\n|---|---|---|\n"
        f"| {approach} | none | chosen |\n\n## Phases\n\n"
        "| Phase | Stands on | Delivers | Verified by | Status |\n"
        "|---|---|---|---|---|\n"
        f"| 1 | nothing | {delivers} | a suite | |\n"
    )


HANDOVERS = [("H1", "The one."), ("H2", "The two."), ("H3", "The three.")]


def framed(repo, handovers=HANDOVERS):
    """A work item in REPO framed in one commit: design, grounding, plan and
    questions."""
    write(repo / ITEM, DESIGN, design(handovers))
    write(repo / ITEM, GROUNDING, grounding())
    write(repo / ITEM, PLAN, plan("The slice."))
    write(repo / ITEM, QUESTIONS, questions("Which one?"))
    return commit(repo, "docs: frame it")


def changed(repo, commit_id):
    """`(lines, why)` for the one commit COMMIT_ID of REPO's work item."""
    return PARTS.changed(str(repo), ITEM, [commit_id])[0]


class Test_changed:
    def test_accepts_the_headings_a_commit_changed_and_names_no_row(self, tmp_path):
        """S5: a fold that changes a scope line, a fact of the grounding, the
        scenario's row, the handover H3 and the question Q1, and removes
        H2, names `frame/design.md` with the three headings in the file's
        order, then `frame/grounding.md` with its one, then
        `frame/questions.md`, which holds no level-2 heading. No
        line holds a row's id or a word of a cell, and no line holds the
        commit's subject or its id. A file the commit did not change has no
        line."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        write(
            repo / ITEM,
            DESIGN,
            design(
                [("H1", "The one."), ("H3", "The three, *rewritten*.")],
                scope="1. Another thing.",
                scenario="S1 One, renamed",
            ),
        )
        write(repo / ITEM, GROUNDING, grounding("another fact"))
        write(repo / ITEM, QUESTIONS, questions("Which one now?"))
        folded = commit(repo, "docs: fold the reading")
        lines, why = changed(repo, folded)
        assert why is None
        assert lines == [
            "`frame/design.md`: `Scope`, `User scenarios & acceptance`, "
            "`Data & interfaces`",
            "`frame/grounding.md`: `Facts`",
            "`frame/questions.md`",
        ]
        assert not [line for line in lines if "fold the reading" in line]
        assert not [line for line in lines if folded[:7] in line]
        assert not [line for line in lines if "rewritten" in line or "Q1" in line]

    def test_accepts_a_commit_that_changed_the_grounding_alone(self, tmp_path):
        """S9 of #2069: a commit that changes `frame/grounding.md` alone names
        that file with the heading it changed, and no other frame file."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        write(repo / ITEM, GROUNDING, grounding("a fact, read again"))
        lines, why = changed(repo, commit(repo, "docs: the grounds"))
        assert why is None
        assert lines == ["`frame/grounding.md`: `Facts`"]

    def test_accepts_a_changed_phase_and_a_changed_row_by_the_heading_alone(
        self, tmp_path
    ):
        """S5: in the plan, a changed phase and a changed row of
        *Alternatives considered* are each named by their heading alone and
        no cell of words stands; a line changed above the file's first
        level-2 heading adds no heading, and a `## ` line inside a fence is
        no heading."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = plan("The slice, wider.", approach="A1. Another way")
        text = text.replace("# Plan\n", "# Plan, renamed\n\n```\n## Not one\n```\n")
        write(repo / ITEM, PLAN, text)
        write(repo / ITEM, DESIGN, design(HANDOVERS, scope="1. More."))
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == [
            "`frame/design.md`: `Scope`",
            "`frame/plan.md`: `Alternatives considered`, `Phases`",
        ]

    def test_refuses_a_heading_the_body_would_misread_by_leaving_it_out(self, tmp_path):
        """H3: a heading holding a tag stands in a code span, beside the
        heading the parent gave its line, and one whose code span
        `lib/closing.py#misread` still reads a closing keyword in, as one
        holding a run of two backticks, is left out of the file's line, so
        nothing the lines hold is refused by `lib/closing.py#misread`."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = design(HANDOVERS).replace("## Scope", "## Scope <details>")
        text += "\n## a `` b closes #5\n\nx\n\n## Other\n\ny\n"
        write(repo / ITEM, DESIGN, text)
        commit(repo, "docs: add")
        write(
            repo / ITEM,
            DESIGN,
            text.replace("1. One thing.", "1. Two things.").replace("\nx\n", "\nz\n"),
        )
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == ["`frame/design.md`: `Scope <details>`"]
        assert not [line for line in lines if any(PARTS.closing.misread(line))]

    def test_refuses_a_blank_line_as_naming_the_heading_above_it(self, tmp_path):
        """H3, G9: a section appended after the last line of another names
        the appended section's heading alone, though git gives the blank
        line between them as a line under the heading above; and a commit
        that changes blank lines alone, one holding spaces among them,
        gives the file's line with no heading."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = design(HANDOVERS) + "\n## Removes\n\nNothing.\n"
        write(repo / ITEM, DESIGN, text)
        lines, why = changed(repo, commit(repo, "docs: append"))
        assert why is None
        assert lines == ["`frame/design.md`: `Removes`"]
        write(repo / ITEM, DESIGN, text.replace("## Scope\n\n", "## Scope\n  \n\n"))
        lines, why = changed(repo, commit(repo, "docs: space"))
        assert why is None
        assert lines == ["`frame/design.md`"]

    def test_refuses_a_commit_whose_parent_git_does_not_show_as_not_read(
        self, tmp_path
    ):
        """S6: a root commit that holds the frame has no parent to compare
        with, so git shows no change of it, and its sentence names the
        file."""
        repo = tmp_path / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        git(repo, "config", "user.email", "t@t.example")
        git(repo, "config", "user.name", "t")
        root = framed(repo)
        lines, why = changed(repo, root)
        assert lines == []
        assert why == PARTS.NOT_DIFFED.format(path=DESIGN)

    def test_refuses_a_frame_file_that_is_no_utf8_text_as_not_read(self, tmp_path):
        """S6: a commit whose `frame/design.md` is no UTF-8 text gives no
        line and the sentence that says which file and why."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        (repo / ITEM / DESIGN).write_bytes(b"# Design\n\n\xff\xfe\n")
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert lines == []
        assert why == PARTS.NOT_TEXT.format(path=DESIGN, held="the commit")

    def test_refuses_a_commit_git_does_not_show_as_not_read(self, tmp_path):
        """S6: a commit git cannot show gives no line and the sentence that
        says so."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        lines, why = changed(repo, "0" * 40)
        assert lines == []
        assert why == PARTS.NOT_SHOWN


test_census = census_case(TARGET)
