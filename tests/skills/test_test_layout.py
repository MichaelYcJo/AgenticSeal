"""`agentic layout` holds the test layout, and these are its cases (#942).

Every case outside `Test_main` reads fixture text handed to the script's
functions, so it builds no repository and runs no git: `check` takes the
tracked paths and a reader of the target's source as arguments. `Test_main`
runs `main`, over a git reading a case replaced or over real git.

Seen red before they were committed (contract rule 15): every case failed
against the tree without the script, and `agentic mutate` broke each refusal
in turn and watched a case of its class fail (the work item's
`trail/phases/phase-1.md`).
"""

import importlib.util
import os

import pytest
from conftest import ROOT, census_case, git_out, write
from test_settle import past_the_bound, unanswered

TARGET = "skills/verify/scripts/test_layout.py"

_SPEC = importlib.util.spec_from_file_location(
    "agentic_test_layout_under_test", os.path.join(ROOT, *TARGET.split("/"))
)
layout = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(layout)

MODULE = "def parse(text):\n    return text\n\n\ndef _helper():\n    pass\n"
TRACKED = {"lib/x.py", "tests/lib/test_x.py"}
PLACED = (
    "import os\n"
    "\n"
    'TARGET = "lib/x.py"\n'
    "\n"
    "\n"
    "class Test_parse:\n"
    "    def test_accepts_text(self):\n"
    '        assert x.parse("a") == 1\n'
    "\n"
    "    def test_refuses_nothing(self):\n"
    '        assert x.parse("") is None\n'
    "\n"
    "\n"
    "class Test_module:\n"
    "    def test_imports(self):\n"
    "        assert os\n"
    "\n"
    "\n"
    "test_census = census_case(TARGET)\n"
)
CENSUS_LINE = "\n\ntest_census = census_case(TARGET)\n"
HELPER = "def read(path):\n    return path\n"
UNDECLARED = "import os\n\n\ndef test_a():\n    assert os\n"


def checked(tests, tracked=TRACKED):
    """`check` over TESTS, the module `MODULE` standing at `lib/x.py`."""
    return layout.check(tests, tracked, {"lib/x.py": MODULE}.get)


class Test_declared_target:
    def test_accepts_the_first_assignment_after_the_imports(self):
        source = '"""Doc."""\n\nimport os\n\nTARGET = "lib/x.py"\nB = 1\n'
        assert layout.declared_target(source) == "lib/x.py"

    def test_refuses_a_target_that_is_not_the_first_assignment(self):
        source = 'import os\n\nreader = "/reader"\nTARGET = "/target"\n'
        assert layout.declared_target(source) is None

    def test_refuses_a_target_that_is_not_a_string(self):
        assert layout.declared_target("import os\nTARGET = 1\n") is None


class Test_file_name_for:
    def test_accepts_a_hyphen_written_as_an_underscore(self):
        shipped = ["lib/some-gate.py", "lib/x.py"]
        name = layout.file_name_for("lib/some-gate.py", shipped)
        assert name == "test_some_gate.py"

    def test_accepts_the_parent_before_a_shared_stem(self):
        shipped = ["lib/config.py", "lib/git/config.py"]
        assert layout.file_name_for("lib/git/config.py", shipped) == (
            "test_git_config.py"
        )

    def test_refuses_to_name_a_document(self):
        assert layout.file_name_for("docs/running/the-run.md", []) is None


class Test_definitions:
    def test_accepts_functions_and_classes_at_the_top(self):
        source = (
            "def a():\n    pass\n\n\nasync def b():\n    pass\n\n\nclass C:\n    pass\n"
        )
        assert layout.definitions(source) == {
            "a": "function",
            "b": "function",
            "C": "class",
        }

    def test_refuses_a_method_a_nested_function_and_an_assignment(self):
        source = (
            "X = 1\n\n\nclass C:\n    def m(self):\n        pass\n\n\n"
            "def a():\n    def inner():\n        pass\n"
        )
        assert layout.definitions(source) == {"C": "class", "a": "function"}


