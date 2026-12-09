"""Every agent definition has one shape, preloads the core, then the contract,
and names the tools its agent holds.

`frame/design.md` *The shape of a definition* of #957: frontmatter whose `skills:`
list is fixed, one opening paragraph naming the two files it preloads, then
`## Job`, `## Order of work`, `## Never` and `## Rules`, in that order. #1918
(its `frame/design.md` H1) fixed the frontmatter's `tools:` list too: an agent
whose definition names no list holds every tool of the session, each MCP
server's among them, and the list's last entry opens one server to that agent
alone, by the server name `agentic-<name>`. The
opening's words, and whether every definition words it alike, are the
proofer's to read. #1177 made the list `core` then `agent-contract`,
values before rules, so every agent receives `skills/core/SKILL.md` as well.
Every other skill is opened at the step that needs it, by its path, so a
path a definition names has to be a file in the tree.

The checks glob `agents/*.md` rather than naming the five, so a sixth
definition arriving in another shape is red on the day it lands. Every
definition is written in that shape, so the shape case skips none, and its
`skills:` check is what holds each definition to preloading the core and the
contract and nothing else.

#1475 deleted the `check:` lines of every file a spawn preloads, each
definition and each skill a `skills:` list names, because every spawn paid
for them and no agent acts on one. The preload case reads each such file
through `skills/settle/scripts/rules.py#check_lines`, the grammar's one
reader, so a line written back into one is red here, while `agentic rules
--check` would resolve it and pass.
"""

import glob
import os
import re

import pytest
from conftest import ROOT, flattened, load, read, section
from conftest import repo_relative as name

# No TARGET: its cases walk every definition under agents/ and each skill their skills: lists preload.

AGENTS = sorted(glob.glob(os.path.join(ROOT, "agents", "*.md")))
rules = load("skills/settle/scripts/rules.py", "agentic_rules_for_the_preloads")
# `payload_meter.py#frontmatter`, the one reader of a definition's `skills:`
# list, which the release table's figure and `noninferiority.py` read too.
meter = load("skills/verify/scripts/payload_meter.py", "agentic_meter_for_the_preloads")

CORE = "skills/core/SKILL.md"
CONTRACT = "skills/agent-contract/SKILL.md"
# The `skills:` entries the harness preloads, in order.
PRELOADS = ["core", "agent-contract"]
# The opening sentence of the planted definition below. A definition's own
# opening paragraph is held to the two paths it names, which an agent opens;
# its words are the proofer's to read.
SENTENCE = (
    f"`{CORE}` and `{CONTRACT}` bind you, and both\n"
    "arrived before your first tool call."
)
# The headings a definition carries, which its own steps and the other
# definitions cite in italics.
SECTIONS = ("## Job", "## Order of work", "## Never", "## Rules")
# The tools every definition's `tools:` list names, in this order, before the
# entry of the definition's own server (#1918's `frame/design.md` H1).
TOOLS = [
    "Bash",
    "Read",
    "Edit",
    "Write",
    "NotebookEdit",
    "Grep",
    "Glob",
    "PowerShell",
    "Monitor",
    "TaskStop",
    "ToolSearch",
    "WebFetch",
    "WebSearch",
]
# The MCP server name a repository registers to open a server to the one agent
# whose `name:` stands for `{name}` (#1918's `frame/design.md` H2).
SERVER = "agentic-{name}"
# The README sections that tell a person what an agent holds and how a server
# reaches one agent.
READMES = (("README.md", "## How it works"), ("README.ko.md", "## 동작 방식"))


def own_entry(name):
    """The last entry of the `tools:` list of the definition named NAME: every
    tool of the server registered under that agent's server name."""
    return f"mcp__{SERVER.format(name=name)}__*"


