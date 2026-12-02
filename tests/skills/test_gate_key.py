"""`skills/verify/scripts/gate_key.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 2 moved the
units with them. `ROW`, `SUITE_ROW`, `config_of`, `OLD_KEY` and `a_root` are
also read by the gate's own test file, which imports them."""

import json
import os
import pathlib
import re
import sys

import conftest
import pytest
from conftest import (
    census_case,
    config_json,
    git,
    load_module,
    mark_root,
    write,
)

TARGET = "skills/verify/scripts/gate_key.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_key_under_test")

ROW = "Broad gate"
SUITE_ROW = f"{sys.executable} -m pytest -q -p no:cacheprovider tests"


def config_of(row=SUITE_ROW, *more):
    """An `agentory/config.json` with the `Broad gate` key ROW, or none where ROW
    is None, after `Mode` and before each pair of MORE."""
    pairs = [("Mode", "shared")]
    if row is not None:
        pairs.append((ROW, row))
    return config_json(*pairs, *more)


def home_with(tmp_path, text, name="config.json"):
    """An `agentory/` root holding TEXT as its config NAME; its path."""
    write(tmp_path, f"agentory/{name}", text)
    return str(mark_root(tmp_path / "agentory"))


class Test_agentory_home:
    def test_accepts_the_shared_root_and_then_the_local_one(self, tmp_path):
        mark_root(tmp_path / "shared" / "agentory")
        assert gate.agentory_home(str(tmp_path / "shared")) == str(
            tmp_path / "shared" / "agentory"
        )
        local = tmp_path / "local"
        local.mkdir()
        git(local, "init", "-q")
        (local / "agentory").mkdir()
        mark_root(local / ".git" / "agentory")
        assert gate.agentory_home(str(local)) == os.path.normpath(
            str(local / ".git" / "agentory")
        )

    def test_refuses_a_repository_with_neither(self, tmp_path):
        """No `agentory/` at all, and an `agentory/` the project keeps for itself,
        whose README does not open with the marker, are no root to read a
        command from."""
        git(tmp_path, "init", "-q")
        assert gate.agentory_home(str(tmp_path)) is None
        write(tmp_path, "agentory/config.json", config_of("bin/test -q"))
        assert gate.agentory_home(str(tmp_path)) is None


class Test_broad_command:
    def test_accepts_the_rows_value(self, tmp_path):
        """S1. A value holding a pipe is a JSON string like any other, so the
        command reads with the pipe plain and no escape."""
        home = home_with(tmp_path, config_of("bin/test -q | tee out"))
        assert gate.broad_command(home) == "bin/test -q | tee out"

    def test_refuses_no_file_no_row_and_an_empty_value_as_no_command(self, tmp_path):
        assert gate.broad_command(str(tmp_path / "nothing")) is None
        assert gate.broad_command(home_with(tmp_path / "a", config_of(None))) is None
        assert gate.broad_command(home_with(tmp_path / "b", config_of(""))) is None

    @pytest.mark.parametrize(
        "text, said",
        [
            (config_of("a", (ROW, "b")), f"`{ROW}` appears 2 times — one value"),
            (config_of(None, (ROW, ["a"])), f"`{ROW}` holds a JSON array"),
        ],
        ids=["written twice", "not a string"],
    )
    def test_refuses_a_row_written_twice(self, tmp_path, text, said):
        home = home_with(tmp_path, text)
        with pytest.raises(gate.gate_pieces.Refused, match="Nothing ran") as refused:
            gate.broad_command(home)
        assert str(refused.value).startswith(
            f"agentic gate: {os.path.join(home, 'config.json')}: {said}"
        ), refused.value

    @pytest.mark.parametrize(
        "name, data, said",
        [
            ("config.json", b'{"Mode": "\xff\xfe"}\n', "is there and cannot be read"),
            ("config.json", b'{"Broad gate": "x",}\n', "does not parse as JSON"),
        ],
        ids=["undecodable", "unparseable"],
    )
    def test_refuses_a_file_that_will_not_read(self, tmp_path, name, data, said):
        """S2. A file the reader refuses is refused for the gate, in the
        reader's sentence opening with the `config.json` path, so the gate
        exits 2 with nothing run."""
        mark_root(tmp_path / "agentory")
        (tmp_path / "agentory" / name).write_bytes(data)
        path = os.path.join(str(tmp_path / "agentory"), "config.json")
        with pytest.raises(gate.gate_pieces.Refused, match=r"Nothing ran$") as refused:
            gate.broad_command(str(tmp_path / "agentory"))
        assert str(refused.value).startswith(f"agentic gate: {path} "), refused.value
        assert said in str(refused.value), refused.value


