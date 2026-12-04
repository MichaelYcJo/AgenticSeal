"""No behaviour case tells the agent under test that the run is an evaluation.

The agent is shown a case's `prompt.md` and works in the repository its
`scaffold.sh` builds, so neither file holds a word that names the run as a
measurement (#1042). The words are refused at the start of a word, in any
case, as the stems `STEMS` lists: `evaluated`, `graders`, `judged` and
`scenarios` are refused with their stems. `evals/README.md` *The behaviour
suite* states the rule.

Two kinds of text are exempt, for their reasons below, and nothing else is:
the record shapes this plugin's own templates write, and the path section
`agentic pr-body` composes into a pull request body. A replay or seeded case is
not read at all. It is the record of a run at a recorded commit, which
`tests/censuses.py#RECORDED_CASE` passes over whole too, and its bytes stay
as that run read them.
"""

import os
import re

from censuses import RECORDED_CASE
from conftest import ROOT, load_module

# No TARGET: its cases walk every case file under evals/behaviour/.

SUITE = os.path.join(ROOT, "evals", "behaviour")
FILES = ("prompt.md", "scaffold.sh")

STEMS = ("eval", "grader", "judg", "fixture", "scenario")
REFUSED = re.compile(r"(?<![a-z])(?:" + "|".join(STEMS) + r")[a-z]*", re.I)

# The record shapes a scaffold copies from this plugin's templates, as whole
# lines. The first two are `templates/records/sdd-plan.md`'s heading of the
# orchestrator's judgments and the header of its table, which the inspector
# cases' plan carries as a plan does in production; the next two are
# `templates/records/sdd-design.md`'s scenario heading and its table header;
# the last is `templates/records/sdd-round.md`'s heading. A record written in
# the plugin's shape is what the agent meets in production too.
RECORD_LINES = (
    "## Judgments of the run",
    "| Date | Judgment | Grounds | Judged against |",
    "## User scenarios & acceptance *(mandatory)*",
    "| Scenario | Given / When / Then | Verifiable how |",
    "## Not judged",
)

# The body's path section, from its heading to the end of its `<details>`
# block, which `skills/code-review/scripts/pr_body.py` composes from the
# drawing `agentic path` gives: an inspector case's scaffold carries the
# body that command writes, as a body does in production, and the drawing's
# step keyword `judgment` is the plugin's own (#1842).
PR = load_module(
    os.path.join(ROOT, "skills", "code-review", "scripts", "pr_body.py"),
    "pr_body_for_case_words",
)


def hits(suite):
    """`[(path relative to SUITE, line, word)]` for every refused word in a
    case file under SUITE outside a record shape and a body's path section.
    A replay or seeded case is
    passed over whole, as `RECORDED_CASE` reads its path under
    `evals/behaviour/`."""
    found = []
    for path in case_files(suite):
        rel = os.path.relpath(path, suite)
        if RECORDED_CASE.match("evals/behaviour/" + rel.replace(os.sep, "/")):
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        drawn = False
        for n, line in enumerate(text.split("\n"), 1):
            if line == PR.PATH_HEADING:
                drawn = True
            if drawn:
                drawn = line != PR.FOLD_END
                continue
            if line in RECORD_LINES:
                continue
            for m in REFUSED.finditer(line):
                found.append((rel, n, m.group()))
    return found


def case_files(suite):
    """Every `prompt.md` and `scaffold.sh` of a case under SUITE, sorted."""
    return sorted(
        os.path.join(directory, name)
        for directory, _dirs, names in os.walk(suite)
        for name in names
        if name in FILES
    )


def test_no_case_file_holds_a_refused_word():
    """Guards S4: no `prompt.md` and no `scaffold.sh` under
    `evals/behaviour/` holds a refused word outside a record shape and a
    recorded case; each hit is named by its file, line and word."""
    assert case_files(SUITE), "no case file was read under evals/behaviour/"
    found = hits(SUITE)
    # `evals/README.md` *No case tells the agent under test that the run is a
    # measurement.*: a word that names the run as one, which the agent under
    # test would act on were it written in the files it is shown.
    assert found == [], "\n".join(f"{p}:{n}: {word}" for p, n, word in found)


def test_a_rule_cases_word_is_named_and_a_recorded_case_is_not_read(tmp_path):
    """Guards #1487 S8: a refused word in a rule case's `prompt.md` is named
    by its file, line and word, and the same word in a replay or a seeded
    case is not read, since each is the record of a run at a recorded
    commit."""
    text = "Review the build.\nThe round is judged.\n"
    for case in ("rule-proofer-x", "replay-1-r2", "seeded-1a2b3c4d"):
        folder = tmp_path / "proofer" / case
        folder.mkdir(parents=True)
        (folder / "prompt.md").write_text(text, encoding="utf-8")
    assert hits(str(tmp_path)) == [
        (os.path.join("proofer", "rule-proofer-x", "prompt.md"), 2, "judged")
    ]


def test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are(tmp_path):
    """Guards #1842: the word `judgment` in the path section of a body an
    inspector case's scaffold carries, from its heading to the end of its
    `<details>` block, is not named, and the same word on a line after that
    block is."""
    text = "\n".join(
        [
            "cat > body.md <<'BODY'",
            PR.PATH_HEADING,
            "",
            "Drawn: each question, judgment and change of the frame.",
            "<details>",
            '    n3["3 judgment<br>Which prefix"]',
            PR.FOLD_END,
            "A judgment after the section.",
            "BODY",
        ]
    )
    folder = tmp_path / "inspector" / "rule-inspector-x"
    folder.mkdir(parents=True)
    (folder / "scaffold.sh").write_text(text, encoding="utf-8")
    assert hits(str(tmp_path)) == [
        (os.path.join("inspector", "rule-inspector-x", "scaffold.sh"), 8, "judgment")
    ]
