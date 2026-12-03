"""`.github/scripts/release_mark.py`, one class per function.

The release mark is drawn and attached at publish time (#718). The push to
`main` that ships a release, or a tag pushed by hand, tags it and publishes
the note (#1117); a second job then runs the suite at the tag, draws one
mark for the release, attaches it, and replaces the note's header with the
image beside the stamp's results (#1153). Any failure leaves the note as it
was.

Since #857 (work item 1793152332) the mark is the page form of the stamp's
mark: `release_mark.py#draw` copies the PNG `.claude-plugin/plugin.json`
names as its `icon`. The draw's cases build that manifest and a PNG in a
fixture tree with the standard library, so no case here imports an imaging
library. The publishing cases run a stand-in for `draw`, and the draw's
refusals run the real one.

#942's phase 6 placed these cases from
`tests/behaviour/test_the_release_mark_is_drawn.py`, which keeps the cases that read
the publishing workflow and the documents.
"""

import json
import os
import struct
import subprocess
import zlib

import pytest
from conftest import ROOT, census_case, config_json, mark_root, symlink_or_skip
from conftest import load_module as load
from test_settle import unanswered

TARGET = ".github/scripts/release_mark.py"

SCRIPT = os.path.join(ROOT, ".github", "scripts", "release_mark.py")
STAMP_SCRIPT = os.path.join(ROOT, "skills", "verify", "scripts", "stamp.py")

# A release's rows in the shape `release_rows` returns. The version is the
# illustrative one `tests/behaviour/test_release_hygiene.py` exempts; the rest are
# neutral numbers in the widths a real release has.
ROWS = [
    ("CLEARED", "v1.2.3"),
    ("tag", "aaa11111"),
    ("", "main"),
    ("PRs", "10 merged"),
    ("issues", "11 closed"),
    ("suite", "7003 passed, 66 skipped"),
    ("items", "10 . 27 rounds"),
    ("capped", "6 of 10"),
    ("deferred", "13 issues"),
]


def release_mark():
    return load(SCRIPT, "agentic_release_mark_for_tests")


def png_bytes(width, height):
    """A valid RGBA PNG of `width` by `height` transparent pixels, built with
    the standard library: the signature, then `IHDR`, `IDAT` and `IEND`."""

    def chunk(kind, body):
        crc = zlib.crc32(kind + body)
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", crc)

    header = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    rows = b"".join(b"\x00" + b"\x00" * 4 * width for _ in range(height))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(rows))
        + chunk(b"IEND", b"")
    )


# Where the fixture manifest puts the page image: not the tree's own
# `./.claude-plugin/icon.png`, so a draw that reads a fixed path instead of
# the manifest's `icon` copies nothing.
FIXTURE_ICON = "./art/mark.png"


