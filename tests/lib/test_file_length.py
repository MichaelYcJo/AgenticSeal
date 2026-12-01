"""`lib/file_length.py`, the `File length` key's grammar and its reading,
one class per function (#1727).

The grammar's cases hand `declared` the members `lib/config.py` parses a
config into. The reading's cases run `read` over one history built once for
the module by one `git fast-import` (`history`): `main`, the base, and
`feature/x` ahead of it, never checked out, since `read` reads HEAD's tree
through git and the key from the root it is handed. Each case writes its
own root, so the history is never copied.
"""

import pathlib
import subprocess

import pytest
from conftest import census_case, config_json, load_lib_module, mark_root

TARGET = "lib/file_length.py"

length = load_lib_module("file_length.py", "file_length_under_test")
# `lib/config.py` as the module under test imports it, so the members a
# case parses are of the class `declared` reads.
config = length.config

LIMIT = 4
GUIDE = 3
PATHS = ["src/**", "tests/*.py"]
LISTED = "src/listed.py"
REASON = "a table generated from the schema"


def lines(n):
    """N lines, each ending in a line feed."""
    return "".join(f"line {i}\n" for i in range(n))


# The base's files: what `feature/x` grew, shrank or left alone is read
# against them.
BASE = {
    "f.txt": "one\n",
    "src/grew.py": lines(2),
    "src/shrank.py": lines(8),
    "src/same.py": lines(5),
    "src/under.py": lines(1),
    LISTED: lines(2),
    "src/was_link.py": ("link", "f.txt"),
}

# HEAD's files over the base's. Past the limit of 4: `grew`, `same` and
# `shrank` inside `src/**`, `listed` (named in `exceptions`) and `tests/top.py`
# inside `tests/*.py`; `docs/outside.py` and `tests/deep/below.py` stand
# outside both globs. A link, a submodule entry, an empty file, a last line
# with no line feed and a binary file are A14's kinds.
HEAD = {
    "src/grew.py": lines(5),
    "src/added.py": lines(4),
    "src/shrank.py": lines(6),
    "src/under.py": lines(3),
    LISTED: lines(5),
    "src/was_link.py": lines(4),
    "src/link.py": ("link", "../" + "x/" * 40),
    "src/sub": ("gitlink", "1" * 40),
    "src/empty.py": "",
    "src/nolf.py": "a\nb\nc\nd",
    "src/binary.bin": b"\x00\x01\n\xff\r\n\r",
    "docs/outside.py": lines(10),
    "tests/top.py": lines(7),
    "tests/deep/below.py": lines(9),
}

# What HEAD counts under `PATHS`, in git's order.
COUNTED = [
    ("src/added.py", 4),
    ("src/binary.bin", 3),
    ("src/empty.py", 0),
    ("src/grew.py", 5),
    (LISTED, 5),
    ("src/nolf.py", 4),
    ("src/same.py", 5),
    ("src/shrank.py", 6),
    ("src/under.py", 3),
    ("src/was_link.py", 4),
    ("tests/top.py", 7),
]


def history(d):
    """D made a repository holding `main` with BASE and `feature/x` with
    HEAD over it, HEAD naming `feature/x`, written by one `git
    fast-import` and checked out nowhere; the base's commit id."""
    d.mkdir(parents=True)
    subprocess.run(
        ["git", "-C", str(d), "init", "-q", "-b", "feature/x"],
        check=True,
        capture_output=True,
    )

    def blob(data):
        data = data.encode("utf-8") if isinstance(data, str) else data
        return b"data %d\n%s\n" % (len(data), data)

    def entry(path, value):
        if isinstance(value, tuple) and value[0] == "gitlink":
            return b"M 160000 %s %s\n" % (value[1].encode(), path.encode())
        if isinstance(value, tuple):
            return b"M 120000 inline %s\n" % path.encode() + blob(value[1])
        return b"M 100644 inline %s\n" % path.encode() + blob(value)

    stream = []
    for n, (ref, files) in enumerate((("main", BASE), ("feature/x", HEAD)), 1):
        who = f"t <t@t> {1700000000 + n} +0000\n".encode()
        stream.append(b"commit refs/heads/%s\nmark :%d\n" % (ref.encode(), n))
        stream.append(b"author " + who + b"committer " + who + blob(f"commit {n}"))
        if n == 2:
            stream.append(b"from :1\n")
        stream.extend(entry(path, value) for path, value in files.items())
        stream.append(b"\n")
    subprocess.run(
        ["git", "-C", str(d), "fast-import", "--quiet"],
        input=b"".join(stream),
        check=True,
        capture_output=True,
    )
    done = subprocess.run(
        ["git", "-C", str(d), "rev-parse", "main"],
        check=True,
        capture_output=True,
        encoding="utf-8",
    )
    return done.stdout.strip()


