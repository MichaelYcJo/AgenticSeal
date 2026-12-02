"""The gate and CI ran the same five checks over one branch and asked them
about different ranges (#423).

`broad_gate.py` built every child check's argument out of `--base` as the
caller typed it, so a plain branch name resolved to the LOCAL ref.
`.github/workflows/hygiene.yml` spells the same thing `origin/<base>`, which
is not a choice it made — a runner's checkout has no local branch, so that is
the only spelling that resolves there. On 2026-09-16 the local ref was one
commit behind its remote: the gate reported two survivors, all excused, exit 0
and drew the stamp, and CI reported seven places and exit 1 on the same
branch, the same check and the same commit.

What stays here are the cases that read a shipped document: the workflow's
spellings held against the gate's, the documents and the base module's docstring
that say which base the gate asks about, and this file's own reader of the
workflow driven over the shapes a base is spelled in. The resolver and the
line it prints are `tests/skills/test_gate_base.py`'s, the panel row the ref
is printed on is `tests/skills/test_gate_report.py`'s, and the consumers the
root hands the commit to are `tests/skills/test_broad_gate.py`'s.
"""

import ast
import os
import re

import pytest
from conftest import ROOT, code_lines, read
from test_broad_gate import gate_module
from workflows import load

# No TARGET: its cases hold the base the broad gate reads across broad_gate.py, gate_base.py, .github/workflows/hygiene.yml and the policy document that states it.


GATE = os.path.join(ROOT, "skills", "verify", "scripts", "broad_gate.py")
BASE_MODULE = os.path.join(ROOT, "skills", "verify", "scripts", "gate_base.py")
HYGIENE = os.path.join(ROOT, ".github", "workflows", "hygiene.yml")

# --- the two readers, held against each other --------------------------------
#
# The defect was not a bug inside either file. It was two files answering one
# question differently, each correct on its own, with nothing in the tree
# comparing them.

# Every place a script of the workflow names a base, not only the ones
# spelled as a quoted argument at the start of a line. The value may be quoted
# or bare, and a bare one can carry a `${{ … }}` expression with spaces inside
# it, so the unquoted alternative treats such an expression as part of one
# token. An `env:` assignment counts too: `.github/workflows/hygiene.yml`
# already names a base that way at its milestone step, and a `run:` block
# reading `$BASE` is as much a reader of the base as one spelling it on a
# command line.
BASE_ARGUMENT = re.compile(
    r"(?:--baseline|--range)\s+(?:\"([^\"]*)\"|((?:\$\{\{[^}]*\}\}|\S)+))"
)
# A step that passes the base through a shell variable names the `env:`
# assignment, which this reader checks on its own — requiring the
# remote-tracking spelling here as well would turn the case red for a
# refactor that left the workflow correct.
SHELL_VARIABLE = re.compile(r'^"?\$\{?BASE\}?"?$')
REMOTE_TRACKING = "origin/${{ github.base_ref }}"


def base_spellings(workflow):
    """Every revision the loaded `workflow` names as a base, as it spells it,
    in the order the file writes them.

    Takes a loaded workflow rather than reading the file, so the reader
    itself can be driven over shapes the workflow does not happen to use
    today — round 1's finding 4 was that a reader nothing drives is a reader
    nobody can tell is partial.

    **A `BASE:` counts only as a key of an `env:` mapping**, the workflow's,
    a job's or a step's, so one under `with:` or inside a `run:` script is
    not a base. **A script's code lines only** (#462), through
    `tests/conftest.py#code_lines`: the parser drops YAML's comments, and a
    flag in a shell comment inside a script is not a base either. **An empty
    quoted value is `""`, never `None`** (#463), so the spelling check fails
    on it by name the way it fails on every other malformed spelling, rather
    than raising `TypeError`.
    """
    found = []

    def read_keys(mapping):
        for key, value in mapping.items():
            if key == "env" and "BASE" in value:
                found.append(value["BASE"])
            elif key == "run":
                for line in code_lines(value):
                    for match in BASE_ARGUMENT.finditer(line):
                        quoted, bare = match.group(1), match.group(2)
                        found.append(quoted if quoted is not None else bare)

    read_keys(workflow)
    for job in workflow["jobs"].values():
        read_keys(job)
        for step in job.get("steps", []):
            read_keys(step)
    return found


