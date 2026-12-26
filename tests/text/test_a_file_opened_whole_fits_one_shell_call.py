"""A supporting file fits what the shell shows, and a rule file is printed alone.

The shell shows `BOUND` bytes of one command's output and saves a longer one to
a file, so a party that prints a longer file through it misses the end (#2155).
`skills/core/SKILL.md` *A document is cut by who opens it and at which step, so
a party opens only what its step needs* makes each supporting file under
`skills/` one a party opens at a step, so this module reads each of them and no
list names them.

A `SKILL.md` that stands beside an `orchestration.md` is the half the
orchestrator opens too. One past the bound holds, in its opening, a table that
says which part is opened at which step, under the header `TABLE`. A part named
in italics in the first column is a heading of the file or the opening of a
bold lead that starts a paragraph. Each `##` section is named, and where a
section is itself past the bound, each `###` section under it and its opening
paragraph are named instead. The text a part opens is at or under the bound.

Not read: a `SKILL.md` with no `orchestration.md` beside it, such as
`skills/settle/SKILL.md`; a file outside `skills/`; and several files printed by
one command. Whether a step names the right part is a reader's to judge.

The core states that one command prints one rule file (#2182).
The openings of `implement`, `code-review`, `settle` and
`skills/implement/orchestration.md` send a session whose context does not hold
the core to it before a supporting file. The cases read the text; no script
reads the commands a party runs.
"""

import os
import re
import subprocess

import pytest
from conftest import ROOT, flattened, load_lib_module, load_module, on_disk, read

# No TARGET: its cases read every file under skills/ and the SKILL.md files beside an orchestration.md.

# Measured on 2026-12-25 under Claude Code 2.1.358 on macOS, with
# `BASH_MAX_OUTPUT_LENGTH` unset: an output of 30,000 bytes was shown and one of
# 30,001 was saved to a file with a preview, and 32,000 bytes of two-byte
# characters were saved too, so the bound counts bytes and not characters.
BOUND = 30_000

TABLE = "| The orchestrator opens | At this step |"

SUPPORTING = re.compile(r"skills/[^/]+/(?!SKILL\.md$)[^/]+\.md")

reader = load_lib_module("lines.py", "agentic_lines_for_the_shell_bound")
headings = load_module(
    os.path.join(ROOT, "skills", "settle", "scripts", "changed_sections.py"),
    "agentic_changed_sections_for_the_shell_bound",
).headings