@pytest.fixture(scope="module")
def world(tmp_path_factory):
    """`(root, base commit)`: the module's history, which no case writes."""
    d = tmp_path_factory.mktemp("file-length") / "r"
    fork = history(d)
    return str(d), fork


def key(**members):
    """A `File length` value with MEMBERS, the module's limit, guide, paths
    and exception standing where MEMBERS leaves them out and dropped where
    it gives None."""
    value = {"limit": LIMIT, "paths": PATHS, "exceptions": {LISTED: REASON}}
    value.update(members)
    return {name: v for name, v in value.items() if v is not None}


def home(tmp_path, text):
    """A marked root under TMP_PATH holding TEXT as its `config.json`; its
    path. None for TEXT writes no `config.json`."""
    where = mark_root(tmp_path / "agentory")
    if text is not None:
        (where / "config.json").write_text(text, encoding="utf-8")
    return str(where)


def keyed(tmp_path, value):
    """`home` with a config holding `Mode` and the `File length` VALUE."""
    return home(tmp_path, config_json(("Mode", "shared"), (length.KEY, value)))


def pairs_of(text):
    """The members `lib/config.py` parses TEXT into."""
    pairs, refusal = config.parse_config(text, "config.json")
    assert refusal is None, refusal
    return pairs


def declared_from(value):
    """`declared` over a config holding the `File length` VALUE alone."""
    return length.declared(pairs_of(config_json((length.KEY, value))))


PLACE = "agentory/config.json"


def placed(tmp_path):
    """The config's path as `read` names it for a root at TMP_PATH that the
    history does not hold: the path itself, since it stands outside ROOT."""
    return str(pathlib.Path(tmp_path) / "agentory" / "config.json")


class Test_line_count:
    """The two cases hand the counter bytes of one file, and differ by
    whether every line ends in a line feed."""

    @pytest.mark.parametrize(
        ("data", "count"),
        [(b"", 0), (b"\n", 1), (b"a\nb\n", 2), (b"a\nb", 2), (b"\x00\n\xff", 2)],
        ids=["empty", "one line feed", "two lines", "no last line feed", "binary"],
    )
    def test_accepts_each_line_feed_and_a_last_line_without_one(self, data, count):
        """A14: a file's count is its line feeds, plus one where it is not
        empty and does not end with one, whatever it holds."""
        assert length.line_count(data) == count

    def test_refuses_a_carriage_return_as_a_line_end(self):
        """A14 counts line feeds alone, so a file of carriage returns is
        one line however many it holds. Seen red with the count read
        through `lib/gitcmd.py#decoded`, which turns each `\\r` into a line
        feed."""
        assert length.line_count(b"a\rb\rc\r") == 1
        assert length.line_count(b"a\r\nb\r\n") == 2


