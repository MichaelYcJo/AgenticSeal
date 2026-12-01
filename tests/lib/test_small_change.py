"""`lib/small_change.py`, the `Small change` key's grammar and the count of
the commits after a commit, one class per function (#1725).

The grammar's cases hand `declared` the members `lib/config.py` parses a
config into. The reading's cases run `read` over a repository each case
builds and commits into (`branch`): `main`, the base, and `feature/x`
checked out ahead of it with the round record whose commit the count
starts after. The key stands in the root's `config.json` on the disk,
uncommitted, since `read` reads it from the root it is handed and counts
commits alone. `tests/skills/test_chain_check.py` runs the same reading
through the check's entry point (A11 to A17 of the work item's design).
"""

import pathlib

import pytest
from conftest import (
    census_case,
    commit_everything,
    config_json,
    git_out,
    load_lib_module,
    mark_root,
    write,
)

TARGET = "lib/small_change.py"

small = load_lib_module("small_change.py", "small_change_under_test")
# `lib/config.py` as the module under test imports it, so the members a
# case parses are of the class `declared` reads.
config = small.config

ITEM = "agentory/threads/1791999999-a-work-item"
DEFAULTS = ["**/tests/**", "**/test/**", "**/__tests__/**"]


def lines(n, word="line"):
    """N lines, each ending in a line feed."""
    return "".join(f"{word} {i}\n" for i in range(n))


def pairs_of(value):
    """The members `lib/config.py` parses a config holding `Small change`
    VALUE alone into."""
    found, refusal = config.parse_config(
        config_json(("Small change", value)), "config.json"
    )
    assert refusal is None, refusal
    return found


@pytest.fixture
def branch(tmp_path):
    """`(root, home, target)`: a repository whose `main` holds `src/a.py`,
    `src/b.py` and a marked root, and whose `feature/x`, checked out, adds
    the work item's round record at TARGET, the commit the count starts
    after. HOME is the root, holding no `config.json`."""
    d = tmp_path / "r"
    d.mkdir()
    git_out(d, "init", "-q", "-b", "main")
    git_out(d, "config", "user.email", "t@t")
    git_out(d, "config", "user.name", "t")
    # The key a case writes stays on the disk, out of every commit.
    write(d, ".git/info/exclude", "agentory/config.json\n")
    home = mark_root(d / "agentory")
    write(d, "src/a.py", lines(3))
    write(d, "src/b.py", lines(3))
    commit_everything(d, "base")
    git_out(d, "checkout", "-q", "-b", "feature/x")
    write(d, f"{ITEM}/trail/rounds/round-1.md", "# round 1\n")
    target = commit_everything(d, "round 1")
    return str(d), str(home), target


def keyed(home, value):
    """HOME's `config.json` holding the `Small change` VALUE alone."""
    with open(f"{home}/config.json", "w", encoding="utf-8") as handle:
        handle.write(config_json(("Small change", value)))


def fix_and_case(root):
    """A fix pass's commits: one line of `src/a.py` changed, a case of
    five lines added under `tests/`, and the close block in the records."""
    write(root, "src/a.py", "line 0\nline 1\nfixed\n")
    write(root, "tests/test_a.py", lines(5, "case"))
    commit_everything(root, "the fix and its case")
    write(root, f"{ITEM}/trail/rounds/round-1.md", "# round 1\n\nclosed\n")
    commit_everything(root, "the close block")


