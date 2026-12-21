"""`docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py`,
run over repositories the cases build.

#2063's design gives the probe S1 to S3, #2068 adds S4 to S6, and each case here
names its own. The fixtures are two small repositories, one the probe reads
as `agenticseal` and one as `owlery`, each a real history with committer
times set by the case, so the bounds, the first commit of a record and its
newest version are git's. A round record is written in the grammar
`lib/fields.py` reads, and the readers the probe calls are the tree's own.

  S1  each round takes the first class of H1's order that it meets, and
      `past_stop` reads `yes` only for a round after one whose finding ends
      a chain of three
  S2  a round first committed before the lower bound is read and not
      sorted, one first committed after the upper bound is neither, and a
      version of a sorted round committed after the upper bound is not read
  S3  a record the reader refuses, a range the clone lacks, a round whose
      number one below has no record, and a severity word that is neither
      `must` nor `should` each read `unread` with a reason, change no exit
      code and decide nothing
  S4  the share of the rounds after a work item's first that are `should
      fix` and the `regression:` lines of each work item are printed, and a
      run ends 0
  S5  a second run writes the same `rounds.tsv` and `findings.tsv` byte
      for byte
  S6  `--since` and `--until` move the window, so a round first committed
      outside them is read and not sorted, and a bound that is no time ends 2
"""

import importlib.util
import os
import subprocess
import sys

import pytest
from conftest import ROOT, census_case

TARGET = "docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py"

SCRIPT = os.path.join(
    ROOT,
    "docs",
    "experiments",
    "2026-12-21-were-the-should-rounds-worth-their-cost",
    "probe.py",
)

_spec = importlib.util.spec_from_file_location("experiment_should_rounds_probe", SCRIPT)
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)

FENCE = "`" * 3
BEFORE = "2026-12-10T12:00:00+09:00"
INSIDE = "2026-12-16T12:00:00+09:00"
LATER = "2026-12-17T12:00:00+09:00"
AFTER = "2026-12-22T12:00:00+09:00"
THREADS = "agentory/threads"


def git_env(when=None):
    """The environment of every git call the cases make: no global or system
    config, and an identity of its own, since a runner with no identity
    aborts a merge before it writes the merge's message."""
    env = {
        **os.environ,
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_SYSTEM": os.devnull,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }
    if when:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = when
    return env


def git(repo, *args, when=None):
    done = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        encoding="utf-8",
        env=git_env(when),
    )
    assert done.returncode == 0, (args, done.stderr)
    return done.stdout.strip()


def commit(repo, files, when, message="c"):
    """Write FILES, `{path: text}`, commit them with committer time WHEN and
    return the commit."""
    for path, text in files.items():
        full = os.path.join(str(repo), *path.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message, when=when)
    return git(repo, "rev-parse", "HEAD")


def finding(
    number,
    severity,
    verdict,
    *,
    kind="unforeseen defect",
    location="lib/a.py:1",
    relation=None,
    recurs=None,
):
    """A finding's section. VERDICT is `fixed`, `rejected`, `deferred`, a
    `fixed <commit>` or None for an open one."""
    lines = [f"severity: {severity}", f"kind: {kind}", f"location: `{location}`"]
    if relation:
        lines.append(relation)
    if recurs:
        lines.append(f"recurs: {recurs}")
    close = ""
    if verdict:
        word = {
            "fixed": "fixed 1a2b3c4",
            "deferred": "deferred #1",
        }.get(verdict, verdict)
        close = f"\n{FENCE}aicd\nverdict: {word}\nanswer: done\n{FENCE}\n"
    return (
        f"### {number}. a symptom\n\n{FENCE}aicd\n"
        + "\n".join(lines)
        + f"\n{FENCE}\n\nWhy it matters: grounds.\n{close}\n"
    )


def record(target, *findings):
    return (
        f"# Review round\n\n{FENCE}aicd\ntarget: {target}\n{FENCE}\n\n## Findings\n\n"
        + "\n".join(findings)
    )


def fixes(low, high):
    return f"1a2b3c4, fixes {low}..{high}"


def path(item, number):
    return f"{THREADS}/{item}/trail/rounds/round-{number}.md"


