"""`skills/code-review/scripts/pr_body.py`, one class per function.

Written by #1044's phase 1. The generator's units run in the process over a
work item written under a case's own directory, and the command with its own
`main`, so no shell runs under them. The fixture's records are the shapes
the templates under `templates/records/` give, and its round records hold
the `aicd` blocks `chain_check.py` reads.
"""

import json
import os
import re
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    config_json,
    load_module,
    mark_root,
    section,
    symlink_or_skip,
    write,
)

TARGET = "skills/code-review/scripts/pr_body.py"

PR = load_module(os.path.join(ROOT, *TARGET.split("/")), "pr_body_under_test")

NAME = "1799000000-a-body"

CHANGELOG = """\
- **The pull request body copies the records.** `agentic pr-body` writes it (#1).
- 본문의 사실은 기록에서 옵니다.
"""

# The judgments' table stands above the sections a case appends text to the end
# of, so such an addition cannot reach it.
PLAN = """\
# Implementation Plan: 1799000000-a-body

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | Which prefix the pull request's title takes: `feat:`. | The work adds a feature. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | the reader | its cases | 1111111 |
| 2 | the writer | its cases | 2222222 |

## Operational impact

None.
"""

DESIGN = """\
# Design: 1799000000-a-body

## Scope

1. The writer.

## Removes

| Removes | Coordinate | Where it lands |
|---|---|---|
| the old rule | `skills/commit-pr-convention/SKILL.md` | gone |

### A note

Nothing else goes.

Framed 2026-12-02 by framer, before the build.
"""

ROUND_1 = """\
# Review round 1: 1799000000-a-body

```iadd
target: 1111111 against main
```

## Findings

### 1. The writer drops the last line

```iadd
severity: must
location: `skills/x.py:3`
evidence: read `skills/x.py:1-3`
```

Why it matters, with its grounds.

```iadd
verdict: fixed 2222222
answer: fixed in 2222222: the writer keeps the last line now.
```

## Confirmations

The reader holds.
"""

ROUND_2 = """\
# Review round 2: 1799000000-a-body

```iadd
target: 3333333, fixes 1111111..3333333
```

## Findings

None. The fix closes round 1's finding.

## Confirmations

```iadd
confirms: round-1#1
```
The close holds.
"""

GATE = """\
# 1799000000-a-body: broad gate

```iadd
run: 2222222 against 4444444
```

```iadd
run: 3333333 against 4444444
```
"""

GAPS = """\
# Closing memo: 1799000000-a-body

## Not verified

```aicd
unverified: 1
item: the full suite
answerer: the orchestrator
state: open
```

## Not done

nothing
"""

QUESTIONS = """\
# Questions for the planner: 1799000000-a-body

## Rows

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Part first | Which part first? | a person | **(a)** or **(b)** | (a) | open |
| Q2 | Heading | Which heading? | a person | **(a)** or **(b)** | (a) | answered 2026-10-28 by the owner: **(a)** |
"""

RECORDS = {
    "changelog.md": CHANGELOG,
    "frame/design.md": DESIGN,
    "frame/plan.md": PLAN,
    "trail/phases/phase-1.md": "# Phase 1: 1799000000-a-body\n",
    "trail/phases/phase-2.md": "# Phase 2: 1799000000-a-body\n",
    "trail/rounds/round-1.md": ROUND_1,
    "trail/rounds/round-2.md": ROUND_2,
    "trail/gate.md": GATE,
    "gaps.md": GAPS,
    "frame/questions.md": QUESTIONS,
}

# S1: the fixture's generated part, written out section for section as
# `frame/design.md` *Data & interfaces* lays it out: the line it opens
# with, the changelog's section outside any fold (#1478), the two sections
# of the frame the body copies outside it too (#1743), then one fold
# whose summary names the copy, a blank line after the summary, the other
# sections, and the fold's end.
EXPECTED = """\
## From the records

## Quoted from the records

From `frame/plan.md`, the row that says why the title takes its prefix, and `frame/questions.md`, the rows a person answers.

- "Which prefix the pull request's title takes: `feat:`." (`frame/plan.md` *Judgments of the run*)
- "The work adds a feature." (`frame/plan.md` *Judgments of the run*)
- "Which part first?" (`frame/questions.md` Q1)
- "(a)" (`frame/questions.md` Q1)
- "Which heading?" (`frame/questions.md` Q2)
- "answered 2026-10-28 by the owner: **(a)**" (`frame/questions.md` Q2)

## What changed

From `changelog.md`.

- **The pull request body copies the records.** `agentic pr-body` writes it (#1).
- 본문의 사실은 기록에서 옵니다.

## What the work removes

From `frame/design.md`, its *Removes* section.

| Removes | Coordinate | Where it lands |
|---|---|---|
| the old rule | `skills/commit-pr-convention/SKILL.md` | gone |

### A note

Nothing else goes.

Framed 2026-12-02 by framer, before the build.

## Operational impact

From `frame/plan.md`, its *Operational impact* section.

None.

## Path of the work item

Drawn by `agentic path` from the work item's records and git's history of its `frame/questions.md`, `frame/plan.md`, `frame/design.md` and `frame/grounding.md`: the steps that have ended, each with the number `agentic path` gives it, each question, judgment and change of the frame at the step the history places it, and none of the gate, the inspections or the step in progress, with one short line for each step listed under the flowchart.

<details>
<summary>The path the work item took, as a flowchart, and what each step did.</summary>

```mermaid
flowchart LR
    subgraph lane_build["The parties that build"]
        n1["1 frame"]
        n2["2 phase 1"]
        n3["3 phase 2"]
        n5["5 fix 1"]
    end
    subgraph lane_check["The parties that check"]
        n4["4 round 1"]
        d4{"findings?"}
        n6["6 round 2"]
        d6{"findings?"}
        e6(["end"])
    end
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> d4
    d4 -->|"yes"| n5
    n5 --> n6
    n6 --> d6
    d6 -->|"no"| e6
    classDef refusal fill:#fdd,stroke:#a33
    class d4 refusal
    classDef pass fill:#dfd,stroke:#383
    class d6 pass
```

- 1 frame
  - 1799000000-a-body
- 2 phase 1
  - the reader
- 3 phase 2
  - the writer
- 4 round 1
  - 1 must
- 5 fix 1
  - fixed 1
- 6 round 2
  - no finding

</details>

<details>
<summary>Copied from the records in agentory/threads/1799000000-a-body/ by agentic pr-body.</summary>

## How it was built

From `frame/plan.md`, its *Phases* section.

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | the reader | its cases | 1111111 |
| 2 | the writer | its cases | 2222222 |

The phase records:

- `trail/phases/phase-1.md`
- `trail/phases/phase-2.md`

## Review rounds

### `trail/rounds/round-1.md`

```iadd
target: 1111111 against main
```

#### 1. The writer drops the last line

```iadd
severity: must
location: `skills/x.py:3`
evidence: read `skills/x.py:1-3`
```

```iadd
verdict: fixed 2222222
answer: fixed in 2222222: the writer keeps the last line now.
```

### `trail/rounds/round-2.md`

```iadd
target: 3333333, fixes 1111111..3333333
```

None. The fix closes round 1's finding.

```iadd
confirms: round-1#1
```

## Broad gate

From `trail/gate.md`.

```iadd
run: 2222222 against 4444444
```

```iadd
run: 3333333 against 4444444
```

## Not verified

From `gaps.md`.

```aicd
unverified: 1
item: the full suite
answerer: the orchestrator
state: open
```

## Not done

From `gaps.md`.

nothing

## Questions

From `frame/questions.md`.

### Rows

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Part first | Which part first? | a person | **(a)** or **(b)** | (a) | open |
| Q2 | Heading | Which heading? | a person | **(a)** or **(b)** | (a) | answered 2026-10-28 by the owner: **(a)** |

</details>
"""

# Where the fixture's path section and its fold open, and the section's
# lines as `run_path.py#section` gives them for the fixture's steps: the
# flowchart with no record, and each line of the list under it with the
# record of its step, which `RECORD_OF` names by the step's label.
PATH_AT = EXPECTED.index("## Path of the work item")
FOLD_AT = EXPECTED.index("<details>\n<summary>Copied")
RECORD_OF = {
    "1 frame": "frame/design.md",
    "2 phase 1": "frame/plan.md",
    "3 phase 2": "frame/plan.md",
    "4 round 1": "trail/rounds/round-1.md",
    "5 fix 1": "trail/rounds/round-1.md",
    "6 round 2": "trail/rounds/round-2.md",
}


def _sourced(lines):
    """LINES as `(line, record)`: None up to the blank line under the
    flowchart, and the record `RECORD_OF` names for each step's lines
    after it."""
    pairs, record = [], None
    listed = False
    for line in lines:
        if listed and line.startswith("- "):
            record = RECORD_OF[line[2:]]
        pairs.append((line, record))
        listed = listed or line == ""
    return pairs


DRAWING = _sourced(
    EXPECTED[EXPECTED.index("```mermaid") : EXPECTED.index("</details>")].split("\n")[
        :-2
    ]
)


# A plan with the prefix row alone, which a case that composes a few records
# gets in its TEXTS, so the body has the row it quotes (`lib/body_quotes.py`).
PREFIX_ONLY_PLAN = (
    "# Plan\n\n" + PLAN[PLAN.index("## Judgments of the run") : PLAN.index("## Phases")]
)


def compose(name, texts, *args, plan=True, **kw):
    """`PR.compose`, with the fixture's DRAWING where TEXTS hold a round
    record, as `run_path.py#section` gives it for the fixture, and with
    `PREFIX_ONLY_PLAN` as the plan where TEXTS hold none, unless PLAN is
    False."""
    if "trail/rounds/round-1.md" in texts:
        kw.setdefault("drawing", DRAWING)
    if plan and "frame/plan.md" not in texts:
        texts = {**texts, "frame/plan.md": PREFIX_ONLY_PLAN}
    return PR.compose(name, texts, *args, **kw)


# The work item's `pr.md`, the body's first part where the two language keys
# name one language: a quote of a record in the form `first_part` reads, with
# its coordinate, a CRLF line among them, and the `Closes` line.
OWN = '- "`agentic pr-body` writes it (#1)." (`changelog.md`, line 1)\r\n\nCloses #1.\n'
# #1453: the two language keys the body's first part is composed from, as a
# repository of one language writes them.
LANGUAGES = [
    ("Commit and pull request language", "English"),
    ("Record language", "English"),
]
# The keys of a repository whose team writes Korean over English records,
# and the work item's `pr.ko.md`, `OWN`'s quote rendered in Korean, with no
# line end after its last line.
DIFFERING = [
    ("Commit and pull request language", "Korean"),
    ("Record language", "English"),
]
TRANSLATION = '"`agentic pr-body` 가 본문을 쓴다 (#1)." (`changelog.md`, line 1)'


def item_of(tmp_path, records, own=OWN, rows=LANGUAGES, translations=None):
    """The work item NAME in the shared root of a git repository at
    `tmp_path`, whose `config.json` holds ROWS as its keys, holding RECORDS
    by path, OWN as its `pr.md`'s bytes, or no `pr.md` where OWN is None, and
    TRANSLATIONS, `{name: text}`, beside it. The repository has no commit:
    `agentic pr-body` reads the keys of the root its work item stands in, so a
    case reads its own keys and not the checkout the suite runs in."""
    home = mark_root(tmp_path / "agentory")
    write(home, "config.json", config_json(*rows))
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    item = home / "threads" / NAME
    item.mkdir(parents=True)
    for name, text in (translations or {}).items():
        (item / name).write_bytes(text.encode("utf-8"))
    for rel, text in records.items():
        write(item, rel, text)
    if own is not None:
        (item / "pr.md").write_bytes(own.encode("utf-8"))
    return item


# S9 of #1593: the refusal of a copied line that opens a fence its record
# never closes, as a person reads it.
UNCLOSED = (
    "opens a fence that no line of the record closes, and GitHub shows every "
    "line after it as code, the fold's end `</details>` among them; close the "
    "fence"
)


# The quotes' section of EXPECTED, the lines it holds that no record holds as a
# line, each a cell of a row in the form `lib/body_quotes.py` gives, and the
# number of lines it adds above the changelog's section.
QUOTES_SECTION = EXPECTED[
    EXPECTED.index("## Quoted from the records") : EXPECTED.index("## What changed")
]
QUOTE_LINES = [line for line in QUOTES_SECTION.split("\n") if line.startswith("- ")]
SHIFT = QUOTES_SECTION.count("\n")


def unsourced(text, texts):
    """The lines of TEXT that are no line of a record in TEXTS, no finding
    heading of one demoted a level, no line of the quotes' section that
    `QUOTE_LINES` names, and no line `FIXED` gives with NAME or a record's
    path filled in."""
    lines = {line for record in texts.values() for line in record.split("\n")}
    demoted = {"#" + line for line in lines}
    paths = {*texts, *RECORDS, "trail/phases/", "trail/rounds/"}
    fixed = {
        line.format(home="agentory", name=NAME, path=path)
        for line in PR.FIXED
        for path in paths
    }
    return [
        line
        for line in text.split("\n")
        if line not in lines
        and line not in demoted
        and line not in QUOTE_LINES
        and line not in fixed
        and line not in [drawn for drawn, _record in DRAWING]
    ]


# #1559: GitHub's limit on a pull request body, and the count the body is held
# to it in, UTF-16 code units, written here apart from `pr_body.py`'s own, so
# a case measures a body with a count it does not take from the module.
LIMIT = 65536
# The line a folded section holds for each record it names, as a person
# reads it.
FOLDED = (
    "Not copied here, so the body stays within GitHub's 65,536 characters: "
    "`{path}` holds what this section copies."
)
# What `agentic pr-body` says where the fold folded one section, `## Not
# verified`.
FOLDED_NOT_VERIFIED = (
    "folded `## Not verified` so the body stays within GitHub's 65,536 "
    "characters; each folded section names the record that holds it"
)


# The length of the body S5's case refuses, with every section a fold shortens
# folded: its `pr.md`, the heading line, and the copy under it with the room
# of the fixture's mark, the path's section folded to its heading and one
# fixed line among it, and the quotes' section. `## Broad gate`, `## Not verified`, `## Not done` and
# `## Operational impact` stay whole there, since each one's fold line is
# longer than its copy, so folding them as well would lengthen the body.
LENGTH = 72189


def units(text):
    """TEXT's length in UTF-16 code units."""
    return len(text.encode("utf-16-le")) // 2


def quoted_length():
    """The units the quotes' section of EXPECTED takes in the body, each line's
    end among them, counted here and not by `pr_body.py`."""
    return sum(units(line) + 1 for line in QUOTES_SECTION.rstrip("\n").split("\n")) + 1


def long_gaps(rows, cell="x" * 90):
    """`GAPS` with ROWS more lines in its `## Not verified` section, each
    holding CELL."""
    first = "```\n\n## Not done"
    extra = "".join(f"- item {n} {cell} | the orchestrator |\n" for n in range(rows))
    return GAPS.replace(first, f"```\n\n{extra}\n## Not done")


def long_questions(rows, cell="x" * 90):
    """`QUESTIONS` with ROWS more rows in its table, each holding CELL."""
    extra = "".join(
        f"| Q{n + 3} | {cell} | a person | (a) | (a) | open |\n" for n in range(rows)
    )
    return QUESTIONS + extra


def section_of(text, heading):
    """The lines of TEXT from the line HEADING to the fold's start or end, or to
    the section's own end, the next heading of its level or above, that
    `conftest.section` places."""
    lines = [heading, *section(text, heading).split("\n")]
    stop = next(
        (i for i, line in enumerate(lines) if i and line in (PR.FOLD, "</details>")),
        len(lines),
    )
    return lines[:stop]


# #1204: a manifest with the two fields the mark's address is built from and
# a `version`, which the address does not read (#1452), and the line `agentic
# pr-body` writes from it.
MANIFEST = {
    "repository": "https://github.com/owner/plugin",
    "version": "1.2.3",
    "icon": "./.claude-plugin/icon.png",
}
MARK_LINE = (
    '<img src="https://github.com/owner/plugin/raw/HEAD/.claude-plugin/icon.png" '
    'alt="Cleared" width="128">'
)
ROW = [("Pull request inspection mark", "yes")]
CLEARED = "Verdict: cleared"


def manifest_of(tmp_path, fields):
    """FIELDS written as a manifest under `tmp_path`, and its path."""
    path = tmp_path / "plugin.json"
    path.write_text(json.dumps(fields), encoding="utf-8")
    return str(path)


def git_in(repo, *args):
    """`git -C REPO <args>`'s stdout, stripped."""
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        encoding="utf-8",
    ).stdout.strip()


def history_item(tmp_path, records=RECORDS):
    """The work item NAME of `item_of`, holding RECORDS, in a history that
    is its own (#1842, H5): every record but the round records committed
    with the plan's `Status` cells empty, then a commit of the fix, then
    round 1 whose `target:` line names the first commit and whose close
    names the fix's, then round 2 whose `target:` line names round 1's
    commit, so HEAD's history holds each commit a step names."""
    built = {k: v for k, v in records.items() if "rounds" not in k}
    built["frame/plan.md"] = (
        records["frame/plan.md"]
        .replace("| 1111111 |", "| |")
        .replace("| 2222222 |", "| |")
    )
    item = item_of(tmp_path, built)
    git_in(tmp_path, "add", "-A")
    git_in(tmp_path, "commit", "-qm", "the records")
    first = git_in(tmp_path, "rev-parse", "HEAD")
    write(tmp_path, "fix.txt", "the fix\n")
    git_in(tmp_path, "add", "-A")
    git_in(tmp_path, "commit", "-qm", "the fix")
    fixed = git_in(tmp_path, "rev-parse", "HEAD")
    write(
        item,
        "trail/rounds/round-1.md",
        records["trail/rounds/round-1.md"]
        .replace("target: 1111111", f"target: {first[:9]}")
        .replace("verdict: fixed 2222222", f"verdict: fixed {fixed[:9]}"),
    )
    git_in(tmp_path, "add", "-A")
    git_in(tmp_path, "commit", "-qm", "round 1")
    second = git_in(tmp_path, "rev-parse", "HEAD")
    write(
        item,
        "trail/rounds/round-2.md",
        records["trail/rounds/round-2.md"].replace(
            "target: 3333333, fixes 1111111..3333333",
            f"target: {second[:9]}, fixes {first[:9]}..{second[:9]}",
        ),
    )
    git_in(tmp_path, "add", "-A")
    git_in(tmp_path, "commit", "-qm", "round 2")
    return item


def cleared_item(repo, row=ROW, verdict=CLEARED, base="feature/x"):
    """The work item NAME in REPO's shared root, holding RECORDS, with
    `config.json` holding the two language keys and ROW, committed; then,
    where VERDICT is given, an `inspection.md` whose one block names that
    commit against BASE with VERDICT, committed after it, as the
    orchestrator commits the inspector's verdict."""
    home = mark_root(repo / "agentory")
    write(home, "config.json", config_json(*LANGUAGES, *(row or [])))
    item = home / "threads" / NAME
    for rel, text in RECORDS.items():
        write(item, rel, text)
    (item / "pr.md").write_bytes(OWN.encode("utf-8"))
    git_in(repo, "add", "-A")
    git_in(repo, "commit", "-qm", "the build")
    if verdict is not None:
        sha = git_in(repo, "rev-parse", "HEAD")
        write(
            item,
            "inspection.md",
            f"# Inspection: {NAME}\n\n```iadd\ntarget: {sha} against {base}\n"
            f"{verdict}\n```\n",
        )
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the inspection")
    return item