def unquoted_flat(text):
    """Runs of whitespace folded to one space, so a phrase a hand-wrap splits
    across two lines still reads as the phrase.

    A block quote's `> ` goes with the wrap it marks: the criterion is a
    two-line quote, and folding without dropping the marker leaves `the exit
    code the > gate reads` — a phrase nobody wrote and nobody can assert.
    """
    unquoted = "\n".join(re.sub(r"^\s*>\s?", "", line) for line in text.splitlines())
    return re.sub(r"\s+", " ", unquoted)


def missing_row_text():
    """The refusal itself, built by the module rather than quoted from it."""
    import importlib.util

    path = os.path.join(ROOT, "skills", "verify", "scripts", "gate_key.py")
    spec = importlib.util.spec_from_file_location("agentic_gate_key_text", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return unquoted_flat(module.missing_row("/agentory"))


class Test_missing_row:
    def test_accepts_a_file_with_no_row_as_a_question_for_a_person(self, tmp_path):
        said = gate.missing_row(home_with(tmp_path, config_of(None)))
        assert f"has no `{ROW}` key, so there is no command to run" in said
        assert "Take it to whoever owns the repository" in said
        assert said.endswith("Nothing ran.")

    def test_refuses_naming_the_config_json_path_the_key_is_missing_from(
        self, tmp_path
    ):
        """The key is missing from `config.json`, the file every command
        reads, so the refusal names that file by its path, which a person
        opens to add the key."""
        home = home_with(tmp_path, config_of(None))
        said = gate.missing_row(home)
        assert f"agentic gate: {os.path.join(home, 'config.json')} has no" in said

    def test_the_absent_row_refusal_says_whose_the_row_is_and_where_it_is_answered(
        self,
    ):
        """The only reader standing in front of this message is a session, so
        it says the command is not that session's to choose. Naming the door
        is what keeps *not this session's* from reading as a dead end — which
        is how a refusal with no route becomes a session filling the key in
        anyway. #1454: the door adds the key alone, since a JSON file carries
        no section beside it."""
        said = missing_row_text()
        assert "not this session's to do" in said
        assert "the key is a thing a person wrote" in said
        assert "/agentic:config" in said
        assert "it shows every key and adds this one —" in said
        assert "with its section" not in said
        assert (
            "`templates/setup/config.md` *The criterion for choosing a value* is what "
            "they choose against"
        ) in said
        assert "(`skills/verify/SKILL.md` *The Inspection Test*)" in said
        assert "Nothing ran" in said


class Test_wholly_substituted:
    @pytest.mark.parametrize(("value", "opener"), [("`x`", "`"), ("$(a (b))", "$(")])
    def test_accepts_a_wrapper_around_the_whole_value(self, value, opener):
        assert gate.wholly_substituted(value) == opener

    @pytest.mark.parametrize(
        "value",
        ["$(a) && b", "$(a) && $(b)", "`a` && `b`", "pytest -n $(nproc)", "plain"],
    )
    def test_refuses_a_pair_that_wraps_a_part(self, value):
        assert gate.wholly_substituted(value) is None


CMD = r"C:\Windows\System32\cmd.exe"
# The key as #448 measured it, with its suite command after a separator.
OLD_KEY = "uvx ruff check . && bin/test -q"
# The `agentory/` root a refusal names, which no case opens.
HOME = "home"
CONFIG_PATH = os.path.join(HOME, "config.json")


def a_root(tmp_path, *directories):
    """A root the command runs in, holding DIRECTORIES and nothing else, so
    no case asks about pytest's working directory."""
    root = tmp_path / "root"
    root.mkdir()
    for name in directories:
        (root / name).mkdir()
    return str(root)


def on_cmd_exe(value, root):
    """`not_as_written`'s answer for VALUE on Windows under `cmd.exe`."""
    return gate.not_as_written(HOME, value, root, windows=True, comspec=CMD)


def not_read_line(char, *words):
    """The line naming WORDS as not read past the first CHAR."""
    listed = " and ".join(f"`{word}`" for word in words)
    return (
        f"agentic gate: the gate stopped reading the `{ROW}` key in {CONFIG_PATH} "
        f"at its first `{char}`, which can move where cmd.exe ends a command, "
        f"so it did not read {listed}. Read as a command name, each starts in a "
        "directory, and cmd.exe would read its `/` as the start of a switch."
    )


class Test_not_as_written:
    @pytest.mark.parametrize(
        "value", ["a && b", "a | tee f", "a & b", "x $(y)", "a &&"]
    )
    def test_accepts_a_value_that_runs_as_it_reads(self, value, tmp_path):
        assert gate.not_as_written(HOME, value, str(tmp_path)) is None

    @pytest.mark.parametrize(
        ("value", "form", "meant"),
        [
            ("`bin/test -q`", "wrapped in backticks", "bin/test -q"),
            ("$(bin/test -q)", "wrapped in `$(…)`", "bin/test -q"),
            ("bin/test -q &", "ends in a single `&`", "bin/test -q"),
        ],
    )
    def test_refuses_a_wrapped_or_backgrounded_value(
        self, value, form, meant, tmp_path
    ):
        said = gate.not_as_written(HOME, f"  {value} ", str(tmp_path))
        assert form in said
        assert f'    as written: "{ROW}": {json.dumps(value)}' in said
        assert f'    as meant:   "{ROW}": {json.dumps(meant)}' in said

    @pytest.mark.parametrize(
        "value", ["`bin/test -q`", "$(bin/test -q)", "bin/test -q &"]
    )
    @pytest.mark.parametrize(
        ("windows", "comspec"),
        [
            (False, None),
            (True, r"C:\Program Files\Git\bin\bash.exe"),
            (True, CMD),
        ],
        ids=["sh", "another-comspec", "cmd-exe"],
    )
    def test_refuses_a_wrapped_value_with_only_its_form_off_as_meant(
        self, tmp_path, value, windows, comspec
    ):
        """The key as meant of a wrapped or backgrounded value is its content
        with the refused form taken off and nothing else, in a root that
        holds `bin/` too. Under `/bin/sh` the `\\` spelling would be another
        name, and on `cmd.exe` the next run refuses `bin/test` by name: the
        key as meant removes the form the refusal names, and no other."""
        root = a_root(tmp_path, "bin")
        said = gate.not_as_written(HOME, value, root, windows, comspec)
        meant = json.dumps("bin/test -q")
        assert f'    as meant:   "{ROW}": {meant}\n' in said, said

    def test_refuses_a_command_name_cmd_exe_reads_as_a_switch(self, tmp_path):
        """#1577, *Scope* item 1. On `cmd.exe`, in a root holding `bin/`,
        `bin/test` is refused with exit 2's message, pinned whole here
        (contract rule 14): the name and its `\\` spelling, why `cmd.exe`
        fails on it, why `/bin/sh` cannot take the other spelling, and the
        key as meant."""
        said = on_cmd_exe(OLD_KEY, a_root(tmp_path, "bin"))
        assert said == (
            f"agentic gate: the `{ROW}` key in {CONFIG_PATH} starts a command name "
            "in a directory with `/`: `bin/test`, and the shell here is cmd.exe, "
            "which reads a `/` in a command name as the start of a switch, so it "
            "runs the part before the `/` as the command, which fails before any "
            "check has run, and the report reads as the suite failing. cmd.exe "
            "runs `bin\\test`, and `/bin/sh` reads that spelling as another name, "
            "so a key run under both shells names its commands with no directory "
            "in front, and hands a script's path to an interpreter as an "
            "argument.\n"
            f'    as written: "{ROW}": "uvx ruff check . && bin/test -q"\n'
            f'    as meant:   "{ROW}": "uvx ruff check . && bin\\\\test -q"\n'
            "Nothing ran, and nothing was repaired: the key is a person's to "
            "write, and a value quietly fixed here would leave the file still "
            "wrong. `templates/setup/config.md` *Broad gate* lists what is "
            "refused and what stays allowed, with the reason for each, and "
            "`/agentic:config` is the door to the key."
        )

    @pytest.mark.parametrize(
        ("windows", "comspec", "directories"),
        [
            (False, None, ("bin",)),
            (True, r"C:\Program Files\Git\bin\bash.exe", ("bin",)),
            (True, CMD, ()),
        ],
        ids=["sh", "another-comspec", "no-bin"],
    )
    def test_accepts_the_name_where_sh_runs_it_or_no_directory_starts_it(
        self, tmp_path, capsys, windows, comspec, directories
    ):
        """The same key under `/bin/sh`, under a Windows `COMSPEC` naming
        another shell, and on `cmd.exe` in a root with no `bin/`: nothing is
        refused and nothing is said."""
        root = a_root(tmp_path, *directories)
        assert gate.not_as_written(HOME, OLD_KEY, root, windows, comspec) is None
        assert capsys.readouterr().err == ""

    @pytest.mark.parametrize("separator", ["&&", "||", "&", "|"])
    def test_refuses_a_name_after_each_separator_word(self, tmp_path, separator):
        said = on_cmd_exe(
            f"uvx ruff check . {separator} bin/test", a_root(tmp_path, "bin")
        )
        meant = json.dumps(f"uvx ruff check . {separator} bin\\test")
        assert f'    as meant:   "{ROW}": {meant}\n' in said, said

    @pytest.mark.parametrize(
        "value", ["call bin/test", "echo bin/test", "uvx ruff check bin/x"]
    )
    def test_accepts_a_name_after_any_other_word(self, tmp_path, value):
        assert on_cmd_exe(value, a_root(tmp_path, "bin")) is None

    @pytest.mark.parametrize("value", ["a&& bin/x", "a &&bin/x", "echo a^&& bin/x"])
    def test_neither_refuses_nor_names_a_name_after_a_glued_separator(
        self, tmp_path, capsys, value
    ):
        """The bound `templates/setup/config.md` *Broad gate* states: a
        separator glued to a word is no separator to the reading, so the
        name after it is neither refused nor named as not read, though
        `cmd.exe` reads it as a command name."""
        assert on_cmd_exe(value, a_root(tmp_path, "bin")) is None
        assert capsys.readouterr().err == ""

    def test_accepts_a_name_with_no_slash_where_a_directory_has_its_name(
        self, tmp_path
    ):
        """Only a name holding a `/` is asked about: `bin -q` names a program,
        however the root's `bin/` is named."""
        assert on_cmd_exe("bin -q && bin", a_root(tmp_path, "bin")) is None

    @pytest.mark.parametrize(
        ("name", "turned"),
        [("/abs/x", "\\abs\\x"), ("./x", ".\\x"), ("../x/y", "..\\x\\y")],
        ids=["empty", "dot", "dot-dot"],
    )
    def test_refuses_a_name_whose_part_is_empty_dot_or_dot_dot(
        self, tmp_path, name, turned
    ):
        """An empty part (a name opening with `/`), `.` and `..` each name a
        directory, in a root that holds none of its own."""
        said = on_cmd_exe(f"{name} -q", a_root(tmp_path))
        assert f'    as meant:   "{ROW}": {json.dumps(f"{turned} -q")}\n' in said, said

    def test_accepts_a_glued_switch_on_a_program_the_root_has_no_directory_for(
        self, tmp_path
    ):
        """`xcopy/e/i` is a program and its switches, and `cmd.exe` runs it
        as written; only the `bin/test` after it is refused."""
        root = a_root(tmp_path, "bin")
        assert on_cmd_exe("xcopy/e/i a b", root) is None
        said = on_cmd_exe("xcopy/e/i a b && bin/test", root)
        meant = json.dumps("xcopy/e/i a b && bin\\test")
        assert f'    as meant:   "{ROW}": {meant}\n' in said, said

    @pytest.mark.parametrize(
        ("value", "char", "unread"),
        [
            ('echo "a && bin/x"', '"', ('bin/x"',)),
            ("echo a^& && bin/x", "^", ("bin/x",)),
            ("echo %X% && bin/x", "%", ("bin/x",)),
            # Each word once, in the order it stands.
            ('echo "a" && bin/x | tools/y && bin/x', '"', ("bin/x", "tools/y")),
            # A name that reaches the cut is named, never refused.
            ("bin/%TOOL% -q", "%", ("bin/%TOOL%",)),
            ('bin/"a b"/x -q', '"', ('bin/"a',)),
            ("bin/x^& && echo", "^", ("bin/x^&",)),
        ],
    )
    def test_names_what_it_did_not_read_and_runs_it_as_written(
        self, tmp_path, capsys, value, char, unread
    ):
        """*Scope* item 2. The reading stops at the first `"`, `^` or `%`, and
        each word that holds it or stands past it that the reading would
        refuse is named on one stderr line, pinned here, and decides
        nothing."""
        assert on_cmd_exe(value, a_root(tmp_path, "bin", "tools")) is None
        assert capsys.readouterr().err == not_read_line(char, *unread) + "\n"

    def test_a_refusal_carries_what_it_did_not_read(self, tmp_path, capsys):
        said = on_cmd_exe('bin/test "a b" && bin/x', a_root(tmp_path, "bin"))
        assert said.startswith(
            f"agentic gate: the `{ROW}` key in {CONFIG_PATH} starts a command name "
            "in a directory with `/`: `bin/test`, and"
        ), said
        assert said.endswith("door to the key.\n" + not_read_line('"', "bin/x")), said
        assert capsys.readouterr().err == ""

    def test_refuses_each_name_and_turns_each_in_the_key_as_meant(self, tmp_path):
        """Several refused names: each is named once with its `\\` spelling,
        and each is turned where it stands, an argument spelt the same left
        as written."""
        value = "bin/a tools/b && tools/b -q | bin/a"
        said = on_cmd_exe(value, a_root(tmp_path, "bin", "tools"))
        assert "`/`: `bin/a` and `tools/b`, and the shell" in said, said
        assert "cmd.exe runs `bin\\a` and `tools\\b`, and" in said, said
        meant = json.dumps("bin\\a tools/b && tools\\b -q | bin\\a")
        assert f'    as meant:   "{ROW}": {meant}\n' in said, said

    def test_refuses_a_name_that_stands_again_past_the_cut_with_one_spelling(
        self, tmp_path
    ):
        """A refused name that stands again past the cut keeps its `/` there,
        and the refusal still gives the one spelling `cmd.exe` runs."""
        said = on_cmd_exe('bin/a "x" && bin/a', a_root(tmp_path, "bin"))
        assert "cmd.exe runs `bin\\a`, and" in said, said
        meant = json.dumps('bin\\a "x" && bin/a')
        assert f'    as meant:   "{ROW}": {meant}\n' in said, said


class Test_cmd_exe_reads:
    @pytest.mark.parametrize("comspec", [None, "", r'"C:\Windows\System32\CMD.EXE"'])
    def test_accepts_windows_with_cmd_exe_or_no_comspec(self, comspec, monkeypatch):
        monkeypatch.delenv("COMSPEC", raising=False)
        assert gate.cmd_exe_reads(True, comspec)

    def test_refuses_another_shell_and_another_platform(self):
        assert not gate.cmd_exe_reads(True, r"C:\msys64\usr\bin\bash.exe")
        assert not gate.cmd_exe_reads(False, "cmd.exe")


test_census = census_case(TARGET)
