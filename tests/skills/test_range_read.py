"""`skills/implement/scripts/range_read.py`, `agentic range`, one class per
function.

A case builds a repository of its own under its `tmp_path`, with a marked
records root and one work item, commits a base and a change, and runs the
command's `main` in that repository; the local-mode cases keep their root
under the git directory, and the case of a missing argument builds none.
Where a case holds a print against git's own, the oracle is `git diff` run
in the same repository with a context that reaches exactly the paragraph's
edges, or the bound where the paragraph or the unit reaches past it, so the
case reads where the print stops and not a spelling this file chose. The
number of lines of the bound is read from the command, `BOUND`.
"""

import os
import re
import subprocess

import pytest
from conftest import (
    ROOT,
    as_called,
    census_case,
    commit_everything,
    git,
    git_out,
    load_module,
    local_home,
    mark_root,
    write,
)

TARGET = "skills/implement/scripts/range_read.py"

RANGE = load_module(os.path.join(ROOT, *TARGET.split("/")), "range_read_under_test")

ITEM = "agentory/threads/1700000000-a-work-item"
DOC = "docs/a-document.md"

# A configuration that would put text into what `git diff` prints, or take a
# path out of it: an external diff and a textconv filter that each fail,
# colour on every command, nearby hunks joined, and every submodule ignored.
# The command switches each off, as the script's docstring states under
# "Edge cases". An oracle below asks git with `PLAIN`, the switches that bear
# on a text path's print.
HOSTILE = (
    ("diff.external", "false"),
    ("diff.hostile.textconv", "false"),
    ("color.ui", "always"),
    ("diff.interHunkContext", "20"),
    ("diff.ignoreSubmodules", "all"),
)
PLAIN = ("--no-color", "--no-ext-diff", "--no-textconv", "--inter-hunk-context=0")

# A document of three paragraphs: four lines from the file's start, eleven
# in the middle, four to the file's end.
FIRST = [f"First paragraph, line {n}." for n in range(1, 5)]
MIDDLE = [f"Middle paragraph, line {n}." for n in range(1, 12)]
LAST = [f"Last paragraph, line {n}." for n in range(1, 5)]


def document(first=FIRST, middle=MIDDLE, last=LAST, gap=""):
    """The three paragraphs, the blank line GAP between each two."""
    return "\n".join([*first, gap, *middle, gap, *last]) + "\n"


def built(tmp_path, files):
    """A repository at TMP_PATH/repo under `HOSTILE`'s configuration, with
    every path's diff driver the hostile one, a marked root and FILES
    committed as its base; the repository and the base commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "t@t.example")
    git(repo, "config", "user.name", "t")
    for key, value in HOSTILE:
        git(repo, "config", key, value)
    write(repo, ".gitattributes", "* diff=hostile\n")
    mark_root(repo / "agentory")
    write(repo, f"{ITEM}/routing.md", "# Routing\n")
    for rel, text in files.items():
        write(repo, rel, text)
    return repo, commit_everything(repo, "base")


def ran(monkeypatch, capsys, repo, item, start, out, *more):
    """`agentic range ITEM --from START --out OUT`, then MORE, run in REPO:
    the exit code, the summary it printed and what it wrote to stderr."""
    monkeypatch.chdir(repo)
    code = RANGE.main([str(item), "--from", start, "--out", str(out), *more])
    said = capsys.readouterr()
    return code, said.out, said.err


def written(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def hunks(repo, start, head, path, context):
    """What `git diff -U<CONTEXT>` prints for PATH from its first hunk on,
    each hunk header without the function line git puts after it."""
    # Unstripped, since a hunk may end on a blank line of context, `" "`.
    out = git(repo, "diff", *PLAIN, f"-U{context}", start, head, "--", path).stdout
    body = out[out.index("\n@@") + 1 :]
    return re.sub(r"(?m)^(@@ [^@]* @@).*$", r"\1", body)


def cut(printed):
    """PRINTED, `hunks`'s, with the mark of a hunk the bound cut after each
    header's closing `@@`."""
    return re.sub(r"(?m)^(@@ [^@]* @@)$", lambda found: found[1] + RANGE.CUT, printed)


def part(text, head):
    """The hunks the file prints under HEAD, one path's head line, from the
    first hunk's header up to the next line that names a path."""
    own = "\n" + text.split(head + "\n", 1)[1].split("\n==> ", 1)[0] + "\n"
    return own[own.index("\n@@ ") + 1 :]


def numbered(name, count):
    """COUNT lines of one paragraph, each naming NAME and its own number."""
    return [f"{name} line {n}." for n in range(1, count + 1)]


