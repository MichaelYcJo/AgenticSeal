#!/usr/bin/env python3
"""agentic rules: a document's sections with what their tests guard, or every check line read.

  agentic rules <doc>          every heading of DOC, and under each the targets
                            of its `check:` lines, each with the first
                            sentence of its docstring, resolved in the
                            repository the current directory is in
  agentic rules --check        every `check:` line in every rule file read, and
                            each one that is out of grammar or names a target
                            that does not resolve named; each line that opens
                            like one and is not one named as not read
  agentic rules ... --root DIR resolve in DIR instead

A rule's text lives once, as the first sentence of the docstring of the test
that holds it, and a rule file lists its tests by `check:` line. `agentic rules <doc>`
prints the two together so the whole picture reads without a second copy:
nothing is written, committed or generated, because a committed copy would be
a second source and a file every branch rewrites.

The grammar of the line is `skills/settle/rule-changes.md` *A rule has one shape*,
and this module is its one reader. `agentic rules --check` reads every rule file
`RULE_FILES` names, every document of the policy root
`skills/settle/scripts/fold_check.py#documents` lists (`policy_documents`),
and every line a renderer shows in them, inside a rule
paragraph or not. One suite case runs it over the tree, so it is read wherever
the suite runs. At the pull request, `skills/code-review/scripts/chain_check.py`
asks the same reader, through `refused_lines` and `unread_lines`, for each
check line inside a design's `add` or `change` `to`, before the build writes
the line into the policy root.

**It reads one shape.** A check line is `check: ` after any leading spaces.
A line that opens like one and is not one, another case, emphasis, block
markup before the label, a space before the colon, the plural or the old
label `Enforced by`, is printed as `agentic rules: not read: path:line:
heading: why` and decides nothing; whether it meant a check line is
review's to judge. A target wrapped onto the line below is not read either,
and nothing names it: the line below is prose.

**How it errs:** it cannot tell a test that exists from one that asserts the
rule, and a rule written with no `check:` line is read by review alone.

`agentic rules --check` excuses one shape of a pending rule change: a refused
line inside a section that an unsettled design's `remove` with no `from`
takes out is printed as `agentic rules: excused: path:line: heading: why;
<work item> removes this section, by its build or, where no build wrote the
remove, at the settle`, and is no refusal. The designs are read through
`skills/settle/scripts/rule_changes.py#pending`, under `<root>/agentory/threads/`,
the root taken under its own name (`records_root`).
A pending `change`, or a `remove` with a `from`, whose `from` holds the line
excuses nothing, so the line is refused until its operation is written. In local
mode the designs sit under the common git directory, which a CI checkout does
not hold, so no line is excused there.

Exit codes: `agentic rules <doc>` 0 the document was read, whatever its lines say.
`agentic rules --check` 0 every line holds or is excused, whatever lines it did
not read, 1 a line is refused,
each named as `agentic rules: path:line: heading: why`. 2 for either: a file it had to read cannot
be read, a module it reads through is not in the tree, or neither or both of
DOC and `--check` were given.
"""

import argparse
import ast
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from at the
# first module `sibling` is asked for.
sys.path.insert(0, os.path.join(ROOT, "lib"))
SENTENCE = re.compile(r"(.+?[.!?])(?:\s|$)")
# Where a rule is stated, and so where a `check:` line is read, beside the
# policy root's documents, which `fold_check.py#documents` lists.
RULE_FILES = (
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "agents/*.md",
    "skills/*/*.md",
    "templates/*/*.md",
)
LABEL = "check: "
# Markdown block markup, one mark: a heading's `#` run, a list bullet or
# number, a task box, a blockquote's `>`, a table's `|`.
BLOCK_MARK = r"(?:#|[-+*]|[0-9]{1,9}[.)]|\[[ xX]\]|>|\|)"
# A line that opens like a check line: the words in any case, with nothing
# before them but spaces, block markup and emphasis, before a colon with
# spaces around it. Only the one shape, `LABEL` after any leading spaces, is
# read; every other line this matches is named as not read (`NOT_READ`) and
# decides nothing, so whether it meant a check line is review's to judge.
NEAR = re.compile(
    rf"^(?:\s|{BLOCK_MARK})*[*_]*\s*(?:checks?|enforced\s+by)\s*[*_]*\s*:",
    re.IGNORECASE,
)
REFUSED_IN_VALUE = ("::", ",", "—")
MARKER = re.compile(r"[a-z0-9-]+")
EVAL_CASES = "evals/behaviour/"
EVAL_CASE = "case.yaml"
EXPECTED = f"`{LABEL}<targets>`"
NOT_READ = (
    "`{line}` opens like a check line and is not one, so it was not read: "
    f"write {EXPECTED}"
)