class Test_declared:
    """The cases hand `declared` the members of one config, and differ by
    what the `File length` value holds."""

    def test_accepts_every_member_of_the_grammar(self):
        """H1: each member read as written."""
        value = key(guide=GUIDE)
        found, refusal, notices = declared_from(value)
        assert (refusal, notices) == (None, [])
        assert found == length.Key(GUIDE, LIMIT, PATHS, {LISTED: REASON})

    @pytest.mark.parametrize(
        "text",
        [None, config_json(("Mode", "shared")), config_json((length.KEY.lower(), {}))],
        ids=["no file", "no key", "a key spelt otherwise"],
    )
    def test_accepts_no_key_as_nothing_declared(self, text):
        """A7: no file and no key declare nothing, and say nothing."""
        pairs = None if text is None else pairs_of(text)
        assert length.declared(pairs) == (None, None, [])

    def test_accepts_each_member_left_out(self):
        """H1: each of the four may be left out, and an empty object is a
        key that names nothing."""
        assert declared_from({}) == (length.Key(None, None, [], {}), None, [])

    def test_accepts_a_member_the_grammar_does_not_name_and_names_it(self):
        """A10: a member H1 does not name is named as not read, and the rest
        of the key is read. Seen red with the notice's line removed."""
        found, refusal, notices = declared_from(key(ceiling=10))
        assert refusal is None
        assert found.limit == LIMIT
        assert notices == [length.UNKNOWN.format(name="ceiling")]

    @pytest.mark.parametrize(
        ("value", "why"),
        [
            ("800", "its value is a JSON string, and it is an object"),
            ([1], "its value is a JSON array, and it is an object"),
            (
                key(limit=0),
                "`limit` is 0, and it is a whole number of 1 or more",
            ),
            (
                key(limit=4.5),
                "`limit` is 4.5, and it is a whole number of 1 or more",
            ),
            (
                key(guide=True),
                "`guide` is true, and it is a whole number of 1 or more",
            ),
            (
                key(guide="3"),
                '`guide` is "3", and it is a whole number of 1 or more',
            ),
            (
                key(guide=5),
                "`guide` is 5 and `limit` 4, and the guide is no greater than "
                "the limit",
            ),
            (
                key(paths="src/**"),
                '`paths` is "src/**", and it is an array of strings',
            ),
            (
                key(paths=["src/**", 7]),
                "an entry of `paths` is 7, and each is a string",
            ),
            (
                key(exceptions=[LISTED]),
                "`exceptions` is a JSON array, and it is an object",
            ),
            (
                key(exceptions={LISTED: 3}),
                f"the reason for `{LISTED}` in `exceptions` is 3, and it is a string",
            ),
            (
                key(exceptions={LISTED: " \t"}),
                f"the reason for `{LISTED}` in `exceptions` is blank, and it "
                "is a person's words",
            ),
        ],
        ids=[
            "a string",
            "an array",
            "a limit of 0",
            "a limit with a fraction",
            "a boolean",
            "a number written as a string",
            "a guide past the limit",
            "paths a string",
            "a path not a string",
            "exceptions an array",
            "a reason not a string",
            "a blank reason",
        ],
    )
    def test_refuses_a_value_of_another_shape_than_the_grammar(self, value, why):
        """A9: a key that will not read is one refusal naming the key and
        what will not read, and no key is read."""
        assert declared_from(value) == (None, length.UNREADABLE.format(why=why), [])

    @pytest.mark.parametrize(
        ("text", "why"),
        [
            (
                '{"File length": {"limit": 4, "limit": 5, "paths": ["a"]}}',
                "`limit` appears 2 times — one value",
            ),
            (
                '{"File length": {"limit": 4, "paths": ["a"], '
                '"exceptions": {"a": "x", "a": "y"}}}',
                "`a` in `exceptions` appears 2 times — one value",
            ),
            (
                '{"File length": {"limit": 4}, "File length": {"limit": 5}}',
                "`File length` appears 2 times — one value",
            ),
        ],
        ids=["a member twice", "an exception twice", "the key twice"],
    )
    def test_refuses_a_member_written_twice_at_either_level(self, text, why):
        """A9: a member written twice has no value, as a key of
        `config.json` written twice has none."""
        refusal = length.UNREADABLE.format(why=why)
        assert length.declared(pairs_of(text)) == (None, refusal, [])

    def test_refuses_every_shape_it_meets_in_one_refusal(self):
        """A9: one refusal, naming each thing that will not read."""
        _found, refusal, _notices = declared_from(key(limit=0, paths="x"))
        assert refusal == length.UNREADABLE.format(
            why="`limit` is 0, and it is a whole number of 1 or more; "
            '`paths` is "x", and it is an array of strings'
        )


def refusal_at(path, count):
    """The refusal `read` gives a file at PATH of COUNT lines under the
    module's limit."""
    return (path, length.REFUSED.format(count=count, limit=LIMIT))