class Test_compose:
    def test_accepts_a_work_item_as_the_records_text(self, tmp_path):
        """S1, and #1198's scenario *The body copies blocks*. Every section
        the design lays out, in its order, holding the records' lines: each
        round's `aicd` blocks verbatim, a finding's heading one level down
        followed by its finding block and its close block, a round with no
        finding, a line in Korean, the line `HEADING` holds first, the
        changelog's section under it and outside any fold, and one
        `<details>` around the other sections, its `<summary>` followed by a
        blank line. Seen red against the copy of a round's labelled lines,
        which held no block, and against `_composed` as 0.37.1 shipped it,
        which put the changelog's section inside the fold (#1478)."""
        texts = PR.read_item(str(item_of(tmp_path, RECORDS)))
        assert compose(NAME, texts) == EXPECTED

    def test_accepts_a_finding_block_with_its_kind_line_copied_whole(self, tmp_path):
        """#1703, S5: a round record whose finding block holds a `kind:` line
        is composed as any other, the line copied in its place in the block
        and nothing else of the body changed. Seen red against the reader as
        0.44.0 shipped it, where `chain_check.py` refused the line and the
        body was not composed."""
        line = "severity: must\n"
        kinded = line + "kind: unforeseen defect\n"
        records = {**RECORDS, "trail/rounds/round-1.md": ROUND_1.replace(line, kinded)}
        texts = PR.read_item(str(item_of(tmp_path, records)))
        assert compose(NAME, texts) == EXPECTED.replace(line, kinded, 1)

    def test_accepts_only_lines_of_the_records_or_of_fixed(self, tmp_path):
        """S2. No count, summary or rewording can appear: each line is a
        record's, a demoted finding heading, or one of `FIXED`'s."""
        texts = PR.read_item(str(item_of(tmp_path, RECORDS)))
        assert unsourced(compose(NAME, texts), texts) == []

    def test_accepts_every_round_once_in_number_order(self):
        """S3, the class of #1051's withheld body, which counted four rounds
        where five records stood: ten rounds, each listed once, `round-2.md`
        before `round-10.md`, and nothing the generator states about them."""
        texts = {
            f"trail/rounds/round-{n}.md": ROUND_2.replace("3333333", f"{n}{n}{n}abcd")
            for n in range(1, 11)
        }
        text = compose(NAME, texts)
        lines = text.split("\n")
        heads = [f"### `trail/rounds/round-{n}.md`" for n in range(1, 11)]
        assert [lines.count(head) for head in heads] == [1] * 10
        assert [lines.index(head) for head in heads] == sorted(
            lines.index(head) for head in heads
        )
        assert unsourced(text, texts) == []

    def test_accepts_every_line_of_the_questions_file_but_its_title(self):
        """S2 and S4 of #1593, and S4 of #1103, the class of #1060's and
        #857's withheld bodies, each of which left an `open` row out. Every
        line of `frame/questions.md` but its title is copied in the file's
        order: the judgments the tree answered above the table, the `## Rows`
        heading one level down, so it nests under `## Questions`, every row
        with its `Status` cell as written, whatever its language, and the
        line after the table. Seen red against `_questions` as 0.41.0
        shipped it, which copied only the lines of the table."""
        judged = "The tree answered these:\n\n- Which reader: `lib/lines.py`.\n\n"
        questions = (
            QUESTIONS.replace("| open |", "| 열림: **(a)** |").replace(
                "## Rows\n", judged + "## Rows\n"
            )
            + "\nA closing note.\n"
        )
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            "From `frame/questions.md`.",
            "",
            "The tree answered these:",
            "",
            "- Which reader: `lib/lines.py`.",
            "",
            "### Rows",
            "",
            "| # | Summary | Question | Who can answer "
            "| Options & what each implies | Default until answered | Status |",
            "|---|---|---|---|---|---|---|",
            "| Q1 | Part first | Which part first? | a person | **(a)** or **(b)** "
            "| (a) | 열림: **(a)** |",
            "| Q2 | Heading | Which heading? | a person | **(a)** or **(b)** | (a) "
            "| answered 2026-10-28 by the owner: **(a)** |",
            "",
            "A closing note.",
            "",
        ]

    def test_accepts_a_table_with_no_row_as_its_fixed_line(self):
        """S3 of #1593. A table that holds its header and its delimiter row
        and no row under them is not copied, and the fixed line
        `NO_QUESTION_ROW` stands where it stood, between the lines around
        it. Seen red against `_questions` as 0.41.0 shipped it, which copied
        the two lines of the table and nothing around them."""
        questions = (
            "# Questions for the planner: 1799000000-a-body\n\n"
            "The tree answered these:\n\n"
            "- Which reader: `lib/lines.py`.\n\n"
            "| # | Question | Who can answer | Default until answered | Status |\n"
            "|---|---|---|---|---|\n\n"
            "A closing note.\n"
        )
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            "From `frame/questions.md`.",
            "",
            "The tree answered these:",
            "",
            "- Which reader: `lib/lines.py`.",
            "",
            "`frame/questions.md` holds a table with no row under its header.",
            "",
            "A closing note.",
            "",
        ]

    def test_accepts_a_file_with_no_table_and_names_it(self):
        """S5 of #1593. A `frame/questions.md` with no table line is copied
        below its title like any other, and the fixed line
        `NO_QUESTION_TABLE` follows the copy. Seen red against `_questions`
        as 0.41.0 shipped it, which wrote that line alone and dropped the
        prose."""
        questions = (
            "# Questions for the planner: 1799000000-a-body\n\n"
            "Nothing in this work needed a person.\n"
        )
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            "From `frame/questions.md`.",
            "",
            "Nothing in this work needed a person.",
            "",
            "`frame/questions.md` holds no table line.",
            "",
        ]

    def test_accepts_a_file_with_no_title_whole(self):
        """S2 of #1593. The title left out is the first level 1 heading, so
        a file that holds none is copied whole, its first heading one level
        down. Seen red against `_questions` as 0.41.0 shipped it, which
        copied only the lines of the table."""
        questions = QUESTIONS.split("\n", 2)[2]
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            "From `frame/questions.md`.",
            "",
            "### Rows",
            "",
            *questions.split("\n")[2:6],
            "",
        ]

    def test_accepts_two_pipe_lines_with_no_delimiter_row_as_written(self):
        """S3 of #1593. Two lines that open with a pipe and hold no
        delimiter row are no table with an empty body, so they are copied
        as written and `NO_QUESTION_ROW` does not stand for them. Green
        against `_questions` as 0.41.0 shipped it, which copied every line
        that opens with a pipe; seen red with the delimiter test of
        `_rowless` removed, the body's own reading, which
        `lib/questions.py#rowless` replaced in #1844."""
        questions = "# Questions\n\n| a note |\n| another |\n"
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions")[4:6] == ["| a note |", "| another |"]

    @pytest.mark.parametrize(
        "lines, fixed",
        [
            (["  | Q1 | Which? | a person | a | a | open |"], []),
            (["|"], ["`frame/questions.md` holds no table line."]),
            (["|   "], ["`frame/questions.md` holds no table line."]),
            (["| a \\\\| b |"], ["`frame/questions.md` holds no table line."]),
            (["| a \\| b |"], []),
            (
                [
                    "  | # | Summary | Question | Status |",
                    "  |---|---|---|---|",
                    "  | Q1 | Which | Which? | open |",
                ],
                [],
            ),
            (["| # | Question | Status |", "|---|---|"], []),
            (["| a | b | c |", "|---|---|---|", "| - | - | - |"], []),
        ],
        ids=[
            "an indented row",
            "a lone pipe",
            "a pipe and spaces",
            "a pipe after two backslashes",
            "a pipe after one backslash",
            "an indented table",
            "a delimiter row of another width",
            "a first row written in dashes",
        ],
    )
    def test_accepts_the_table_lines_and_the_rowless_tables_lib_questions_reads(
        self, lines, fixed
    ):
        """S1, S2, S3, S5 and S6 of #1844, H1, H2: which lines are table
        lines and which table holds no row is `lib/questions.py`'s reading,
        the one `agentic path` draws by. Every line is copied as written; a
        lone pipe and a pipe after an even run of backslashes are no table
        line, so `NO_QUESTION_TABLE` follows the copy; an indented row and
        an indented table are table lines, so it does not; and a header over
        a delimiter row of another width is no table GitHub renders, so
        `NO_QUESTION_ROW` does not stand for it, nor for the delimiter row
        of a table whose first row is written in dashes, which stands under
        a table line and opens no table of its own. A row in a closed comment,
        S4, reaches no section: the comment's `<!--` line is refused as
        `test_refuses_a_record_it_cannot_copy_faithfully` holds of a copied
        line. Seen red against `_questions` as it stood before #1844, which
        read a table line by its first character, for each shape but the
        pipe after one backslash and the first row written in dashes."""
        questions = "# Questions\n\n" + "\n".join(lines) + "\n"
        text = compose(NAME, {"frame/questions.md": questions})
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            "From `frame/questions.md`.",
            "",
            *lines,
            "",
            *(line for line in fixed for line in (line, "")),
        ]

    def test_accepts_a_missing_record_as_its_fixed_line(self):
        """S5. A record that is not there is named in its section, never
        skipped."""
        text = compose(NAME, {"changelog.md": CHANGELOG, "gaps.md": "# Overview\n"})
        gate = compose(NAME, {"trail/gate.md": "# a gate record\n"})
        assert "`trail/gate.md` holds no run block." in gate.split("\n")
        for line in (
            "`trail/phases/` holds no phase record.",
            "`trail/rounds/` holds no round record.",
            "`trail/gate.md` is not in this work item.",
            "`gaps.md` has no `## Not verified` section.",
            "`gaps.md` has no `## Not done` section.",
            "`frame/questions.md` is not in this work item.",
        ):
            assert line in text.split("\n"), line

    def test_places_the_quotes_between_the_mark_and_the_changelog_outside_the_fold(
        self,
    ):
        """S1, S2, H2 of #1888. The quotes' section stands under `HEADING`
        after the inspection mark's line and before the changelog's section,
        and before the fold, as `EXPECTED` writes it."""
        text = compose(NAME, RECORDS, mark=PR.MARK.format(src="s", alt="a", width=1))
        lines = text.split("\n")
        assert (
            lines.index(PR.MARK.format(src="s", alt="a", width=1))
            < lines.index(PR.QUOTED)
            < lines.index("## What changed")
            < lines.index(PR.FOLD)
        )
        assert section_of(text, PR.QUOTED) == section_of(EXPECTED, PR.QUOTED)

    def test_never_folds_the_quotes_where_the_body_passes_the_limit(self):
        """S18 of #1888. A body past the limit folds the sections a fold
        shortens and leaves the quotes' section whole. Seen red with the
        section placed among the sections that fold, which folded it."""
        texts = {**RECORDS, "gaps.md": long_gaps(700)}
        text = compose(NAME, texts)
        assert FOLDED.format(path="gaps.md") in text.split("\n")
        assert section_of(text, PR.QUOTED) == section_of(EXPECTED, PR.QUOTED)

    def test_never_folds_the_flow_where_the_body_passes_the_limit(self):
        """S6 of #1872. A body past the limit folds the sections a fold
        shortens and leaves the flow's section whole, after the path's
        section: its folded form is its whole form, so no fold shortens it
        however long the body is. Seen red with the section's folded form
        holding its heading alone."""
        flow = '# User flow: x\n\n```mermaid\nflowchart TD\n    a["A"]\n```\n'
        texts = {**RECORDS, "gaps.md": long_gaps(700), "user-flow.md": flow}
        text = compose(NAME, texts)
        assert FOLDED.format(path="gaps.md") in text.split("\n")
        assert '```mermaid\nflowchart TD\n    a["A"]\n```\n' in text
        assert text.index(PR.PATH_HEADING) < text.index(PR.FLOW_HEADING)
        assert text.index(PR.FLOW_HEADING) < text.index("<details>\n<summary>Copied")
        _top, sections, _opener = PR._unfolded(NAME, texts, drawing=DRAWING)
        (held,) = [each for each in sections if each[0] == PR.FLOW_HEADING]
        assert held[1] == held[2]

    def test_quotes_no_row_a_measurement_or_the_work_answers(self):
        """S3 of #1888. A row whose `Who can answer` cell reads `a measurement`
        or `the work` is quoted nowhere in the section."""
        questions = QUESTIONS.replace("| a person |", "| a measurement |", 1).replace(
            "| a person |", "| the work |", 1
        )
        text = compose(NAME, {**RECORDS, "frame/questions.md": questions})
        quoted = section_of(text, PR.QUOTED)
        assert [line for line in quoted if "frame/questions.md" in line][1:] == []

    def test_accepts_a_missing_changelog_above_the_fold(self):
        """S2 of #1478. Where `changelog.md` is not there, its section and
        the line naming it absent stand under `HEADING` and before the fold,
        where the fragment would stand. Seen red against `_composed` as
        0.37.1 shipped it, which put them inside the fold."""
        texts = {rel: text for rel, text in RECORDS.items() if rel != "changelog.md"}
        lines = compose(NAME, texts).split("\n")
        assert lines[: lines.index("## What the work removes")] == [
            "## From the records",
            "",
            *QUOTES_SECTION.rstrip("\n").split("\n"),
            "",
            "## What changed",
            "",
            "`changelog.md` is not in this work item.",
            "",
        ]

    def test_accepts_the_two_frame_sections_above_the_fold_whole(self):
        """S1 of #1743, H1. The `## Removes` section of `frame/design.md` and
        the `## Operational impact` section of `frame/plan.md` stand under the
        changelog's section and before the fold, each with a heading of its own
        and one fixed line naming its file and section, then every line under
        its heading in the file, the sub-heading and the frame's mark among
        them. Seen red against `compose` as 0.47.0 shipped it, which copied
        neither."""
        lines = compose(NAME, RECORDS).split("\n")
        before = lines[: lines.index("## Path of the work item")]
        assert before[before.index("## What the work removes") :] == [
            "## What the work removes",
            "",
            "From `frame/design.md`, its *Removes* section.",
            "",
            *DESIGN.split("\n")[8:-1],
            "",
            "## Operational impact",
            "",
            "From `frame/plan.md`, its *Operational impact* section.",
            "",
            "None.",
            "",
        ]
        assert lines.index("## What changed") < lines.index("## What the work removes")

    @pytest.mark.parametrize(
        "rel, heading, line",
        [
            ("frame/design.md", "## What the work removes", "`frame/design.md`"),
        ],
    )
    def test_names_a_frame_file_that_is_not_there_in_its_section(
        self, rel, heading, line
    ):
        """S2 of #1743. Where the work item has no `frame/design.md`, the
        section for that file holds its heading and the one fixed line that
        says the file is not in the work item; a work item with no
        `frame/plan.md` has no body, as the case of `lib/body_quotes.py` holds.
        Seen red
        against `compose` as 0.47.0 shipped it, which wrote no such section."""
        texts = {k: v for k, v in RECORDS.items() if k != rel}
        text = compose(NAME, texts)
        assert section_of(text, heading) == [
            heading,
            "",
            f"{line} is not in this work item.",
            "",
        ]

    @pytest.mark.parametrize(
        "rel, old, new, heading, said",
        [
            (
                "frame/design.md",
                "## Removes",
                "## Remove",
                "## What the work removes",
                "`frame/design.md` has no `## Removes` section.",
            ),
            (
                "frame/plan.md",
                "## Operational impact",
                "## Operational impacts",
                "## Operational impact",
                "`frame/plan.md` has no `## Operational impact` section.",
            ),
        ],
    )
    def test_names_a_section_the_frame_file_lacks_and_decides_nothing_on_a_neighbour(
        self, rel, old, new, heading, said
    ):
        """S3 of #1743. A frame file with no such heading, here one spelt
        another way, gives the section its heading and one fixed line naming
        the file and the heading it lacks, and the command composes. Seen red
        against `compose` as 0.47.0 shipped it, which wrote no such section."""
        texts = {**RECORDS, rel: RECORDS[rel].replace(old, new)}
        assert section_of(compose(NAME, texts), heading) == [
            heading,
            "",
            said,
            "",
        ]

    @pytest.mark.parametrize(
        "rel, heading, text",
        [
            ("frame/design.md", "## Removes", DESIGN + "\n## Removes\n\nagain\n"),
            (
                "frame/plan.md",
                "## Operational impact",
                PLAN + "\n## Operational impact\n\nagain\n",
            ),
        ],
    )
    def test_refuses_a_frame_file_that_holds_a_heading_twice(self, rel, heading, text):
        """S4 of #1743. A file that holds either heading twice is refused at
        the second heading's line, since copying one would leave the other
        out. Seen red against `compose` as 0.47.0 shipped it, which read
        neither heading."""
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, {**RECORDS, rel: text})
        second = text.split("\n").index(heading, text.split("\n").index(heading) + 1)
        assert [(where, at) for where, at, _ in refused.value.causes] == [
            (rel, second + 1)
        ]
        assert f"a second `{heading}` section" in refused.value.causes[0][2]

    def test_refuses_nothing_written_for_a_frame_file_that_holds_a_heading_twice(
        self, tmp_path, capsys
    ):
        """S4 of #1743, through the command: exit 1 on one `refused:` line
        naming the file and the second heading's line, and the body file left
        as it stood."""
        design = DESIGN + "\n## Removes\n\nagain\n"
        item = item_of(tmp_path, {**RECORDS, "frame/design.md": design})
        body = tmp_path / "pr-body.md"
        body.write_bytes(b"as it stood\n")
        assert PR.main([str(item), "--body", str(body)]) == 1
        second = design.split("\n").index("## Removes", 8) + 1
        assert capsys.readouterr().out == (
            f"refused: agentory/threads/{NAME}/frame/design.md:{second}: a second "
            "`## Removes` section; the body copies one\n"
        )
        assert body.read_bytes() == b"as it stood\n"

    def test_refuses_a_question_row_with_no_summary_or_no_option_named(
        self, tmp_path, capsys
    ):
        """Scenarios *A row with no summary*, *An answer that names no
        option* and *Older template* of #1873, through the command: each
        row that lacks a summary, whose `Status` names no option of its
        options cell exactly, or the older header with no `Summary` cell, is
        one `refused:` line naming `frame/questions.md`, the row's line and
        its `#` cell, a row that lacks both named for each, and the body
        file is left as it stood; with no round record in the work item. An
        `open` row and a `Status` naming an option refuse nothing."""
        head = QUESTIONS.split("| Q1")[0]
        rows = (
            "| Q1 | | Which? | a person | **(a)** or **(b)** | (a) | open |\n"
            "| Q2 | Heading | Which? | a person | **(a)** or **(b)** | (a) "
            "| answered 2026-10-28 by the owner: the default |\n"
            "| Q3 | Case | Which? | a person | **(a)** or **(b)** | (a) "
            "| answered 2026-10-28 by the owner: **A** |\n"
            "| Q4 | | Which? | a person | **(a)** | (a) | answered by the owner |\n"
            "| Q5 | Fine | Which? | a person | **(a)** | (a) "
            "| answered 2026-10-28 by the owner: **(a)** |\n"
        )
        item = item_of(tmp_path, {**RECORDS, "frame/questions.md": head + rows})
        body = tmp_path / "pr-body.md"
        body.write_bytes(b"as it stood\n")
        first = head.count("\n") + 1
        where = f"refused: agentory/threads/{NAME}/frame/questions.md"
        for command in ([], ["--check"]):
            assert PR.main([str(item), "--body", str(body), *command]) == 1
            lines = capsys.readouterr().out.splitlines()
            assert [line.split(": ", 2)[1] for line in lines] == [
                f"{where.split(': ')[1]}:{first}",
                f"{where.split(': ')[1]}:{first + 1}",
                f"{where.split(': ')[1]}:{first + 2}",
                f"{where.split(': ')[1]}:{first + 3}",
                f"{where.split(': ')[1]}:{first + 3}",
            ]
            assert "row Q1 holds no summary" in lines[0]
            assert "`Status` of row Q2 names no option" in lines[1]
            assert "`Status` of row Q3 names no option" in lines[2]
            assert "row Q4 holds no summary" in lines[3]
            assert "`Status` of row Q4 names no option" in lines[4]
        assert body.read_bytes() == b"as it stood\n"
        older = QUESTIONS.replace("| Summary ", "").replace(
            "|---|---|---|---|---|---|---|", "|---|---|---|---|---|---|"
        )
        older = older.replace("| Part first ", "").replace("| Heading ", "")
        item = item_of(tmp_path / "older", {**RECORDS, "frame/questions.md": older})
        assert PR.main([str(item), "--body", str(body)]) == 1
        lines = capsys.readouterr().out.splitlines()
        assert ["holds no summary" in line for line in lines] == [True, True]
        assert "row Q1" in lines[0] and "row Q2" in lines[1]

    def test_names_a_questions_table_its_reader_refuses_and_refuses_no_row(
        self, tmp_path, capsys
    ):
        """Scenario *A table its reader refuses* of #1873: a questions' table
        `lib/questions.py` refuses, its delimiter row of another width, gives
        no refusal for a summary or an option; the command prints one line
        opening `agentic pr-body:` that names `frame/questions.md` and the
        reader's sentence, and its exit code is as before."""
        questions = QUESTIONS.replace("|---|---|---|---|---|---|---|", "|---|---|")
        item = item_of(tmp_path, {**RECORDS, "frame/questions.md": questions})
        body = tmp_path / "pr-body.md"
        said = PR._questions_note(PR.read_item(str(item)))
        assert said.startswith("`frame/questions.md` is not read for its rows: ")
        PR.main([str(item), "--body", str(body)])
        out = capsys.readouterr().out
        assert "refused: " not in out
        assert f"agentic pr-body: {said}" in out

    @pytest.mark.parametrize(
        "rel, text, line",
        [
            (
                "frame/design.md",
                DESIGN.replace(
                    "Nothing else goes.", "Nothing else goes, which closes #31."
                ),
                15,
            ),
            (
                "frame/plan.md",
                PLAN.replace("None.", "Nothing, and this fixes #32."),
                18,
            ),
            ("frame/design.md", DESIGN + "\na <details> tag\n", 19),
            ("frame/plan.md", PLAN + "\n```\nan example\n", 20),
        ],
    )
    def test_refuses_a_line_of_a_frame_section_the_body_cannot_hold(
        self, rel, text, line
    ):
        """S5 of #1743. A line of either section meets the refusals every
        copied line meets: a closing keyword before an issue number outside a
        code span, a `details` tag, and a fence its file does not close, each
        refused at that file's line. Seen red against `compose` as 0.47.0
        shipped it, which copied neither section and refused nothing."""
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, {**RECORDS, rel: text})
        assert [(where, at) for where, at, _ in refused.value.causes] == [(rel, line)]

    @pytest.mark.parametrize(
        "rel, long, heading",
        [
            (
                "frame/design.md",
                lambda: DESIGN.replace(
                    "Nothing else goes.", "\n\n".join(["x" * 90] * 760)
                ),
                "## What the work removes",
            ),
            (
                "frame/plan.md",
                lambda: PLAN.replace("None.", "\n\n".join(["x" * 90] * 760)),
                "## Operational impact",
            ),
        ],
    )
    def test_folds_a_frame_section_by_the_rule_the_others_follow(
        self, rel, long, heading
    ):
        """S6 of #1743. A body past GitHub's limit folds the longest section
        first, a frame section among them: it keeps its heading and one fixed
        line naming its record, and the changelog's section stays whole. Seen
        red against `compose` as 0.47.0 shipped it, which wrote no such
        section, and with the row of the section's builder given the other
        file's path, where the fixed line named the wrong record."""
        text = compose(NAME, {**RECORDS, rel: long()})
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, heading) == [
            heading,
            "",
            FOLDED.format(path=rel),
            "",
        ]
        assert section_of(text, "## What changed") == section_of(
            EXPECTED, "## What changed"
        )

    @pytest.mark.parametrize(
        "rel, text, line, said",
        [
            (
                "trail/rounds/round-1.md",
                ROUND_1.replace("verdict: fixed 2222222", "verdict: done"),
                20,
                "verdict: done",
            ),
            (
                "changelog.md",
                CHANGELOG + "## From the records\n",
                3,
                "## From the records",
            ),
            ("changelog.md", CHANGELOG + "<details>\n", 3, "<details>"),
            (
                "trail/gate.md",
                GATE.replace("run: 3333333", "run: HEAD"),
                8,
                "run: HEAD against 4444444",
            ),
            ("gaps.md", GAPS + "</details>\n", 15, "</details>"),
            (
                "changelog.md",
                CHANGELOG + "a sentence with </details> inside it\n",
                3,
                "`</details>`",
            ),
            ("changelog.md", CHANGELOG + "  </details>\n", 3, "`</details>`"),
            ("changelog.md", CHANGELOG + "</DETAILS>\n", 3, "`</DETAILS>`"),
            ("changelog.md", CHANGELOG + "<details open>\n", 3, "`<details open>`"),
            ("changelog.md", CHANGELOG + "a <details/> b\n", 3, "`<details/>`"),
            (
                "changelog.md",
                CHANGELOG + "a sentence <details\n",
                3,
                "holds `<details`, a `details` tag GitHub would read as a second "
                "fold or as the end of the copy's one `<details>`; write it in a "
                "code span",
            ),
            ("frame/plan.md", PLAN + "\n## Phases\n\nagain\n", 20, "## Phases"),
            (
                "changelog.md",
                CHANGELOG
                + "This closes #7.\n\n`Closes #8` in a span.\n\n"
                + "```\nFixes #9\n</details>\n```\n",
                3,
                "#7",
            ),
            (
                "frame/questions.md",
                QUESTIONS.replace(
                    "## Rows\n",
                    "- The tree answered it, which closes #97.\n\n## Rows\n",
                ),
                3,
                "#97",
            ),
            ("changelog.md", CHANGELOG + "a note <!-- x --> Closes #5\n", 3, "#5"),
            ("changelog.md", CHANGELOG + "text <!-- Closes #5\n", 3, "#5"),
            (
                "changelog.md",
                CHANGELOG + "<!-- Closes #5\n",
                3,
                "begins with a `<!--` that no `-->` closes on the line",
            ),
            (
                "changelog.md",
                CHANGELOG + "- <!-- note\n",
                3,
                "begins with a `<!--` that no `-->` closes on the line",
            ),
            (
                "frame/questions.md",
                QUESTIONS
                + "\n```\n| Q3 | Which file? | a person | (a) | (a) | open |\n",
                10,
                UNCLOSED,
            ),
            ("changelog.md", CHANGELOG + "```\nan example\n", 3, UNCLOSED),
        ],
    )
    def test_refuses_a_record_it_cannot_copy_faithfully(self, rel, text, line, said):
        """S6. A round record `chain_check.py` refuses, a gate record whose
        run block `lib/fields.py` refuses (#1198), a copied line equal
        to `HEADING`, which would put a second boundary line in the copy, a
        copied line holding `<details` or `</details` in any case and
        anywhere in it, followed by whitespace, `/`, `>` or the line's end,
        outside a code span, which GitHub reads as a second fold or the
        fold's end (#1218), a second section of one the body copies, and a
        copied line holding a closing keyword, which would close an issue no
        party claimed, are each refused at the record's path and line, with
        a sentence naming what was read there. A closing keyword in a code
        span, a fence or an HTML comment claims nothing, as
        `lib/closing.py#keywords_in` reads it, one beside a
        comment or after a `<!--` that never closes and stands after text
        still claims, as GitHub reads it (#1404), and a `</details>` in a
        fence ends no fold. A copied line that begins with a `<!--` that no
        `-->` closes on the line, at its start or behind a list marker, is
        refused for the opener, with a keyword after it or without one:
        GitHub hides the lines that follow it, the fold's end among them
        (#1405, and #1408 behind a list marker). A line of
        `frame/questions.md` outside its table is a copied line too, and is
        refused the same way (S6 of #1593, seen red against `_questions` as
        0.41.0 shipped it, which did not copy the line and refused
        nothing). A copied line that opens a fence no line of its record
        closes is refused, in `frame/questions.md` and in `changelog.md`
        alike: GitHub shows every line after it as code, the fold's end
        among them (S9 of #1593, each row seen red with the refusal of
        `_unfolded` removed, where nothing was refused)."""
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, {**RECORDS, rel: text})
        assert [(where, at) for where, at, _ in refused.value.causes] == [(rel, line)]
        assert said in refused.value.causes[0][2]

    def test_accepts_a_details_tag_in_a_code_span(self):
        """S3 of #1218. A `details` tag in a code span is text to GitHub, and
        the code span is the one spelling of it a copied line passes in; the
        line stands in the copy as written."""
        span = "`</details>` in a span"
        text = compose(NAME, {**RECORDS, "changelog.md": CHANGELOG + span + "\n"})
        assert span in text.split("\n")

    def test_accepts_a_keyword_and_a_details_tag_in_a_closed_comment(self):
        """#1181. GitHub reads neither a closing keyword nor a tag inside a
        comment that closes (#1402, #1403), and the tag and the keyword are
        blanked one way, so each line stands in the copy as written. A line
        that begins with a comment closing on it passes too: GitHub ends that
        HTML block on the same line and reads the text after its `-->`
        (#1407), so nothing below it is hidden."""
        lines = [
            "a note <!-- Closes #5 -->",
            "a note <!-- <details> --> here",
            "<!-- a note --> and text after it",
        ]
        changelog = CHANGELOG + "\n".join(lines) + "\n"
        text = compose(NAME, {**RECORDS, "changelog.md": changelog})
        for line in lines:
            assert line in text.split("\n"), line

    def test_folds_a_section_until_the_body_fits(self):
        """S1 of #1559. A body past GitHub's limit folds its longest section,
        here `## Not verified`, to its heading and one fixed line naming
        `gaps.md`, and then measures within the limit. `## What changed`
        stands whole above the fold, the other sections are copied whole,
        and every line is a record's or a line of `FIXED`. Seen red against
        `_composed` as 0.38.2 shipped it, whose body passed the limit."""
        texts = {**RECORDS, "gaps.md": long_gaps(700)}
        text = compose(NAME, texts)
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, "## Not verified") == [
            "## Not verified",
            "",
            FOLDED.format(path="gaps.md"),
            "",
        ]
        assert text[:FOLD_AT] == EXPECTED[:FOLD_AT]
        for heading in ("## How it was built", "## Review rounds", "## Not done"):
            assert section_of(text, heading) == section_of(EXPECTED, heading)
        assert unsourced(text, texts) == []

    def test_folds_by_the_body_the_first_part_opens(self):
        """D7 of #1559. The fold measures the body the caller writes, the
        first part's files in front of the text `compose` returns, so
        records that fit alone fold behind a long `pr.md`, and the two
        together fit. Seen red with `parts` left out of the measure."""
        texts = {**RECORDS, "gaps.md": long_gaps(400)}
        assert "Not copied here" not in compose(NAME, texts)
        own = OWN + "p" * 20000 + "\n"
        text = compose(NAME, texts, parts=[("pr.md", own)])
        assert FOLDED.format(path="gaps.md") in text.split("\n")
        assert units(own + text) <= LIMIT, units(own + text)

    def test_folds_only_the_longer_of_two_sections_either_of_which_fits(self):
        """S2 of #1559. Where folding either of two long sections would fit
        the body, the longer one folds, here `## Questions`, and the shorter
        one, earlier in the body, is copied whole. Seen red with the sort by
        length removed, where the sections folded in body order and
        `## Not verified` folded."""
        texts = {
            **RECORDS,
            "gaps.md": long_gaps(280),
            "frame/questions.md": long_questions(300),
        }
        text = compose(NAME, texts)
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, "## Questions") == [
            "## Questions",
            "",
            FOLDED.format(path="frame/questions.md"),
            "",
        ]
        assert len(section_of(text, "## Not verified")) > 280

    def test_folds_the_same_sections_with_the_mark_and_without(self):
        """S4 of #1559. A body within the limit without the inspection mark's line
        and past it with the line folds the same sections either way, so
        the body written after the inspection differs from the one written before
        it by the mark and its blank line alone; and a body that fits with
        the line folds nothing either way. Seen red with the mark's room
        removed, where the body without the mark folded nothing, and with
        the room added beside a mark the body holds, where the body that
        fits with the mark folded."""
        mark = PR._mark_line(PR.MANIFEST)[0]
        room = units(mark) + 2
        base = {**RECORDS, "gaps.md": long_gaps(450)}
        plain = compose(NAME, base)
        assert "Not copied here" not in plain
        heading = PR.HEADING + "\n\n"
        for pad, folds in (
            (LIMIT - room // 2 - units(plain), True),
            (LIMIT - room - units(plain), False),
        ):
            texts = {**base, "changelog.md": CHANGELOG + "- " + "y" * (pad - 3) + "\n"}
            without = compose(NAME, texts)
            marked = compose(NAME, texts, mark)
            assert (FOLDED.format(path="gaps.md") in without.split("\n")) is folds
            assert marked == without.replace(heading, f"{heading}{mark}\n\n", 1)
            assert units(marked) <= LIMIT, units(marked)

    def test_folds_the_earlier_of_two_sections_of_one_length(self):
        """D3 of #1559. Of two sections of one length, either of which fits
        the body when folded, the earlier in the body folds, here `## Not
        verified` before `## Not done`. Seen red with the tie given to the
        later section."""
        table = "".join(
            f"| item {n} {'x' * 90} | the orchestrator |\n" for n in range(330)
        )
        # `## Not verified` is four characters longer than `## Not done`, and
        # the line `abc` with its line end gives those four back.
        gaps = (
            f"# Closing memo\n\n## Not verified\n\n{table}\n## Not done\n\n{table}abc\n"
        )
        text = compose(NAME, {**RECORDS, "gaps.md": gaps})
        assert section_of(text, "## Not verified") == [
            "## Not verified",
            "",
            FOLDED.format(path="gaps.md"),
            "",
        ]
        assert section_of(text, "## Not done")[-2:] == ["abc", ""]

    def test_refuses_a_copied_line_in_a_section_the_fold_removes(self):
        """S8 of #1559. A copied line `_unfolded` refuses, here one holding a
        `details` tag, is refused at its line in a section that the fold
        removes from the page, so whether a line passes does not hang on
        the length of other records. Seen red with the refusal run over the
        sections as they are folded, where the line passed."""
        gaps = long_gaps(700).replace("- item 0 ", "- item 0 <details> ", 1)
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, {**RECORDS, "gaps.md": gaps})
        assert [(where, at) for where, at, _ in refused.value.causes] == [
            ("gaps.md", 12)
        ]
        assert "`<details>`" in refused.value.causes[0][2]

    def test_counts_a_character_outside_the_basic_plane_as_two(self):
        """S10 of #1559. A body within the limit counted in code points and
        past it counted in UTF-16 code units, its rows holding emoji, folds
        a section, so it fits under either count. Seen red with the count
        replaced by `len`, where nothing folded."""
        texts = {**RECORDS, "gaps.md": long_gaps(700, "\U0001f916" * 40)}
        assert sum(map(len, texts.values())) + 10_000 < LIMIT
        assert sum(map(units, texts.values())) > LIMIT
        text = compose(NAME, texts)
        assert FOLDED.format(path="gaps.md") in text.split("\n")
        assert units(text) <= LIMIT, units(text)

    def test_refuses_a_first_part_alone_past_the_limit(self):
        """D5 of #1559. Where the first part alone passes the limit and the
        work item holds no `changelog.md`, the refusal names the one file
        and asks for it to be shortened. Seen red with the refusal's words
        for several files written for one."""
        texts = {rel: text for rel, text in RECORDS.items() if rel != "changelog.md"}
        own = "p" * 70000 + "\n"
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, texts, parts=[("pr.md", own)])
        [(where, line, why)] = refused.value.causes
        assert (where, line) == ("", 0)
        assert why.endswith(
            f"; `pr.md` holds {units(own):,} and `## Quoted from the records` "
            f"holds {quoted_length():,}, so one of them is shortened before "
            "`agentic pr-body` runs again"
        )

    def test_accepts_the_path_section_after_the_screenshots_before_the_fold(self):
        """S14, H4: the section holds its heading, its fixed line and a
        `<details>` of its own whose `<summary>` is followed by a blank line,
        the flowchart's lines inside it, and stands after the changelog's
        section and the frame's two, and before the fold of the copy."""
        text = compose(NAME, RECORDS)
        lines = text.split("\n")
        start = lines.index("## Path of the work item")
        assert lines[start + 1] == ""
        assert lines[start + 2] == PR.PATH_FROM
        assert lines[start + 4 : start + 7] == [PR.FOLD, PR.PATH_SUMMARY, ""]
        assert lines[start + 7 : start + 7 + len(DRAWING)] == [
            line for line, _record in DRAWING
        ]
        assert lines[start + 7 + len(DRAWING) : start + 10 + len(DRAWING)] == [
            "",
            "</details>",
            "",
        ]
        assert text.index("## Operational impact") < text.index(
            "## Path of the work item"
        )
        assert text.index("## Path of the work item") < text.index(
            PR.SUMMARY.format(home="agentory", name=NAME)
        )

    def test_refuses_a_section_for_a_work_item_with_no_round(self):
        """S17: with no drawing there is no line of the section, and the body
        is the one the release before composed from the same records."""
        texts = {k: v for k, v in RECORDS.items() if "rounds" not in k}
        text = PR.compose(NAME, texts)
        assert "## Path of the work item" not in text
        assert PR.PATH_SUMMARY not in text
        assert PR.compose(NAME, RECORDS, drawing=[]) == EXPECTED.replace(
            EXPECTED[PATH_AT:FOLD_AT], ""
        )

    def test_accepts_the_section_folded_by_the_one_rule_naming_the_rounds(self):
        """S18, and S13 of #1852: where the body passes the limit with every
        other section a fold shortens folded, the path's folds last, to its
        heading and the fixed line naming `trail/rounds/`, and the body then
        fits."""
        heading = "## Path of the work item"
        for pad in range(50000, 65000, 25):
            text = compose(NAME, {**RECORDS, "changelog.md": CHANGELOG + "x" * pad})
            if section_of(text, heading)[2:3] == [FOLDED.format(path="trail/rounds/")]:
                break
        else:
            raise AssertionError("the path's section was never folded")
        assert units(text) <= LIMIT
        assert section_of(text, heading) == [
            heading,
            "",
            FOLDED.format(path="trail/rounds/"),
            "",
        ]

    def test_folds_the_path_section_after_every_other_section(self):
        """S13, H4 of #1852. A body past GitHub's limit whose longest section
        is the path's, its list holding long lines, folds `## Not verified`,
        the other long section, and keeps the path's section whole, though
        folding either would fit the body. With the changelog lengthened
        until the body passes the limit with `## Not verified` folded, the
        path's section folds too, to its heading and the line naming
        `trail/rounds/`. Seen red with the fold's order taking the longest
        section first whatever its place, as phase 2 of #1852 built it,
        where the path's section folded first and `## Not verified` stood
        whole."""
        heading = "## Path of the work item"
        listed = [(f"  - {'w' * 90} {n}", "frame/plan.md") for n in range(360)]
        drawing = [*DRAWING, *listed]
        texts = {**RECORDS, "gaps.md": long_gaps(260)}
        path = sum(units(line) + 1 for line, _record in drawing)
        gaps = sum(units(line) + 1 for line in long_gaps(260).split("\n"))
        assert path > gaps
        alone = compose(NAME, texts, drawing=DRAWING)
        assert "Not copied here" not in alone
        assert units(alone) + sum(units(line) + 1 for line, _ in listed) > LIMIT
        text = compose(NAME, texts, drawing=drawing)
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, "## Not verified") == [
            "## Not verified",
            "",
            FOLDED.format(path="gaps.md"),
            "",
        ]
        lines = text.split("\n")
        start = lines.index(heading)
        assert lines[start + 7 : start + 7 + len(drawing)] == [
            line for line, _record in drawing
        ]
        longer = {**texts, "changelog.md": CHANGELOG + "x" * 30000 + "\n"}
        text = compose(NAME, longer, drawing=drawing)
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, "## Not verified")[2:3] == [
            FOLDED.format(path="gaps.md")
        ]
        assert section_of(text, heading) == [
            heading,
            "",
            FOLDED.format(path="trail/rounds/"),
            "",
        ]

    def test_refuses_a_drawing_line_as_a_records_line(self):
        """S2: a line of the flowchart is the drawing's, and no record holds
        it; `unsourced` finds it where the drawing is not the fixture's."""
        other = ['    n9["9 elsewhere"]']
        text = PR.compose(NAME, RECORDS, drawing=[(line, None) for line in other])
        assert unsourced(text, RECORDS) == other

    def test_names_the_declared_check_in_place_of_the_run_blocks(self, tmp_path):
        """H6, scenario 7: where a check is declared, `## Broad gate` holds
        its heading and the one fixed line, never folded, and no block and no
        file line of `trail/gate.md`, whatever that file holds, nor the
        section of the files the run failed in. Seen red with the declared
        check left out of `_unfolded`, which copied the run's block."""
        texts = PR.read_item(str(item_of(tmp_path, RECORDS)))
        text = compose(NAME, texts, check="broad gate")
        said = PR.CHECK_SAYS.format(check="broad gate")
        lines = text.split("\n")
        at = lines.index("## Broad gate")
        assert lines[at : at + 3] == ["## Broad gate", "", said]
        assert "From `trail/gate.md`." not in lines
        assert "run: 2222222 against 4444444" not in text
        # The one line no record holds and `FIXED` does not list: it names a key.
        assert unsourced(text, texts) == [said]

    def test_names_the_declared_check_whatever_the_gate_record_holds(self, tmp_path):
        """H6: an absent record, one with no run block and one with a failing
        file named in `on-base:` give the same section."""
        said = PR.CHECK_SAYS.format(check="broad gate")
        for n, gate in enumerate((None, "# a gate record\n", ON_BASE_GATE)):
            records = {k: v for k, v in RECORDS.items() if k != "trail/gate.md"}
            if gate is not None:
                records["trail/gate.md"] = gate
            texts = PR.read_item(str(item_of(tmp_path / str(n), records)))
            text = compose(NAME, texts, check="broad gate")
            assert said in text.split("\n")
            assert "## Failing at the base" not in text

    def test_composes_as_before_where_no_check_is_declared(self, tmp_path):
        texts = PR.read_item(str(item_of(tmp_path, RECORDS)))
        assert compose(NAME, texts, check=None) == EXPECTED