# The modules this reads through, each the one reader of its input, as
# `lib/sibling.py#load` names it: the GFM line split, the heading rule, the
# fence and comment rule, the policy root's reader, the resolver of the
# repository, the reader of the rule changes the settle has not yet written,
# and the lister of the policy root's documents.
SIBLINGS = {
    "blocks": "lib/blocks.py",
    "lines": "lib/lines.py",
    "tables": "lib/tables.py",
    "config": "lib/config.py",
    "optin": "lib/optin.py",
    "gitcmd": "lib/gitcmd.py",
    "rule_changes": "skills/settle/scripts/rule_changes.py",
    "fold_check": "skills/settle/scripts/fold_check.py",
}


class Unreadable(Exception):
    """Nothing could be read, and the sentence says why."""


def sibling(key):
    """The module `SIBLINGS[key]` names, as `lib/sibling.py#load` returns
    it. The loader is imported here, at the first module asked for, so a
    run that ends at its usage line loads nothing.

    Where `lib/sibling.py` is absent, the refusal is the loader's sentence
    about it at exit 2, spelt here because the file that holds the
    sentence is the one missing."""
    try:
        import sibling as loader
    except ImportError:
        sys.stderr.write(
            "cannot read "
            + os.path.normpath(os.path.join(ROOT, "lib", "sibling.py"))
            + ", which this command loads. It ships in the plugin beside this "
            "script; a copy of one script taken on its own is not a plugin. "
            "Nothing was read.\n"
        )
        raise SystemExit(2) from None
    return loader.load(SIBLINGS[key])


def shown_lines(text):
    """`[(line, shown, heading)]` for one markdown document: each GFM line
    (`lib/blocks.py#gfm_lines`), whether a renderer shows it outside a
    fence or a comment (`lib/tables.py#unfenced`), and the text of the
    heading it stands under, "" above the first."""
    reader = sibling("lines")
    lines = sibling("blocks").gfm_lines(text)
    shown = {index for index, _ in sibling("tables").unfenced(lines)}
    out, heading = [], ""
    for index, line in enumerate(lines):
        visible = index in shown
        if visible and reader.heading_level(line) is not None:
            heading = line.strip().strip("#").strip()
        out.append((line, visible, heading))
    return out


def check_lines(text):
    """`[(line number, heading, line)]` for every shown line of one markdown
    document that is a `check:` line, `LABEL` after any leading spaces, the
    line with its ends stripped."""
    return [
        (index + 1, heading, line.strip())
        for index, (line, visible, heading) in enumerate(shown_lines(text))
        if visible and line.strip().startswith(LABEL)
    ]


def unread_lines(text):
    """`[(line number, heading, why)]` for every shown line of one markdown
    document that opens like a check line (`NEAR`) and is not one
    (`NOT_READ`). Such a line is not read and decides nothing."""
    return [
        (index + 1, heading, NOT_READ.format(line=line.strip()))
        for index, (line, visible, heading) in enumerate(shown_lines(text))
        if visible and NEAR.match(line) and not line.strip().startswith(LABEL)
    ]


def parse(line):
    """`(targets, why)` for one stripped check line: the targets it names,
    or why it is refused."""
    if not line.startswith(LABEL):
        return [], f"`{line}` is no check line: write {EXPECTED}"
    value = line[len(LABEL) :]
    for symbol in REFUSED_IN_VALUE:
        if symbol in value:
            return [], f"`{symbol}` is no part of a check line: write {EXPECTED}"
    targets = value.split(" ")
    if not all(targets):
        return [], "targets are separated by one space"
    return targets, None


