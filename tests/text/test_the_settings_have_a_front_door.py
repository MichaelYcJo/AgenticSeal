"""`/agentic:config` — the door to `agentory/config.json`.

Issue #105. Three settings existed when this module was written (#113), and
the only way to see them was to open a file nobody had a reason to open. The
skill is instructions rather than a program, so what is pinned here is what
a reader of it acts on: the keys it names, the commands it routes a change
to and the spelling of a value. The places that resolve the root are the
core's opening paragraph's since #1578, and
`tests/text/test_the_rules_have_one_owner.py` holds the skill's citation of
it. Whether its sentences say the rest is the proofer's to read.

**The skill routes rather than reimplements.** A key that moves files is
`agentic mode`'s work, and a second implementation inside a skill is one
nothing can mutation-test.
"""

import re

import pytest
from conftest import flat, load_lib_module, read, section

CONFIG = load_lib_module("config.py", "agentic_config_for_the_front_door")
TABLES = load_lib_module("tables.py", "agentic_tables_for_the_front_door")

# No TARGET: its cases hold the config door across the config skill, the bootstrap, the config template and the READMEs.

SKILL = ("skills", "config", "SKILL.md")
# The bootstrap is the orchestrator's since #292, in its own file since #1046.
BOOTSTRAP = ("skills", "implement", "bootstrap.md")
TEMPLATE = ("templates", "setup", "config.md")


def test_the_small_change_key_has_one_home_and_every_string_rule_names_it():
    """#1704 and #1725, A7 of their work item's design: the template's
    *Small change* section states the key, its two members with their JSON
    types and defaults, an empty `tests` naming no test, what a member of
    another name and a key that will not read do, and that an earlier
    release's workflow refuses the inspector's `confirms:` line. Every other
    paragraph of the file that names `File length` as the value that is not
    a string names this key beside it. Shown red at the tree before the
    section was written. Whether the section reads as H2 states it is the
    proofer's to read."""
    text = read(*TEMPLATE)
    body = " ".join(section(text, "## Small change").split())
    for fact in (
        # The member a repository sets the bound by, and the tests' globs.
        "| `lines` | a JSON whole number of 1 or more",
        "| `tests` | a JSON array of strings",
        # The glob magic git reads each under.
        "`glob` magic",
        # An empty array, and a member of another name.
        "an empty array names no file a test",
        "decides nothing",
        # A key that will not read gives no count.
        "will not read",
        # The workflow that follows no record, and the earlier release's refusal.
        "`.github/workflows/hygiene.yml`",
        "`confirms:`",
    ):
        assert fact in body, f"*Small change* no longer states {fact!r}"
    stringy = [
        " ".join(p.split())
        for p in text.split("\n\n")
        if "`File length`" in p and "string" in p and not p.startswith("```")
    ]
    assert stringy, "no paragraph of the template names `File length` as no string"
    for paragraph in stringy:
        assert "`Small change`" in paragraph, paragraph


def test_the_rerun_wait_key_is_stated_where_a_person_and_the_orchestrator_read_it():
    """#1906, *Scope* items 5 to 7 of its design: the template's *Rerun wait*
    section states the key's grammar, what the wait does with it and what
    a key that will not read does; the sentence that lists the commands
    printing a refusal at exit 2 names `agentic pr-wait` and `agentic
    pr-merge`; and the orchestrator's step names the key at the wait's limits
    and at exit 1. Whether the sentences read as H1 and H2 state them is the
    proofer's to read."""
    text = read(*TEMPLATE)
    body = " ".join(section(text, "## Rerun wait").split())
    for fact in (
        "one or more of the digits `0` to `9` and no other character",
        "No number is its upper bound",
        "a value past that conversion limit",
        "an absent key, an empty value, no `config.json` and no records root declare nothing",
        "whose `conclusion` is `cancelled`, whose `steps` is an empty list and whose `runner_id` is the number 0",
        "The wait never asks GitHub to rerun anything",
        "`agentic pr-wait <N> --once` reads no key",
    ):
        assert fact in body, f"*Rerun wait* no longer states {fact!r}"
    assert "`agentic pr-wait <N>` and `agentic pr-merge` print the refusal" in " ".join(
        text.split()
    )
    gate = flat("skills", "code-review", "gate-to-pull-request.md")
    assert "`Rerun wait`" in gate, "the orchestrator's step does not name the key"
    assert "no runner took its job" in gate, "the exit 1 row says nothing of the line"


