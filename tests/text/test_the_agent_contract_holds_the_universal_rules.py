"""The agent contract holds the rules every agent is bound by, one per section.

`skills/agent-contract/SKILL.md` is what #107 asked for: the half of every
spawn prompt that used to be retyped from memory, in one file an agent
receives at startup through its `skills:` frontmatter. A rule kept only in
whoever last wrote a prompt went missing without a trace, twice, and the
contract is what ends that — but only while the rules are actually in it.

So this module reads the contract's shape. Every rule is a numbered section,
and the numbers increase without a repeat. A rule that retires leaves the
file, and `docs/running/the-agent-set.md` *One contract every agent
receives, and one definition each*, the paragraph opening **The contract's
rule numbers are stable.**, lists its number as retired: the numbering
policy is for whoever edits the contract, so no spawn pays for it (#1579).
So every number from one up to the highest that no heading holds is a
listed one, and no listed number holds a heading: a rule that goes whole
with its number unlisted is red, and so is a listed number that still has
a section. A paragraph reworded so the list is not read lists nothing, and
every retired number then reads as a gap. Only the highest number used can
go unseen, from the list or as a rule, since nothing else says it was used;
that is left to review. A rule's sentences are not pinned here. #1111
found no pin's history showing a catch, and every pin's change came with
its own rule's rewording, so a rule reworded to the same meaning stays
green. A sentence deleted from inside a rule that keeps its heading is left
to review.

The facts below are pinned, because a reader depends on their characters: rule
1's two command forms, which an agent copies into a shell, rule 21's
command forms, two that Claude Code's parser reads and one it cannot, which
an agent copies into a shell, and rule 22's spellings an agent never types
with the path of the file that holds its forms. That file is pinned too,
since an agent copies its command forms into a shell: the ones that run
another commit's code in the agent's own worktree, and the ones that give a
clone the worktree's dependencies: the copy, the check that the files they
are installed from do not differ at the commit, the list of the ignored
directories, the check of what a directory names, and the two installs that
name the copy's interpreter (#1868, #1883). Also pinned are rule 23's tool that opens a file outside the three
directories and the redirect that keeps a long output in the scratch
directory (#1982), and rule 24's forms that print a search's paths or counts
before its lines and a file's section from its heading, with the listing of
the headings that `Read` takes its offset and limit from (#2081), the last two
spelled as `agentic section`, which reads no fenced line as a heading (#2095). Each of the
forms of rule 24, each spelling of rule 22 and each form of rule 22's file
stands whole on one line, since an agent copies a line into a shell and a form
wrapped across two lines runs as two commands. Each rule's fact is scoped to its section's BODY, not the
file and not the heading: a fact that moves to another section breaks the
number a round record cited, and a heading that outlives its rule is a
section that says nothing. Rule 11 spelt the places the `agentory/` root
resolves to until #1578, and now cites the opening paragraph of
`skills/core/SKILL.md`, which states them;
`tests/text/test_the_rules_have_one_owner.py` holds the places there and
the citation here.

The frontmatter's `user-invocable: false` is pinned as well. It keeps the
contract out of the `/` menu and was measured (2026-09-03, docs/experiments/)
not to block preload. `disable-model-invocation: true` does block it, as
Claude Code's skills documentation (https://code.claude.com/docs/en/skills)
states and `docs/experiments/2026-11-28-disable-model-invocation-blocks-preload.md`
measured, and a contract that stops arriving is the failure with no symptom.
`tests/behaviour/test_chain_hooks_hardening.py`
`#test_no_preloaded_skill_carries_the_flag_that_blocks_its_preload` refuses
that flag on every skill an agent preloads, the contract among them.
"""

import os
import re

import pytest
from conftest import census_case, read

TARGET = "skills/agent-contract/SKILL.md"

CONTRACT = os.path.join(*TARGET.split("/"))

# The document whose paragraph lists the retired numbers, and the words that
# open that paragraph.
AGENT_SET = os.path.join("docs", "running", "the-agent-set.md")
NUMBERING = "**The contract's rule numbers are stable.**"

# The one reader of a contract heading, `## <N> <title>`. Every other module
# that walks the contract's rules imports it from here.
HEADING = re.compile(r"^## (\d+) (.+)$", re.M)

