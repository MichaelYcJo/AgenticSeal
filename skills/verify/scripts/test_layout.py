#!/usr/bin/env python3
"""agentic layout: whether each test file stands where the test layout puts it.

  agentic layout --check [paths]         refuse a file that breaks the layout
  agentic layout --pairs [paths]         name two cases of a class that look alike

A test file names the module it tests once, as the first assignment after
its imports, `TARGET = "<tracked path>"`, holds one class per public
top-level function of that module, `Test_<name>`, each with a case named
`test_accepts_...` and one named `test_refuses_...`, and ends with
`test_census = census_case(TARGET)`. `CONTRIBUTING.md`
*The test layout* states the rules; this script is their one reader. It
reads `tests/**/test_*.py` under the repository the first path, or the
current directory, is in.

`--check` refuses, each on a line that opens with `refused:`:

  a TARGET git does not track
  a file whose name is not `test_<stem>.py` for its TARGET, where the stem
  is the module's file name without `.py` and with each hyphen written as
  an underscore, and takes its parent directory's name before it where
  another tracked module outside `tests/` has the same stem
  a file for a `.py` TARGET that does not stand in `tests/<area>/`, where
  the area is TARGET's first directory with a leading dot dropped; a TARGET
  under `tests/`, or with no directory, keeps its file at `tests/`
  a class `Test_<name>` naming no top-level definition of TARGET
  a class lacking a `test_accepts_` case or a `test_refuses_` case
  a file that declares TARGET and does not assign
  `test_census = census_case(TARGET)`
  a non-test top-level function defined byte-identically in two test files,
  or in a test file and `tests/conftest.py`, where one of them declares
  TARGET; the helpers of the paths named are compared with every test file
  and `tests/conftest.py`, whatever the paths name

`Test_module` holds what the module does as a whole and needs no pair. A
file under `tests/e2e/` tests a flow: its classes are scenarios, free-named,
and each keeps the pair. A TARGET that is not a `.py` file is a document,
and its file's name and classes are free.

It prints, on lines that open with `report:`, each file that declares no
TARGET, each twin between two such files, and each public top-level
function of a TARGET that has no class.

`--pairs` prints, for each class, two cases that call the class's function
with equal argument expressions, or whose bodies are equal once every name
and every string constant is replaced by one placeholder. A call with an
argument that reads a name the case assigns or takes as a parameter is not
compared at all: two cases passing a local `source` pass two values, and
the input such a call reads is on disk or in a fixture, where the report
cannot see it. A call with no argument is not compared either, nor one
whose every argument is `[]`, `()`, `{}` or `None`: such a call carries no
input, so any two such calls are equal. Attribute names are kept, so two
cases calling different methods of one object differ.

Exit codes: `--check` 0 when nothing is refused and 1 when something is.
`--pairs` 0 whatever it prints. 2 for either of them: the directory is not
inside a git repository, a path names no file or directory, the arguments do
not parse, or a git command did not start, did not finish within
`lib/gitcmd.py#TIMEOUT` or, listing the tracked files, exited non-zero,
named in one line.
"""

import argparse
import ast
import copy
import os
import posixpath
import sys
import types

# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from; it
# loads `lib/gitcmd.py`, which starts every git command this file runs and
# whose `git_path` spells a path the way git does, `lib/optin.py`, whose
# `toplevel` names the repository, and `lib/console.py`, whose `to_utf8` the
# `__main__` block opens with.
sys.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib"),
)
import sibling

gitcmd = sibling.load("lib/gitcmd.py")
optin = sibling.load("lib/optin.py")
console = sibling.load("lib/console.py")

TARGET_NAME = "TARGET"
MODULE_CLASS = "Test_module"
CLASS_PREFIX = "Test_"
ACCEPTS = "test_accepts_"
REFUSES = "test_refuses_"
E2E = "tests/e2e/"
TESTS = "tests/"


