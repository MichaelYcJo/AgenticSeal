"""`lib/record_history.py`, one class per function.

The commits of a checkout's history that changed a work item's frame files,
with each file as each commit holds it, and the questions asked of them:
which of them first holds a row, which step a commit follows, and whether
the history holds each commit a step names. The reader is
`skills/code-review/scripts/run_path.py`, which places a question, a
judgment and a change of the frame in the flow by them, and orders its
steps by the commits their records name (#1842, H5).

The cases build a repository of their own with the real git.
"""

import hashlib
import itertools

from conftest import census_case, git, git_repo, load_lib_module, write

TARGET = "lib/record_history.py"

HISTORY = load_lib_module("record_history.py", "record_history_under_test")

ITEM = "agentory/threads/1-x"
QUESTIONS = f"{ITEM}/frame/questions.md"
PLAN = f"{ITEM}/frame/plan.md"
DESIGN = f"{ITEM}/frame/design.md"


def commit(repo, message):
    """Every change in REPO committed as MESSAGE; the commit's id."""
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", message)
    return git(repo, "rev-parse", "HEAD").stdout.strip()


def has(word):
    """Whether a text holds WORD: the case's stand-in for a reader of a
    record's rows."""
    return lambda text: word in text


class Test_versions:
    def test_accepts_each_commit_that_changed_a_path_oldest_first_with_its_texts(
        self, tmp_path
    ):
        """H5: each commit of HEAD's history that changed one of the paths,
        oldest first, with each path as that commit holds it, and None for
        a path it holds no file at; a commit that changed none of them is
        not listed, and no commit's subject is read (#1852)."""
        repo = git_repo(tmp_path / "repo")
        write(repo, QUESTIONS, "q one\n")
        first = commit(repo, "docs: ask")
        write(repo, "other.txt", "x\n")
        commit(repo, "chore: elsewhere")
        write(repo, PLAN, "a judgment\n")
        second = commit(repo, "docs: judge")
        found, why = HISTORY.versions(str(repo), [QUESTIONS, PLAN])
        assert why is None
        assert [v.commit for v in found] == [first, second]
        assert HISTORY.Version._fields == ("commit", "texts")
        assert found[0].texts == {QUESTIONS: "q one\n", PLAN: None}
        assert found[1].texts == {QUESTIONS: "q one\n", PLAN: "a judgment\n"}

    def test_refuses_a_checkout_with_no_commit_naming_why(self, tmp_path):
        """S7: a repository whose HEAD names no commit lists nothing, and
        WHY says the history was not listed."""
        repo = tmp_path / "empty"
        repo.mkdir()
        git(repo, "init", "-q")
        found, why = HISTORY.versions(str(repo), [QUESTIONS])
        assert found == []
        assert why == HISTORY.NOT_LISTED


class Test_changes:
    def test_accepts_each_commit_that_changed_the_path_oldest_first(self, tmp_path):
        """H5: each commit that changed the one path, the first among them,
        oldest first, as its full id alone: no step reads its subject
        (#1852)."""
        repo = git_repo(tmp_path / "repo")
        write(repo, DESIGN, "# Design\n")
        first = commit(repo, "docs: frame it")
        write(repo, PLAN, "p\n")
        commit(repo, "docs: plan only")
        write(repo, DESIGN, "# Design\n\nfolded\n")
        folded = commit(repo, "docs: fold it")
        assert HISTORY.changes(str(repo), DESIGN) == ([first, folded], None)

    def test_accepts_each_commit_that_changed_one_of_several_paths(self, tmp_path):
        """S9 of #2069: a commit that changed the second path alone is listed
        with the commits of the first, oldest first, once each."""
        repo = git_repo(tmp_path / "repo")
        write(repo, DESIGN, "# Design\n")
        write(repo, PLAN, "p\n")
        first = commit(repo, "docs: frame it")
        write(repo, PLAN, "p\n\nfolded\n")
        second = commit(repo, "docs: fold the second path")
        write(repo, DESIGN, "# Design\n\nfolded\n")
        write(repo, PLAN, "p\n\nfolded again\n")
        third = commit(repo, "docs: fold both")
        assert HISTORY.changes(str(repo), DESIGN, PLAN) == (
            [first, second, third],
            None,
        )

    def test_refuses_a_checkout_with_no_commit_naming_why(self, tmp_path):
        """S7: no commit, no change, and WHY says the history was not
        listed."""
        repo = tmp_path / "empty"
        repo.mkdir()
        git(repo, "init", "-q")
        assert HISTORY.changes(str(repo), DESIGN) == ([], HISTORY.NOT_LISTED)