# The numbering paragraph's list of retired numbers, `the retired numbers are
# 8, 16 and 20`, read across a line break.
RETIRED = re.compile(r"retired\s+numbers\s+are\s+((?:\d+,\s+)*\d+(?:\s+and\s+\d+)?)")

# A fact a reader needs fixed character for character, by the rule whose
# body holds it: what the fact is and who reads it, then the spellings that
# carry it. Nothing else of a rule's wording is pinned.
FACTS = {
    1: (
        "the two command forms an agent copies into a shell",
        ("`cmd >/dev/null 2>&1; echo $?`", "`cmd | tail; echo $?`"),
    ),
    21: (
        "the command forms an agent copies into a shell, two that Claude "
        "Code's parser reads and one it holds for a person",
        ("`xargs <runner> < list`", '`"${VAR:?}"`', '`${(f)"$(cat list)"}`'),
    ),
    22: (
        "the file an agent opens before it runs another commit's code, and "
        "the two spellings it never types",
        (
            "`skills/agent-contract/another-commits-code.md`",
            "`git stash`",
            "`git worktree add`",
        ),
    ),
    23: (
        "the tool that opens a file outside the worktree, the clone and the "
        "scratch directory, and the redirect that keeps a long output there",
        ("the `Read` tool", '`cmd >"<scratch>/out.txt" 2>&1; echo $?`'),
    ),
    24: (
        "the command forms an agent copies into a shell to print a search's "
        "paths or counts before its lines, and to open a file at a section, "
        "and the listing of a file's headings that `Read` takes its offset "
        "and limit from",
        (
            "`git grep -l '<words>'`",
            "`git grep -c '<words>'`",
            "`agentic section <file> '## <heading words>'`",
            "`agentic section <file>`",
        ),
    ),
}

SPELLINGS = [(number, spelling) for number in FACTS for spelling in FACTS[number][1]]

# The file of rule 22's forms, and the command forms an agent copies from it.
FORMS_FILE = os.path.join("skills", "agent-contract", "another-commits-code.md")
FORMS = (
    "`git -C <worktree> status --porcelain`",
    "GIT_INDEX_FILE=<scratch>/index git -C <worktree> read-tree HEAD",
    "GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore"
    " --source=<commit> --staged --worktree -- <paths>",
    "GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore"
    " --source=HEAD --staged --worktree -- <paths>",
    "`cp -R <worktree>/<directory> <clone>/<directory>`",
    "`git -C <worktree> status --porcelain --ignored`",
    "`git -C <worktree> diff --quiet <commit> HEAD -- <manifests>`",
    "`find <worktree>/<directory> -type f -exec grep -l -I -F <worktree> {} +`",
    "`uv pip install --python <interpreter>`",
    "`<interpreter> -m pip install`",
)


def frontmatter(text):
    return text.split("\n---\n", 1)[0]


def spans(text):
    """{number: (heading, body_start, body_end)} for every `## <N>`, in order.

    The body starts after the heading line, so a pin can never be satisfied
    by the heading itself."""
    heads = list(HEADING.finditer(text))
    out = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        out[int(m.group(1))] = (m.group(2), m.end(), end)
    return out


def bodies(text):
    return {n: text[a:b] for n, (_, a, b) in spans(text).items()}


def missing_facts(text):
    """Every (section, spelling) of FACTS that is not inside its own body."""
    found = bodies(text)
    return [
        (number, spelling)
        for number, spelling in SPELLINGS
        if spelling not in " ".join(found.get(number, "").split())
    ]


# --- frontmatter -----------------------------------------------------------


def test_the_contract_is_a_skill_that_preloads_and_is_not_a_command():
    head = frontmatter(read(CONTRACT))
    # The front-matter name the harness resolves each definition's
    # `skills:` entry to.
    assert "name: agent-contract" in head
    # The front-matter key and value the harness reads to keep the skill out
    # of the `/` menu.
    assert "user-invocable: false" in head, (
        "the contract would show in the `/` menu as though it were a command"
    )


# --- shape -----------------------------------------------------------------