class Test_twins:
    def test_accepts_one_helper_defined_in_two_files(self):
        tests = {"tests/test_a.py": HELPER, "tests/test_b.py": HELPER}
        assert layout.twins(tests) == [("read", ["tests/test_a.py", "tests/test_b.py"])]

    def test_refuses_a_case_a_second_definition_in_one_file_and_a_near_copy(self):
        case = "def test_a():\n    assert 1\n"
        tests = {
            "tests/test_a.py": HELPER + "\n\n" + HELPER + "\n\n" + case,
            "tests/test_b.py": HELPER.replace("return path", "return  path") + case,
        }
        assert layout.twins(tests) == []

    def test_refuses_one_body_under_two_decorators(self):
        tests = {
            "tests/test_a.py": "@pytest.fixture\n" + HELPER,
            "tests/test_b.py": '@pytest.fixture(scope="module")\n' + HELPER,
        }
        assert layout.twins(tests) == []


class Test_check:
    def test_accepts_a_placed_file(self):
        assert checked({"tests/lib/test_x.py": PLACED}) == ([], [])

    def test_accepts_a_function_with_no_class_as_a_report(self):
        module = MODULE + "\n\ndef render(text):\n    return text\n"
        refused, reported = layout.check(
            {"tests/lib/test_x.py": PLACED}, TRACKED, {"lib/x.py": module}.get
        )
        assert refused == []
        assert reported == [
            "report: lib/x.py: function render has no class Test_render"
        ]

    def test_accepts_an_undeclared_file_as_a_report(self):
        tests = {"tests/lib/test_x.py": PLACED, "tests/test_old.py": UNDECLARED}
        assert checked(tests) == ([], ["report: tests/test_old.py: declares no TARGET"])

    def test_accepts_free_names_for_a_flow_and_a_document(self):
        scenario = PLACED.split("\n\nclass Test_module")[0] + CENSUS_LINE
        flow = scenario.replace("class Test_parse", "class TestOneCommit")
        document = PLACED.replace("lib/x.py", "docs/x.md").replace(
            "class Test_parse", "class TestTheHeading"
        )
        tests = {"tests/e2e/commit/test_flow.py": flow, "tests/test_doc.py": document}
        refused, _ = checked(tests, tracked=TRACKED | {"docs/x.md"})
        assert refused == []

    def test_refuses_a_class_that_names_no_function_of_the_target(self):
        tests = {"tests/lib/test_x.py": PLACED.replace("Test_parse", "Test_render")}
        refused, _ = checked(tests)
        assert refused == [
            "refused: tests/lib/test_x.py: class Test_render names no top-level "
            "definition of lib/x.py"
        ]

    def test_refuses_a_class_without_its_refusing_case(self):
        source = PLACED.replace("test_refuses_nothing", "test_accepts_nothing")
        refused, _ = checked({"tests/lib/test_x.py": source})
        assert refused == [
            "refused: tests/lib/test_x.py: class Test_parse has no test_refuses_ case"
        ]

    def test_refuses_a_flow_scenario_without_its_accepting_case(self):
        flow = PLACED.replace("class Test_parse", "class TestOneCommit").replace(
            "test_accepts_text", "test_text"
        )
        refused, _ = checked({"tests/e2e/commit/test_flow.py": flow})
        assert refused == [
            "refused: tests/e2e/commit/test_flow.py: class TestOneCommit has no "
            "test_accepts_ case",
            "refused: tests/e2e/commit/test_flow.py: class Test_module has no "
            "test_accepts_ case",
            "refused: tests/e2e/commit/test_flow.py: class Test_module has no "
            "test_refuses_ case",
        ]

    def test_refuses_a_twin_beside_a_declared_file(self):
        tests = {
            "tests/lib/test_x.py": PLACED + "\n\n" + HELPER,
            "tests/test_old.py": HELPER,
        }
        refused, _ = checked(tests)
        assert refused == [
            "refused: read is defined byte-identically in tests/lib/test_x.py, "
            "tests/test_old.py"
        ]
        _, reported = checked({"tests/test_a.py": HELPER, "tests/test_b.py": HELPER})
        assert (
            "report: read is defined byte-identically in tests/test_a.py, tests/test_b.py"
            in reported
        )

    def test_refuses_a_declared_file_that_runs_no_census(self):
        source = PLACED.replace(CENSUS_LINE, "\n")
        refused, _ = checked({"tests/lib/test_x.py": source})
        assert refused == [
            "refused: tests/lib/test_x.py: does not assign test_census = "
            "census_case(TARGET), so no census judges lib/x.py"
        ]
        other = PLACED.replace("census_case(TARGET)", 'census_case("lib/y.py")')
        assert checked({"tests/lib/test_x.py": other})[0] == refused
        qualified = PLACED.replace("census_case(", "conftest.census_case(")
        assert checked({"tests/lib/test_x.py": qualified}) == ([], [])

    def test_refuses_a_copy_of_a_conftest_helper_in_a_declared_file(self):
        tests = {"tests/lib/test_x.py": PLACED + "\n\n" + HELPER}
        peers = {**tests, "tests/conftest.py": HELPER, "tests/test_a.py": HELPER}
        refused, _ = layout.check(tests, TRACKED, {"lib/x.py": MODULE}.get, peers=peers)
        assert refused == [
            "refused: read is defined byte-identically in tests/conftest.py, "
            "tests/lib/test_x.py, tests/test_a.py"
        ]
        alone = {"tests/conftest.py": HELPER, "tests/test_a.py": HELPER}
        assert layout.check(
            {"tests/lib/test_x.py": PLACED},
            TRACKED,
            {"lib/x.py": MODULE}.get,
            peers={**alone, "tests/lib/test_x.py": PLACED},
        ) == ([], [])

    def test_refuses_a_target_git_does_not_track(self):
        refused, _ = checked(
            {"tests/lib/test_x.py": PLACED}, tracked={"tests/lib/test_x.py"}
        )
        assert refused == [
            "refused: tests/lib/test_x.py: TARGET lib/x.py is not a file git tracks"
        ]

    def test_refuses_a_file_named_for_another_module(self):
        refused, _ = checked({"tests/lib/test_y.py": PLACED})
        assert refused == [
            "refused: tests/lib/test_y.py: the file for lib/x.py is named test_x.py"
        ]

    def test_refuses_a_module_test_file_outside_its_area(self):
        for rel in ("tests/test_x.py", "tests/skills/test_x.py"):
            assert checked({rel: PLACED})[0] == [
                f"refused: {rel}: the file for lib/x.py stands in tests/lib/"
            ]
        # The area is the TARGET's first directory with a leading dot dropped,
        # and a module under `tests/` keeps its file at `tests/`.
        for target, area in (
            (".github/scripts/x.py", "tests/github/"),
            ("tests/x.py", "tests/"),
        ):
            source = PLACED.replace("lib/x.py", target)
            read = {target: MODULE}.get
            misplaced = {"tests/lib/test_x.py": source}
            assert layout.check(misplaced, {target}, read)[0] == [
                f"refused: tests/lib/test_x.py: the file for {target} stands in {area}"
            ]
            assert layout.check({area + "test_x.py": source}, {target}, read) == (
                [],
                [],
            )

    def test_refuses_a_file_that_does_not_parse(self):
        refused, _ = checked({"tests/test_x.py": "def (:\n"})
        assert len(refused) == 1
        assert refused[0].startswith("refused: tests/test_x.py: does not parse")