def declared_target(source):
    """The TARGET SOURCE declares, or None where it declares none.

    The declaration is the first statement after the module docstring and
    the imports, assigning one string to `TARGET`. A file whose first
    assignment is another name declares nothing, whatever it assigns later.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    return _declared(tree)


def _declared(tree):
    body = list(tree.body)
    if body and _is_docstring(body[0]):
        body = body[1:]
    while body and isinstance(body[0], (ast.Import, ast.ImportFrom)):
        body = body[1:]
    if not body or not isinstance(body[0], ast.Assign):
        return None
    node = body[0]
    name = node.targets[0]
    if not isinstance(name, ast.Name) or name.id != TARGET_NAME:
        return None
    if not isinstance(node.value, ast.Constant) or not isinstance(
        node.value.value, str
    ):
        return None
    return node.value.value


def _is_docstring(node):
    return (
        isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    )


def _stem(path):
    base = posixpath.basename(path)
    return base.rsplit(".", 1)[0].replace("-", "_")


def file_name_for(target, shipped):
    """The name of the test file for TARGET, or None for a document.

    SHIPPED is every tracked `.py` path outside `tests/`. Where another of
    them has TARGET's stem, the parent directory's name goes before it.
    """
    if not target.endswith(".py"):
        return None
    stem = _stem(target)
    if any(_stem(other) == stem for other in shipped if other != target):
        parent = posixpath.basename(posixpath.dirname(target))
        parent = parent.lstrip(".").replace("-", "_")
        if parent:
            stem = f"{parent}_{stem}"
    return f"test_{stem}.py"


def _area(target):
    """The directory, ending in `/`, that the test file for TARGET stands
    in: `tests/<area>/`, the area TARGET's first directory with a leading
    dot dropped, or `tests/` for a TARGET under `tests/` or with no
    directory."""
    first, _, rest = target.partition("/")
    first = first.lstrip(".")
    if not rest or first + "/" == TESTS:
        return TESTS
    return f"{TESTS}{first}/"


def definitions(source):
    """`{name: "function" | "class"}` for each top-level definition."""
    found = {}
    for node in ast.parse(source).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found[node.name] = "function"
        elif isinstance(node, ast.ClassDef):
            found[node.name] = "class"
    return found


def _helpers(source):
    """`[(name, text)]` for each top-level function not named `test...`,
    its text running from its first decorator to its last line."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    found = []
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if node.name.startswith("test"):
            continue
        # From column 0 of the first decorator's line: the parser's own line
        # count, through `ast.get_source_segment`, places it.
        span = types.SimpleNamespace(
            lineno=min([node.lineno] + [d.lineno for d in node.decorator_list]),
            col_offset=0,
            end_lineno=node.end_lineno,
            end_col_offset=node.end_col_offset,
        )
        found.append((node.name, ast.get_source_segment(source, span)))
    return found


def twins(tests):
    """`[(name, [files])]` for each function `_helpers` finds defined
    byte-identically in two or more of TESTS, `{path: source}`."""
    where = {}
    for rel in sorted(tests):
        for name, text in _helpers(tests[rel]):
            files = where.setdefault((name, text), [])
            if rel not in files:
                files.append(rel)
    return sorted(
        (name, files) for (name, _text), files in where.items() if len(files) > 1
    )


def _test_classes(tree):
    return [
        node
        for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name.startswith("Test")
    ]


def _cases(cls):
    return [
        node
        for node in cls.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test")
    ]


def _missing_kinds(rel, cls):
    names = [case.name for case in _cases(cls)]
    return [
        f"refused: {rel}: class {cls.name} has no {prefix} case"
        for prefix in (ACCEPTS, REFUSES)
        if not any(name.startswith(prefix) for name in names)
    ]


CENSUS_CASE = "test_census = census_case(TARGET)"


def runs_the_censuses(tree):
    """Whether TREE assigns `test_census` a call of `census_case` on
    `TARGET` at its top level, called bare or as `conftest.census_case`."""
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        name, call = node.targets[0], node.value
        if not (isinstance(name, ast.Name) and name.id == "test_census"):
            continue
        if not isinstance(call, ast.Call) or len(call.args) != 1:
            continue
        func = call.func
        called = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
        argument = call.args[0]
        if (
            called == "census_case"
            and isinstance(argument, ast.Name)
            and argument.id == TARGET_NAME
        ):
            return True
    return False