def test_the_test_runner_key_is_stated_with_its_default_its_writer_and_its_costs():
    """#2067, *Scope* item 2 and scenario 11: the template's *Test runner*
    section states that `local` is the default an absent key reads as, that
    any other value is a CI check's name and a mistyped `local` fails loud,
    that "test" stands for what the `Broad gate` command runs, that only a
    person writes a check's name and no party proposes it, that a person's
    merge is held by the ruleset alone, what a key that will not read does,
    and both costs of a pull request workflow run from a pin, with the
    commands that write the workflow again; the key's row in *Each key's
    choices* and the edit item of the config skill say who writes it. Seen red with the sentence on the
    writer deleted. Whether the sentences read as H2 states them is the
    proofer's to read."""
    text = read(*TEMPLATE)
    body = " ".join(section(text, "## Test runner").split())
    for fact in (
        '"Test runner": "local"',
        "`local` is the default, and an absent key reads as it",
        "Any other value is a CI check's name",
        "A mistyped `local` reads as a check's name",
        "so the mistake fails loud and never reads as the default",
        "the lint and the typecheck with the suite",
        "Only a person writes a check's name, after confirming that the check runs what the `Broad gate` command runs",
        "No party of a run writes it or proposes it",
        "The default is `local`",
        'so the default is written `"local"` and not `false`',
        "A person's merge is held only where the base branch's ruleset requires the check",
        "at exit 2 with nothing read of the pull request",
        "refuses the work item's absent `trail/gate.md`",
        "runs its checks from that pin, since no gate record names a release",
        "`agentic pr-checks remove` and then `agentic pr-checks install`",
    ):
        assert fact in body, f"*Test runner* no longer states {fact!r}"
    assert "only a person writes a check's name" in choices_row("Test runner"), (
        "the key's row in *Each key's choices* names no writer"
    )
    skill = flat("skills", "config", "SKILL.md")
    assert "no party of a run proposes one" in skill, "the edit item names no writer"


def test_the_fast_checks_key_is_stated_where_a_builder_and_a_person_read_it():
    """#1981, *Scope* items 1 and 2 of its design: the template's *Fast
    checks* section states the key's grammar, that a command which fixes the
    tree is no value, what an absent key and a key that will not read mean,
    and what an earlier build does; the key's row in *Each key's choices*
    names its default.
    Whether the sentences read as H1 states it is the proofer's to read."""
    text = read(*TEMPLATE)
    body = " ".join(section(text, "## Fast checks").split())
    for fact in (
        "a JSON string holding one shell command line",
        "from the repository's top level",
        "passes at exit 0 and fails at any other code",
        # The value that fixes the tree, which exits 0 whatever it changed.
        "A command that fixes the tree",
        "is no value",
        "an absent `config.json` declare nothing",
        "a key written twice",
        "names the key as not read in its hand-back",
        "every other script read no `Fast checks` key",
        "A build released before this key reads a `config.json` that holds it as one that does not",
    ):
        assert fact in body, f"*Fast checks* no longer states {fact!r}"
    assert "a builder runs nothing over the tree at its hand-back" in choices_row(
        "Fast checks"
    ), "the key's row in *Each key's choices* names no default"


CHOICES_HEADER = ("Key", "Values", "Default", "What each value does", "Section")


def choices_row(key):
    """The cells of KEY's row in the table of `templates/setup/config.md`
    *Each key's choices*, folded to one line."""
    text = section(read(*TEMPLATE), "## Each key's choices")
    rows, _ = TABLES.gfm_table(text, CHOICES_HEADER)
    for _, cells in rows:
        if cells[0].strip() == f"`{key}`":
            return " ".join(" ".join(cells).split())
    raise AssertionError(f"*Each key's choices* has no row for {key!r}")


def table_keys():
    """(keys, refusals) for the table of `templates/setup/config.md` *Each
    key's choices*, the `Key` cell of each row as the one code span it holds,
    and one sentence for each row whose `Key` cell holds anything else."""
    text = section(read(*TEMPLATE), "## Each key's choices")
    rows, refusals = TABLES.gfm_table(text, CHOICES_HEADER)
    keys = []
    for line, cells in rows:
        span = re.fullmatch(r"`([^`]+)`", cells[0].strip())
        if span is None:
            refusals.append(f"line {line}: the `Key` cell is {cells[0]!r}")
        else:
            keys.append(span.group(1))
    return keys, refusals