# #1730: the links of a work item's screenshots, as `lib/screenshots.py#links`
# gives them, and the lines of the section `agentic pr-body` writes for them.
SHA = "a" * 40

ON_BASE_GATE = "# gate\n\n```iadd\nrun: 3333333 against 4444444\non-base: `a.py`\n```\n"


def links_of(count, folder="agentory/threads/x/screenshots"):
    """COUNT links, `(path, line)` each, in the form `lib/screenshots.py`
    writes, for files `0.png`, `1.png` and on."""
    return [
        (
            f"{folder}/{n}.png",
            f"- ![{n}.png](../blob/{SHA}/{folder}/{n}.png?raw=true)",
        )
        for n in range(count)
    ]


def shots_section(links):
    """The lines of the screenshots' section for LINKS, each block followed by
    a blank line, as a person reads them."""
    return [
        "## Screenshots",
        "",
        "From the files git carries under `screenshots/` at HEAD.",
        "",
        *(line for _path, line in links),
        "",
    ]


class Test__at_base:
    ONE = "```iadd\nrun: 3333333 against 4444444\n"
    CLOSE = "```\n"

    def gate(self, *lines):
        return f"# gate\n\n{self.ONE}" + "".join(f"{x}\n" for x in lines) + self.CLOSE

    def test_accepts_the_two_lines_copied_outside_the_fold_with_what_named_them(self):
        """S11 of #1985: the newest run block holds both lines, so the body names
        each file outside every fold, copies each line from the record, and says
        what named the files of each. Seen red against a body that composes no
        such section."""
        text = self.gate("on-base: `a.py`, `b c.py`", "on-base-by-hand: `d.py`")
        lines = compose(NAME, {**RECORDS, "trail/gate.md": text}).split("\n")
        section = lines[lines.index(PR.AT_BASE) :]
        assert section[:9] == [
            PR.AT_BASE,
            "",
            PR.FROM_AT_BASE.format(path="trail/gate.md"),
            "",
            PR.AT_BASE_SAYS,
            "",
            "on-base: `a.py`, `b c.py`",
            "",
            "on-base-by-hand: `d.py`",
        ]
        assert lines.index(PR.AT_BASE) < lines.index(PR.FOLD)
        assert lines.index("## What changed") < lines.index(PR.AT_BASE)
        assert unsourced("\n".join(lines), {**RECORDS, "trail/gate.md": text}) == []

    def test_states_no_partys_read_of_the_files_in_its_opening_sentence(self):
        """S23 of #1985, round 1's finding 5: a block appended after the
        verdict may hold files no inspector read, so the sentence says which
        block the lines come from and nothing of who read them. Seen red against
        the sentence that said the inspector read the work over them."""
        said = PR.FROM_AT_BASE.format(path="trail/gate.md")
        assert "inspector" not in said and "cleared" not in said
        assert "newest run block of `trail/gate.md`" in said

    def test_refuses_a_section_where_no_line_names_a_file(self):
        """S11 of #1985: a run block with neither line, an absent record and a
        record with no run block add nothing to the body."""
        for texts in (
            RECORDS,
            {k: v for k, v in RECORDS.items() if k != "trail/gate.md"},
            {**RECORDS, "trail/gate.md": "# a gate record\n"},
        ):
            assert PR.AT_BASE not in compose(NAME, texts).split("\n")

    def test_reads_the_newest_block_alone(self):
        """S11 of #1985: an earlier block's line names nothing once a later
        block holds none."""
        text = self.gate("on-base: `a.py`") + self.ONE + self.CLOSE
        assert PR.AT_BASE not in compose(
            NAME, {**RECORDS, "trail/gate.md": text}
        ).split("\n")


