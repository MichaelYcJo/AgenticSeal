"""`skills/verify/scripts/gate_records.py`, one class per function. The memo,
phases and rule-changes reads are driven over a work item written into a
temporary directory; the cases on the records of the #2033 reading hold the
part of each record that makes its fault, copied as the record held it at the
commit its verdict names, Owlery's records among them, which the constants at
the foot of this file carry (#2042, A10). `judged` and `main` run over a
repository one `git fast-import` writes (`history`)."""

import os
import pathlib
import shutil
import subprocess
import sys

import conftest
import pytest
from conftest import census_case, git, git_out, load_module, write
from test_gate_base import history

TARGET = "skills/verify/scripts/gate_records.py"

ROOT = pathlib.Path(conftest.ROOT)

records = load_module(ROOT / TARGET, "gate_records_under_test")
R = records.readers()
# The reader of a closed row's cell, loaded on its own so a case of the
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


NOTHING = "## Not verified\n\n- nothing\n  why: the fixture verifies nothing\n"
TABLE = "## Not verified\n\n| Item | Who must answer |\n|---|---|\n"


class Test_memo:
    """Each case hands `memo` a work item whose `gaps.md` differs, and reads
    the refusals it returns."""

    def test_refuses_the_rows_of_three_cells_of_the_memo_of_1797363383(self, tmp_path):
        """S1 on the record of G3: Owlery's `1797363383` at the commit its
        `cleared` verdict names, whose rows hold a pipe in a code span."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(MEMO_1797363383)})
        found = records.memo(R, item, rel)
        assert [said for _p, _l, said in found] == ["3 cells, expected 2"] * 2, found
        assert [line for _p, line, _s in found] == [7, 8], found
        assert {path for path, _l, _s in found} == {f"{ITEM}/gaps.md"}

    @pytest.mark.parametrize(
        ("body", "said"),
        [
            (TABLE + "| an item |  |\n", "an empty cell"),
            (TABLE + "| closed an item |  |\n", "an empty cell"),
            (TABLE + "| <item> | <who> |\n", "the template's placeholder"),
            (TABLE + "| closed | a run |\n", "a bare `closed`"),
            ("## Not done\n\nnothing\n", "no `## Not verified` section"),
            (NOTHING + "\n" + NOTHING, "more than one `## Not verified` section"),
            (NOTHING + "\n<!-- a comment -->\n", "comment"),
            ("## Not verified\n\nall is verified\n", "found prose"),
        ],
    )
    def test_refuses_each_memo_its_reader_refuses(self, tmp_path, body, said):
        """S1's members other than the first, which the case on the memo of
        1797363383 holds: whatever sentence `lib/gaps.py` refuses with is the
        refusal, at the reader's line."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        found = records.memo(R, item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][0] == f"{ITEM}/gaps.md"

    def test_accepts_open_closed_and_near_closed_rows(self, tmp_path):
        """S2: an open row, a closed row and a row whose first word looks like
        `closed` and is not it give nothing, and no row is named."""
        body = TABLE + (
            "| a run on the real path | the orchestrator |\n"
            "| closed a case | `bin/test` at abc1234 passed |\n"
            "| closed: a row written so | the orchestrator |\n"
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


def questions_of(table):
    return f"# Questions for the planner: a fixture\n\n{table}"


QUESTIONS_HEAD = (
    "| # | Summary | Question | Who can answer | Options & what each implies "
    "| Default until answered | Status |\n|---|---|---|---|---|---|---|\n"
)


def question(number, who):
    return f"| {number} | s | q? | {who} | **a** or **b** | **a** | open |\n"


class Test_answerers:
    """Each case hands `answerers` a work item whose memo's open rows, and
    the records and the files their coordinates name, differ, and reads the
    refusals it returns at each row's line."""

    def test_refuses_the_row_of_2a7d2e5c_in_no_opening(self, tmp_path):
        """S1 on the record of G4, Owlery's `1797363384` at the target of
        `2a7d2e5c`: the row whose Item cell opens "That a failed run of a
        check of a workflow", its cell as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + ROW_2A7D2E5C)})
        found = records.answerers(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", 7, R.answerer.UNSPELT)], found

    def test_refuses_the_row_of_2a7d2e5c_spelt_before_the_preflight(self, tmp_path):
        """S2 on the record of G4: the same row with `before the preflight:`
        put before the record's cell."""
        row = spelt(ROW_2A7D2E5C, "before the preflight")
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + row)})
        said = records.BEFORE_PREFLIGHT.format(opening="before the preflight")
        found = records.answerers(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", 7, said)], found
        assert "closes before the preflight" in said
        assert "the opening of its kind" in said

    def test_refuses_the_row_of_ad3300bd_whose_q1_a_measurement_answers(self, tmp_path):
        """S3 on the record of G4, Owlery's `1797573809` at the target of
        `ad3300bd`: the row whose Item cell opens "S8 of `frame/design.md`",
        spelt `a person, Q1:`, with the record's Q1, whose `Who can answer`
        cell reads `a measurement`."""
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(TABLE + spelt(ROW_AD3300BD, "a person, Q1")),
                "frame/questions.md": questions_of(QUESTIONS_AD3300BD),
            },
        )
        found = records.answerers(R, str(tmp_path), item, rel)
        assert [(line, said.split(", where ")[0]) for _p, line, said in found] == [
            (
                7,
                "`a person, Q1`: row Q1 of `frame/questions.md` reads "
                "`a measurement` in its `Who can answer` cell",
            )
        ], found

    def test_refuses_the_row_of_a0eced7d_whose_questions_hold_no_q1(self, tmp_path):
        """S3 on the record of G4, Owlery's `1797457420` at the target of
        `a0eced7d`: its open row spelt `a person, Q1:`, with the record's
        `frame/questions.md`, whose questions' table holds no row."""
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(TABLE + spelt(ROW_A0ECED7D, "a person, Q1")),
                "frame/questions.md": questions_of(QUESTIONS_A0ECED7D),
            },
        )
        found = records.answerers(R, str(tmp_path), item, rel)
        said = records.NO_QUESTION.format(questions="frame/questions.md", number="Q1")
        assert [(line, said in s) for _p, line, s in found] == [(7, True)], found

    def test_accepts_the_rows_of_502e1e89_spelt_by_their_questions(self, tmp_path):
        """S6 on the record of G4, Owlery's `1797232018` at the target of
        `502e1e89`: the rows that name the owner by Q1 and Q2, each spelt
        `a person, Q<n>:`, with the record's Q1 and Q2."""
        rows = "".join(
            spelt(row, "a person, Q2" if "run Q2 " in row else "a person, Q1")
            for row in ROWS_502E1E89.splitlines(keepends=True)
        )
        assert rows.count("a person, Q1:") == 3 and rows.count("a person, Q2:") == 1
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(TABLE + rows),
                "frame/questions.md": questions_of(QUESTIONS_502E1E89),
            },
        )
        assert records.answerers(R, str(tmp_path), item, rel) == []

    @pytest.mark.parametrize(
        ("files", "said"),
        [
            ({}, "the work item holds no `frame/questions.md`"),
            (
                {"frame/questions.md": questions_of("| # | Question | Status |\n")},
                "the questions' table of `frame/questions.md` is not read: ",
            ),
            (
                {
                    "frame/questions.md": questions_of(
                        "| # | Question | Status |\n|---|---|---|\n| Q1 | q? | open |\n"
                    )
                },
                "the questions' table of `frame/questions.md` holds no "
                "`Who can answer` cell",
            ),
            (
                {
                    "frame/questions.md": questions_of(
                        QUESTIONS_HEAD + question("Q2", "a person")
                    )
                },
                "no row of `frame/questions.md` has `Q1` in its `#` cell",
            ),
            (
                {
                    "frame/questions.md": questions_of(
                        QUESTIONS_HEAD
                        + question("Q1", "a person")
                        + question("Q1", "a person")
                    )
                },
                "rows at lines 5, 6 of `frame/questions.md` each have `Q1`",
            ),
            (
                {
                    "frame/questions.md": questions_of(
                        QUESTIONS_HEAD + question("Q1", "the work")
                    )
                },
                "row Q1 of `frame/questions.md` reads `the work` in its "
                "`Who can answer` cell",
            ),
            (
                {
                    "frame/questions.md": questions_of(
                        QUESTIONS_HEAD + question("Q1", "a person, the owner")
                    )
                },
                "reads `a person, the owner` in its",
            ),
        ],
    )
    def test_refuses_each_person_row_whose_question_does_not_resolve(
        self, tmp_path, files, said
    ):
        """S3's members other than those the records hold: no
        `frame/questions.md`, a table its reader refuses, a header with no
        `Who can answer` cell, no row `Q1`, two rows `Q1`, and a row whose
        cell, trimmed, is not exactly `a person`."""
        memo = memo_of(TABLE + "| a run | a person, Q1: the owner |\n")
        item, rel = item_at(tmp_path, {"gaps.md": memo, **files})
        found = records.answerers(R, str(tmp_path), item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][:2] == (f"{ITEM}/gaps.md", 7), found
        assert found[0][2].startswith("`a person, Q1`: "), found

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
        files = {"gaps.md": memo_of(TABLE + "| a promise | a later act, phase 2 |\n")}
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
        files = {"gaps.md": memo_of(TABLE + f"| a platform's cases | {cell} |\n")}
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
            "| a choice | a person, Q1 |\n"
            "| a promise | a later act, phase 1: the settle |\n"
            "| a platform | the pull request checks, `.github/workflows/test.yml` |\n"
        )
        plan = HEADER + "| 1 | nothing | a | b | |\n"
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(TABLE + rows),
                "frame/questions.md": questions_of(
                    QUESTIONS_HEAD + question("Q1", " a person ")
                ),
                "frame/plan.md": plan_of(plan),
            },
        )
        assert records.answerers(R, str(tmp_path), item, rel) == []

    @pytest.mark.parametrize(
        "body",
        [
            TABLE + "| closed a run | `bin/test` at abc1234 passed |\n",
            TABLE + "| closed a run | the orchestrator |\n",
            NOTHING,
            None,
        ],
    )
    def test_accepts_what_the_read_does_not_reach(self, tmp_path, body):
        """S7: a closed row with a second cell of any wording, the no-change
        block, and a work item with no memo."""
        files = {} if body is None else {"gaps.md": memo_of(body)}
        item, rel = item_at(tmp_path, files)
        assert records.answerers(R, str(tmp_path), item, rel) == []

    def test_refuses_each_of_several_rows_at_its_own_line(self, tmp_path):
        """S8, with S1's member of a row whose first word looks like `closed`
        and is not it, which is an open row, and the memo's reader's refusal
        of another row, which leaves the open rows read."""
        rows = (
            "| a run | the orchestrator |\n"
            "| a | b | c |\n"
            "| closed: a row written so | seen on screen |\n"
            "| closed: another | the broad run |\n"
            "| a case | before the preflight: the proofer |\n"
            "| a promise | a later act, phase 3 |\n"
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + rows)})
        found = records.answerers(R, str(tmp_path), item, rel)
        assert [(line, said[:17]) for _p, line, said in found] == [
            (7, R.answerer.UNSPELT[:17]),
            (9, R.answerer.UNSPELT[:17]),
            (11, records.BEFORE_PREFLIGHT[:17]),
            (12, "`a later act, pha"),
        ], found

    def test_refuses_a_questions_file_that_is_no_utf8_text(self, tmp_path):
        """S14: a `frame/questions.md` that is no UTF-8 text is named on the
        row's line, never read as no file."""
        memo = memo_of(TABLE + "| a run | a person, Q1 |\n")
        item, rel = item_at(tmp_path, {"gaps.md": memo})
        (tmp_path / ITEM / "frame").mkdir()
        (tmp_path / ITEM / "frame" / "questions.md").write_bytes(b"| Q1 \xff |\n")
        found = records.answerers(R, str(tmp_path), item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]
        assert "`frame/questions.md` cannot be read" in found[0][2], found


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