def check(tests, tracked, read, peers=None):
    """`(refused, reported)`, two lists of lines, for TESTS, `{path: source}`.

    TRACKED is the set of paths git tracks, and READ returns a tracked
    path's source or None. PEERS, `{path: source}`, are the files whose
    helpers TESTS' helpers are compared with, TESTS where none are given; a
    twin is judged only where one of its files is in TESTS.
    """
    shipped = sorted(
        p for p in tracked if p.endswith(".py") and not p.startswith(TESTS)
    )
    refused, reported = [], []
    covered = {}
    declared = set()
    for rel in sorted(tests):
        try:
            tree = ast.parse(tests[rel])
        except SyntaxError as exc:
            refused.append(
                f"refused: {rel}: does not parse: {exc.msg} at line {exc.lineno}"
            )
            continue
        target = _declared(tree)
        if target is None:
            reported.append(f"report: {rel}: declares no {TARGET_NAME}")
            continue
        declared.add(rel)
        if not runs_the_censuses(tree):
            refused.append(
                f"refused: {rel}: does not assign {CENSUS_CASE}, "
                f"so no census judges {target}"
            )
        if target not in tracked:
            refused.append(
                f"refused: {rel}: {TARGET_NAME} {target} is not a file git tracks"
            )
            continue
        flow = rel.startswith(E2E)
        module = target.endswith(".py") and not flow
        defs = {}
        if module:
            expected = file_name_for(target, shipped)
            if posixpath.basename(rel) != expected:
                refused.append(
                    f"refused: {rel}: the file for {target} is named {expected}"
                )
            area = _area(target)
            if posixpath.dirname(rel) + "/" != area:
                refused.append(
                    f"refused: {rel}: the file for {target} stands in {area}"
                )
            try:
                defs = definitions(read(target) or "")
            except SyntaxError:
                refused.append(f"refused: {rel}: {TARGET_NAME} {target} does not parse")
                continue
            covered.setdefault(target, (defs, set()))
        for cls in _test_classes(tree):
            if module:
                if cls.name == MODULE_CLASS:
                    continue
                name = (
                    cls.name[len(CLASS_PREFIX) :]
                    if cls.name.startswith(CLASS_PREFIX)
                    else None
                )
                if name not in defs:
                    refused.append(
                        f"refused: {rel}: class {cls.name} names no top-level "
                        f"definition of {target}"
                    )
                    continue
                covered[target][1].add(name)
            elif not flow:
                continue
            refused.extend(_missing_kinds(rel, cls))
    for target in sorted(covered):
        defs, classes = covered[target]
        for name in sorted(defs):
            if (
                defs[name] == "function"
                and not name.startswith("_")
                and name not in classes
            ):
                reported.append(
                    f"report: {target}: function {name} has no class {CLASS_PREFIX}{name}"
                )
    for name, files in twins(peers or tests):
        if not set(files) & set(tests):
            continue
        line = f"{name} is defined byte-identically in {', '.join(files)}"
        if declared.intersection(files):
            refused.append(f"refused: {line}")
        else:
            reported.append(f"report: {line}")
    return refused, reported


class _Normalised(ast.NodeTransformer):
    """Every name and every string constant replaced by one placeholder."""

    def visit_Name(self, node):
        return ast.copy_location(ast.Name(id="_", ctx=node.ctx), node)

    def visit_Constant(self, node):
        if isinstance(node.value, str):
            return ast.copy_location(ast.Constant(value=""), node)
        return node


def _body(case):
    body = copy.deepcopy(case.body)
    module = ast.Module(body=body, type_ignores=[])
    return ast.dump(_Normalised().visit(module))


def _carries_no_input(argument):
    """Whether ARGUMENT, an expression, is `[]`, `()`, `{}` or `None`."""
    if isinstance(argument, (ast.List, ast.Tuple)):
        return not argument.elts
    if isinstance(argument, ast.Dict):
        return not argument.keys
    return isinstance(argument, ast.Constant) and argument.value is None


def _calls(case, function):
    """Each call of FUNCTION in CASE, dumped without its callee, leaving out
    a call with no argument or whose every argument is `[]`, `()`, `{}` or
    `None`, since such a call carries no input and any two such calls are
    equal, and a call whose arguments read a name the case assigns or takes
    as a parameter: two cases passing a local `source` pass two values."""
    local = {arg.arg for arg in ast.walk(case.args) if isinstance(arg, ast.arg)}
    local |= {
        node.id
        for node in ast.walk(case)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    }
    found = set()
    for node in ast.walk(case):
        if not isinstance(node, ast.Call):
            continue
        callee = node.func
        named = (isinstance(callee, ast.Name) and callee.id == function) or (
            isinstance(callee, ast.Attribute) and callee.attr == function
        )
        arguments = ast.Tuple(elts=[*node.args, *node.keywords], ctx=ast.Load())
        reads = {n.id for n in ast.walk(arguments) if isinstance(n, ast.Name)}
        given = not all(
            _carries_no_input(argument)
            for argument in [*node.args, *(keyword.value for keyword in node.keywords)]
        )
        if named and given and not reads & local:
            found.add(
                ast.dump(
                    ast.Call(
                        func=ast.Name(id="_"), args=node.args, keywords=node.keywords
                    )
                )
            )
    return found