class Test_module:
    """#1730. The screenshots' section: after `## Operational impact`, above
    the fold, never folded, and counted in the body's length."""

    def test_accepts_the_section_after_the_operational_impact_above_the_fold(self):
        """S1, S4. With links the section stands between the last section above
        the fold and the path's section, its heading and fixed line first;
        the rest of the body is the one composed without them, and with none
        the body holds no line of the section."""
        links = links_of(3)
        text = compose(NAME, RECORDS, links=links)
        assert text == (
            EXPECTED[:PATH_AT]
            + "\n".join(shots_section(links))
            + "\n"
            + EXPECTED[PATH_AT:]
        )
        assert text.index("## Operational impact") < text.index("## Screenshots")
        assert text.index("## Screenshots") < text.index("## Path of the work item")
        assert "## Screenshots" not in EXPECTED
        assert compose(NAME, RECORDS, links=[]) == EXPECTED

    def test_accepts_every_line_as_a_records_or_a_fixed_line_or_a_link(self):
        links = links_of(2)
        text = compose(NAME, RECORDS, links=links)
        assert unsourced(text, RECORDS) == [line for _path, line in links]

    def test_refuses_to_fold_the_section_where_it_is_the_longest(self):
        """S6. The section is longer than the one other section that is
        long, and the body passes the limit, so the fold takes `## Not
        verified` and leaves the links whole. Seen red with the section's
        length left out of the body's measure, where the body passed the
        limit."""
        links = links_of(400)
        texts = {**RECORDS, "gaps.md": long_gaps(300)}
        assert sum(units(line) + 1 for _path, line in links) > sum(
            units(line) + 1 for line in long_gaps(300).split("\n")
        )
        text = compose(NAME, texts, links=links)
        assert units(text) <= LIMIT, units(text)
        assert section_of(text, "## Screenshots") == shots_section(links)
        assert section_of(text, "## Not verified") == [
            "## Not verified",
            "",
            FOLDED.format(path="gaps.md"),
            "",
        ]
        assert unsourced(text, texts) == [line for _path, line in links]

    def test_refuses_a_body_the_section_alone_takes_past_the_limit(self):
        """S6. The refusal names the section's length beside the first part's
        files and the changelog's, and asks for one of them to be shortened.
        Seen red with the section's length left out of the refusal."""
        links = links_of(800)
        section = sum(units(line) + 1 for line in shots_section(links))
        own = "p" * 10
        with pytest.raises(PR.Refused) as refused:
            compose(NAME, RECORDS, parts=[("pr.md", own)], links=links)
        [(where, line, why)] = refused.value.causes
        assert (where, line) == ("", 0)
        assert why.endswith(
            f"; `pr.md` holds {units(own):,}, `## Quoted from the records` holds "
            f"{quoted_length():,}, `changelog.md` holds {units(CHANGELOG):,} "
            f"and `## Screenshots` holds {section:,}, so one of them is "
            "shortened before `agentic pr-body` runs again"
        ), why


class Test_release_note:
    def test_accepts_the_sentence_where_the_last_block_names_another_release(
        self, tmp_path
    ):
        """S6 of #1584: the block's `plugin:` line and the manifest's version
        differ, so the sentence names both, and it names the release the
        block holds last where an earlier block names a third."""
        manifest = manifest_of(tmp_path, {**MANIFEST, "version": "1.2.4"})
        block = "```iadd\nrun: 3333333 against 4444444\nplugin: {}\n```\n"
        text = block.format("1.0.0") + block.format("1.2.3")
        said = PR.release_note({"trail/gate.md": text}, manifest)
        assert said == PR.RELEASE_DIFFERS.format(named="1.2.3", own="1.2.4")

    def test_refuses_to_say_a_release_where_no_record_names_one(self, tmp_path):
        """S6 of #1584: no sentence where the work item holds no gate record,
        where the reader refuses a line of it, where it holds no run block,
        or where the manifest names no version. Each is the section's own
        refusal or nothing to compare, and the line adds none. Seen red with
        the absent record's guard, and with the refusal's guard, taken out."""
        manifest = manifest_of(tmp_path, {**MANIFEST, "version": "1.2.4"})
        named = "```iadd\nrun: 3333333 against 4444444\nplugin: 1.2.3\n```\n"
        assert PR.release_note({}, manifest) is None
        assert PR.release_note({"trail/gate.md": "# a heading\n"}, manifest) is None
        refused = named + "```iadd\nrun: 4444444 against 4444444\nplugin: v1\n```\n"
        assert PR.release_note({"trail/gate.md": refused}, manifest) is None
        bare = manifest_of(tmp_path, {"repository": "x"})
        assert PR.release_note({"trail/gate.md": named}, bare) is None


class Test_split:
    def test_accepts_a_body_at_its_first_heading_line(self):
        """S7. Everything before the first line equal to `HEADING`, the
        orchestrator's part, and everything after it, a second such line
        among the records' copy."""
        copy = EXPECTED[EXPECTED.index("\n") + 1 :] + "## From the records\n"
        assert PR.split(OWN + "## From the records\n" + copy) == (OWN, copy)

    def test_refuses_a_body_with_no_heading_line(self):
        """S7. A body with no line equal to `HEADING` is not one the command
        wrote; a heading line with a word after it is no such line, and nor
        is the line of the body 0.25.0 wrote. The refusal names the repair,
        the writing form, which writes the body whole from `pr.md` and the
        records (round 1 of #1148, finding 2)."""
        for body in (
            "## What changed\n\n## From the records, really\n",
            "## What changed\n\n## Not from the records\n",
        ):
            with pytest.raises(PR.Refused) as refused:
                PR.split(body)
            assert refused.value.causes[0][2] == (
                f"no line reads `{PR.HEADING}`, so the body is not one this "
                "command wrote: run `agentic pr-body <item> --body <file>`, which "
                "writes it whole, and check it again"
            ), refused.value.causes


class Test_read_item:
    def test_accepts_a_work_item_as_its_records_by_path(self, tmp_path):
        """The records the generator copies, by their path under the work
        item, read with universal newlines; a file it does not copy is not
        read."""
        item = item_of(
            tmp_path,
            {**RECORDS, "routing.md": "x\n", "trail/rounds/notes.md": "x\n"},
        )
        (item / "gaps.md").write_bytes(GAPS.replace("\n", "\r\n").encode("utf-8"))
        assert PR.read_item(str(item)) == RECORDS

    def test_refuses_a_path_that_is_not_a_directory(self, tmp_path):
        path = tmp_path / "gaps.md"
        path.write_text(GAPS, encoding="utf-8")
        with pytest.raises(PR.Refused):
            PR.read_item(str(path))


class Test_read_own:
    def test_accepts_pr_md_as_its_bytes_stand(self, tmp_path):
        """`pr.md`, a file of the body's first part, is read as its text
        with its line ends as they stand, and a file whose last line has no
        line end gets one, so the heading after it stands on its own line.
        Seen red with the line end's addition alone removed, where the
        heading joined the last line."""
        item = item_of(tmp_path, RECORDS)
        assert PR.read_own(str(item)) == OWN
        (item / "pr.md").write_bytes(b"Closes #1.")
        assert PR.read_own(str(item)) == "Closes #1.\n"

    def test_refuses_a_line_equal_to_the_heading(self, tmp_path):
        """A line of `pr.md` equal to `HEADING` would split the body at
        `pr.md`'s line rather than at the heading the command writes, so it
        is refused at that line of `pr.md`."""
        item = item_of(tmp_path, RECORDS, own=OWN + "## From the records\n")
        with pytest.raises(PR.Refused) as refused:
            PR.read_own(str(item))
        assert refused.value.causes == [
            (
                "pr.md",
                4,
                "reads `## From the records`, the line the body's two parts split at",
            )
        ]

    def test_refuses_a_pr_md_that_is_not_utf_8(self, tmp_path):
        """A `pr.md` that does not decode as UTF-8 is refused at `pr.md`,
        with no line, rather than raising out of the command, whose `main`
        catches `Refused` alone. Seen red with `UnicodeDecodeError` taken
        out of the `except` in `read_own`, where the decode error escaped."""
        item = item_of(tmp_path, RECORDS)
        (item / "pr.md").write_bytes(b"Closes #1.\n\xff\n")
        with pytest.raises(PR.Refused) as refused:
            PR.read_own(str(item))
        ((where, line, why),) = refused.value.causes
        assert (where, line) == ("pr.md", 0)
        assert why.startswith("cannot be read as UTF-8 text ("), why


NOT_YES = (
    "`Pull request inspection mark` reads `{value}`, not `yes`, so the key is not "
    "read and the body carries no inspection mark"
)
NO_FIELD = (
    "`.claude-plugin/plugin.json` has no `{field}`, so the mark's address is "
    "not built and the body carries no inspection mark"
)


class Test_inspection_mark:
    """#1204. The mark under the heading, where the repository's row reads
    `yes` and the work item is cleared at HEAD."""

    def test_accepts_an_inspection_only_its_own_record_follows(self, repo, tmp_path):
        """S1. The row reads `yes`, the newest block reads `cleared` at a
        commit only the inspection's own commit follows, and the line is the
        manifest's `repository`, `/raw/HEAD/` and `icon` path."""
        item = cleared_item(repo)
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (MARK_LINE, None)

    def test_accepts_one_mark_line_from_two_releases_of_the_plugin(
        self, repo, tmp_path
    ):
        """#1452, *Scope* item 6 and S10. The installed plugin writes the
        body and the check's copy composes it again, and the two can be
        different releases. A manifest with a `version` and one with none
        give one mark line, the icon at the repository's default branch, so
        the address reads no version and the manifest need not hold one
        (round-1#4). Seen red with `version` put back into `MARK_FIELDS`,
        where the second manifest gave no line and the set held None."""
        item = cleared_item(repo)
        (tmp_path / "older").mkdir()
        (tmp_path / "newer").mkdir()
        older = manifest_of(tmp_path / "older", MANIFEST)
        newer = manifest_of(
            tmp_path / "newer",
            {key: value for key, value in MANIFEST.items() if key != "version"},
        )
        lines = {PR.inspection_mark(str(item), str(repo), m)[0] for m in (older, newer)}
        assert lines == {MARK_LINE}

    def test_accepts_the_plugins_own_manifest(self, repo):
        """S1's address read from the manifest three directories above the
        script, the plugin's own, which this reads and never writes."""
        with open(PR.MANIFEST, encoding="utf-8") as handle:
            own = json.load(handle)
        src = f"{own['repository']}/raw/HEAD/{own['icon'][2:]}"
        item = cleared_item(repo)
        assert PR.inspection_mark(str(item), str(repo)) == (
            f'<img src="{src}" alt="Cleared" width="128">',
            None,
        )

    @pytest.mark.parametrize(
        "verdict",
        [
            None,
            "Verdict: withheld reason: a claim does not hold",
            "Verdict: undecided question: which one?",
            "Verdict: done",
            f"{CLEARED}\n```\n\n```iadd\nVerdict: done",
        ],
        ids=[
            "no inspection",
            "withheld",
            "undecided",
            "a refused block",
            "a refused block after a cleared one",
        ],
    )
    def test_refuses_a_work_item_not_cleared_saying_nothing(
        self, repo, tmp_path, verdict
    ):
        """S2. No inspection, a newest block reading `withheld` or
        `undecided`, and a file `lib/fields.py` refuses a line of,
        after a cleared block too: no mark, and no line, since the inspector and
        the pull request's check name those. The last seen red with the
        refusal's read alone removed, where the mark stood."""
        item = cleared_item(repo, verdict=verdict)
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (None, None)

    def test_refuses_an_inspection_a_later_commit_follows(self, repo, tmp_path):
        """S3. A commit outside the closing records after the cleared one, a
        repair nobody cleared: no mark. Seen red with the `follows` condition
        alone removed, where the mark stood."""
        item = cleared_item(repo)
        write(repo, "f.txt", "a repair\n")
        git_in(repo, "commit", "-qam", "a repair")
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (None, None)

    def test_accepts_an_inspection_the_first_parts_files_follow(self, repo, tmp_path):
        """#1888, S15: `pr.md` and a `pr.<lang>.md` committed after the cleared
        inspection leave the work item cleared, so the mark is written. Seen
        red with the two files outside the closing records, where no mark
        stood."""
        item = cleared_item(repo)
        write(repo, os.path.join(str(item), "pr.md"), "Closes #1\n")
        write(repo, os.path.join(str(item), "pr.ko.md"), "Closes #1\n")
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the body's first part")
        manifest = manifest_of(tmp_path, MANIFEST)
        mark, _ = PR.inspection_mark(str(item), str(repo), manifest)
        assert mark is not None

    @pytest.mark.parametrize("how", ["by hand", "three parents", "refused"])
    def test_refuses_an_inspection_a_merge_lapsed(
        self, repo, tmp_path, monkeypatch, how
    ):
        """#1709, S7: after the cleared inspection the branch merges the base
        with a conflict resolved by hand, merges two branches of it at once,
        or merges it cleanly where git refuses the reading's command, as a
        git older than 2.36 refuses `--remerge-diff`. The mark reads the
        inspection as the inspection arm does, through
        `chain_check.py#follows_inspection`, so the work item is not cleared:
        no mark, and nothing said. Seen red with the merges left unread."""
        fork = git_in(repo, "rev-parse", "HEAD")
        branch = git_in(repo, "branch", "--show-current")
        write(repo, "CLAUDE.md", "the branch's line\n")
        item = cleared_item(repo, base=fork)
        sides = ["the-base"] if how != "three parents" else ["one", "two"]
        for side in sides:
            git_in(repo, "checkout", "-q", "-b", side, fork)
            name = "CLAUDE.md" if how == "by hand" else f"{side}.txt"
            write(repo, name, f"a line {side} gained\n")
            git_in(repo, "add", "-A")
            git_in(repo, "commit", "-qm", f"{side} moves")
        if how == "three parents":
            # The base holds both sides, so neither side's own commit reads
            # as following the inspection, and the merge alone is read.
            git_in(repo, "checkout", "-q", "-b", "the-base", fork)
            git_in(repo, "merge", "-q", "--no-edit", *sides)
        git_in(repo, "checkout", "-q", branch)
        if how == "by hand":
            merging = subprocess.run(
                ["git", "-C", str(repo), "merge", "-q", "the-base"],
                capture_output=True,
            )
            assert merging.returncode == 1, merging
            write(repo, "CLAUDE.md", "resolved by hand\n")
            git_in(repo, "add", "-A")
            git_in(repo, "commit", "-qm", "merge the base, resolved by hand")
        else:
            git_in(repo, "merge", "-q", "--no-edit", *sides)
        if how == "refused":
            reader = PR.CHAIN.sibling.load(PR.CHAIN.MERGE_RESOLUTION_READER)
            command = tuple(
                "--no-such-option" if word == "--remerge-diff" else word
                for word in reader.COMMAND
            )
            monkeypatch.setattr(reader, "COMMAND", command)
        manifest = manifest_of(tmp_path, MANIFEST)
        mark = PR.inspection_mark(str(item), str(repo), manifest, "the-base")
        assert mark == (None, None)
        assert PR.cleared_at_head(str(item), str(repo), "the-base") == (False, None)

    def test_refuses_an_inspection_whose_base_does_not_resolve(self, repo, tmp_path):
        """S3's class: `follows` lists the later commits against the base, and
        whether the inspection has lapsed cannot be read against a base this
        repository cannot resolve. No mark, and the base named, in place of
        git's line for the `rev-list` that base fails. Seen red with the
        base's read alone removed."""
        item = cleared_item(repo, base="no-such-base")
        write(repo, "f.txt", "a repair\n")
        git_in(repo, "commit", "-qam", "a repair")
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (
            None,
            "the inspection names the base `no-such-base`, which this "
            "repository cannot resolve, so whether it has lapsed is not read "
            "and the body carries no inspection mark",
        )

    def test_refuses_an_inspection_whose_later_commits_git_cannot_read(
        self, repo, tmp_path
    ):
        """#1885, S5, on the real path: a commit after the cleared one whose
        tree object is gone makes `diff-tree` exit 128, so whether the
        inspection has lapsed is not read. No mark, the line says so, names
        git's line and ends with the words of `NO_MARK`; and the answer is
        not cleared. Seen red against the reading before #1885, where `follows`
        read no path and the mark stood."""
        item = cleared_item(repo)
        write(repo, "f.txt", "a repair\n")
        git_in(repo, "commit", "-qam", "a repair")
        tree = git_in(repo, "rev-parse", "HEAD^{tree}")
        gone = repo / ".git" / "objects" / tree[:2] / tree[2:]
        gone.chmod(0o644)
        gone.unlink()
        manifest = manifest_of(tmp_path, MANIFEST)
        mark, note = PR.inspection_mark(str(item), str(repo), manifest, "feature/x")
        assert mark is None
        assert note.startswith(
            "whether the inspection has lapsed is not read (`git "
        ), note
        assert " exited 128: " in note and note.endswith(f"), so {PR.NO_MARK}"), note
        assert PR.cleared_at_head(str(item), str(repo), "feature/x")[0] is False

    @pytest.mark.parametrize("held", ["off", "unseen"])
    def test_refuses_an_inspection_head_does_not_hold_naming_it(
        self, repo, tmp_path, held
    ):
        """Round 1's finding 1's class. An inspection cleared at a commit HEAD
        does not descend from, as a local-mode work item read from another
        branch's checkout, or at one this repository cannot resolve: whether
        the inspection has lapsed cannot be read there, so no mark, and the commit
        and the checkout named. Seen red with the naming alone removed,
        where nothing was said."""
        item = cleared_item(repo)
        inspection = item / "inspection.md"
        if held == "off":
            text = inspection.read_text(encoding="utf-8")
            cleared = re.search(r"target: (\S+)", text).group(1)
            git_in(repo, "reset", "-q", "--soft", "HEAD~2")
        else:
            cleared = "f" * 40
            text = inspection.read_text(encoding="utf-8")
            inspection.write_text(
                re.sub(r"target: \S+", f"target: {cleared}", text), encoding="utf-8"
            )
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (
            None,
            f"the inspection is cleared at `{cleared}`, which HEAD in {repo} does "
            "not hold, so whether it has lapsed is not read and the body "
            "carries no inspection mark",
        )

    @pytest.mark.parametrize(
        "row, said",
        [
            (None, None),
            ([("Pull request inspection mark", "")], None),
            ([("Pull request inspection mark", "Yes")], NOT_YES.format(value="Yes")),
            ([("Pull request inspection mark", "on")], NOT_YES.format(value="on")),
            ([("Pull request inspection mark", "true")], NOT_YES.format(value="true")),
            (
                ROW + ROW,
                "`Pull request inspection mark` is not read: `Pull request inspection mark` "
                "appears 2 times — one value; the body carries no inspection mark",
            ),
        ],
        ids=["absent", "empty", "Yes", "on", "true", "written twice"],
    )
    def test_refuses_a_row_other_than_yes(self, repo, tmp_path, row, said):
        """S4. Only `yes`, exactly so, turns the mark on. An absent or empty
        row says nothing; any other value, and a refused row, is named as
        not read. The `Yes` case seen red with the comparison alone
        case-folded, where the mark stood."""
        item = cleared_item(repo, row=row)
        manifest = manifest_of(tmp_path, MANIFEST)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (None, said)

    @pytest.mark.parametrize("field", ["repository", "icon"])
    def test_refuses_a_manifest_lacking_a_field(self, repo, tmp_path, field):
        """S5. A manifest the address cannot be built from: no mark, and
        the field named."""
        item = cleared_item(repo)
        lacking = {key: value for key, value in MANIFEST.items() if key != field}
        manifest = manifest_of(tmp_path, lacking)
        assert PR.inspection_mark(str(item), str(repo), manifest) == (
            None,
            NO_FIELD.format(field=field),
        )

    def test_refuses_a_manifest_that_is_not_json(self, repo, tmp_path):
        """S5. A manifest that will not read: no mark, and it named."""
        item = cleared_item(repo)
        manifest = tmp_path / "plugin.json"
        manifest.write_text("{", encoding="utf-8")
        mark, said = PR.inspection_mark(str(item), str(repo), str(manifest))
        assert mark is None
        assert said.startswith("`.claude-plugin/plugin.json` is not read ("), said