def as_workflow(*steps):
    """A loaded workflow of one job whose steps are STEPS."""
    return {"jobs": {"job": {"steps": list(steps)}}}


def assert_every_base_is_remote_tracking(spellings):
    """The check the workflow's spellings are held to, over a list, so it can
    be driven with a malformed one (#463). A shell variable names the `env:`
    assignment, which this list carries on its own."""
    for argument in spellings:
        if SHELL_VARIABLE.match(argument):
            continue
        # The remote-tracking spelling, the one revision a runner's checkout
        # resolves, which the gate's `REMOTE_LABEL` is held to below.
        assert argument.startswith(REMOTE_TRACKING), (
            f"the workflow no longer asks about the remote-tracking ref: "
            f"{argument!r}. A runner's checkout has no local branch, so this "
            "is the only spelling that resolves there — if it moved, the gate "
            "has to move with it"
        )


def workflow_base_arguments():
    """Every revision the hygiene workflow names as a base.

    A substring search for the remote-tracking spelling stays green while a
    fourth base-taking step is added without it, because the earlier three
    still carry the string — so each occurrence is read on its own.
    """
    found = base_spellings(load(HYGIENE))
    assert found, "the hygiene workflow names no base at all"
    return found


def test_the_gate_reaches_for_the_spelling_the_workflow_uses(tmp_path):
    """A11. The gate and CI are two readers of one question, and this is what
    keeps them from drifting apart in silence again.

    Red from either side: edit the workflow to drop `origin/` and the first
    half fails; edit the resolver to stop naming the remote-tracking ref, or
    to stop being called at all, and the rest does."""
    assert_every_base_is_remote_tracking(workflow_base_arguments())

    mod = gate_module()
    assert mod.gate_base.REMOTE_LABEL == "origin/{ref}", mod.gate_base.REMOTE_LABEL
    assert mod.gate_base.REMOTE_BASE.endswith(mod.gate_base.REMOTE_LABEL), (
        f"the gate's fallback {mod.gate_base.REMOTE_BASE!r} is not the workflow's "
        f"{mod.gate_base.REMOTE_LABEL!r} under a full ref path"
    )
    assert REMOTE_TRACKING.startswith(mod.gate_base.REMOTE_LABEL.format(ref="")), (
        f"the workflow spells the base {REMOTE_TRACKING!r} and the gate "
        f"reaches for {mod.gate_base.REMOTE_BASE!r}"
    )
    # Formatted, not as written: the template doubles its braces to survive
    # `str.format`, so the literal it holds is `{ref}@{{upstream}}` and only
    # the filled value is the revision git is actually asked for.
    assert mod.gate_base.UPSTREAM_BASE.format(ref="base") == "base@{upstream}", (
        mod.gate_base.UPSTREAM_BASE
    )

    called = [
        node
        for node in ast.walk(ast.parse(read(GATE)))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "resolve_base"
    ]
    # One call of `gate_base.resolve_base` in the root's code, which Python
    # runs where the gate builds a child check's base.
    assert len(called) == 1, (
        f"`resolve_base` is called {len(called)} times in broad_gate.py; the "
        "spelling above is only the workflow's while the gate still reaches "
        "for it"
    )


# --- the documents say which base, and go red if they stop ---------------------

# #969 moved the base rule with the run, from the inspector's step 1 to the
# orchestration that runs the gate before the inspector is spawned. #1578 gave
# the order one statement, in the policy's *What the gate runs*, and the two
# orchestration files cite it, which `RULES` row 28 of
# `tests/text/test_the_rules_have_one_owner.py` holds.
POLICY = os.path.join(ROOT, "docs", "running", "the-broad-gate.md")

