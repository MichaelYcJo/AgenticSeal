"""`skills/verify/scripts/gate_records.py`, one class per function. The memo
and phases reads are driven over a work item written into a
temporary directory; the cases on the records of the #2033 reading hold the
part of each record that makes its fault, copied as the record held it at the
commit its verdict names, Owlery's records among them, which the constants at
the foot of this file carry (#2042, A10). `judged` and `main` run over a
repository one `git fast-import` writes (`history`)."""

import pathlib
import shutil
import subprocess
import sys

import conftest
import pytest
from conftest import (
    census_case,
    commit_everything,
    git,
    git_out,
    git_repo,
    load_module,
    write,
)
from test_gate_base import history
from test_unverified_check import TABLE, none_block, row_block, section

TARGET = "skills/verify/scripts/gate_records.py"

ROOT = pathlib.Path(conftest.ROOT)

records = load_module(ROOT / TARGET, "gate_records_under_test")
R = records.readers()
# The reader of a closed row's `closure:` value, loaded on its own so a case of the
# arm's run names its sentence whatever the arm loads.
CLOSED = load_module(ROOT / "lib" / "closed_row.py", "closed_row_for_the_arm")

ITEM = "agentory/threads/1799000002-a-judged-work-item"
OTHER = "agentory/threads/1799000003-another-work-item"


def routing(branch, implementation="crafter"):
    """A `routing.md` naming BRANCH, its `Implementation` row IMPLEMENTATION."""
    return (
        "| Axis | Answer |\n|---|---|\n"
        "| Review | straight to the PR |\n"
        "| Destination | open the pull request |\n"
        f"| Implementation | {implementation} |\n"
        f"| Branch | {branch} |\n"
    )


def item_at(tmp_path, files):
    """`(item path, rel)`: a work item directory under TMP_PATH holding
    FILES, path to text, the rel its `/`-joined path from TMP_PATH."""
    for rel, text in files.items():
        write(tmp_path / ITEM, rel, text)
    (tmp_path / ITEM).mkdir(parents=True, exist_ok=True)
    return str(tmp_path / ITEM), ITEM


def memo_of(text):
    return f"# Closing memo\n\n{text}"


NOTHING = "## Not verified\n\n" + none_block("the fixture verifies nothing")
# The line of the first block's fence, `answerer:` and `closure:` in
# `memo_of(table(...))`, and the lines between one block's and the next's.
FIRST_LINE = 5
ANSWERER_LINE, CLOSURE_LINE = 8, 10
OPEN_STEP, CLOSED_STEP = 7, 8


def block_of(number, row):
    """The row block of ROW, a line `| <item> | <cell> |` as a record of the
    table's form holds it: an item that opens `closed ` gives a closed
    row whose `closure:` is the second cell."""
    item, cell = row.rstrip("\n")[2:-2].rsplit(" | ", 1)
    if item.startswith("closed "):
        return row_block(number, item[len("closed ") :], "the orchestrator", cell)
    return row_block(number, item, cell)


def table(rows):
    """The `## Not verified` section holding each line of ROWS as a block."""
    return "## Not verified\n\n" + "\n".join(
        block_of(n, row) for n, row in enumerate(rows.strip("\n").split("\n"), 1)
    )


