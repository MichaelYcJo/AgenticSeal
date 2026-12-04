"""The settle skill states the grammar the rules command reads.

The cases of `skills/settle/scripts/rules.py`'s functions stand in
`tests/skills/test_rules.py`, and its `Test_module` holds the case that
renders the record layout document. The case that reads the `rule` marker's
registration stands in `tests/test_conftest.py`'s `Test_module`.
"""

import os

from conftest import ROOT, census_case, flattened, section

TARGET = "skills/settle/rule-changes.md"

SETTLE = os.path.join(ROOT, *TARGET.split("/"))


def test_settle_owns_the_grammar():
    """The grammar is stated once, in the settle skill, the document a spec's
    author reads; this module and `rules.py` only read it."""
    with open(SETTLE, encoding="utf-8") as handle:
        text = handle.read()
    shape = flattened(section(text, "## A rule has one shape"))
    for phrase in (
        # The label `skills/settle/scripts/rules.py#LABEL` matches at a check
        # line, which a framer writes into a rule.
        "`check: `",
        # The marker a test carries for a rule its check line names by
        # marker, which `rules.py` reads off the collected tests.
        '`@pytest.mark.rule("<marker>")`',
        # The command a person runs to read every check line.
        "`agentic rules --check`",
    ):
        assert phrase in shape, f"settle no longer says: {phrase!r}"


test_census = census_case(TARGET)