def merged_with_conflict(repo, when):
    """A branch commit and a main commit that both change `shared.txt`, and
    the merge of main into the branch that resolves it, as a commit whose
    resolution names `shared.txt`. Returns `(base, merge)`."""
    base = git(repo, "rev-parse", "HEAD")
    git(repo, "checkout", "-q", "-b", "side")
    commit(repo, {"shared.txt": "side\n"}, when)
    git(repo, "checkout", "-q", "-")
    commit(repo, {"shared.txt": "main\n"}, when)
    git(repo, "checkout", "-q", "side")
    done = subprocess.run(
        ["git", "-C", str(repo), "merge", "-q", "main"],
        capture_output=True,
        encoding="utf-8",
        env=git_env(when),
    )
    assert done.returncode != 0
    assert "CONFLICT" in done.stdout, done.stdout + done.stderr
    with open(os.path.join(str(repo), "shared.txt"), "w", encoding="utf-8") as handle:
        handle.write("both\n")
    git(repo, "add", "shared.txt")
    git(repo, "commit", "-q", "--no-edit", when=when)
    return base, git(repo, "rev-parse", "HEAD")


def merged_clean(repo, when):
    """A merge of main into a branch with no conflict. Returns the commit
    the range starts at and the merge."""
    git(repo, "checkout", "-q", "main")
    start = git(repo, "rev-parse", "HEAD")
    git(repo, "checkout", "-q", "-b", "clean")
    commit(repo, {"one.txt": "1\n"}, when)
    git(repo, "checkout", "-q", "main")
    commit(repo, {"two.txt": "2\n"}, when)
    git(repo, "checkout", "-q", "clean")
    git(repo, "merge", "-q", "--no-edit", "main", when=when)
    return start, git(repo, "rev-parse", "HEAD")


def merged_octopus(repo, when):
    """A merge of three parents, which git cannot remerge. Returns the commit
    the range starts at and the merge."""
    git(repo, "checkout", "-q", "main")
    start = git(repo, "rev-parse", "HEAD")
    for name in ("oa", "ob"):
        git(repo, "checkout", "-q", "-b", name, start)
        commit(repo, {f"{name}.txt": "1\n"}, when)
    git(repo, "checkout", "-q", "main")
    commit(repo, {"om.txt": "1\n"}, when)
    git(repo, "merge", "-q", "--no-edit", "oa", "ob", when=when)
    return start, git(repo, "rev-parse", "HEAD")