def pairs(tests):
    """One line for each two cases of one class in TESTS, `{path: source}`,
    that call the class's function with equal arguments or have bodies equal
    once names and strings are normalised."""
    lines = []
    for rel in sorted(tests):
        try:
            tree = ast.parse(tests[rel])
        except SyntaxError:
            continue
        for cls in _test_classes(tree):
            function = (
                cls.name[len(CLASS_PREFIX) :]
                if cls.name.startswith(CLASS_PREFIX)
                else None
            )
            cases = _cases(cls)
            for i, first in enumerate(cases):
                for second in cases[i + 1 :]:
                    where = f"pair: {rel}::{cls.name}: {first.name} and {second.name}"
                    if function and _calls(first, function) & _calls(second, function):
                        lines.append(f"{where} call {function} with equal arguments")
                    elif _body(first) == _body(second):
                        lines.append(
                            f"{where} have equal bodies once names and strings are normalised"
                        )
    return lines


def _tracked(root):
    result = gitcmd.git(root, "ls-files", "-z", check=True)
    return {path for path in result.stdout.split("\0") if path}


def _read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return None


def _read_tests(root, paths):
    """`{path: source}` for each `test_*.py` at or under PATHS, each path
    relative to ROOT and written with `/`."""
    files = []
    for path in paths:
        if os.path.isfile(path):
            files.append(path)
            continue
        for directory, subdirectories, names in os.walk(path):
            subdirectories[:] = sorted(d for d in subdirectories if d != "__pycache__")
            files += [
                os.path.join(directory, name)
                for name in names
                if name.startswith("test_") and name.endswith(".py")
            ]
    found = {}
    for path in files:
        rel = gitcmd.git_path(os.path.relpath(path, root))
        text = _read(root, rel)
        if text is not None:
            found[rel] = text
    return found


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic layout",
        description="Whether each test file stands where the test layout puts it.",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check", action="store_true", help="refuse what breaks the layout"
    )
    mode.add_argument("--pairs", action="store_true", help="name cases that look alike")
    parser.add_argument(
        "paths", nargs="*", help="files or directories; tests/ when none"
    )
    args = parser.parse_args(argv)
    try:
        return _laid_out(args)
    except gitcmd.Failed as unanswered:
        print(f"agentic layout: {unanswered.line}", flush=True)
        return 2


def _laid_out(args):
    """`main` after its arguments parse: the exit code, having printed
    what it found. A git command that did not answer raises
    `lib/gitcmd.py#Failed`, and `toplevel` raises it rather than read it as
    no repository."""
    first = args.paths[0] if args.paths else os.getcwd()
    start = first if os.path.isdir(first) else os.path.dirname(os.path.abspath(first))
    root = optin.toplevel(start)
    if not root:
        print(f"agentic layout: {start} is not inside a git repository", flush=True)
        return 2
    missing = [path for path in args.paths if not os.path.exists(path)]
    if missing:
        print(
            f"agentic layout: {', '.join(missing)} names no file or directory",
            flush=True,
        )
        return 2
    tests = _read_tests(root, args.paths or [os.path.join(root, "tests")])
    if args.pairs:
        lines = pairs(tests)
        for line in lines:
            print(line)
        print(
            f"agentic layout: {len(tests)} files read, {len(lines)} pairs", flush=True
        )
        return 0
    # Helpers are compared over every test file and `tests/conftest.py`,
    # whatever the paths name; the paths choose the files judged.
    peers = _read_tests(root, [os.path.join(root, "tests")])
    shared = _read(root, "tests/conftest.py")
    if shared is not None:
        peers["tests/conftest.py"] = shared
    refused, reported = check(
        tests,
        _tracked(root),
        lambda rel: _read(root, rel),
        peers=peers,
    )
    for line in refused + reported:
        print(line)
    undeclared = sum(
        1 for line in refused + reported if line.endswith(f"declares no {TARGET_NAME}")
    )
    print(
        f"agentic layout: {len(tests)} files read, {len(refused)} refused, "
        f"{undeclared} declare no {TARGET_NAME}",
        flush=True,
    )
    return 1 if refused else 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