# The document needs ONE block carrying both halves — that the base is
# resolved, and what it is resolved TO. A mention of `origin/` in a table
# three hundred lines from the sentence about the base is not the fact stated.
#
# `gate_base.py` is NOT in this list and is checked below instead. Its
# `REMOTE_BASE` and `UPSTREAM_BASE` constants sit in one block and carry both
# words between them, so a whole-file block walk passes on the code whatever
# the docstring says — a check that cannot fail, which is the counterfeit
# `skills/verify/SKILL.md` *The Inspection Test* is about. Measured: deleting the
# docstring's paragraph left this case green.
DESCRIBES_THE_BASE = (POLICY,)


def says_what_the_base_resolves_to(text):
    """True where one block of `text` carries both halves of the fact: the
    `origin/` and `@{upstream}` refs the gate resolves the base to, which a
    reader doubting an inspection checks the printed base against."""
    return any("origin/" in b and "upstream" in b for b in text.split("\n\n"))


def test_the_block_reader_can_fail():
    """The reader above, driven both ways, so the cases that use it are not
    asserting something nothing can break."""
    assert says_what_the_base_resolves_to("resolved to origin/<base>, its upstream")
    assert not says_what_the_base_resolves_to("the base is the ref you typed")
    assert not says_what_the_base_resolves_to("origin/<base>\n\nits upstream")


def test_no_document_leaves_the_base_reading_as_the_ref_you_typed():
    """Contract rule 14. The resolution is a change to what a person reads — the inspector
    passes the base, and the panel and the printed line are read by whoever
    doubts an inspection. A document that still describes the base as the ref as
    typed is a false sentence, and this is what makes that red rather than
    quiet."""
    missing = [
        os.path.relpath(path, ROOT)
        for path in DESCRIBES_THE_BASE
        if not says_what_the_base_resolves_to(read(path))
    ]
    assert not missing, (
        f"these describe the gate's base without saying what it resolves to: {missing}"
    )


def test_the_base_modules_own_docstring_says_the_base_is_resolved():
    """The interface a reader meets before the code. Read as the module's
    docstring rather than as the file, because the file also holds the
    constants that name the same refs and would answer for it."""
    doc = ast.get_docstring(ast.parse(read(BASE_MODULE)))
    assert doc, "gate_base.py has no module docstring"
    assert says_what_the_base_resolves_to(doc), (
        "the base module's docstring describes the base without saying what it "
        f"resolves to:\n{doc}"
    )


# --- the workflow reader, driven over every shape a base is spelled in ---------

# The six spellings round 1 drove the old pattern over. Three were invisible
# to it, and one of those three — the `BASE:` assignment — is not
# hypothetical: `.github/workflows/hygiene.yml` already spells a base that
# way, and `plan.md` *Technical context* counts that line among the four
# base-taking steps. So the pin covered three of the four the plan enumerates
# while `trail/phases/phase-4.md` and the changelog claimed all of them.
WORKFLOW_SHAPES = [
    (
        {
            "run": 'python3 x.py \\\n  --baseline "origin/${{ github.base_ref }}" agentory/threads/\n'
        },
        "origin/${{ github.base_ref }}",
    ),
    (
        {"run": 'python3 x.py --baseline "origin/${{ github.base_ref }}" specs/\n'},
        "origin/${{ github.base_ref }}",
    ),
    (
        {"run": "python3 x.py \\\n  --baseline origin/${{ github.base_ref }}\n"},
        "origin/${{ github.base_ref }}",
    ),
    ({"run": 'python3 x.py --baseline "$BASE"\n'}, "$BASE"),
    # A `BASE:` is a base only as a key of `env:` (#462), so the shape
    # carries the mapping it stands in.
    (
        {"env": {"BASE": "origin/${{ github.base_ref }}"}},
        "origin/${{ github.base_ref }}",
    ),
    (
        {
            "run": 'python3 x.py --range "origin/${{ github.base_ref }}...HEAD" '
            '${exempt[@]+"${exempt[@]}"}\n'
        },
        "origin/${{ github.base_ref }}...HEAD",
    ),
]