def page_image(root, icon=FIXTURE_ICON, data=None):
    """Under the directory `root`, a `.claude-plugin/plugin.json` naming
    `icon` as its `icon`, and `data` written at that path where `data` is
    given. The manifest spells the path with `/`, so it is split before it
    is joined."""
    meta = root / ".claude-plugin"
    meta.mkdir(exist_ok=True)
    (meta / "plugin.json").write_text(
        json.dumps({"name": "x", "icon": icon}), encoding="utf-8"
    )
    if data is not None:
        target = root.joinpath(*icon.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


SUITE_KEY = "mark-1234567890"
# The suite `wired` records for the mark to read: ten `test` lines, whose two
# counts differ from each other and from every other count the header
# holds, so a count put in another badge shows. The broad gate's reader
# resolves the path each line names, which costs seconds on the Windows leg
# for a record of a real suite's 7,069 `test` lines; no case of `main` asks the
# width of a count, which `Test_release_rows` holds over rows it is handed.
SUITE = {"passed": 7, "skipped": 3}


def recorded(tmp_path, *sessions, key=SUITE_KEY, extra=""):
    """A records directory under `tmp_path` holding one file per session,
    each a `session` line carrying `key`, a `test` line per report counted —
    `sessions` are dicts of category to count — and an `end` line with
    nothing stopped. `extra` is written as it is after the last session's
    `test` lines. Returns the directory."""
    directory = tmp_path / "records"
    directory.mkdir(exist_ok=True)
    for n, counts in enumerate(sessions):
        lines = [{"kind": "session", "key": key, "pid": n, "rootdir": str(tmp_path)}]
        for category, count in counts.items():
            outcome = "passed" if category == "passed" else "failed"
            lines += [
                {
                    "kind": "test",
                    "nodeid": f"tests/test_x.py::t{n}_{category}_{i}",
                    "when": "call",
                    "outcome": outcome,
                    "path": str(tmp_path / "tests" / "test_x.py"),
                    "category": category,
                }
                for i in range(count)
            ]
        body = "".join(json.dumps(line) + "\n" for line in lines)
        if n == len(sessions) - 1:
            body += extra
        end = {"kind": "end", "exitstatus": 0, "unplaced": 0, "stopped": []}
        body += json.dumps(end) + "\n"
        (directory / f"{key}-{n}.jsonl").write_text(body, encoding="utf-8")
    return str(directory)


ROUTING = """| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Branch | {branch} |
"""
FENCE = "`" * 3
ROUND = """# round {n}

```iadd
target: abc1234 against base
```

## Findings

{findings}
## Probes
"""
# The table the old generator's records carried, which the check's reader
# refuses.
OLD_ROUND = """# round {n}

## Verdicts

| # | Verdict | Grounds |
|---|---|---|
| 1 | deferred #12 | why |
"""


def finding(i, verdict):
    """One finding of `templates/records/sdd-round.md`'s shape: its finding
    block, and a close block reading `verdict`, none where it is `open`."""
    closed = f"{FENCE}iadd\nverdict: {verdict}\nanswer:\n{FENCE}\n\n"
    return (
        f"### {i}. a finding\n\n{FENCE}iadd\nseverity: should\nlocation: `f.py:{i}`\n"
        f"evidence: read `f.py:{i}`\n{FENCE}\n\nwhy\n\n"
        + ("" if verdict == "open" else closed)
    )


def tree(tmp_path, branch="feat/12-an-item", verdicts=()):
    """A repository root holding one work item that declares `branch`, with
    one round record per entry of `verdicts`, each a list of `verdict:`
    values, one finding each."""
    item = mark_root(tmp_path / "agentory") / "threads" / "1700000000-an-item"
    (item / "trail" / "rounds").mkdir(parents=True)
    (item / "routing.md").write_text(ROUTING.format(branch=branch), encoding="utf-8")
    for n, values in enumerate(verdicts, 1):
        found = "".join(finding(i, value) for i, value in enumerate(values, 1))
        (item / "trail" / "rounds" / f"round-{n}.md").write_text(
            ROUND.format(n=n, findings=found), encoding="utf-8"
        )
    return str(tmp_path)


def pr(number, branch, *labels):
    return {
        "number": number,
        "headRefName": branch,
        "labels": [{"name": name} for name in labels],
    }


REPO = "example/repo"
TAG = "v1.2.3"
# The version tag below `TAG` on its first parent, which the stand-in for
# `publish_release_note.py#previous_tag` answers.
PREVIOUS = "v1.2.2"
SHA = "aaa11111bbbbccccddddeeeeffff000011112222"
PUBLISHER = os.path.join(ROOT, ".github", "scripts", "publish_release_note.py")
OWNER = REPO.split("/")[0]
SECTION = "- **A thing that changed.** And what it changes for a reader."


def pull(number, branch, title, body="", *labels, login=OWNER):
    return {
        "number": number,
        "title": title,
        "body": body,
        "author": {"login": login, "is_bot": False},
        "headRefName": branch,
        "labels": [{"name": name} for name in labels],
    }


PULLS = [
    pull(10, "feat/12-an-item", "feat: a thing", "Closes #12", "chain: capped"),
    pull(11, "fix/13-another", "fix: another thing", "Closes #13", login="someone"),
]


class GitHub:
    """`gh` and `git` as the mark calls them: every call recorded in order,
    the note served from `body`, and any verb in `fails` answered with the
    refusal `main` turns into today's note."""

    def __init__(self, mod, body, fails=()):
        self.mod, self.body, self.fails, self.calls = mod, body, set(fails), []
        # The note of each call that sent one, read from the file its
        # `--notes-file` names at the call, since the file is gone after it.
        self.notes = []

    def gh(self, *args):
        self.calls.append(args)
        assert "--notes" not in args, "the note went to gh as an argument"
        if "--notes-file" in args:
            with open(
                args[args.index("--notes-file") + 1], encoding="utf-8", newline=""
            ) as held:
                self.notes.append(held.read())
        verb = args[1] if args[0] == "release" else args[0]
        if verb in self.fails:
            raise self.mod.Refused(f"gh {' '.join(args[:2])} failed: HTTP 502")
        if args[:2] == ("release", "view"):
            import json

            return json.dumps({"body": self.body})
        return ""

    def writes(self, verb):
        return [a for a in self.calls if a[:2] == ("release", verb)]


def note(pulls=PULLS, theme=""):
    """The note `publish_release_note.release_body` publishes for `pulls`."""
    publisher = load(PUBLISHER, "publish_release_note_for_the_mark")
    return publisher.release_body(theme, SECTION, pulls, OWNER)


# The header `publish` writes for `PULLS`, which the mark finds and replaces.
HEADER = "<p>2 pull requests merged<br>2 issues closed<br>1 outside contributor</p>"


# A badge's two colours by its label, as `(value, label)` (#1496): the mark's
# reds for `CLEARED`, green for the suite's passed count, grey for the
# skipped, capped and deferred counts, and a blue value beside a grey label
# for every other.
MARK_RED = ("d42420", "8e0c12")
GREEN = ("2ea44f", "555555")
GREY = ("6e7781", "555555")
BLUE = ("0969da", "555555")


def badge(path, alt, colours=BLUE):
    """One badge exactly as the marked header carries it (#1299): `path` is
    the label and the value as the badge service's address spells them, and
    `colours` the value's colour and the label's."""
    colour, edge = colours
    return (
        f'<img src="https://img.shields.io/badge/{path}-{colour}?labelColor={edge}" '
        f'alt="{alt}">'
    )


# The badge lines the mark writes for `PULLS` and the fixture tree, one or
# two badges to a line and the lines parted by `<br>`, in the header with the
# image and in the header without it alike (#1299, #1496).
BADGE_LINES = "<br>".join(
    [
        badge("CLEARED-v1.2.3", "CLEARED: v1.2.3", MARK_RED),
        badge("commit-aaa11111", "commit: aaa11111")
        + " "
        + badge("on-main", "on: main"),
        badge("pull%20requests-2%20merged", "pull requests: 2 merged"),
        badge("issues-2%20closed", "issues: 2 closed"),
        badge("outside%20contributors-1", "outside contributors: 1"),
        badge("suite-7%20passed", "suite: 7 passed", GREEN)
        + " "
        + badge("skipped-3", "skipped: 3", GREY),
        badge("review-1%20round", "review: 1 round")
        + " "
        + badge("work%20items-1", "work items: 1"),
        badge("capped-1", "capped: 1", GREY)
        + " "
        + badge("deferred-1", "deferred: 1", GREY),
    ]
)
# Why the mark leaves a note whose header is not `publish`'s.
NOT_THERE = (
    "the header is not in the note exactly once as `header` writes it for "
    "this release -- the note was edited after publication, a run of this "
    "job already replaced it, it went out without one, or the pull requests "
    "moved between the two lists; nothing was uploaded"
)


# The width the stand-in for `draw` answers. The real draw never answers
# it, so a note carrying it took its width from `draw`'s answer.
DRAWN_WIDTH = 123


def drawn(png):
    """`draw` as the publishing cases meet it: it writes a PNG's eight-byte
    signature at `png` and answers `DRAWN_WIDTH`."""
    with open(png, "wb") as handle:
        handle.write(b"\x89PNG\r\n\x1a\n")
    return DRAWN_WIDTH


# #1204: the key that turns the release note's mark image on, which this
# repository's `agentory/config.json` writes reading `yes`.
MARK_ROW = "Release note inspection mark"


def configured(home, value):
    """`config.json` under the `agentory/` root `home`, holding `MARK_ROW`
    reading `value`, written once per entry where `value` is a tuple; no
    file where `value` is None."""
    if value is None:
        return
    values = value if isinstance(value, tuple) else (value,)
    (home / "config.json").write_text(
        config_json(*((MARK_ROW, each) for each in values)), encoding="utf-8"
    )


def wired(
    monkeypatch,
    tmp_path,
    body=None,
    fails=(),
    pulls=PULLS,
    stand_in=True,
    mark="yes",
    **env,
):
    """The mark with a fixture suite, a fixture tree whose `MARK_ROW` reads
    `mark` (`configured`), no route to GitHub, and `drawn` standing in for
    `draw`, or the real `draw` where `stand_in` is False. The note's
    `merged_pulls` answers `pulls`, and `hub.listed` holds each range it
    was asked for."""
    mod = release_mark()
    hub = GitHub(mod, note(pulls) if body is None else body, fails)
    if stand_in:
        monkeypatch.setattr(mod, "draw", drawn)
    monkeypatch.setattr(mod, "gh", hub.gh)
    monkeypatch.setattr(mod, "tagged", lambda tag: SHA)
    monkeypatch.setattr(mod, "ROOT", tree(tmp_path, verdicts=[["deferred #12"]]))
    configured(tmp_path / "agentory", mark)
    publisher = mod.publisher()
    hub.listed = []

    def listed(repo, revisions):
        hub.listed.append((repo, revisions))
        return None if pulls is None else pulls

    monkeypatch.setattr(publisher, "merged_pulls", listed)
    monkeypatch.setattr(publisher, "previous_tag", lambda tag: PREVIOUS)
    defaults = {"TAG": TAG, "REPO": REPO, "SUITE_OUTCOME": "success"}
    defaults.update(env)
    if "SUITE_RECORDS" not in defaults:
        defaults["SUITE_RECORDS"] = recorded(tmp_path, SUITE)
    defaults.setdefault("SUITE_KEY", SUITE_KEY)
    for key in ("DRY_RUN", "MARK_PNG"):
        monkeypatch.delenv(key, raising=False)
    for key, value in defaults.items():
        monkeypatch.setenv(key, value)
    return mod, hub


# What each failure's reason says, so a case that stopped at an EARLIER
# guard than the one it is named for fails rather than passing on the wrong
# reason.
REASONS = {
    "the suite step failed": "ended failure",
    "no record carries the key": "the suite's counts cannot be read: no record under",
    "a line of the record did not parse": "did not parse as the recorder's",
    "a session of the suite stopped part-way": "sessions stopped part-way",
    "the suite counts a failure": "did not pass: 1 failed and 0 errors",
    "the suite counts an error": "did not pass: 0 failed and 1 errors",
    "the manifest cannot be read": (
        "the plugin's manifest .claude-plugin/plugin.json cannot be read"
    ),
    "the manifest names no icon": (
        "the plugin's manifest .claude-plugin/plugin.json names no icon"
    ),
    "the icon is not there": f"the icon {FIXTURE_ICON} the manifest names cannot be read",
    "the icon is not a PNG": (
        f"the icon {FIXTURE_ICON} is not a PNG: it does not open with the PNG "
        "signature and an IHDR chunk"
    ),
    "the PNG cannot be written": "the mark could not be written at",
    "the pull requests cannot be read": "the release's pull requests could not be read",
    "gh release view fails": "gh release view failed",
    "gh release upload fails": "gh release upload failed",
    "the header is not there": "not in the note exactly once",
    "the header is there twice": "not in the note exactly once",
    "the note's header holds one more count line": "not in the note exactly once",
    "the note's header holds one more digit": "not in the note exactly once",
    "gh release edit fails": "gh release edit failed",
    "a module will not load": "ImportError: no publisher",
}
# The failures `draw` raises itself, which the case meets with the real
# `draw` rather than its stand-in.
REASONS_OF_THE_DRAW = (
    "the manifest cannot be read",
    "the manifest names no icon",
    "the icon is not there",
    "the icon is not a PNG",
    "the PNG cannot be written",
)


class Test_release_rows:
    def test_accepts_the_fixed_set_of_rows_in_order_and_fits_the_panel(self):
        """S8. `release_rows` returns the fixed label set in order, the tag's
        continuation carrying `main`. Every label fits the eight-wide label
        column a dry run prints the rows in -- `deferred` is exactly eight,
        which is the only reason the column looks set by it -- and no value is
        wider than the
        release's own `PANEL_VALUE_WIDTH`, 23. A count of 0 still draws its row.

        The two widths were one number until #832: `broad_gate`'s became 41 for
        the open layout's 80 columns (S5a), and the release's rows are out of
        that work item's scope, so the release keeps 23 and no longer follows
        the gate's. The gate's width is `stamp.py`'s since #975."""
        mod = release_mark()
        rows = mod.release_rows(
            "1.2.3", "aaa11111bbbb", 10, 0, (7003, 66), (10, 27, 6, 13)
        )
        assert rows == [*ROWS[:4], ("issues", "0 closed"), *ROWS[5:]], rows
        assert all(len(label) <= 8 for label in mod.LABELS), mod.LABELS
        assert [label for label, _ in rows if label] == list(mod.LABELS)
        width = load(STAMP_SCRIPT, "stamp_for_the_release_rows").PANEL_VALUE_WIDTH
        assert mod.PANEL_VALUE_WIDTH == 23 < width, (mod.PANEL_VALUE_WIDTH, width)
        assert all(len(value) <= mod.PANEL_VALUE_WIDTH for _, value in rows), rows

    def test_a_suite_wider_than_the_value_column_moves_skipped_to_its_own_row(self):
        """S8, `questions.md` Q6. `7003 passed, 66 skipped` is exactly 23; a
        five-digit suite is 25, so `S skipped` moves under `P passed` on a
        continuation row rather than being cut at the frame. Seen red against
        the rows that wrote the value whole."""
        mod = release_mark()
        rows = mod.release_rows("1.2.3", "aaa11111", 1, 1, (10003, 166), (1, 1, 0, 0))
        at = [label for label, _ in rows].index("suite")
        assert rows[at : at + 2] == [("suite", "10003 passed"), ("", "166 skipped")]
        assert ("suite", "7003 passed, 66 skipped") in mod.release_rows(
            "1.2.3", "aaa11111", 1, 1, (7003, 66), (1, 1, 0, 0)
        )

    def test_refuses_to_count_a_chain_count_nobody_could_read(self):
        """S8, S10, `questions.md` Q8. A chain count that is None was not read:
        its row stays and says `not read`, never dropped and never 0. One issue
        and one round are singular."""
        mod = release_mark()
        rows = dict(
            (label, value)
            for label, value in mod.release_rows(
                "1.2.3", "aaa11111", 1, 1, (5, 0), (None, None, None, None)
            )
            if label
        )
        assert rows["items"] == rows["capped"] == rows["deferred"] == "not read"
        # Each row that needs two counts says `not read` when either is missing.
        half = dict(
            mod.release_rows("1.2.3", "aaa11111", 1, 1, (5, 0), (1, None, 0, 0))
        )
        assert half["items"] == "not read", half
        labels = dict(
            mod.release_rows("1.2.3", "aaa11111", 1, 1, (5, 0), (None, None, 2, None))
        )
        assert labels["capped"] == "not read", labels
        one = dict(mod.release_rows("1.2.3", "aaa11111", 1, 1, (5, 0), (1, 1, 0, 1)))
        assert one["items"] == "1 . 1 round" and one["deferred"] == "1 issue", one
        assert one["capped"] == "0 of 1", one


class Test_suite_counts:
    def test_accepts_the_record_and_reads_it_through_the_gates_reader(
        self,
        tmp_path,
    ):
        """S9 and S12 of 1791384158. `(passed, skipped)` are the counts the
        broad gate's own reader (`gate_record.py#read_record`) gives over the
        sessions carrying the key, summed; xfails and xpasses are counted and neither passed nor
        skipped, as on pytest's line."""
        mod = release_mark()
        directory = recorded(
            tmp_path,
            {"passed": 7, "skipped": 4, "xfailed": 2},
            {"passed": 5, "skipped": 2, "xpassed": 1},
        )
        assert mod.suite_counts(directory, SUITE_KEY) == (12, 6)
        assert not hasattr(mod, "ElementTree")

    @pytest.mark.parametrize(
        "case",
        [
            "no directory named",
            "no key named",
            "a directory that is not there",
            "no session carries the key",
            "a line that did not parse",
            "a session that stopped part-way",
            "a report with no file of its own",
        ],
    )
    def test_refuses_a_record_that_cannot_vouch_for_the_counts(self, tmp_path, case):
        """S9 and S12. A record nobody can read for the whole suite raises, so
        the mark falls back (S2) rather than drawing a count."""
        directory, key = recorded(tmp_path, {"passed": 10}), SUITE_KEY
        if case == "no directory named":
            directory = ""
        elif case == "no key named":
            key = ""
        elif case == "a directory that is not there":
            directory = str(tmp_path / "absent")
        elif case == "no session carries the key":
            key = "mark-0000000000"
        elif case == "a line that did not parse":
            directory = recorded(tmp_path, {"passed": 10}, extra="{cut off\n")
        elif case == "a session that stopped part-way":
            stopped = tmp_path / "records" / f"{SUITE_KEY}-0.jsonl"
            stopped.write_text(
                stopped.read_text(encoding="utf-8").replace(
                    '"stopped": []', '"stopped": [{"by": "failures", "what": "x"}]'
                ),
                encoding="utf-8",
            )
        elif case == "a report with no file of its own":
            # #869 round 1's finding 2: a report written as no line counts under
            # no category, so `passed` would be short of pytest's own line.
            left_out = tmp_path / "records" / f"{SUITE_KEY}-0.jsonl"
            left_out.write_text(
                left_out.read_text(encoding="utf-8").replace(
                    '"unplaced": 0', '"unplaced": 1'
                ),
                encoding="utf-8",
            )
        said = {
            "no directory named": "SUITE_RECORDS names no directory",
            "no key named": "SUITE_KEY names no key",
            "a directory that is not there": "carries the key",
            "no session carries the key": "carries the key",
            "a line that did not parse": "did not parse",
            "a session that stopped part-way": "stopped part-way",
            "a report with no file of its own": "counted under no category",
        }[case]
        with pytest.raises(ValueError, match=said):
            release_mark().suite_counts(directory, key)

    @pytest.mark.parametrize("category", ["failed", "error"])
    def test_a_suite_that_did_not_pass_is_not_cleared(self, tmp_path, category):
        """S9. A failure or an error in the record raises: a `CLEARED` above a red
        suite would say something false."""
        directory = recorded(tmp_path, {"passed": 10, category: 1})
        with pytest.raises(ValueError, match="did not pass"):
            release_mark().suite_counts(directory, SUITE_KEY)


class Test_chain_counts:
    def test_accepts_a_tree_and_counts_items_rounds_capped_and_deferred(self, tmp_path):
        """S10. One work item declaring the pull request's branch, three rounds
        whose verdicts defer #12, then #13 and #14, then a file: one item, three
        rounds, one capped, three distinct issues. A pull request no declaration
        names is not an item, and its label still counts. Each home is one
        `verdict:` line's (#866), so the answer naming #99 counts no fourth."""
        root = tree(
            tmp_path,
            verdicts=[
                ["fixed abc1234", "deferred #12"],
                ["deferred #13", "deferred #14", "rejected"],
                ["deferred agentory/follow-up.md", "deferred #12"],
            ],
        )
        record = (
            tmp_path
            / "agentory"
            / "threads"
            / "1700000000-an-item"
            / "trail"
            / "rounds"
            / "round-2.md"
        )
        text = record.read_text(encoding="utf-8")
        answered = text.replace(
            "answer:\n", "answer: #99 was deferred by another round\n"
        )
        assert answered != text
        record.write_text(answered, encoding="utf-8")
        pulls = [
            pr(20, "feat/12-an-item", "chain: capped"),
            pr(21, "fix/nobody-declared-this"),
        ]
        assert release_mark().chain_counts(root, pulls) == (1, 3, 1, 3)

    def test_the_mark_counts_the_issue_a_deferral_went_to_not_every_mention(
        self, tmp_path
    ):
        """#866 S3. A home is the whole of what follows `deferred`, and it names
        an issue only where it is exactly `#N`: `deferred #854 — fixed in 0.20.0
        as #858` names neither #854 nor #858, since a note belongs on the
        finding's `answer:` line. With `deferred #854` beside it, one issue was
        deferred to. A home written as prose, `deferred to #700`, names none."""
        root = tree(
            tmp_path,
            verdicts=[
                ["deferred #854 — fixed in 0.20.0 as #858", "deferred #854"],
                ["deferred to #700"],
            ],
        )
        assert release_mark().chain_counts(root, [pr(20, "feat/12-an-item")]) == (
            1,
            2,
            0,
            1,
        )

    def test_refuses_to_count_a_tree_whose_records_are_not_there(
        self, tmp_path, capsys
    ):
        """S10, `questions.md` Q1 (round 1's finding 1). A root with no
        declaration -- the records moved by #715, or retired before the tag --
        leaves the three tree rows None, and the log says why; capped is read
        from the labels alone."""
        counts = release_mark().chain_counts(
            str(tmp_path), [pr(20, "feat/12-an-item", "chain: capped")]
        )
        assert counts == (None, None, 1, None), counts
        assert "not read" in capsys.readouterr().out
        # With no capped pull request to miss, the empty tree alone is the reason.
        counts = release_mark().chain_counts(str(tmp_path), [pr(20, "feat/12-an-item")])
        assert counts == (None, None, 0, None), counts
        assert "no routing.md" in capsys.readouterr().out

    def test_a_capped_pull_request_with_no_work_item_leaves_the_tree_rows_unread(
        self, tmp_path, capsys
    ):
        """S10 (round 1's finding 1). A pull request labelled `chain: capped`
        was reviewed, so one that resolves to no declaration makes the item
        count incomplete, and the log names it."""
        root = tree(tmp_path, verdicts=[["deferred #12"]])
        pulls = [pr(20, "feat/12-an-item"), pr(21, "feat/99-retired", "chain: capped")]
        assert release_mark().chain_counts(root, pulls) == (None, None, 1, None)
        assert "#21" in capsys.readouterr().out

    def test_an_unlistable_rounds_leaves_rounds_unread_not_zero(self, tmp_path, capsys):
        """S10 (round 1's finding 2). A `rounds` that is a link holds records
        nobody can count: the rounds row is not read, and the log names it."""
        root = tree(tmp_path)
        item = tmp_path / "agentory" / "threads" / "1700000000-an-item"
        (item / "trail" / "rounds").rmdir()
        (item / "trail" / "held").mkdir()
        (item / "trail" / "held" / "round-1.md").write_text(
            "# round 1\n", encoding="utf-8"
        )
        symlink_or_skip("held", item / "trail" / "rounds", directory=True)
        assert release_mark().chain_counts(root, [pr(20, "feat/12-an-item")]) == (
            1,
            None,
            0,
            None,
        )
        out = capsys.readouterr().out
        assert "rounds" in out and "not read" in out, out

    def test_a_finding_the_reader_refuses_leaves_deferred_unread(
        self, tmp_path, capsys
    ):
        """S10 (round 1's finding 2). A finding the check's reader refuses —
        here a `deferred` with no home — is a count nobody made, so deferred is
        not read and the log names the record."""
        root = tree(tmp_path, verdicts=[["deferred #12", "deferred"]])
        assert release_mark().chain_counts(root, [pr(20, "feat/12-an-item")]) == (
            1,
            1,
            0,
            None,
        )
        assert "round-1.md" in capsys.readouterr().out

    def test_a_deferred_count_nobody_could_read_is_none_and_the_log_says_why(
        self, tmp_path, capsys
    ):
        """S10, S11 (T30). A round record the check's reader refuses — the old
        table's shape, with no `## Findings` — leaves the deferred count None,
        which the row shows as `not read`, and the log names the file; the items
        and rounds it could count stand."""
        root = tree(tmp_path, verdicts=[["deferred #12"]])
        record = (
            tmp_path
            / "agentory"
            / "threads"
            / "1700000000-an-item"
            / "trail"
            / "rounds"
        )
        (record / "round-2.md").write_text(OLD_ROUND.format(n=2), encoding="utf-8")
        counts = release_mark().chain_counts(root, [pr(20, "feat/12-an-item")])
        assert counts == (1, 2, 0, None), counts
        out = capsys.readouterr().out
        assert "round-2.md" in out and "deferred" in out, out

    def test_readers_that_will_not_load_leave_every_tree_row_unread(
        self, tmp_path, monkeypatch, capsys
    ):
        """S10. Where the shared readers cannot be loaded, the three tree rows are
        None and the log says why; capped is read from the labels alone."""
        mod = release_mark()

        def broken(*_):
            raise ImportError("no reader")

        monkeypatch.setattr(mod, "readers", broken)
        counts = mod.chain_counts(
            tree(tmp_path), [pr(20, "feat/12-an-item", "chain: capped")]
        )
        assert counts == (None, None, 1, None), counts
        assert "no reader" in capsys.readouterr().out

    def test_refuses_to_end_the_mark_where_a_reader_is_absent(
        self, tmp_path, monkeypatch, capsys
    ):
        """#1482. An absent reader is `lib/sibling.py#Absent`, a `SystemExit(2)`,
        which is no `Exception`. It leaves the three tree rows unread as S10's
        failed load does, and the mark goes on, so the loader's sentence,
        which says nothing was read, is kept back and the line here names
        the absent file (round 1, finding 1)."""
        mod = release_mark()
        import sibling

        plugin = tmp_path / "no-plugin"
        monkeypatch.setattr(sibling, "ROOT", str(plugin))
        counts = mod.chain_counts(
            tree(tmp_path), [pr(20, "feat/12-an-item", "chain: capped")]
        )
        assert counts == (None, None, 1, None), counts
        said = capsys.readouterr()
        assert said.err == ""
        absent = plugin / "skills" / "code-review" / "scripts" / "chain_check.py"
        assert (
            "the chain rows are not read: the round record's readers did not "
            f"load ({absent} is absent)"
        ) in said.out


class Test_main:
    def test_names_an_absent_module_in_its_own_line_and_exits_0(
        self, monkeypatch, tmp_path, capsys
    ):
        """#1482. The mark exits 0 whatever fails, so an absent module is
        named in the `no mark` line and the warning, and the loader's
        sentence, whose "Nothing was read." pairs with exit 2, is kept back
        (round 2, finding 1)."""
        mod = release_mark()
        import sibling

        plugin = tmp_path / "no-plugin"
        monkeypatch.setattr(sibling, "ROOT", str(plugin))
        monkeypatch.setenv("TAG", "v0.0.1")
        monkeypatch.setenv("REPO", "o/r")
        monkeypatch.delenv("DRY_RUN", raising=False)
        assert mod.main() == 0
        said = capsys.readouterr()
        assert said.err == ""
        absent = plugin / ".github" / "scripts" / "publish_release_note.py"
        assert said.out.splitlines() == [
            f"no mark: {absent} is absent -- the note stays as it was published",
            f"::warning::release mark skipped: {absent} is absent",
        ]

    @pytest.mark.parametrize("mark", ["yes", "no"])
    def test_a_marked_note_past_the_argument_bound_goes_whole_as_a_file(
        self, monkeypatch, tmp_path, mark
    ):
        """#1804 S2 and S3. Both edits, with the image and without it, send
        the marked note as the file `--notes-file` names, whole, and no
        argument of the edit comes near Linux's bound of 131,072 bytes on
        one argument, for a note past it. Seen red with each edit passing
        `--notes <marked>`."""
        tail = "\n\n" + "가" * 50_000
        published = note(theme="A theme.") + tail
        mod, hub = wired(monkeypatch, tmp_path, body=published, mark=mark)
        assert mod.main() == 0
        (edit,) = hub.writes("edit")
        assert len(hub.notes[-1].encode("utf-8")) > 131_072
        assert hub.notes[-1].endswith(tail)
        assert HEADER not in hub.notes[-1]
        assert max(len(str(a).encode("utf-8")) for a in edit) < 4_096

    def test_accepts_a_published_note_and_replaces_its_header(
        self, monkeypatch, tmp_path
    ):
        """S1, S7, #1009 S3, #1153 S3, and #1496 S5. The PNG is uploaded as
        `mark.png` before the edit, and the edited note is the published one
        with its header paragraph replaced by the marked one: the image at
        the release-download URL with alt text naming it and the display
        width `draw` answered, floated left, then the stamp's results as
        badges (#1299 S6), then the break that clears the float -- every
        other byte unchanged, so the theme and the first fold follow. The
        PNG is `DENSITY` times that width (#1009 S1), so the width is what
        keeps it from showing twice its size. Seen red before `main`
        existed, before the image carried a width, by a width the note
        computed apart from `draw`, against the mark that replaced the
        glance table with a heading, the image and one line of the counts,
        against the mark that wrote the results as text, and against the
        header that was a table of two cells."""
        published = note(theme="A theme.")
        mod, hub = wired(monkeypatch, tmp_path, body=published)
        assert mod.main() == 0
        (upload,) = hub.writes("upload")
        assert upload[:3] == ("release", "upload", TAG)
        assert os.path.basename(upload[3]) == "mark.png" and os.path.isfile(upload[3])
        assert upload[4:] == ("--repo", REPO)
        (edit,) = hub.writes("edit")
        assert edit[:5] == ("release", "edit", TAG, "--repo", REPO)
        body = hub.notes[-1]
        image = f"https://github.com/{REPO}/releases/download/{TAG}/mark.png"
        cleared = (
            f'<p><img src="{image}" alt="The 1.2.3 release mark" '
            f'width="{DRAWN_WIDTH}" align="left">{BADGE_LINES}<br clear="left"></p>'
        )
        assert published.count(HEADER) == 1, published[:400]
        assert body == published.replace(HEADER, cleared), body[:800]
        assert body.startswith(
            f"{cleared}\n\nA theme.\n\n<details>\n<summary>✨ Features (1)</summary>"
        ), body[:800]
        assert hub.calls.index(upload) < hub.calls.index(edit)
        # S9 of #1671: the counts are the pull requests the tag's range names,
        # the range the note's summary is read from.
        assert hub.listed == [(REPO, f"{PREVIOUS}..{TAG}")], hub.listed

    @pytest.mark.parametrize(
        "mark, warned",
        [
            pytest.param(None, None, id="absent"),
            pytest.param("", None, id="empty"),
            pytest.param(
                "Yes",
                f"`{MARK_ROW}` reads `Yes`, not `yes`, so the key is not read "
                "and the note's header holds the results without the mark's image",
                id="Yes",
            ),
            pytest.param(
                "on",
                f"`{MARK_ROW}` reads `on`, not `yes`, so the key is not read "
                "and the note's header holds the results without the mark's image",
                id="on",
            ),
            pytest.param(
                "true",
                f"`{MARK_ROW}` reads `true`, not `yes`, so the key is not read "
                "and the note's header holds the results without the mark's image",
                id="true",
            ),
            pytest.param(
                ("yes", "yes"),
                f"`{MARK_ROW}` is not read: `{MARK_ROW}` appears 2 times — one "
                "value; the note's header holds the results without the mark's "
                "image",
                id="written twice",
            ),
        ],
    )
    def test_a_row_other_than_yes_attaches_nothing_and_puts_the_results_alone(
        self, monkeypatch, tmp_path, capsys, mark, warned
    ):
        """#1204 S6, #1299 S6, and #1496 S5. Where the tree's `Release note
        inspection mark` row is absent, empty, any value but `yes`, or refused, the
        mark draws and uploads nothing, and replaces `publish`'s header with
        a paragraph of the badges the header with the image holds, with no
        float to clear, every other byte of the note unchanged. Absent and
        empty say nothing; any other value, and a refusal, are named on one
        `::warning::` line, and the exit stays 0. Seen red with the row's
        read alone removed: the upload then runs; against the mark that
        wrote the results as text; and against the header that was a table
        of one cell."""
        published = note(theme="A theme.")
        mod, hub = wired(monkeypatch, tmp_path, body=published, mark=mark)
        assert mod.main() == 0
        assert hub.writes("upload") == [], hub.calls
        (_edit,) = hub.writes("edit")
        body = hub.notes[-1]
        results = f"<p>{BADGE_LINES}</p>"
        assert body == published.replace(HEADER, results), body[:800]
        out = capsys.readouterr().out.splitlines()
        assert not any(line.startswith("copied the icon") for line in out), out
        warnings = [line for line in out if line.startswith("::warning::")]
        expected = (
            [] if warned is None else [f"::warning::release mark image: {warned}"]
        )
        assert warnings == expected, out

    def test_escapes_a_value_in_each_of_its_two_warnings(
        self, monkeypatch, tmp_path, capsys
    ):
        """S3 of #1740. A value of the key and a `TAG` that hold `%` reach the
        two `::warning::` lines, and each message stays one line with `%`
        written `%25`, as the runner unescapes it, and the exit stays 0. Seen
        red against the lines printed raw, which left `%0A` to be read as a
        line break."""
        mod, _hub = wired(monkeypatch, tmp_path, body=note(), mark="50%0A::error::x")
        assert mod.main() == 0
        out = capsys.readouterr().out.splitlines()
        (image,) = [line for line in out if line.startswith("::warning::")]
        assert "reads `50%250A::error::x`, not `yes`" in image, image
        monkeypatch.setenv("TAG", "v1%0A::x")
        assert mod.main() == 0
        out = capsys.readouterr().out.splitlines()
        skipped = [line for line in out if line.startswith("::warning::")]
        assert skipped == [
            "::warning::release mark skipped: 'v1%250A::x' is not a vX.Y.Z tag"
        ], out

    def test_queues_its_warnings_where_the_wrapper_names_a_queue(
        self, monkeypatch, tmp_path, capsys
    ):
        """S7 of #1770. With `AGENTIC_WORKFLOW_COMMANDS` naming a file, the
        image warning and the skipped warning are appended there and not
        printed, and the exit stays 0. Seen red with the warning printed as before."""
        queue = tmp_path / "queue"
        queue.write_text("", encoding="utf-8")
        monkeypatch.setenv("AGENTIC_WORKFLOW_COMMANDS", str(queue))
        mod, _hub = wired(monkeypatch, tmp_path, body=note(), mark="50%0A::error::x")
        assert mod.main() == 0
        out = capsys.readouterr().out
        assert "::warning::" not in out, out
        (queued,) = queue.read_text(encoding="utf-8").splitlines()
        assert queued.startswith("::warning::release mark image: "), queued
        monkeypatch.setenv("TAG", "v1%0A::x")
        assert mod.main() == 0
        assert "::warning::" not in capsys.readouterr().out
        skipped = queue.read_text(encoding="utf-8").splitlines()[1:]
        assert skipped == [
            "::warning::release mark skipped: 'v1%250A::x' is not a vX.Y.Z tag"
        ], skipped

    @pytest.mark.parametrize("mark", ["yes", None], ids=["yes", "absent"])
    def test_a_second_run_finds_no_header_to_replace_and_writes_nothing(
        self, monkeypatch, tmp_path, capsys, mark
    ):
        """#1153 S4, and #1204 S8 under either answer of the row. After the
        first run the note holds the marked header, with the image or
        without, so a second run of the job finds no header as `publish`
        writes it, uploads nothing and edits nothing, and its `::warning::`
        line names a run that already replaced it among the reasons. Seen
        red with the exact-header guard in `mark_release` alone removed: the
        second run then uploaded the image again and edited the note, and
        under the absent row edited it again."""
        mod, hub = wired(monkeypatch, tmp_path, mark=mark)
        assert mod.main() == 0
        (_edit,) = hub.writes("edit")
        hub.body = hub.notes[-1]
        assert HEADER not in hub.body, hub.body[:400]
        hub.calls.clear()
        capsys.readouterr()
        assert mod.main() == 0
        assert hub.writes("upload") == [] and hub.writes("edit") == [], hub.calls
        out = capsys.readouterr().out
        assert f"::warning::release mark skipped: {NOT_THERE}" in out, out

    @pytest.mark.parametrize(
        "case",
        [
            "the suite step failed",
            "no record carries the key",
            "a line of the record did not parse",
            "a session of the suite stopped part-way",
            "the suite counts a failure",
            "the suite counts an error",
            "the manifest cannot be read",
            "the manifest names no icon",
            "the icon is not there",
            "the icon is not a PNG",
            "the PNG cannot be written",
            "the pull requests cannot be read",
            "gh release view fails",
            "gh release upload fails",
            "the header is not there",
            "the header is there twice",
            "the note's header holds one more count line",
            "the note's header holds one more digit",
            "gh release edit fails",
            "a module will not load",
        ],
    )
    def test_refuses_on_any_failure_and_leaves_the_note_as_published(
        self, monkeypatch, tmp_path, capsys, case
    ):
        """S2, the case #718's box 2 asks for. Each failure, one at a time: the
        process exits 0, prints a line naming the failure and a `::warning::`
        with the same reason, and calls no `gh release edit` -- except where the
        edit is the call that failed. Nothing is uploaded either, except where
        the upload or the edit is the call that failed. Seen red by removing the
        guard each pins. The five draw cases (#857 S8) run the real `draw`
        over a fixture tree whose manifest cannot be read, names no `icon`,
        names a file that is not there or one that is not a PNG, or whose
        copy has no directory to land in. The first four were seen red
        against the draw that painted the stamp's cells, which read no
        manifest; the fifth is that draw's own refusal, kept. The two cases
        of #1496 S6 give the mark a header the note holds inside a longer
        line: the note counts an outside contributor the mark's list does
        not, or 12 pull requests where the mark counts 2. The paragraph's
        `<p>` and `</p>` are what keep the mark's header from matching
        there, so both were seen red against a `header` that wrote the count
        lines with no `<p>` and `</p>` around them."""
        env, fails, body, pulls = {}, (), None, PULLS
        stand_in = case not in REASONS_OF_THE_DRAW
        if case == "the suite step failed":
            env["SUITE_OUTCOME"] = "failure"
        elif case == "no record carries the key":
            env["SUITE_KEY"] = "mark-0000000000"
        elif case == "a line of the record did not parse":
            env["SUITE_RECORDS"] = recorded(
                tmp_path, {"passed": 10}, extra="{cut off\n"
            )
        elif case == "a session of the suite stopped part-way":
            env["SUITE_RECORDS"] = recorded(tmp_path, {"passed": 10}, extra="")
            stopped = tmp_path / "records" / f"{SUITE_KEY}-0.jsonl"
            stopped.write_text(
                stopped.read_text(encoding="utf-8").replace(
                    '"exitstatus": 0', '"exitstatus": 2'
                ),
                encoding="utf-8",
            )
        elif case == "the suite counts a failure":
            env["SUITE_RECORDS"] = recorded(tmp_path, {"passed": 10, "failed": 1})
        elif case == "the suite counts an error":
            env["SUITE_RECORDS"] = recorded(tmp_path, {"passed": 10, "error": 1})
        elif case == "the pull requests cannot be read":
            pulls = None
        elif case == "gh release view fails":
            fails = ("view",)
        elif case == "gh release upload fails":
            fails = ("upload",)
        elif case == "gh release edit fails":
            fails = ("edit",)
        elif case == "the header is not there":
            body = note().replace("2 issues closed", "3 issues closed")
        elif case == "the note's header holds one more count line":
            body = note()
            pulls = [{**p, "author": {"login": OWNER, "is_bot": False}} for p in PULLS]
        elif case == "the note's header holds one more digit":
            body = note().replace("2 pull requests merged", "12 pull requests merged")
        elif case == "the header is there twice":
            body = note() + "\n\n" + note().split("\n\n<details>")[0]
        mod, hub = wired(
            monkeypatch,
            tmp_path,
            body=body if body is not None else (note() if pulls is not None else ""),
            fails=fails,
            pulls=pulls,
            stand_in=stand_in,
            **env,
        )
        if case == "the manifest cannot be read":
            page_image(tmp_path)
            (tmp_path / ".claude-plugin" / "plugin.json").write_text(
                "{cut off", encoding="utf-8"
            )
        elif case == "the manifest names no icon":
            page_image(tmp_path)
            (tmp_path / ".claude-plugin" / "plugin.json").write_text(
                json.dumps({"name": "x"}), encoding="utf-8"
            )
        elif case == "the icon is not there":
            page_image(tmp_path)
        elif case == "the icon is not a PNG":
            page_image(tmp_path, data=b"<svg/>")
        elif case == "the PNG cannot be written":
            page_image(tmp_path, data=png_bytes(10, 10))
            nowhere = str(tmp_path / "no-such-directory")
            monkeypatch.setattr(mod.tempfile, "mkdtemp", lambda **_: nowhere)
        elif case == "a module will not load":

            def publisher():
                raise ImportError("no publisher")

            monkeypatch.setattr(mod, "publisher", publisher)
        assert mod.main() == 0
        out = capsys.readouterr().out.splitlines()
        warnings = [line for line in out if line.startswith("::warning::")]
        assert len(warnings) == 1, out
        reason = warnings[0].removeprefix("::warning::release mark skipped: ")
        assert reason and [line for line in out if line.startswith("no mark: ")] == [
            f"no mark: {reason} -- the note stays as it was published"
        ], out
        assert REASONS[case] in reason, (case, reason)
        edits = hub.writes("edit")
        if case == "gh release edit fails":
            assert len(edits) == 1 and "uploaded" in reason, (edits, reason)
        else:
            assert edits == [], (case, hub.calls)
        if case not in ("gh release upload fails", "gh release edit fails"):
            assert hub.writes("upload") == [], (case, hub.calls)

    def test_a_hand_edited_note_is_left_alone_and_nothing_is_uploaded(
        self, monkeypatch, tmp_path, capsys
    ):
        """S3, and #1153 S5. A header changed by one character after
        publication is not the generated shape: the note is not edited, the
        asset is not uploaded, and the log says the header was not found."""
        edited = note().replace("2 pull requests merged", "2 pull requests  merged")
        assert edited != note()
        mod, hub = wired(monkeypatch, tmp_path, body=edited)
        assert mod.main() == 0
        assert hub.writes("upload") == [] and hub.writes("edit") == []
        out = capsys.readouterr().out
        # Round 1's finding 7: the refusal names every way the header can be
        # missing, not a hand edit alone.
        assert NOT_THERE in out, out

    def test_a_dry_run_draws_and_prints_and_writes_nothing(
        self, monkeypatch, tmp_path, capsys
    ):
        """S12. `DRY_RUN=1` writes the PNG where `MARK_PNG` says, prints the rows
        and the edited note, and calls neither `gh release upload` nor
        `gh release edit`."""
        target = tmp_path / "out" / "mark.png"
        target.parent.mkdir()
        mod, hub = wired(
            monkeypatch,
            tmp_path,
            fails=("upload", "edit"),
            DRY_RUN="1",
            MARK_PNG=str(target),
        )
        assert mod.main() == 0
        assert target.is_file()
        assert hub.writes("upload") == [] and hub.writes("edit") == []
        out = capsys.readouterr().out
        assert "deferred 1 issue" in out and "suite    7 passed, 3 skipped" in out, out
        assert 'alt="The 1.2.3 release mark"' in out, out
        assert 'alt="CLEARED: v1.2.3">' in out and 'alt="on: main">' in out, out
        assert "::warning::" not in out, out


class Test_draw:
    def test_accepts_the_png_the_manifest_names_copied_with_its_width_over_density(
        self, monkeypatch, tmp_path
    ):
        """#857 S7. Over a fixture tree whose `.claude-plugin/plugin.json`
        names `FIXTURE_ICON`, `draw` writes that PNG at the path it is
        handed, byte for byte, and answers the width in its `IHDR` chunk
        divided by `DENSITY`. Over the tree itself it copies
        `.claude-plugin/icon.png` and answers 256, the note's width for
        the 512-pixel icon (`questions.md` Q2). Seen red against the draw
        that painted the stamp's cells."""
        mod = release_mark()
        data = png_bytes(10, 6)
        page_image(tmp_path, data=data)
        out = tmp_path / "out" / "mark.png"
        out.parent.mkdir()
        monkeypatch.setattr(mod, "ROOT", str(tmp_path))
        assert mod.DENSITY == 2
        assert mod.draw(str(out)) == 5
        assert out.read_bytes() == data
        monkeypatch.setattr(mod, "ROOT", ROOT)
        own = tmp_path / "out" / "own.png"
        assert mod.draw(str(own)) == 256
        with open(os.path.join(ROOT, ".claude-plugin", "icon.png"), "rb") as handle:
            assert own.read_bytes() == handle.read()

    def test_refuses_an_icon_that_is_not_a_png_and_writes_nothing(
        self, monkeypatch, tmp_path
    ):
        """`draw` raises `Refused` naming the icon where the file the manifest
        names does not open with the PNG signature, and leaves no file at the
        path it was handed. `Test_main` holds the same refusal as the job's
        `::warning::` line; this holds it at `draw` itself."""
        mod = release_mark()
        page_image(tmp_path, data=b"GIF89a" + bytes(30))
        out = tmp_path / "mark.png"
        monkeypatch.setattr(mod, "ROOT", str(tmp_path))
        with pytest.raises(mod.Refused, match="is not a PNG"):
            mod.draw(str(out))
        assert not out.exists()


class Test_module:
    def test_the_results_are_the_stamps_rows_as_labelled_values(self):
        """S11, #1153 S3, and #1299 S5. `results` turns the rows into the
        header's badge lines, each a list of `(label, value)` pairs: the
        cleared version, then the tagged commit and its branch; then the
        suite and its skips, the review rounds and the work items, and how
        many were capped and the issues deferred. A suite split over two
        rows is one line, and a row not read says `not read` on each badge
        it feeds. Seen red against the alt sentence that carried every
        value in one string, and against the `results` that wrote the
        phrases of 0.17.0's hand-written alt text."""
        cleared, lines = release_mark().results(ROWS)
        assert cleared == [
            [("CLEARED", "v1.2.3")],
            [("commit", "aaa11111"), ("on", "main")],
        ], cleared
        assert lines == [
            [("suite", "7003 passed"), ("skipped", "66")],
            [("review", "27 rounds"), ("work items", "10")],
            [("capped", "6"), ("deferred", "13")],
        ], lines
        unread = release_mark().release_rows(
            "1.2.3", "aaa11111", 1, 1, (10003, 166), (None,) * 4
        )
        assert release_mark().results(unread)[1] == [
            [("suite", "10003 passed"), ("skipped", "166")],
            [("review", "not read"), ("work items", "not read")],
            [("capped", "not read"), ("deferred", "not read")],
        ]

    def test_a_refused_gh_or_git_call_is_a_reason_naming_the_call(self, monkeypatch):
        """S2's inputs. `gh` answers a call's stdout and turns a non-zero exit
        into `Refused` naming the call and what it printed; `tagged` does the
        same for the commit a tag names. Both are what the failure cases above
        stand in for."""

        mod = release_mark()
        seen = []

        def run(args, **_):
            seen.append(args)
            code = 1 if "edit" in args or "nope" in args[-1] else 0
            return subprocess.CompletedProcess(
                args, code, stdout=f"{SHA}\n", stderr="HTTP 502\n"
            )

        monkeypatch.setattr(subprocess, "run", run)
        assert mod.gh("release", "view", TAG) == f"{SHA}\n"
        with pytest.raises(mod.Refused, match=r"^gh release edit failed: HTTP 502$"):
            mod.gh("release", "edit", TAG, "--notes-file", "x")
        assert mod.tagged(TAG) == SHA
        gitcmd = mod.module("lib/gitcmd.py")
        assert seen[-1] == gitcmd.argv(
            "-C", os.curdir, "rev-parse", f"{TAG}^{{commit}}"
        )
        with pytest.raises(mod.Refused, match=r"^git rev-parse nope failed: HTTP 502$"):
            mod.tagged("nope")

    def test_a_gh_or_git_call_that_gave_no_answer_is_a_reason_naming_it(
        self, monkeypatch
    ):
        """#1573. A `gh` or git past `lib/gitcmd.py#TIMEOUT` is `Refused`
        with the runner's line, so `main` says it and exits 0, as for a
        refusal."""
        mod = release_mark()
        unanswered(monkeypatch, "release", "view")
        with pytest.raises(mod.Refused) as refused:
            mod.gh("release", "view", TAG)
        assert str(refused.value) == (
            f"`gh release view {TAG}` did not finish within 60 seconds"
        )
        unanswered(monkeypatch, "rev-parse")
        with pytest.raises(mod.Refused) as refused:
            mod.tagged(TAG)
        assert str(refused.value) == (
            f"`git rev-parse {TAG}^{{commit}}` did not finish within 60 seconds"
        )


test_census = census_case(TARGET)