def test_the_rows_keep_what_the_value_tables_they_replaced_stated():
    """Scope item 2 of #2073: the rows of the keys whose value tables went
    state what those tables stated, which is that a value other than `yes`
    is named as not read by each mark's writer, that an absent mark says
    nothing, and that the ceiling counts the documents of a policy root's
    groups. Seen red with each phrase taken out of its row."""
    for key in ("Pull request inspection mark", "Release note inspection mark"):
        row = choices_row(key)
        # What a person who writes `Yes` is told, and that an absent key is silent.
        assert "such as `Yes`, `on` or `true`" in row, key
        assert "is named as not read" in row, key
        assert "no mark, and nothing is said" in row, key
    # The groups of the policy root, which `agentic fold` reads beside its top level.
    assert "or of one of its groups" in choices_row("Document token ceiling")


def test_reference_specs_keeps_its_grammar_in_its_section():
    """The issue's Asked 1: the sections keep the grammar of their keys, and
    the table's row points at the section. *Reference specs* gives the value
    as directories separated by commas, each with or without a trailing `/`,
    and `none`. Seen red with the sentence deleted."""
    body = " ".join(section(read(*TEMPLATE), "## Reference specs").split())
    for fact in (
        "one or more repository-relative directories, separated by commas",
        "each with or without a trailing `/`",
        "`none` names no reference root",
    ):
        assert fact in body, f"*Reference specs* no longer states {fact!r}"
    assert choices_row("Reference specs").endswith("*Reference specs*")


def test_the_head_counts_pact_signers_among_the_keys_an_absent_value_stops():
    """#2086: the head's lead names `Pact signers` in the pact's own repository
    among the exceptions, as *Pact* and the key's row say `agentic pact`
    refuses the pact at exit 2 there. Seen red with the lead naming four."""
    head = " ".join(read(*TEMPLATE).split("## Each key's choices")[0].split())
    assert (
        "with five exceptions: the two language keys, `Mode` and `Broad gate`, "
        "and `Pact signers` in the pact's own repository" in head
    )
    pact = " ".join(section(read(*TEMPLATE), "## Pact").split())
    assert "Absent or empty: `agentic pact` refuses the pact at exit 2" in pact


def test_the_head_sends_an_absent_key_to_its_row_and_claims_no_one_effect():
    """The head of `templates/setup/config.md` sends every key but the five
    to its row's default, and says of `none` only that the row says what the
    absent key then does: `Pact`'s row says no pact is held elsewhere and
    `File length`'s that no file is named or refused, so the head claims no
    one effect for `none`."""
    head = " ".join(read(*TEMPLATE).split("## Each key's choices")[0].split())
    assert (
        "Every other item reads as the default its row in *Each key's choices* gives, "
        "a value or `none` with what the absent key then does" in head
    )
    assert "leaves the item's feature off" not in head


def test_the_table_and_the_keys_the_code_names_differ_in_no_name():
    """Done when 2 of #2073, H1: a key `lib/config.py#KEYS` names has a row in
    `templates/setup/config.md` *Each key's choices*, and a row names a key
    that module holds, each name once. Seen red with a row deleted and with a
    name added to `KEYS`."""
    keys, refusals = table_keys()
    assert not refusals, refusals
    assert len(keys) == len(set(keys)), f"a key has two rows: {sorted(keys)}"
    names = set(CONFIG.KEYS)
    assert len(CONFIG.KEYS) == len(names), "`KEYS` names a key twice"
    assert not names - set(keys), f"no row names {sorted(names - set(keys))}"
    assert not set(keys) - names, f"`KEYS` does not name {sorted(set(keys) - names)}"


def test_a_read_of_a_key_the_code_does_not_name_raises_naming_it(tmp_path):
    """Done when 2 of #2073: every read of a `config.json` member by its key
    passes `lib/config.py#check_key`, which raises under the suite's
    variable for a key `KEYS` does not name, whichever reader asks, and
    names the key. Seen red against the tree before the check."""
    pairs = [("Mode", "shared")]
    (tmp_path / "config.json").write_text("{", encoding="utf-8")
    for read_it in (
        # A file that will not read refuses before any key is looked at.
        lambda: CONFIG.declared_value(str(tmp_path), "No such key"),
        lambda: CONFIG.config_value(pairs, "No such key"),
        lambda: CONFIG.config_value(None, "No such key"),
        lambda: CONFIG.member_values(pairs, "No such key"),
        lambda: CONFIG.declared_value("", "No such key"),
        lambda: CONFIG.switch("", "No such key", "nothing is drawn"),
    ):
        with pytest.raises(CONFIG.UnnamedKey, match="No such key"):
            read_it()