def retired(doc):
    """The numbers DOC's numbering paragraph, from NUMBERING to the next
    blank line, lists as retired; none where the paragraph or its list is
    missing."""
    at = doc.find(NUMBERING)
    if at < 0:
        return []
    paragraph = doc[at:].split("\n\n", 1)[0]
    match = RETIRED.search(paragraph)
    return [int(n) for n in re.findall(r"\d+", match.group(1))] if match else []


def numbering_faults(text, doc=None):
    """[fault] for the contract TEXT's numbering against the list DOC holds,
    `docs/running/the-agent-set.md` where none is given: headings that do
    not increase or repeat a number, each number from one up to the highest
    heading or listed number that neither a heading nor the list holds, and
    each listed number a heading holds."""
    numbers = [int(n) for n, _ in HEADING.findall(text)]
    listed = retired(read(AGENT_SET) if doc is None else doc)
    faults = []
    if numbers != sorted(set(numbers)):
        faults.append(f"the headings do not increase without a repeat: {numbers}")
    for n in range(1, max(numbers + listed) + 1):
        if n not in numbers and n not in listed:
            faults.append(f"{n} has no heading and the document does not list it")
        if n in numbers and n in listed:
            faults.append(f"{n} is listed as retired and has a heading")
    return faults


def test_the_sections_are_numbered_from_one_without_a_gap_or_a_repeat():
    assert numbering_faults(read(CONTRACT)) == []


def test_a_gap_the_document_does_not_list_is_named():
    """A rule that goes whole, with its number left off the list, is red."""
    text = read(CONTRACT)
    assert numbering_faults(text) == []
    heads = list(HEADING.finditer(text))
    first, after = heads[0], heads[1]
    mutated = text[: first.start()] + text[after.start() :]
    assert numbering_faults(mutated) == [
        f"{first.group(1)} has no heading and the document does not list it"
    ]


def test_a_repeated_number_is_named():
    """A second section under a number already used is red, though no
    number goes missing."""
    text = read(CONTRACT)
    assert numbering_faults(text) == []
    first, after = list(HEADING.finditer(text))[:2]
    copy = text[first.start() : after.start()]
    mutated = text[: after.start()] + copy + text[after.start() :]
    numbers = [int(n) for n, _ in HEADING.findall(mutated)]
    assert numbering_faults(mutated) == [
        f"the headings do not increase without a repeat: {numbers}"
    ]


def test_a_listed_number_that_has_a_heading_is_named():
    """A number added to the list while its rule still stands is red."""
    text, doc = read(CONTRACT), read(AGENT_SET)
    assert numbering_faults(text, doc) == []
    standing = HEADING.search(text).group(1)
    at = RETIRED.search(doc, doc.find(NUMBERING)).start(1)
    mutated = doc[:at] + f"{standing}, " + doc[at:]
    assert numbering_faults(text, mutated) == [
        f"{standing} is listed as retired and has a heading"
    ]


def test_no_pin_is_its_own_heading():
    """A fact the heading satisfies survives the body being emptied."""
    headings = {
        number: heading for number, (heading, _, _) in spans(read(CONTRACT)).items()
    }
    for number, spelling in SPELLINGS:
        assert spelling not in headings[number], f"rule {number} pins its heading"


# --- the facts -------------------------------------------------------------


@pytest.mark.parametrize("number", sorted(FACTS))
def test_each_section_holds_its_rule(number):
    missing = [s for n, s in missing_facts(read(CONTRACT)) if n == number]
    assert missing == [], f"rule {number} no longer holds {FACTS[number][0]}: {missing}"


def not_on_a_line(text, spellings):
    """[spelling] of SPELLINGS that no single line of TEXT holds whole. A
    reading that joins the line breaks passes a form wrapped across two
    lines, and an agent that copies the line runs it as two commands."""
    lines = text.splitlines()
    return [s for s in spellings if not any(s in line for line in lines)]


def off_one_line(text, number):
    """[spelling] of rule NUMBER's FACTS off one line of its body."""
    return not_on_a_line(bodies(text).get(number, ""), FACTS[number][1])


@pytest.mark.parametrize("number", [22, 24])
def test_each_form_of_a_command_rule_stands_whole_on_one_line(number):
    assert off_one_line(read(CONTRACT), number) == []


