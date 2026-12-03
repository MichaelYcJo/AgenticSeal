"""#450: a label this repository's documents specify stops existing on the
issue it was spent on; the case here reads the document.

  A12  the document names the workflow that removes a spent label

The cases of the scripts' functions stand in their files:
`close_issues_on_release.py`'s in `tests/github/test_close_issues_on_release.py`,
and the label reader's case in
`tests/github/test_label_merged_on_release_branch.py`. `OWNER` is the
document that specifies the label.

**Shown red before it was committed (contract rule 15).** A12 was run
against the document with the one sentence it pins removed, in phase 4 of
work item `1790076050-the-release-tail-is-three-acts-no-document-names`,
which #514's fold retired.
"""

from conftest import flat

# No TARGET: its case holds the label rule in docs/releasing/issues-and-milestones.md.

OWNER = "docs/releasing/issues-and-milestones.md"


def test_the_document_names_what_spends_the_label():
    """A12. What removes a spent label was a gap #450 named, and a reader
    fills it in for themselves, differently each time, when the document
    does not."""
    # The workflow path a reader resolves for what removes the spent label,
    # and the label as
    # `.github/scripts/close_issues_on_release.py#SPENT_ON_CLOSE` spells it.
    assert (
        "`.github/workflows/close-issues-on-release.yml` removes `size: now`"
        in flat(OWNER)
    ), f"{OWNER} no longer names the workflow that removes `size: now`"