class Test_earliest:
    def test_accepts_the_first_commit_whose_text_holds_the_row(self, tmp_path):
        """S11: the first commit, oldest first, whose text of the path the
        reader says holds the row, and not the commit that added the file
        or a later one that still holds it."""
        repo = git_repo(tmp_path / "repo")
        write(repo, QUESTIONS, "| Q1 | open |\n")
        commit(repo, "docs: ask")
        write(repo, QUESTIONS, "| Q1 | answered |\n")
        answered = commit(repo, "docs: answer")
        write(repo, QUESTIONS, "| Q1 | answered |\n| Q2 | open |\n")
        commit(repo, "docs: ask again")
        found, _why = HISTORY.versions(str(repo), [QUESTIONS])
        assert HISTORY.earliest(found, QUESTIONS, has("answered")) == answered

    def test_refuses_a_row_no_commit_holds_with_none(self, tmp_path):
        """S8: a row that stands on disk as no commit holds it has no
        commit, and a path a commit holds no file at holds no row."""
        repo = git_repo(tmp_path / "repo")
        write(repo, PLAN, "a judgment\n")
        commit(repo, "docs: judge")
        found, _why = HISTORY.versions(str(repo), [PLAN, QUESTIONS])
        assert HISTORY.earliest(found, PLAN, has("another")) is None
        assert HISTORY.earliest(found, QUESTIONS, lambda text: True) is None