class Test_declared:
    @pytest.mark.parametrize("text", [None, "{}"])
    def test_accepts_no_file_and_no_key_as_the_defaults(self, text):
        """H2: an absent key gives 50 and the three globs, and names
        nothing."""
        pairs = None if text is None else config.parse_config(text, "c")[0]
        assert small.declared(pairs) == (small.Key(50, DEFAULTS), None, [])

    def test_accepts_each_member_left_out_as_its_default(self):
        """H2: each member may be left out, and the other is read as
        written; an empty `tests` names no test."""
        assert small.declared(pairs_of({"lines": 7})) == (
            small.Key(7, DEFAULTS),
            None,
            [],
        )
        assert small.declared(pairs_of({"tests": []})) == (
            small.Key(50, []),
            None,
            [],
        )
        assert small.declared(pairs_of({"tests": ["spec/**"]}))[0] == small.Key(
            50, ["spec/**"]
        )

    def test_accepts_a_member_the_grammar_does_not_name_and_names_it(self):
        """A14 and H2: a member of another name decides nothing and is named
        as not read."""
        key, refusal, notices = small.declared(pairs_of({"lines": 9, "line": 3}))
        assert (key, refusal) == (small.Key(9, DEFAULTS), None)
        assert notices == [small.UNKNOWN.format(name="line")]

    @pytest.mark.parametrize(
        ("value", "why"),
        [
            ("50", "its value is a JSON string, and it is an object"),
            ([50], "its value is a JSON array, and it is an object"),
            (50, "its value is a JSON number, and it is an object"),
            ({"lines": 0}, "`lines` is 0, and it is a whole number of 1 or more"),
            ({"lines": 1.5}, "`lines` is 1.5, and it is a whole number of 1 or more"),
            ({"lines": True}, "`lines` is true, and it is a whole number of 1 or more"),
            ({"lines": "50"}, '`lines` is "50", and it is a whole number of 1 or more'),
            (
                {"tests": "tests/**"},
                '`tests` is "tests/**", and it is an array of strings',
            ),
            ({"tests": {}}, "`tests` is a JSON object, and it is an array of strings"),
            (
                {"tests": [""]},
                'an entry of `tests` is "", and each is a string of one character '
                "or more",
            ),
            (
                {"tests": [1]},
                "an entry of `tests` is 1, and each is a string of one character "
                "or more",
            ),
        ],
    )
    def test_refuses_a_value_of_another_shape_than_the_grammar(self, value, why):
        """H2: a value that is not an object, or a member of another JSON
        type than its row gives, will not read, and nothing is counted. A
        number with a fraction and a boolean are not whole numbers."""
        assert small.declared(pairs_of(value)) == (
            None,
            small.UNREADABLE.format(why=why),
            [],
        )

    @pytest.mark.parametrize(
        ("text", "why"),
        [
            (
                '{"Small change": {"lines": 4, "lines": 5}}',
                "`lines` appears 2 times — one value",
            ),
            (
                '{"Small change": {"lines": 4}, "Small change": {"lines": 5}}',
                "`Small change` appears 2 times — one value",
            ),
        ],
    )
    def test_refuses_a_member_or_the_key_written_twice(self, text, why):
        """H2: a member written twice, and the key written twice, will not
        read, in the words `lib/config.py#doubled_row` gives."""
        pairs, refusal = config.parse_config(text, "c")
        assert refusal is None
        assert small.declared(pairs) == (None, small.UNREADABLE.format(why=why), [])