def tools_problems(head, name):
    """Every way the frontmatter HEAD of the definition named NAME departs from
    the `tools:` list it names, each as a sentence.

    A definition writes its list as a flow sequence on one line,
    `tools: [Bash, Read, ...]`, and that is the one spelling read here. A
    `tools:` line in another spelling, or a second one, is named as not read,
    and no list is taken from it."""
    lines = [line for line in head.split("\n") if line.startswith("tools:")]
    if not lines:
        return ["no `tools:` list, so the agent holds every tool of the session"]
    found = re.fullmatch(r"tools:[ \t]*\[(.*)\][ \t]*", lines[0])
    if len(lines) > 1 or found is None:
        return [
            f"the `tools:` lines {lines} are not read: a definition writes its "
            "list once, as `tools: [<entry>, ...]` on one line"
        ]
    listed = [entry.strip() for entry in found.group(1).split(",")]
    wanted = [*TOOLS, own_entry(name)]
    if listed != wanted:
        return [f"`tools:` lists {listed}, not {wanted}"]
    return []


# A backticked path into the plugin's own tree. A placeholder (`<…>`), a glob,
# a `path::name` target and a `path#anchor` are not paths and are not read.
PLUGIN_PATH = re.compile(r"`((?:skills|templates|docs|agents)/[A-Za-z0-9._/-]*)`")