def rule_files(root):
    """`{path: text}` of every rule file in the tree at `root`, by
    `RULE_FILES` and `policy_documents`, its path written with `/`."""
    paths = [
        path
        for pattern in RULE_FILES
        for path in sorted(glob.glob(os.path.join(root, *pattern.split("/"))))
    ]
    paths += [os.path.join(root, *rel.split("/")) for rel in policy_documents(root)]
    out = {}
    for path in paths:
        if os.path.isfile(path):
            rel = sibling("gitcmd").git_path(os.path.relpath(path, root))
            with open(path, encoding="utf-8", errors="replace") as handle:
                out[rel] = handle.read()
    return out


def records_root(root):
    """The `agentory/` root in the tree at `root`, under the root's name,
    `lib/optin.py#HOME`: an unmarked `agentory/` is read under that name, and
    a root in local mode is not in the tree a CI checkout holds."""
    optin = sibling("optin")
    return os.path.join(root, optin.HOME)


def policy_documents(root):
    """The documents of the policy root of the tree at `root`, as
    `skills/settle/scripts/fold_check.py#documents` lists them: its top level
    and each group its index names. Nothing where the policy root is no
    directory, and Unreadable where its index cannot be read."""
    policy = sibling("config").policy_root(records_root(root))
    if not os.path.isdir(os.path.join(root, *policy.split("/"))):
        return []
    fold = sibling("fold_check")
    try:
        return fold.documents(root, policy)
    except fold.Unusable as refused:
        raise Unreadable(str(refused)) from None


def carried_by(decorator):
    """The marker name a `@pytest.mark.rule("<name>")` decorator carries, or
    None for any other decorator."""
    if not (isinstance(decorator, ast.Call) and len(decorator.args) == 1):
        return None
    func, arg = decorator.func, decorator.args[0]
    spelled = []
    while isinstance(func, ast.Attribute):
        spelled.insert(0, func.attr)
        func = func.value
    if not isinstance(func, ast.Name) or [func.id, *spelled] != [
        "pytest",
        "mark",
        "rule",
    ]:
        return None
    if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
        return arg.value
    return None


_markers = {}


def markers(root):
    """`{marker: [(test file, qualified name, docstring)]}` for every test
    under `root` that carries `@pytest.mark.rule("<marker>")`, read once per
    root. A test file is a `test_*.py` outside a directory whose name starts
    with a dot; one that does not parse is Unreadable."""
    if root in _markers:
        return _markers[root]
    found = {}
    for top, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            if not (name.startswith("test_") and name.endswith(".py")):
                continue
            path = os.path.join(top, name)
            rel = sibling("gitcmd").git_path(os.path.relpath(path, root))
            try:
                with open(path, encoding="utf-8") as handle:
                    text = handle.read()
                if "mark.rule(" not in text:
                    continue
                tree = ast.parse(text)
            except (OSError, ValueError, SyntaxError) as error:
                raise Unreadable(
                    f"{rel} could not be read as Python ({type(error).__name__})"
                ) from None
            for qualified, node in definitions(tree):
                for decorator in node.decorator_list:
                    marker = carried_by(decorator)
                    if marker is not None:
                        doc = ast.get_docstring(node)
                        found.setdefault(marker, []).append((rel, qualified, doc))
    _markers[root] = found
    return found


