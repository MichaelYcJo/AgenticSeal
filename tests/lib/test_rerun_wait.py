"""`lib/rerun_wait.py`, the `Rerun wait` key's grammar and its reading, one
class per function. The cases hand `declared` a root written in a temporary
directory, since the function reads `config.json` through `lib/config.py`."""

import contextlib
import sys

import pytest
from conftest import census_case, config_json, load_lib_module, mark_root, write

TARGET = "lib/rerun_wait.py"

rerun = load_lib_module("rerun_wait.py", "rerun_wait_under_test")


def root(tmp_path, *pairs, text=None):
    """A marked root whose `config.json` holds PAIRS, or TEXT as it is."""
    home = mark_root(tmp_path / "agentory")
    write(home, "config.json", text if text is not None else config_json(*pairs))
    return str(home)


# The least limit the interpreter accepts is 640 digits, so the cases hold one
# above it.
LIMIT = 700
needs_a_limit = pytest.mark.skipif(
    not hasattr(sys, "set_int_max_str_digits"),
    reason="this interpreter sets no limit on a string of digits",
)


@contextlib.contextmanager
def limited(digits):
    """The interpreter's limit on a string of digits `int` converts set to
    DIGITS for the block, and put back."""
    held = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(digits)
    try:
        yield
    finally:
        sys.set_int_max_str_digits(held)


class Test_declared:
    @pytest.mark.parametrize(
        "value, seconds", [("1", 1), ("300", 300), ("007", 7), ("86400000", 86400000)]
    )
    def test_accepts_a_string_of_digits_naming_one_second_or_more(
        self, tmp_path, value, seconds
    ):
        """H1: no number is the upper bound, and leading zeros read as the number."""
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

    @needs_a_limit
    @pytest.mark.parametrize("value", ["1" * 701, "0" * 1000 + "1"])
    def test_refuses_a_value_past_the_conversion_limit_and_never_raises(
        self, tmp_path, value
    ):
        """H1, G16: a value of digits that `int` refuses is a key that will not
        read, a refusal and no `ValueError`, whatever limit the interpreter
        holds: the case sets it to `LIMIT` digits and asks for a value past
        it, one of significant digits and one of leading zeros. Seen red
        with the `ValueError` let out of `declared`."""
        with limited(LIMIT):
            seconds, refusal = rerun.declared(root(tmp_path, ("Rerun wait", value)))
        assert seconds is None
        assert refusal.startswith(f"`Rerun wait` is {value!r}, and its value is")

    @needs_a_limit
    def test_accepts_a_value_at_the_conversion_limit(self, tmp_path):
        """H1: the last value `int` converts reads as its number, leading zeros
        counted toward the limit."""
        with limited(LIMIT):
            value = "0" * (LIMIT - 1) + "1"
            assert rerun.declared(root(tmp_path, ("Rerun wait", value))) == (1, None)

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