def filled_flow():
    """`templates/records/sdd-user-flow.md` as the tree holds it, with its
    placeholders filled."""
    path = os.path.join(ROOT, "templates", "records", "sdd-user-flow.md")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    text = text.replace("<work item>", "a-body")
    return text.replace(
        "<a step the user takes or a result the user sees>", "A reviewer reads it"
    )


class Test_main:
    def declared(self, tmp_path, value):
        rows = [*LANGUAGES, ("Test runner", value)]
        return item_of(tmp_path, RECORDS, rows=rows)

    def test_writes_the_declared_check_and_checks_it_through_the_command(
        self, tmp_path, monkeypatch, capsys
    ):
        """H6 through the command: the body holds the fixed line for the
        key's value and `--check` matches it, and the release note of the
        gate record is not printed."""
        item = self.declared(tmp_path, "broad gate")
        monkeypatch.chdir(tmp_path)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        assert PR.CHECK_SAYS.format(check="broad gate") in text
        assert "run: 2222222 against 4444444" not in text
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert "differs" not in capsys.readouterr().err

    @pytest.mark.parametrize("value, said", [("broad gate", False), ("local", True)])
    def test_prints_no_release_note_where_a_check_is_declared(
        self, tmp_path, monkeypatch, capsys, value, said
    ):
        """H6: the gate record's `plugin:` line is no part of a body that
        copies no record of the run, so the line on stderr that names a
        release other than this copy's stands only where no check is
        declared. Seen red with the note printed whatever the key says."""
        gate = "```iadd\nrun: 3333333 against 4444444\nplugin: 1.2.3\n```\n"
        rows = [*LANGUAGES, ("Test runner", value)]
        item = item_of(tmp_path, {**RECORDS, "trail/gate.md": gate}, rows=rows)
        monkeypatch.setattr(
            PR, "MANIFEST", manifest_of(tmp_path, {**MANIFEST, "version": "1.2.4"})
        )
        monkeypatch.chdir(tmp_path)
        assert PR.main([str(item), "--body", str(tmp_path / "pr-body.md")]) == 0
        assert ("names the plugin release 1.2.3" in capsys.readouterr().err) is said

    def test_writes_the_run_blocks_where_the_key_is_local(self, tmp_path, monkeypatch):
        """H2, H6: `local` composes the body of an absent key."""
        item = self.declared(tmp_path, "local")
        monkeypatch.chdir(tmp_path)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert "run: 2222222 against 4444444" in body.read_text(encoding="utf-8")

    @pytest.mark.parametrize("form", ["write", "check", "records"])
    def test_refuses_a_key_that_will_not_read_at_the_config(
        self, tmp_path, monkeypatch, capsys, form
    ):
        """H6: each form exits 1 with one `refused:` line naming
        `agentory/config.json`, in the reader's words."""
        item = self.declared(tmp_path, " broad gate")
        monkeypatch.chdir(tmp_path)
        body = tmp_path / "pr-body.md"
        body.write_bytes((OWN + EXPECTED).encode("utf-8"))
        argv = {
            "write": [str(item), "--body", str(body)],
            "check": [str(item), "--body", str(body), "--check"],
            "records": [str(item), "--records"],
        }[form]
        capsys.readouterr()
        assert PR.main(argv) == 1
        [line] = capsys.readouterr().out.splitlines()
        assert line.startswith(
            "refused: agentory/config.json: `Test runner` is ' broad gate'"
        ), line

    def test_a_script_copied_alone_exits_2_and_names_what_it_misses(self, tmp_path):
        """S4 of #1482. A copy of this script taken without its siblings
        exits 2, with the loader's one sentence naming the absent
        `lib/sibling.py` by its path: 2 means nothing was read, and a
        sibling that is not beside the command is that kind. It printed a
        line of its own before."""
        alone = tmp_path / "alone"
        alone.mkdir()
        copy = alone / TARGET.rsplit("/", 1)[1]
        with open(os.path.join(ROOT, *TARGET.split("/")), encoding="utf-8") as f:
            copy.write_text(f.read(), encoding="utf-8")
        repo = tmp_path / "repo"
        repo.mkdir()
        done = subprocess.run(
            [sys.executable, str(copy), str(repo)],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(repo),
        )
        assert done.returncode == 2, (done.returncode, done.stderr)
        lib = os.path.join(str(alone), "..", "..", "..", "lib", "sibling.py")
        said = PR.sibling.MISSING.format(path=os.path.normpath(lib))
        assert done.stderr == said + "\n", done.stderr

    def test_accepts_a_cleared_work_item_with_the_mark_under_the_heading(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 through the command, run in the repository: the part opens
        with a blank line, the mark, a blank line and the changelog's
        section, `--check` on that body exits 0, and nothing is said about
        the mark."""
        item = cleared_item(repo)
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        marked = EXPECTED.replace(
            "## From the records\n\n", f"## From the records\n\n{MARK_LINE}\n\n", 1
        )
        assert body.read_bytes() == (OWN + marked).encode("utf-8")
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert "agentic pr-body:" not in capsys.readouterr().out

    def test_keeps_the_mark_across_a_clean_merge_of_a_moved_base(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1689, design *Scope* item 2. The inspection names its base by
        commit, the base then gains a commit outside the records, and the
        branch merges it with no resolution. Read against the base `--base`
        names, as the pull request's check reads it, the work item is still
        cleared, so the body carries the mark and `--check` matches it.
        Without `--base` the mark is read against the inspection's own base,
        which the base's new commit follows."""
        fork = git_in(repo, "rev-parse", "HEAD")
        branch = git_in(repo, "branch", "--show-current")
        git_in(repo, "branch", "the-base")
        item = cleared_item(repo, base=fork)
        git_in(repo, "checkout", "-q", "the-base")
        write(repo, "CLAUDE.md", "a line the base gained\n")
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the base moves")
        git_in(repo, "checkout", "-q", branch)
        git_in(repo, "merge", "-q", "--no-edit", "the-base")
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body), "--base", "the-base"]) == 0
        assert f"{MARK_LINE}\n" in body.read_text(encoding="utf-8")
        args = [str(item), "--body", str(body), "--base", "the-base", "--check"]
        assert PR.main(args) == 0
        assert "agentic pr-body:" not in capsys.readouterr().out
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert MARK_LINE not in body.read_text(encoding="utf-8")

    def test_names_a_given_base_that_does_not_resolve_as_given(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1689 round 1's finding 3, design *Scope* item 1 and S7. A
        `--base` git cannot resolve is named as the value given, not as a
        base the inspection names, and the body carries no mark."""
        item = cleared_item(repo)
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body), "--base", "no-such-ref"]) == 0
        assert MARK_LINE not in body.read_text(encoding="utf-8")
        assert capsys.readouterr().out.startswith(
            "agentic pr-body: `--base no-such-ref` names a base this repository "
            "cannot resolve, so whether the inspection has lapsed is not read "
            "and the body carries no inspection mark\n"
        )

    def test_accepts_a_cleared_work_item_run_from_another_checkout(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """Round 1's finding 1. The orchestrator runs from the main checkout
        and reaches the work item in a linked worktree, whose branch the
        main checkout's HEAD does not hold. The row, the base and HEAD are
        read in the work item's own checkout, so the body carries the mark
        as it does when run from the worktree. Seen red with the root read
        from the working directory alone, as it was: no mark."""
        write(
            mark_root(repo / "agentory"), "config.json", config_json(*LANGUAGES, *ROW)
        )
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the row")
        worktree = tmp_path / "worktree"
        git_in(repo, "worktree", "add", "-q", "-b", "feat/1-x", str(worktree))
        item = cleared_item(worktree)
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        marked = EXPECTED.replace(
            "## From the records\n\n", f"## From the records\n\n{MARK_LINE}\n\n", 1
        )
        assert body.read_bytes() == (OWN + marked).encode("utf-8")
        assert "agentic pr-body:" not in capsys.readouterr().out

    def test_accepts_a_local_mode_work_item_from_the_working_directorys_checkout(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """Round 1's finding 1, local mode. The work item sits under the
        common git directory, where git finds no checkout, so the row, the
        base and HEAD are read in the working directory's checkout, and an
        inspection cleared at its HEAD carries the mark. Seen red with that fallback alone
        removed: no mark."""
        home = mark_root(repo / ".git" / "agentory")
        write(home, "config.json", config_json(*LANGUAGES, *ROW))
        item = home / "threads" / NAME
        for rel, text in RECORDS.items():
            write(item, rel, text)
        (item / "pr.md").write_bytes(OWN.encode("utf-8"))
        sha = git_in(repo, "rev-parse", "HEAD")
        write(
            item,
            "inspection.md",
            f"# Inspection: {NAME}\n\n```iadd\ntarget: {sha} against feature/x\n"
            f"{CLEARED}\n```\n",
        )
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        marked = EXPECTED.replace(
            "## From the records\n\n", f"## From the records\n\n{MARK_LINE}\n\n", 1
        )
        assert body.read_bytes() == (OWN + marked).encode("utf-8")
        assert "agentic pr-body:" not in capsys.readouterr().out

    def test_refuses_the_mark_on_a_row_other_than_yes_and_exits_0(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S4 through the command: the row named as not read on one line
        before `wrote:`, the body today's, and exit 0."""
        item = cleared_item(repo, row=[("Pull request inspection mark", "Yes")])
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        out = capsys.readouterr().out.splitlines()
        assert out[0] == "agentic pr-body: " + NOT_YES.format(value="Yes")
        assert out[1].startswith("wrote: ")
        assert body.read_bytes() == (OWN + EXPECTED).encode("utf-8")

    def test_accepts_pr_md_above_the_heading_whatever_the_body_held(
        self, tmp_path, capsys
    ):
        """S8, and the scenario *The body opens with `pr.md`* of the work item
        that made `pr.md` the first part. The body file is written as
        `pr.md`'s bytes, a CRLF line among them, then the heading, then the
        copy, whatever the file held before: a first part of its own and a
        stale copy are both replaced, and a missing file is written whole.
        Seen red against `pr_body.py` as 0.33.0 shipped it, which kept the file's
        own first part and wrote none where there was no file."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        stale = EXPECTED.replace("the reader | its cases", "the reader | nothing")
        body.write_bytes(("A first part of its own.\n\n" + stale).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert body.read_bytes() == (OWN + EXPECTED).encode("utf-8")
        assert capsys.readouterr().out == (
            f"wrote: {body} from {item}'s `pr.md` and records\n"
        )
        fresh = tmp_path / "fresh.md"
        assert PR.main([str(item), "--body", str(fresh)]) == 0
        assert fresh.read_bytes() == (OWN + EXPECTED).encode("utf-8")

    def test_accepts_a_gate_record_whose_newest_run_names_grown_files(
        self, tmp_path, capsys
    ):
        """A6 of #1727: a `trail/gate.md` whose newest run block holds a
        `grew:` line is copied into the body's broad gate section with the
        line as written, and `--check` accepts the body. Seen red with the
        `grew:` key taken out of `lib/fields.py`'s run block, under which
        the command refused the record at the line."""
        grew = "grew: past 800: `lib/a.py` 912, `tests/test b.py` 1040"
        newest = "run: 3333333 against 4444444\n"
        text = GATE.replace(newest, f"{newest}{grew}\n")
        item = item_of(tmp_path, {**RECORDS, "trail/gate.md": text})
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        written = body.read_text(encoding="utf-8")
        assert f"```iadd\n{newest}{grew}\n```\n" in written, written
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out.endswith(
            f"matches: {body} is `pr.md` above `{PR.HEADING}` and the records' "
            "text below it\n"
        )

    @pytest.mark.parametrize(
        "named, own, says",
        [
            ("plugin: 1.2.3\n", "1.2.4", True),
            ("plugin: 1.2.4\n", "1.2.4", False),
            ("", "1.2.4", False),
        ],
        ids=["another release", "the same release", "no plugin line"],
    )
    def test_says_a_release_other_than_the_one_the_record_names(
        self, tmp_path, monkeypatch, capsys, named, own, says
    ):
        """S6 of #1584, contract rule 14: the last run block names a release
        and this copy's manifest names another, so the command prints one
        line on stderr naming both and what makes the record name this copy's
        release, the body holds the block whole, and the exit code is the
        one it has without the line. The same release and a block with no
        `plugin:` line print nothing. Seen red with the line's print taken
        out of `main`."""
        newest = "run: 3333333 against 4444444\n"
        text = GATE.replace(newest, newest + named)
        item = item_of(tmp_path, {**RECORDS, "trail/gate.md": text})
        monkeypatch.setattr(
            PR, "MANIFEST", manifest_of(tmp_path, {**MANIFEST, "version": own})
        )
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        written = body.read_text(encoding="utf-8")
        assert f"```iadd\n{newest}{named}```\n" in written, written
        said = capsys.readouterr().err
        if says:
            assert said == (
                "agentic pr-body: `trail/gate.md` names the plugin release "
                "1.2.3 in its last run block and this copy of the plugin is "
                "1.2.4, so the body is composed by a release other than the "
                "one that wrote the record; run `agentic gate --record` again "
                "from this copy and the record names 1.2.4\n"
            )
        else:
            assert said == ""

    def test_says_no_release_under_check(self, tmp_path, monkeypatch, capsys):
        """S6 of #1584: `--check` composes the body again and compares it,
        and prints no line about the release, whatever the record names.
        Seen red with the print moved above the check's branch."""
        newest = "run: 3333333 against 4444444\n"
        text = GATE.replace(newest, newest + "plugin: 1.2.3\n")
        item = item_of(tmp_path, {**RECORDS, "trail/gate.md": text})
        monkeypatch.setattr(
            PR, "MANIFEST", manifest_of(tmp_path, {**MANIFEST, "version": "1.2.4"})
        )
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().err == ""

    def test_accepts_the_written_body_under_check_and_writes_nothing(
        self, tmp_path, capsys
    ):
        """S9. The file S8 writes is `pr.md` above the heading and what the
        records give below it, and the check says so and writes nothing."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        written = body.read_bytes()
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert body.read_bytes() == written
        assert capsys.readouterr().out == (
            f"matches: {body} is `pr.md` above `{PR.HEADING}` and the records' "
            "text below it\n"
        )

    @pytest.mark.parametrize(
        "old, new, said",
        [
            (
                b"Closes #1.",
                b"Closes #2.",
                "refused: pr-body.md:3: reads `Closes #2.`; pr.md gives `Closes #1.`\n",
            ),
            (
                b"\nCloses #1.\n",
                b"\nCloses #1.\nA sentence of the orchestrator's own.\n",
                "refused: pr-body.md:4: reads `A sentence of the orchestrator's "
                "own.`, which pr.md does not give\n",
            ),
            (
                b"\nCloses #1.\n",
                b"\n",
                "refused: pr-body.md:3: lacks `Closes #1.`, which pr.md gives\n",
            ),
            (
                b"\nCloses #1.\n",
                b"\nCloses #1.\nA sentence of its own.\nAnother of its own.\n",
                "refused: pr-body.md:4: reads `A sentence of its own.`, then "
                "`Another of its own.`, which pr.md does not give\n",
            ),
            (
                b"\r\n\nCloses #1.\n",
                b"\r\n",
                "refused: pr-body.md:2: lacks ``, then `Closes #1.`, which pr.md "
                "gives\n",
            ),
        ],
        ids=[
            "a line changed",
            "a line added",
            "a line taken out",
            "two lines added",
            "two lines taken out",
        ],
    )
    def test_refuses_a_first_part_that_is_not_pr_md_naming_its_line(
        self, tmp_path, capsys, old, new, said
    ):
        """The scenario *A first part that is not `pr.md` is refused*. A
        body whose part above the heading differs from `pr.md` at one line,
        changed, added or taken out, exits 1 on one `refused:` line naming
        that line of the body, counted from its first line, and the line
        `pr.md` gives where it gives one; the file is left as it stood. Seen
        red with the comparison of the first part removed, where the check
        exited 0. A run of lines added or taken out is one `refused:` line
        naming every line of the run (#1452, *Scope* item 2); seen red
        against the comparison that named the run's first line alone."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        edited = body.read_bytes().replace(old, new, 1)
        body.write_bytes(edited)
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        assert capsys.readouterr().out == said
        assert body.read_bytes() == edited

    @pytest.mark.parametrize(
        "records, where, said",
        [
            (
                lambda: {k: v for k, v in RECORDS.items() if k != "frame/plan.md"},
                "frame/plan.md",
                "is not there, so the body has no prefix row to quote",
            ),
            (
                lambda: {**RECORDS, "frame/plan.md": "# Plan\n\n## Phases\n\nNone.\n"},
                "frame/plan.md",
                "holds no `## Judgments of the run` section",
            ),
            (
                lambda: {
                    **RECORDS,
                    "frame/plan.md": PLAN.replace(
                        "Which prefix", "Which kind of prefix"
                    ),
                },
                "frame/plan.md",
                "holds no row under `## Judgments of the run`, and the body quotes the "
                "one row whose `Judgment` cell opens with `Which prefix the pull "
                "request's title takes:`",
            ),
            (
                lambda: {
                    **RECORDS,
                    "frame/plan.md": PLAN.replace(
                        "`skills/commit-pr-convention/SKILL.md` *Commit messages* |\n",
                        "`skills/commit-pr-convention/SKILL.md` *Commit messages* |\n"
                        "| d | Which prefix the pull request's title takes: `fix:`. | g | a |\n",
                    ),
                },
                "frame/plan.md:8",
                "is a second row whose `Judgment` cell opens with",
            ),
            (
                lambda: {
                    **RECORDS,
                    "frame/plan.md": PLAN.replace("The work adds a feature.", ""),
                },
                "frame/plan.md:7",
                "holds an empty `Grounds` cell",
            ),
            (
                lambda: {
                    **RECORDS,
                    "frame/questions.md": QUESTIONS.replace(
                        "Which part first?", "Which part first, which closes #44?"
                    ),
                },
                "frame/questions.md:7",
                "closing keyword before #44 in its `Question` cell",
            ),
        ],
        ids=[
            "no plan",
            "no judgments",
            "no prefix row",
            "a second prefix row",
            "an empty grounds cell",
            "a quoted cell that closes an issue",
        ],
    )
    @pytest.mark.parametrize("form", ["write", "check", "records"])
    def test_refuses_a_row_it_cannot_quote_at_the_rows_line(
        self, tmp_path, capsys, form, records, where, said
    ):
        """S4, S5, S6, S7, S12 of #1888. A plan with no prefix row in the
        spelling, a second one, an empty `Grounds` cell, and a person's row
        whose quoted cell closes an issue, are each refused by the write
        form, `--check` and `--records` at the record's path and line, naming
        what the row lacks, and the body file is left as it stood. Seen red
        against `pr_body.py` before the quotes' section, which composed the
        body and quoted no row."""
        item = item_of(tmp_path, records())
        body = tmp_path / "pr-body.md"
        body.write_bytes(b"as it stood\n")
        argv = {
            "write": [str(item), "--body", str(body)],
            "check": [str(item), "--body", str(body), "--check"],
            "records": [str(item), "--records"],
        }[form]
        capsys.readouterr()
        assert PR.main(argv) == 1
        out = capsys.readouterr().out
        assert out.startswith(f"refused: agentory/threads/{NAME}/{where}: "), out
        assert said in out, out
        assert body.read_bytes() == b"as it stood\n"

    def test_names_a_cell_outside_the_form_and_quotes_nothing_of_its_row(
        self, tmp_path, capsys
    ):
        """S8 of #1888. A row whose `Who can answer` cell is `the owner` is
        named on the line opening `agentic pr-body:` by its `#` cell and its
        text, nothing of it is quoted, the rows beside it are, and the exit
        code is 0."""
        questions = QUESTIONS + (
            "| Q3 | Owner | Which owner? | the owner | **(a)** | (a) | open |\n"
        )
        item = item_of(tmp_path, {**RECORDS, "frame/questions.md": questions})
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        out = capsys.readouterr().out
        assert out.startswith(
            "agentic pr-body: row Q3 of `frame/questions.md` holds `the owner`"
        )
        quoted = section_of(body.read_text(encoding="utf-8"), PR.QUOTED)
        assert '- "Which part first?" (`frame/questions.md` Q1)' in quoted
        assert not any("Which owner?" in line for line in quoted)

    def test_quotes_no_row_where_the_questions_table_is_refused_and_names_the_file(
        self, tmp_path, capsys
    ):
        """S9 of #1888. A questions' table `lib/questions.py` refuses quotes
        no row, the note naming the file stands as it did, and the exit code
        is 0."""
        narrow = "# Q\n\n| # | Question | Status |\n|---|---|\n"
        item = item_of(tmp_path, {**RECORDS, "frame/questions.md": narrow})
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert (
            "`frame/questions.md` is not read for its rows" in capsys.readouterr().out
        )
        quoted = section_of(body.read_text(encoding="utf-8"), PR.QUOTED)
        assert [line for line in quoted if "frame/questions.md" in line][1:] == []

    def test_names_a_header_of_an_older_form_and_quotes_no_row(self, tmp_path, capsys):
        """S10 of #1888. A questions' table whose header holds no `Default
        until answered` cell quotes no row, the line opening `agentic
        pr-body:` names the cell, and the exit code is 0."""
        older = (
            "# Q\n\n| # | Summary | Question | Who can answer | Options & what "
            "each implies | Status |\n|---|---|---|---|---|---|\n"
            "| Q1 | S | Which? | a person | **(a)** | open |\n"
        )
        item = item_of(tmp_path, {**RECORDS, "frame/questions.md": older})
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        out = capsys.readouterr().out
        assert "holds no `Default until answered` cell in its header" in out, out
        quoted = section_of(body.read_text(encoding="utf-8"), PR.QUOTED)
        assert not any("Which?" in line for line in quoted)

    def test_refuses_a_body_whose_quotes_differ_from_the_records_naming_both_lines(
        self, tmp_path, capsys
    ):
        """S11 of #1888. A body whose quote of a row differs from what the
        records give, here the default of an open row rewritten, is refused
        under `--check` at the body's line, naming the quoted row's line in
        the record; the file is left as it stood. Seen red with the quotes'
        section left out of the comparison."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        edited = EXPECTED.replace(
            '- "(a)" (`frame/questions.md` Q1)', '- "(b)" (`frame/questions.md` Q1)'
        )
        body.write_bytes((OWN + edited).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith('refused: pr-body.md:13: reads `- "(b)"'), out
        assert "quoted from the row at `frame/questions.md:7`" in out, out
        assert body.read_bytes() == (OWN + edited).encode("utf-8")

    def test_composes_a_records_run_with_no_pr_md_and_writes_nothing(
        self, tmp_path, capsys
    ):
        """S12 of #1888. `--records` over a work item with no `pr.md` exits 0
        where the part below the heading composes, writes no file, and exits
        2 with `--body` or `--check` beside it. A language key that is absent
        is refused at `config.json`, as the write form refuses it."""
        item = item_of(tmp_path, RECORDS, own=None)
        before = sorted(os.listdir(tmp_path))
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 0
        assert capsys.readouterr().out.startswith("composes: ")
        assert sorted(os.listdir(tmp_path)) == before
        assert not (item / "pr.md").exists()
        for extra in (["--body", str(tmp_path / "b.md")], ["--check"]):
            assert PR.main([str(item), "--records", *extra]) == 2
        capsys.readouterr()
        keyless = item_of(tmp_path / "k", RECORDS, own=None, rows=LANGUAGES[:1])
        assert PR.main([str(keyless), "--records"]) == 1
        assert "config.json" in capsys.readouterr().out

    def test_composes_a_pr_md_that_quotes_a_row_the_command_quotes_too(
        self, tmp_path, capsys
    ):
        """S14 of #1888. A `pr.md` that holds a quote line of the prefix row,
        as one written under an earlier release does, is refused for nothing,
        and the body holds the row twice."""
        own = (
            '- "Which prefix the pull request\'s title takes: `feat:`." '
            "(`frame/plan.md` *Judgments of the run*)\n\nCloses #1.\n"
        )
        item = item_of(tmp_path, RECORDS, own=own)
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        assert (
            text.count('- "Which prefix the pull request\'s title takes: `feat:`."')
            == 2
        )
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    def test_composes_the_body_of_a_work_item_on_the_second_rung(
        self, tmp_path, capsys
    ):
        """S23 of #1888, H6. A work item with no `frame/design.md` and no
        `frame/questions.md`, whose `frame/plan.md` holds its title and
        *Judgments of the run* alone, composes: the quotes' section holds the
        row's two lines, the section that copies `## Operational impact` and
        the one that copies `## Phases` each say the plan holds no such
        section, and nothing names the plan as absent."""
        records = {
            "changelog.md": CHANGELOG,
            "frame/plan.md": PREFIX_ONLY_PLAN,
            "gaps.md": GAPS,
        }
        item = item_of(tmp_path, records)
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        assert text.count("(`frame/plan.md` *Judgments of the run*)") == 2
        assert "`frame/plan.md` has no `## Operational impact` section." in text
        assert "`frame/plan.md` has no `## Phases` section." in text
        assert "`frame/plan.md` is not in this work item." not in text
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    @pytest.mark.parametrize("check", [False, True], ids=["write", "check"])
    def test_refuses_a_work_item_with_no_pr_md(self, tmp_path, capsys, check):
        """The scenario *A work item with no `pr.md` is refused*, and S13 of
        #1888. Either form exits 1 on one `refused:` line naming `pr.md` by
        its path under the `agentory/` root and the repair, which says the
        orchestrator writes the file once `inspection.md` reads `cleared`,
        and leaves the body file as it stood. Seen red against `pr_body.py`
        as 0.33.0 shipped it, where both forms exited 0, and as #1888's phase
        2 left it, whose line named the preflight."""
        item = item_of(tmp_path, RECORDS, own=None)
        body = tmp_path / "pr-body.md"
        body.write_bytes(EXPECTED.encode("utf-8"))
        capsys.readouterr()
        argv = [str(item), "--body", str(body)] + (["--check"] if check else [])
        assert PR.main(argv) == 1
        assert capsys.readouterr().out == (
            f"refused: agentory/threads/{NAME}/pr.md: is not there; the orchestrator "
            "writes it once `inspection.md` reads `cleared`\n"
        )
        assert body.read_bytes() == EXPECTED.encode("utf-8")

    @pytest.mark.parametrize("check", [False, True], ids=["write", "check"])
    def test_refuses_a_quote_its_source_no_longer_holds_naming_its_line(
        self, tmp_path, capsys, check
    ):
        """A1 of #1612. A quote of `pr.md` whose words `frame/plan.md` no
        longer holds, after a fix rewrote the row, is refused by either form
        at `pr.md`'s line, naming the file that does not hold it, and the
        body file is left as it stood. Seen red against `first_part` as
        0.38.8 shipped it, where both forms exited 0."""
        own = '- "the writer | its cases" (`frame/plan.md` *Phases*, row 2)\n'
        records = {**RECORDS, "frame/plan.md": PLAN.replace("the writer", "the pen")}
        item = item_of(tmp_path, records, own=own + "\nCloses #1.\n")
        body = tmp_path / "pr-body.md"
        body.write_bytes(EXPECTED.encode("utf-8"))
        capsys.readouterr()
        argv = [str(item), "--body", str(body)] + (["--check"] if check else [])
        assert PR.main(argv) == 1
        assert capsys.readouterr().out == (
            f"refused: agentory/threads/{NAME}/pr.md:1: quotes words `frame/plan.md` "
            "does not hold, with runs of whitespace collapsed; the orchestrator "
            "rewrites the quote from the record as it stands\n"
        )
        assert body.read_bytes() == EXPECTED.encode("utf-8")

    def test_accepts_a_quote_that_stands_across_a_line_break(self, tmp_path, capsys):
        """A2 of #1612. A quote whose words stand in its source with a line
        break and an indent where the quote has one space, and one space
        where the quote has two, passes both forms, which print no note."""
        design = "# Design\n\nThe body copies\n  the records, and composes none.\n"
        own = (
            '- "copies the records,  and composes none." '
            "(`frame/design.md` *Design*, line 3)\n\nCloses #1.\n"
        )
        item = item_of(tmp_path, {**RECORDS, "frame/design.md": design}, own=own)
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert capsys.readouterr().out == (
            f"wrote: {body} from {item}'s `pr.md` and records\n"
        )
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out.startswith(f"matches: {body} is `pr.md`")

    @pytest.mark.parametrize(
        "path",
        ["frame/nothing.md", "../../config.json", "/frame/plan.md"],
        ids=["absent", "outside", "absolute"],
    )
    @pytest.mark.parametrize("check", [False, True], ids=["write", "check"])
    def test_refuses_a_quote_of_a_file_the_item_does_not_hold(
        self, tmp_path, capsys, check, path
    ):
        """A3 of #1612. A quote whose path names no file of the work item's
        directory is refused by either form at its line, naming the path:
        one that is not there, the root's `config.json`, a file that stands
        outside the directory, and an absolute path, which names no file
        under it whatever file the path ends in. Seen red against `first_part` as
        0.38.8 shipped it, where both forms exited 0."""
        own = f'- "English" (`{path}`, line 2)\n\nCloses #1.\n'
        item = item_of(tmp_path, RECORDS, own=own)
        body = tmp_path / "pr-body.md"
        body.write_bytes(EXPECTED.encode("utf-8"))
        capsys.readouterr()
        argv = [str(item), "--body", str(body)] + (["--check"] if check else [])
        assert PR.main(argv) == 1
        assert capsys.readouterr().out == (
            f"refused: agentory/threads/{NAME}/pr.md:1: names `{path}`, which is not "
            "a file of the work item's directory\n"
        )

    def test_refuses_a_quote_of_a_file_that_is_not_utf_8(self, tmp_path, capsys):
        """*Scope* item 1 of #1612. A quote whose file will not read as
        UTF-8 text is refused at its line, naming the path and the error,
        and the run does not end on the decode error."""
        own = '- "English" (`routing.md`, line 1)\n\nCloses #1.\n'
        item = item_of(tmp_path, RECORDS, own=own)
        (item / "routing.md").write_bytes(b"\xff English\n")
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 1
        assert capsys.readouterr().out.startswith(
            f"refused: agentory/threads/{NAME}/pr.md:1: names `routing.md`, "
            "which cannot be read as UTF-8 text ("
        )

    @pytest.mark.parametrize(
        "own, named",
        [
            (
                '"words no record holds." (`changelog.md`, line 1)\n'
                '- a list item\n  - "nor these." (`changelog.md`, line 2)\n'
                '- " (`changelog.md`, line 1)\n'
                '- "nor these." (`changelog.md, line 1)\n'
                '- "nor these." (``, line 1)\n'
                '- "nor these." (`changelog.md`, line 1\n'
                "\nCloses #1.\n",
                "lines 1, 3, 4, 5, 6 and 7 of `pr.md`, which hold",
            ),
            (
                '"words no record holds." (`changelog.md`, line 1)\n\nCloses #1.\n',
                "line 1 of `pr.md`, which holds",
            ),
        ],
        ids=["six lines", "one line"],
    )
    def test_names_a_line_that_looks_like_a_quote_and_decides_nothing(
        self, tmp_path, capsys, own, named
    ):
        """A4 of #1612. A line holding `" (` before a backtick outside the
        quote form is named on the line opening `agentic pr-body:` by both
        forms as a line not read, and decides nothing: no quote among them
        stands in `changelog.md`, and both forms exit 0. The lines lack the
        list marker, stand indented under a list item, hold a `" (` that is
        the opening quote's own mark, lack the path's closing backtick,
        name an empty path, and lack the `)` at the line's end. Seen red
        against `first_part` as 0.38.8 shipped it, which printed no
        note."""
        item = item_of(tmp_path, RECORDS, own=own)
        body = tmp_path / "pr-body.md"
        note = (
            f"agentic pr-body: not read as a quote: {named} "
            '`" (` before a backtick outside the form '
            '`- "<quote>" (`<path>` <coordinate>)`\n'
        )
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert capsys.readouterr().out == (
            f"{note}wrote: {body} from {item}'s `pr.md` and records\n"
        )
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out.startswith(f"{note}matches: {body} is ")

    @pytest.mark.parametrize(
        "rows, missing",
        [
            (LANGUAGES[1:], ["Commit and pull request language"]),
            (LANGUAGES[:1], ["Record language"]),
            (
                [*LANGUAGES[:1], ("Record language", "")],
                ["Record language"],
            ),
            ([], ["Commit and pull request language", "Record language"]),
        ],
        ids=["no commit row", "no record row", "an empty record row", "neither row"],
    )
    @pytest.mark.parametrize("check", [False, True], ids=["write", "check"])
    def test_refuses_a_repository_without_a_language_row_naming_it(
        self, tmp_path, capsys, rows, missing, check
    ):
        """#1453, *Scope* item 3, the scenario *`agentic pr-body` refuses
        without a row*. Either form exits 1, leaves the body file as it
        stood, and prints one `refused:` line for each key that names no
        language, absent or empty, naming `config.json` by its path under the
        `agentory/` root, the key, and the section of the template that says
        what it governs. Seen red against `pr_body.py` as the merged base
        left it, where both forms exited 0."""
        item = item_of(tmp_path, RECORDS, rows=rows)
        body = tmp_path / "pr-body.md"
        body.write_bytes((OWN + EXPECTED).encode("utf-8"))
        capsys.readouterr()
        argv = [str(item), "--body", str(body)] + (["--check"] if check else [])
        assert PR.main(argv) == 1
        assert capsys.readouterr().out == "".join(
            f"refused: agentory/config.json: names no language in a `{row}` key; "
            f"`templates/setup/config.md` *{row}* says what the key governs, "
            "and the orchestrator asks for it before the first edit\n"
            for row in missing
        )
        assert body.read_bytes() == (OWN + EXPECTED).encode("utf-8")

    @pytest.mark.parametrize(
        "unread, said",
        [
            ("directory", "is there and cannot be read as UTF-8 text ("),
            (
                "doubled",
                "`Record language` appears 2 times — one value",
            ),
            ("unparseable", "does not parse as JSON ("),
        ],
        ids=[
            "a config that will not read",
            "a row written twice",
            "a config that will not parse",
        ],
    )
    def test_refuses_a_language_row_no_one_reads_naming_no_machine_path(
        self, tmp_path, capsys, unread, said
    ):
        """#1453, *Data & interfaces*: a `config.json` that will not read or
        parse, and a key written twice, reach the command as a refusal at
        `config.json`, in `lib/config.py`'s sentence. The file is named once,
        by its path under the `agentory/` root and not by the machine's, since
        the inspector copies the line into a committed `inspection.md`. Seen red
        against `pr_body.py` as the merged base left it, where the command
        exited 0."""
        rows = [*LANGUAGES, ("Record language", "English")]
        item = item_of(tmp_path, RECORDS, rows=rows)
        config = tmp_path / "agentory" / "config.json"
        if unread == "directory":
            config.unlink()
            config.mkdir()
        elif unread == "unparseable":
            config.write_text('{"Record language": "English",}\n', encoding="utf-8")
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 1
        [line] = capsys.readouterr().out.splitlines()
        assert line.startswith(f"refused: agentory/config.json: {said}"), line
        assert str(tmp_path) not in line

    @pytest.mark.parametrize(
        "rows, translations, first, names",
        [
            (
                DIFFERING,
                {"pr.ko.md": TRANSLATION},
                TRANSLATION + "\n" + OWN,
                "`pr.ko.md` then `pr.md`",
            ),
            (
                [
                    ("Commit and pull request language", "Korean"),
                    ("Record language", "korean"),
                ],
                {},
                OWN,
                "`pr.md`",
            ),
            (
                LANGUAGES,
                {"pr.en.md": "A mirror.\n"},
                OWN + "A mirror.\n",
                "`pr.md` then `pr.en.md`",
            ),
        ],
        ids=[
            "rows that differ",
            "one language in two cases",
            "one language and a pr.en.md",
        ],
    )
    def test_accepts_the_first_part_the_rows_ask_for(
        self, tmp_path, capsys, rows, translations, first, names
    ):
        """#1453, *Scope* item 3, the scenario *The body opens in the team's
        language*. Where the keys name different languages, the body file
        holds the one `pr.*.md`, given a line end after its last line, then
        `pr.md`, then the heading and the copy; where they name one
        language, compared with case folded, `pr.md` leads and a `pr.*.md`
        follows it. `wrote:` and `--check`'s `matches:` name the files in
        that order. The first and third seen red against `pr_body.py` as the
        merged base left it, which wrote `pr.md` alone; the second is the
        case fold's, seen red with `casefold` taken out of the comparison."""
        item = item_of(tmp_path, RECORDS, rows=rows, translations=translations)
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert body.read_bytes() == (first + EXPECTED).encode("utf-8")
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out == (
            f"wrote: {body} from {item}'s {names} and records\n"
            f"matches: {body} is {names} above `{PR.HEADING}` and the records' "
            "text below it\n"
        )

    @pytest.mark.parametrize(
        "translations, said",
        [
            (
                {},
                "`Commit and pull request language` reads `Korean` and `Record "
                "language` reads `English`, and no `pr.<lang>.md` stands beside "
                "`pr.md`; the orchestrator writes it once `inspection.md` reads `cleared`",
            ),
            (
                {"pr.ko.md": TRANSLATION, "pr.ja.md": "A rendering.\n"},
                "holds 2 files matching `pr.*.md`, `pr.ja.md` and `pr.ko.md`, and "
                "one body has one translation",
            ),
        ],
        ids=["none", "two"],
    )
    @pytest.mark.parametrize("check", [False, True], ids=["write", "check"])
    def test_refuses_rows_that_differ_without_one_translation(
        self, tmp_path, capsys, translations, said, check
    ):
        """#1453, *Scope* item 3, the scenarios *A missing translation is
        refused* and *Two translations are refused*. Where the keys name
        different languages and the work item holds no `pr.*.md`, or more
        than one, either form exits 1 on one `refused:` line on the work
        item's directory, naming the two keys, or the count and the files,
        and leaves the body file as it stood. Seen red against `pr_body.py`
        as the merged base left it, where both forms exited 0."""
        item = item_of(tmp_path, RECORDS, rows=DIFFERING, translations=translations)
        body = tmp_path / "pr-body.md"
        body.write_bytes((OWN + EXPECTED).encode("utf-8"))
        capsys.readouterr()
        argv = [str(item), "--body", str(body)] + (["--check"] if check else [])
        assert PR.main(argv) == 1
        assert capsys.readouterr().out == f"refused: agentory/threads/{NAME}: {said}\n"
        assert body.read_bytes() == (OWN + EXPECTED).encode("utf-8")

    @pytest.mark.parametrize(
        "first, said",
        [
            (
                OWN,
                f"refused: pr-body.md:1: lacks `{TRANSLATION}`, which pr.ko.md gives\n",
            ),
            (
                TRANSLATION.replace("쓴다", "썼다") + "\n" + OWN,
                f"refused: pr-body.md:1: reads `{TRANSLATION.replace('쓴다', '썼다')}`; "
                f"pr.ko.md gives `{TRANSLATION}`\n",
            ),
            (
                "A line of its own.\n" + TRANSLATION + "\n" + OWN,
                "refused: pr-body.md:1: reads `A line of its own.`, which "
                "pr.ko.md and pr.md do not give\n",
            ),
        ],
        ids=["the translation left out", "a line of it changed", "a line added"],
    )
    def test_refuses_a_first_part_that_is_not_the_translation_then_pr_md(
        self, tmp_path, capsys, first, said
    ):
        """#1453, *Scope* item 3, the scenario *A body without the translation
        fails the check*. Where the keys differ, `--check` compares the whole
        first part, `pr.ko.md` and then `pr.md`, line by line: a body whose
        first part is `pr.md` alone, and one whose line of the translation
        was changed, exit 1 at the body's first line, naming the file that
        gives the line, and a line of the body's own is named with both
        files, neither of which gives it. Seen red against `pr_body.py` as
        the merged base left it, where the first exited 0 and the other two
        named `pr.md` alone."""
        item = item_of(
            tmp_path, RECORDS, rows=DIFFERING, translations={"pr.ko.md": TRANSLATION}
        )
        body = tmp_path / "pr-body.md"
        body.write_bytes((first + EXPECTED).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        assert capsys.readouterr().out == said

    def test_refuses_an_edited_copy_naming_both_lines(self, tmp_path, capsys):
        """S9, the class of #857's withheld item 5, a changelog fact restated
        wrongly: one sentence of the copied changelog changed is refused at
        the body's line, counted from the body's first line, `pr.md`'s lines
        above the heading among them, with the record's line it should
        read."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        edited = EXPECTED.replace(
            "`agentic pr-body` writes it", "`agentic pr-body` drafts it"
        )
        body.write_bytes((OWN + edited).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith(f"refused: pr-body.md:{10 + SHIFT}: ")
        assert "`changelog.md:1`" in out
        assert body.read_bytes() == (OWN + edited).encode("utf-8")

    def test_refuses_the_changelog_inside_the_fold_until_written_again(
        self, tmp_path, capsys
    ):
        """S4 of #1478. A body holding the changelog's section inside the
        fold, as 0.37.1 composed it, exits 1 under `--check`, each
        `refused:` line naming the body file and the body's line; once the
        command writes the file again, `--check` exits 0. Seen red against
        `_composed` as 0.37.1 shipped it, where that body matched."""
        item = item_of(tmp_path, RECORDS)
        changed = EXPECTED[
            EXPECTED.index("## What changed") : EXPECTED.index(
                "## What the work removes"
            )
        ]
        fold = EXPECTED[FOLD_AT : EXPECTED.index("## How it was built")]
        frame = EXPECTED[EXPECTED.index("## What the work removes") : PATH_AT]
        drawn = EXPECTED[PATH_AT:FOLD_AT]
        stale = EXPECTED.replace(
            changed + frame + drawn + fold, fold + changed + frame + drawn, 1
        )
        assert stale != EXPECTED
        body = tmp_path / "pr-body.md"
        body.write_bytes((OWN + stale).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        summary = PR.SUMMARY.format(home="agentory", name=NAME)
        assert capsys.readouterr().out == (
            f"refused: pr-body.md:{5 + SHIFT}: reads ``, then `<details>`, then "
            f"`{summary}`, which the records do not give\n"
            f"refused: pr-body.md:{86 + SHIFT}: lacks ``, a fixed line, then `<details>`, a "
            f"fixed line, then `{summary}`, a fixed line\n"
        )
        assert body.read_bytes() == (OWN + stale).encode("utf-8")
        assert PR.main([str(item), "--body", str(body)]) == 0
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    @pytest.mark.parametrize(
        "old, new, said",
        [
            (
                f"## From the records\n\n{MARK_LINE}\n\n",
                "## From the records\n\n",
                f"refused: pr-body.md:5: lacks ``, a fixed line, then "
                f"`{MARK_LINE}`, a fixed line\n",
            ),
            (
                "From `changelog.md`.\n",
                "From `changelog.md`.\nA line.\nAnother line.\n",
                f"refused: pr-body.md:{11 + SHIFT}: reads `A line.`, then `Another line.`, "
                "which the records do not give\n",
            ),
        ],
        ids=["the mark and its blank line taken out", "two lines added"],
    )
    def test_refuses_a_run_of_lines_in_the_copy_naming_every_line_of_it(
        self, repo, tmp_path, monkeypatch, capsys, old, new, said
    ):
        """#1452, *Scope* item 2, and the design's G12. A body of a cleared
        work item written before the inspection lacks the mark and the blank line
        under it, and the comparison aligns the body's blank line with the
        composition's second one, so the run it lacks is the blank line and
        the mark. The check exits 1 on one `refused:` line naming every line
        of the run, the mark among them, at the body's line; a run of lines
        added is named the same way. Seen red against the comparison that
        named the run's first line alone, which named the blank line and not
        the mark."""
        item = cleared_item(repo)
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_bytes().decode("utf-8")
        assert old in text
        body.write_bytes(text.replace(old, new, 1).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        assert capsys.readouterr().out == said

    def test_refuses_naming_no_machine_path(self, tmp_path, capsys):
        """The inspector copies the first `refused:` line into a committed
        `inspection.md`, so the line names the body file by its name and a
        record by its path under the `agentory/` root, whatever absolute paths
        the command was given."""
        item = item_of(
            tmp_path,
            {
                **RECORDS,
                "trail/rounds/round-1.md": ROUND_1.replace(
                    "verdict: fixed 2222222", "verdict: done"
                ),
            },
        )
        body = tmp_path / "pr-body.md"
        body.write_bytes((OWN + EXPECTED).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith(
            f"refused: agentory/threads/{NAME}/trail/rounds/round-1.md:20: "
        )
        assert str(tmp_path) not in out

    def test_refuses_and_writes_nothing(self, tmp_path, capsys):
        """S6's refused record exits 1 on a `refused:` line and leaves the
        body file as it stood."""
        records = {
            **RECORDS,
            "trail/rounds/round-1.md": ROUND_1.replace(
                "verdict: fixed 2222222", "verdict: done"
            ),
        }
        item = item_of(tmp_path, records)
        body = tmp_path / "pr-body.md"
        text = OWN + EXPECTED
        body.write_bytes(text.encode("utf-8"))
        assert PR.main([str(item), "--body", str(body)]) == 1
        assert capsys.readouterr().out.startswith("refused: ")
        assert body.read_bytes() == text.encode("utf-8")

    def test_refuses_a_first_part_and_changelog_past_the_limit(
        self, tmp_path, monkeypatch, capsys
    ):
        """S5 of #1559. Where the first part, here `pr.ko.md` and `pr.md`,
        and `changelog.md`, none of which folds, pass GitHub's limit
        together, both forms exit 1 on one `refused:` line on the work
        item's directory naming the body's length with every section that a
        fold shortens folded, the inspection mark's room counted and said to be,
        the limit, and each of the three files with its length; the body
        file is left as it stood. The length is
        `LENGTH` with `pr.ko.md`'s text and the line end `read_own` gives it.
        Seen red against `main` as 0.38.2 shipped it, which exited 0 and
        wrote the body."""
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        own = OWN + "p" * 40000 + "\n"
        changelog = CHANGELOG + "- " + "c" * 30000 + "\n"
        item = item_of(
            tmp_path,
            {**RECORDS, "changelog.md": changelog},
            own=own,
            rows=DIFFERING,
            translations={"pr.ko.md": TRANSLATION},
        )
        body = tmp_path / "pr-body.md"
        body.write_bytes(b"as it stood\n")
        translation = units(TRANSLATION) + 1
        said = (
            f"refused: agentory/threads/{NAME}: the body, counted with room for the "
            "inspection mark's line whether or not it is written, would be "
            f"{LENGTH + translation:,} characters with every section after "
            "`## What changed` folded that a fold shortens, past GitHub's "
            f"65,536; `pr.ko.md` holds {translation:,}, `pr.md` holds "
            f"{units(own):,}, `## Quoted from the records` holds "
            f"{quoted_length():,} and `changelog.md` holds {units(changelog):,}, "
            "so one of them is shortened before `agentic pr-body` runs again\n"
        )
        for extra in ([], ["--check"]):
            assert PR.main([str(item), "--body", str(body), *extra]) == 1
            assert capsys.readouterr().out == said
        assert body.read_bytes() == b"as it stood\n"

    def test_names_the_folded_sections_when_writing_and_checking(
        self, tmp_path, capsys
    ):
        """S6 of #1559. The command that writes a folded body says on one
        line which sections it folded, after the mark key's sentence and
        `; `, `--check` on that body exits 0 and says the same, and a body
        with the folded section's text copied back in place of its fixed
        line is refused at that line."""
        item = item_of(
            tmp_path,
            {**RECORDS, "gaps.md": long_gaps(700)},
            rows=[*LANGUAGES, ("Pull request inspection mark", "Yes")],
        )
        body = tmp_path / "pr-body.md"
        note = (
            f"agentic pr-body: {NOT_YES.format(value='Yes')}; {FOLDED_NOT_VERIFIED}\n"
        )
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert capsys.readouterr().out == (
            f"{note}wrote: {body} from {item}'s `pr.md` and records\n"
        )
        written = body.read_bytes().decode("utf-8")
        assert units(written) <= LIMIT, units(written)
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out == (
            f"{note}matches: {body} is `pr.md` above `{PR.HEADING}` and the "
            "records' text below it\n"
        )
        folded = FOLDED.format(path="gaps.md")
        line = written.split("\n").index(folded) + 1
        body.write_bytes(
            written.replace(
                folded, "From `gaps.md`.\n\n" + GAPS.split("\n")[6], 1
            ).encode("utf-8")
        )
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith(f"refused: pr-body.md:{line}: reads `From `gaps.md`.`")

    def test_refuses_a_body_without_the_two_frame_sections_until_written_again(
        self, tmp_path, capsys
    ):
        """S7 of #1743. A body as 0.47.0 wrote it, without the two frame
        sections, exits 1 under `--check`, naming at the body's line each
        line it lacks, the section's heading among them; once the command
        writes the file again, `--check` exits 0. Seen red against `compose`
        as 0.47.0 shipped it, where that body matched."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        written = body.read_bytes().decode("utf-8")
        frame = written[
            written.index("## What the work removes") : written.index(PR.FOLD)
        ]
        stale = written.replace(frame, "", 1)
        assert stale != written
        body.write_bytes(stale.encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith(
            f"refused: pr-body.md:{12 + SHIFT}: lacks ``, a fixed line, then "
            "`## What the work removes`, a fixed line, then ``, a fixed line"
        )
        assert "`## Operational impact`" in out
        assert PR.main([str(item), "--body", str(body)]) == 0
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    def test_composes_a_pr_md_of_the_earlier_rule_that_quotes_a_frame_sentence(
        self, tmp_path, capsys
    ):
        """S8 of #1743. A `pr.md` committed before the first round that quotes
        a sentence of `frame/design.md`, as the earlier rule had it, composes
        and is checked as before, and the sentence then stands in the body
        twice, once in the quote and once in the copy. Seen red against
        `compose` as 0.47.0 shipped it, where the sentence stood once. The
        case holds the two together and does not hold the quote check, which
        the earlier rule's cases above it do."""
        own = OWN + (
            '\n- "Nothing else goes." (`frame/design.md`, *Removes*)\n'
            '- "The writer." (`frame/design.md`, *Scope*)\n'
        )
        item = item_of(tmp_path, RECORDS, own=own)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_bytes().decode("utf-8")
        assert text.count("Nothing else goes.") == 2
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    def test_writes_each_committed_screenshots_link_and_refuses_a_body_without_it(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1, S2, S3 through the command, in a repository with two
        screenshots committed. The body holds the section with one link for
        each file at the commit that added it, `--check` of it exits 0; the
        body with the section's lines taken out is refused at each file, by
        its path, and a file taken again and committed is refused by the line
        that names the old commit, naming that file only. Seen red with the
        links left out of `compared`, where both bodies passed."""
        item = cleared_item(repo, verdict=None)
        home = f"agentory/threads/{NAME}/screenshots"
        write(repo, f"{home}/one.png", "one\n")
        write(repo, f"{home}/sub/two words.png", "two\n")
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the shots")
        added = git_in(repo, "rev-parse", "HEAD")
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert capsys.readouterr().out == (
            f"wrote: {body} from {item}'s `pr.md` and records and the "
            "screenshots git carries\n"
        )
        written = body.read_bytes().decode("utf-8")
        one = f"- ![one.png](../blob/{added}/{home}/one.png?raw=true)"
        two = (
            f"- ![sub/two%20words.png](../blob/{added}/{home}/"
            f"sub/two%20words.png?raw=true)"
        )
        assert [one, two] == [
            line for line in written.split("\n") if line.startswith("- ![")
        ]
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out == (
            f"matches: {body} is `pr.md` above `{PR.HEADING}` and the records' "
            "text and the screenshots' links below it\n"
        )
        bare = written.replace(one + "\n", "").replace(two + "\n", "")
        body.write_bytes(bare.encode("utf-8"))
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert f"the link of `{home}/one.png`" in out
        assert f"the link of `{home}/sub/two words.png`" in out
        write(repo, f"{home}/one.png", "one again\n")
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "a retake")
        retaken = git_in(repo, "rev-parse", "HEAD")
        body.write_bytes(written.encode("utf-8"))
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert f"reads `{one}`; git gives `- ![one.png](../blob/{retaken}/" in out
        assert f"the link of `{home}/one.png`" in out
        assert "two words" not in out

    def test_names_a_local_mode_work_items_screenshots_it_cannot_link(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S8. A work item under the common git directory holding a
        `screenshots/` on disk: the body holds no section, one `agentic
        pr-body:` line says git does not list HEAD there, and the exit code
        is the one it gives without the files. `--check` says the same and
        exits 0. Seen red with the sentence left out of the notes, where the
        line was absent."""
        home = mark_root(repo / ".git" / "agentory")
        write(home, "config.json", config_json(*LANGUAGES))
        item = home / "threads" / NAME
        for rel, text in RECORDS.items():
            write(item, rel, text)
        (item / "pr.md").write_bytes(OWN.encode("utf-8"))
        write(item, "screenshots/a.png", "x\n")
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        said = (
            "agentic pr-body: git does not list HEAD in the checkout this reads "
            "for the work item's `screenshots/`, so the body links none of its files\n"
        )
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert capsys.readouterr().out == (
            f"{said}wrote: {body} from {item}'s `pr.md` and records\n"
        )
        assert body.read_bytes() == (OWN + EXPECTED).encode("utf-8")
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out == (
            f"{said}matches: {body} is `pr.md` above `{PR.HEADING}` and the "
            "records' text below it\n"
        )

    def test_accepts_a_body_with_the_path_section_written_and_checked(
        self, tmp_path, capsys
    ):
        """S14 through the command: the body it writes for a work item with
        rounds holds the section, and `--check` of it exits 0."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        assert EXPECTED[PATH_AT:FOLD_AT] in body.read_text(encoding="utf-8")
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0

    def test_accepts_a_body_whose_records_hold_characters_that_break_a_block(
        self, tmp_path, capsys
    ):
        """S2 of #1842, S2, S8, H3: a finding's heading that holds a quote, a
        bracket, a brace, a pipe and backticks, and a change of the frame
        that names a heading holding a `details` tag and a closing keyword,
        stand in no node of the section's flowchart: the body `agentic
        pr-body` writes keeps one fenced block in the section and none of
        those characters inside its nodes, the list under it holds the
        round's count of findings and no word of the finding's heading, and
        the frame's heading in a code span, so nothing is refused, the
        commit's subject, which holds three backticks, a tag and a keyword
        too, stands nowhere in the section (#1852), and `--check` of it exits
        0."""
        heading = 'The "q" [b] {c} d|e `f` breaks'
        subject = "docs: fold ``` <details> Closes #12"
        records = {
            **RECORDS,
            "trail/rounds/round-1.md": ROUND_1.replace(
                "The writer drops the last line", heading
            ),
        }
        item = history_item(tmp_path, records)
        fold = "## Fold <details> closes #3"
        write(item, "frame/design.md", DESIGN + f"\n{fold}\n\nfolded\n")
        git_in(tmp_path, "commit", "-qam", subject)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        lines = text[text.index("```mermaid") :].split("\n")
        block = lines[1 : lines.index("```")]
        nodes = [line for line in block if re.match(r'\s+n\d+\["', line)]
        assert [line for line in nodes if "frame changed" in line], nodes
        for line in nodes:
            inside = line[line.index('["') + 2 : line.rindex('"]')]
            for char in '"[]{}|`<>':
                assert char not in inside, (char, line)
        assert "Closes #12" not in "\n".join(block)
        assert "<details>" not in "\n".join(block)
        section = text[text.index("```mermaid") : text.index("</details>")]
        assert "  - 1 must\n" in section and heading not in section, section
        assert f"  - `frame/design.md`: `{fold[3:]}`\n" in section, section
        assert "docs: fold" not in section
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0, (
            capsys.readouterr().out
        )

    def test_accepts_the_questions_the_history_places_in_the_section(
        self, tmp_path, capsys
    ):
        """S14 of #1842, H4, S3: for a work item whose history is its own,
        the body `agentic pr-body` writes holds each question at the step the
        history places it, its node holding its label alone and the edge
        that leaves it no label, the list under the flowchart holding its
        summary and the option its `Status` names in bold, the open one's
        `open`, and no word of its `Question` cell, and none of the lines
        that stand after `agentic path`'s list; `--check` of it exits 0."""
        item = history_item(tmp_path)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        block = text[text.index("```mermaid") : text.index("</details>")]
        assert '    n2["2 question Q1"]' in block, block
        assert "    n2 --> n3" in block, block
        assert '    n3["3 question Q2"]' in block, block
        listed = block[block.index("```\n\n") :]
        assert "- 2 question Q1\n  - Part first: open\n" in listed
        assert "- 3 question Q2\n  - Heading: **(a)**\n" in listed, listed
        assert "Which part first" not in listed and "answered" not in listed, listed
        assert block.index("question Q2") < block.index("phase 1"), block
        assert PR.RUN_PATH.QUESTIONS_LINE not in text
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0, (
            capsys.readouterr().out
        )

    def test_refuses_a_body_written_before_a_question_was_answered(
        self, tmp_path, capsys
    ):
        """S15 of #1842: a body written while Q1 was open is refused once a
        commit answers it, naming the body's line and the line the records
        and the history now give, in the section, before the copied row of
        `frame/questions.md` it also names. Seen red against `run_path.py`
        as phase 1 of #1842 left it, which drew no question in the section:
        `--check` exited 1 naming only the copied row, and no line
        `agentic path` draws."""
        item = history_item(tmp_path)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        write(
            item,
            "frame/questions.md",
            QUESTIONS.replace(
                "| (a) | open |",
                "| (a) | answered 2026-12-04 by the owner: **(a)** |",
            ),
        )
        git_in(tmp_path, "commit", "-qam", "docs: answer Q1")
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith("refused: pr-body.md:"), out
        assert "a line `agentic path` draws from the records" in out, out

    @pytest.mark.parametrize(
        "rel, old, new, said",
        [
            (
                "frame/design.md",
                "# Design: 1799000000-a-body",
                "# Design: the writer, which closes #44",
                "holds a closing keyword before #44",
            ),
            (
                "frame/plan.md",
                "| 1 | the reader |",
                "| 1 | ~~~ the reader |",
                "opens a fence",
            ),
            (
                "frame/plan.md",
                "`skills/commit-pr-convention/SKILL.md` *Commit messages* |\n",
                "`skills/commit-pr-convention/SKILL.md` *Commit messages* |\n| d | <!-- a judgment | g | a |\n",
                "begins with a `<!--`",
            ),
            (
                "frame/plan.md",
                "| 2 | the writer |",
                "| 2 | the writer <details> |",
                "holds `<details>`",
            ),
            (
                "frame/questions.md",
                "| Q1 | Part first |",
                "| Q1 | Part first, which closes #44 |",
                "holds a closing keyword before #44",
            ),
        ],
        ids=[
            "a title's keyword",
            "a fence",
            "a judgment's comment",
            "a tag",
            "a summary's keyword",
        ],
    )
    def test_refuses_a_line_of_the_list_a_copied_line_is_refused_for(
        self, tmp_path, capsys, rel, old, new, said
    ):
        """S8, H4: a design's title holding a closing keyword, a phase's
        `Delivers` cell that would open a fence or holds a `details` tag,
        a question's summary that holds a closing keyword, and a judgment's
        cell that opens a comment it does not close, each copied into a line
        of the section's list as Markdown, stop
        `agentic pr-body`: it exits 1, writes nothing, and names the record
        the text was copied from by its path, with what GitHub would read
        in the line. Seen red against `pr_body.py` and `run_path.py` as
        `6079831d2` holds them, which wrote the body."""
        records = {**RECORDS, rel: RECORDS[rel].replace(old, new)}
        assert records[rel] != RECORDS[rel]
        item = history_item(tmp_path, records)
        body = tmp_path / "pr-body.md"
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body)]) == 1
        out = capsys.readouterr().out
        where = f"refused: agentory/threads/{NAME}/{rel}: gives a line of the list"
        found = [line for line in out.split("\n") if line.startswith(where)]
        assert found and said in found[0], out
        assert not body.exists()

    @pytest.mark.parametrize("how", ["edited", "listed", "missing", "stale"])
    def test_refuses_a_body_whose_drawing_differs_from_the_records(
        self, tmp_path, capsys, how
    ):
        """S15 of #1842, S9: a line of the flowchart and a line of the list
        under it edited by hand, a body that lacks the section, and a body
        written before a close block was appended, are each exit 1 naming
        the body's line and a line of the drawing the composition gives
        there. Seen red with the section absent from `compared`, where the
        edited and the missing body no longer named a line of the drawing
        the composition gives."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        if how == "edited":
            text = EXPECTED.replace('d6 -->|"no"| e6', 'd6 -->|"yes"| e6')
        elif how == "listed":
            text = EXPECTED.replace("  - fixed 1\n", "  - rejected 1\n")
        elif how == "missing":
            text = EXPECTED.replace(EXPECTED[PATH_AT:FOLD_AT], "")
        else:
            (item / "trail" / "rounds" / "round-2.md").unlink()
            assert PR.main([str(item), "--body", str(body)]) == 0
            text = body.read_bytes().decode("utf-8")[len(OWN) :]
            write(item, "trail/rounds/round-2.md", ROUND_2)
        body.write_bytes((OWN + text).encode("utf-8"))
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.startswith("refused: pr-body.md:"), out
        if how == "missing":
            assert "the whole section `## Path of the work item`" in out, out
        else:
            assert "a line `agentic path` draws from the records" in out, out
        if how == "edited":
            assert 'the records give `    d6 -->|"no"| e6`, a line' in out, out
        if how == "listed":
            assert "the records give `  - fixed 1`, a line" in out, out

    def test_names_a_wholly_missing_section_by_its_heading_and_no_drawn_line(
        self, tmp_path, capsys
    ):
        """S1 of #1841: a body that lacks the whole path section is refused
        in one line, at the body's line where the section belongs, naming
        the section by its heading and none of the lines `agentic path`
        draws. Seen red against `_check` as 0.51.0 shipped it, where the
        line named each of the section's lines."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        text = OWN + EXPECTED.replace(EXPECTED[PATH_AT:FOLD_AT], "")
        body.write_bytes(text.encode("utf-8"))
        # The blank line above the fold, where the composition puts the
        # blank line and the section it opens.
        where = text[: text.index("\n<details>\n<summary>Copied")].count("\n") + 1
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        out = capsys.readouterr().out
        assert out.count("\n") == 1, out
        assert out.startswith(f"refused: pr-body.md:{where}: lacks "), out
        assert "the whole section `## Path of the work item`" in out, out
        assert "draws from the records" not in out, out
        assert "flowchart" not in out, out

    def test_accepts_the_same_drawing_after_the_gate_the_inspection_and_a_merge(
        self, repo
    ):
        """S16 in S7's form: commits that touch only `trail/gate.md` or
        `inspection.md`, and a merge of the base into the branch, leave the
        section as it was line for line. The records name commits their
        history does not hold, so the section places no question, judgment
        or change of the frame; `tests/skills/test_run_path.py` *Test_section*
        holds S16 for a section whose rows the history places."""
        item = cleared_item(repo, verdict=None)
        before = PR.RUN_PATH.section(str(item))
        assert before
        write(
            item,
            "trail/gate.md",
            GATE + "\n```iadd\nrun: 5555555 against 4444444\n```\n",
        )
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the broad run")
        sha = git_in(repo, "rev-parse", "HEAD")
        write(
            item,
            "inspection.md",
            f"# Inspection: {NAME}\n\n```iadd\ntarget: {sha} against feature/x\n"
            f"{CLEARED}\n```\n",
        )
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the inspection")
        assert PR.RUN_PATH.section(str(item)) == before
        branch = git_in(repo, "branch", "--show-current")
        git_in(repo, "checkout", "-q", "-b", "the-base", "HEAD~2")
        write(repo, "base.txt", "the base moved\n")
        git_in(repo, "add", "-A")
        git_in(repo, "commit", "-qm", "the base moves")
        git_in(repo, "checkout", "-q", branch)
        git_in(repo, "merge", "-q", "--no-edit", "the-base")
        assert PR.RUN_PATH.section(str(item)) == before

    def test_refuses_a_round_record_its_reader_refuses_with_no_section(
        self, tmp_path, capsys
    ):
        """S19: a round record `chain_check.py#round_read` refuses is refused
        by `agentic pr-body` as before, at its line, and nothing is written."""
        records = {
            **RECORDS,
            "trail/rounds/round-1.md": ROUND_1.replace(
                "verdict: fixed 2222222", "verdict: done"
            ),
        }
        item = item_of(tmp_path, records)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 1
        out = capsys.readouterr().out
        assert "/trail/rounds/round-1.md:20: " in out, out
        assert "Path of the work item" not in out
        assert not body.exists()

    def test_refuses_an_item_that_is_not_a_directory_at_exit_2(self, tmp_path):
        body = tmp_path / "pr-body.md"
        assert PR.main([str(tmp_path / "absent"), "--body", str(body)]) == 2
        assert not body.exists()

    def test_accepts_every_line_after_the_title_in_a_section_of_its_own(
        self, tmp_path, capsys
    ):
        """S6: the body of a work item whose `user-flow.md` is the template,
        filled, holds the heading, the fixed line naming the file, and each
        line of the file after its title, after the path's section and
        before the fold; the title is no line of it; `--check` of the body
        exits 0 and refuses a changed line of the section, naming it. Seen
        red with the section's `_flow` returning no block."""
        flow = filled_flow()
        item = item_of(tmp_path, {**RECORDS, "user-flow.md": flow})
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        after = flow.split("\n", 1)[1].strip("\n")
        section = f"{PR.FLOW_HEADING}\n\n{PR.FLOW_FROM}\n\n{after}\n\n"
        assert section in text
        assert text.index(PR.PATH_HEADING) < text.index(section)
        assert text.index(section) < text.index("<details>\n<summary>Copied")
        assert flow.split("\n", 1)[0] not in text
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        body.write_text(text.replace("A reviewer reads it", "A person"), "utf-8")
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 1
        assert "user-flow.md:5" in capsys.readouterr().out

    def test_accepts_a_work_item_with_no_flow_as_a_body_with_no_section(self, tmp_path):
        """S6: with no `user-flow.md` the body holds neither the heading nor
        a line naming the file's absence."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 0
        text = body.read_text(encoding="utf-8")
        assert PR.FLOW_HEADING not in text and "user-flow.md" not in text

    @pytest.mark.parametrize(
        "line, cause",
        [
            ("```mermaid\nflowchart TD\n", UNCLOSED),
            ("Closes #5\n", "closing keyword"),
            (PR.HEADING + "\n", "the line the body's two parts split at"),
        ],
        ids=["an unclosed fence", "a closing keyword", "the heading line"],
    )
    def test_refuses_a_line_that_would_break_the_body_at_its_line_of_the_file(
        self, tmp_path, capsys, line, cause
    ):
        """S7: a copied line that opens a fence no line closes, holds an
        issue-closing keyword outside a fence, or equals the body's fixed
        heading line is refused at its line of `user-flow.md` by the write
        form and by `--records`, and the write form writes no body file.
        Seen red with the section's lines given no source."""
        flow = filled_flow() + "\n" + line
        item = item_of(tmp_path, {**RECORDS, "user-flow.md": flow})
        at = flow.count("\n", 0, flow.rindex(line.splitlines()[0])) + 1
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body)]) == 1
        out = capsys.readouterr().out
        assert f"user-flow.md:{at}: " in out and cause in out, out
        assert not body.exists()
        assert PR.main([str(item), "--records"]) == 1
        assert f"user-flow.md:{at}: " in capsys.readouterr().out


