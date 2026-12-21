"""`lib/broad_gate_check.py`, the `Broad gate check` key's grammar and its
reading, one class per function. The cases hand `declared` a root written in a
temporary directory, since the function reads `config.json` through
`lib/config.py`."""

import pytest
from conftest import census_case, config_json, load_lib_module, mark_root, write

TARGET = "lib/broad_gate_check.py"

check = load_lib_module("broad_gate_check.py", "broad_gate_check_under_test")


def config_home(tmp_path, *pairs, text=None):
    """The records root, marked, whose `config.json` holds PAIRS, or TEXT as
    it is, as the path `declared` takes."""
    home = mark_root(tmp_path / "agentory")
    write(home, "config.json", text if text is not None else config_json(*pairs))
    return str(home)


class Test_declared:
    @pytest.mark.parametrize("value", ["broad gate", "x", "a b  c", "gate (3.12)"])
    def test_accepts_one_line_with_no_blank_at_either_end(self, tmp_path, value):
        """H2: the name is read as written, inner blanks among them."""
        assert check.declared(config_home(tmp_path, ("Broad gate check", value))) == (
            value,
            None,
        )

    def test_accepts_nothing_declared_where_no_root_file_key_or_value_is(
        self, tmp_path
    ):
        """H2: an absent key, an empty value, no `config.json` and no root
        declare nothing."""
        assert check.declared("") == (None, None)
        assert check.declared(str(mark_root(tmp_path / "agentory"))) == (None, None)
        assert check.declared(
            config_home(tmp_path, ("Record language", "English"))
        ) == (
            None,
            None,
        )
        assert check.declared(config_home(tmp_path, ("Broad gate check", ""))) == (
            None,
            None,
        )

    @pytest.mark.parametrize("value", ["none", ""])
    def test_accepts_the_key_written_off_as_it_accepts_an_absent_key(
        self, tmp_path, value
    ):
        """H2: `none` is the switch written off, and reads as no key does.
        Seen red with the `none` comparison removed, which read it as the
        name of a check."""
        absent = check.declared(config_home(tmp_path, ("Record language", "English")))
        written = check.declared(
            config_home(tmp_path / "w", ("Broad gate check", value))
        )
        assert written == absent == (None, None)

    @pytest.mark.parametrize("value", ["None", "NONE", "no", "off", "false"])
    def test_names_any_other_word_as_a_check(self, tmp_path, value):
        """H2: only `none`, spelt so, is the off state."""
        assert check.declared(config_home(tmp_path, ("Broad gate check", value))) == (
            value,
            None,
        )

    def test_refuses_a_json_boolean_as_no_string(self, tmp_path):
        """H2: every value of the file is a string."""
        assert check.declared(config_home(tmp_path, ("Broad gate check", False))) == (
            None,
            "`Broad gate check` holds a JSON boolean, and its value is a string",
        )

    @pytest.mark.parametrize(
        "value",
        [" ", " broad gate", "broad gate ", "broad gate\n", "a\nb", "a\r\nb", "\tx"],
    )
    def test_refuses_a_value_with_a_line_break_or_a_blank_at_either_end(
        self, tmp_path, value
    ):
        """H2: each is refused with no name, and never read as absent or as
        a trimmed name. Seen red with the `strip` comparison removed."""
        name, refusal = check.declared(
            config_home(tmp_path, ("Broad gate check", value))
        )
        assert name is None
        assert refusal.startswith(f"`Broad gate check` is {value!r}, and its value is")

    def test_refuses_a_key_written_twice(self, tmp_path):
        """H2: a key written twice has no value, not its first."""
        home = config_home(
            tmp_path, ("Broad gate check", "a"), ("Broad gate check", "a")
        )
        assert check.declared(home) == (
            None,
            "`Broad gate check` appears 2 times — one value",
        )

    def test_refuses_a_value_that_is_no_string(self, tmp_path):
        assert check.declared(config_home(tmp_path, ("Broad gate check", 1))) == (
            None,
            "`Broad gate check` holds a JSON number, and its value is a string",
        )

    def test_refuses_a_config_that_will_not_parse_in_the_refusal_of_config(
        self, tmp_path
    ):
        """H2: the refusal is `lib/config.py`'s, opening with the file's
        path."""
        home = config_home(tmp_path, text="{not json")
        name, refusal = check.declared(home)
        assert name is None
        assert refusal.startswith(home) and "does not parse as JSON" in refusal


test_census = census_case(TARGET)
