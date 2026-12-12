"""`lib/machine_paths.py`: this machine's home directory and worktree paths,
and which lines of a text name one (#1960, the rows of its frame's *User
scenarios & acceptance* that name this file). The fixtures spell the home
directory `/Users/x/home`, which stands for `/Users/` followed by a login
name. `agentic pr-body`'s cases in `tests/skills/test_pr_body.py` run the
reading on the real path.
"""

import ntpath
import os
import posixpath

from conftest import census_case, git, git_repo, load_lib_module

TARGET = "lib/machine_paths.py"

MP = load_lib_module("machine_paths.py", "agentic_machine_paths")

HOME = "/Users/x/home"
WIN = "C:\\Users\\x\\home"

# The home directory a case hands `readings` and `home` under the platform's own
# path module, and the spellings that module reads it in. A path with no drive
# is relative to `ntpath` from Python 3.13 on and reads in two spellings before
# it, so Windows has a drive.
if os.name == "nt":
    PLATFORM_HOME = "C:/Users/x/home"
    PLATFORM_SPELLINGS = ["C:/Users/x/home", "C:\\Users\\x\\home"]
else:
    PLATFORM_HOME = HOME
    PLATFORM_SPELLINGS = [HOME]


def named(line, expanded=HOME, path=posixpath):
    """Whether LINE names the home directory EXPANDED, read as PATH reads it."""
    return bool(MP.named_in(line, [(MP.HOME, MP.home(expanded, path))]))


class Test_home:
    def test_accepts_the_home_directory_the_platform_gives(self):
        """The spelling `expanduser` returns is read, with no trailing
        separator, and a platform's own expansion is the default."""
        assert MP.home(HOME, posixpath) == [HOME]
        assert MP.home(HOME + "/", posixpath) == [HOME]
        assert MP.home(PLATFORM_HOME) == PLATFORM_SPELLINGS
        assert MP.home() == MP.home(os.path.expanduser("~"))

    def test_reads_a_windows_path_in_both_spellings(self):
        """The home directory `C:\\Users\\x\\home` is read as written and
        with `/` for `\\`, and a line naming either is refused."""
        assert MP.home(WIN, ntpath) == [WIN, "C:/Users/x/home"]
        assert named("see C:\\Users\\x\\home\\repo", WIN, ntpath)
        assert named("see C:/Users/x/home/repo", WIN, ntpath)

    def test_refuses_what_is_no_home_directory(self):
        """No absolute path, the `~` that `expanduser` gives back where it
        finds none, an empty value and the filesystem's root, a Windows
        drive's among them, are not read: the root is the start of every
        absolute path, so reading it would refuse each one."""
        for expanded, path in (
            ("~", posixpath),
            ("", posixpath),
            ("relative/home", posixpath),
            ("/", posixpath),
            ("//", posixpath),
            ("~", ntpath),
            ("C:\\", ntpath),
            ("C:/", ntpath),
        ):
            assert MP.home(expanded, path) == [], (expanded, path)
        assert not named("a line naming /Users/x/home", "/", posixpath)


class Test_names:
    def test_refuses_a_neighbour_of_the_home_directory_and_another_machines_path(
        self,
    ):
        """A path whose next character continues a name is another path:
        `/Users/x/homer/`, `/Users/x/home-old` and `/Users/x/home_2`. A path
        under another login's home directory, on any platform, is read by no
        pattern, nor is the temporary directory."""
        for line in (
            "in /Users/x/homer/repo",
            "in /Users/x/home-old/repo",
            "in /Users/x/home_2",
            "in /Users/x/home9",
            "/Users/x/other/repo",
            "/home/someone/repo",
            "C:\\Users\\someone\\repo",
            "/tmp/scratch/probe",
        ):
            assert not named(line), line

    def test_accepts_the_home_directory_where_a_separator_or_the_end_follows(
        self,
    ):
        """`/Users/x/home` at the line's end, before `.`, `/`, a space, a
        backtick, a quote and a parenthesis is named, and a later spelling
        on a line whose first one is a neighbour is found."""
        for line in (
            "/Users/x/home",
            "in /Users/x/home.",
            "in /Users/x/home/repo",
            "git -C /Users/x/home status",
            "`/Users/x/home`",
            '"/Users/x/home"',
            "(/Users/x/home)",
            "/Users/x/homer then /Users/x/home",
        ):
            assert named(line), line

    def test_refuses_a_worktree_path_that_ends_a_longer_path(self):
        """A worktree at `/app` is not named by `src/app/`, `./app`, `~/app`
        or a URL whose path holds `/app/`, and is named where a separator, a
        space, a backtick or the line's start stands before it."""
        named_ = [(MP.TREE, MP.home("/app", posixpath))]
        for line in (
            "src/app/page.tsx",
            "see ./app/x",
            "~/app/x",
            "https://github.com/o/app/pull/1",
            "x_app/y /app2",
            "api/v2/app/x a-/app/y b_/app/z",
        ):
            assert MP.named_in(line, named_) == [], line
        for line in ("/app/x", "cd /app && ls", "`/app`", "file:///app/x"):
            assert MP.named_in(line, named_) == [(1, [MP.TREE])], line