class Test_pairs:
    @pytest.mark.parametrize(
        "second, why",
        [
            ('x.parse("a") is not None', "call parse with equal arguments"),
            (
                'y.parse("b") == 1',
                "have equal bodies once names and strings are normalised",
            ),
        ],
        ids=["arguments", "bodies"],
    )
    def test_accepts_two_cases_that_look_alike_as_a_pair(self, second, why):
        source = PLACED.replace('x.parse("") is None', second)
        assert layout.pairs({"tests/test_x.py": source}) == [
            f"pair: tests/test_x.py::Test_parse: test_accepts_text and "
            f"test_refuses_nothing {why}"
        ]

    def test_accepts_an_empty_display_beside_an_input_as_a_pair(self):
        source = PLACED.replace('x.parse("a") == 1', 'x.parse("a", []) == 1').replace(
            'x.parse("") is None', 'x.parse("a", []) is None'
        )
        assert layout.pairs({"tests/test_x.py": source}) == [
            "pair: tests/test_x.py::Test_parse: test_accepts_text and "
            "test_refuses_nothing call parse with equal arguments"
        ]

    def test_refuses_two_cases_with_other_arguments_and_other_bodies(self):
        source = PLACED.replace('x.parse("") is None', 'x.parse("b") == 2')
        assert layout.pairs({"tests/test_x.py": source}) == []

    @pytest.mark.parametrize(
        "first, second",
        [
            (
                'text = "a"\n        assert x.parse(text, strict=True) == 1',
                'text = ""\n        assert x.parse(text, strict=True) == 2',
            ),
            ("assert x.parse() == 1", "assert x.parse() == 2"),
            (
                "assert x.parse([], (), strict={}, other=None) == 1",
                "assert x.parse([], (), strict={}, other=None) == 2",
            ),
        ],
        ids=["a-local-of-one-name", "no-argument", "only-empty-displays-and-none"],
    )
    def test_refuses_two_cases_whose_calls_show_no_input(self, first, second):
        source = PLACED.replace('assert x.parse("a") == 1', first).replace(
            'assert x.parse("") is None', second
        )
        assert layout.pairs({"tests/test_x.py": source}) == []