def split(text):
    """`(frontmatter, body)`, or `(None, text)` where none opens the file."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return (m.group(1), text[m.end() :]) if m else (None, text)


def opening_paragraph(body):
    """The first paragraph under the `# <name>` heading, and only that."""
    heading = re.search(r"^# \S.*$", body, re.M)
    if not heading:
        return None
    return body[heading.end() :].strip("\n").split("\n\n", 1)[0]


def shape_problems(text):
    """Every way TEXT departs from the shape, each as a sentence."""
    head, body = split(text)
    if head is None:
        return ["no frontmatter"]
    problems = []
    agent, skills = meter.frontmatter(text)
    if skills != PRELOADS:
        problems.append(f"`skills:` lists {skills}, not {PRELOADS}")
    problems.extend(tools_problems(head, agent))
    opening = opening_paragraph(body) or ""
    if f"`{CORE}`" not in opening or f"`{CONTRACT}`" not in opening:
        problems.append(
            f"the opening paragraph is {opening!r}, which does not name "
            f"`{CORE}` and `{CONTRACT}`"
        )
    headings = tuple(re.findall(r"^## .*$", body, re.M))
    if headings != SECTIONS:
        problems.append(f"the `## ` headings are {headings}, not {SECTIONS}")
    return problems


def missing_paths(text):
    """Every backticked plugin path TEXT names that is not in the tree."""
    return [
        p
        for p in PLUGIN_PATH.findall(text)
        if not os.path.exists(os.path.join(ROOT, p))
    ]


# --- there is something to check -------------------------------------------


def test_the_glob_finds_the_definitions():
    """A glob that matches nothing passes every case parametrised on it."""
    assert len(AGENTS) >= 5, f"agents/*.md matched {len(AGENTS)} files"


def test_the_sentence_names_the_contract():
    """The sentence names a file that is the contract, so a sentence pointing
    at another skill that happens to exist is red here rather than nowhere."""
    with open(os.path.join(ROOT, *CONTRACT.split("/")), encoding="utf-8") as handle:
        # The numbered heading a `contract rule <N>` citation resolves to.
        assert "## 1 " in handle.read(), f"{CONTRACT} carries no numbered rules"


def test_the_sentence_names_the_core():
    """The sentence's first path is the core, by the two sections every
    citation of it names, so a sentence pointing at a file that is not the
    core is red here."""
    with open(os.path.join(ROOT, *CORE.split("/")), encoding="utf-8") as handle:
        text = handle.read()
    for heading in (
        # The two headings every citation of the core names, which a reader
        # of such a citation resolves.
        "## The first value: efficient development through the IADD process",
        "## The rule a mechanism is kept against",
    ):
        assert heading in text.splitlines(), f"{CORE} has no `{heading}`"


# --- the shape ---------------------------------------------------------------


@pytest.mark.parametrize("path", AGENTS, ids=name)
def test_every_definition_has_the_shape_and_preloads_the_core_and_the_contract(path):
    """A definition preloads `core` then `agent-contract` and nothing else,
    names the tools of `TOOLS` and its own server's entry, opens with the one
    sentence and carries the four sections in order (S1).

    It catches a third skill creeping into a `skills:` list, which no eval
    sees while the output is right, a `tools:` list lost, widened or naming
    another agent's server, and a section lost or added in a later edit. With no
    definition skipped, it is also what keeps a definition that drops
    `agent-contract` (#957 round 1, finding 3) or `core` (#1177 S1) red."""
    assert shape_problems(read(path)) == [], name(path)


@pytest.mark.parametrize("path", AGENTS, ids=name)
def test_every_file_a_step_names_exists(path):
    """Every `skills/`, `templates/`, `docs/` or `agents/` path a definition
    names is a file or directory in the tree (S2).

    A step opens a skill by its path, so a renamed skill leaves an
    instruction an agent meets as *file not found* mid-run; `agentic rules --check`
    reads only `check:` targets, and no other case reads the paths a
    step names."""
    assert missing_paths(read(path)) == [], name(path)


# --- what a preload carries --------------------------------------------------


def preloaded():
    """Every file a spawn preloads: each definition, then each skill any
    definition's `skills:` list names, as `skills/<name>/SKILL.md`, once."""
    skills = []
    for path in AGENTS:
        _name, listed = meter.frontmatter(read(path))
        for skill in listed:
            skill_path = os.path.join(ROOT, "skills", skill, "SKILL.md")
            if skill_path not in skills:
                skills.append(skill_path)
    return AGENTS + skills


def test_the_preloaded_set_holds_the_skills_the_lists_name():
    """A set that read no `skills:` list would hold the definitions alone,
    and the case below would pass over every skill a spawn preloads. Every
    definition lists the core and the contract, so both are in the set."""
    held = preloaded()
    for rel in (CORE, CONTRACT):
        assert os.path.join(ROOT, *rel.split("/")) in held, rel


@pytest.mark.parametrize("path", preloaded(), ids=name)
def test_a_file_every_spawn_preloads_carries_no_check_line(path):
    """`skills/settle/rule-changes.md` *A rule has one shape*: a file every
    spawn preloads carries no check line (#1475). The set is derived from
    the definitions, so a skill added to a `skills:` list is read here
    without an edit to this case."""
    found = rules.check_lines(read(path))
    # `skills/settle/rule-changes.md` *A rule has one shape*: a `check:`
    # line, which `agentic rules` reads and every spawn that preloads the file
    # pays for.
    assert found == [], (
        f"{name(path)} carries a check line at "
        + ", ".join(f"line {number} (`{line}`)" for number, _heading, line in found)
        + ", and a file every spawn preloads carries none "
        "(`skills/settle/rule-changes.md` *A rule has one shape*)"
    )


# --- the check can fail ----------------------------------------------------


GOOD = f"""---
name: sixth
description: |
  A sixth agent.
tools: [{", ".join(TOOLS)}, mcp__agentic-sixth__*]
skills:
  - core
  - agent-contract
---

# sixth

{SENTENCE}

## Job

It does a sixth thing; a write not named here is a write you do not make.

## Order of work

1. Open `skills/code-review/SKILL.md` and follow it.

## Never

- Push.

## Rules

**A rule.** It holds.
"""


def test_the_planted_definition_has_the_shape():
    """The cases below break one thing each, so the one they start from has
    to pass, or a break that changes nothing would read as caught."""
    assert shape_problems(GOOD) == []
    assert missing_paths(GOOD) == []


def test_a_second_preload_is_caught():
    broken = GOOD.replace(
        "  - agent-contract\n", "  - agent-contract\n  - code-review\n"
    )
    assert broken != GOOD
    assert any("`skills:`" in p for p in shape_problems(broken))
    inline = GOOD.replace(
        "skills:\n  - core\n  - agent-contract\n",
        "skills: [core, agent-contract, implement]\n",
    )
    assert inline != GOOD
    assert any("`skills:`" in p for p in shape_problems(inline))


def test_a_dropped_or_reordered_core_is_caught():
    """The core is the value every rule after it is weighed by, so a list
    without it, or with it after the contract, is caught."""
    dropped = GOOD.replace("  - core\n", "")
    assert dropped != GOOD
    assert any("`skills:`" in p for p in shape_problems(dropped))
    swapped = GOOD.replace(
        "  - core\n  - agent-contract\n", "  - agent-contract\n  - core\n"
    )
    assert swapped != GOOD
    assert any("`skills:`" in p for p in shape_problems(swapped))


def test_a_missing_widened_or_misnamed_tools_list_is_caught():
    """A definition with no list holds every tool of the session; a list with
    one more tool hands the agent a tool H1 leaves out, as `Agent` would; an
    entry naming another agent's server opens that server to the wrong agent;
    and a list in a spelling this case does not read is named, not taken."""
    line = f"tools: [{', '.join(TOOLS)}, mcp__agentic-sixth__*]\n"
    assert line in GOOD
    gone = GOOD.replace(line, "")
    assert any("no `tools:` list" in p for p in shape_problems(gone))
    wider = GOOD.replace("WebSearch, ", "WebSearch, Agent, ")
    assert wider != GOOD
    assert any("`tools:` lists" in p for p in shape_problems(wider))
    other = GOOD.replace("mcp__agentic-sixth__*", "mcp__agentic-framer__*")
    assert other != GOOD
    assert any("`tools:` lists" in p for p in shape_problems(other))
    entries = [*TOOLS, own_entry("sixth")]
    block = GOOD.replace(line, "tools:\n" + "".join(f"  - {t}\n" for t in entries))
    assert any("not read" in p for p in shape_problems(block))
    twice = GOOD.replace(line, line + line)
    assert any("not read" in p for p in shape_problems(twice))


@pytest.mark.parametrize(("path", "heading"), READMES)
def test_each_readme_names_the_server_that_reaches_one_agent(path, heading):
    """A person whose repository needs an MCP tool in one agent finds the
    server name to register in the README's section on how it works, in each
    edition (#1918's `frame/design.md` A7). The name and the entry are those
    the definitions' lists are held to above, so a server name changed in the
    lists leaves both editions red until they name the new one."""
    text = section(read(path), heading)
    for named in (SERVER.format(name="<name>"), own_entry("<name>"), ".mcp.json"):
        assert f"`{named}`" in text, f"{path} {heading} does not name `{named}`"


ISSUE_FILE = "`<scratchpad>/<work-item-id>/issue.md`"
CANNOT_READ = "`gh` cannot read the issue"
VIEW = "`gh issue view <N>`"
GATE = "skills/code-review/gate-to-pull-request.md"
GATE_SECTION = "## Orchestrator: from the preflight to the open pull request"
MERGE = "skills/code-review/orchestration.md"
MERGE_SECTION = "## Orchestrator: the pull request opens once the work item is cleared"


def sentences_of(path, heading):
    """The sentences of one section of the file at PATH, each run of
    whitespace one space, so a fact is read in the sentence that carries it
    and not anywhere in the section."""
    return re.split(r"(?<=[.!?])\s+", flattened(section(read(path), heading)))


def test_an_issue_gh_cannot_read_reaches_the_inspector_as_a_file():
    """Under its list the inspector holds no connector, so an issue `gh`
    cannot read reaches it only as a file the orchestrator writes and names
    in each spawn (#1918's `frame/design.md` H3 and A9). Each fact is read
    in the sentence that carries it. The gate section names the file and the
    condition. The sentence that spawns the inspector after a merge of the
    base names the condition and cites the gate section; the section's other
    citations of the gate section stand in no sentence that names the
    condition, so they do not stand in for it. The inspector's *Job* reads a
    file in place of `gh issue view <N>` under that condition, and its *Order
    of work* step 2 names that file beside the command."""
    gate = sentences_of(GATE, GATE_SECTION)
    assert any(ISSUE_FILE in s for s in gate), (
        f"{GATE} {GATE_SECTION} names no {ISSUE_FILE}"
    )
    assert any(CANNOT_READ in s for s in gate), (
        f"{GATE} {GATE_SECTION} names no case where {CANNOT_READ}"
    )
    assert any(
        "spawns the inspector" in s and GATE in s and CANNOT_READ in s
        for s in sentences_of(MERGE, MERGE_SECTION)
    ), (
        f"{MERGE} {MERGE_SECTION}: the spawn after a merge cites no {GATE} for the issue file"
    )
    assert any(
        VIEW in s and CANNOT_READ in s and "file" in s
        for s in sentences_of("agents/inspector.md", "## Job")
    ), f"agents/inspector.md *Job* reads no file in place of {VIEW} where {CANNOT_READ}"
    assert any(
        VIEW in s and "file" in s and "*Job*" in s
        for s in sentences_of("agents/inspector.md", "## Order of work")
    ), f"agents/inspector.md *Order of work* step 2 names no file beside {VIEW}"


def test_the_crafter_opens_the_files_its_frame_names_in_one_call():
    """#1917's `frame/design.md` *Scope* item 4, row *Opening read*. Of the
    calls a crafter spent finding a coordinate, 35.3% read a file or a name
    its item's frame named (its G4), so step 2 of the crafter's *Order of
    work* reads the work item's records in one call and then opens every
    file the frame's *Scope* items name in one call, before any search for
    them. Each fact is read in the sentence that carries it, and the step
    keeps every record it listed before."""
    step = [
        s
        for s in sentences_of("agents/crafter.md", "## Order of work")
        if "`frame/design.md`" in s or "*Scope* items" in s
    ]
    records = [s for s in step if "`frame/design.md`" in s and "one call" in s]
    assert records, f"agents/crafter.md step 2 reads no records in one call: {step}"
    for record in (
        "`routing.md`",
        "`frame/plan.md`",
        "`frame/questions.md`",
        "`trail/phases/`",
        "`agentory/follow-up.md`",
        "the handoff names",
    ):
        # Each record the crafter opened at step 2 before #1917.
        assert record in records[0], (record, records[0])
    assert any(
        "*Scope* items" in s and "one call" in s and "before you search" in s
        for s in step
    ), f"agents/crafter.md step 2 opens no Scope files in one call: {step}"


def test_a_missing_or_extra_section_is_caught():
    gone = GOOD.replace("## Order of work\n", "")
    assert any("headings" in p for p in shape_problems(gone))
    extra = GOOD + "\n## Report\n\nMore.\n"
    assert any("headings" in p for p in shape_problems(extra))
    swapped = GOOD.replace("## Never", "## Tmp").replace("## Job", "## Never")
    assert any("headings" in p for p in shape_problems(swapped))


def test_a_sentence_anywhere_but_the_opening_is_caught():
    moved = GOOD.replace(f"{SENTENCE}\n\n", "", 1) + f"\n{SENTENCE}\n"
    assert SENTENCE in moved
    assert any("opening paragraph" in p for p in shape_problems(moved))


def test_a_path_that_does_not_resolve_is_caught():
    for path in ("skills/code-reviews/SKILL.md", "docs/no-such-document.md"):
        broken = GOOD.replace("skills/code-review/SKILL.md", path)
        assert missing_paths(broken) == [path]
