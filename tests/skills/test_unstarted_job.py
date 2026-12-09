"""`skills/code-review/scripts/unstarted_job.py`, one class per function.
The job answers are the values `gh api repos/{owner}/{repo}/actions/jobs/<id>`
gave on 2026-12-09 (`frame/design.md` *Grounding* G4)."""

import os

import pytest
from conftest import ROOT, census_case, load_module

TARGET = "skills/code-review/scripts/unstarted_job.py"

JOB = load_module(os.path.join(ROOT, *TARGET.split("/")), "unstarted_job_under_test")

LINK = "https://github.com/MichaelYcJo/owlery/actions/runs/48170419437/job/147846792147"
NO_RUNNER = {"conclusion": "cancelled", "runner_id": 0, "steps": []}


class Test_job_id:
    def test_accepts_a_link_of_a_job_and_answers_the_jobs_own_id(self):
        """H2, G8."""
        assert JOB.job_id(LINK) == "147846792147"
        assert JOB.job_id(LINK + "?pr=1076") == "147846792147"

    @pytest.mark.parametrize(
        "link",
        [
            None,
            "",
            12,
            "https://github.com/o/r/actions/runs/1",
            "https://github.com/o/r/actions/runs/1/job/",
            "https://github.com/o/r/actions/runs/1/job/x1",
            "https://github.com/o/r/actions/runs/a/job/1",
            "https://github.com/o/r/actions/runs/1/job/1/attempts",
            "https://ci.example.com/build/12",
        ],
    )
    def test_refuses_a_link_that_names_no_job(self, link):
        """H2: absent, empty, no string, or not of the form."""
        assert JOB.job_id(link) is None


class Test_took_no_runner:
    def test_accepts_the_three_values_of_a_job_no_runner_took(self):
        assert JOB.took_no_runner(NO_RUNNER) is True

    @pytest.mark.parametrize(
        "changed",
        [
            {"conclusion": "failure"},
            {"conclusion": "Cancelled"},
            {"conclusion": None},
            {"steps": [{"name": "Set up job"}]},
            {"steps": None},
            {"runner_id": 7},
            {"runner_id": None},
            {"runner_id": False},
            {"runner_id": 0.0},
            {"runner_id": "0"},
        ],
    )
    def test_refuses_a_job_with_any_other_value(self, changed):
        """H2: each of the three values alone keeps a job from reading as
        one no runner took."""
        assert JOB.took_no_runner({**NO_RUNNER, **changed}) is False

    def test_refuses_a_job_with_a_field_missing(self):
        for field in NO_RUNNER:
            held = {k: v for k, v in NO_RUNNER.items() if k != field}
            assert JOB.took_no_runner(held) is False


class Test_unstarted:
    def test_accepts_a_job_read_once_through_the_one_call(self):
        calls = []

        def ask(*args):
            calls.append(args)
            return NO_RUNNER

        assert JOB.unstarted(LINK, ask) is True
        assert calls == [("api", "repos/{owner}/{repo}/actions/jobs/147846792147")]

    def test_refuses_a_link_with_no_job_and_asks_nothing(self):
        def ask(*args):
            raise AssertionError("no job is read for a link that names none")

        assert JOB.unstarted("https://ci.example.com/build/12", ask) is False

    def test_passes_on_what_the_ask_raises(self):
        def ask(*args):
            raise KeyError("could not ask")

        with pytest.raises(KeyError):
            JOB.unstarted(LINK, ask)


test_census = census_case(TARGET)