def files_under_skills():
    """Each file git tracks under `skills/` that stands on disk, as a path
    from the repository's top."""
    listed = subprocess.run(
        ["git", "-C", ROOT, "ls-files", "-z", "--", "skills"],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")
    # A positive sweep: a file the working tree deleted is opened by nobody.
    present, _missing = on_disk(ROOT, [rel for rel in listed.split("\0") if rel])
    return sorted(set(present))


def size_of(root, rel):
    """The bytes of REL as git stores it: `.gitattributes` keeps every text
    file at `eol=lf`, so the checkout holds the same bytes."""
    with open(os.path.join(root, *rel.split("/")), "rb") as handle:
        return len(handle.read())


def too_long(root, paths):
    """One line for each supporting file of PATHS past the bound."""
    return [
        f"`{rel}` holds {size_of(root, rel)} bytes, past the {BOUND} the shell "
        "shows of one command's output; the file is cut at the step that opens "
        "each part"
        for rel in paths
        if SUPPORTING.fullmatch(rel) and size_of(root, rel) > BOUND
    ]


def halves(paths):
    """Each `SKILL.md` of PATHS that stands beside an `orchestration.md`."""
    listed = set(paths)
    return [
        rel
        for rel in paths
        if rel.endswith("/SKILL.md")
        and rel[: -len("SKILL.md")] + "orchestration.md" in listed
    ]


def bytes_of(lines):
    return len("\n".join(lines).encode("utf-8"))


def lead_at(lines, n):
    """The bold lead that opens a paragraph at line N, whitespace collapsed,
    and the paragraph's lines; `(None, [])` where none does."""
    if not lines[n].startswith("**") or (n and lines[n - 1].strip()):
        return None, []
    end = n
    while end < len(lines) and lines[end].strip():
        end += 1
    rest = " ".join(lines[n:end])[2:]
    if "**" not in rest:
        return None, []
    return " ".join(rest.split("**", 1)[0].split()), lines[n:end]


def names(part, lead):
    """PART is LEAD or its opening, ending where a word of the lead ends."""
    return lead == part or (lead.startswith(part) and not lead[len(part)].isalnum())


def parts_of(lines):
    """The parts the table of the opening names, or None where the opening,
    the text before the first `##` heading, holds no table."""
    first = next((n for n, level, _ in headings(lines) if level == 2), len(lines))
    at = next((n for n in range(first) if lines[n].strip() == TABLE), None)
    if at is None:
        return None
    named = []
    for line in lines[at + 2 : first]:
        if not line.startswith("|"):
            break
        named += re.findall(r"\*([^*]+)\*", line.split("|")[1])
    return [" ".join(part.split()) for part in named]


def table_faults(rel, text):
    """One line for each way the `SKILL.md` REL, holding TEXT, leaves a part
    of itself past the bound with no step that opens it."""
    if len(text.encode("utf-8")) <= BOUND:
        return []
    lines = reader.gfm_lines(text)
    parts = parts_of(lines)
    if parts is None:
        return [f"`{rel}` is past {BOUND} bytes and its opening holds no `{TABLE}`"]
    marks = headings(lines)
    live = [flag for _, flag in reader.live_lines(lines)]
    leads = {}
    for n in range(len(lines)):
        lead, paragraph = lead_at(lines, n) if live[n] else (None, [])
        if lead is not None:
            leads[n] = (lead, paragraph)

    def end_of(at, level):
        return next((n for n, lv, _ in marks if n > at and lv <= level), len(lines))

    faults, opened = [], set()
    for part in parts:
        found = [(n, lines[n : end_of(n, lv)]) for n, lv, t in marks if t == part]
        found = found or [(n, p) for n, (lead, p) in leads.items() if names(part, lead)]
        if not found:
            faults.append(
                f"`{rel}` names the part *{part}*, which is no heading of it and "
                "opens no bold lead"
            )
            continue
        at, body = found[0]
        opened.add(at)
        if bytes_of(body) > BOUND:
            faults.append(
                f"`{rel}` names the part *{part}*, which holds {bytes_of(body)} "
                f"bytes, past {BOUND}"
            )
    for at, level, title in marks:
        if level != 2 or at in opened:
            continue
        end = end_of(at, level)
        if bytes_of(lines[at:end]) <= BOUND:
            faults.append(f"`{rel}` names no part for the section *{title}*")
            continue
        below = [(n, t) for n, lv, t in marks if at < n < end and lv == 3]
        if not below:
            faults.append(
                f"`{rel}` holds the section *{title}* past {BOUND} bytes with no "
                "`###` part to name"
            )
        faults += [
            f"`{rel}` names no part for the section *{t}*"
            for n, t in below
            if n not in opened
        ]
        first = next(
            (n for n in range(at + 1, below[0][0] if below else end) if lines[n]),
            None,
        )
        if first is not None and first not in opened:
            faults.append(
                f"`{rel}` names no part for the opening paragraph of *{title}*"
            )
    return faults


def test_each_supporting_file_under_skills_fits_one_shell_call():
    """A1 of #2155."""
    paths = files_under_skills()
    assert any(SUPPORTING.fullmatch(rel) for rel in paths), "no file was read"
    faults = too_long(ROOT, paths)
    assert not faults, "\n".join(faults)


def test_each_skill_past_the_bound_says_which_part_is_opened_when():
    """H5 of #2155."""
    paths = files_under_skills()
    assert halves(paths), "no `SKILL.md` beside an `orchestration.md` was read"
    faults = []
    for rel in halves(paths):
        with open(os.path.join(ROOT, *rel.split("/")), encoding="utf-8") as handle:
            faults += table_faults(rel, handle.read())
    assert not faults, "\n".join(faults)


@pytest.mark.parametrize(
    "text, size",
    [("x" * (BOUND + 1), BOUND + 1), ("\u00e9" * (BOUND // 2 + 1), BOUND + 2)],
    ids=["one-byte characters", "two-byte characters"],
)
def test_a_supporting_file_past_the_bound_is_named_with_its_size(tmp_path, text, size):
    """A2 of #2155."""
    (tmp_path / "skills" / "x").mkdir(parents=True)
    (tmp_path / "skills" / "x" / "long.md").write_bytes(text.encode("utf-8"))
    faults = too_long(str(tmp_path), ["skills/x/long.md"])
    assert len(faults) == 1, faults
    for said in ("skills/x/long.md", str(size), str(BOUND), "cut at the step"):
        assert said in faults[0]


def test_a_file_at_the_bound_and_a_skill_file_are_not_named(tmp_path):
    (tmp_path / "skills" / "x").mkdir(parents=True)
    (tmp_path / "skills" / "x" / "even.md").write_bytes(b"x" * BOUND)
    (tmp_path / "skills" / "x" / "SKILL.md").write_bytes(b"x" * (BOUND + 1))
    assert too_long(str(tmp_path), ["skills/x/SKILL.md", "skills/x/even.md"]) == []


def test_the_skill_read_is_the_one_beside_an_orchestration_file():
    paths = [
        "skills/a/SKILL.md",
        "skills/a/orchestration.md",
        "skills/a/other.md",
        "skills/b/SKILL.md",
        "skills/b/other.md",
    ]
    assert halves(paths) == ["skills/a/SKILL.md"]


ROWS = ["*Short*", "*The lead*", "*1. First*, *2. Second*"]
FILL = "word " * 3_200


def a_skill(rows=ROWS, header=TABLE, extra=""):
    """A `SKILL.md` past the bound: one short section, and one past the bound
    with an opening paragraph and two `###` sections."""
    table = "".join(f"| {row} | then |\n" for row in rows)
    return (
        f"# x\n\n{header}\n|---|---|\n{table}\n"
        f"## Short\n\ntext\n\n"
        f"## Long\n\n**The lead of the section.** {FILL}\n\n"
        f"### 1. First\n\n{FILL}\n\n"
        f"```\n## Not a heading\n```\n\n"
        f"### 2. Second\n\n{FILL}{extra}\n"
    )


def test_a_skill_whose_table_names_each_part_passes():
    assert len(a_skill().encode("utf-8")) > BOUND
    assert table_faults("skills/x/SKILL.md", a_skill()) == []


def test_a_skill_at_or_under_the_bound_owes_no_table():
    assert table_faults("skills/x/SKILL.md", "## A\n\ntext\n") == []


@pytest.mark.parametrize(
    "text, said",
    [
        (a_skill(header="| A | B |"), "holds no"),
        (a_skill(rows=ROWS[1:]), "for the section *Short*"),
        (a_skill(rows=[ROWS[0], ROWS[2]]), "the opening paragraph of *Long*"),
        (
            a_skill(rows=[ROWS[0], ROWS[1], "*1. First*"]),
            "for the section *2. Second*",
        ),
        (a_skill(rows=[*ROWS, "*Long*"]), "the part *Long*, which holds"),
        (a_skill(extra=FILL), "the part *2. Second*, which holds"),
        (a_skill(rows=[*ROWS, "*Gone*"]), "the part *Gone*, which is no heading"),
    ],
    ids=[
        "no table",
        "a section left out",
        "an opening paragraph left out",
        "a part of a long section left out",
        "a named section past the bound",
        "a named part past the bound",
        "a name that is nothing of the file",
    ],
)
def test_a_skill_past_the_bound_is_named_with_the_part(text, said):
    """A3 of #2155."""
    faults = table_faults("skills/x/SKILL.md", text)
    assert any(said in fault for fault in faults), faults
    assert all("skills/x/SKILL.md" in fault for fault in faults)


LEAD = "**One command prints one rule file.**"
CORE = "skills/core/SKILL.md"
HEADED = "text headed *The core*"


def opening(rel):
    """The text of REL before its first `##` heading, frontmatter left out."""
    text = ("\n" + read(*rel.split("/"))).split("\n# ", 1)[1]
    return flattened(text.split("\n## ", 1)[0])


def step_1():
    """Step 1 of the order inside a ticket, as one line."""
    text = read("skills", "implement", "orchestration.md")
    step = text.split("## Orchestrator: the order inside a ticket", 1)[1]
    return flattened(step).split(" 2. ", 1)[0]


def test_the_core_states_each_part_of_the_rule():
    """S1 and H1 of #2182."""
    paragraphs = [
        flattened(p) for p in read(*CORE.split("/")).split("\n\n") if p.startswith(LEAD)
    ]
    assert len(paragraphs) == 1, paragraphs
    for part in (
        "any file whose rules a party follows",
        "a skill's file, a template, a policy document, a convention of the "
        "repository or the user",
        "`cat a b` and `cat a; cat b` each print two",
        f"shows {BOUND:,} bytes of one command's output",
        "saves a longer one to a file, so a joined print loses the rest",
        "or the sections a step names",
        "printed in parts that each fit, to its end",
        "go out in one message",
    ):
        assert part in paragraphs[0], part


@pytest.mark.parametrize(
    "rel, parts",
    [
        (
            "skills/implement/SKILL.md",
            (
                "Where your context does not hold the " + HEADED,
                "your next message is one command that prints "
                "`skills/core/SKILL.md`, and nothing goes out with it",
                "The core says how each other file is opened",
                "read its output before you open one",
            ),
        ),
        (
            "skills/code-review/SKILL.md",
            (
                "If nothing headed *The core* stands in your context",
                "print `skills/core/SKILL.md` now, in a message that holds this "
                "one command alone",
                "Open no other file until you have read its output",
                "the core is what says how a file is opened",
            ),
        ),
        (
            "skills/settle/SKILL.md",
            (
                "A settling session that holds no " + HEADED,
                "first prints `skills/core/SKILL.md`, as the single command of "
                "one message",
                "Only once it has read that output does it open another file",
                "the core states the way each is opened",
            ),
        ),
        (
            "skills/implement/orchestration.md",
            (
                "A session whose context does not hold the " + HEADED,
                "prints `skills/core/SKILL.md` in its next message, with no "
                "other command in it",
                "reads it before it opens a file this one names",
            ),
        ),
    ],
    ids=["implement", "code-review", "settle", "orchestration"],
)
def test_an_opening_sends_a_session_to_the_core_before_a_supporting_file(rel, parts):
    """S6, S8 and H2 of #2182."""
    text = opening(rel)
    for part in parts:
        assert part in text, part
    first = SUPPORTING.search(text.replace(CORE, ""))
    assert first, f"{rel} sends a session to no supporting file"
    assert text.index(CORE) < text.index(first.group()), first.group()


def test_step_1_holds_the_core_before_it_opens_the_start_of_a_run():
    """S6 and H2 of #2182."""
    step = step_1()
    assert step.index(CORE) < step.index("skills/implement/start-of-a-run.md")
    for part in (
        "no output opening `AICD core from`",
        "in a message that holds that one command and nothing else",
        "reads the output before it opens another file",
        "because the core says how each other file is opened",
        "`skills/agent-contract/SKILL.md` once, after it has read the core",
    ):
        assert part in step, part


def test_the_batching_texts_ask_for_one_message_and_no_copy_of_the_rule_is_back():
    """S5, S7 and H3 of #2182."""
    contract = flattened(read("skills", "agent-contract", "SKILL.md"))
    framing = flattened(read("skills", "implement", "framing.md"))
    for text, part in (
        (contract, "Open every file a coordinate names in one message;"),
        (contract, "names is one message that takes every one of them"),
        (framing, "go out in one message of several calls"),
        (framing, "Each message of the reading after that holds about six"),
    ):
        assert part in text, part
    for text in (opening("skills/code-review/SKILL.md"), step_1()):
        assert "in a call of its own" not in text