def definitions(tree, prefix=""):
    """`(qualified name, node)` for every function and class in TREE, a
    method named `Class.method`: into an `if`, a `try` or a `with`, as pytest
    collects, and never into a function's body."""
    for node in ast.iter_child_nodes(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            yield prefix + node.name, node
            if isinstance(node, ast.ClassDef):
                yield from definitions(node, f"{prefix}{node.name}.")
        elif not isinstance(node, ast.expr):
            yield from definitions(node, prefix)


def target_problem(root, target):
    """Why one target does not resolve in the tree at `root`, or None where
    it does: a marker some test carries, an eval case directory holding
    `case.yaml`, or a file inside the repository."""
    if MARKER.fullmatch(target):
        if markers(root).get(target):
            return None
        return f"no test carries the marker `{target}`"
    base = os.path.realpath(root)
    if target.startswith(EVAL_CASES) and target.endswith("/"):
        parts = target[len(EVAL_CASES) : -1].split("/")
        if len(parts) != 2 or not all(parts):
            return f"{target} is no eval case: write `{EVAL_CASES}<agent>/<case>/`"
        full = os.path.realpath(os.path.join(base, *target[:-1].split("/")))
        if os.path.commonpath([full, base]) != base:
            return f"{target} is not a path inside the repository"
        if not os.path.isfile(os.path.join(full, EVAL_CASE)):
            return f"{target} holds no {EVAL_CASE}"
        return None
    # Both sides through `realpath`, so a symlink inside the root that opens a
    # file outside it is outside, and a root reached through one is itself.
    full = os.path.realpath(os.path.join(base, *target.split("/")))
    if os.path.commonpath([full, base]) != base:
        return f"{target} is not a path inside the repository"
    if not os.path.exists(full):
        return f"{target} does not exist"
    if not os.path.isfile(full):
        return f"{target} is not a file in the repository"
    return None


def line_problems(root, line):
    """Every reason one stripped check line is refused, empty where it holds."""
    targets, why = parse(line)
    if why:
        return [why]
    return [p for p in (target_problem(root, t) for t in targets) if p]


def refused_lines(root, text):
    """`[(line number, heading, why)]` for each refusal of a check line in one
    markdown TEXT (`check_lines`), its targets resolved in the tree at `root`
    (`line_problems`). `unresolved` reads each rule file through it, and
    `skills/code-review/scripts/chain_check.py` each `add` or `change` `to`
    of a design."""
    return [
        (number, heading, why)
        for number, heading, line in check_lines(text)
        for why in line_problems(root, line)
    ]


def unresolved(root):
    """`(failures, excused, unread, files, lines)`: each refusal in the rule
    files at `root`, as `path:line: heading: why`; each refusal of a line
    inside a section a pending `remove` takes out, the same with `; <work
    item> removes this section, by its build or, where no build wrote the
    remove, at the settle` after it; each
    line that opens like a check line and is not one, the same
    (`unread_lines`); and how many rule files and check lines were read.
    Only that one shape of a pending rule change is excused; the module
    docstring names what is not."""
    found, excused, read, files = [], [], 0, rule_files(root)
    unread = [
        f"{path}:{number}: {heading}: {why}"
        for path, text in files.items()
        for number, heading, why in unread_lines(text)
    ]
    changes = sibling("rule_changes")
    home = records_root(root)
    policy = sibling("config").policy_root(home)
    items = changes.pending(home, policy)
    for path, text in files.items():
        read += len(check_lines(text))
        for number, heading, problem in refused_lines(root, text):
            failure = f"{path}:{number}: {heading}: {problem}"
            item = changes.removed_by(items, path, text, number)
            if item:
                excused.append(
                    f"{failure}; {item} removes this section, by its build or, "
                    "where no build wrote the remove, at the settle"
                )
            else:
                found.append(failure)
    return found, excused, unread, len(files), read


def check(root):
    """Print each refusal, each excused line, each line not read and the
    count read; the exit code is the verdict, and neither an excused line
    nor a line not read is a refusal."""
    found, excused, unread, files, lines = unresolved(root)
    for failure in found:
        print(f"agentic rules: {failure}")
    for line in excused:
        print(f"agentic rules: excused: {line}")
    for line in unread:
        print(f"agentic rules: not read: {line}")
    if found:
        print(
            f"agentic rules: {len(found)} refused in {lines} check lines of {files} rule files."
        )
        return 1
    if excused:
        print(
            f"agentic rules: {len(excused)} excused in {lines} check lines of {files} "
            "rule files, and every other line holds."
        )
        return 0
    print(f"agentic rules: all {lines} check lines in {files} rule files hold.")
    return 0


def first_sentence(doc):
    """The first sentence of a docstring's first paragraph, its whitespace
    folded, or the whole paragraph where it holds no sentence end."""
    paragraph = " ".join(doc.strip().split("\n\n", 1)[0].split())
    found = SENTENCE.match(paragraph)
    return found.group(1) if found else paragraph


def said(doc):
    """What one docstring says it guards, in one line."""
    return first_sentence(doc) if doc else "(no docstring)"


def describe(root, target):
    """The printed lines for one target: what its docstring says it guards,
    or why it says nothing."""
    try:
        problem = target_problem(root, target)
    except Unreadable as error:
        return [f"{target}: does not resolve: {error}"]
    if problem:
        return [f"{target}: does not resolve: {problem}"]
    if MARKER.fullmatch(target):
        return [
            f"{target}: {path} {name}: {said(doc)}"
            for path, name, doc in markers(root)[target]
        ]
    if target.startswith(EVAL_CASES):
        return [f"{target}: an eval case"]
    if not target.endswith(".py"):
        return [f"{target}: (no docstring)"]
    try:
        with open(os.path.join(root, *target.split("/")), encoding="utf-8") as handle:
            doc = ast.get_docstring(ast.parse(handle.read()))
    except (OSError, ValueError, SyntaxError):
        return [f"{target}: (cannot be read as Python)"]
    return [f"{target}: {said(doc)}"]


def render(root, text):
    """The printed walk of one document: each heading, and under it each
    check line's targets described, or a line saying it has none."""
    out, heading, held = [], None, False
    by_number = {number: line for number, _, line in check_lines(text)}
    unread = {number: why for number, _, why in unread_lines(text)}
    reader = sibling("lines")
    for number, (line, visible, _) in enumerate(shown_lines(text), 1):
        stripped = line.strip()
        if visible and reader.heading_level(line) is not None:
            if heading is not None and not held:
                out.append("  (no check line)")
            out += ["", stripped]
            heading, held = stripped, False
            if number in unread:
                out.append(f"  not read, line {number}: {unread[number]}")
            continue
        if number in unread:
            out.append(f"  not read, line {number}: {unread[number]}")
            continue
        if number not in by_number:
            continue
        held = True
        targets, why = parse(by_number[number])
        out.append(f"  check, line {number}:")
        if why:
            out.append(f"    refused: {why}")
        for target in targets:
            out += [f"    {each}" for each in describe(root, target)]
    if heading is not None and not held:
        out.append("  (no check line)")
    return "\n".join(out).lstrip("\n") + "\n"


def main(argv=None):
    """Read DOC and print its walk, or check every rule file with `--check`;
    the exit code says which, as the module docstring lists."""
    # exempt from splitlines: the docstring's first line
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("doc", nargs="?")
    parser.add_argument(
        "--check",
        action="store_true",
        help="read every `check:` line in every rule file",
    )
    parser.add_argument(
        "--root", default=None, help="the repository to resolve in (default: cwd)"
    )
    args = parser.parse_args(argv)
    if args.check == (args.doc is not None):
        sys.stderr.write("agentic rules: name a document, or --check, and not both.\n")
        return 2
    root = os.path.abspath(args.root or os.getcwd())
    try:
        if args.root is None:
            # Typed anywhere inside a repository, the command reads that
            # repository, as `agentic fold` does. `bin/` is on a user's PATH,
            # and the tree this script ships in is the plugin's, not theirs.
            root = sibling("optin").repo_root(root) or root
        if args.check:
            return check(root)
        path = args.doc
        if not os.path.isabs(path):
            path = os.path.join(os.getcwd(), path)
        if not os.path.isfile(path):
            path = os.path.join(root, args.doc)
        try:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        except (OSError, UnicodeDecodeError) as error:
            sys.stderr.write(f"agentic rules: cannot read {args.doc}: {error}.\n")
            return 2
        sys.stdout.write(render(root, text))
    except Unreadable as error:
        sys.stderr.write(f"agentic rules: {error}.\n")
        return 2
    return 0


if __name__ == "__main__":
    # `lib/console.py#STREAMS` owns this answer. The loop is spelt here
    # rather than imported because this script loads the tree's modules only
    # when first asked (`sibling`), so an absent module ends in
    # `lib/sibling.py`'s sentence and exit 2 after the arguments are read.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    sys.exit(main())