class Test_closings:
    """Each case hands `closings` a work item whose memo's closed rows, and
    the commits and the records their coordinates name, differ, and reads
    the refusals it returns at each row's line."""

    def test_refuses_the_row_of_dd24fcfd_reason_3_in_no_opening(self, tmp_path):
        """S1 on the record of G2, Owlery's `1797542348` at the target of
        `dd24fcfd`: the closed row whose cell opens "Answered by the case
        of", as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + ROW_DD24FCFD)})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", 7, R.closed.UNSPELT)], found

    def test_refuses_the_row_of_56ccd756_reason_2_in_no_opening(self, tmp_path):
        """S1 on the record of G2, Owlery's `1797573812` at the target of
        `56ccd756`: the closed row whose cell opens "Answered by the
        orchestrator's run on the real path", as the record holds it."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + ROW_56CCD756)})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", 7, R.closed.UNSPELT)], found

    def test_refuses_a_row_that_names_nothing_and_one_in_prose(self, tmp_path):
        """S1's third input, a cell that names nothing, as the answerer left
        in place, and the closed row the arm's cases held before the
        openings, each at its own line."""
        rows = (
            "| closed a run | the orchestrator |\n"
            "| closed a case | `bin/test` at abc1234 passed |\n"
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + rows)})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [
            (f"{ITEM}/gaps.md", 7, R.closed.UNSPELT),
            (f"{ITEM}/gaps.md", 8, R.closed.UNSPELT),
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
        write(root + "/" + rel, "gaps.md", memo_of(TABLE + rows))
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
        write(root + "/" + rel, "gaps.md", memo_of(TABLE + f"| closed a | {cell} |\n"))
        found = records.closings(R, root, item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/gaps.md", 7)]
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
        write(root + "/" + rel, "gaps.md", memo_of(TABLE + f"| closed a | {cell} |\n"))

        def unanswered(_root, *args, **_kwargs):
            raise R.gitcmd.Unrun(["git", *args], "`git rev-parse` did not finish")

        monkeypatch.setattr(R.gitcmd, "git", unanswered)
        found = records.closings(R, root, item, rel)
        said = records.COMMIT_UNREAD.format(
            commit=names["head"][:7], line="`git rev-parse` did not finish"
        )
        assert [(line, said in s) for _p, line, s in found] == [(7, True)], found

    def test_refuses_a_commit_where_git_exits_with_no_answer(self, tmp_path):
        """S6: a git command that exits with a code that is no answer names
        the commit as not read: `rev-parse` where the checkout is no
        repository, and `merge-base` where HEAD names no commit yet."""
        cell = f"ran `bin/test` at `{TWIN}`"
        files = {"gaps.md": memo_of(TABLE + f"| closed a | {cell} |\n")}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        said = f"`{TWIN}` is not read, since git gave no answer: "
        assert [(line, said in s) for _p, line, s in found] == [(7, True)], found
        assert "rev-parse" in found[0][2], found
        git(tmp_path, "init", "-q")
        stored(tmp_path, "commit", twin(TWINS[0]))
        found = records.closings(R, str(tmp_path), item, rel)
        said = f"`{TWIN}` is not read, since git gave no answer: "
        assert [(line, said in s) for _p, line, s in found] == [(7, True)], found
        assert "merge-base" in found[0][2], found

    def test_accepts_a_record_that_stands_in_the_work_item(self, tmp_path):
        """S3: a file at the path under the work item's directory, at its top
        or deeper, with or without the writer's words."""
        rows = (
            "| closed the suite | recorded in `trail/gate.md` |\n"
            "| closed a move | recorded in `frame/plan.md`: the row of 2026-12-20 |\n"
        )
        item, rel = item_at(
            tmp_path,
            {
                "gaps.md": memo_of(TABLE + rows),
                "trail/gate.md": "# gate\n",
                "frame/plan.md": "# plan\n",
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
        files = {"gaps.md": memo_of(TABLE + f"| closed a | {cell}: words |\n")}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/gaps.md", 7)]
        assert found[0][2].startswith(f"`` {cell} ``: {said}"), found
        assert found[0][2].endswith(records.RECORDED_NAMES), found

    def test_refuses_the_memo_named_in_another_case(self, tmp_path):
        """S3: `GAPS.md` is the memo where the file system folds case, and
        names no file where it does not; the row is refused on either."""
        cell = "recorded in `GAPS.md`"
        files = {"gaps.md": memo_of(TABLE + f"| closed a | {cell}: words |\n")}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/gaps.md", 7)]
        folds = (tmp_path / ITEM / "GAPS.md").is_file()
        said = (
            "`GAPS.md` is the memo's own path"
            if folds
            else "no file stands at `GAPS.md`"
        )
        assert said in found[0][2], found

    @pytest.mark.parametrize(
        "body",
        [
            TABLE + "| a run | the orchestrator |\n",
            TABLE + "| closed: a row written so | the orchestrator |\n",
            NOTHING,
            None,
        ],
    )
    def test_accepts_what_the_read_does_not_reach(self, tmp_path, body):
        """S5: an open row, a row whose first word looks like `closed` and is
        not it, which is an open row, the no-change block, and a work item
        with no memo give nothing here."""
        files = {} if body is None else {"gaps.md": memo_of(body)}
        item, rel = item_at(tmp_path, files)
        assert records.closings(R, str(tmp_path), item, rel) == []

    def test_refuses_each_closed_row_beside_a_memo_its_reader_refuses(self, tmp_path):
        """S5: a closed row is read whatever else the memo's reader refuses
        in the memo, as an open row is."""
        rows = "| a | b | c |\n| closed a run | the orchestrator |\n"
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(TABLE + rows)})
        found = records.closings(R, str(tmp_path), item, rel)
        assert found == [(f"{ITEM}/gaps.md", 8, R.closed.UNSPELT)], found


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


def design_of(rule_changes):
    return f"# Design: a fixture\n\n{rule_changes}"


def repository(tmp_path, design, docs):
    """`(root, item, rel)`: a git repository at TMP_PATH with an `agentory/`
    root, the design DESIGN in its work item, and DOCS, path to text."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    write(root, "agentory/README.md", conftest.ROOT_MARKER + "\n")
    for rel, text in docs.items():
        write(root, rel, text)
    write(root / ITEM, "frame/design.md", design)
    return str(root), str(root / ITEM), ITEM


class Test_rule_changes:
    """Each case hands `rule_changes` a design and the documents its
    operations name, and reads the refusals it returns."""

    def test_refuses_the_change_of_11e1c187_its_section_does_not_hold(self, tmp_path):
        """S7 on the record of G7, Owlery's `1797483315` at the target of
        `11e1c187`: the first of the eight operations its reason names, with
        the section of `docs/iadd.md` as the record's commit held it."""
        root, item, rel = repository(
            tmp_path,
            design_of(OP_11E1C187),
            {"docs/iadd.md": f"# IADD\n\n{SECTION_11E1C187}"},
        )
        found = records.rule_changes(R, root, item, rel)
        assert found == [
            (
                f"{ITEM}/frame/design.md",
                5,
                "`change`: its `to` is not in `docs/iadd.md` section `What holds "
                "for every workflow`" + records.WOULD_WRITE,
            )
        ], found

    def test_refuses_the_add_of_642b134d_its_section_does_not_hold(self, tmp_path):
        """S7 on the record of G7, Owlery's `1797642901` at the target of
        `642b134d`: the first of the two `to` lines its reason names, with
        the section of `docs/testing.md` as the record's commit held it."""
        root, item, rel = repository(
            tmp_path,
            design_of(OP_642B134D),
            {"docs/testing.md": f"# Testing\n\n{SECTION_642B134D}"},
        )
        found = records.rule_changes(R, root, item, rel)
        assert [(line, said) for _p, line, said in found] == [
            (
                5,
                "`add`: its `to` is not in `docs/testing.md` section ``check` on "
                "GitHub`" + records.WOULD_WRITE,
            )
        ], found

    def test_accepts_the_change_of_11e1c187_once_its_to_stands(self, tmp_path):
        """S7: the same operation over the section with its `to` written into
        it, rewrapped, gives nothing. The record's section holds no text its
        `from` quotes, so the `to` stands at the section's end."""
        op = R.rules.parse(design_of(OP_11E1C187), "docs").ops[0]
        rewrapped = op.new.replace(", ", ",\n")
        assert rewrapped != op.new
        written = f"{SECTION_11E1C187}\n{rewrapped}\n"
        root, item, rel = repository(
            tmp_path, design_of(OP_11E1C187), {"docs/iadd.md": f"# IADD\n\n{written}"}
        )
        assert records.rule_changes(R, root, item, rel) == []

    @pytest.mark.parametrize(
        ("ops", "doc", "said"),
        [
            (
                "- remove\n  file: docs/a.md\n  section: S\n  from: the old words\n",
                "# A\n\n## S\n\nthe old words stand\n",
                records.FROM_STANDS.format(place="`docs/a.md` section `S`"),
            ),
            (
                "- remove\n  file: docs/a.md\n  section: S\n",
                "# A\n\n## S\n\ntext\n",
                records.SECTION_STANDS.format(section="S", file="docs/a.md"),
            ),
            (
                "- add\n  file: docs/new.md\n  to: a new document\n",
                None,
                records.TO_ABSENT.format(
                    kind="add",
                    place="`docs/new.md`",
                    why=": the document is not in the tree",
                ),
            ),
            (
                "- add\n  file: docs/a.md\n  section: Gone\n  to: a rule\n",
                "# A\n\n## S\n\ntext\n",
                records.TO_ABSENT.format(
                    kind="add",
                    place="`docs/a.md` section `Gone`",
                    why=": no heading `Gone`",
                ),
            ),
        ],
    )
    def test_refuses_each_operation_the_dry_run_would_still_write(
        self, tmp_path, ops, doc, said
    ):
        """S7's members: a `remove` whose `from` text still stands, a `remove`
        whose section still stands, an `add` to a document not in the tree,
        and an `add` to a section that is not there."""
        docs = {} if doc is None else {"docs/a.md": doc}
        root, item, rel = repository(
            tmp_path, design_of("## Rule changes\n\n" + ops), docs
        )
        found = records.rule_changes(R, root, item, rel)
        assert [said for _p, _l, said in found] == [said + records.WOULD_WRITE], found

    @pytest.mark.parametrize(
        ("ops", "doc"),
        [
            (
                "- remove\n  file: docs/a.md\n  section: S\n  from: gone words\n",
                "## S\n\nx\n",
            ),
            ("- remove\n  file: docs/a.md\n  section: Gone\n", "## S\n\nx\n"),
            ("- remove\n  file: docs/gone.md\n  section: S\n", "## S\n\nx\n"),
            (
                "- add\n  file: docs/a.md\n  section: S\n  to: a  rule\n",
                "## S\n\na rule\n",
            ),
            ("- nothing\n  why: no rule changes\n", "## S\n"),
            ("- frobnicate\n  file: docs/a.md\n", "## S\n"),
        ],
    )
    def test_accepts_what_the_tree_holds_and_what_the_chain_arm_owns(
        self, tmp_path, ops, doc
    ):
        """S7: a `from` gone, a section gone, a document a `remove` empties
        gone, a `to` that stands with its whitespace collapsed, the no-change
        block, and a section the parser refuses, which the chain arm refuses,
        give nothing."""
        root, item, rel = repository(
            tmp_path,
            design_of("## Rule changes\n\n" + ops),
            {"docs/a.md": "# A\n\n" + doc},
        )
        assert records.rule_changes(R, root, item, rel) == []

    def test_refuses_an_operation_a_later_one_of_its_design_rewrites(self, tmp_path):
        """S7: each operation is read against the tree alone, so an `add`
        whose `to` a later `change` rewrote is refused though the later one
        stands."""
        ops = (
            "## Rule changes\n\n"
            "- add\n  file: docs/a.md\n  section: S\n  to: first words\n"
            "- change\n  file: docs/a.md\n  section: S\n"
            "  from: first words\n  to: second words\n"
        )
        root, item, rel = repository(
            tmp_path, design_of(ops), {"docs/a.md": "# A\n\n## S\n\nsecond words\n"}
        )
        found = records.rule_changes(R, root, item, rel)
        assert [(line, said.split(":")[0]) for _p, line, said in found] == [
            (5, "`add`")
        ], found

    def test_accepts_a_work_item_with_no_design_or_no_section(self, tmp_path):
        root, item, rel = repository(tmp_path, design_of("## Scope\n"), {})
        assert records.rule_changes(R, root, item, rel) == []
        os.remove(os.path.join(item, "frame", "design.md"))
        assert records.rule_changes(R, root, item, rel) == []

    def test_refuses_a_design_or_a_document_that_is_no_utf8_text(self, tmp_path):
        """S11: neither is read as absent."""
        ops = "## Rule changes\n\n- add\n  file: docs/a.md\n  section: S\n  to: x\n"
        root, item, rel = repository(tmp_path, design_of(ops), {})
        pathlib.Path(root, "docs").mkdir()
        pathlib.Path(root, "docs", "a.md").write_bytes(b"## S\n\xff\n")
        found = records.rule_changes(R, root, item, rel)
        assert len(found) == 1 and "`docs/a.md` cannot be read as UTF-8" in found[0][2]
        pathlib.Path(item, "frame", "design.md").write_bytes(b"\xff\n")
        found = records.rule_changes(R, root, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]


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

    def test_refuses_each_record_of_each_judged_item_and_exits_1(
        self, judged_repo, capsys
    ):
        """H1: one line for each refusal, naming the record by its path and
        the reader's line where it gives one; exit 1."""
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + "| a | b | c |\n"))
        write(judged_repo / OTHER, "frame/plan.md", plan_of(HEADER + "| 1 | x |\n"))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert code == 1, out
        assert out[0] == f"{ITEM}/gaps.md:7: 3 cells, expected 2", out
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
        write(judged_repo / merged, "gaps.md", memo_of(TABLE + "| a | the owner |\n"))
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
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + rows))
        code = records.main(["--base", "HEAD", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (1, [f"{ITEM}/gaps.md:7: {R.answerer.UNSPELT}"])
        rows = rows.replace("the orchestrator", "the broad run: the orchestrator")
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + rows))
        code = records.main(["--base", "HEAD", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (0, [records.READ.format(item=ITEM)])

    def test_refuses_an_open_and_each_closed_row_of_one_memo_on_its_line(
        self, judged_repo, capsys
    ):
        """S1, S5, H2: an unspelt open row and three closed rows in no
        opening of one judged memo, a cell that names nothing and the rows of
        `dd24fcfd` reason 3 and `56ccd756` reason 2 as their records hold
        them, are four lines, each at its row's line, and the arm exits 1;
        once each row is spelt, each closed one `recorded in` a record that
        stands before its record's words, the arm passes with the item's
        line alone."""
        closed = ("| closed a case | the orchestrator |\n", ROW_DD24FCFD, ROW_56CCD756)
        rows = "| a run | the orchestrator |\n" + "".join(closed)
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + rows))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (
            1,
            [
                records.READ.format(item=OTHER),
                f"{ITEM}/gaps.md:7: {R.answerer.UNSPELT}",
                *(f"{ITEM}/gaps.md:{line}: {CLOSED.UNSPELT}" for line in (8, 9, 10)),
            ],
        )
        rows = "| a run | the broad run: the orchestrator |\n" + "".join(
            spelt(row, "recorded in `routing.md`") for row in closed
        )
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + rows))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert (code, out) == (
            0,
            [records.READ.format(item=ITEM), records.READ.format(item=OTHER)],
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

# Owlery `agentory/threads/1797363383-stage-and-work-item-budget/gaps.md` at `0a1bcda9c`, lines 3 to 6, 8 and 11.
MEMO_1797363383 = (
    "## Not verified\n"
    "\n"
    "| Item | Who must answer |\n"
    "|---|---|\n"
    "| closed The two launch options on Claude Code 2.1.329, the oldest version the daemon runs: only 2.1.347 was run with them, and no older binary stood on the machine of the build | executed by the orchestrator on 2026-12-16 at `e1a9cca59` with Claude Code 2.1.329 fetched into a scratch folder by `npm pack` (`--version` reads `2.1.329 (Claude Code)`): its `--help` lists `--include-partial-messages` and `--max-budget-usd <amount>`; a launch with both, a key that is no key and a closed port reached the stream's `init`, where an unknown option is refused (`error: unknown option`); and `OWLERY_ROLE_CLI=<that binary> OWLERY_ROLE_REFUSAL=1 node scripts/test-in-electron.mjs test/role-session.test.ts` passed (`Tests  1 passed | 5 skipped`), its role launch carrying `--include-partial-messages`. The end at the cap, `error_max_budget_usd`, was read on 2.1.347 alone |\n"
    "| closed The stand-in case of `test/pane-first-start.test.ts`, which needs the CLI and no login | executed by the orchestrator at `adc96753b`: `OWLERY_PANE_FIRST_START=1 OWLERY_TEST_ALONE=1 node scripts/test-in-electron.mjs test/pane-first-start.test.ts` in `apps/desktop` with the session's own variables taken out, `Tests  1 passed | 1 skipped (2)`, the skipped case being the one that needs `OWLERY_PANE_ACCOUNT` |\n"
)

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

# Owlery `agentory/threads/1797483315-merge-offered-while-the-pull-request-stage-stopped/frame/design.md` at `75a8837f8`, lines 87 to 93.
OP_11E1C187 = (
    "## Rule changes\n"
    "\n"
    "- change\n"
    "  file: docs/iadd.md\n"
    "  section: What holds for every workflow\n"
    "  from: and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and the inspection is cleared at that head or the branch is a hotfix branch\n"
    "  to: and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and either the inspection is cleared at that head, the work item's chain does not stand stopped where its pull request stage failed, and that head is the commit Owlery last sent with the pull request's body, so the body carries that inspection, or no inspection is cleared at that head and the branch is a hotfix branch\n"
)

# Owlery `docs/iadd.md` at `75a8837f8`, lines 236 to 248 less 238 and 239: line
# 238 links the specification by its old repository and file, which
# `tests/text/test_the_plugin_names_the_method_aicd.py` refuses in any file
# outside the records, and the operation's `to` is absent from the section
# with or without it.
SECTION_11E1C187 = (
    "### What holds for every workflow\n"
    "\n"
    "1. **Whoever made it does not clear it.** The session that inspects built none of the work. Owlery writes no verdict where the inspecting session is one of the building sessions, and the check refuses such a block. Under a repository's own inspector module, Owlery runs neither the broad gate nor the inspection where the branch changed the module's file or a file of its folder since the commit it last shared with its base, and names each such path: those files are the inspector's rules, and a session that built would otherwise write the rules of the party that judges its work.\n"
    "2. **One commit.** An inspection names one commit. It is cleared at a branch's head only where nothing but the closing records changed after that commit, a merge of the base whose resolution git made aside, and it lapses otherwise. The answer is read from the head's committed records alone. [The three states, as Owlery reads them](#the-three-states-as-owlery-reads-them) gives how Owlery reads it.\n"
    "3. **The judging party does not change what it judges.** Owlery's code writes and commits each record, and a stage that reviews or inspects holds no tool that writes a file. In the daemon's chain a stage's session runs in the sandbox its grant names. In a pane a role is a subagent whose definition names its tools, and the person's own permission settings answer it, which issue #286 holds.\n"
    "4. **The links no party skips are held by code.** The step owed comes from the committed records through the skeleton's function. No document and no agent starts, orders or skips a stage.\n"
    "5. **The declared checks hold at the inspected commit.** The Owl Chain's inspector module names the repository's `Broad gate` command as its one check, and a repository's own module may name more. Owlery's code runs each, and each passed run stands in `trail/gate.md`. A check's run holds at the inspected commit where it ran there, or where it ran at an earlier commit, no path of that check's input, as `Check inputs` of `config.json` names it, differs between the two, and no commit of the branch's own between them changed one.\n"
    "6. **The inspection names what produced it.** The verdict block names the workflow, the inspector module, each session that built, the session that inspected, its model and Owlery's version.\n"
    "7. **No pull request without a cleared inspection but on a hotfix branch, and the verdict is a check.** Owlery's chain opens a pull request only at a cleared head, and the close of a release opens one more: the release's pull request from the release branch into the default branch, which declares no work item, so the check passes it as `Not judged: no work item is declared` ([Code runs the order, the orchestrator judges](architecture.md#code-runs-the-order-the-orchestrator-judges)). A person's press in a work item's view opens one at a cleared head too, or, without an inspection, on a branch whose name starts with the repository's hotfix prefix ([The inspection and its check](#the-inspection-and-its-check)), and Owlery records each pull request it opens that way and shows how many there have been. An urgent fix cannot wait for an inspection, and the owner settled the exception on 2026-11-19. Owlery posts the check `inspection` and writes no review. It merges a pull request only where the person chose the merge destination for its work item, only into the base the person chose it into, only where that base is none of the branches the person merges, which are the repository's default branch, whatever its settings hold, and the branches the patterns its settings list match, only while no change of the work item's route that the person made waits for its commit and no chain of the work item runs, since that commit moves the head and that chain judges the head again (#705), and only while the inspection is cleared at the pull request's head, that head holds the tip of the base as GitHub holds it, the newest run of every check GitHub lists on that head has passed, concluded neutral or was skipped, the check `inspection` having concluded `SUCCESS`, and the newest run of each workflow of GitHub's Actions on that head has ended and passed, concluded neutral or was skipped: an `inspection` concluded `NEUTRAL` or `SKIPPED` judged nothing and does not pass, and a run of a check that a later run of the same check by the same workflow for the same event on that head replaced is read nowhere, except where Owlery cannot read the event of a run, where every run of that check is read. Owlery reads the check `inspection` by its newest run under that name alone, whatever workflow and event GitHub files the run under. It merges into one base one pull request at a time, the work item made first going first where the merges of several are owed at once, with the method that both the repository and the base's rules on GitHub allow, the person's default method where it is among them. Its one merge into a branch the person merges is a release's pull request into the default branch, in the close of a release the person opened in the dialog \"Open a release\" with the answer there that gave Owlery the release's merge and its tag, under the conditions [Code runs the order, the orchestrator judges](architecture.md#code-runs-the-order-the-orchestrator-judges) states. A pull request whose head lacks the base's tip waits, since GitHub runs no check again when a base moves. A work item's pull request waits too while a review requests changes that no later review of the same login approves and that nobody dismissed on GitHub, a bot's among them, a review that only comments changing nothing, and the work item's line says so, naming who requested the changes. Owlery reads every review of the pull request for that in the merge's turn, right before it asks GitHub to merge, and it holds the merge where that read fails. A request submitted after that read is not seen. A colleague's request for changes is the one hold a person does not want a merge they delegated earlier to override. The release's merge reads no review. A person's press of \"Merge\" in a work item's view is the person's own merge, made through their `gh` with the method above and one merge into a base at a time, and none of the conditions above holds it but these. At the press the daemon reads the branch's head, the inspection at that head and the pull request again, and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and either the inspection is cleared at that head, the work item's chain does not stand stopped where its pull request stage failed, and that head is the commit the pull request stores as sent: the commit Owlery last sent with the pull request's body, or, for a pull request a person or a pane's session opened and Owlery found open, the head it was found at, whose body Owlery did not write and rewrites only once that head moves (issue #1463), or no inspection is cleared at that head and the branch is a hotfix branch ([The inspection and its check](#the-inspection-and-its-check)). It names that head to GitHub, so GitHub refuses a head that moved after the read. GitHub's own rules on the base, its required checks among them, decide the rest: the view says beside the button where GitHub reports a conflict, a blocked merge or a head out of date, and shows GitHub's reason where it refuses. A review that requests changes does not hold the press: the view names, beside the button, each login whose request for changes stands, as the last read of the pull request's comments gave them, and the press merges over them. Owlery records each merge a press makes on a hotfix branch without a cleared inspection and shows how many there have been.\n"
    "check: apps/desktop/test/chain.test.ts apps/desktop/test/chain-judgments.test.ts apps/desktop/test/chain-gate.test.ts apps/desktop/test/chain-inspection.test.ts apps/desktop/test/chain-pull-request.test.ts apps/desktop/test/pr-check.test.ts apps/desktop/test/pr-check-records.test.ts apps/desktop/test/pr-check-gate.test.ts apps/desktop/test/pr-check-post.test.ts apps/desktop/test/inspection-state.test.ts apps/desktop/test/claude-role-launch.test.ts apps/desktop/test/gate.test.ts apps/desktop/test/pull-request.test.ts apps/desktop/test/chain-skeletons.test.ts apps/desktop/test/daemon-open-pull-request.test.ts apps/desktop/test/pr-check-hotfix.test.ts apps/desktop/test/daemon-merge-pull-request.test.ts apps/desktop/test/merge-offer.test.ts apps/desktop/test/pull-request-owed.test.ts apps/desktop/test/merge-method.test.ts apps/desktop/test/head-runs.test.ts apps/desktop/test/base-tip.test.ts apps/desktop/test/merge-turns.test.ts apps/desktop/test/pull-request-checks.test.ts apps/desktop/test/release-close.test.ts apps/desktop/test/daemon-release-close.test.ts apps/desktop/test/changes-requested.test.ts apps/desktop/test/merge-reviews.test.ts apps/desktop/test/watch-merge.test.ts\n"
    "\n"
)

# Owlery `agentory/threads/1797642901-built-app-files-run-only-at-the-owners-display-scale/frame/design.md` at `9dd3f609f`, lines 93 to 99.
OP_642B134D = (
    "## Rule changes\n"
    "\n"
    "- add\n"
    "  file: docs/testing.md\n"
    "  section: `check` on GitHub\n"
    "  to: **Every start of the built app in the suite draws its page at one pixel to the point, unless `OWLERY_TEST_SCALE` in the run's environment names another scale, so a case reads the same page on every display.** `BuiltApp.start` passes Chromium's switch `--force-device-scale-factor` to the app with the scale. Where the variable is absent or empty the scale is 1. A decimal number greater than 0 sets it, and the start refuses any other value before the app starts, naming the variable and the value. Without the switch, the app drew at the scale of whichever display stood first. On the owner's Mac that was two pixels to the point on 2026-11-26 and one on 2026-12-19, and on the hosted runner's display of 1024 by 768 it is one. So a case that read within a device pixel passed one run and failed another of the same tree. #1377's case of `dialog-foot.test.ts` passed every gate of release 0.10.0 on the Mac at two and failed both `app` jobs of #1415 at one. Of the 7 hosted `app` jobs that failed between issue #1334 and 2026-12-19, it failed 2 (issue #1445). One pixel to the point is the scale the runner draws at, so the hosted run draws as each gate did. A run that reads how the page is drawn on a display of two pixels to the point sets `OWLERY_TEST_SCALE=2`. The measurement runs and the screenshot run take the scale too, and a measurement's row names the scale it read.\n"
    "    check: apps/desktop/test/page-scale.test.ts apps/desktop/test/page-scale-setting.test.ts\n"
)

# Owlery `docs/testing.md` at `9dd3f609f`, lines 209 to 245.
SECTION_642B134D = (
    "## `check` on GitHub\n"
    "\n"
    "**`check` runs the documents' leg for every pull request and reports one result, and it runs the suite, in shards beside the built-app files, for a code change into `main` alone; for a pull request into a release branch the run of the suite is its work item's broad gate on the owner's Mac.** A work item's first broad gate runs every test file (*The runs of a work item*), and the job `records` of the check `inspection` fails a work item whose gate record does not stand at its head, so a hosted run on a pull request into a release branch repeated a run the owner's Mac had made, and waited on GitHub's macOS capacity to make it: on 2026-12-15 the first attempt of `check` on #1331 lost all four of its macOS jobs, each cancelled with no runner after about 15 minutes (issue #1334). The release's pull request into `main` keeps the hosted run, the run of the suite on the slower machine with all of the release's work items merged together. The owner set this on 2026-12-16: \"맥os가문제라면 어차피 브로드게이트로 로컬에서전체테스트하니까 리눅스 윈도우만 둘까?\", then, on keeping the hosted run for the release's pull request alone, \"그렇게하자\". `.github/workflows/check.yml` holds these jobs:\n"
    "\n"
    "| Job | Runner | Runs | When |\n"
    "|---|---|---|---|\n"
    "| `changes` | `ubuntu-latest` | `node scripts/gate.mjs --decide --base origin/<base>`, which prints `documents` or `suite`, the documents' leg, and `node scripts/file-sizes-notice.mjs --grew origin/<base>`, whose line for each file is a notice annotation on the pull request and which fails the job only where the command itself fails | always |\n"
    "| `unit`, one job for each shard | `macos-latest` | the install, Python 3.12 for the pull request check's cases, and the files `changes` dealt to the shard through `pnpm --filter @owlery/desktop run test:unit`, or `--shard=<n>/<count>` where `changes` read no records, with the typecheck before it in the first shard; each `unit` job and `app` keep their times record as an artifact | `changes` printed `suite` and the pull request's base is `main` |\n"
    "| `app` | `macos-latest` | the install and `pnpm --filter @owlery/desktop run test:app` | `changes` printed `suite` and the pull request's base is `main` |\n"
    "| `check` | `ubuntu-latest` | one step that succeeds where `changes` succeeded, and `unit` and `app` either both succeeded under `suite` into `main`, or were both skipped under `documents` or under `suite` into a release branch | always, after the others |\n"
    "| `slowdowns` | `ubuntu-latest` | `node apps/desktop/scripts/slowdowns.mjs`, which reads the times records of this run's `unit` shards and `app` and of the newest earlier runs, and writes to the job's summary each file and case that ran slower than its usual time by more than the hosted runner's share (*The budget*); its steps fail nothing, so the job fails only where checking out or setting up Node fails | `changes` printed `suite` and the pull request's base is `main`, after `unit` and `app`, whatever they gave |\n"
    "\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/check-workflow-result.test.ts\n"
    "\n"
    "**The `changes` job deals the shards' files by each file's time in the newest earlier run of `check` that kept its records, and no file of the repository stores a duration.** `apps/desktop/scripts/shards.mjs` deals each test file of the layers before the built app at the head, longest first, to the shard whose files' times sum least so far, and a file the records do not hold at its layer's mean time, so each file runs in one shard. The deal finds that run among the runs the repository's list of artifacts names, the run of the highest id first, and not among a count of the newest runs of `check`, since only a run on a pull request into `main` keeps records: on 2026-12-16 the runs of seven releases' pull requests stood 9 to 144 runs of `check` apart (issues #1334 and #1338). Where no run's records can be read, vitest sorts those files by the SHA-1 of each file's path and gives each shard one slice, and `changes` says so. On 2026-12-08 vitest's slices of run 47987448349 held 1,291 s, 859 s and 664 s of files, and the same files dealt by their times would have held 938 s each (issue #1030). The count stands in the matrix of `check.yml`. Among the counts whose shards and the `app` job stay within the five macOS jobs GitHub runs at once for the repository's plan, it is the smallest whose largest shard runs shorter than the `app` job, and where none does, the matrix keeps the count it holds. The shards share those five jobs with every other run that asks for a macOS runner, a run of `check` on another pull request into `main` and a run of `package` among them, so a count that fills them makes the next such run wait for a runner. On 2026-12-09 the draft pull request of issue #1030 dealt 3 shards that spanned 503 s, 496 s and 535 s against the `app` job's 352 s. Dealt into 4 its largest shard would have run about 375 s, and into 5 about 300 s, which makes six macOS jobs. Its dealt run waited about 11 minutes for runners with four jobs, so the count stayed 3. The count is the one figure a later change moves. A stored file of durations ages and fails runs on itself, as AgenticSeal#1486 counted. A time read from a run's records only weighs the deal: a time that aged unbalances the shards and fails no run, and the next run's records replace it. A shard that grows shows in its job's time and in the reporter's step summary.\n"
    "check: apps/desktop/test/shards.test.ts apps/desktop/test/artifact-runs.test.ts apps/desktop/test/check-workflow.test.ts\n"
    "\n"
    "**A pull request into a release branch, and a pull request of documents alone, asks for no macOS runner and still has its `check` report, and each macOS job of a pull request into `main` is a job of its own, so `rerun-unstarted.yml` reruns a shard or `app` that no runner took, as it reruns any job.** A pull request that waits on `check` never waits on a job that does not run. The suite's jobs run on macOS, the one platform the app is built for.\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/check-workflow-result.test.ts\n"
    "\n"
    "**A case holds on GitHub's runner as it holds on the owner's Mac: it reads no fact of the machine it runs on that its own fact does not name, and a case that builds or starts processes carries a bound that leaves room for the runner's time.** The suite runs on the runner only in `check` of a pull request into `main`, and the release's pull request runs it after every work item of the release has merged, so a case that holds on the Mac alone holds the whole release, as the paragraph that opens **A job that fails in the hosted run of the release's pull request into `main` holds the release** states. A case whose fact is one machine's environment builds each environment it checks. In release 0.2.2 two of three work items went back that way. A case of `suite-environment.test.ts` read the run's own `PATH`, whose first git on the runner was not Apple's shim (issue #200, run 46172049317), and now builds each `PATH` it checks. The bundle case, which stands in `role-bundle-app.test.ts`, made two builds under vitest's default bound of 5 s, which took 373 ms to 470 ms on the owner's Mac and 5306 ms on the runner (issue #376, run 46213275662), and now carries 30 s. Issue #295 was a case of the same kind in release 0.0.5, eight shapes of `gh` in series near a limit of 60 s. In release 0.10.0 the case of `dialog-foot.test.ts` that reads the card's edge beside a dialog's foot asked what stood at a point half a point inside the card's side, where the foot begins one point inside it. On a page of two pixels to the point that point stood on the card, and on a page of one pixel to the point it stood on the foot, as the app started at one pixel to the point on the owner's Mac showed on 2026-12-17. The case failed both `app` jobs of pull request #1415 on the runner (issue #1416), and now reads the edge from the boxes of the card and the foot.\n"
    "\n"
    "**Every start of the built app in the suite draws its page at one pixel to the point, unless `OWLERY_TEST_SCALE` in the run's environment names another scale, so a case reads the same page on every display.** `BuiltApp.start` passes Chromium's switch `--force-device-scale-factor` to the app with the scale. Where the variable is absent or empty the scale is 1. A decimal number greater than 0 sets it, and the start refuses any other value before the app starts, naming the variable and the value. Without the switch, the app drew at the scale of whichever display stood first. On the owner's Mac that was two pixels to the point on 2026-11-26 and one on 2026-12-19, and on the hosted runner's display of 1024 by 768 it is one. So a case that read within a device pixel passed one run and failed another of the same tree. #1377's case of `dialog-foot.test.ts` passed every gate of release 0.10.0 on the Mac at two and failed both `app` jobs of #1415 at one. Of the 7 hosted `app` jobs that failed between issue #1334 and 2026-12-19, it failed 2 (issue #1445). One pixel to the point is the scale the runner draws at, so the hosted run draws as each gate did. A run that reads how the page is drawn on a display of two pixels to the point sets `OWLERY_TEST_SCALE=2`. The measurement runs and the screenshot run take the scale too. The memory measurement's row names the scale it read (`apps/desktop/test/memory.ts`).\n"
    "check: apps/desktop/test/page-scale.test.ts apps/desktop/test/page-scale-setting.test.ts\n"
    "\n"
    "**A case that fails on GitHub's runner and passes on the owner's Mac is read on the runner before the inspection, through a draft pull request into `main` from the branch of the work item that takes the case, which the orchestrator opens, whose `app` job it runs again, and which it closes unmerged.** `check.yml` starts from a pull request's events alone, a draft starts it, and only a pull request into `main` runs the suite there, so a draft into `main` is how a work item's head runs on the runner before its pull request is ready. The case's failure names what it read, so that one failed job names the cause. The reruns stop at a bound the work item's frame states. Where no job fails the case within it, the work item delivers the reads that name what they read, and the case's issue stays open for the next hosted failure, as [docs/roadmap.md *Releases and the tracker*](roadmap.md#releases-and-the-tracker) has an issue keep its case. At the inspection the orchestrator closes the draft unmerged, and the work item's pull request opens into the release branch. On 2026-12-04 the case of issue #653 that reads the keyboard after \"Cancel\" had failed 8 of 67 hosted `app` jobs since 2026-12-02, and passed on the owner's Mac. Twenty jobs of its draft then passed it and none failed, so its work item was folded to the reads alone and closes no issue.\n"
    "\n"
    "**A job that fails in the hosted run of the release's pull request into `main` holds the release until the release branch answers the failure.** Each work item's broad gate ran the suite on the owner's Mac, so a case that fails there holds on the Mac alone, or fails on work items that no gate ran together. A job no runner took is run again by `rerun-unstarted.yml`, as [docs/roadmap.md *Releases and the tracker*](roadmap.md#releases-and-the-tracker) states. A case that fails and then passes when its job runs again gets an issue that keeps the case, as the same section states, and the release merges. A case that fails again in its job's next run takes a work item of its own into the release branch, whose frame names what produces the failure, whose fix is read on the runner through a draft into `main` (the paragraph that opens **A case that fails on GitHub's runner and passes on the owner's Mac is read on the runner before the inspection**), and which merges before the release does. The release's pull request runs `check` again at that merge. Until issue #1334 every pull request ran the suite on the hosted runner, and a work item's own pull request, not the release's, was where such a case first failed.\n"
    "\n"
    "**A record of a hosted run reads each job of each attempt from GitHub's list of that attempt's jobs, and counts a job as run in an attempt only where its start and end are not those the same job had in an earlier attempt.** A rerun of some jobs, by a person or by `rerun-unstarted.yml`, carries every other job of the run into the new attempt with its result, its start and its end unchanged, so the new attempt lists jobs it never ran. An attempt that no runner took ran no case, and breaks no count of passes in a row. In release 0.6.0 three records misread attempts, and the inspector withheld each. The row on #1170 said the `app` job of a run failed in four attempts, where the job ran once and the three later attempts carried it over. #1142's record gave its four attempts about 45 minutes each, where they took 11, 16, 7 and 16 minutes. #1160's record counted an attempt no runner took as a break in its passes.\n"
    "\n"
    "**The step `install` of each macOS job of `check.yml` ends at a timeout of its own, under its job's, and `rerun-unstarted.yml` reruns once a job of a run's first attempt whose `install` failed or ran out its time.** A download that stalls keeps `pnpm install` waiting while its connection stays open: on 2026-12-03 the step printed nothing for 20 minutes until a person cancelled it, and on 2026-12-02 the rebuild of `node-pty` failed to fetch Node's headers (#719). GitHub starts the rerun's workflow from the default branch's copy, so the rerun takes effect once the default branch holds it.\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/rerun-unstarted.test.ts\n"
    "\n"
    "**Each `unit` shard and the job `app` write the record of each case's, hook's and wait's time, and keep it as an artifact of its own for the run's attempt, `case-times-unit-<shard>-<attempt>` or `case-times-app-<attempt>`, whether the job's test step passed or failed.** Each hosted run is then a record of the slower machine's times, at no cost of a run of its own. The record is kept apart from the times record, since the deal of the shards reads the first `.json` file of each times artifact it downloads.\n"
    "check: apps/desktop/test/check-workflow.test.ts\n"
    "\n"
)

# Owlery `agentory/threads/1797363384-merge-delegated-cleared-pull-request/gaps.md` at `bd0cffbc0`, line 10.
ROW_2A7D2E5C = "| That a failed run of a check of a workflow that runs for `push` and for `pull_request` on one head reads `failed` beside a later passing run for the other event, and raises its failed-check event, on GitHub: this repository's workflows run for `pull_request` alone, so the run of fix pass 1 on the real path read #1326's head, whose check suites `gh api graphql` printed with the event `pull_request` alone. The cases of `apps/desktop/test/pull-request-checks.test.ts` and `apps/desktop/test/pull-request.test.ts` hold it with a stand-in answer; the run needs a push to a repository whose workflow runs for both events, which leaves the machine | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has it take such a run and close the row, or put the push to the person as a row of `frame/questions.md` |\n"

# Owlery `agentory/threads/1797573809-a-checks-wait-ends-at-a-job-no-runner-took/gaps.md` at `29eb47519`, line 8.
ROW_AD3300BD = "| S8 of `frame/design.md`: the daemon of this build, following a pull request whose job GitHub cancels for want of a runner, shows its checks as running until the rerun's result, with no failed-check notification. No party of the run can make GitHub withhold a runner, so phase 2 ran the daemon's read on the real path only against #1076's head and against two jobs GitHub annotated as not acquired on 2026-12-15 (`trail/phases/phase-2.md`), and never against a cancellation the daemon followed as it happened. | the orchestrator, at the first such cancellation on a pull request the daemon follows, as `frame/questions.md` Q1 states and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has the orchestrator take the run and close this row |\n"

# Owlery `agentory/threads/1797573809-a-checks-wait-ends-at-a-job-no-runner-took/frame/questions.md` at `29eb47519`, lines 10 to 12.
QUESTIONS_AD3300BD = (
    "| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |\n"
    "|---|---|---|---|---|---|---|\n"
    "| Q1 | The daemon's line through a real job no runner took | Does the daemon of this build, following a pull request whose job GitHub cancels for want of a runner, show its checks as running until the rerun's result, with no failed-check notification (S8)? No read of the tree answers it, and no probe can, because the run needs GitHub to withhold a runner, which no party of the run can cause, and no pull request's head holds such a job as its newest run today (read on #1423, #1340, #1073, #1076 and #1075 on 2026-12-18). | a measurement | **Read at the first cancellation**: the orchestrator reads the work item's line and the notifications at the first such cancellation on a pull request the daemon follows, such as a release's pull request into `main`, and writes what it read on the issue. **Close on the cases**: the cases of `apps/desktop/test/unplaced-checks.test.ts` and the builder's read of #1076 stand for the run, and no reading follows. | **Read at the first cancellation**; the build and the pull request go ahead on the cases and the read of #1076. | open |\n"
)

# Owlery `agentory/threads/1797457420-stopped-pull-request-stage-restart/gaps.md` at `389016641`, line 7.
ROW_A0ECED7D = '| The issue\'s first *Done when* item on the real path: a press of "Retry pull request" on a chain stopped where its real pull request stage failed, the chain run again, its rest with the sentence that the pull request is open, the inspection section in the body on GitHub and the check `inspection` concluding `SUCCESS` at the head. No run on the real path took it: the owner chose on 2026-12-17 to leave it to the next real failure rather than open a probe issue and pull request on the public repository (`frame/plan.md` *Judgments of the run*). The cases of `test/daemon-pull-request-retry.test.ts` hold every arm with a stand-in `gh`. | a person, at the next pull request stage that fails on a work item of their own, who presses "Retry pull request" and files an issue where it does not hold, as `frame/plan.md` *Phases* row 2 states |\n'

# Owlery `agentory/threads/1797457420-stopped-pull-request-stage-restart/frame/questions.md` at `389016641`, lines 12 to 15.
QUESTIONS_A0ECED7D = (
    "No question stands open: the tree, a read of GitHub by command and the rows above answer each question the plan turns on.\n"
    "\n"
    "| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |\n"
    "|---|---|---|---|---|---|---|\n"
)

# Owlery `agentory/threads/1797232018-the-installed-app-does-not-update-itself-from-github-releases/gaps.md` at `4043a8c7b`, lines 7, 9, 10 and 12.
ROWS_502E1E89 = (
    "| The Developer ID half of S15 on the real path: a package signed with the Developer ID certificate and notarized holds `latest-mac.yml`, `Owlery-<version>-arm64-mac.zip` and its `.blockmap` beside `Owlery-arm64.dmg`, and its app holds `Contents/Resources/app-update.yml`, which `package:verify` checks. Phase 1 ran the ad hoc half and a probe of the Developer ID way's configuration signed ad hoc (`trail/phases/phase-1.md`). | the owner, by the run Q2 of `frame/questions.md` states |\n"
    "| S1 to S4, S16 and S17 on the real path. A packaged app signed with the Developer ID certificate loads `electron-updater` from its package's `node_modules` at its first look. It looks for the newest published release at its start and every six hours, ends its status line in the notice of a newer version, and answers \"Check for Updates…\" with what GitHub answered. Phase 2 ran the course with a stand-in source and a stand-in timer, the source with a stand-in updater, and the window's part in the built app started in the background. It also ran the source with the real library, from a checkout, against the repository's newest published release on 2026-12-15, and the library answered that the release holds no update files (`trail/phases/phase-2.md`). No case reaches four parts of the main process: its start of the course, its telling of each window, its six-hour timer and its loader of the library. | the owner, by the run Q1 of `frame/questions.md` states |\n"
    "| S6 and S7 on the real path. A packaged app signed with the Developer ID certificate downloads the zip of a published release from GitHub on the person's word, its status line and its dialog say how far the download is, and the trust module accepts the downloaded app: the zip holds the app's folder alone, `codesign` finds its signature holding, `codesign` finds it signed by the running app's team with a certificate Apple issued, `spctl` accepts it as notarized, and the version its `Info.plist` names is the one `latest-mac.yml` offers. Phase 3 ran the course with a stand-in source and a stand-in trust module, and the window's part in the built app started in the background with the main process's handler stood in for. It also ran the source and the trust module with the real `electron-updater` and the Mac's own tools, from a checkout, against a stand-in feed served from the crafter's scratch folder: the download arrived with its progress, and the trust module refused the downloaded app because the running app, Electron's binary signed ad hoc, names no team (`trail/phases/phase-3.md`). No machine of the run holds an app signed with a Developer ID certificate, so no run reached the accepted arm of the team's check or of the notarization's. No case reaches the main process's path to the running app's bundle that the trust module reads. | the owner, by the run Q1 of `frame/questions.md` states |\n"
    "| S8, S9 and S12 on the real path: the issue's first *Done when* line. A packaged app signed with the Developer ID certificate restarts on the person's second word into the downloaded and checked release through Electron's updater, the daemon is signalled nothing, a pane that was open is attached again in the newer window, and a session at work goes on working. It refuses the install where a daemon started from inside the app's folder runs something, and keeps running with S12's sentence where it runs from its mounted `.dmg`. Phase 4 ran the course with a stand-in source and a stand-in daemon, and the window's part in the built app started in the background with the main process's handler stood in for. It also ran the course with the real `electron-updater` and Electron's own updater, from a copy of Electron's app signed ad hoc, against a stand-in feed with the trust module and the daemon stood in for: Electron's updater refused the zip's app as no bundle of the running app's identifier, and the same app run from a read-only disk image gave S12's sentence (`trail/phases/phase-4.md`). No machine of the run holds an app signed with a Developer ID certificate, so no run reached an accepted hand-over. No case reaches three parts of the main process: its reading of the daemon for the restart (`daemon` of `src/main/main.ts`, with `startedInside` and `runsNothing` against a real `daemon.json` and `ready`), its listener of `before-quit-for-update`, without which a window's close at the restart hides the window and the app does not quit, and its handler of `Channel.restartUpdate` with the real course in a build that can update itself. | the owner, by the run Q1 of `frame/questions.md` states |\n"
)

# Owlery `agentory/threads/1797232018-the-installed-app-does-not-update-itself-from-github-releases/frame/questions.md` at `4043a8c7b`, lines 14 to 17.
QUESTIONS_502E1E89 = (
    "| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |\n"
    "|---|---|---|---|---|---|---|\n"
    "| Q1 | Whether a signed app updates itself from a published release with a session at work | The issue's first *Done when* line, on the real path. No machine of the run can take it: the repository holds no Developer ID certificate (`frame/design.md` *Grounding*, **Facts a decision stands on**), and publishing a release leaves the machine. The run: publish release N and install its `.dmg` into Applications. Open a Claude Code pane with an agent at work and start a chain's stage. Build release N+1 and keep it a draft: \"Check for Updates…\" says the app is up to date. Publish N+1: the status line names it within six hours or at the next start. Choose to download, then to restart. Then read: \"About Owlery\" names N+1; the pane is attached, its agent went on working and takes what is typed; the stage's run went on; a new pane opens in the kept daemon; and `daemon.log` holds no line of a stop. | a person | **Holds**: each reading is as stated, and the row closes. **Does not hold**: the reading that failed is filed as an issue, and a person on release N installs the next release by hand from the releases page, since release N's updater is the part that failed. | The work is built and merged on its cases with stand-ins and on the ad hoc package's run. The row stays open, and `gaps.md` *Not verified* names the owner as its answerer. | open |\n"
    "| Q2 | Whether the package workflow signs, notarizes and attaches the update's files | The signed half of the issue's second *Done when* line, and the two rows the settle of release 0.0.5 carried to the issue. No machine of the run holds the certificate. The run: set the signing secrets that `apps/desktop/src/package/package.ts` names, then start the `package` workflow for a tag that holds this work. Then read: the run's summary says \"Signed with the Developer ID certificate and notarized\" and names `latest-mac.yml`, the zip and its `.blockmap` as attached; the `verify` step printed that Gatekeeper's assessment and the notarization ticket hold and that the app carries its update configuration; and the downloaded `.dmg` opens on another Mac with no alert. | a person | **Holds**: the row closes, and the release can serve Q1 as release N. **Does not hold**: the step that failed is filed as an issue, and no release is offered to installed apps until it is fixed, since an ad hoc release carries no update's files. | The work is built on the ad hoc way's run and on the cases of the packager's configuration for both ways. The row stays open, and `gaps.md` *Not verified* names the owner as its answerer. | open |\n"
)


# Owlery `agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/gaps.md` at `1c2e0af31`, line 9.
ROW_DD24FCFD = "| closed The window that connects within seconds of a stage's push outside the suite (`frame/design.md` G4): no run on GitHub was made of it | Answered by the case of `apps/desktop/test/chain-pull-request.test.ts` that opens \"rewrites no body of the pull request the stage stored where the watch reads the earlier head GitHub still lists\": it starts the daemon from its own entry, holds the daemon's read of the branches with `heldGit` so its reading stays at the earlier cleared head, as a window connecting just after a stage's push finds it (G4), and asserts that the watch's reads after the stage send no `gh pr edit` and store no failure (executed in the build's runs and broken by round 1's probe, `trail/rounds/round-1.md`). No pull request's run on GitHub opens a window, so none could show more; Q1 of `frame/questions.md` stays with a person. |\n"

# Owlery `agentory/threads/1797573812-a-failed-inspection-check-shows-the-daemon-state/gaps.md` at `cc344dffe`, line 7.
ROW_56CCD756 = '| closed The issue\'s first *Done when* item on the real path that `frame/plan.md` *Phases* row 1 names, with no stand-in for `gh`: a probe pull request into the release branch whose head holds an inspection the daemon reads cleared and a record the check refuses; with the app built from the branch following it, once the check `inspection` has failed, the view\'s foot says "Cleared at" the cleared commit and under it the sentence with the title that `gh api "repos/<owner>/<name>/commits/<head>/check-runs?check_name=inspection"` lists for the newest run, and "Show output" on the row of `inspection` shows that title and the summary (S1, S6). The crafter cannot take it: opening a pull request on GitHub is an act contract rule 6 withholds from every agent. | Answered by the orchestrator\'s run on the real path on 2026-12-18, bounded at 20 minutes and done in 96 s: the app built from this branch at `210f18609` (no file of `apps/desktop` changed after it), through the person\'s `gh` behind a guard that passed reads and the daemon\'s body edits of the probe pull request, and no Claude session. Probe pull request #1536, from `probe/1387-apart` into `probe/1387-base` (the release branch at `620808dd2`), held records written by hand: an inspection cleared at `3362b98`, and a `frame/design.md` whose `## Rule changes` is empty, which the check refuses whoever planned and the daemon does not read where the session planned. GitHub\'s newest run of `inspection` at the head `dda5679` failed with the title "The records are refused"; the view\'s foot said "Cleared at 3362b98" and under it "The check \\"inspection\\" failed on GitHub at the pull request\'s head: The records are refused", the daemon having stored that run as the newest; "Show output" on the row of `inspection` showed the title and the summary; the daemon asked no log of that run; the app\'s only `gh` writes were the body edits of #1536. The same driver over a build of the release branch at `620808dd2`, against a stand-in `gh`, failed the sentence, the output and the log criteria. #1536 is closed unmerged and both probe branches are deleted. |\n'


test_census = census_case(TARGET)
