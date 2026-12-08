"""`lib/rerun_wait.py`, the `Rerun wait` key's grammar and its reading, one
class per function. The cases hand `declared` a root written in a temporary
directory, since the function reads `config.json` through `lib/config.py`."""

import pytest
from conftest import census_case, config_json, load_lib_module, mark_root, write

TARGET = "lib/rerun_wait.py"

rerun = load_lib_module("rerun_wait.py", "rerun_wait_under_test")


def root(tmp_path, *pairs, text=None):
    """A marked root whose `config.json` holds PAIRS, or TEXT as it is."""
    home = mark_root(tmp_path / "agentory")
    write(home, "config.json", text if text is not None else config_json(*pairs))
    return str(home)


class Test_declared:
    @pytest.mark.parametrize(
        "value, seconds", [("1", 1), ("300", 300), ("007", 7), ("86400000", 86400000)]
    )
    def test_accepts_a_string_of_digits_naming_one_second_or_more(
        self, tmp_path, value, seconds
    ):
        """H1: no upper bound, and leading zeros read as the number."""
        assert rerun.declared(root(tmp_path, ("Rerun wait", value))) == (seconds, None)

    def test_accepts_nothing_declared_where_no_root_file_key_or_value_is(
        self, tmp_path
    ):
        """H1: an absent key, an empty value, no `config.json` and no root
        declare nothing."""
        assert rerun.declared("") == (None, None)
        assert rerun.declared(str(mark_root(tmp_path / "agentory"))) == (None, None)
        assert rerun.declared(root(tmp_path, ("Record language", "English"))) == (
            None,
            None,
        )
        assert rerun.declared(root(tmp_path, ("Rerun wait", ""))) == (None, None)

    @pytest.mark.parametrize(
        "value",
        ["0", "00", "-5", "1.5", "5m", " 300", "300 ", "300\n", "3e2", "+5", "٣٠٠"],
    )
    def test_refuses_a_value_outside_the_grammar_naming_the_key(self, tmp_path, value):
        """H1: each is refused with no number, and never read as absent or
        as a nearby number. Seen red with `isdigit` for the grammar, which
        read the Arabic-Indic digits."""
        seconds, refusal = rerun.declared(root(tmp_path, ("Rerun wait", value)))
        assert seconds is None
        assert refusal.startswith(f"`Rerun wait` is {value!r}, and its value is")

    def test_refuses_a_key_written_twice(self, tmp_path):
        """H1: a key written twice has no value, not its first."""
        home = root(tmp_path, ("Rerun wait", "300"), ("Rerun wait", "300"))
        assert rerun.declared(home) == (
            None,
            "`Rerun wait` appears 2 times — one value",
        )

    def test_refuses_a_value_that_is_no_string(self, tmp_path):
        assert rerun.declared(root(tmp_path, ("Rerun wait", 300))) == (
            None,
            "`Rerun wait` holds a JSON number, and its value is a string",
        )

    def test_refuses_a_config_that_will_not_parse_in_the_refusal_of_config(
        self, tmp_path
    ):
        """H1: the refusal is `lib/config.py`'s, opening with the file's
        path."""
        home = root(tmp_path, text="{not json")
        seconds, refusal = rerun.declared(home)
        assert seconds is None
        assert refusal.startswith(home) and "does not parse as JSON" in refusal


test_census = census_case(TARGET)