@pytest.fixture(scope="module")
def clones(tmp_path_factory):
    """`(agenticseal clone, owlery clone)`: the first holds the work items
    of S1 to S3, the second a small one."""
    main = tmp_path_factory.mktemp("agenticseal")
    git(main, "init", "-q", "-b", "main")
    base = commit(main, {"shared.txt": "base\n"}, BEFORE)
    c1 = commit(main, {"lib/a.py": "1\n"}, BEFORE)
    c2 = commit(main, {"lib/a.py": "2\n"}, BEFORE)
    c3 = commit(main, {"lib/a.py": "3\n"}, BEFORE)
    c4 = commit(main, {"lib/a.py": "4\n"}, BEFORE)

    classes = "1700000001-every-class"
    chain = (
        # round 1 is the first; round 2 reads a `should` fix; round 3 reads a
        # `must` fix; round 4 reads a `should` fix and follows a chain of
        # three; round 5 reads no fix; round 6 reads the branch again
        (1, f"{c1} against main", [finding(1, "should", "fixed")]),
        (
            2,
            fixes(base, c1),
            [
                finding(
                    1,
                    "must",
                    "fixed",
                    relation="reopens: round-1#1",
                )
            ],
        ),
        (
            3,
            fixes(c1, c2),
            [
                finding(
                    1,
                    "should",
                    "fixed",
                    relation="reopens: round-2#1",
                    location=f"{THREADS}/{classes}/gaps.md",
                )
            ],
        ),
        (
            4,
            fixes(c2, c3),
            [finding(1, "should", "deferred", relation="regression: round-3#1")],
        ),
        (
            5,
            fixes(c3, c4),
            [finding(1, "should", None, recurs="round-4#1")],
        ),
        (6, f"{c4} against main", []),
    )
    files = {
        path(classes, number): record(target, *found) for number, target, found in chain
    }
    commit(main, files, INSIDE)

    # an item whose second round reads a merge of the base with a conflict, a
    # second whose merge is clean
    side = tmp_path_factory.mktemp("side")
    git(side, "clone", "-q", str(main), ".")
    git(side, "checkout", "-q", "main")
    merge_base, merge = merged_with_conflict(side, INSIDE)
    start, clean = merged_clean(side, INSIDE)
    octo_start, octo = merged_octopus(side, INSIDE)
    git(main, "fetch", "-q", str(side), "side:side", "clean:clean", "main:octo")
    tip = git(main, "rev-parse", "side")
    owed = "1700000002-a-merge-owes-a-round"
    free = "1700000003-a-clean-merge-owes-none"
    commit(
        main,
        {
            path(owed, 1): record(f"{c4} against main", finding(1, "should", "fixed")),
            path(owed, 2): record(fixes(base, tip), finding(1, "must", "fixed")),
            path(free, 1): record(f"{c4} against main", finding(1, "should", "fixed")),
            path(free, 2): record(fixes(start, clean), finding(1, "must", "fixed")),
        },
        INSIDE,
    )
    unread_merge = "1700000011-a-merge-git-cannot-remerge"
    commit(
        main,
        {
            path(unread_merge, 1): record(
                f"{c4} against main", finding(1, "should", "fixed")
            ),
            path(unread_merge, 2): record(
                fixes(octo_start, octo), finding(1, "must", "fixed")
            ),
        },
        INSIDE,
    )
    assert merge_base and merge

    # the bounds
    early = "1700000004-a-round-before-the-bound"
    commit(
        main,
        {path(early, 1): record(f"{c1} against main", finding(1, "should", "fixed"))},
        BEFORE,
    )
    commit(
        main,
        {path(early, 2): record(fixes(c1, c2), finding(1, "must", "fixed"))},
        INSIDE,
    )
    late = "1700000005-a-round-after-the-bound"
    commit(
        main,
        {path(late, 1): record(f"{c1} against main", finding(1, "should", "fixed"))},
        INSIDE,
    )
    commit(
        main,
        {
            path(late, 2): record(fixes(c1, c2), finding(1, "must", "fixed")),
            path(late, 3): record(fixes(c2, c3), finding(1, "must", "fixed")),
        },
        AFTER,
    )
    edited = "1700000006-a-version-after-the-bound"
    commit(
        main,
        {path(edited, 1): record(f"{c1} against main", finding(1, "should", "fixed"))},
        INSIDE,
    )
    commit(
        main,
        {
            path(edited, 1): record(
                f"{c1} against main",
                finding(1, "should", "fixed"),
                finding(2, "must", "fixed"),
            )
        },
        AFTER,
    )

    # what the probe cannot read
    cannot = "1700000007-what-cannot-be-read"
    absent = "f" * 40
    commit(
        main,
        {
            path(cannot, 1): record(
                f"{c1} against main", finding(1, "should", "fixed")
            ),
            # refused: a finding block that holds a line no kind takes
            path(cannot, 2): (
                f"# round\n\n{FENCE}aicd\ntarget: {c1} against main\n{FENCE}\n\n"
                f"## Findings\n\n### 1. x\n\n{FENCE}aicd\nseverity: must\nbogus: 1\n{FENCE}\n"
            ),
            # a range the clone lacks
            path(cannot, 3): record(fixes(absent, absent), finding(1, "must", "fixed")),
        },
        INSIDE,
    )
    below = "1700000012-the-round-below-is-refused"
    commit(
        main,
        {
            path(below, 1): record(f"{c1} against main", finding(1, "should", "fixed")),
            path(below, 2): (
                f"# round\n\n{FENCE}aicd\ntarget: {c1} against main\n{FENCE}\n\n"
                f"## Findings\n\n### 1. x\n\n{FENCE}aicd\nseverity: must\nbogus: 1\n{FENCE}\n"
            ),
            path(below, 3): record(fixes(c1, c2), finding(1, "must", "fixed")),
        },
        INSIDE,
    )
    gap = "1700000008-a-round-is-missing"
    commit(
        main,
        {
            path(gap, 1): record(f"{c1} against main", finding(1, "should", "fixed")),
            path(gap, 3): record(fixes(c1, c2), finding(1, "must", "fixed")),
        },
        INSIDE,
    )
    word = "1700000009-a-severity-is-neither"
    commit(
        main,
        {
            path(word, 1): record(
                f"{c1} against main", finding(1, "blocker words", "fixed")
            ),
            path(word, 2): record(fixes(c1, c2), finding(1, "must", "fixed")),
        },
        INSIDE,
    )

    # a record first added on a side branch that a merge's history
    # simplification leaves out: main added the same file later
    hidden = "1700000013-a-record-first-added-on-a-pruned-side"
    text = record(f"{c1} against main", finding(1, "should", "fixed"))
    git(main, "checkout", "-q", "-b", "pruned")
    commit(main, {path(hidden, 1): text}, BEFORE)
    git(main, "checkout", "-q", "main")
    commit(main, {path(hidden, 1): text}, INSIDE)
    git(main, "merge", "-q", "--no-ff", "-s", "ours", "-m", "m", "pruned", when=INSIDE)
    git(main, "branch", "-q", "-D", "pruned")

    other = tmp_path_factory.mktemp("owlery")
    git(other, "init", "-q", "-b", "main")
    o1 = commit(other, {"x.txt": "1\n"}, BEFORE)
    o2 = commit(other, {"x.txt": "2\n"}, BEFORE)
    item = "1700000010-an-owlery-item"
    commit(
        other,
        {
            path(item, 1): record(f"{o1} against main", finding(1, "should", "fixed")),
            path(item, 2): record(fixes(o1, o2), finding(1, "must", "fixed")),
        },
        LATER,
    )
    return str(main), str(other)