class Test_main:
    """Where two cases call `main` alike, the world differs: a monkeypatched
    `lib/optin.py#toplevel` puts the repository at a fixture directory or
    nowhere, or a git command does not answer."""

    def test_accepts_a_pair_and_exits_zero(self, tmp_path, monkeypatch, capsys):
        (tmp_path / "tests").mkdir()
        source = PLACED.replace('x.parse("") is None', 'x.parse("a") is not None')
        (tmp_path / "tests" / "test_x.py").write_text(source, encoding="utf-8")
        monkeypatch.setattr(layout.optin, "toplevel", lambda start: str(tmp_path))
        assert layout.main(["--pairs"]) == 0
        assert "test_accepts_text and test_refuses_nothing" in capsys.readouterr().out

    def test_refuses_a_misplaced_class_with_exit_one(
        self, tmp_path, monkeypatch, capsys
    ):
        (tmp_path / "tests" / "lib").mkdir(parents=True)
        (tmp_path / "lib").mkdir()
        source = PLACED.replace("Test_parse", "Test_render")
        (tmp_path / "tests" / "lib" / "test_x.py").write_text(source, encoding="utf-8")
        (tmp_path / "lib" / "x.py").write_text(MODULE, encoding="utf-8")
        monkeypatch.setattr(layout.optin, "toplevel", lambda start: str(tmp_path))
        monkeypatch.setattr(layout, "_tracked", lambda root: set(TRACKED))
        assert layout.main(["--check"]) == 1
        out = capsys.readouterr().out
        assert "tests/lib/test_x.py: class Test_render" in out

    def test_refuses_a_path_that_names_nothing(self, capsys):
        missing = os.path.join(ROOT, "tests", "test_no_such_file.py")
        assert layout.main(["--check", missing]) == 2
        assert f"{missing} names no file or directory" in capsys.readouterr().out

    def test_refuses_a_directory_outside_a_repository(self, monkeypatch, capsys):
        monkeypatch.setattr(layout.optin, "toplevel", lambda start: "")
        assert layout.main(["--check"]) == 2
        assert "not inside a git repository" in capsys.readouterr().out

    @pytest.mark.parametrize(
        "words, args",
        [
            (("rev-parse", "--show-toplevel"), ["--check"]),
            (("ls-files", "-z"), ["--check"]),
        ],
        ids=["toplevel", "tracked"],
    )
    def test_refuses_a_git_that_did_not_answer_in_one_line(
        self, tmp_path, monkeypatch, capsys, words, args
    ):
        """#1573: a git command past `lib/gitcmd.py#TIMEOUT` is exit 2 in the
        runner's one line, and a git that hung is not read as no
        repository. Seen red against `test_layout.py` before #1573, which
        raised `subprocess.TimeoutExpired` out of `main`."""
        git_out(tmp_path, "init", "-q")
        write(tmp_path, "tests/test_x.py", PLACED)
        monkeypatch.chdir(tmp_path)
        asked = unanswered(monkeypatch, *words)
        assert layout.main(args) == 2
        out = capsys.readouterr().out
        assert out == f"agentic layout: {past_the_bound(asked[0])}\n", out

    def test_refuses_a_listing_git_refused_in_one_line(
        self, tmp_path, monkeypatch, capsys
    ):
        """#1573: `_tracked` passes `check=True`, so a `git ls-files` that
        exits non-zero, here over an index git cannot read, is exit 2 in
        `lib/gitcmd.py#Exited`'s line, and not a repository read as holding
        no tracked file."""
        git_out(tmp_path, "init", "-q")
        write(tmp_path, "tests/test_x.py", PLACED)
        (tmp_path / ".git" / "index").write_bytes(b"junk")
        monkeypatch.chdir(tmp_path)
        assert layout.main(["--check"]) == 2
        out = capsys.readouterr().out
        assert out.startswith("agentic layout: `git ls-files -z` exited 128: "), out
        assert out.count("\n") == 1, out


test_census = census_case(TARGET)