class Test_main:
    def test_accepts_a_prose_hunk_printed_with_its_paragraph_whole(
        self, tmp_path, monkeypatch, capsys
    ):
        """S4: one sentence changed in the middle of the eleven-line
        paragraph, which reaches nowhere near the bound, prints the
        paragraph from the blank line before it to the blank line after it,
        as `git diff -U5` prints that one hunk, and no line of the
        paragraphs around it. A print of `git diff -U3` holds
        three lines each side, and fails here. The blank lines hold a space
        and a tab, which is still blank."""
        repo, base = built(tmp_path, {DOC: document(gap=" \t")})
        changed = [*MIDDLE]
        changed[5] = "Middle paragraph, line 6, rewritten."
        write(repo, DOC, document(middle=changed, gap=" \t"))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert hunks(repo, base, head, DOC, 5) in text
        for line in FIRST + LAST:
            assert line not in text

    def test_accepts_a_hunk_at_each_edge_of_the_file_printed_to_that_edge(
        self, tmp_path, monkeypatch, capsys
    ):
        """S4 at the file's start and end: a paragraph that opens the file
        is printed from its first line, one that ends it to its last, each
        within the bound and as `git diff -U2` prints it, and the middle
        paragraph not at all."""
        repo, base = built(tmp_path, {DOC: document()})
        first, last = [*FIRST], [*LAST]
        first[1] = "First paragraph, line 2, rewritten."
        last[2] = "Last paragraph, line 3, rewritten."
        write(repo, DOC, document(first=first, last=last))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert hunks(repo, base, head, DOC, 2) in text
        for line in MIDDLE:
            assert line not in text

    def test_accepts_a_deleted_line_and_two_hunks_of_one_paragraph(
        self, tmp_path, monkeypatch, capsys
    ):
        """A line deleted from the first paragraph prints what is left of
        it whole, and the hunk of the last paragraph after it is numbered
        for the line the deletion took, each as `git diff -U2` prints them;
        two changes in one paragraph print it once, as one hunk, as
        `git diff -U3` prints the pair; and a deletion that opens the file is
        numbered from its first line, as `git diff -U2` prints it."""
        repo, base = built(tmp_path, {DOC: document()})
        last = [*LAST]
        last[2] = "Last paragraph, line 3, rewritten."
        write(repo, DOC, document(first=FIRST[:1] + FIRST[2:], last=last))
        head = commit_everything(repo, "delete")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        assert hunks(repo, base, head, DOC, 2) in written(out)
        pair = [*MIDDLE]
        pair[3] = "Middle paragraph, line 4, rewritten."
        pair[7] = "Middle paragraph, line 8, rewritten."
        write(repo, DOC, document(first=FIRST[:1] + FIRST[2:], middle=pair, last=last))
        again = commit_everything(repo, "pair")
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, head, out)
        assert code == 0, said
        text = written(out)
        assert hunks(repo, head, again, DOC, 3) in text
        assert text.count("\n@@ ") == 1
        write(repo, DOC, document(first=FIRST[2:], middle=pair, last=last))
        opened = commit_everything(repo, "delete the first line")
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, again, out)
        assert code == 0, said
        assert hunks(repo, again, opened, DOC, 2) in written(out)

    def test_accepts_a_one_line_paragraph_an_added_and_an_emptied_file(
        self, tmp_path, monkeypatch, capsys
    ):
        """A one-line paragraph prints as `git diff -U0` prints its hunk, an
        added `.md` path prints whole as `git diff` prints its one hunk, and
        a `.md` path emptied prints the hunk git gives."""
        lone = "docs/lone.md"
        repo, base = built(tmp_path, {lone: "Above.\n\nOnly line.\n\nBelow.\n"})
        write(repo, lone, "Above.\n\nOnly line, rewritten.\n\nBelow.\n")
        write(repo, DOC, document())
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert hunks(repo, base, head, lone, 0) in text
        assert hunks(repo, base, head, DOC, 3) in text
        write(repo, DOC, "")
        emptied = commit_everything(repo, "empty")
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, head, out)
        assert code == 0, said
        assert hunks(repo, head, emptied, DOC, 0) in written(out)

    def test_accepts_a_path_that_reads_as_a_pattern_as_that_path_alone(
        self, tmp_path, monkeypatch, capsys
    ):
        """A path whose name a pathspec would read as a pattern, here one
        that matches a second changed path, prints its own hunks alone."""
        pattern, other = "docs/a[1].md", "docs/a1.md"
        repo, base = built(tmp_path, {pattern: "Pattern.\n", other: "Other.\n"})
        write(repo, pattern, "Pattern, rewritten.\n")
        write(repo, other, "Other, rewritten.\n")
        commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        own = text.split(RANGE.PROSE_HEAD.format(path=pattern), 1)[1]
        own = own.split("==> ", 1)[0]
        assert "Pattern, rewritten." in own
        assert "Other" not in own

    def test_accepts_another_text_path_as_git_diff_W_prints_it(
        self, tmp_path, monkeypatch, capsys
    ):
        """A path that is not a `.md` file is printed as `git diff -W`
        prints it, its hunk header's function line among it, so a changed
        line deep in a function that stands within the bound brings the
        whole function past the blank lines its body holds on either side
        of the change. A change to a function's first line and one to its
        last, where the file ends, each bring the function whole as well."""

        def unit(body):
            return "import os\n\n\ndef unit():\n" + "\n".join(body) + "\n"

        body = [f"    step_{n} = {n}" for n in range(1, 12)]
        body[3] = body[8] = ""
        renamed, tail = "lib/renamed.py", "lib/tail.py"
        repo, base = built(
            tmp_path,
            {
                "lib/unit.py": unit(body),
                renamed: "def first():\n    one = 1\n\n    two = 2\n",
                tail: "def last():\n    three = 3\n\n    four = 4\n",
            },
        )
        body[6] = "    step_7 = 70"
        write(repo, "lib/unit.py", unit(body))
        write(repo, renamed, "def first_renamed():\n    one = 1\n\n    two = 2\n")
        write(repo, tail, "def last():\n    three = 3\n\n    four = 40\n")
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        for path in ("lib/unit.py", renamed, tail):
            whole = git(repo, "diff", *PLAIN, "-W", base, head, "--", path).stdout
            assert whole in text

    def test_accepts_two_changed_units_as_two_hunks_without_the_unit_between(
        self, tmp_path, monkeypatch, capsys
    ):
        """A line changed in the first and in the third of three functions
        of nine lines prints as two hunks, and no line of the second,
        unchanged function prints, though `HOSTILE` sets
        `diff.interHunkContext` to more than the lines between the two
        changes: where the command leaves that joining on, `git diff -W`
        gives one hunk holding all three functions. The second hunk's
        header still names the second function, as the function line git
        puts after a header, which is no line of the path printed."""
        path = "lib/three.py"

        def function(name, changed=None):
            body = [
                f"    {name}_{n} = {'changed' if n == changed else n}"
                for n in range(1, 9)
            ]
            return [f"def {name}():", *body]

        def three(changed=None):
            lines = [
                *function("first", changed),
                "",
                *function("second"),
                "",
                *function("third", changed),
            ]
            return "\n".join(lines) + "\n"

        repo, base = built(tmp_path, {path: three()})
        write(repo, path, three(changed=4))
        commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.WHOLE_HEAD.format(path=path)).splitlines()
        assert [line for line in function("second") if f" {line}" in own] == []
        assert len([line for line in own if line.startswith("@@ ")]) == 2

    def test_accepts_a_hunk_inside_a_docstring_widened_to_its_paragraph(
        self, tmp_path, monkeypatch, capsys
    ):
        """S11: a line changed in the middle of the eleven-line paragraph of
        a module's docstring, where every line opens with a letter and so
        reads to `git diff -W` as a function line, prints the paragraph,
        which stands within the bound, from the blank line before it to the
        blank line after it, as `git diff -U5` prints that one hunk.
        `git diff -W` alone prints from the paragraph's third line, and
        fails here."""
        path = "lib/module.py"

        def module(middle):
            return '"""A module.\n\n' + "\n".join(middle) + '\n\n"""\n\nimport os\n'

        repo, base = built(tmp_path, {path: module(MIDDLE)})
        changed = [*MIDDLE]
        changed[5] = "Middle paragraph, line 6, rewritten."
        write(repo, path, module(changed))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        assert hunks(repo, base, head, path, 5) in written(out)

    def test_accepts_a_hunk_in_a_long_unit_cut_at_the_bound(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A1 and A9: one line changed in the middle of a class of
        three thousand lines, which `git diff -W` prints whole and whose
        line's paragraph is its method, prints with the class's `BOUND`
        lines on either side of it, as `git diff -U<BOUND>` prints that one
        hunk, and no other line of the path. Its header carries the mark of
        a cut hunk, and the summary counts one."""
        path = "lib/big.py"

        def big(changed=None):
            lines = ["class Big:"]
            for n in range(1, 1001):
                value = "changed" if n == changed else n
                lines += [f"    def method_{n}(self):", f"        return {value!r}", ""]
            return "\n".join(lines) + "\n"

        repo, base = built(tmp_path, {path: big()})
        write(repo, path, big(changed=500))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.WHOLE_HEAD.format(path=path))
        assert own == cut(hunks(repo, base, head, path, RANGE.BOUND))
        assert RANGE.CUT_COUNT.format(bound=RANGE.BOUND, cut=1) in said.splitlines()

    def test_accepts_a_unit_within_the_bound_as_git_diff_W_prints_it(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A2: a line changed in a function whose first line stands
        `BOUND` lines above it, and whose blank lines keep its paragraph
        short, prints as `git diff -W` prints it, its function line among
        it, and its header carries no mark."""
        path = "lib/unit.py"

        def unit(changed=None):
            body = [
                f"    step_{n} = {'changed' if n == changed else n}"
                for n in range(1, RANGE.BOUND + 10)
            ]
            body[5] = body[RANGE.BOUND + 3] = ""
            return "import os\n\n\ndef unit():\n" + "\n".join(body) + "\n"

        repo, base = built(tmp_path, {path: unit()})
        write(repo, path, unit(changed=RANGE.BOUND))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert git(repo, "diff", *PLAIN, "-W", base, head, "--", path).stdout in text
        assert RANGE.CUT not in part(text, RANGE.WHOLE_HEAD.format(path=path))
        assert RANGE.CUT_COUNT.format(bound=RANGE.BOUND, cut=0) in said.splitlines()

    def test_accepts_a_unit_the_bound_spans_exactly_in_a_longer_paragraph_as_cut(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A1 at its edge: a function whose first line stands `BOUND`
        lines above the changed line and whose last stands `BOUND` lines
        below it, between two one-line functions with no blank line around
        them, prints as `git diff -U<BOUND>` prints it, under the mark: the
        hunk spans the unit `git diff -W` gives exactly, and the bound still
        kept out the paragraph's line on either side of it."""
        path = "lib/packed.py"

        def packed(changed=None):
            body = [
                f"    step_{n} = {'changed' if n == changed else n}"
                for n in range(1, 2 * RANGE.BOUND + 1)
            ]
            lines = ["def before(): return 1", "def unit():", *body]
            return "\n".join([*lines, "def after(): return 2"]) + "\n"

        repo, base = built(tmp_path, {path: packed()})
        write(repo, path, packed(changed=RANGE.BOUND))
        head = commit_everything(repo, "change")
        unit = git(repo, "diff", *PLAIN, "-W", base, head, "--", path).stdout
        # The unit git gives is the function, from its first line to its
        # last, `BOUND` lines on either side of the changed line.
        assert f"\n@@ -2,{2 * RANGE.BOUND + 1} +2,{2 * RANGE.BOUND + 1} @@" in unit
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.WHOLE_HEAD.format(path=path))
        assert own == cut(hunks(repo, base, head, path, RANGE.BOUND))

    @pytest.mark.parametrize(
        "above, below",
        [(0, 0), (1, 0), (0, 1)],
        ids=["to-the-bound", "one-line-more-above", "one-line-more-below"],
    )
    def test_accepts_a_paragraph_to_the_bound_and_cuts_one_line_more(
        self, tmp_path, monkeypatch, capsys, above, below
    ):
        """Design A3: a sentence changed in a paragraph that reaches exactly
        `BOUND` lines above and below it prints the paragraph whole, as
        `git diff -U<BOUND>` prints that one hunk, with no mark. Where the
        paragraph reaches one line more on either side, that line does not
        print and the header carries the mark."""
        before = numbered("Above", RANGE.BOUND + above)
        after = numbered("Below", RANGE.BOUND + below)

        def doc(line):
            return "\n".join(["Opening.", "", *before, line, *after, "", "End."]) + "\n"

        repo, base = built(tmp_path, {DOC: doc("The sentence.")})
        write(repo, DOC, doc("The sentence, rewritten."))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        oracle = hunks(repo, base, head, DOC, RANGE.BOUND)
        own = part(written(out), RANGE.PROSE_HEAD.format(path=DOC))
        assert own == (cut(oracle) if above or below else oracle)

    def test_accepts_a_paragraph_with_no_blank_line_cut_at_the_bound(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A4: a `.md` table, and a path that is not `.md` and holds no
        line git takes as a unit's first, each with no blank line, print a
        line changed in their middle with `BOUND` lines on either side, as
        `git diff -U<BOUND>` prints it, under the mark."""
        count = 3 * RANGE.BOUND
        table, values = "docs/table.md", "data/values.txt"
        rows = [f"| {n} | a row |" for n in range(1, count + 1)]
        numbers = [f"{n} a value" for n in range(1, count + 1)]
        repo, base = built(
            tmp_path,
            {table: "\n".join(rows) + "\n", values: "\n".join(numbers) + "\n"},
        )
        rows[count // 2] = "| changed | a row |"
        numbers[count // 2] = "0 a changed value"
        write(repo, table, "\n".join(rows) + "\n")
        write(repo, values, "\n".join(numbers) + "\n")
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        for path, line in ((table, RANGE.PROSE_HEAD), (values, RANGE.WHOLE_HEAD)):
            own = part(text, line.format(path=path))
            assert own == cut(hunks(repo, base, head, path, RANGE.BOUND)), path

    def test_accepts_every_added_line_past_the_bound_and_an_added_path_whole(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A5: a hunk that adds more lines than `BOUND` inside a long
        paragraph prints each line it adds, with `BOUND` lines of the
        paragraph on either side, under the mark, as `git diff -U<BOUND>`
        prints it. A path the range adds prints whole with no mark."""
        kept = numbered("Kept", 3 * RANGE.BOUND)
        added, new = numbered("Added", 2 * RANGE.BOUND + 3), "docs/new.md"
        repo, base = built(tmp_path, {DOC: "\n".join(kept) + "\n"})
        middle = len(kept) // 2
        write(repo, DOC, "\n".join(kept[:middle] + added + kept[middle:]) + "\n")
        write(repo, new, "\n".join(numbered("New", 3 * RANGE.BOUND)) + "\n")
        head = commit_everything(repo, "add")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        own = part(text, RANGE.PROSE_HEAD.format(path=DOC))
        assert own == cut(hunks(repo, base, head, DOC, RANGE.BOUND))
        whole = part(text, RANGE.PROSE_HEAD.format(path=new))
        assert whole == hunks(repo, base, head, new, 3)

    def test_accepts_a_hunk_that_only_deletes_cut_at_the_bound_of_its_line(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A6: three lines deleted from a paragraph that reaches far
        past `BOUND` on either side each print, and the lines of HEAD print
        from `BOUND` lines above the line before the deletion to `BOUND`
        lines below it, under a header that numbers them and carries the
        mark."""
        bound = RANGE.BOUND
        kept = numbered("Kept", 4 * bound)
        # HEAD's line `gone` is the line before the deletion.
        gone = 2 * bound
        repo, base = built(tmp_path, {DOC: "\n".join(kept) + "\n"})
        left = kept[:gone] + kept[gone + 3 :]
        write(repo, DOC, "\n".join(left) + "\n")
        commit_everything(repo, "delete")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.PROSE_HEAD.format(path=DOC)).splitlines()
        first = gone - bound
        assert (
            own[0]
            == f"@@ -{first},{2 * bound + 4} +{first},{2 * bound + 1} @@{RANGE.CUT}"
        )
        assert [line[1:] for line in own if line[:1] == "-"] == kept[gone : gone + 3]
        shown = [line[1:] for line in own if line[:1] == " "]
        assert shown == left[first - 1 : gone + bound]

    def test_accepts_cut_hunks_that_meet_as_one_and_others_apart(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A7: in a paragraph far longer than `BOUND`, two lines
        changed `BOUND` and ten lines apart, whose cut spans meet, print as
        one hunk, and a third far below prints as a hunk of its own, each
        under the mark, as `git diff -U<BOUND>` prints them."""
        bound = RANGE.BOUND
        kept = numbered("Kept", 8 * bound)
        repo, base = built(tmp_path, {DOC: "\n".join(kept) + "\n"})
        changed = [*kept]
        for at in (2 * bound, 3 * bound + 10, 6 * bound):
            changed[at] += " Rewritten."
        write(repo, DOC, "\n".join(changed) + "\n")
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.PROSE_HEAD.format(path=DOC))
        assert own == cut(hunks(repo, base, head, DOC, bound))
        assert own.count(RANGE.CUT + "\n") == 2
        assert RANGE.CUT_COUNT.format(bound=bound, cut=2) in said.splitlines()

    def test_accepts_a_joined_hunk_as_cut_where_the_hunk_joined_in_reaches_past(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A7 and *Data & interfaces* H1: two lines changed in a short
        function, the first in a paragraph that ends inside it and the
        second in a paragraph that runs on, with no blank line, through the
        long function after it, print as one hunk, as `git diff -U<BOUND>`
        prints them, under the mark. The first line's paragraph and unit
        fit within `BOUND`, so the mark stands for the bound keeping out
        lines of the second's paragraph."""
        path = "lib/pair.py"

        def pair(changed=False):
            first = [f"    a_{n} = {n}" for n in range(1, 11)]
            last = [f"    c_{n} = {n}" for n in range(1, 8)]
            if changed:
                first[4], last[3] = "    a_5 = 'changed'", "    c_4 = 'changed'"
            after = [f"    g_{n} = {n}" for n in range(1, 5 * RANGE.BOUND)]
            lines = ["def f():", "", *first, "", *last, "def g():", *after]
            return "\n".join(lines) + "\n"

        repo, base = built(tmp_path, {path: pair()})
        write(repo, path, pair(changed=True))
        head = commit_everything(repo, "change")
        unit = git(repo, "diff", *PLAIN, "-W", base, head, "--", path).stdout
        # The unit git gives is the short function alone, which holds both
        # changed lines.
        assert re.findall(r"(?m)^@@ [^@]* @@", unit) == ["@@ -1,20 +1,20 @@"]
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        own = part(written(out), RANGE.WHOLE_HEAD.format(path=path))
        assert own == cut(hunks(repo, base, head, path, RANGE.BOUND))
        assert own.count("\n@@ ") == 0

    def test_accepts_the_bound_named_on_the_second_line_and_in_the_summary(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A8 and A9: over a range that changes no text path, the
        file's second line names the bound, and the summary names it with
        no hunk cut at it."""
        repo, base = built(tmp_path, {})
        (repo / "image.bin").write_bytes(b"\x00\x01\x02binary")
        commit_everything(repo, "binary")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        second = written(out).split("\n")[1]
        assert second == RANGE.BOUND_LINE.format(bound=RANGE.BOUND)
        assert f" {RANGE.BOUND} lines" in second
        assert RANGE.CUT_COUNT.format(bound=RANGE.BOUND, cut=0) in said.splitlines()

    def test_accepts_a_keep_file_of_the_work_item_at_its_own_lines(
        self, tmp_path, monkeypatch, capsys
    ):
        """A keep file holds no blank line, so widened to its paragraph a
        hunk of it would print the file up to the bound on either side. A
        line changed in the middle of the work item's `frame/keep-2.txt`,
        and one in its
        `frame/keep-2-paths.txt`, each print under the keep file's head line
        as `git diff -U0` prints the hunk, the function line after its
        header left out, and no other line of the file. Another work item's
        keep file, its directory's name as long as this one's, and a file of
        this work item whose name holds no phase's number, are other text
        paths, and print widened."""
        lines = [f"docs/file-{n}.md:a kept line {n}" for n in range(1, 41)]
        keep, paths = f"{ITEM}/frame/keep-2.txt", f"{ITEM}/frame/keep-2-paths.txt"
        other = "agentory/threads/1700000001-b-work-item/frame/keep-1.txt"
        unnumbered = f"{ITEM}/frame/keep-notes.txt"
        repo, base = built(
            tmp_path,
            {
                keep: "\n".join(lines) + "\n",
                paths: "\n".join(lines[:20]) + "\n",
                other: "\n".join(lines) + "\n",
                unnumbered: "\n".join(lines) + "\n",
            },
        )
        changed = [*lines]
        changed[19] = "docs/file-20.md:a kept line 20, rewritten"
        write(repo, keep, "\n".join(changed) + "\n")
        write(repo, paths, "\n".join(changed[:20]) + "\n")
        write(repo, other, "\n".join(changed) + "\n")
        write(repo, unnumbered, "\n".join(changed) + "\n")
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        for path in (keep, paths):
            body = text.split(f"==> {path}: ", 1)[1].split("\n", 1)[1]
            own = ("\n" + body).split("\n==> ", 1)[0][1:] + "\n"
            for line in lines[:19] + lines[20:]:
                assert line + "\n" not in own
            assert f"==> {path}: keep file, each hunk at its own lines <==\n" in text
            assert own.endswith(hunks(repo, base, head, path, 0))
        for path in (other, unnumbered):
            whole = text.split(RANGE.WHOLE_HEAD.format(path=path), 1)[1]
            assert lines[0] in whole.split("\n==> ", 1)[0]

    def test_accepts_the_records_whole_at_head_and_names_each_absent(
        self, tmp_path, monkeypatch, capsys
    ):
        """S5: over a range that changes no record, the file still holds
        `routing.md`, the three frame files and `changelog.md` whole as HEAD
        has them, each under the line naming it, and names `gaps.md`, which
        HEAD does not hold, in the file and in the summary."""
        records = {
            "frame/design.md": "# Design\n\nA design.\n\n## Scope\n\nIn.\n",
            "frame/plan.md": "# Plan\n\n| Phase | Status |\n|---|---|\n| 1 | |\n",
            "frame/questions.md": "# Questions\n\nNone.\n",
            "changelog.md": "### Fixed\n\n- A fix.\n",
        }
        repo, base = built(
            tmp_path, {f"{ITEM}/{name}": text for name, text in records.items()}
        )
        records["routing.md"] = "# Routing\n"
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        for name, record in records.items():
            assert RANGE.RECORD.format(path=f"{ITEM}/{name}") + "\n" + record in text
        assert RANGE.ABSENT.format(path=f"{ITEM}/gaps.md") in text
        assert f"{ITEM}/gaps.md" in said

    def test_accepts_a_local_root_reading_the_records_on_disk(
        self, tmp_path, monkeypatch, capsys
    ):
        """In local mode the records stand under the git directory, where
        HEAD holds none, so the file reads them on disk and says so on the
        line naming each, or names one that is not there. A record whose
        lines end in CRLF on disk, as a text-mode write leaves them on
        Windows, prints each line ended by LF alone, as a record git holds
        prints. A path the range changes prints as another text path, since
        no keep file of a work item under a local root stands in the
        tree."""
        repo = tmp_path / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        git(repo, "config", "user.email", "t@t.example")
        git(repo, "config", "user.name", "t")
        write(repo, "f.txt", "one\n")
        base = commit_everything(repo, "base")
        write(repo, "f.txt", "two\n")
        commit_everything(repo, "change")
        item = local_home(repo) / "threads" / "1700000000-a-work-item"
        item.mkdir(parents=True)
        (item / "routing.md").write_bytes(b"# Routing, local\r\nSecond line.\r\n")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, item, base, out)
        assert code == 0, said
        text = written(out)
        assert RANGE.WHOLE_HEAD.format(path="f.txt") + "\n" in text
        name = os.path.relpath(item / "routing.md", repo).replace(os.sep, "/")
        record = "\n# Routing, local\nSecond line.\n"
        assert RANGE.ON_DISK.format(path=name) + record in text
        gaps = os.path.relpath(item / "gaps.md", repo).replace(os.sep, "/")
        assert RANGE.ABSENT_ON_DISK.format(path=gaps) in text
        assert RANGE.NOT_PRINTED.format(path=gaps, why="absent") in said

    def test_accepts_with_fix_pass_a_frame_files_hunk_and_two_records_whole(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A1: over a range that changes one sentence of
        `frame/design.md` and no other record, `--fix-pass` prints the
        design's hunk with its paragraph, `gaps.md` and `changelog.md` whole
        as HEAD has them, and no whole text of `routing.md` or of a frame
        file: the design's other paragraph, the plan and the questions
        print nowhere. Each of those four is named as not printed whole, in
        the file and in the summary."""
        records = {
            "frame/design.md": "# Design\n\nThe paragraph that changes.\n"
            "A sentence to change.\n\nAn unchanged paragraph of the design.\n",
            "frame/plan.md": "# Plan\n\nA line of the plan.\n",
            "frame/questions.md": "# Questions\n\nA line of the questions.\n",
            "gaps.md": "# Closing memo\n\nA line of the memo.\n",
            "changelog.md": "### Fixed\n\n- A line of the changelog.\n",
        }
        repo, base = built(
            tmp_path, {f"{ITEM}/{name}": text for name, text in records.items()}
        )
        design = f"{ITEM}/frame/design.md"
        write(repo, design, records["frame/design.md"].replace("to change", "changed"))
        commit_everything(repo, "change the design")
        out = tmp_path / "read.txt"
        code, said, _err = ran(
            monkeypatch, capsys, repo, repo / ITEM, base, out, "--fix-pass"
        )
        assert code == 0, said
        text = written(out)
        own = part(text, RANGE.PROSE_HEAD.format(path=design))
        assert "The paragraph that changes." in own
        assert "+A sentence changed." in own
        for name in ("gaps.md", "changelog.md"):
            record = RANGE.RECORD.format(path=f"{ITEM}/{name}") + "\n" + records[name]
            assert record in text
        for gone in ("An unchanged", "line of the plan", "line of the questions"):
            assert gone not in text
        four = ("routing.md", "frame/design.md", "frame/plan.md", "frame/questions.md")
        for name in four:
            assert RANGE.RECORD.format(path=f"{ITEM}/{name}") not in text
            assert RANGE.BY_HUNKS.format(path=f"{ITEM}/{name}") in text
            assert RANGE.NOT_WHOLE.format(path=f"{ITEM}/{name}") in said.splitlines()

    def test_accepts_with_fix_pass_an_absent_record_named_as_absent(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A4: where HEAD holds neither `gaps.md` nor `changelog.md`,
        `--fix-pass` names each as absent, in the file and in the summary,
        as the command does without the flag."""
        repo, base = built(tmp_path, {DOC: document()})
        write(repo, DOC, document(last=LAST[:3]))
        commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(
            monkeypatch, capsys, repo, repo / ITEM, base, out, "--fix-pass"
        )
        assert code == 0, said
        text = written(out)
        for name in ("gaps.md", "changelog.md"):
            path = f"{ITEM}/{name}"
            assert RANGE.ABSENT.format(path=path) in text
            assert RANGE.NOT_PRINTED.format(path=path, why="absent") in said

    def test_accepts_with_fix_pass_a_local_root_reading_two_records_on_disk(
        self, tmp_path, monkeypatch, capsys
    ):
        """Design A5: under a root in the git directory, `--fix-pass` reads
        `gaps.md` on disk and prints it whole, names `changelog.md` as not
        on disk, and names `routing.md`, which stands on disk, as not
        printed whole, its text in the file nowhere."""
        repo = tmp_path / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        git(repo, "config", "user.email", "t@t.example")
        git(repo, "config", "user.name", "t")
        write(repo, "f.txt", "one\n")
        base = commit_everything(repo, "base")
        write(repo, "f.txt", "two\n")
        commit_everything(repo, "change")
        item = local_home(repo) / "threads" / "1700000000-a-work-item"
        item.mkdir(parents=True)
        (item / "routing.md").write_bytes(b"# Routing, local\n")
        (item / "gaps.md").write_bytes(b"# Closing memo, local\n")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, item, base, out, "--fix-pass")
        assert code == 0, said
        text = written(out)

        def shown(name):
            return os.path.relpath(item / name, repo).replace(os.sep, "/")

        memo = RANGE.ON_DISK.format(path=shown("gaps.md")) + "\n# Closing memo, local\n"
        assert memo in text
        assert RANGE.ABSENT_ON_DISK.format(path=shown("changelog.md")) in text
        assert "Routing, local" not in text
        assert RANGE.BY_HUNKS.format(path=shown("routing.md")) in text
        assert RANGE.NOT_WHOLE.format(path=shown("routing.md")) in said.splitlines()

    @pytest.mark.parametrize("more", [(), ("--fix-pass",)], ids=["phase", "fix-pass"])
    def test_accepts_the_bytes_of_the_file_and_of_its_two_parts_in_the_summary(
        self, tmp_path, monkeypatch, capsys, more
    ):
        """Design A3: with the flag and without it, the summary names the
        bytes of the file, of its hunks, from its third line to the line
        before the first record's, and of its records, from that line to its
        end, each as the file on disk holds them. The hunks and a record
        hold a character UTF-8 writes in two bytes, so a count of characters
        fails here."""
        repo, base = built(
            tmp_path,
            {DOC: document(), f"{ITEM}/gaps.md": "# Closing memo\n\nCafé.\n"},
        )
        write(repo, DOC, document(last=["Last paragraph, résumé.", *LAST[1:]]))
        commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out, *more)
        assert code == 0, said
        data = out.read_bytes()
        assert len(data) != len(data.decode("utf-8"))
        opening = data.index(b"\n", data.index(b"\n") + 1) + 1
        records = data.index(f"\n==> {ITEM}/routing.md: ".encode()) + 1
        size = RANGE.SIZE.format(
            total=len(data), hunks=records - opening, records=len(data) - records
        )
        assert size in said.splitlines()

    def test_accepts_a_binary_path_by_name_and_does_not_print_it(
        self, tmp_path, monkeypatch, capsys
    ):
        """S6: a binary path is named in the file and in the summary, and
        git's line on it is not printed."""
        repo, base = built(tmp_path, {})
        (repo / "image.bin").write_bytes(b"\x00\x01\x02binary")
        commit_everything(repo, "binary")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert RANGE.BINARY.format(path="image.bin") in text
        assert "Binary files" not in text
        assert RANGE.NOT_PRINTED.format(path="image.bin", why="binary") in said

    @pytest.mark.parametrize(
        "before, after, header, why",
        [
            (None, "link", RANGE.SUBMODULE, "submodule"),
            ("link", "moved", RANGE.SUBMODULE, "submodule"),
            ("file", "link", RANGE.SUBMODULE, "submodule"),
            ("link", "file", RANGE.SUBMODULE, "submodule"),
            ("link", None, RANGE.DELETED, "deleted"),
        ],
        ids=["added", "moved", "in-place-of-a-file", "a-file-in-its-place", "deleted"],
    )
    def test_accepts_a_submodule_by_name_and_does_not_print_it(
        self, tmp_path, monkeypatch, capsys, before, after, header, why
    ):
        """S6 and *Scope* item 11: a path whose entry holds a submodule's
        commit before the range, after it or both is named in the file and
        in the summary, none of git's lines on it is printed, and the read
        goes on past it to the records. A submodule the range deletes is
        named as deleted. The configuration and a `.gitmodules` entry each
        tell git to ignore the submodule, and the path is named all the
        same."""
        commits = {"link": "1" * 40, "moved": "2" * 40}

        def put(state):
            """SUB in the index as STATE: a gitlink to a commit that need not
            exist, since no command of the range reads it, or a file."""
            git(repo, "rm", "-q", "--cached", "--ignore-unmatch", "sub")
            if (repo / "sub").exists():
                (repo / "sub").unlink()
            if state == "file":
                write(repo, "sub", "A file.\n")
                git(repo, "add", "sub")
            elif state:
                entry = f"{RANGE.GITLINK},{commits[state]},sub"
                git(repo, "update-index", "--add", "--cacheinfo", entry)

        # git leaves out a submodule this entry ignores, whatever `-c` says.
        gitmodules = '[submodule "sub"]\n\tpath = sub\n\turl = ./sub\n\tignore = all\n'
        repo, start = built(tmp_path, {".gitmodules": gitmodules})
        # git 2.39.3's `commit` reads the ignored gitlink as no change and
        # refuses, so each commit writes the index as it stands.
        if before:
            put(before)
            git(repo, "commit", "-q", "--allow-empty", "-m", "before")
            start = git_out(repo, "rev-parse", "HEAD").strip()
        put(after)
        git(repo, "commit", "-q", "--allow-empty", "-m", "after")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, start, out)
        assert code == 0, said
        text = written(out)
        assert header.format(path="sub") in text
        # A submodule is not called binary, a word its reader acts on.
        assert RANGE.BINARY.format(path="sub") not in text
        assert "Subproject commit" not in text
        assert "A file." not in text
        assert RANGE.RECORD.format(path=f"{ITEM}/routing.md") in text
        assert RANGE.NOT_PRINTED.format(path="sub", why=why) in said

    def test_accepts_a_renamed_path_as_one_deleted_and_one_added(
        self, tmp_path, monkeypatch, capsys
    ):
        """A rename is the old path named as deleted and the new one printed
        whole, as git reads a rename with `--no-renames`."""
        repo, base = built(tmp_path, {"docs/old.md": "Moved.\n"})
        git(repo, "mv", "docs/old.md", "docs/new.md")
        head = commit_everything(repo, "rename")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert RANGE.DELETED.format(path="docs/old.md") in text
        assert hunks(repo, base, head, "docs/new.md", 3) in text

    def test_accepts_a_deleted_path_by_name_and_does_not_print_it(
        self, tmp_path, monkeypatch, capsys
    ):
        """S6: a path the range deletes is named in the file and in the
        summary, and none of its lines is printed."""
        repo, base = built(tmp_path, {DOC: document()})
        git(repo, "rm", "-q", DOC)
        commit_everything(repo, "delete")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert RANGE.DELETED.format(path=DOC) in text
        assert MIDDLE[0] not in text
        assert RANGE.NOT_PRINTED.format(path=DOC, why="deleted") in said

    def test_accepts_an_uncommitted_change_named_as_not_read(
        self, tmp_path, monkeypatch, capsys
    ):
        """S6: a tracked path with an uncommitted change is named as not
        read in the summary, and the file holds HEAD's text of it. A rename
        staged and not committed names both paths, and an untracked file
        is not named."""
        repo, base = built(tmp_path, {"docs/old.md": "Old.\n"})
        write(repo, f"{ITEM}/routing.md", "# Routing, edited and not committed\n")
        git(repo, "mv", "docs/old.md", "docs/new.md")
        write(repo, "untracked.txt", "untracked\n")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        text = written(out)
        assert "not committed" not in text
        assert "# Routing\n" in text
        for path in (f"{ITEM}/routing.md", "docs/old.md", "docs/new.md"):
            assert RANGE.NOT_READ.format(path=path) in said
        assert "untracked.txt" not in said

    def test_accepts_an_uncommitted_submodule_named_as_not_read(
        self, tmp_path, monkeypatch, capsys
    ):
        """A submodule whose checkout moved to a commit the index does not
        hold is named as not read, where the configuration and a
        `.gitmodules` entry each tell git to ignore the submodule."""
        gitmodules = '[submodule "sub"]\n\tpath = sub\n\turl = ./sub\n\tignore = all\n'
        repo, base = built(tmp_path, {".gitmodules": gitmodules})

        def commit(where, message):
            """An empty commit in WHERE, which writes the index as it stands:
            git 2.39.3's `commit` reads an ignored gitlink as no change and
            refuses without `--allow-empty`."""
            ident = ("-c", "user.name=t", "-c", "user.email=t@t.example")
            git(where, *ident, "commit", "-q", "--allow-empty", "-m", message)

        sub = repo / "sub"
        sub.mkdir()
        git(sub, "init", "-q")
        commit(sub, "first")
        git(repo, "add", "sub")
        commit(repo, "a submodule")
        commit(sub, "second")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 0, said
        assert RANGE.NOT_READ.format(path="sub") in said

    def test_accepts_the_range_line_first_and_counts_the_lines_written(
        self, tmp_path, monkeypatch, capsys
    ):
        """The file opens with the range as two full hashes, and the
        summary gives the range, the file's path and how many lines it
        wrote."""
        repo, base = built(tmp_path, {DOC: document()})
        write(repo, DOC, document(last=LAST[:3]))
        head = commit_everything(repo, "change")
        out = tmp_path / "read.txt"
        code, said, _err = ran(monkeypatch, capsys, repo, repo / ITEM, "HEAD~1", out)
        assert code == 0, said
        text = written(out)
        assert text.split("\n", 1)[0] == f"range: {base}..{head}"
        assert f"agentic range: {base}..{head}" in said
        assert RANGE.WROTE.format(out=out, lines=text.count("\n")) in said

    @pytest.mark.parametrize(
        "start, why",
        [
            ("no-such-commit", "does not resolve"),
            ("aside", "is not an ancestor of HEAD"),
        ],
    )
    def test_refuses_a_commit_that_does_not_start_the_range(
        self, tmp_path, monkeypatch, capsys, start, why
    ):
        """S6: a `--from` that names no commit, or one HEAD does not
        descend from, ends at exit 2 with the reason and writes no file."""
        repo, _base = built(tmp_path, {})
        git(repo, "checkout", "-q", "-b", "aside")
        write(repo, "aside.txt", "aside\n")
        commit_everything(repo, "aside")
        git(repo, "checkout", "-q", "-")
        write(repo, "main.txt", "main\n")
        commit_everything(repo, "main")
        out = tmp_path / "read.txt"
        code, _said, err = ran(monkeypatch, capsys, repo, repo / ITEM, start, out)
        assert code == 2
        assert why in err
        assert not out.exists()

    @pytest.mark.parametrize("where", ["docs", "agentory", "agentory/threads"])
    def test_refuses_a_directory_that_is_no_work_items(
        self, tmp_path, monkeypatch, capsys, where
    ):
        """S6: a directory that is not one directly under the marked root's
        work items ends at exit 2 and writes no file."""
        repo, base = built(tmp_path, {"docs/a.md": "A.\n"})
        out = tmp_path / "read.txt"
        code, _said, err = ran(monkeypatch, capsys, repo, repo / where, base, out)
        assert code == 2
        assert "is not a work item's directory" in err
        assert not out.exists()

    def test_refuses_a_git_older_than_the_floor_before_its_first_read(
        self, tmp_path, monkeypatch, capsys
    ):
        """#1642, design S7. Where `git version` prints a version older than
        `lib/gitcmd.py#OLDEST`, the command prints `older`'s line, ends at
        exit 2, writes no file and starts no other git command, `rev-parse`
        among them. Seen red with the ask taken out of `_read`, and with it
        moved after `_work_item`, which starts `rev-parse`."""
        repo, base = built(tmp_path, {DOC: document()})
        real, started = subprocess.run, []

        def run(argv, *args, **kwargs):
            started.append(as_called(argv))
            if started[-1][-1:] == ["version"]:
                return subprocess.CompletedProcess(argv, 0, "git version 2.29.3\n", "")
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        out = tmp_path / "read.txt"
        code, said, err = ran(monkeypatch, capsys, repo, repo / ITEM, base, out)
        assert code == 2, said
        assert err == (
            "agentic range: git 2.29.3 answers here, and the plugin's scripts need "
            "git 2.30 or newer\n"
        )
        assert said == ""
        assert not out.exists()
        assert [argv[-1] for argv in started] == ["version"], started

    def test_refuses_a_missing_argument_at_exit_2(self, tmp_path, monkeypatch):
        """An argument left out ends at exit 2 before anything is read."""
        monkeypatch.chdir(tmp_path)
        with pytest.raises(SystemExit) as caught:
            RANGE.main([str(tmp_path), "--out", str(tmp_path / "read.txt")])
        assert caught.value.code == 2
        assert not (tmp_path / "read.txt").exists()


test_census = census_case(TARGET)