def test_the_workflow_reader_sees_every_shape_a_base_is_spelled_in():
    """Finding 4. The flag on its own continuation line, the flag on the same
    line as its command, the value unquoted, a shell variable, an `env:`
    assignment, and a range. A reader that sees only the first shape passes
    while a step added in any of the others goes unread."""
    for step, expected in WORKFLOW_SHAPES:
        found = base_spellings(as_workflow(step))
        assert found == [expected], f"{step!r} was read as {found}"


def test_the_workflow_reader_finds_the_env_assignment_the_file_already_has():
    """The `BASE:` shape, over the real file rather than over a sample — it is
    the one the plan counts and the old pattern could not see. The count is
    held against an independent listing of the file's code lines naming a
    base, so it holds as steps come and go."""
    found = workflow_base_arguments()
    listed = [
        line
        for line in read(HYGIENE).split("\n")
        if not line.lstrip().startswith("#")
        and re.search(r"--baseline\b|\bBASE:", line)
    ]
    # The flag and the `env:` key each step names a base by, which the
    # runner acts on; one reading per line is what the reader owes.
    assert len(found) == len(listed), f"the workflow names {len(found)} bases: {found}"
    # The `BASE:` assignment's value, the remote-tracking spelling bare.
    assert any(spelling == REMOTE_TRACKING for spelling in found), (
        f"no bare `{REMOTE_TRACKING}` among {found} — the `BASE:` assignment is unread"
    )


# --- #462, #463: what the reader counts, driven over one fixture ------------

# Every shape #462 names, in one workflow: a flag in a whole-line comment, a
# flag in a trailing comment, a flag in a shell comment inside a script, a
# `BASE:` under `with:` and one inside a `run: |` block beside the one a
# step's `env:` carries, the workflow's and a job's `env:`, and an empty quoted
# value. Neutral values only (`CONTRIBUTING.md` *House rules*, *No real
# identifiers*).
MISLEADING_WORKFLOW = """\
env:
  BASE: origin/the-workflow
jobs:
  release:
    env:
      BASE: origin/the-job
    steps:
      # --baseline origin/other
      - name: a flag in a trailing comment
        run: x --range foo  # --baseline bar
      - name: one base, and two lines spelled like one
        env:
          BASE: origin/${{ github.base_ref }}
        with:
          BASE: not-a-base-under-with
        run: |
          BASE: not-a-base-inside-run
          # --baseline origin/in-a-script
          y --baseline "$BASE"  # --baseline after-the-command
      - name: an empty base
        run: z --baseline ""
"""


def misleading(tmp_path):
    """MISLEADING_WORKFLOW, written under TMP_PATH and loaded."""
    path = tmp_path / "misleading.yml"
    path.write_text(MISLEADING_WORKFLOW, encoding="utf-8")
    return load(str(path))


def test_a_flag_in_a_comment_is_not_a_base(tmp_path):
    """B1, #462. Whole-line and trailing comments are not code, in the YAML
    or in a script, so neither `origin/other`, `bar`, `origin/in-a-script`
    nor `after-the-command` is read; the flag before the trailing comment
    is."""
    found = base_spellings(misleading(tmp_path))
    for comment in ("origin/other", "bar", "origin/in-a-script", "after-the-command"):
        assert comment not in found, found
    assert "foo" in found, found


def test_only_a_base_keyed_under_env_is_a_base(tmp_path):
    """B2, #462. A `BASE:` under the workflow's, a job's or a step's `env:`
    counts; the one under `with:` and the one inside a `run: |` block do not.
    The whole reading, in order."""
    assert base_spellings(misleading(tmp_path)) == [
        "origin/the-workflow",
        "origin/the-job",
        "foo",
        REMOTE_TRACKING,
        "$BASE",
        "",
    ]


def test_an_empty_base_fails_the_spelling_check_by_name():
    """B3, #463. `--baseline ""` reads as `""`, not `None`, so the check the
    workflow's spellings are held to fails with `AssertionError` naming the
    value, the way every other malformed spelling fails, and never with
    `TypeError`."""
    found = base_spellings(as_workflow({"run": 'z --baseline ""'}))
    assert found == [""], found
    with pytest.raises(AssertionError, match="''"):
        assert_every_base_is_remote_tracking(found)