class Test_latest:
    def test_accepts_the_commit_whose_history_holds_the_others(self, tmp_path):
        """H5: of a fix's `fixed` commits, the latest, in whichever order
        its closes name them."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        first = commit(repo, "first")
        write(repo, "a.txt", "2\n")
        second = commit(repo, "second")
        write(repo, "a.txt", "3\n")
        third = commit(repo, "third")
        assert HISTORY.latest(str(repo), [second, third, first]) == third
        assert HISTORY.latest(str(repo), [third[:9], first]) == third[:9]

    def test_refuses_no_commit_with_none(self, tmp_path):
        """H5: a fix whose closes name no `fixed` commit stands at none."""
        repo = git_repo(tmp_path / "repo")
        assert HISTORY.latest(str(repo), []) is None


class Test_ordered:
    def test_accepts_each_index_after_those_its_commit_follows(self, tmp_path):
        """H5: the steps stand in the order of their commits, whatever order
        they are given in; two that name one commit, and a step that names
        none, keep the given order, and two that name one commit stand
        before a later one given before them; AFTER holds an index after
        another."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        first = commit(repo, "first")
        write(repo, "a.txt", "2\n")
        second = commit(repo, "second")
        write(repo, "a.txt", "3\n")
        third = commit(repo, "third")
        given = [second, None, first, second[:9]]
        assert HISTORY.ordered(str(repo), given) == [1, 2, 0, 3]
        given = [third, second, second[:9]]
        assert HISTORY.ordered(str(repo), given) == [1, 2, 0]
        assert HISTORY.ordered(str(repo), [None, first], {0: [1]}) == [1, 0]

    def test_refuses_to_move_steps_whose_histories_hold_neither(self, tmp_path):
        """H5: two commits neither of whose histories holds the other's keep
        the given order, and a loop AFTER makes against the history is
        broken by it."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        root = commit(repo, "root")
        git(repo, "checkout", "-q", "-b", "side")
        write(repo, "b.txt", "side\n")
        side = commit(repo, "side")
        git(repo, "checkout", "-q", "-")
        write(repo, "c.txt", "main\n")
        main = commit(repo, "main")
        assert HISTORY.ordered(str(repo), [main, side]) == [0, 1]
        assert HISTORY.ordered(str(repo), [side, main]) == [0, 1]
        assert HISTORY.ordered(str(repo), [root, main], {0: [1]}) == [0, 1]

    def test_asks_git_three_commands_whatever_the_number_of_commits(
        self, tmp_path, monkeypatch
    ):
        """#2034: an ordering of eight commits and a name that resolves to no
        commit asks git three commands, where a command for each pair asked
        seventy-two."""
        repo = git_repo(tmp_path / "repo")
        made = []
        for number in range(8):
            write(repo, "a.txt", f"{number}\n")
            made.append(commit(repo, f"commit {number}"))
        asked = []
        real = HISTORY.gitcmd.git

        def counted(*args, **kwargs):
            asked.append(args[1:])
            return real(*args, **kwargs)

        monkeypatch.setattr(HISTORY.gitcmd, "git", counted)
        given = [*reversed(made), "abcdef1"]
        assert HISTORY.ordered(str(repo), given) == [*reversed(range(8)), 8]
        assert len(asked) == 3, asked


def branched(repo):
    """A history in REPO with a side branch merged back into `trunk` and a
    branch `loose` never merged; `{name: commit}` of each, and `merged` for
    the merge, which HEAD stands at."""
    write(repo, "a.txt", "1\n")
    made = {"root": commit(repo, "root")}
    git(repo, "checkout", "-q", "-b", "side")
    write(repo, "b.txt", "side\n")
    made["side"] = commit(repo, "side")
    git(repo, "checkout", "-q", "-b", "loose", made["root"])
    write(repo, "c.txt", "loose\n")
    made["loose"] = commit(repo, "loose")
    git(repo, "checkout", "-q", "-b", "trunk", made["root"])
    write(repo, "a.txt", "2\n")
    made["trunk"] = commit(repo, "trunk")
    git(repo, "merge", "-q", "--no-edit", "side")
    made["merged"] = git(repo, "rev-parse", "HEAD").stdout.strip()
    return made


def pairs(repo, made):
    """`(names, holds)`: the names `_ancestry` is asked about over
    `branched`'s history, a name abbreviated, `HEAD` and a name that
    resolves to no commit among them, and its answer for them."""
    names = [*made.values(), made["loose"][:9], "HEAD", "abcdef1"]
    return names, HISTORY._ancestry(str(repo), names)


class Test__ancestry:
    def test_accepts_each_pair_merge_base_is_ancestor_accepts(self, tmp_path):
        """#2034: a pair `git merge-base --is-ancestor` reads as held is
        held, through a merge, an abbreviated name and `HEAD`."""
        repo = git_repo(tmp_path / "repo")
        made = branched(repo)
        names, holds = pairs(repo, made)
        held = [(c, r) for c in names for r in names if HISTORY._holds(str(repo), c, r)]
        assert all(holds(c, r) for c, r in held), held
        assert holds(made["root"], made["merged"]) and holds(made["side"], "HEAD")

    def test_refuses_each_pair_merge_base_is_ancestor_refuses(self, tmp_path):
        """#2034: a pair `git merge-base --is-ancestor` reads as not held is
        not held, a branch never merged and a name that resolves to no
        commit among them."""
        repo = git_repo(tmp_path / "repo")
        made = branched(repo)
        names, holds = pairs(repo, made)
        unheld = [
            (c, r) for c in names for r in names if not HISTORY._holds(str(repo), c, r)
        ]
        assert not any(holds(c, r) for c, r in unheld), unheld
        assert not holds(made["loose"][:9], made["merged"])
        assert not holds(made["merged"], made["side"])
        assert not holds("abcdef1", "HEAD") and not holds("HEAD", "abcdef1")

    def test_refuses_an_abbreviation_merge_base_reads_as_ambiguous(self, tmp_path):
        """#2034: an abbreviation that a commit and a blob share is held by
        nothing, as `git merge-base --is-ancestor` refuses it, and is not
        read as the commit."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "a\n")
        first = commit(repo, "first")
        write(repo, "a.txt", "b\n")
        head = commit(repo, "second")
        prefix = first[:4]
        for number in itertools.count():
            data = f"{number}\n".encode()
            found = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            if found.startswith(prefix):
                break
        write(repo, "blob.txt", data.decode())
        git(repo, "hash-object", "-w", "blob.txt")
        assert not HISTORY._holds(str(repo), prefix, head)
        assert not HISTORY._ancestry(str(repo), [prefix, head])(prefix, head)
        assert HISTORY.unheld(str(repo), [prefix]) == 0