class Test_read:
    def test_accepts_a_fix_and_its_case_as_small_by_count(self, branch):
        """A14 under the default key: a fix pass that changes one line of a
        source file and adds a case under `tests/` beside its close block
        counts one file and two lines, and is small by count. The records
        and the test are not counted."""
        root, home, target = branch
        fix_and_case(root)
        found = small.read(root, home, ITEM, target, "main")
        assert found == small.Reading(["src/a.py"], 2, True, [], None, 50)

    def test_accepts_one_file_two_commits_change_as_one_file(self, branch):
        """H3: the count sums the lines of each commit of the tail, and a
        file two of them change is one file, so a second fix to the same
        file keeps the pass small by count. Shown by mutation: a reader
        that listed the file once per commit read two files."""
        root, home, target = branch
        fix_and_case(root)
        write(root, "src/a.py", "line 0\nline 1\nfixed again\n")
        commit_everything(root, "a second fix to the same file")
        found = small.read(root, home, ITEM, target, "main")
        assert found == small.Reading(["src/a.py"], 4, True, [], None, 50)

    def test_counts_a_test_where_tests_is_empty_or_names_another_glob(self, branch):
        """A14: where `tests` is an empty array no file is a test, so the
        same pass is two files and not small; where it names another glob,
        that glob decides, and `tests/` is counted as source."""
        root, home, target = branch
        fix_and_case(root)
        keyed(home, {"tests": []})
        found = small.read(root, home, ITEM, target, "main")
        assert (found.paths, found.lines, found.small) == (
            ["src/a.py", "tests/test_a.py"],
            7,
            False,
        )
        write(root, "spec/a_spec.py", lines(2))
        commit_everything(root, "a spec")
        keyed(home, {"tests": ["spec/**"]})
        found = small.read(root, home, ITEM, target, "main")
        assert found.paths == ["src/a.py", "tests/test_a.py"]

    def test_reads_the_bound_the_key_sets_at_each_side(self, branch):
        """A15: under a `lines` of 4, a tail of three counted lines is small
        by count and one of four is not."""
        root, home, target = branch
        keyed(home, {"lines": 4})
        write(root, "src/a.py", lines(3) + lines(3, "more"))
        commit_everything(root, "three lines")
        found = small.read(root, home, ITEM, target, "main")
        assert (found.lines, found.small, found.bound) == (3, True, 4)
        write(root, "src/a.py", lines(3) + lines(4, "more"))
        commit_everything(root, "one more")
        found = small.read(root, home, ITEM, target, "main")
        assert (found.lines, found.small) == (4, False)

    def test_reads_the_branchs_own_commits_across_a_merge_of_the_base(self, branch):
        """A16 and G12: a merge of the base inside the tail brings the
        base's commits, which change two files, and neither they nor the
        merge are counted: the reading takes the branch's own commits."""
        root, home, target = branch
        git_out(root, "checkout", "-q", "main")
        write(root, "docs/x.md", lines(40))
        write(root, "lib/y.py", lines(40))
        commit_everything(root, "the base moves")
        git_out(root, "checkout", "-q", "feature/x")
        git_out(root, "merge", "-q", "--no-ff", "-m", "merge the base", "main")
        write(root, "src/a.py", "fixed\n")
        commit_everything(root, "the fix")
        found = small.read(root, home, ITEM, target, "main")
        assert found == small.Reading(["src/a.py"], 4, True, [], None, 50)

    def test_refuses_two_counted_files_and_a_change_git_counts_no_lines_of(
        self, branch
    ):
        """H3: two counted files are not small by count however few their
        lines, and a counted file whose change git counts no lines of, as a
        binary file's, makes the tail not small and is named."""
        root, home, target = branch
        write(root, "src/a.py", "a\n")
        write(root, "src/b.py", "b\n")
        commit_everything(root, "two files")
        found = small.read(root, home, ITEM, target, "main")
        assert (found.paths, found.small, found.why) == (
            ["src/a.py", "src/b.py"],
            False,
            None,
        )
        head = git_out(root, "rev-parse", "HEAD")
        (pathlib.Path(root) / "src" / "c.bin").write_bytes(b"\0\1\2")
        commit_everything(root, "a binary file")
        found = small.read(root, home, ITEM, head, "main")
        assert (found.paths, found.small) == (["src/c.bin"], False)
        assert found.why == small.UNCOUNTED.format(path="src/c.bin")

    def test_refuses_a_key_or_a_config_that_will_not_read_with_no_count(self, branch):
        """A12 and H2: a key that will not read, and a `config.json` that
        `lib/config.py` refuses, give no count and say why, and the tail is
        not small by count."""
        root, home, target = branch
        fix_and_case(root)
        keyed(home, {"lines": 0})
        found = small.read(root, home, ITEM, target, "main")
        why = "`lines` is 0, and it is a whole number of 1 or more"
        assert found == small.Reading(
            [], 0, False, [], small.UNREADABLE.format(why=why), None
        )
        with open(f"{home}/config.json", "w", encoding="utf-8") as handle:
            handle.write('{"Small change": {},}')
        found = small.read(root, home, ITEM, target, "main")
        assert (found.small, found.paths) == (False, [])
        assert found.why.startswith("`Small change` will not read, so no line is ")
        assert "does not parse as JSON" in found.why, found.why

    def test_refuses_a_glob_git_will_not_read_with_no_count(self, branch):
        """H2: a glob git will not read as a pathspec leaves the key
        unread, and the reading says what git said."""
        root, home, target = branch
        fix_and_case(root)
        keyed(home, {"tests": ["../outside/**"]})
        found = small.read(root, home, ITEM, target, "main")
        assert (found.small, found.paths) == (False, [])
        assert found.why.startswith(
            small.UNREADABLE.format(why="git does not read the globs of `tests`")
        ), found.why
        assert "outside repository" in found.why, found.why

    def test_accepts_an_empty_tail_and_names_a_member_it_did_not_read(self, branch):
        """H3: where HEAD is the commit, no commit follows it and the tail
        is small by count; a member the grammar does not name stays in the
        reading's notices."""
        root, home, target = branch
        keyed(home, {"tests": [], "bound": 3})
        found = small.read(root, home, ITEM, target, "main")
        assert found == small.Reading(
            [], 0, True, [small.UNKNOWN.format(name="bound")], None, 50
        )


class Test_said:
    def test_accepts_the_count_and_the_bound(self):
        """H8: the sentence the check gives a refusal holds the count and
        `lines`, the noun agreeing with the count of files."""
        counted = small.Reading(["src/a.py", "src/b.py"], 9, False, [], None, 50)
        assert small.said(counted) == small.COUNTED.format(
            files=2, noun="files", lines=9, bound=50
        )
        one = small.Reading(["src/a.py"], 60, False, [], None, 50)
        assert "1 file outside" in small.said(one)

    def test_refuses_a_count_where_there_is_none_and_gives_why(self):
        """H8: where the key or git gave no count, the sentence is why, and
        no count stands in it."""
        unread = small.Reading([], 0, False, [], "why", None)
        assert small.said(unread) == "why"


test_census = census_case(TARGET)
