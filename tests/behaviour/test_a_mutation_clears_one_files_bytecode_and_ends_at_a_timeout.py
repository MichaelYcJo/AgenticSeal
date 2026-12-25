"""`agentic mutate`: what the builder's rule and the verify skill say of it.

#641, with #129 as its twin. `agents/crafter.md` told the implementer to "clear
`tests/__pycache__` between mutations", which aims at the wrong cache. It
clears the importers, whose bytecode is valid and unchanged, and it misses
the one cache that can be stale -- the one beside the MUTATED file, wherever
that file lives
(`.github/scripts/__pycache__` in #129, `skills/verify/scripts/__pycache__`
in #326). Nothing bounded a mutated run either, and one hung for 32 minutes
(#577).

The cases that run the command stand in `tests/skills/test_mutation_check.py`.
What stays here reads the sentences a session acts on: the
builder's rule in `skills/implement/SKILL.md`, `skills/verify/agentic-mutate.md`,
and the bound both of them state.

**How the script is loaded here.** By path, with an `importlib` spec,
registered in `sys.modules` before it executes, so nothing has to be put on
the path first.
"""

import ast
import importlib.util
import os
import re
import sys

from conftest import ROOT, flat, flattened, read, section

# No TARGET: its cases hold agentic mutate's command and bound across skills/implement/SKILL.md, skills/verify/agentic-mutate.md and the script's constant.

SCRIPT = os.path.join(ROOT, "skills", "verify", "scripts", "mutation_check.py")


def module():
    """The command, loaded from its path and registered first.

    Missing, this raises -- which is how every case below was seen red before
    the script existed (contract rule 15)."""
    spec = importlib.util.spec_from_file_location("agentic_mutation_check", SCRIPT)
    loaded = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = loaded
    spec.loader.exec_module(loaded)
    return loaded


# --- S9 · the definition names the command ----------------------------------


def test_the_builders_rule_names_the_command_and_its_flag():
    """Contract rule 14: the sentence the builder acts on changed, so the
    command it now copies is pinned. *Clear `tests/__pycache__`* cleared the
    importers, whose bytecode is never stale, and missed the mutated file's,
    which is (#129); the command restores and clears for itself. The rule's
    sentences around the command are the proofer's to read. #1628 and #1629
    moved the rule from `agents/crafter.md` to `skills/implement/SKILL.md`,
    where an orchestrator that builds reads it too."""
    builder = flat("skills", "implement", "SKILL.md")
    # The `agentic mutate` command line with its `--replace` and `--tests`
    # arguments, which the builder copies for each unit it mutates.
    # Any runner: the skill ships to repositories with no `bin/test`, so the
    # pattern names none.
    assert re.search(r"agentic mutate \S+ --replace .+? --tests \"", builder), (
        "`skills/implement/SKILL.md` does not show the mutation loop as one "
        "command, with its replacement and the cases it runs"
    )
    # The flag `-p no:xdist`, which the builder adds to the runner where
    # pytest-xdist starts workers by default.
    assert "-p no:xdist" in builder, (
        "the example dropped `-p no:xdist`, which `questions.md` Q1's "
        "measurement put there for a handful of cases"
    )


def test_the_verify_skill_says_what_each_verdict_means():
    """The section a reader opens to learn the command: the command line and
    its verdicts with their exit codes. The section is
    `skills/verify/agentic-mutate.md`'s since #1312, and runs to the end of that
    file; its bound is the next case's."""
    narrow = flattened(
        section(
            read("skills", "verify", "agentic-mutate.md"),
            "## `agentic mutate` asks condition 2 of one unit, one break at a time",
        )
    )
    for said in (
        # The command line a reader copies for the breaks of one file.
        "agentic mutate <file> --replace",
        # The verdicts `skills/verify/scripts/mutation_check.py#RED` and
        # `skills/verify/scripts/mutation_check.py#SURVIVED` print, with the
        # exit codes a caller's `&&` chain acts on.
        "`red`, exit 0",
        "`SURVIVED`, exit 1",
        # The exit code a caller reads as a run that measured nothing.
        "exit 2",
        # The variable the cases inherit, which a case that plants a `.pyc`
        # has to switch off.
        "PYTHONDONTWRITEBYTECODE",
        # The verdict `skills/verify/scripts/mutation_check.py#NO_BASELINE`
        # prints.
        "`no baseline`",
    ):
        assert said in narrow, f"the section does not say {said!r}"