def missing_forms(text):
    """[spelling] of FORMS that TEXT, its line breaks joined, does not hold."""
    joined = " ".join(text.split())
    return [s for s in FORMS if s not in joined]


def test_the_file_of_the_forms_holds_each_form_whole_on_one_line():
    text = read(FORMS_FILE)
    assert missing_forms(text) == []
    assert not_on_a_line(text, FORMS) == []


@pytest.mark.parametrize("spelling", FORMS)
def test_deleting_a_form_from_the_file_is_caught(spelling):
    text = read(FORMS_FILE)
    pattern = r"\s+".join(re.escape(w) for w in spelling.split())
    mutated, n = re.subn(pattern, "", text)
    assert n >= 1, f"could not find {spelling} in the file of the forms"
    assert spelling in missing_forms(mutated)


def test_a_form_wrapped_across_two_lines_is_caught():
    """The joined-lines check passes a form with a line break in it; the
    one-line check names it."""
    text = read(FORMS_FILE)
    spelling = "`git -C <worktree> diff --quiet <commit> HEAD -- <manifests>`"
    at = text.index(spelling) + spelling.index("<commit>") - 1
    mutated = text[:at] + "\n" + text[at + 1 :]
    assert spelling not in missing_forms(mutated)
    assert not_on_a_line(mutated, FORMS) == [spelling]


# --- the check can fail ----------------------------------------------------


def without_fact(text, number, spelling):
    """The contract with one spelling of rule N's fact deleted from its body,
    as it sits in the file — wrapped or not. The heading is left standing."""
    _, start, end = spans(text)[number]
    pattern = r"\s+".join(re.escape(w) for w in spelling.split())
    body, n = re.subn(pattern, "", text[start:end], count=1)
    assert n == 1, f"could not find the wrapped form of {spelling} in rule {number}"
    return text[:start] + body + text[end:]


@pytest.mark.parametrize(
    "number, spelling", SPELLINGS, ids=[f"{n}-{s}" for n, s in SPELLINGS]
)
def test_deleting_a_pinned_phrase_is_caught(number, spelling):
    """A pin that survives its own deletion pins nothing."""
    text = read(CONTRACT)
    mutated = without_fact(text, number, spelling)
    assert (number, spelling) in missing_facts(mutated)
    assert len(spans(mutated)) == len(spans(text)), "the heading was deleted too"


def test_moving_a_sentence_to_another_section_is_caught():
    """The fact is scoped to its section, so a rule that keeps its words and
    loses its number — the drift a cited rule number cannot survive — is red.
    Rule 21 is moved, since rule 11 holds no pinned fact after #1578."""
    text = read(CONTRACT)
    numbers = sorted(spans(text))
    before = numbers[numbers.index(21) - 1]
    _, start, end = spans(text)[21]
    rest = text[start:end]
    _, _, end_before = spans(text)[before]
    # Rule 21 keeps its heading and nothing else; its body now sits under the
    # rule before it.
    moved = (
        text[:end_before].rstrip("\n")
        + "\n"
        + rest
        + text[end_before:start]
        + "\n\n"
        + text[end:]
    )
    missing = missing_facts(moved)
    assert [s for n, s in missing if n == 21] == list(FACTS[21][1])
    assert all(s in " ".join(bodies(moved)[before].split()) for s in FACTS[21][1])


def misspelled_headings(text):
    """[line] for every second-level heading of the contract HEADING does not
    read."""
    return [
        lineno
        for lineno, line in enumerate(text.splitlines(), 1)
        if line.startswith("## ") and not HEADING.match(line)
    ]


def test_every_heading_of_the_contract_is_a_numbered_rule():
    """S1 of #1005: a heading in another spelling is not a rule HEADING
    reads, so it is refused at its line rather than skipped."""
    assert misspelled_headings(read(CONTRACT)) == []


def test_a_heading_in_the_old_spelling_is_refused_at_its_line():
    text = read(CONTRACT)
    first = HEADING.search(text)
    old = f"## \N{SECTION SIGN}{first.group(1)} {first.group(2)}"
    mutated = text[: first.start()] + old + text[first.end() :]
    assert misspelled_headings(mutated) == [text.count("\n", 0, first.start()) + 1]


test_census = census_case(TARGET)