class Test_worktrees:
    def test_accepts_each_worktree_of_the_repository_and_no_other_path(self, tmp_path):
        """The main worktree and a linked one outside any home directory, a
        detached one among them, are each listed by the path git prints, in
        both spellings where a `\\` stands in it."""
        repo = git_repo(tmp_path / "repo")
        linked = tmp_path / "linked"
        detached = tmp_path / "detached"
        git(repo, "worktree", "add", "-q", "-b", "other", str(linked))
        git(repo, "worktree", "add", "-q", "--detach", str(detached))
        found = MP.worktrees(str(repo))
        shown = [os.path.realpath(str(p)) for p in (repo, linked, detached)]
        assert len(found) == 3, found
        for path in shown:
            assert any(path in each for each in found), (path, found)
        assert not any(str(tmp_path / "elsewhere") in each for each in found)

    def test_refuses_where_git_does_not_answer(self, tmp_path):
        """A directory no repository holds lists no worktree: the answer is
        no list, and no refusal."""
        assert MP.worktrees(str(tmp_path / "not-a-directory")) == []
        assert MP.worktrees(str(tmp_path)) == []


class Test_readings:
    def test_accepts_the_home_directory_and_each_worktree(self, tmp_path):
        """Where the home directory and the repository's worktrees are read,
        NAMED holds the home directory first and the one worktree, and no
        sentence of NOTES stands."""
        repo = git_repo(tmp_path / "repo")
        named_, notes = MP.readings(str(repo), PLATFORM_HOME)
        assert notes == []
        assert named_[0] == (MP.HOME, PLATFORM_SPELLINGS)
        assert [kind for kind, _ in named_[1:]] == [MP.TREE]

    def test_refuses_a_home_directory_and_a_listing_it_does_not_read(self, tmp_path):
        """A home directory that is no absolute path and a worktree listing
        git does not give are each a sentence of NOTES, and the other
        reading stands."""
        repo = git_repo(tmp_path / "repo")
        named_, notes = MP.readings(str(repo), "/")
        assert notes == [MP.HOME_UNREAD]
        assert [kind for kind, _ in named_] == [MP.TREE]
        named_, notes = MP.readings("", PLATFORM_HOME)
        assert notes == [MP.TREES_UNREAD]
        assert named_ == [(MP.HOME, PLATFORM_SPELLINGS)]
        named_, notes = MP.readings("", "~")
        assert notes == [MP.HOME_UNREAD, MP.TREES_UNREAD]
        assert named_ == []


class Test_named_in:
    def test_accepts_each_line_naming_a_path_and_says_which_kinds(self):
        """The first line is 1, a line naming both the home directory and a
        worktree's path says both, home first, and a line that names neither
        is not listed."""
        named_ = [
            (MP.HOME, ["/Users/x/home"]),
            (MP.TREE, ["/srv/trees/a"]),
        ]
        text = (
            "clean line\n"
            "git -C /srv/trees/a status\n"
            "none\n"
            "cp /srv/trees/a/f /Users/x/home/f\n"
            "/Users/x/homer\n"
        )
        assert MP.named_in(text, named_) == [
            (2, [MP.TREE]),
            (4, [MP.HOME, MP.TREE]),
        ]

    def test_refuses_a_text_that_names_none(self):
        """A text with no line naming a path, an empty one among them, lists
        no line."""
        named_ = [(MP.HOME, ["/Users/x/home"])]
        assert MP.named_in("", named_) == []
        assert MP.named_in("a\n/Users/x/homer\n", named_) == []

    def test_says_a_kind_once_where_two_paths_of_it_are_named(self):
        """A line naming two worktrees names the kind once, so a refusal
        built from the kinds says the worktree once."""
        named_ = [(MP.TREE, ["/srv/a"]), (MP.TREE, ["/srv/b"])]
        assert MP.named_in("cp /srv/a/f /srv/b/f", named_) == [(1, [MP.TREE])]


test_census = census_case(TARGET)