def test_the_mode_row_is_routed_to_agentic_mode():
    """S2 and S3. `agentic mode` is what the pull-request checks run, so the
    skill hands the move to it."""
    text = flat(*SKILL)
    # The two commands the session runs to move the root, the code spans of
    # the sentence.
    assert "Run `agentic mode local` or `agentic mode shared`" in text, (
        "the skill does not hand the move to the command that owns it"
    )


def test_the_way_back_from_shared_is_spelled():
    """S5. Until the commit, a switch to shared is walked back by unstaging
    the root before `agentic mode local`, so the skill spells that command."""
    text = flat(*SKILL)
    # The command a person types first to walk a switch to shared back.
    assert "git reset -- :/agentory" in text, "the way back is not spelled"


def test_the_bootstrap_names_the_way_back_to_its_own_questions():
    """S7, and scenario 8 of #2073. A person who answers a question in a batch
    has no reason to expect a way back to it, so the setup's last message is
    one line naming the command that shows each key with its choices and
    changes it. Seen red with the sentence deleted."""
    # The sentence that makes the line the setup's last message, which the
    # orchestrator says and a person reads.
    assert (
        "**The last message of the setup is one line: `/agentic:config` shows "
        "each key with its choices and changes it.**"
    ) in flat(*BOOTSTRAP), "the setup's last message names no way back"


def test_step_one_prints_every_row_of_the_table_and_names_the_keys_no_row_names():
    """Scenarios 1 to 4 of #2073. The skill's step 1 opens *Each key's
    choices* in the plugin's template and prints each row, a key the file does
    not carry among them; names a member no row names as a key no item reads;
    and, where the file will not read, prints each row with no current value.
    The skill holds no table of keys of its own. Seen red with each sentence
    deleted. Whether the session prints what the sentences say is the run of
    Done when 1."""
    skill = flat(*SKILL)
    for said in (
        # The table step 1 reads, cited as phase 1's heading spells it.
        "`$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` at *Each key's choices*",
        # Every row, present in the file or not.
        "Print every row of the table: the key, its current value in the file or "
        "that the file does not carry it, the values it takes, and its default",
        # A misspelt member.
        "A member of the file that no row names as a key is printed as a key no "
        "item reads, spelt as written",
        # A file that will not read.
        "print each row's values and default with no current value",
        # The two required keys, by their spelling.
        "`Commit and pull request language` and `Record language`",
    ):
        assert said in skill, f"step 1 no longer says {said!r}"
    assert "| Key | Default | What it governs |" not in skill, (
        "the skill holds a table of keys beside *Each key's choices*"
    )


def test_the_readmes_opening_names_the_command_and_the_root_is_the_templates_text():
    """Scenario 9 of #2073. The prose before the template's first heading
    names `/agentic:config` as what shows and changes the settings, and this
    repository's root README is the template's text. Seen red with the
    sentence deleted."""
    template = read("templates", "setup", "agentory-README.md")
    opening = " ".join(template.split("\n## ")[0].split())
    # The line a person reads in the README's opening, which names the command.
    assert (
        "`/agentic:config` shows each setting with its choices and changes it."
        in opening
    ), "the README's opening names no command that shows the settings"
    assert read("agentory", "README.md") == template, (
        "the root's README is no longer the template's text"
    )


def test_the_skill_says_how_a_quote_or_a_backslash_is_written():
    """#415, as #1454 leaves it. This file is where a person is told to edit
    the value in place, so it is where they meet a value that needs a
    character JSON escapes. The criterion and the two lists stay pointed at
    rather than copied down; this is not one of them — it is how to write
    the value at all.
    """
    text = flat(*SKILL)
    # The escapes `\"` and `\\` a person writes into the value, which the
    # parser turns back into the characters; the code spans are the fact.
    assert '**A `"` or a `\\` in a value is written `\\"` or `\\\\`.**' in text, (
        "the front door does not say how a quote or a backslash is written"
    )


@pytest.mark.parametrize("parts", [("README.md",), ("README.ko.md",)])
def test_both_readmes_list_it(parts):
    """A door nobody is told about is the file all over again."""
    # The command a reader of the README types.
    assert "/agentic:config" in read(*parts), f"{parts[0]} does not list it"