class Test_memo:
    """Each case hands `memo` a work item whose `gaps.md` differs, and reads
    the refusals it returns."""

    @pytest.mark.parametrize(
        ("body", "said"),
        [
            (NOTHING.replace("grounds:", "why:"), "no field of a memo block"),
            (table("| an item | x |").replace("open", "Open"), "a state is"),
            (table("| <item> | <who> |"), "placeholder"),
            (TABLE, "is the head of the table"),
            ("## Not done\n\nnothing\n", "holds no row block"),
            ("## Not verified\n\nall is verified\n", "holds no row block"),
            (NOTHING + "\n" + NOTHING, "a second `unverified: none`"),
            (NOTHING + "\n<!-- a comment -->\n", "comment"),
        ],
    )
    def test_refuses_each_memo_its_reader_refuses(self, tmp_path, body, said):
        """A3, A4: whatever sentence `lib/gaps.py` refuses with is the
        refusal, at the reader's line."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        found = records.memo(R, item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][0] == f"{ITEM}/gaps.md"

    def test_accepts_open_and_closed_rows(self, tmp_path):
        """S2: an open row and a closed row give nothing."""
        body = table(
            "| a run on the real path | the orchestrator |\n"
            "| closed a case | `bin/test` at abc1234 passed |"
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        assert records.memo(R, item, rel) == []

    def test_accepts_a_work_item_with_no_memo(self, tmp_path):
        """S3."""
        item, rel = item_at(tmp_path, {})
        assert records.memo(R, item, rel) == []

    def test_refuses_a_memo_that_is_no_utf8_text(self, tmp_path):
        """S11: a memo that is no UTF-8 text is refused, never read as no
        memo."""
        item, rel = item_at(tmp_path, {})
        (tmp_path / ITEM / "gaps.md").write_bytes(b"## Not verified\n\n\xff\xfe\n")
        found = records.memo(R, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]


def spelt(row, opening):
    """The memo row ROW, as its record holds it, with OPENING and a colon put
    before its second cell."""
    head, cell = row.rstrip("\n")[: -len(" |")].rsplit(" | ", 1)
    return f"{head} | {opening}: {cell} |\n"


class Test_notices:
    def test_accepts_a_fence_like_a_block_and_names_it(self, tmp_path):
        """A5: named at its line, and no refusal."""
        fence = block_of(2, "| b | the broad run |").replace("```aicd", "```AICD")
        body = table("| a | the broad run |") + "\n" + fence
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        ((path, line, said),) = records.notices(R, item, rel)
        assert path == f"{ITEM}/gaps.md" and line == FIRST_LINE + OPEN_STEP
        assert said.startswith("not read: "), said
        assert records.memo(R, item, rel) == []

    def test_refuses_to_name_any_where_no_memo_stands(self, tmp_path):
        item, rel = item_at(tmp_path, {})
        assert records.notices(R, item, rel) == []


class Test_answerers:
    """Each case hands `answerers` a work item whose memo's open rows, and
    the records and the files their coordinates name, differ, and reads the
    refusals it returns at each row's line."""

    def test_refuses_the_row_of_2a7d2e5c_in_no_opening(self, tmp_path):
        """S1 on the record of G4, Owlery's `1797363384` at the target of
        `2a7d2e5c`: the row whose item opens "That a failed run of a
        check of a workflow", its cell as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(table(ROW_2A7D2E5C))})
        found = records.answerers(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", ANSWERER_LINE, R.answerer.UNSPELT)], found

    def test_refuses_the_row_of_2a7d2e5c_spelt_before_the_preflight(self, tmp_path):
        """S2 on the record of G4: the same row with `before the preflight:`
        put before the record's cell."""
        row = spelt(ROW_2A7D2E5C, "before the preflight")
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(table(row))})
        said = records.BEFORE_PREFLIGHT.format(opening="before the preflight")
        found = records.answerers(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", ANSWERER_LINE, said)], found
        assert "closes before the preflight" in said
        assert "closes it with `agentic close-row`" in said
        assert "with `agentic close-row --record`" in said
        assert "opens it again with `agentic open-row --answer later-act`" in said
        assert "on `frame/questions.md` with `agentic close-row --record`" in said
        assert "takes the opening" not in said

    @pytest.mark.parametrize(
        ("plan", "said"),
        [
            (None, "the work item holds no `frame/plan.md`"),
            ("## Judgments of the run\n", "holds no `## Phases`"),
            (
                "## Phases\n\n| Phase | Status |\n|---|---|\n| 1 |\n",
                "the `## Phases` table of `frame/plan.md` is not read: ",
            ),
            (
                "## Phases\n\n"
                "| Phase | Stands on | Delivers | Verified by | Status |\n"
                "|---|---|---|---|---|\n| 1 | nothing | a | b | |\n",
                "the `## Phases` table of `frame/plan.md` holds no phase 2",
            ),
        ],
    )
    def test_refuses_each_later_act_row_whose_phase_does_not_resolve(
        self, tmp_path, plan, said
    ):
        """S4's members: no `frame/plan.md`, no `## Phases` section, a table
        the reader of `agentic path` refuses, and no phase 2."""
        files = {"gaps.md": memo_of(table("| a promise | a later act, phase 2 |\n"))}
        if plan is not None:
            files["frame/plan.md"] = f"# Implementation Plan: a fixture\n\n{plan}"
        item, rel = item_at(tmp_path, files)
        found = records.answerers(R, str(tmp_path), item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][2].startswith("`a later act, phase 2`: "), found

    @pytest.mark.parametrize(
        ("path", "said"),
        [
            (".github/workflows/absent.yml", "no file stands at "),
            (".github/workflows", "a directory, and no file, stands at "),
            ("../outside.yml", "leaves the repository"),
            ("/etc/hosts", "leaves the repository"),
        ],
    )
    def test_refuses_each_checks_row_whose_workflow_does_not_stand(
        self, tmp_path, path, said
    ):
        """S5's members: nothing at the path, a directory at it, and a path
        that leaves the repository, upward or from the root of the disk."""
        root = tmp_path / "repo"
        write(root, ".github/workflows/test.yml", "on: pull_request\n")
        write(tmp_path, "outside.yml", "on: pull_request\n")
        cell = f"the pull request checks, `{path}`: the job `windows`"
        files = {"gaps.md": memo_of(table(f"| a platform's cases | {cell} |\n"))}
        item, rel = item_at(root, files)
        found = records.answerers(R, str(root), item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][2].startswith(f"`` the pull request checks, `{path}` ``: "), (
            found
        )

    def test_accepts_each_row_that_may_stand(self, tmp_path):
        """S6: the broad run's row, with or without a colon and words, and a
        row of each other kind whose coordinate resolves."""
        write(tmp_path, ".github/workflows/test.yml", "on: pull_request\n")
        rows = (
            "| the suite | the broad run |\n"
            "| the lint | the broad run: the orchestrator |\n"
            "| a promise | a later act, phase 1: the settle |\n"
            "| a platform | the pull request checks, `.github/workflows/test.yml` |\n"
        )
        plan = HEADER + "| 1 | nothing | a | b | |\n"
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(table(rows)),
                "frame/plan.md": plan_of(plan),
            },
        )
        assert records.answerers(R, str(tmp_path), item, rel) == []

    @pytest.mark.parametrize(
        "body",
        [
            table("| closed a run | `bin/test` at abc1234 passed |\n"),
            table("| closed a run | the orchestrator |\n"),
            NOTHING,
            None,
        ],
    )
    def test_accepts_what_the_read_does_not_reach(self, tmp_path, body):
        """S7: a closed row with a `closure:` of any wording, the none
        block, and a work item with no memo."""
        files = {} if body is None else {"gaps.md": memo_of(body)}
        item, rel = item_at(tmp_path, files)
        assert records.answerers(R, str(tmp_path), item, rel) == []

    def test_refuses_the_row_of_a0eced7d_spelt_a_person_and_each_value_that_names_one(
        self, tmp_path
    ):
        """S8 on the record of G4, Owlery's `1797457420` at the target of
        `a0eced7d`: its open row spelt `a person, Q1:`, and the same row's
        `answerer:` value spelt `a person`, each refused as a value that holds
        none of the openings, with a `frame/questions.md` that holds a row Q1 for a
        person, since a person's item stands in that file alone."""
        questions = (
            "| # | Summary | Question | Who can answer | Options & what each "
            "implies | Default until answered | Status |\n|---|---|---|---|---|---|---|\n"
            "| Q1 | s | q? | a person | **a** or **b** | **a** | open |\n"
        )
        for cell in ("a person, Q1", "a person"):
            files = {
                "gaps.md": memo_of(table(spelt(ROW_A0ECED7D, cell))),
                "frame/questions.md": f"# Questions\n\n{questions}",
            }
            item, rel = item_at(tmp_path, files)
            found = records.answerers(R, str(tmp_path), item, rel)
            assert found == [(f"{ITEM}/gaps.md", ANSWERER_LINE, R.answerer.UNSPELT)], (
                cell,
                found,
            )

    def test_refuses_each_of_several_rows_at_its_own_line(self, tmp_path):
        """S8, with the memo's reader's refusal of another block, which leaves
        the rows that parse read."""
        rows = (
            "| a run | the orchestrator |\n"
            "| the suite | the broad run |\n"
            "| a case | before the preflight: the proofer |\n"
            "| a promise | a later act, phase 3 |"
        )
        body = table(rows) + "\n" + row_block(9, "x", "y").replace("open", "Open")
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        found = records.answerers(R, str(tmp_path), item, rel)
        assert [(line, said[:17]) for _p, line, said in found] == [
            (ANSWERER_LINE, R.answerer.UNSPELT[:17]),
            (ANSWERER_LINE + 2 * OPEN_STEP, records.BEFORE_PREFLIGHT[:17]),
            (ANSWERER_LINE + 3 * OPEN_STEP, "`a later act, pha"),
        ], found


# Two commit objects whose names share the first 7 digits, `37ffcff`: each a
# root commit of the empty tree, by `a <a@example.com>` at the epoch, whose
# message is the number. Found by hashing such commits for the numbers from 0
# up, so a repository that holds both reads `37ffcff` as more than one commit.
TWINS = ("13225", "16791")
TWIN = "37ffcff"
# Two blobs whose names share the first 7 digits, `51d2738`: the texts below,
# found the same way, so a name can list more than one object and no commit.
BLOBS = ("4827\n", "11742\n")
BLOB = "51d2738"
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def committed(repo, message):
    """REPO's HEAD after a commit of everything, MESSAGE its subject."""
    git(repo, "add", "-A")
    git(
        repo,
        "-c",
        "user.email=e@example.com",
        "-c",
        "user.name=e",
        "commit",
        "-qm",
        message,
    )
    return git_out(repo, "rev-parse", "HEAD")


def twin(number):
    """The body of the commit object of `TWINS` whose message is NUMBER."""
    return (
        f"tree {EMPTY_TREE}\nauthor a <a@example.com> 0 +0000\n"
        f"committer a <a@example.com> 0 +0000\n\n{number}\n"
    )


