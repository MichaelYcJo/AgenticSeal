"""`.github/scripts/release_milestone.py`, one class per function (#1769).

The module judges which open milestones name the release by the title
`release: X.Y.Z`, and how their numbers stand against the number the
release's subjects read. It prints plain lines of four openings and fails
nothing: `milestone agrees:`, `milestone mismatch:`, `milestone absent:` and
`milestone not read:`. The cases are S1 to S8 of #1769's frame, through the
module's pure `judge` and through `report`, which reads the tracker. What the
release check does with the lines is held by
`tests/github/test_release_completeness_check.py#Test_main`.

**Nothing here reaches GitHub.** `closer.run` is replaced by a fake that
records each command and answers with the lines `gh api --jq` would print.
"""

import importlib.util
import json
import os

import pytest
from conftest import ROOT, census_case

TARGET = ".github/scripts/release_milestone.py"

SCRIPT = os.path.join(ROOT, *TARGET.split("/"))

BASE = "0.8.1"
NUMBER = "0.9.0"
REPO = "example/repo"


def module():
    spec = importlib.util.spec_from_file_location(
        "agentic_release_milestone_for_tests", SCRIPT
    )
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def lines_for(titles, number=NUMBER, base=BASE):
    return module().judge(titles, base, number)


def opening(line):
    """A line up to its first colon, with the colon: `milestone <kind>:`."""
    return line.split(":", 1)[0] + ":"


def answered(titles):
    """What `gh api --paginate --jq '.[].title | @json'` prints: one JSON
    string per line, whatever the title holds."""
    return "".join(json.dumps(t) + "\n" for t in titles)


class Tracker:
    """The one `gh api` read the module makes."""

    def __init__(self, titles=(), refusal=None):
        self.titles = list(titles)
        self.refusal = refusal
        self.calls = []

    def run(self, *args):
        self.calls.append(args)
        assert args[:2] == ("gh", "api"), args
        if self.refusal:
            raise SystemExit(self.refusal)
        return answered(self.titles)


def reported(monkeypatch, titles=(), refusal=None):
    m = module()
    tracker = Tracker(titles, refusal)
    monkeypatch.setattr(m.closer, "run", tracker.run)
    return m.report(REPO, BASE, NUMBER), tracker


