"""Step 2 of #2017, phase 4: the plugin names the method AICD, AI-Certified Development.

The texts a person reads first, the READMEs, the method's document and the two
manifests, give the full name. The two READMEs quote the line and the tagline
the owner chose in MichaelYcJo/iadd-workflows#19, in Markdown paragraphs the
paste check reads by the line's own words, and the method's document cites
`README.md` for them and quotes neither, since the line is as long as the
paste check's window. The method's document
stands at `docs/method/aicd.md`, and no tracked file outside the records and
the dated experiments cites the old path. The hook's header, the core's heading
and the content search of `frame/design.md` G15 are other cases and other
phases' records.
"""

import json
import os

import pytest
from conftest import ROOT, git_listing, load_module, on_disk
from conftest import flattened as flat

# No TARGET: its cases hold one fact, the method's name, across the files a
# person reads first.

FULL_NAME = "AI-Certified Development"
LINE = "Every change is built by one AI and certified by another before you merge it."
TAGLINE = "Zero Self-Approval: no AI approves its own work"
FORMER_FULL_NAME = "Independent AI-Driven Development"

# The old path of the method's document, built from two parts so that this
# file does not hold it as a citation.
OLD_PATH = "docs/method/" + "iadd.md"
NEW_PATH = "docs/method/aicd.md"


def text_raw(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def text(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return flat(f.read())


@pytest.mark.parametrize("path", ["README.md", "README.ko.md"])
def test_a_readme_quotes_the_line_and_the_tagline(path):
    """S12: the two READMEs quote H8's two sentences as they stand."""
    body = text(path)
    assert LINE in body, path
    assert TAGLINE in body, path


def test_the_method_document_cites_the_readme_for_the_line_and_quotes_neither():
    """S12, `frame/plan.md` *Judgments of the run*: `README.md` is the one rule
    document that quotes the line and the tagline, so the method's document
    names it as their home and holds neither sentence."""
    body = text(NEW_PATH)
    assert "`README.md` holds its line and its tagline" in body
    assert LINE not in body
    assert TAGLINE not in body


def test_the_paste_check_counts_a_copy_of_the_line_against_the_readme():
    """S12, `frame/design.md` G16: the line is as long as the paste check's
    window, so a rule document that holds it plain is named with `README.md`
    only where the README's quote is written in the line's own words. The
    check's counting is handed a planted document holding the line."""
    paste = load_module(
        os.path.join(
            ROOT, "tests", "text", "test_no_passage_is_pasted_into_a_second_file.py"
        ),
        "agentic_the_paste_check_for_the_line",
    )
    texts = {"README.md": text_raw("README.md"), "docs/planted.md": LINE + "\n"}
    named = [
        found
        for found in paste.shared_runs(texts)
        if "README.md and docs/planted.md" in found
    ]
    assert named, "the paste check does not read the README's quote as the line"


@pytest.mark.parametrize("path", ["README.md", "README.ko.md", NEW_PATH])
def test_a_document_a_person_reads_gives_the_full_name(path):
    """S12: the document names the method AICD with its full name, and not by
    the former full name."""
    body = text(path)
    assert "AICD" in body, path
    assert FULL_NAME in body, path
    assert FORMER_FULL_NAME not in body, path


@pytest.mark.parametrize(
    "path", [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"]
)
def test_a_manifest_describes_the_plugin_that_runs_aicd(path):
    """S12: each description in the manifest opens as H8 states the name."""
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        body = f.read()
    descriptions = []

    def walk(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == "description":
                    descriptions.append(value)
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(json.loads(body))
    assert descriptions, path
    for description in descriptions:
        assert description.startswith(f"The plugin that runs AICD, {FULL_NAME}:"), (
            path,
            description,
        )
    assert "IADD" not in body, path


def test_the_trademark_notice_names_both_names():
    """S12, question Q3's default: the notice reserves the AICD name and its
    former name, in the title and in each paragraph that says which names are
    not licensed."""
    body = text("TRADEMARKS.md")
    assert body.startswith("# The AICD name and emblem")
    assert body.count("AICD name, its former name IADD, the owl emblem") == 2


@pytest.mark.parametrize("path", ["README.md", "README.ko.md"])
def test_the_license_paragraph_names_both_names(path):
    """S12, question Q3's default, in each README's License section."""
    sentence = {
        "README.md": "The AICD name, its former name IADD, the owl emblem",
        "README.ko.md": "AICD 라는 이름과 그 옛 이름 IADD, 올빼미 문장",
    }[path]
    assert sentence in text(path)


def test_the_method_document_stands_at_its_new_path():
    """S13: the new path exists, the old one does not, and the document's title
    and the two sections H6 names are as it states them."""
    assert os.path.isfile(os.path.join(ROOT, *NEW_PATH.split("/")))
    assert not os.path.exists(os.path.join(ROOT, *OLD_PATH.split("/")))
    with open(os.path.join(ROOT, *NEW_PATH.split("/")), encoding="utf-8") as f:
        lines = f.read().splitlines()
    assert lines[0] == "# How this plugin holds AICD"
    assert "## What AICD is" in lines
    assert "## The names" in lines


def test_no_file_outside_the_records_cites_the_old_path():
    """S13: every citation of the method's document names the new path. The
    records of work items and the dated experiments keep the names they were
    written under, as `frame/design.md` *Scope* items 12 and 13 state, and this
    file builds the old path from two parts."""
    cited = []
    present, _missing = on_disk(ROOT, git_listing(ROOT, "ls-files"))
    for rel in present:
        if rel.startswith(("agentory/threads/", "docs/experiments/")):
            continue
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            continue
        try:
            with open(path, encoding="utf-8") as f:
                body = f.read()
        except UnicodeDecodeError:
            continue
        if OLD_PATH in body:
            cited.append(rel)
    assert not cited, cited