def run(clones, tmp_path, *extra):
    out = tmp_path / "out"
    code = probe.main([*clones, "--out", str(out), *extra])
    return code, out


def rows(out, name):
    with open(out / name, encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    header = lines[0].split("\t")
    return [
        dict(zip(header, line.split("\t"), strict=True)) for line in lines[1:] if line
    ]


def round_class(out, repo, item, number):
    for row in rows(out, "rounds.tsv"):
        if (row["repo"], row["item"], row["round"]) == (repo, item, str(number)):
            return row
    return None


class Test_module:
    def test_each_round_takes_the_first_class_it_meets(self, clones, tmp_path, capsys):
        """S1: first, a branch read again, a merge that owes a round, a
        `must` fix, a `should` fix and a round that follows no fix, each by
        the order of H1."""
        _code, out = run(clones, tmp_path)
        classes = "1700000001-every-class"
        got = [
            (n, round_class(out, "agenticseal", classes, n)["class"])
            for n in range(1, 7)
        ]
        assert got == [
            (1, "first"),
            (2, "should fix"),
            (3, "must fix"),
            (4, "should fix"),
            (5, "no fix"),
            (6, "branch again"),
        ]
        merged = round_class(out, "agenticseal", "1700000002-a-merge-owes-a-round", 2)
        assert merged["class"] == "merge"

    def test_a_merge_git_cannot_read_owes_a_round(self, clones, tmp_path):
        """S1: H1 counts a merge that does not run as one outside the work
        item's directory, as `merge-of-the-base.md` reads it."""
        _code, out = run(clones, tmp_path)
        row = round_class(
            out, "agenticseal", "1700000011-a-merge-git-cannot-remerge", 2
        )
        assert row["class"] == "merge"

    def test_a_clean_merge_owes_no_round(self, clones, tmp_path):
        """S1: the merge a clean merge makes names no path of its own, so the
        round it sits in takes the class of the fix below it."""
        _code, out = run(clones, tmp_path)
        row = round_class(out, "agenticseal", "1700000003-a-clean-merge-owes-none", 2)
        assert row["class"] == "should fix"

    def test_past_stop_reads_yes_only_after_a_chain_of_three(self, clones, tmp_path):
        """S1: rounds 1 to 3 of the first item hold a chain of three findings,
        its third in round 3, so only the rounds after it read `yes`."""
        _code, out = run(clones, tmp_path)
        classes = "1700000001-every-class"
        past = [
            round_class(out, "agenticseal", classes, n)["past_stop"]
            for n in range(1, 7)
        ]
        assert past == ["no", "no", "no", "yes", "yes", "yes"]
        elsewhere = {
            row["past_stop"]
            for row in rows(out, "rounds.tsv")
            if row["item"] != classes
        }
        assert elsewhere == {"no"}

    def test_a_finding_carries_its_relation_and_its_reader(self, clones, tmp_path):
        """S1: H2's columns, read from the blocks."""
        _code, out = run(clones, tmp_path)
        found = {
            (row["round"], row["finding"]): row
            for row in rows(out, "findings.tsv")
            if row["item"] == "1700000001-every-class"
        }
        assert found[("2", "1")]["relation"] == "reopens"
        assert found[("1", "1")]["relation"] == "none"
        assert found[("1", "1")]["read_by"] == "round-2"
        assert found[("3", "1")]["records_only"] == "yes"
        assert found[("1", "1")]["records_only"] == "no"
        assert found[("4", "1")]["relation"] == "regression"
        assert found[("4", "1")]["recurs"] == "no"
        assert found[("5", "1")]["recurs"] == "yes"
        assert found[("4", "1")]["verdict"] == "deferred"
        assert found[("5", "1")]["verdict"] == "open"
        assert found[("1", "1")]["kind"] == "unforeseen defect"

    def test_a_round_before_the_lower_bound_is_read_and_not_sorted(
        self, clones, tmp_path
    ):
        """S2: round 1 was first committed before the bound, so only round 2
        is sorted, and it reads round 1's `should` fix."""
        _code, out = run(clones, tmp_path)
        item = "1700000004-a-round-before-the-bound"
        assert round_class(out, "agenticseal", item, 1) is None
        assert round_class(out, "agenticseal", item, 2)["class"] == "should fix"

    def test_a_round_after_the_upper_bound_is_neither_sorted_nor_read(
        self, clones, tmp_path
    ):
        """S2: rounds 2 and 3 were first committed after the bound, so the
        first round has no reader."""
        _code, out = run(clones, tmp_path)
        item = "1700000005-a-round-after-the-bound"
        assert [
            row["round"] for row in rows(out, "rounds.tsv") if row["item"] == item
        ] == ["1"]
        (found,) = [row for row in rows(out, "findings.tsv") if row["item"] == item]
        assert found["read_by"] == "none"

    def test_the_first_commit_is_the_earliest_on_any_branch(self, clones, tmp_path):
        """S2: a side branch added the record before the bound, and a merge
        whose result is the other parent's leaves that commit out of git's
        default history, so only a full history finds it first."""
        _code, out = run(clones, tmp_path)
        item = "1700000013-a-record-first-added-on-a-pruned-side"
        assert [row for row in rows(out, "rounds.tsv") if row["item"] == item] == []

    def test_a_version_after_the_upper_bound_is_not_read(self, clones, tmp_path):
        """S2: the second finding came in a version committed after the bound."""
        _code, out = run(clones, tmp_path)
        item = "1700000006-a-version-after-the-bound"
        assert [
            row["finding"] for row in rows(out, "findings.tsv") if row["item"] == item
        ] == ["1"]

    def test_each_cause_reads_unread_with_its_reason(self, clones, tmp_path, capsys):
        """S3: a refused record, a range the clone lacks, a round whose number
        one below has no record, and a severity word that is neither `must`
        nor `should`."""
        _code, out = run(clones, tmp_path)
        said = capsys.readouterr().out
        refused = round_class(out, "agenticseal", "1700000007-what-cannot-be-read", 2)
        assert refused["class"] == "unread"
        assert "refuses it" in refused["note"]
        lacking = round_class(out, "agenticseal", "1700000007-what-cannot-be-read", 3)
        assert lacking["class"] == "unread"
        assert "does not resolve" in lacking["note"]
        under = round_class(
            out, "agenticseal", "1700000012-the-round-below-is-refused", 3
        )
        assert under["class"] == "unread"
        assert "round-2 is unread" in under["note"]
        gap = round_class(out, "agenticseal", "1700000008-a-round-is-missing", 3)
        assert gap["class"] == "unread"
        assert "no record numbered 2" in gap["note"]
        word = round_class(out, "agenticseal", "1700000009-a-severity-is-neither", 2)
        assert word["class"] == "unread"
        assert "`blocker`" in word["note"]
        for row in (refused, lacking, gap, word):
            assert row["note"] in said

    def test_an_unread_round_changes_no_exit_code(self, tmp_path, capsys):
        """S3: a clone whose only unread round holds no `should` fix ends 0."""
        repo = tmp_path / "repo"
        repo.mkdir()
        git(repo, "init", "-q", "-b", "main")
        sha = commit(repo, {"a.txt": "1\n"}, BEFORE)
        item = "1700000020-only-unread"
        commit(
            repo,
            {
                path(item, 1): record(
                    f"{sha} against main", finding(1, "must", "fixed")
                ),
                path(item, 3): record(fixes(sha, sha), finding(1, "must", "fixed")),
            },
            INSIDE,
        )
        empty = tmp_path / "empty"
        empty.mkdir()
        git(empty, "init", "-q", "-b", "main")
        commit(empty, {"a.txt": "1\n"}, BEFORE)
        code, out = run((str(repo), str(empty)), tmp_path)
        assert code == 0
        assert round_class(out, "agenticseal", item, 3)["class"] == "unread"

    def test_refuses_a_clone_that_is_no_repository_with_exit_2(self, clones, tmp_path):
        """S3: the command ends 2, and writes neither file."""
        done = subprocess.run(
            [
                sys.executable,
                "-I",
                SCRIPT,
                str(tmp_path / "absent"),
                clones[1],
                "--out",
                str(tmp_path / "out"),
            ],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 2
        assert not (tmp_path / "out").exists()


class Test_main:
    def test_accepts_two_clones_and_prints_the_share_and_the_regressions(
        self, clones, tmp_path, capsys
    ):
        """S4: the lines H1 names, over the fixtures."""
        code, _out = run(clones, tmp_path)
        said = capsys.readouterr().out
        assert code == 0
        assert "### agenticseal" in said
        assert "### owlery" in said
        assert "Rounds after a work item's first:" in said
        mine = [
            row["class"]
            for row in rows(_out, "rounds.tsv")
            if row["repo"] == "agenticseal" and row["class"] != "first"
        ]
        share = round(100 * mine.count("should fix") / len(mine))
        assert (
            f"Rounds after a work item's first: {len(mine)}, of which "
            f"`should fix` {mine.count('should fix')} ({share} %)."
        ) in said
        assert "`regression:` lines: 1 over" in said
        assert "- 1700000001-every-class: 1" in said

    def test_a_second_run_writes_the_same_files(self, clones, tmp_path):
        """S5: byte for byte, over the same clones."""
        _code, one = run(clones, tmp_path / "a")
        _code, two = run(clones, tmp_path / "b")
        for name in ("rounds.tsv", "findings.tsv"):
            assert (one / name).read_bytes() == (two / name).read_bytes()

    def test_the_bounds_move_the_window(self, clones, tmp_path):
        """S6: a window that opens after `INSIDE` sorts no round first
        committed then, and reads those it holds."""
        item = "1700000001-every-class"
        _code, out = run(clones, tmp_path / "a", "--since", LATER)
        sorted_here = {
            row["round"] for row in rows(out, "rounds.tsv") if row["item"] == item
        }
        _code, whole = run(clones, tmp_path / "b")
        sorted_whole = {
            row["round"] for row in rows(whole, "rounds.tsv") if row["item"] == item
        }
        assert sorted_here < sorted_whole
        _code, none = run(clones, tmp_path / "c", "--until", BEFORE)
        assert rows(none, "rounds.tsv") == []

    @pytest.mark.parametrize("flag", ["--since", "--until"])
    @pytest.mark.parametrize("value", ["yesterday", "2026-12-16T12:00:00"])
    def test_refuses_a_bound_that_is_no_time_with_exit_2(
        self, clones, tmp_path, flag, value
    ):
        """S6: a word, and a time with no zone."""
        done = subprocess.run(
            [
                sys.executable,
                "-I",
                SCRIPT,
                *clones,
                flag,
                value,
                "--out",
                str(tmp_path / "out"),
            ],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 2
        assert not (tmp_path / "out").exists()


test_census = census_case(TARGET)