class Test_read:
    """The cases read the module's history at HEAD, and differ by the key
    their root holds and by the base commit they hand `read`."""

    def test_accepts_a_key_and_refuses_each_unlisted_file_past_the_limit(
        self, world, tmp_path
    ):
        """A1 and A2: each counted file past the limit that `exceptions`
        does not name is refused at its own path, and the listed one is
        not. A14: a link and a submodule entry are not counted."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key()), fork)
        assert found.counted == COUNTED
        assert found.refused == [
            ("src/grew.py", 5),
            ("src/same.py", 5),
            ("src/shrank.py", 6),
            ("tests/top.py", 7),
        ]
        assert found.refusals == [
            refusal_at("src/grew.py", 5),
            refusal_at("src/same.py", 5),
            refusal_at("src/shrank.py", 6),
            refusal_at("tests/top.py", 7),
        ]
        assert found.notices == []

    def test_refuses_the_listed_file_once_its_entry_is_gone(self, world, tmp_path):
        """A2, seen red the way its row says: without the entry, the file
        past the limit is refused like any other."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key(exceptions=None)), fork)
        assert refusal_at(LISTED, 5) in found.refusals

    def test_refuses_no_file_outside_the_globs(self, world, tmp_path):
        """A8: a file past the limit outside `paths` is never counted, and
        `tests/*.py` names the files directly under `tests/` and none
        below it. Seen red with the `glob` magic taken off each pathspec,
        under which git's `*` matches across a `/`."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key()), fork)
        paths = [path for path, _count in found.counted]
        assert "docs/outside.py" not in paths
        assert "tests/deep/below.py" not in paths
        assert "tests/top.py" in paths

    @pytest.mark.parametrize(
        ("value", "said"),
        [
            (key(paths=None), "NO_PATH"),
            (key(paths=[]), "NO_PATH"),
            (key(limit=None, guide=GUIDE, paths=[]), "NO_PATH"),
            (key(limit=None), "NO_COUNT"),
        ],
        ids=["no paths", "empty paths", "a guide and no paths", "no count"],
    )
    def test_accepts_a_key_that_counts_nothing_with_one_notice(
        self, world, tmp_path, value, said
    ):
        """A7: a key with a count and no path, or with paths and no count,
        counts nothing, refuses nothing and says so once at the config."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, value), fork)
        assert (found.counted, found.refusals) == ([], [])
        assert found.notices == [(placed(tmp_path), getattr(length, said))]

    @pytest.mark.parametrize(
        "text",
        [None, config_json(("Mode", "shared"))],
        ids=["no config.json", "no key"],
    )
    def test_accepts_no_key_and_no_root_as_silence(self, world, tmp_path, text):
        """A7: no root, no `config.json` and no key count nothing and print
        nothing."""
        root, fork = world
        nothing = length.Reading([], [], [], [], [])
        assert length.read(root, home(tmp_path, text), fork) == nothing
        assert length.read(root, "", fork) == nothing
        assert length.read(root, None, fork) == nothing

    def test_refuses_a_config_that_will_not_parse_and_counts_nothing(
        self, world, tmp_path
    ):
        """A9: a `config.json` `lib/config.py` refuses is one refusal at the
        config, and nothing is counted."""
        root, fork = world
        where = home(tmp_path, '{"File length": {"limit": 4},}')
        found = length.read(root, where, fork)
        assert found.counted == []
        assert len(found.refusals) == 1
        place, said = found.refusals[0]
        assert place == placed(tmp_path)
        assert said.startswith(length.UNREADABLE.format(why=""))
        assert "does not parse as JSON" in said

    def test_refuses_a_key_that_will_not_read_and_counts_nothing(self, world, tmp_path):
        """A9: the refusal stands at the config, and no file is refused."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key(limit=0)), fork)
        why = "`limit` is 0, and it is a whole number of 1 or more"
        assert found == length.Reading(
            [], [], [], [(placed(tmp_path), length.UNREADABLE.format(why=why))], []
        )

    def test_refuses_a_glob_git_will_not_read(self, world, tmp_path):
        """A9: a glob git refuses as a pathspec is a key that will not
        read, refused at the config with git's own line."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key(paths=["../**"])), fork)
        assert found.counted == []
        [(place, said)] = found.refusals
        assert place == placed(tmp_path)
        refused = length.GIT_REFUSED.format(glob="../**", why="")
        assert said.startswith(length.UNREADABLE.format(why=refused))
        assert "outside repository" in said

    def test_accepts_what_it_does_not_read_and_names_each(self, world, tmp_path):
        """A10: a member the grammar does not name, a glob that matches no
        file and an exception that excuses no file are each named at the
        config, and the rest of the key is read. Seen red with each
        notice's line removed."""
        root, fork = world
        value = key(
            ceiling=1,
            paths=[*PATHS, "lib/**"],
            exceptions={
                LISTED: REASON,
                "src/under.py": "a file under the limit",
                "src/gone.py": "a file the tree does not hold",
            },
        )
        found = length.read(root, keyed(tmp_path, value), fork)
        where = placed(tmp_path)
        assert found.notices == [
            (where, length.UNKNOWN.format(name="ceiling")),
            (where, length.NO_MATCH.format(glob="lib/**")),
            (where, length.EXCUSES_NOTHING.format(path="src/under.py")),
            (where, length.EXCUSES_NOTHING.format(path="src/gone.py")),
        ]
        assert [path for path, _said in found.refusals] == [
            "src/grew.py",
            "src/same.py",
            "src/shrank.py",
            "tests/top.py",
        ]

    def test_accepts_each_file_the_change_grew_past_the_guide(self, world, tmp_path):
        """H2: a file grew where it is past the guide and longer than at the
        base, a path with no regular file there counting 0. One the change
        shrank or left alone is not named, nor one grown to the guide and
        no further, and one `exceptions` names is named where it grew."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key(guide=GUIDE)), fork)
        assert found.grew == [
            ("src/added.py", 4, 0),
            ("src/grew.py", 5, 2),
            (LISTED, 5, 2),
            ("src/nolf.py", 4, 0),
            ("src/was_link.py", 4, 0),
            ("tests/top.py", 7, 0),
        ]

    def test_accepts_each_grown_file_as_one_notice_at_its_path(self, world, tmp_path):
        """A4 and H3: each file the change grew past the guide is one notice
        at its own path, naming its count, the guide and its count at the
        merge base, and the reading gives the guide it read, which the
        gate's `grew:` line names. Seen red against the reading as phase 1
        of #1727 left it, which named the grown files in `grew` alone."""
        root, fork = world
        found = length.read(root, keyed(tmp_path, key(guide=GUIDE)), fork)
        assert found.guide == GUIDE
        assert len(found.grew) == 6
        assert found.notices == [
            (path, length.GREW.format(count=count, guide=GUIDE, was=was))
            for path, count, was in found.grew
        ]

    def test_refuses_no_file_as_grown_without_a_guide(self, world, tmp_path):
        """H2: with no guide, no file is read as grown."""
        root, fork = world
        assert length.read(root, keyed(tmp_path, key()), fork).grew == []

    def test_refuses_the_grown_files_with_no_base_and_judges_the_limit(
        self, world, tmp_path
    ):
        """A13: with no merge base the grown files are named as not read in
        one notice, and the limit is judged as before."""
        root, _fork = world
        found = length.read(root, keyed(tmp_path, key(guide=GUIDE)), None)
        assert found.grew == []
        assert found.notices == [(placed(tmp_path), length.NO_FORK)]
        assert len(found.refusals) == 4
        # With no guide no file could have grown past one, so nothing is
        # named as not read.
        assert length.read(root, keyed(tmp_path, key()), None).notices == []

    def test_accepts_a_root_in_the_tree_named_by_its_path_from_the_top(self, tmp_path):
        """A12, the shared half: a root inside the repository is named by
        its `/`-joined path from the top, as the check annotates a file.
        One outside it, as a local root is, is named by its own path, which
        every other case of this class holds through `placed`."""
        root = tmp_path / "r"
        fork = history(root)
        where = home(root, config_json((length.KEY, key(paths=[]))))
        found = length.read(str(root), where, fork)
        assert found.notices == [(PLACE, length.NO_PATH)]


test_census = census_case(TARGET)
