"""`skills/verify/scripts/reading_pull.py`, one class per function.

The pull request a work item's reading goes on, among the ones its branch
holds (#1546, H2). The shapes of a branch's pull requests are the ones
`gh pr list --head <branch> --state all` printed for this repository's own
branches: one merged pull request, two merged ones, a merged one and a closed
one, and none.

Nothing here touches a network: each case hands `select` a runner of its own,
which records the argument list it was given.
"""

import json
import os

import pytest
from conftest import ROOT, census_case, load_module

TARGET = "skills/verify/scripts/reading_pull.py"

PULL = load_module(os.path.join(ROOT, *TARGET.split("/")), "reading_pull_under_test")


def listing(*pulls):
    """What `gh pr list --json number,state` hands back."""
    return json.dumps([{"number": n, "state": s} for n, s in pulls])


def runner(out="[]", code=0, err=""):
    """A `run_gh` that answers every call alike and records its arguments."""
    seen = []

    def run(args):
        seen.append(list(args))
        return code, out, err

    run.seen = seen
    return run


class Test_choose:
    @pytest.mark.parametrize(
        "pulls, expected",
        [
            ([(1803, "MERGED")], (1803, "MERGED")),
            ([(1674, "MERGED"), (1684, "MERGED")], (1684, "MERGED")),
            ([(1684, "MERGED"), (1674, "MERGED")], (1684, "MERGED")),
            ([(983, "CLOSED"), (987, "MERGED")], (987, "MERGED")),
            ([(5, "CLOSED"), (9, "CLOSED")], (9, "CLOSED")),
            ([(5, "OPEN"), (9, "OPEN")], (9, "OPEN")),
        ],
        ids=[
            "one merged",
            "two merged",
            "two merged, newest first",
            "merged and closed",
            "closed",
            "open",
        ],
    )
    def test_accepts_the_newest_of_the_preferred_state(self, pulls, expected):
        """S4, with the shapes G5 listed for this repository's branches."""
        assert PULL.choose([{"number": n, "state": s} for n, s in pulls]) == expected

    def test_an_open_one_outranks_a_newer_merged_one(self):
        """A pull request opened again after a merge is where the work is."""
        pulls = [{"number": 20, "state": "MERGED"}, {"number": 12, "state": "OPEN"}]
        assert PULL.choose(pulls) == (12, "OPEN")

    def test_a_merged_one_outranks_a_newer_closed_one(self):
        pulls = [{"number": 30, "state": "CLOSED"}, {"number": 12, "state": "MERGED"}]
        assert PULL.choose(pulls) == (12, "MERGED")

    def test_refuses_an_empty_listing(self):
        assert PULL.choose([]) is None

    @pytest.mark.parametrize(
        "pull",
        [
            {"number": "7", "state": "OPEN"},
            {"number": True, "state": "OPEN"},
            {"number": 7, "state": "DRAFT"},
            {"number": 7},
            {"state": "OPEN"},
            "7",
            None,
        ],
        ids=[
            "string number",
            "bool number",
            "unknown state",
            "no state",
            "no number",
            "not a mapping",
            "null",
        ],
    )
    def test_leaves_out_an_entry_that_names_no_pull_request(self, pull):
        assert PULL.choose([pull]) is None

    def test_reads_the_state_in_any_case(self):
        assert PULL.choose([{"number": 7, "state": "open"}]) == (7, "OPEN")


class Test_select:
    def test_accepts_one_listing_of_the_branchs_pull_requests_in_every_state(self):
        """H2: the one call, with the branch after `--head` and `--state all`,
        and nothing that writes."""
        run = runner(listing((12, "OPEN")))
        assert PULL.select("feat/12-a", run) == (PULL.FOUND, (12, "OPEN"))
        assert len(run.seen) == 1, run.seen
        argv = run.seen[0]
        assert argv[:2] == ["pr", "list"]
        assert argv[argv.index("--head") + 1] == "feat/12-a"
        assert argv[argv.index("--state") + 1] == "all"
        assert argv[argv.index("--json") + 1] == "number,state"
        assert int(argv[argv.index("--limit") + 1]) > 30

    def test_a_branch_with_no_pull_request_is_named_and_is_no_failure(self):
        """S3: `gh` exits 0 with `[]` for a branch with no pull request."""
        assert PULL.select("feat/12-a", runner("[]")) == (PULL.NONE, "feat/12-a")

    def test_an_empty_output_reads_as_no_pull_request(self):
        assert PULL.select("feat/12-a", runner(""))[0] == PULL.NONE

    def test_a_gh_that_gave_no_answer_is_unreadable_and_carries_the_runners_line(self):
        """S5. `None` for the code is a `gh` not on PATH or past its bound."""
        line = "`gh pr list` could not be run: `gh` is not on PATH"
        state, payload = PULL.select("b", runner("", code=None, err=line))
        assert (state, payload) == (PULL.UNREADABLE, line)

    def test_refuses_a_failed_listing_as_unreadable_with_its_first_line(self):
        state, payload = PULL.select(
            "b", runner("", code=1, err="HTTP 401\nsecond line")
        )
        assert (state, payload) == (PULL.UNREADABLE, "exit 1: HTTP 401")

    def test_a_failed_listing_with_no_words_names_its_exit(self):
        assert PULL.select("b", runner("", code=4)) == (PULL.UNREADABLE, "exit 4")

    def test_output_that_is_not_json_is_unreadable_rather_than_a_crash(self):
        state, payload = PULL.select("b", runner("not json at all"))
        assert state == PULL.UNREADABLE
        assert "not the JSON it asked for" in payload

    def test_output_that_is_not_a_list_is_unreadable(self):
        state, payload = PULL.select("b", runner('{"number": 4}'))
        assert (state, payload) == (
            PULL.UNREADABLE,
            "the listing's output is not a list of pull requests",
        )

    def test_a_listing_of_unusable_entries_is_no_pull_request(self):
        out = json.dumps([{"number": "x", "state": "OPEN"}])
        assert PULL.select("b", runner(out)) == (PULL.NONE, "b")


test_census = census_case(TARGET)