class Test_judge:
    def test_accepts_a_release_title_that_names_the_number_read(self):
        """S1."""
        out = lines_for([f"release: {NUMBER}"])
        assert [opening(x) for x in out] == ["milestone agrees:"], out
        assert f"release: {NUMBER}" in out[0], out

    def test_refuses_a_mismatch_by_naming_the_number_and_each_title(self):
        """S2. The report is plain lines, and the step's wrapper keeps a
        value in them from being read as a workflow command: the report
        changes no exit code."""
        out = lines_for(["release: 0.9.1", "release: 0.12.0"])
        assert [opening(x) for x in out] == ["milestone mismatch:"], out
        assert NUMBER in out[0] and "0.9.1" in out[0] and "0.12.0" in out[0], out

    def test_names_an_absent_milestone_where_no_release_title_is_open(self):
        """S3. A goal, `backlog:` and `log:` milestone are not release
        titles, and none is named."""
        out = lines_for(["Goal: a purpose", "backlog: later", "log: notes"])
        assert [opening(x) for x in out] == ["milestone absent:"], out
        assert "Goal" not in out[0] and "backlog" not in out[0], out

    @pytest.mark.parametrize("title", ["release: 1.2", "Release: 1.2.3"])
    def test_names_a_near_title_as_not_read_and_compares_nothing_with_it(self, title):
        """S4. A title that opens with `release:` and is not H3's form is
        named, and it is neither an agreement nor a mismatch. S3: no open
        milestone carries a release title, so `milestone absent:` is printed
        beside the near title's line."""
        out = lines_for([title])
        kinds = [opening(x) for x in out]
        assert "milestone not read:" in kinds, out
        assert "milestone absent:" in kinds, out
        assert "milestone agrees:" not in kinds, out
        assert "milestone mismatch:" not in kinds, out
        assert title in "\n".join(out), out

    @pytest.mark.parametrize(
        "title",
        [
            "release: 0.9.0 ",
            "release:  0.9.0",
            "release: 0.9.0\n",
            "release: 0.9.0-rc1",
        ],
    )
    def test_reads_one_spelling_of_the_title_and_nothing_around_it(self, title):
        """S4 and H3: nothing before or after, one space after the colon.
        The trailing line break is the one a `$` anchor would let through."""
        out = lines_for([title])
        kinds = [opening(x) for x in out]
        assert "milestone not read:" in kinds, out
        assert "milestone agrees:" not in kinds, out
        assert "milestone mismatch:" not in kinds, out

    def test_a_major_is_the_owners_word_and_is_not_read_against_the_subjects(self):
        """S6. The major moves above the base's, with minor and patch 0."""
        out = lines_for(["release: 1.0.0"])
        kinds = [opening(x) for x in out]
        assert kinds == ["milestone not read:"], out
        assert "major" in out[0], out

    def test_a_version_above_the_major_with_a_minor_is_a_mismatch(self):
        """S6's edge: only a major with minor and patch 0 is the owner's
        word."""
        out = lines_for(["release: 1.1.0"])
        assert [opening(x) for x in out] == ["milestone mismatch:"], out

    def test_one_agreeing_title_among_several_prints_agrees_and_no_mismatch(self):
        """S7."""
        out = lines_for(["release: 0.9.1", f"release: {NUMBER}"])
        kinds = [opening(x) for x in out]
        assert "milestone agrees:" in kinds, out
        assert "milestone mismatch:" not in kinds, out
        assert "release: 0.9.1" in out[0], "the other open title is not named"

    def test_no_line_opens_with_text_a_title_supplied(self):
        """S8. A title that holds a line break or `::` reaches the output
        inside one line that opens with the module's own words. Seen red
        with the escaping removed."""
        hostile = [
            "release: 0.9.1\n::error::forged",
            "release: x\r\n::warning::forged",
            "release:" + chr(0x2028) + "::error::forged",
            "::error::forged",
            "release: 0.9.1\u0085::error::forged",
        ]
        out = lines_for(hostile)
        assert out, out
        for line in out:
            assert opening(line).startswith("milestone "), repr(line)
        assert len("\n".join(out).splitlines()) == len(out), repr(out)


class Test_read_titles:
    def test_accepts_every_open_milestone_title_through_the_paginated_api(
        self, monkeypatch
    ):
        """S7: a title on a later page is read, because `gh` follows the
        pages the command names."""
        m = module()
        tracker = Tracker(["goal", "release: 0.9.0"])
        monkeypatch.setattr(m.closer, "run", tracker.run)
        assert m.read_titles(REPO) == ["goal", "release: 0.9.0"]
        (call,) = tracker.calls
        assert "--paginate" in call, call
        assert any(
            "repos/example/repo/milestones" in w and "state=open" in w for w in call
        ), call

    def test_refuses_a_line_break_in_a_title_as_a_second_title(self, monkeypatch):
        """S8's read: a title holding a line break comes back as one title."""
        m = module()
        monkeypatch.setattr(m.closer, "run", Tracker(["a\nb"]).run)
        assert m.read_titles(REPO) == ["a\nb"]


class Test_report:
    def test_accepts_the_judged_lines_from_the_tracker(self, monkeypatch):
        """S1, through the read."""
        out, tracker = reported(monkeypatch, [f"release: {NUMBER}"])
        assert [opening(x) for x in out] == ["milestone agrees:"], out
        assert len(tracker.calls) == 1, tracker.calls

    def test_refuses_a_refused_read_as_one_line_carrying_the_error(self, monkeypatch):
        """S5. The comparison did not run and the line says so; the error is
        escaped, so it cannot open a line of its own."""
        out, _ = reported(monkeypatch, refusal="`gh api` failed: 403\n::error::x")
        assert [opening(x) for x in out] == ["milestone not read:"], out
        assert "403" in out[0] and "did not run" in out[0], out
        assert len("\n".join(out).splitlines()) == 1, repr(out)


class Test_module:
    def test_the_module_writes_nothing_to_the_tracker(self):
        """It reads the open milestones and decides lines; a `gh api` write
        needs a method flag, and none is named."""
        text = open(SCRIPT, encoding="utf-8").read()
        for flag in ("--method", "-X", "--input", "-f ", "-F "):
            assert flag not in text, flag


test_census = census_case(TARGET)