def stored(root, kind, body):
    """The name of the object of KIND whose content is BODY, written into
    ROOT's objects. BODY goes in as bytes, so no platform turns its line
    ends into others and the name stays the one `TWINS` and `BLOBS` name."""
    done = subprocess.run(
        ["git", "-C", str(root), "hash-object", "-t", kind, "-w", "--stdin"],
        input=body.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    return done.stdout.decode("utf-8").strip()


@pytest.fixture
def commits(tmp_path):
    """`(root, item, rel, names)`: a repository at TMP_PATH whose `main`
    holds BASE and, after it, HEAD; whose branch `side`, cut from BASE,
    holds OFF, which HEAD does not descend from; and whose objects hold the
    two commits of `TWINS`. NAMES maps each of `base`, `head`, `off` and the
    twins to its full name. The work item's directory stands, empty."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    write(root, "agentory/README.md", conftest.ROOT_MARKER + "\n")
    names = {"base": committed(root, "base")}
    git(root, "checkout", "-q", "-b", "side")
    write(root, "side.txt", "side\n")
    names["off"] = committed(root, "off")
    git(root, "checkout", "-q", "main")
    write(root, "main.txt", "main\n")
    names["head"] = committed(root, "head")
    for number in TWINS:
        names[number] = stored(root, "commit", twin(number))
    for text in BLOBS:
        stored(root, "blob", text)
    # The empty tree stored, so `rev-parse --disambiguate` lists it.
    subprocess.run(
        ["git", "-C", str(root), "mktree"], input=b"", capture_output=True, check=True
    )
    (root / ITEM).mkdir(parents=True)
    return str(root), str(root / ITEM), ITEM, names


# --- a later part of a work item, whose earlier part merged (#2145) -----------

MEMO = f"{ITEM}/gaps.md"
RUN = "ran `bin/test` at `{}`"


def closed_row(commit, item="a run", number=1):
    """A closed row of ITEM whose run is at COMMIT."""
    return row_block(number, item, "the orchestrator", RUN.format(commit[:12]))


def memo_with(*rows):
    return memo_of(section(*rows))


def later_part(root, how, earlier=closed_row, later=None):
    """A repository at ROOT whose `feature/x` ran at a commit of its own,
    holds the memo EARLIER gives of it, and merged into `main` by HOW, `squash`
    or `rebase`, and was deleted; `feature/y`, checked out, is cut from `main`,
    names itself in `routing.md`, and where LATER is given holds the memo it
    gives of the run's commit and a commit no branch holds. The run's
    commit."""
    d = git_repo(root)
    git_out(d, "branch", "-m", "main")
    write(d, "agentory/README.md", conftest.ROOT_MARKER + "\n")
    commit_everything(d, "the records root")
    git_out(d, "switch", "-q", "-c", "feature/x")
    write(d, "code.txt", "code\n")
    ran = commit_everything(d, "the earlier part's code")
    write(d, f"{ITEM}/routing.md", routing("feature/x", "the session"))
    write(d, MEMO, memo_with(earlier(ran)))
    commit_everything(d, "the earlier part's records")
    git_out(d, "switch", "-q", "main")
    if how == "squash":
        git_out(d, "merge", "--squash", "-q", "feature/x")
        commit_everything(d, "the earlier part (#1)")
    else:
        write(d, "base.txt", "the base moved\n")
        commit_everything(d, "the base moves")
        git_out(d, "switch", "-q", "feature/x")
        git_out(d, "rebase", "-q", "main")
        git_out(d, "switch", "-q", "main")
        git_out(d, "merge", "-q", "--ff-only", "feature/x")
    git_out(d, "branch", "-q", "-D", "feature/x")
    git_out(d, "switch", "-q", "-c", "feature/y")
    write(d, f"{ITEM}/routing.md", routing("feature/y", "the session"))
    if later:
        off = git_out(d, "commit-tree", "HEAD^{tree}", "-m", "no branch holds it")
        write(d, MEMO, memo_with(*later(ran, off)))
    commit_everything(d, "the later part")
    return ran


def arm(root):
    """The arm run as a command over ROOT against `main`: `(code, out)`."""
    done = subprocess.run(
        [sys.executable, str(ROOT / TARGET), "--base", "main", "--root", str(root)],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    return done.returncode, done.stdout + done.stderr


class Test_closings:
    """Each case hands `closings` a work item whose memo's closed rows, and
    the commits and the records their coordinates name, differ, and reads
    the refusals it returns at each row's line."""

    def test_refuses_the_row_of_dd24fcfd_reason_3_in_no_opening(self, tmp_path):
        """S1 on the record of G2, Owlery's `1797542348` at the target of
        `dd24fcfd`: the closed row whose cell opens "Answered by the case
        of", as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(table(ROW_DD24FCFD))})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", CLOSURE_LINE, R.closed.UNSPELT)], found

    def test_refuses_the_row_of_56ccd756_reason_2_in_no_opening(self, tmp_path):
        """S1 on the record of G2, Owlery's `1797573812` at the target of
        `56ccd756`: the closed row whose cell opens "Answered by the
        orchestrator's run on the real path", as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(table(ROW_56CCD756))})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", CLOSURE_LINE, R.closed.UNSPELT)], found

    def test_refuses_a_row_that_names_nothing_and_one_in_prose(self, tmp_path):
        """S1's third input, a `closure:` value that names nothing, as the answerer left
        in place, and the closed row the arm's cases held before the
        openings, each at its own line."""
        rows = (
            "| closed a run | the orchestrator |\n"
            "| closed a case | `bin/test` at abc1234 passed |\n"
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(table(rows))})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [
            (f"{ITEM}/gaps.md", CLOSURE_LINE, R.closed.UNSPELT),
            (f"{ITEM}/gaps.md", CLOSURE_LINE + CLOSED_STEP, R.closed.UNSPELT),
        ], found

    @pytest.mark.parametrize("name", ["head", "base"])
    @pytest.mark.parametrize("digits", [7, 40])
    def test_accepts_a_run_at_head_or_a_commit_head_descends_from(
        self, commits, name, digits
    ):
        """S2: a commit that is HEAD, or that HEAD descends from, by a name of
        7 digits or of 40, with or without the writer's words."""
        root, item, rel, names = commits
        commit = names[name][:digits]
        rows = (
            f"| closed a case | ran `bin/test x.py -q` at `{commit}` |\n"
            f"| closed another | ran `bin/test` at `{commit}`: exit 0 |\n"
        )
        write(root + "/" + rel, "gaps.md", memo_of(table(rows)))
        assert records.closings(R, root, item, rel) == []

    @pytest.mark.parametrize(
        ("name", "said"),
        [
            ("abcdef1", "git reads `abcdef1` as no commit of this repository"),
            (EMPTY_TREE[:7], f"git reads `{EMPTY_TREE[:7]}` as no commit of"),
            (BLOB, f"git reads `{BLOB}` as no commit of this repository"),
            (TWIN, f"git reads `{TWIN}` as more than one commit: "),
            ("off", "HEAD does not descend from `"),
        ],
        ids=["no object", "a tree", "two blobs", "two commits", "off the branch"],
    )
    def test_refuses_a_commit_the_branch_does_not_hold(self, commits, name, said):
        """S2's refusals: a name git reads as no commit, an object that is no
        commit and two objects that are none among them; one it reads as
        more than one, each named; and
        a commit HEAD does not descend from. The line names the opening and
        the commit."""
        root, item, rel, names = commits
        commit = names[name][:7] if name in names else name
        cell = f"ran `bin/test` at `{commit}`"
        write(root + "/" + rel, "gaps.md", memo_of(table(f"| closed a | {cell} |\n")))
        found = records.closings(R, root, item, rel)
        assert [(path, line) for path, line, _s in found] == [
            (f"{ITEM}/gaps.md", CLOSURE_LINE)
        ]
        assert found[0][2].startswith(f"`` {cell} ``: {said}"), found
        assert found[0][2].endswith(records.RAN_NAMES), found
        if name == TWIN:
            for number in TWINS:
                assert f"`{names[number]}`" in found[0][2], found

    def test_refuses_a_commit_where_git_gives_no_answer(self, commits, monkeypatch):
        """S6: where git gives no answer for the work item's checkout, the
        row's commit is named as not read, and the arm never passes it."""
        root, item, rel, names = commits
        cell = f"ran `bin/test` at `{names['head'][:7]}`"
        write(root + "/" + rel, "gaps.md", memo_of(table(f"| closed a | {cell} |\n")))

        def unanswered(_root, *args, **_kwargs):
            raise R.gitcmd.Unrun(["git", *args], "`git rev-parse` did not finish")

        monkeypatch.setattr(R.gitcmd, "git", unanswered)
        found = records.closings(R, root, item, rel)
        said = records.COMMIT_UNREAD.format(
            commit=names["head"][:7], line="`git rev-parse` did not finish"
        )
        assert [(line, said in s) for _p, line, s in found] == [(CLOSURE_LINE, True)], (
            found
        )

    def test_refuses_a_commit_where_git_exits_with_no_answer(self, tmp_path):
        """S6: a git command that exits with a code that is no answer names
        the commit as not read: `rev-parse` where the checkout is no
        repository, and `merge-base` where HEAD names no commit yet."""
        cell = f"ran `bin/test` at `{TWIN}`"
        files = {"gaps.md": memo_of(table(f"| closed a | {cell} |\n"))}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        said = f"`{TWIN}` is not read, since git gave no answer: "
        assert [(line, said in s) for _p, line, s in found] == [(CLOSURE_LINE, True)], (
            found
        )
        assert "rev-parse" in found[0][2], found
        git(tmp_path, "init", "-q")
        stored(tmp_path, "commit", twin(TWINS[0]))
        found = records.closings(R, str(tmp_path), item, rel)
        said = f"`{TWIN}` is not read, since git gave no answer: "
        assert [(line, said in s) for _p, line, s in found] == [(CLOSURE_LINE, True)], (
            found
        )
        assert "merge-base" in found[0][2], found

    def test_accepts_a_record_that_stands_in_the_work_item(self, tmp_path):
        """S3, S8: a file at the path under the work item's directory, at its
        top or deeper, with or without the writer's words, and a person's
        row closed `recorded in `frame/questions.md``."""
        rows = (
            "| closed the suite | recorded in `trail/gate.md` |\n"
            "| closed a move | recorded in `frame/plan.md`: the row of 2026-12-20 |\n"
            "| closed a person's item | recorded in `frame/questions.md` |\n"
        )
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(table(rows)),
                "trail/gate.md": "# gate\n",
                "frame/plan.md": "# plan\n",
                "frame/questions.md": "# questions\n",
            },
        )
        assert records.closings(R, str(tmp_path), item, rel) == []

    @pytest.mark.parametrize(
        ("path", "said"),
        [
            ("trail/absent.md", "no file stands at `trail/absent.md`"),
            ("trail", "a directory, and no file, stands at `trail`"),
            ("../outside.md", "`../outside.md` leaves the work item's directory"),
            ("/etc/hosts", "`/etc/hosts` leaves the work item's directory"),
            ("\\etc\\hosts", "`\\etc\\hosts` leaves the work item's directory"),
            ("gaps.md", "`gaps.md` is the memo's own path"),
            ("frame/../gaps.md", "`frame/../gaps.md` is the memo's own path"),
        ],
    )
    def test_refuses_a_record_that_does_not_stand(self, tmp_path, path, said):
        """S3's refusals: nothing at the path, a directory at it, a path
        that leaves the work item's directory, upward or from the root of
        the disk, and the memo's own path. The line names the opening and
        the path."""
        write(tmp_path / ITEM, "trail/gate.md", "# gate\n")
        write(tmp_path / ITEM, "frame/plan.md", "# plan\n")
        write(tmp_path, f"{ITEM}/../outside.md", "# outside\n")
        cell = f"recorded in `{path}`"
        files = {"gaps.md": memo_of(table(f"| closed a | {cell}: words |\n"))}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        assert [(path, line) for path, line, _s in found] == [
            (f"{ITEM}/gaps.md", CLOSURE_LINE)
        ]
        assert found[0][2].startswith(f"`` {cell} ``: {said}"), found
        assert found[0][2].endswith(records.RECORDED_NAMES), found

    def test_refuses_the_memo_named_in_another_case(self, tmp_path):
        """S3: `GAPS.md` is the memo where the file system folds case, and
        names no file where it does not; the row is refused on either."""
        cell = "recorded in `GAPS.md`"
        files = {"gaps.md": memo_of(table(f"| closed a | {cell}: words |\n"))}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        assert [(path, line) for path, line, _s in found] == [
            (f"{ITEM}/gaps.md", CLOSURE_LINE)
        ]
        folds = (tmp_path / ITEM / "GAPS.md").is_file()
        said = (
            "`GAPS.md` is the memo's own path"
            if folds
            else "no file stands at `GAPS.md`"
        )
        assert said in found[0][2], found

    @pytest.mark.parametrize(
        "body",
        [table("| a run | the orchestrator |"), NOTHING, None],
    )
    def test_accepts_what_the_read_does_not_reach(self, tmp_path, body):
        """S5: an open row, the none block, and a work item with no memo give
        nothing here."""
        files = {} if body is None else {"gaps.md": memo_of(body)}
        item, rel = item_at(tmp_path, files)
        assert records.closings(R, str(tmp_path), item, rel) == []

    def test_refuses_each_closed_row_beside_a_memo_its_reader_refuses(self, tmp_path):
        """S5: a closed row is read whatever else the memo's reader refuses
        in the memo, as an open row is."""
        body = (
            table("| closed a run | the orchestrator |")
            + "\n"
            + row_block(9, "x", "y").replace("open", "Open")
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", CLOSURE_LINE, R.closed.UNSPELT)], found

    # A later part of a work item, whose earlier part merged (#2145, H3).

    @pytest.mark.parametrize("how", ["squash", "rebase"])
    def test_accepts_the_earlier_parts_row(self, tmp_path, how):
        """S11: after a squash and after a rebase."""
        root = tmp_path / "r"
        ran = later_part(root, how)
        assert git(
            root, "merge-base", "--is-ancestor", ran, "HEAD", check=False
        ).returncode
        code, out = arm(root)
        assert (code, out.splitlines()) == (0, [records.READ.format(item=ITEM)]), out

    @pytest.mark.parametrize("how", ["squash", "rebase"])
    def test_accepts_the_earlier_parts_row_in_a_clone_that_lacks_the_commit(
        self, tmp_path, how
    ):
        """S11: CI's clone once the earlier branch is deleted."""
        root, clone = tmp_path / "r", tmp_path / "clone"
        ran = later_part(root, how)
        subprocess.run(
            ["git", "clone", "-q", "--no-local", str(root), str(clone)], check=True
        )
        git(clone, "branch", "main", "origin/main")
        assert git(clone, "cat-file", "-e", ran, check=False).returncode
        code, out = arm(clone)
        assert code == 0, out

    @pytest.mark.parametrize(
        ("earlier", "later", "said"),
        [
            (
                closed_row,
                lambda ran, off: [closed_row(ran, item="another run")],
                "as no commit|does not descend",
            ),
            (closed_row, lambda ran, off: [closed_row(off)], "does not descend"),
            (
                closed_row,
                lambda ran, off: [closed_row(ran), closed_row(off, "added", 2)],
                "does not descend",
            ),
            (
                lambda ran: row_block(1, "a run", "the orchestrator"),
                lambda ran, off: [closed_row(off)],
                "does not descend",
            ),
        ],
        ids=["the item", "the closure", "a row added", "a row the base holds open"],
    )
    def test_refuses_a_row_the_base_does_not_hold(self, tmp_path, earlier, later, said):
        """S12: today's words."""
        root = tmp_path / "r"
        later_part(root, "squash", earlier, later)
        code, out = arm(root)
        assert code == 1, out
        (line,) = out.splitlines()
        assert line.startswith(f"{MEMO}:") and records.RAN_NAMES in line, out
        assert any(word in line for word in said.split("|")), out

    def test_refuses_a_row_of_a_shared_memo_the_reader_refuses(self, tmp_path):
        """A shared copy with a line its reader refuses holds nothing, though
        the later part repaired the line."""

        def broken(ran):
            return closed_row(ran) + "\n```aicd\nunverified: 2\n```\n"

        root = tmp_path / "r"
        later_part(root, "squash", broken, lambda ran, off: [closed_row(ran)])
        code, out = arm(root)
        assert code == 1 and records.RAN_NAMES in out, out

    @pytest.mark.parametrize("answer", ["non-zero", "none"])
    def test_refuses_the_row_where_git_gives_the_new_reading_no_answer(
        self, tmp_path, monkeypatch, answer
    ):
        """S15: a `merge-base --all` that exits non-zero leaves today's refusal,
        and one that does not answer names the commit as not read."""
        root = tmp_path / "r"
        later_part(root, "squash")
        real = R.gitcmd.git

        def planted(where, *args, **kwargs):
            if args[:2] != ("merge-base", "--all"):
                return real(where, *args, **kwargs)
            if answer == "none":
                raise R.gitcmd.Unrun(["git", *args], "planted: no answer")
            return subprocess.CompletedProcess(["git"], 128, "", "")

        monkeypatch.setattr(R.gitcmd, "git", planted)
        item = str(root / ITEM)
        found = records.closings(R, str(root), item, ITEM, "main")
        said = "does not descend from" if answer == "non-zero" else "planted: no answer"
        assert len(found) == 1 and said in found[0][2], found


def plan_of(phases):
    return f"# Implementation Plan: a fixture\n\n{phases}"


HEADER = (
    "## Phases\n\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
)


class Test_phases:
    """Each case hands `phases` a work item whose plan, phase records and
    `routing.md` differ, and reads the refusals it returns."""

    def test_refuses_the_table_of_bff8bbe4_that_lost_a_separator(self, tmp_path):
        """S4 on the record of G5, Owlery's `1797234242` at the target of
        `bff8bbe4`: phase 1's row lost a cell separator."""
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(PHASES_BFF8BBE4)})
        found = records.phases(R, item, rel)
        assert len(found) == 1, found
        path, line, said = found[0]
        assert (path, line) == (f"{ITEM}/frame/plan.md", 0)
        assert "table that stops at `| 1 | nothing |" in said, said

    def test_refuses_a_second_phases_section(self, tmp_path):
        """S4's other member: a second section. A row of too few cells is the
        member the case on `bff8bbe4` holds."""
        plan = HEADER + "| 1 | nothing | a | b | |\n\n" + HEADER
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(plan)})
        found = records.phases(R, item, rel)
        assert len(found) == 1 and "two `## Phases`" in found[0][2], found

    def test_refuses_the_record_of_dd24fcfd_whose_status_cell_is_empty(self, tmp_path):
        """S5 on the record of G6, Owlery's `1797542348` at the target of
        `dd24fcfd`: `trail/phases/phase-1.md` stands, and the commit stands in
        the `Verified by` cell with the `Status` cell empty."""
        item, rel = item_at(
            tmp_path,
            {
                "frame/plan.md": plan_of(PHASES_DD24FCFD),
                "trail/phases/phase-1.md": "# Phase 1\n",
                "routing.md": routing("fix/1351"),
            },
        )
        assert records.phases(R, item, rel) == [
            (
                f"{ITEM}/frame/plan.md",
                0,
                records.EMPTY_STATUS.format(number=1, record="trail/phases/phase-1.md"),
            )
        ]

    def test_accepts_a_deferred_status_cell_whether_or_not_its_record_stands(
        self, tmp_path
    ):
        """S5: a cell reading `deferred #N` is not refused, whether or not its
        record stands. A cell of another shape with no record under a
        `crafter` route is the case on `402765c4`, and the arm reads it with
        its record by the rule it reads this cell by."""
        plan = HEADER + "| 1 | nothing | a | b | deferred #12 |\n"
        item, rel = item_at(
            tmp_path,
            {"frame/plan.md": plan_of(plan), "routing.md": routing("b")},
        )
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "trail/phases/phase-1.md", "# Phase 1\n")
        assert records.phases(R, item, rel) == []

    def test_accepts_the_status_cell_of_402765c4_as_no_commit(self, tmp_path):
        """S6 on the record of G6, Owlery's `1797310251` at the target of
        `402765c4`, under a `crafter` route with no phase record: its cell
        reads ``built `fd8fc6af8`, fixed `de4760825` ``, which `agentic path`
        reads as no commit, so S6 refuses nothing there."""
        item, rel = item_at(
            tmp_path,
            {
                "frame/plan.md": plan_of(PHASES_402765C4),
                "routing.md": routing("fix/1281"),
            },
        )
        assert records.phases(R, item, rel) == []

    def test_refuses_a_commit_with_no_record_under_a_crafter_route(self, tmp_path):
        """S6: the row of `402765c4` with its cell as `agentic path` reads a
        commit, under a `crafter` route with no phase record, is refused, and
        under `the session` it is not."""
        plan = PHASES_402765C4.replace(
            "built `fd8fc6af8`, fixed `de4760825`", "de4760825"
        )
        item, rel = item_at(
            tmp_path,
            {"frame/plan.md": plan_of(plan), "routing.md": routing("fix/1281")},
        )
        said = records.NO_RECORD.format(
            number=1, commit="de4760825", record="trail/phases/phase-1.md"
        )
        assert records.phases(R, item, rel) == [(f"{ITEM}/frame/plan.md", 0, said)]
        write(tmp_path / ITEM, "routing.md", routing("fix/1281", "the session"))
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "routing.md", "not a declaration\n")
        assert records.phases(R, item, rel) == []

    def test_accepts_a_work_item_with_no_plan_or_no_phases_section(self, tmp_path):
        item, rel = item_at(tmp_path, {"routing.md": routing("b")})
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "frame/plan.md", plan_of("## Judgments of the run\n"))
        assert records.phases(R, item, rel) == []

    def test_refuses_a_plan_that_is_no_utf8_text(self, tmp_path):
        """S11."""
        item, rel = item_at(tmp_path, {})
        (tmp_path / ITEM / "frame").mkdir()
        (tmp_path / ITEM / "frame" / "plan.md").write_bytes(b"## Phases\n\xff\n")
        found = records.phases(R, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]

    def test_refuses_a_routing_md_that_is_no_utf8_text(self, tmp_path):
        """S11: a `routing.md` that is no UTF-8 text is refused beside a plan
        that reads, never read as an `Implementation` row of another answer."""
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(HEADER)})
        (tmp_path / ITEM / "routing.md").write_bytes(b"| Implementation | \xff |\n")
        found = records.phases(R, item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/routing.md", 0)]
        assert "cannot be read as UTF-8 text" in found[0][2]


ONE_PHASE = plan_of(HEADER + "| 1 | nothing | a | b | |\n")


def no_frame(missing):
    """The one line the arm gives a `crafter` work item that holds no frame,
    MISSING naming each thing that is missing, as the arm words each."""
    return [
        (
            f"{ITEM}/routing.md",
            0,
            records.NO_FRAME.format(answer="crafter", missing="; ".join(missing)),
        )
    ]


class Test_frames:
    """Each case hands `frames` a work item whose `routing.md` and frame
    differ, and reads the line it returns (S4, H4)."""

    DESIGN = records.NO_DESIGN.format(design="frame/design.md")
    PLAN = records.NO_PLAN.format(plan="frame/plan.md")
    PHASES = records.NO_PHASES.format(plan="frame/plan.md")
    ROWS = records.NO_ROWS.format(plan="frame/plan.md")

    @pytest.mark.parametrize(
        ("files", "missing"),
        [
            ({}, [DESIGN, PLAN]),
            ({"frame/design.md": "# Design\n"}, [PLAN]),
            ({"frame/plan.md": ONE_PHASE}, [DESIGN]),
            (
                {
                    "frame/design.md": "# Design\n",
                    "frame/plan.md": plan_of("## Scope\n"),
                },
                [PHASES],
            ),
            (
                {"frame/design.md": "# Design\n", "frame/plan.md": plan_of(HEADER)},
                [ROWS],
            ),
        ],
        ids=["no frame", "no plan", "no design", "no phases section", "no phase row"],
    )
    def test_refuses_a_crafter_route_with_no_frame_in_one_line_naming_what_is_missing(
        self, tmp_path, files, missing
    ):
        """S4: the line is at `routing.md`, names the row's answer, and lists
        each part of the frame that is missing."""
        item, rel = item_at(tmp_path, {"routing.md": routing("b"), **files})
        assert records.frames(R, item, rel) == no_frame(missing)

    def test_accepts_a_crafter_route_with_a_frame_of_one_phase_row(self, tmp_path):
        """S4: a frame whose table holds one phase row, whatever its Status
        cell holds, is no refusal."""
        item, rel = item_at(
            tmp_path,
            {
                "routing.md": routing("b"),
                "frame/design.md": "# Design\n",
                "frame/plan.md": ONE_PHASE,
            },
        )
        assert records.frames(R, item, rel) == []

    @pytest.mark.parametrize(
        "implementation", ["the session", "framer", "", "crafter or the session"]
    )
    def test_accepts_every_other_answer_with_no_frame(self, tmp_path, implementation):
        """S4: `the session` and an answer `lib/routing.py` reads as none
        decide nothing."""
        item, rel = item_at(tmp_path, {"routing.md": routing("b", implementation)})
        assert records.frames(R, item, rel) == []

    def test_accepts_a_work_item_with_no_implementation_row_or_no_routing(
        self, tmp_path
    ):
        """S4: no `Implementation` row, an absent `routing.md` and one that is
        no declaration decide nothing."""
        item, rel = item_at(tmp_path, {})
        assert records.frames(R, item, rel) == []
        write(tmp_path / ITEM, "routing.md", "| Review | straight to the PR |\n")
        assert records.frames(R, item, rel) == []
        write(tmp_path / ITEM, "routing.md", "not a declaration\n")
        assert records.frames(R, item, rel) == []

    def test_leaves_a_table_its_reader_refuses_to_the_phases_read(self, tmp_path):
        """S4: a plan whose table `run_path.py#_plan` refuses, and one that is
        no UTF-8 text, give no second line here: `phases` names each."""
        item, rel = item_at(
            tmp_path,
            {
                "routing.md": routing("b"),
                "frame/design.md": "# Design\n",
                "frame/plan.md": plan_of(HEADER + "| 1 | x |\n"),
            },
        )
        assert records.frames(R, item, rel) == []
        assert len(records.phases(R, item, rel)) == 1
        (tmp_path / ITEM / "frame" / "plan.md").write_bytes(b"## Phases\n\xff\n")
        assert records.frames(R, item, rel) == []

    def test_refuses_a_routing_md_that_is_no_utf8_text_in_no_line_here(self, tmp_path):
        """S4: `phases` refuses such a `routing.md`; `frames` reads it as no
        answer, and so adds no line."""
        item, rel = item_at(tmp_path, {})
        (tmp_path / ITEM / "routing.md").write_bytes(b"| Implementation | \xff |\n")
        assert records.frames(R, item, rel) == []


# --- the work items, and the run --------------------------------------------


@pytest.fixture(scope="module")
def _judged_template(tmp_path_factory):
    """A repository on `feature`, cut from `base`, whose commits add the
    `routing.md` of ITEM naming `feature`, change OTHER's, which names
    `elsewhere`, and remove a third work item's, which stood at `base`."""
    repo = tmp_path_factory.mktemp("judged") / "repo"
    gone = "agentory/threads/1799000004-a-settled-work-item"
    history(
        repo,
        (
            "base",
            None,
            {
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{OTHER}/routing.md": routing("elsewhere"),
                f"{gone}/routing.md": routing("gone"),
            },
        ),
        (
            "feature",
            "base",
            {
                f"{ITEM}/routing.md": routing("feature"),
                f"{ITEM}/frame/design.md": "# Design: a fixture\n",
                f"{ITEM}/frame/plan.md": plan_of(
                    HEADER + "| 1 | nothing | a | b | |\n"
                ),
                f"{OTHER}/routing.md": routing("elsewhere", "the session"),
            },
        ),
        head="feature",
    )
    git(repo, "rm", "-q", "-r", gone)
    git(
        repo,
        "-c",
        "user.email=e@example.com",
        "-c",
        "user.name=e",
        "commit",
        "-qm",
        "settle",
    )
    return repo


@pytest.fixture
def judged_repo(tmp_path, _judged_template):
    repo = tmp_path / "repo"
    shutil.copytree(_judged_template, repo)
    return repo


class Test_judged:
    """Both cases read the same repository; they differ by the base, which
    decides which declarations the branch's own commits changed."""

    def test_accepts_the_branchs_own_item_and_each_its_commits_changed(
        self, _judged_template
    ):
        """S9: several judged work items are each read, and one a settle
        removed, which git does not carry at HEAD, is not."""
        items, why = records.judged(R, str(_judged_template), "base")
        assert items == [ITEM, OTHER], items
        assert why == ""

    def test_refuses_every_item_where_no_declaration_names_the_branch(
        self, judged_repo
    ):
        """S9: on a branch no `routing.md` names, against HEAD, none is judged,
        and the chain check's sentence says why."""
        git(judged_repo, "checkout", "-q", "-b", "unnamed")
        items, why = records.judged(R, str(judged_repo), "HEAD")
        assert items == [] and "declared neither way" in why, (items, why)

    def test_refuses_a_base_git_gives_no_diff_against(self, _judged_template):
        with pytest.raises(records.Unread) as raised:
            records.judged(R, str(_judged_template), "0" * 40)
        assert str(raised.value) == records.NO_DIFF.format(base="0" * 40)


class Test_main:
    """Each case runs the arm over a copy of one repository, whose records
    differ."""

    def test_accepts_judged_items_with_nothing_refused(self, judged_repo, capsys):
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out
        assert code == 0, out
        assert out.splitlines() == [
            records.READ.format(item=ITEM),
            records.READ.format(item=OTHER),
        ]

    def test_accepts_a_design_whose_operations_the_tree_does_not_hold(
        self, judged_repo, capsys
    ):
        """S5: a design in the operation form an older release wrote, its
        `add` naming a document the tree lacks and a `to` no document holds,
        is read by no arm, so the run passes with each item's line alone.
        Seen red against the arm that read `## Rule changes` before #2069,
        which refused the `add` at its line."""
        design = (
            "# Design: a fixture\n\n## Rule changes\n\n- add\n"
            "  file: docs/absent.md\n  to: a rule no document holds\n"
        )
        write(judged_repo / ITEM, "frame/design.md", design)
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out
        assert code == 0, out
        assert out.splitlines() == [
            records.READ.format(item=ITEM),
            records.READ.format(item=OTHER),
        ]

    def test_accepts_a_fence_like_a_block_and_prints_it_beside_each_item(
        self, judged_repo, capsys
    ):
        """A5: the fence is printed at its line, and the run still passes."""
        fence = block_of(2, "| b | the broad run |").replace("```aicd", "```AICD")
        body = table("| a | the broad run |") + "\n" + fence
        write(judged_repo / ITEM, "gaps.md", memo_of(body))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out
        assert code == 0, out
        assert f"{ITEM}/gaps.md:" in out and "not read: " in out, out

    def test_refuses_each_record_of_each_judged_item_and_exits_1(
        self, judged_repo, capsys
    ):
        """H1: one line for each refusal, naming the record by its path and
        the reader's line where it gives one; exit 1."""
        write(
            judged_repo / ITEM,
            "gaps.md",
            memo_of(table("| a | b |").replace("open", "Open")),
        )
        write(judged_repo / OTHER, "frame/plan.md", plan_of(HEADER + "| 1 | x |\n"))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert code == 1, out
        assert out[0].startswith(f"{ITEM}/gaps.md:{FIRST_LINE + 4}: "), out
        assert out[1].startswith(f"{OTHER}/frame/plan.md: has a "), out
        assert len(out) == 2, out

    def test_refuses_an_unspelt_row_of_a_judged_item_and_no_merged_ones(
        self, judged_repo, capsys
    ):
        """S9, H2: against HEAD the branch's own work item is judged, and a
        work item already merged at HEAD, whose open rows are prose, is not.
        The judged item's prose row is one line at its line of the memo, its
        spelt row none, and the arm exits 1; once that row is spelt the arm
        passes with the item's line alone."""
        merged = "agentory/threads/1799000005-a-merged-work-item"
        write(judged_repo / merged, "routing.md", routing("merged"))
        write(judged_repo / merged, "gaps.md", memo_of(table("| a | the owner |\n")))
        git(judged_repo, "add", "-A")
        git(
            judged_repo,
            "-c",
            "user.email=e@example.com",
            "-c",
            "user.name=e",
            "commit",
            "-qm",
            "a merged work item",
        )
        rows = "| a run | the orchestrator |\n| the suite | the broad run |\n"
        write(judged_repo / ITEM, "gaps.md", memo_of(table(rows)))
        code = records.main(["--base", "HEAD", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (
            1,
            [f"{ITEM}/gaps.md:{ANSWERER_LINE}: {R.answerer.UNSPELT}"],
        )
        rows = rows.replace("the orchestrator", "the broad run: the orchestrator")
        write(judged_repo / ITEM, "gaps.md", memo_of(table(rows)))
        code = records.main(["--base", "HEAD", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (0, [records.READ.format(item=ITEM)])

    def test_refuses_an_open_and_each_closed_row_of_one_memo_on_its_line(
        self, judged_repo, capsys
    ):
        """S1, S5, H2: an unspelt open row and three closed rows in no
        opening of one judged memo, a `closure:` value that names nothing and
        the rows of `dd24fcfd` reason 3 and `56ccd756` reason 2 as their
        records hold them, are four lines, each at its row's line, and the arm exits 1;
        once each row is spelt, each closed one `recorded in` a record that
        stands before its record's words, the arm passes with the item's
        line alone."""
        closed = ("| closed a case | the orchestrator |\n", ROW_DD24FCFD, ROW_56CCD756)
        rows = "| a run | the orchestrator |\n" + "".join(closed)
        write(judged_repo / ITEM, "gaps.md", memo_of(table(rows)))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (
            1,
            [
                records.READ.format(item=OTHER),
                f"{ITEM}/gaps.md:{ANSWERER_LINE}: {R.answerer.UNSPELT}",
                *(
                    f"{ITEM}/gaps.md:{CLOSURE_LINE + OPEN_STEP + k * CLOSED_STEP}: "
                    f"{CLOSED.UNSPELT}"
                    for k in range(3)
                ),
            ],
        )
        rows = "| a run | the broad run: the orchestrator |\n" + "".join(
            spelt(row, "recorded in `routing.md`") for row in closed
        )
        write(judged_repo / ITEM, "gaps.md", memo_of(table(rows)))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (
            0,
            [records.READ.format(item=ITEM), records.READ.format(item=OTHER)],
        )

    def test_refuses_a_crafter_route_with_no_frame_at_its_routing_md_and_exits_1(
        self, judged_repo, capsys
    ):
        """S4, H4: the judged item's `crafter` route and no frame is one line
        at its `routing.md`, beside the line the other item's read gives, and
        the arm exits 1; with the frame back it passes."""
        for rel in ("frame/design.md", "frame/plan.md"):
            (judged_repo / ITEM / rel).unlink()
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        said = records.NO_FRAME.format(
            answer="crafter",
            missing="; ".join(
                [
                    records.NO_DESIGN.format(design="frame/design.md"),
                    records.NO_PLAN.format(plan="frame/plan.md"),
                ]
            ),
        )
        assert (code, out) == (
            1,
            [records.READ.format(item=OTHER), f"{ITEM}/routing.md: {said}"],
        )

    def test_accepts_a_branch_with_no_judged_item(self, judged_repo, capsys):
        """S9: the arm passes and says it judged none."""
        git(judged_repo, "checkout", "-q", "-b", "unnamed")
        assert records.main(["--base", "HEAD", "--root", str(judged_repo)]) == 0
        out = capsys.readouterr().out
        assert out.startswith("no work item is judged: "), out

    def test_refuses_a_git_that_does_not_answer(self, judged_repo, capsys, monkeypatch):
        """S11: a git command that does not answer fails the arm with its
        line; nothing passes on a record it did not read."""

        def unanswered(_root, _base):
            raise R.gitcmd.Unrun(["git", "diff"], "`git diff` did not finish")

        monkeypatch.setattr(R.chain, "changed", unanswered)
        assert records.main(["--base", "base", "--root", str(judged_repo)]) == 1
        assert capsys.readouterr().out == "`git diff` did not finish\n"

    def test_refuses_a_root_that_is_no_repository(self, tmp_path, capsys):
        assert records.main(["--base", "base", "--root", str(tmp_path)]) == 1
        assert "is not in a git repository" in capsys.readouterr().out


class Test_readers:
    """Both cases ask `readers` for the modules of `READERS`, which differ by
    one path."""

    def test_accepts_every_reader_the_arm_reads(self):
        for key in records.READERS:
            assert getattr(R, key) is not None, key

    def test_refuses_a_reader_that_does_not_load(self, monkeypatch, capsys):
        """S11: an absent reader is the arm's line, exit 1, and no record is
        read; the loader's own sentence is not written."""
        absent = "lib/no_such_reader.py"
        monkeypatch.setitem(records.READERS, "absent", absent)
        with pytest.raises(records.Unread) as raised:
            records.readers()
        assert str(raised.value).startswith(f"{absent} would not load ("), raised
        assert records.main(["--base", "base"]) == 1
        captured = capsys.readouterr()
        assert captured.out.startswith(f"{absent} would not load ("), captured
        assert "Nothing was read." not in captured.err


class Test_module:
    def test_the_arm_runs_as_a_script_the_gate_starts(self, _judged_template):
        """The gate starts the arm as a process: run so, it reads the
        records, prints a line for each work item read and exits 0 over a
        branch whose records pass."""
        done = subprocess.run(
            [
                sys.executable,
                str(ROOT / TARGET),
                "--base",
                "base",
                "--root",
                str(_judged_template),
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        assert done.returncode == 0, done.stdout + done.stderr
        assert done.stdout.splitlines()[0] == records.READ.format(item=ITEM)


# --- the parts of the reading's records, copied as each record held them ------

# Owlery `agentory/threads/1797234242-the-inbox-does-not-show-a-release-whose-github-release-still-waits-as-a-draft/frame/plan.md` at `63dff25bd`, its `## Phases` section.
PHASES_BFF8BBE4 = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | The daemon reads each repository's draft releases through the person's `gh` and sends them to every window with the repositories: the read and its failures, when it reads and what it holds, the switch the daemon's entry turns on, and the comment that lists the calls of `gh`. *Scope* items 1, 2, 3 and 7. Delivers H1, H2 and H3. | In `apps/desktop`: `node scripts/test-in-electron.mjs` with the test files `node apps/desktop/scripts/tests-reading.mjs <the phase's paths>` prints, `apps/desktop/test/draft-releases.test.ts` and `apps/desktop/test/daemon-drafts.test.ts` among them, each added file of the layers `process` and `daemon` once more under `OWLERY_TEST_SLOW=1`, and `pnpm run typecheck`. The *Done when* item on the real path: a probe under the crafter's scratch folder starts the daemon this phase built, with the switch on and the person's `gh`, adds a clone of this repository, connects as a client, and reads the `drafts` of the repository in the `ready` or the `inbox` it sends, which names the drafts `gh release list` lists at that time.  b9cf7e3b1 |\n"
    "| 2 | H1, H2, H3 | A person sees in the inbox each draft that waits to be published, and opens it on GitHub with a press: the group after the states' groups, its rows, its sentence where a read failed, the forms in both editions of `docs/design.md`, and the scene's stand-in that answers the read so the shots show the group. *Scope* items 4, 5 and 6. | In `apps/desktop`: `node scripts/test-in-electron.mjs` with the listed test files, `apps/desktop/test/view-drafts.test.ts` and the built-app file of D1 and D2 among them, each added file of the layer `app` once more under `OWLERY_TEST_SLOW=1`, `pnpm run typecheck`, and `pnpm --filter @owlery/desktop run screenshots`, each heavy command through the runner where the session has one. The *Done when* item on the real path: the built app started in the background as the screenshot command starts it, on a clone of this repository with the person's `gh` and its daemon's switch on, with its inbox's page captured; the capture shows a row for each draft `gh release list` lists at that time. |  50cf6a1f2 |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/frame/plan.md` at `1c2e0af31`, its `## Phases` section.
PHASES_DD24FCFD = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | The watch stops rewriting a pull request's body for a head that is no longer the branch's head, so it no longer stores an earlier head as the commit it sent; the short-wait case of `chain-pull-request` waits on the watch's reads instead of a fixed time; the app's version and the pull request check's pin move to the release's version. *Scope* items 1 to 4; H1. The commit that closes the phase adds `changelog.md` with the version move. | The test files `node apps/desktop/scripts/tests-reading.mjs <paths>` prints for the code and test paths the phase changes, `test/chain-pull-request.test.ts`, `test/pull-request-watch.test.ts`, `test/daemon-open-pull-request.test.ts` and `test/daemon-pull-request.test.ts` among them, with `test/records-place-workflow-text.test.ts`, run in `apps/desktop` as `node scripts/test-in-electron.mjs <files>`. For `apps/desktop/package.json` the listing prints every test file (G12), which is the broad gate's run, the orchestrator's (contract rule 2). `test/chain-pull-request.test.ts` once more as `OWLERY_TEST_SLOW=1 node scripts/test-in-electron.mjs test/chain-pull-request.test.ts`. `pnpm run typecheck` in `apps/desktop`; `node scripts/documents-check.mjs` at the repository's top. The heavy commands `install` and `test:app` of `Heavy commands`, which `Check inputs` in `agentory/config.json` owes for `apps/desktop/package.json` and `apps/desktop/src/` (G12). Red: the case of *Scope* item 3 with the branch's head check removed (`agentic mutate`), and the short-wait case once with the held read's own wait set over the stage's and once with the held read storing what it gave; a slowed run gives no red of the old case (G14). The run on the real path of the issue's *Done when* item, a case that passes under the load of the launcher's slots: the short-wait case run through the launcher in the slowed run above and in the broad gate beside other runs. The run on the real path of the pin, at most 1 minute: the two clone commands of H1 run in the crafter's scratch directory against GitHub, where the clone of the tag fails while no tag `v0.10.2` stands (G10) and the clone of the release branch succeeds. The clone of the tag is a later act: the orchestrator runs it at the close of release 0.10.2, after it pushes the tag `v0.10.2`, and reads exit 0 and a tree holding `agentory`, `apps` and `docs`. b7df4b0a9044b109ed3222b5d4aa7f5601027a98 | |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797310251-a-pass-leaves-the-screenshots-it-took-again-uncommitted/frame/plan.md` at `5eb0d3d29b`, its `## Phases` section.
PHASES_402765C4 = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | A pass's record commit takes the shots it took again, and the definition and the prompts say so: S1, S2 | `node scripts/test-in-electron.mjs` over the files of S1 and S2; the broad gate; S3 by its cases, as the issue's second *Done when* line, read and not run on the real path, since the link was not what failed | built `fd8fc6af8`, fixed `de4760825` |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797363384-merge-delegated-cleared-pull-request/gaps.md` at `bd0cffbc0`, line 10.
ROW_2A7D2E5C = "| That a failed run of a check of a workflow that runs for `push` and for `pull_request` on one head reads `failed` beside a later passing run for the other event, and raises its failed-check event, on GitHub: this repository's workflows run for `pull_request` alone, so the run of fix pass 1 on the real path read #1326's head, whose check suites `gh api graphql` printed with the event `pull_request` alone. The cases of `apps/desktop/test/pull-request-checks.test.ts` and `apps/desktop/test/pull-request.test.ts` hold it with a stand-in answer; the run needs a push to a repository whose workflow runs for both events, which leaves the machine | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has it take such a run and close the row, or put the push to the person as a row of `frame/questions.md` |\n"

# Owlery `agentory/threads/1797457420-stopped-pull-request-stage-restart/gaps.md` at `389016641`, line 7.
ROW_A0ECED7D = '| The issue\'s first *Done when* item on the real path: a press of "Retry pull request" on a chain stopped where its real pull request stage failed, the chain run again, its rest with the sentence that the pull request is open, the inspection section in the body on GitHub and the check `inspection` concluding `SUCCESS` at the head. No run on the real path took it: the owner chose on 2026-12-17 to leave it to the next real failure rather than open a probe issue and pull request on the public repository (`frame/plan.md` *Judgments of the run*). The cases of `test/daemon-pull-request-retry.test.ts` hold every arm with a stand-in `gh`. | a person, at the next pull request stage that fails on a work item of their own, who presses "Retry pull request" and files an issue where it does not hold, as `frame/plan.md` *Phases* row 2 states |\n'


# Owlery `agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/gaps.md` at `1c2e0af31`, line 9.
ROW_DD24FCFD = "| closed The window that connects within seconds of a stage's push outside the suite (`frame/design.md` G4): no run on GitHub was made of it | Answered by the case of `apps/desktop/test/chain-pull-request.test.ts` that opens \"rewrites no body of the pull request the stage stored where the watch reads the earlier head GitHub still lists\": it starts the daemon from its own entry, holds the daemon's read of the branches with `heldGit` so its reading stays at the earlier cleared head, as a window connecting just after a stage's push finds it (G4), and asserts that the watch's reads after the stage send no `gh pr edit` and store no failure (executed in the build's runs and broken by round 1's probe, `trail/rounds/round-1.md`). No pull request's run on GitHub opens a window, so none could show more; Q1 of `frame/questions.md` stays with a person. |\n"

# Owlery `agentory/threads/1797573812-a-failed-inspection-check-shows-the-daemon-state/gaps.md` at `cc344dffe`, line 7.
ROW_56CCD756 = '| closed The issue\'s first *Done when* item on the real path that `frame/plan.md` *Phases* row 1 names, with no stand-in for `gh`: a probe pull request into the release branch whose head holds an inspection the daemon reads cleared and a record the check refuses; with the app built from the branch following it, once the check `inspection` has failed, the view\'s foot says "Cleared at" the cleared commit and under it the sentence with the title that `gh api "repos/<owner>/<name>/commits/<head>/check-runs?check_name=inspection"` lists for the newest run, and "Show output" on the row of `inspection` shows that title and the summary (S1, S6). The crafter cannot take it: opening a pull request on GitHub is an act contract rule 6 withholds from every agent. | Answered by the orchestrator\'s run on the real path on 2026-12-18, bounded at 20 minutes and done in 96 s: the app built from this branch at `210f18609` (no file of `apps/desktop` changed after it), through the person\'s `gh` behind a guard that passed reads and the daemon\'s body edits of the probe pull request, and no Claude session. Probe pull request #1536, from `probe/1387-apart` into `probe/1387-base` (the release branch at `620808dd2`), held records written by hand: an inspection cleared at `3362b98`, and a `frame/design.md` whose `## Rule changes` is empty, which the check refuses whoever planned and the daemon does not read where the session planned. GitHub\'s newest run of `inspection` at the head `dda5679` failed with the title "The records are refused"; the view\'s foot said "Cleared at 3362b98" and under it "The check \\"inspection\\" failed on GitHub at the pull request\'s head: The records are refused", the daemon having stored that run as the newest; "Show output" on the row of `inspection` showed the title and the summary; the daemon asked no log of that run; the app\'s only `gh` writes were the body edits of #1536. The same driver over a build of the release branch at `620808dd2`, against a stand-in `gh`, failed the sentence, the output and the log criteria. #1536 is closed unmerged and both probe branches are deleted. |\n'


test_census = census_case(TARGET)