def test_the_default_bound_is_the_one_both_documents_state(tmp_path, monkeypatch):
    """`questions.md` Q4: a value somebody waits on. The constant, the bound a
    call with no `--timeout` actually gets, and the figure the builder and the
    skill are told are one number, so moving one is seen in all three."""
    mc = module()
    seen = {}

    def records(path, old, new, command, *, cwd, timeout):
        seen["timeout"] = timeout
        return mc.RED, "recorded", "", True

    monkeypatch.setattr(mc, "mutation_run", records)
    target = tmp_path / "target.py"
    target.write_text("VALUE = 1\n", encoding="utf-8")
    assert mc.main([str(target), "--replace", "1", "2", "--tests", "x"]) == 0
    assert seen["timeout"] == mc.DEFAULT_TIMEOUT == 300.0
    bound = f"{mc.DEFAULT_TIMEOUT:g}"
    # The bound in seconds, which the builder waits on for a run with no
    # `--timeout`.
    assert f" {bound} s " in flat("skills", "implement", "SKILL.md")
    # The same bound, which a reader of the command's section waits on.
    assert f" {bound} seconds " in flat("skills", "verify", "agentic-mutate.md")


def docstring(name):
    """The module docstring of the script NAME, folded onto one line."""
    source = read("skills", "verify", "scripts", name)
    return flattened(ast.get_docstring(ast.parse(source)))


def test_the_texts_state_the_copy_the_next_start_and_the_two_signals():
    """#1863, S17. The command keeps the original in a copy and a start
    restores a file an ended run left, so a session that reads the verify file
    or the builder's rule learns that a run killed past every handler is
    repaired by the next one, and that neither text still says the original
    lives in memory alone or that nothing is read from git. Where the copy
    stands and the two signals are mechanics no step needs, and #2157 moved
    them to the docstrings."""
    for parts in (
        ("skills", "verify", "agentic-mutate.md"),
        ("skills", "implement", "SKILL.md"),
    ):
        text = flat(*parts)
        assert "copy" in text and "next `agentic mutate`" in text, parts
        assert "SIGKILL" in text, parts
    verify = flat("skills", "verify", "agentic-mutate.md")
    assert "`restored:`" in verify
    assert "Nothing is read from git" not in verify
    assert "restore it from the commit made before the run" not in verify
    place = docstring("mutation_copy.py")
    assert "<git dir>/agentic-mutate/<name>.copy" in place
    command = docstring("mutation_check.py")
    for said in ("SIGTERM", "SIGHUP"):
        assert said in command, f"the script's docstring does not say {said!r}"


def test_the_scripts_docstring_says_whose_grammar_compiles_a_mutant():
    """#2157, H5. A fact that left the verify file and that no docstring
    stated before."""
    assert (
        "The compile uses the grammar of the interpreter running `agentic` and "
        "not the cases', so a construct only one of the two accepts is read "
        "wrongly in one direction or the other."
    ) in docstring("mutation_check.py")


def test_shell_operators_docstring_says_what_blank_space_at_the_ends_does():
    """#2157, H5 and round 1's finding 1. The fact stood in a comment alone."""
    source = read("skills", "verify", "scripts", "mutation_check.py")
    (unit,) = [
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name == "shell_operators"
    ]
    assert (
        "Blank space at either end of `text`, a final newline among it, "
        "separates no two commands and is not read"
    ) in flattened(ast.get_docstring(unit))
