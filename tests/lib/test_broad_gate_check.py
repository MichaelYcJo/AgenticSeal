"""`lib/broad_gate_check.py`, the `Test runner` key's grammar and its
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
    @pytest.mark.parametrize(
        "value",
        ["broad gate", "x", "a b  c", "gate (3.12)", "Local", "none", "ci: x", "ci"],
    )
    def test_accepts_a_name_of_one_line_with_no_blank_at_either_end(
        self, tmp_path, value
    ):
        """H2: the value is the check's name as written, inner blanks among
        them, and any value but `local` is one. Seen red with `none` read as no check, as
        an earlier draft of the key did."""
        assert check.declared(config_home(tmp_path, ("Test runner", value))) == (
            value,
            None,
        )

    def test_accepts_no_check_where_no_root_file_or_key_is(self, tmp_path):
        """H2: an absent key, no `config.json` and no root declare no check."""
        assert check.declared("") == (None, None)
        assert check.declared(str(mark_root(tmp_path / "agentory"))) == (None, None)
        assert check.declared(
            config_home(tmp_path, ("Record language", "English"))
        ) == (None, None)

    def test_accepts_the_key_written_as_local_as_it_accepts_an_absent_key(
        self, tmp_path
    ):
        """H2: `local` is the default written out, and reads as no key does.
        Seen red with the `local` comparison removed, which read it as the
        name of a check."""
        absent = check.declared(config_home(tmp_path, ("Record language", "English")))
        written = check.declared(config_home(tmp_path / "w", ("Test runner", "local")))
        assert written == absent == (None, None)

    @pytest.mark.parametrize(
        "value",
        [
            "",
            " ",
            " broad gate",
            "broad gate ",
            "broad gate\n",
            "a\nb",
            "a\r\nb",
            "\tx",
        ],
    )
    def test_refuses_an_empty_value_a_line_break_or_a_blank_at_either_end(
        self, tmp_path, value
    ):
        """H2: each is refused with no name, and never read as `local` or as
        a trimmed name. Seen red with the `strip` comparison removed."""
        name, refusal = check.declared(config_home(tmp_path, ("Test runner", value)))
        assert name is None
        assert refusal.startswith(f"`Test runner` is {value!r}, and its value is")

    def test_refuses_a_key_written_twice(self, tmp_path):
        """H2: a key written twice has no value, not its first."""
        home = config_home(tmp_path, ("Test runner", "a"), ("Test runner", "a"))
        assert check.declared(home) == (
            None,
            "`Test runner` appears 2 times — one value",
        )

    @pytest.mark.parametrize("value, kind", [(False, "boolean"), (1, "number")])
    def test_refuses_a_value_that_is_no_string(self, tmp_path, value, kind):
        """H2: every value of the file is a string, so the off state is
        `local` and not `false`."""
        assert check.declared(config_home(tmp_path, ("Test runner", value))) == (
            None,
            f"`Test runner` holds a JSON {kind}, and its value is a string",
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
