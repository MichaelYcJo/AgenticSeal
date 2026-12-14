"""A builder that needs the case that failed passes `--out` in the batch call
and opens the mutant's file, and runs no mutant again alone to read it
(#1968, design row A13).

The rule stands in `skills/implement/SKILL.md` *2. Implement test-first, and
let each rule name its test*, in the paragraph that batches the mutants of
one file, and `skills/verify/agentic-mutate.md` states the option's form.
"""

from conftest import flat

# No TARGET: its cases hold the rule across skills/implement/SKILL.md and skills/verify/agentic-mutate.md.

IMPLEMENT = ("skills", "implement", "SKILL.md")
MUTATE = ("skills", "verify", "agentic-mutate.md")


def test_the_builder_passes_out_in_the_batch_call_and_reads_the_file():
    text = flat(*IMPLEMENT)
    assert (
        "passes `--out <directory>` in that call, a directory of its own for the "
        "call under its scratch directory, and opens the mutant's file there, "
        "`<directory>/mutant-<n>.txt`"
    ) in text


def test_the_builder_runs_no_mutant_again_alone_to_read_its_output():
    assert "It runs no mutant again alone to read its output." in flat(*IMPLEMENT)


def test_the_example_of_the_batch_carries_the_option():
    text = flat(*IMPLEMENT)
    example = text[text.index("agentic mutate <file> --replace") :]
    assert '--out "<scratch>/mutants-<file>"' in example[: example.index("```")]


def test_the_commands_document_states_the_file_and_what_it_refuses():
    text = flat(*MUTATE)
    assert "`<directory>/mutant-<n>.txt`" in text
    assert "The file's first line is the line the call printed for the mutant" in text
    assert "is `refused`, exit 2, before the baseline runs" in text
    assert "already holds a file named `mutant-<n>.txt`" in text


def test_the_list_of_what_refused_means_names_the_out_refusal():
    text = flat(*MUTATE)
    assert (
        "a start refused a left copy, which the line names, or `--out` names a "
        "directory the call cannot use), `not restored`"
    ) in text
