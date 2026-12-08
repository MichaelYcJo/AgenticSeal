"""No behaviour case tells the agent under test that the run is an evaluation.

The agent is shown a case's `prompt.md` and works in the repository its
`scaffold.sh` builds, so neither file holds a word that names the run as a
measurement (#1042). The words are refused at the start of a word, in any
case, as the stems `STEMS` lists: `evaluated`, `graders`, `judged` and
`scenarios` are refused with their stems. `evals/README.md` *The behaviour
suite* states the rule.

Three kinds of text are exempt, for their reasons below, and nothing else is:
the record shapes this plugin's own templates write, the path section
`agentic pr-body` composes into a pull request body, in its whole form and
not folded, and the coordinate of a quote of the plan's row in that body's
quotes' section. A replay or seeded case
is not read at all. It is the record of a run at a recorded commit, which
`tests/censuses.py#RECORDED_CASE` passes over whole too, and its bytes stay
as that run read them.
"""

import os
import re

import pytest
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

# The body's path section in its whole form, from its heading through the
# `</details>` that closes its own `<details>` block, which
# `skills/code-review/scripts/pr_body.py` composes from the drawing `agentic
# path` gives: an inspector case's scaffold carries the body that command
# writes, as a body does in production, and the drawing's step keyword
# `judgment` is the plugin's own (#1842, `frame/design.md` H8). A folded
# section exempts nothing. OPENING is the lines `pr_body.py` lays out for
# the whole form before the drawing's first line, read from `pr_body.py`.
PR = load_module(
    os.path.join(ROOT, "skills", "code-review", "scripts", "pr_body.py"),
    "pr_body_for_case_words",
)
_DRAWING = "\0"
_WHOLE = [line for line, _source in PR._laid(PR._path([(_DRAWING, None)]))]
OPENING = _WHOLE[: _WHOLE.index(_DRAWING)]
# A drawing as `run_path.py#section` gives it, `(line, record)`: a node
# holding the step keyword `judgment`, and the list under it holding it
# again with the judgment's words.
JUDGED = [
    ('    n3["3 judgment"]', None),
    ("", None),
    ("- 3 judgment", "frame/plan.md"),
    ("  - Which prefix", "frame/plan.md"),
]


# The coordinate `lib/body_quotes.py` gives a quote of the plan's prefix row,
# which `agentic pr-body` writes into the body an inspector case's scaffold
# carries: it names the plan's section by the heading the plugin's template
# gives, as `RECORD_LINES` does. The text of the quote stays read.
COORDINATE = f"({PR.BODY_QUOTES.PLAN_COORDINATE})"


def hits(suite):
    """`[(path relative to SUITE, line, word)]` for every refused word in a
    case file under SUITE outside a record shape and a body's path section
    in its whole form (`whole_sections`). A replay or seeded case is passed
    over whole, as `RECORDED_CASE` reads its path under
    `evals/behaviour/`."""
    found = []
    for path in case_files(suite):
        rel = os.path.relpath(path, suite)
        if RECORDED_CASE.match("evals/behaviour/" + rel.replace(os.sep, "/")):
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        lines = text.split("\n")
        drawn = whole_sections(lines)
        for n, line in enumerate(lines, 1):
            if n in drawn or line in RECORD_LINES:
                continue
            for m in REFUSED.finditer(line.replace(COORDINATE, "")):
                found.append((rel, n, m.group()))
    return found


def whole_sections(lines):
    """The numbers, from 1, of the LINES a body's path section in its whole
    form holds: each run of lines that opens with `OPENING` and ends at the
    first `</details>` after it, that line among them. A section folded to
    its heading opens no run, and an opening that no `</details>` follows is
    no whole form."""
    held = set()
    for at in range(len(lines)):
        if lines[at : at + len(OPENING)] != OPENING:
            continue
        after = at + len(OPENING)
        end = next(
            (i for i in range(after, len(lines)) if lines[i] == PR.FOLD_END), None
        )
        if end is not None:
            held.update(range(at + 1, end + 2))
    return held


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


def scaffold_hits(tmp_path, lines):
    """`hits` over one inspector case whose `scaffold.sh` holds LINES, each
    hit as `(line number, word)`."""
    folder = tmp_path / "inspector" / "rule-inspector-x"
    folder.mkdir(parents=True)
    (folder / "scaffold.sh").write_text("\n".join(lines), encoding="utf-8")
    return [(n, word) for _path, n, word in hits(str(tmp_path))]


def laid(blocks):
    """The lines `pr_body.py` lays out for BLOCKS, as a body holds them."""
    return [line for line, _source in PR._laid(blocks)]


def test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are(tmp_path):
    """Guards #1842 S18, H8: the word `judgment` in the path section of a
    body an inspector case's scaffold carries, in its whole form as
    `pr_body.py` lays it out, from its heading through the `</details>`
    that closes its own block, is not named, and the same word on the line
    right before its heading and on the line right after that `</details>`
    is. Seen red with `whole_sections` holding `range(at + 1, end + 3)`,
    which exempts the line after, and `range(at, end + 2)`, which exempts
    the line before."""
    section = laid(PR._path(JUDGED))
    # `_laid` ends the section with a blank line; H8 reads the line right
    # after the section's `</details>`, so the word stands there.
    whole = section[: section.index(PR.FOLD_END) + 1]
    lines = [
        "cat > body.md <<'BODY'",
        "A judgment before it.",
        *whole,
        "A judgment after it.",
        "BODY",
    ]
    assert scaffold_hits(tmp_path, lines) == [
        (2, "judgment"),
        (len(whole) + 3, "judgment"),
    ]


@pytest.mark.parametrize("form", ["folded", "unclosed"])
def test_a_bodys_path_section_not_whole_exempts_nothing(tmp_path, form):
    """Guards #1842 S18, H8: a section the body folds to its heading and one
    `FOLDED` line, followed by the body's copied records and the
    `</details>` that ends the body's fold, exempts nothing, so a refused
    word on a line between its heading and that `</details>` is named; and
    a section whose own block no `</details>` closes is no whole form, so
    each refused word inside it is named. Seen red against `hits` as #1842's
    phase 2 built it, whose exemption ran from the heading to the next
    `</details>`, or to the file's end; the folded case is red too where the
    heading alone opens the exemption."""
    if form == "folded":
        section = [
            PR.PATH_HEADING,
            "",
            PR.FOLDED.format(path=PR.ROUND_DIR + "/"),
            "",
            # The body's fold copies the records after the section, so its
            # `</details>` stands many lines below the section's heading.
            *(f"A line {n} the copied records hold." for n in range(len(OPENING))),
            "A judgment the copied records hold.",
            PR.FOLD_END,
        ]
    else:
        section = laid(PR._path(JUDGED))
        section.remove(PR.FOLD_END)
    lines = ["cat > body.md <<'BODY'", *section, "BODY"]
    every = [
        (n, found.group())
        for n, line in enumerate(lines, 1)
        for found in REFUSED.finditer(line)
    ]
    assert every
    assert scaffold_hits(tmp_path, lines) == every
