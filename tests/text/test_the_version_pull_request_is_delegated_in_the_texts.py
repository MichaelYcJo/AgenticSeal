"""The texts that tell the person and the orchestrator that `agentic pr-merge`
merges the pull request that moves the release's version alone
(`frame/design.md` S12 and S13 of work item 1797303095)."""

import os

from conftest import ROOT


def flat(rel):
    """The file at REL in the tree, its line breaks read as spaces."""
    with open(os.path.join(ROOT, *rel.split("/")), encoding="utf-8") as handle:
        return " ".join(handle.read().split())


class Test_the_texts:
    def test_question_3_grants_the_version_pull_request_on_no_inspection(self):
        """S12, H2: answer 1 names the pull request that moves the release's
        version alone, once every check passed and every work item of the
        release answered this way, and says no inspector reads it."""
        text = flat("skills/implement/routing-question.md")
        assert (
            "It also merges the pull request that moves the release's version "
            "alone and carries no work item, once every check on its head passed "
            "and every work item of the release answered this way; no inspector "
            "reads that pull request."
        ) in text

    def test_the_orchestrator_merges_the_version_pull_request_last(self):
        """S13: the orchestrator's step and the merge order name the pull
        request that moves the version alone, through `agentic pr-merge`."""
        step = flat("skills/code-review/gate-to-pull-request.md")
        assert (
            "the orchestrator runs `agentic pr-merge <N>` for the pull request "
            "that moves the version alone**, from a checkout of that pull "
            "request's branch, after `agentic pr-wait <N>` exits 0."
        ) in step
        order = flat("skills/implement/merge-order.md")
        assert (
            "The pull request that moves the version alone merges after every "
            "work item of the release, through `agentic pr-merge`"
        ) in order
