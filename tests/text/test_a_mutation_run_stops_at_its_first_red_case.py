"""A mutant's run stops at its first failing case (#2157).

A party copies the example it finds, so the examples of `agentic mutate` carry
pytest's `-x`, and `skills/verify/agentic-mutate.md` says what stands in its
place for another runner and what a stopped run does not show.
"""

import pathlib
import re
import shlex

from conftest import ROOT, flat, read

# No TARGET: its cases walk the Markdown files of agents/, skills/, docs/ and templates/ and hold the rule across them and skills/verify/scripts/mutation_check.py.

MUTATE = ("skills", "verify", "agentic-mutate.md")
IMPLEMENT = ("skills", "implement", "SKILL.md")
SCRIPT = ("skills", "verify", "scripts", "mutation_check.py")
TOPS = ("agents", "skills", "docs", "templates")

COMMAND = re.compile(r"^\s*(?:bin/)?agentic mutate\s")


def fenced_examples(text):
    """Each `agentic mutate` command line inside a fenced block of TEXT, a
    line continued by a backslash joined to the next."""
    found, fenced, held = [], False, ""
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced, held = not fenced, ""
            continue
        if not fenced:
            continue
        line, held = held + line, ""
        if line.endswith("\\"):
            held = line[:-1]
        elif COMMAND.match(line):
            found.append(line.strip())
    return found


def examples():
    """`(where, command)` for each example a party copies: the fenced ones of
    the tree's Markdown files, and the batch form of the script's docstring."""
    found = []
    for top in TOPS:
        for path in sorted(pathlib.Path(ROOT, top).rglob("*.md")):
            where = path.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            found += [(where, command) for command in fenced_examples(text)]
    batch = [
        line.strip()
        for line in read(*SCRIPT).split("\n")
        if COMMAND.match(line) and "--replace OLD1" in line
    ]
    assert batch, "the script's docstring shows no batch form"
    return found + [("mutation_check.py", command) for command in batch]


def words_of_tests(command):
    words = shlex.split(command)
    return shlex.split(words[words.index("--tests") + 1])


def test_every_example_a_party_copies_stops_at_the_first_failing_case():
    found = examples()
    wheres = {where for where, _command in found}
    # The two files a party copies from: the reading found them both.
    assert {"/".join(MUTATE), "/".join(IMPLEMENT)} <= wheres, wheres
    for where, command in found:
        assert "-x" in words_of_tests(command), (where, command)


def test_the_tests_help_shows_an_example_that_stops_too():
    source = flat(*SCRIPT)
    shown = re.search(r"""'--tests "(bin/test [^"]+)"'""", source)
    assert shown, "the `--tests` help shows no example"
    assert "-x" in shlex.split(shown.group(1))


def test_the_commands_example_is_the_batch():
    (command,) = fenced_examples(read(*MUTATE))
    words = shlex.split(command)
    assert words.count("--replace") == 2, command
    assert words[words.index("--out") + 1].startswith("<scratch>/"), command
    tests = words_of_tests(command)
    assert "-k" in tests and "no:xdist" in tests, command


def test_the_commands_file_says_what_another_runner_takes():
    text = flat(*MUTATE)
    for said in (
        "One mutant is the same call with one pair.",
        "The flags shown are pytest's",
        "such as `--bail 1` under Vitest or `-failfast` under `go test`",
        "Where the runner has none, the flag is left out, and the verdict is the same.",
    ):
        assert said in text, said


def test_the_commands_file_says_what_a_stopped_run_does_not_show():
    text = flat(*MUTATE)
    for said in (
        "A stopped run shows nothing of the cases after the first red one, so a "
        "run that has to show one named case failing selects that case alone.",
        "A run that has to know every case that notices a mutant leaves the flag out.",
    ):
        assert said in text, said


def test_a_reader_of_an_ended_runs_line_knows_how_to_repair_the_file():
    text = flat(*MUTATE)
    for said in (
        "A `refused:` line on a left copy, and a `not restored` line, name the "
        "copy and say what was written.",
        "The original's bytes follow the copy's first line.",
        "decides from it whether the file needs restoring",
        "removes the copy once the file holds what it should.",
    ):
        assert said in text, said


def test_the_commands_file_points_to_no_list_of_who_runs_it():
    assert "docs/running/what-a-script-gates.md" not in read(*MUTATE)


def test_the_builder_takes_the_runners_flag_and_opens_the_file_first():
    text = flat(*IMPLEMENT)
    assert (
        "with the runner's flag that stops at the first failing case, `-x` "
        "under pytest, in `--tests`"
    ) in text
    assert (
        "Before its first run the builder opens `skills/verify/agentic-mutate.md`"
    ) in text