# #1960: the home directory the cases below stand in for, which stands for
# `/Users/` followed by a login name, and a record's line naming it. On Windows
# it is spelt with a drive, since `ntpath.isabs` reads a path with no drive as
# relative from Python 3.13 on, and `expanduser("~")` there gives `USERPROFILE`
# as it stands.
HOME_DIR = "C:/Users/x/home" if os.name == "nt" else "/Users/x/home"
LEAK = f"git -C {HOME_DIR}/repo status\n"


def at_home(monkeypatch, path=HOME_DIR):
    """The home directory every platform's `expanduser("~")` reads, PATH."""
    monkeypatch.setenv("HOME", path)
    monkeypatch.setenv("USERPROFILE", path)


class Test__leaks:
    """#1960. `--records` and the write form refuse a line of a file under the
    work item's directory that names this machine's home directory or the
    path of a worktree of the repository, and `--check` reads neither."""

    @pytest.mark.parametrize("form", ["write", "records"])
    @pytest.mark.parametrize(
        "rel",
        [
            "inspection.md",
            "trail/phases/phase-1.md",
            "trail/rounds/round-2.md",
            "trail/gate.md",
            "routing.md",
            "frame/keep-1.txt",
            "pr.md",
        ],
    )
    def test_refuses_the_line_naming_the_home_directory(
        self, tmp_path, monkeypatch, capsys, form, rel
    ):
        """The leak of #1957, and the rows *A record written before the gate*
        and *The refusal names no path*. A record of the work item, the
        closing ones and the orchestrator's `pr.md` among them, whose line 3
        names the home directory is refused by both forms at that line, the
        line holds a reason and no path, and the write form writes no body
        file. Seen red with `agentic red` against the code before the
        reading."""
        at_home(monkeypatch)
        records, own = {**RECORDS}, OWN
        if rel == "pr.md":
            own = OWN + LEAK
            at = len(own.splitlines())
        else:
            text = records.get(rel, f"# {rel}\n\n")
            records[rel] = text + LEAK
            at = len(records[rel].splitlines())
        item = item_of(tmp_path, records, own=own)
        body = tmp_path / "pr-body.md"
        argv = [str(item), "--records"]
        if form == "write":
            argv = [str(item), "--body", str(body)]
        capsys.readouterr()
        assert PR.main(argv) == 1
        out = capsys.readouterr().out
        assert out.startswith(
            f"refused: agentory/threads/{NAME}/{rel}:{at}: names this machine's "
            "home directory; "
        ), out
        assert HOME_DIR not in out and str(tmp_path) not in out, out
        assert not body.exists()

    def test_refuses_the_path_of_a_worktree_outside_the_home_directory(
        self, tmp_path, monkeypatch, capsys
    ):
        """The row *A worktree outside the home directory*. The path of the
        repository's worktree, which stands in the test's temporary directory
        and not under the home directory, and the path of a linked one are
        each refused by both forms, and the line says a worktree and prints
        neither path."""
        at_home(monkeypatch)
        item = item_of(tmp_path / "main", RECORDS)
        main = tmp_path / "main"
        git_in(main, "config", "user.email", "t@t.example")
        git_in(main, "config", "user.name", "t")
        git_in(main, "add", "-A")
        git_in(main, "commit", "-qm", "the records")
        linked = tmp_path / "linked"
        git_in(main, "worktree", "add", "-q", "-b", "other", str(linked))
        for tree in (main, linked):
            shown = os.path.realpath(str(tree))
            write(item, "inspection.md", f"# Inspection\n\ngit -C {shown} log\n")
            for argv in (
                [str(item), "--records"],
                [str(item), "--body", str(tmp_path / "b.md")],
            ):
                capsys.readouterr()
                assert PR.main(argv) == 1
                out = capsys.readouterr().out
                assert out.startswith(
                    f"refused: agentory/threads/{NAME}/inspection.md:3: names "
                    "the path of a worktree of this repository; "
                ), out
                assert str(tmp_path) not in out, out
        assert not (tmp_path / "b.md").exists()

    def test_says_a_line_naming_both_and_joins_the_other_refusals(
        self, tmp_path, monkeypatch, capsys
    ):
        """A line that names the home directory and a worktree says both,
        and the refusal stands beside the refusal of a record the writer
        refuses for another cause, the other first, in the write form."""
        at_home(monkeypatch)
        main = tmp_path / "main"
        shown = os.path.realpath(str(main))
        records = {k: v for k, v in RECORDS.items() if k != "frame/plan.md"}
        item = item_of(main, records)
        write(item, "inspection.md", f"# I\n\ncp {shown}/f {HOME_DIR}/f\n")
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(tmp_path / "b.md")]) == 1
        lines = capsys.readouterr().out.splitlines()
        assert len(lines) == 2, lines
        assert lines[0].startswith("refused: agentory/threads/"), lines
        assert "frame/plan.md" in lines[0], lines
        assert lines[1].startswith(
            f"refused: agentory/threads/{NAME}/inspection.md:3: names this "
            "machine's home directory and the path of a worktree of this "
            "repository; "
        ), lines

    def test_accepts_another_machines_path_and_a_neighbour(
        self, tmp_path, monkeypatch, capsys
    ):
        """The rows *Another machine's path* and *A neighbour of the home
        directory*, through the command: `/Users/x/other/`, `/home/someone/`
        and `/Users/x/homer/` are refused by neither form."""
        at_home(monkeypatch)
        item = item_of(tmp_path, RECORDS)
        write(
            item,
            "inspection.md",
            "# I\n\n/Users/x/other/f /home/someone/f /Users/x/homer/f\n",
        )
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 0
        assert PR.main([str(item), "--body", str(tmp_path / "b.md")]) == 0

    def test_does_not_read_the_body_check(self, tmp_path, monkeypatch, capsys):
        """The row *The body check and the pull request*: a body written
        where no record named the home directory is matched by `--check`
        after a record names it, and the check says nothing of it."""
        item = item_of(tmp_path, RECORDS)
        body = tmp_path / "pr-body.md"
        at_home(monkeypatch, "/Users/x/other")
        assert PR.main([str(item), "--body", str(body)]) == 0
        write(item, "inspection.md", f"# I\n\n{LEAK}")
        at_home(monkeypatch)
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 1
        capsys.readouterr()
        assert PR.main([str(item), "--body", str(body), "--check"]) == 0
        assert capsys.readouterr().out.startswith("matches: ")

    def test_refuses_a_record_an_earlier_release_committed_and_a_rewrite_repairs(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """The row *A record committed by an older build*, and *Local mode*.
        A work item under the common git directory whose record was
        committed earlier with a line naming the home directory is refused at
        its next run, from the working directory's checkout, and a rewrite of
        that line repairs it."""
        at_home(monkeypatch)
        home = mark_root(repo / ".git" / "agentory")
        write(home, "config.json", config_json(*LANGUAGES))
        item = home / "threads" / NAME
        for rel, text in RECORDS.items():
            write(item, rel, text)
        (item / "pr.md").write_bytes(OWN.encode("utf-8"))
        write(item, "inspection.md", f"# I\n\n{LEAK}")
        monkeypatch.chdir(repo)
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 1
        assert "inspection.md:3: names this machine's home directory" in (
            capsys.readouterr().out
        )
        write(item, "inspection.md", "# I\n\ngit -C <root>/repo status\n")
        assert PR.main([str(item), "--records"]) == 0

    def test_reads_the_worktrees_of_the_working_directorys_clone_in_local_mode(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """The row *Local mode*: a work item under the common git directory
        has both forms read the worktrees of the clone the working directory
        stands in, so a line naming the clone's path is refused by each, and
        the path is printed by neither."""
        at_home(monkeypatch)
        home = mark_root(repo / ".git" / "agentory")
        write(home, "config.json", config_json(*LANGUAGES))
        item = home / "threads" / NAME
        for rel, text in RECORDS.items():
            write(item, rel, text)
        (item / "pr.md").write_bytes(OWN.encode("utf-8"))
        shown = os.path.realpath(str(repo))
        write(item, "inspection.md", f"# I\n\ngit -C {shown} log\n")
        monkeypatch.chdir(repo)
        for argv in (
            [str(item), "--records"],
            [str(item), "--body", str(tmp_path / "b.md")],
        ):
            capsys.readouterr()
            assert PR.main(argv) == 1
            out = capsys.readouterr().out
            assert (
                "inspection.md:3: names the path of a worktree of this repository"
                in out
            ), out
            assert shown not in out, out
        assert not (tmp_path / "b.md").exists()

    def test_names_a_home_directory_it_does_not_read_and_reads_the_worktrees(
        self, tmp_path, monkeypatch, capsys
    ):
        """The row *A home directory that is not read*: where the home
        directory is the filesystem's root, a line naming `/Users/x/home` is
        not refused, the line opening `agentic pr-body:` names the home
        directory as not read, the exit code is the one the other readings
        give, and a line naming a worktree is still refused.

        git reads no global config here: under a home of `/`, git on Windows
        builds that file's path with two leading slashes and cannot read it
        (#2154)."""
        at_home(monkeypatch, "/")
        monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
        item = item_of(tmp_path, RECORDS)
        write(item, "inspection.md", f"# I\n\n{LEAK}")
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 0
        out = capsys.readouterr().out
        assert out.startswith(f"agentic pr-body: {PR.MACHINE.HOME_UNREAD}\n"), out
        assert PR.main([str(item), "--body", str(tmp_path / "b.md")]) == 0
        assert capsys.readouterr().out.startswith(
            f"agentic pr-body: {PR.MACHINE.HOME_UNREAD}\nwrote: "
        )
        write(item, "inspection.md", f"# I\n\ncd {os.path.realpath(tmp_path)}\n")
        assert PR.main([str(item), "--records"]) == 1

    def test_names_a_worktree_listing_git_does_not_give_and_reads_the_home(
        self, tmp_path, monkeypatch, capsys
    ):
        """The row *No worktree listed*: where git lists no worktree, the
        line opening `agentic pr-body:` says so, the exit code is the one the
        other readings give, and the home directory is still read."""
        at_home(monkeypatch)
        monkeypatch.setattr(PR.MACHINE, "worktrees", lambda cwd, path=None: [])
        item = item_of(tmp_path, RECORDS)
        capsys.readouterr()
        assert PR.main([str(item), "--records"]) == 0
        out = capsys.readouterr().out
        assert out.startswith(f"agentic pr-body: {PR.MACHINE.TREES_UNREAD}\n"), out
        write(item, "inspection.md", f"# I\n\n{LEAK}")
        assert PR.main([str(item), "--records"]) == 1

    def test_reads_only_the_text_it_can_read(self, tmp_path, monkeypatch):
        """A file that is not UTF-8 text and a link are not read, and a file
        in a directory below the work item's is."""
        at_home(monkeypatch)
        item = item_of(tmp_path, RECORDS)
        (item / "screenshots").mkdir()
        (item / "screenshots" / "a.png").write_bytes(b"\xff\xfe" + HOME_DIR.encode())
        write(item, "frame/keep-1.txt", LEAK)
        write(tmp_path, "outside.txt", LEAK)
        symlink_or_skip(tmp_path / "outside.txt", item / "linked.md")
        causes, note = PR._leaks(str(item), str(tmp_path))
        assert [c[:2] for c in causes] == [("frame/keep-1.txt", 1)], causes
        assert note is None


test_census = census_case(TARGET)