class Test_follows:
    def test_accepts_the_last_step_whose_commit_the_history_holds(self, tmp_path):
        """H5: of the steps' commits in drawing order, the index of the last
        that the commit's history holds, a step that names none passed over,
        and a later step whose commit the history does not hold too."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        phase = commit(repo, "phase")
        write(repo, "a.txt", "2\n")
        dated = commit(repo, "the row")
        write(repo, "a.txt", "3\n")
        later = commit(repo, "round")
        targets = [phase, None, later]
        assert HISTORY.follows(str(repo), dated, targets) == 0
        assert HISTORY.follows(str(repo), later, targets) == 2
        # A phase's own commit closes it, so a row that commit adds follows
        # the phase.
        assert HISTORY.follows(str(repo), phase, targets) == 0

    def test_refuses_a_step_that_read_the_very_commit_as_followed(self, tmp_path):
        """H5: a round reads the commit its `target:` line names, so a row
        that commit holds stood before the round: the commit follows the
        step before it, and a later commit follows the round."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        phase = commit(repo, "phase")
        write(repo, "a.txt", "2\n")
        reviewed = commit(repo, "the row, reviewed")
        write(repo, "a.txt", "3\n")
        later = commit(repo, "after the round")
        targets = [phase, reviewed[:9]]
        assert HISTORY.follows(str(repo), reviewed, targets, read={1}) == 0
        assert HISTORY.follows(str(repo), later, targets, read={1}) == 1

    def test_refuses_a_commit_whose_history_holds_no_step_with_none(self, tmp_path):
        """H5: a commit made before every step's commit follows none of
        them, so it stands after `frame`."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        dated = commit(repo, "the row")
        write(repo, "a.txt", "2\n")
        phase = commit(repo, "phase")
        assert HISTORY.follows(str(repo), dated, [phase, None]) is None


class Test_unheld:
    def test_accepts_steps_whose_commits_head_holds_with_none(self, tmp_path):
        """H5: every commit a step names is in HEAD's history, and a step
        that names none asks nothing."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        phase = commit(repo, "phase")
        assert HISTORY.unheld(str(repo), [None, phase]) is None

    def test_refuses_a_commit_head_does_not_hold_by_its_index(self, tmp_path):
        """S7: a commit no history of HEAD holds, as the commits a squash
        merge left behind, and one that does not resolve, are each named by
        their index, the first of them."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        phase = commit(repo, "phase")
        git(repo, "checkout", "-q", "-b", "side")
        write(repo, "a.txt", "2\n")
        side = commit(repo, "on the side")
        git(repo, "checkout", "-q", "-")
        assert HISTORY.unheld(str(repo), [phase, side]) == 1
        assert HISTORY.unheld(str(repo), ["abcdef1", side]) == 0

    def test_refuses_a_commit_git_gave_no_answer_about(self, tmp_path, monkeypatch):
        """S7: where git gives no answer, as a command that did not finish,
        the history is not taken to hold the commit."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "a.txt", "1\n")
        phase = commit(repo, "phase")

        def unrun(*_args, **_kwargs):
            raise HISTORY.gitcmd.Unrun(["git"], "it did not finish")

        monkeypatch.setattr(HISTORY.gitcmd, "git", unrun)
        assert HISTORY.unheld(str(repo), [phase]) == 0


test_census = census_case(TARGET)
