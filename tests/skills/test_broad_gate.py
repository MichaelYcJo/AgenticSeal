"""`skills/verify/scripts/broad_gate.py`, one class per function.

Rebuilt from the code by #942's phase 5, and again by #1581's phase 7. The
pure units are driven with text and hand-built records, so no git and no
shell runs under them. Git runs where the unit asks git a question: the
base's resolution over one repository built once for the module, and the
base comparison and the gate's own run over a fixture repository built once
and copied for each case. Each world is one `git fast-import` (`history`).
The cases about what the recorder writes for a session an act ended run a
real pytest with the recorder in a directory with no git, and read the
record back through `read_record`. The gate's own runs are one per kind of
answer it gives a run; where a case's fact is one arm, the other arms are
answered for it (`arms_answered`), and `a_recorded_run`, `a_cleared_run`, the
preflight and the runs of a copied plugin keep every arm real. Each copy is
the reset.

Phase 6 placed the light files' cases here as they stood. The cases of
`not_as_written` that read a command name the way `cmd.exe` does (#1577)
drive the Windows half with the platform passed in as an argument and a root
built for the case; two cases of `run` run the machine's real shell, and only
CI's `windows-latest` leg runs their `cmd.exe` path. The cases of `main` that
run the command run it over a repository with a `feature` branch, built once
(`_clearable_template`) and copied by the cases that write into it.
"""

import argparse
import ast
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys

import conftest
import pytest
from conftest import (
    census_case,
    config_json,
    git,
    git_out,
    load_module,
    mark_root,
    symlink_or_skip,
    write,
)
from conftest import commit_everything_as_e as commit
from test_settle import past_the_bound, unanswered

TARGET = "skills/verify/scripts/broad_gate.py"

ROOT = pathlib.Path(conftest.ROOT)
CHAIN = ROOT / "skills" / "code-review" / "scripts" / "chain_check.py"
READER = ROOT / "lib" / "lines.py"
ITEM = "agentory/threads/1799000001-a-gated-work-item"
# The record's path as the gate prints it: `os.path.relpath`, so with the
# platform's separator.
RECORD_REL = os.path.join(*ITEM.split("/"), "trail", "gate.md")
ROW = "Broad gate"

gate = load_module(ROOT / TARGET, "broad_gate_under_test")
chain = load_module(CHAIN, "chain_check_beside_broad_gate")
stamp = gate.stamp_module()
GATE = str(ROOT / TARGET)
STAMP = str(ROOT / "skills" / "verify" / "scripts" / "stamp.py")


def gate_module():
    """A fresh load of the gate, for the cases that load their own."""
    return load_module(GATE, "agentic_broad_gate_for_cmd")


PASSING_TEST = "def test_one():\n    assert True\n"
FAILING_TEST = "def test_two():\n    assert False, 'planted'\n"
SUITE_ROW = f"{sys.executable} -m pytest -q -p no:cacheprovider tests"
OVERVIEW = (
    "# overview\n\n## Not verified\n\n- nothing\n  why: the fixture verifies nothing\n"
)
# The live session's id. The conftest clears it before each case, and a
# fixture scoped to the module, such as `a_recorded_run`, starts the gate
# before that, so `clean_env` leaves it out of the gate's environment. No
# `GITHUB_` variable is listed: the conftest removes them all at import.
AMBIENT = ("CLAUDE_CODE_SESSION_ID",)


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


def a_record(**fields):
    """A `RunRecord` with FIELDS set and every other field empty."""
    record = gate.RunRecord()
    for name, value in fields.items():
        setattr(record, name, value)
    return record


def jsonl(directory, name, *lines, mtime=None):
    """One record file of NAME under DIRECTORY, a JSON object or raw text per
    line; MTIME, where given, is its modification time in nanoseconds."""
    path = pathlib.Path(directory) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(
        (line if isinstance(line, str) else json.dumps(line)) + "\n" for line in lines
    )
    path.write_text(text, encoding="utf-8")
    if mtime is not None:
        os.utime(path, ns=(mtime, mtime))
    return path


def session(key):
    return {"kind": "session", "key": key}


def a_test(path, outcome="passed", category="passed", when="call"):
    return {
        "kind": "test",
        "nodeid": f"{path}::t",
        "when": when,
        "outcome": outcome,
        "path": path,
        "category": category,
    }


def end(exitstatus=0, stopped=(), unplaced=0):
    return {
        "kind": "end",
        "exitstatus": exitstatus,
        "stopped": None if stopped is None else list(stopped),
        "unplaced": unplaced,
    }


def clean_env():
    return {k: v for k, v in os.environ.items() if k not in AMBIENT}


def history(repo, *commits, head, refs=(), checkout=True):
    """REPO made a repository whose history one `git fast-import` writes;
    the commits' ids, in order.

    Each of COMMITS is `(ref, start, files)`: a commit on REF, a branch name
    or a full ref, whose tree is REF's last commit with FILES, path to text,
    written over it; where REF has no commit yet, its first starts from
    START's last, or is a root where START is None. REFS maps each further
    ref to the number of the commit it names, from 1. HEAD is the branch
    the repository is on, checked out where CHECKOUT. Every commit is e's at
    one fixed time, so a world built on two workers is one history, and the
    whole build is three git processes where a commit made through the
    working tree takes three of its own."""
    repo = pathlib.Path(repo)
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", head)

    def full(ref):
        return ref if ref.startswith("refs/") else f"refs/heads/{ref}"

    def blob(text):
        data = text.encode("utf-8")
        return b"data %d\n%s\n" % (len(data), data)

    stream, started = [], set()
    for n, (ref, start, files) in enumerate(commits, 1):
        stream.append(
            b"commit %s\nmark :%d\n" % (full(ref).encode(), n)
            + b"author e <e@example.com> 1700000000 +0000\n"
            + b"committer e <e@example.com> 1700000000 +0000\n"
            + blob(f"commit {n}")
        )
        if ref not in started and start is not None:
            stream.append(b"from %s\n" % full(start).encode())
        started.add(ref)
        for path, text in files.items():
            stream.append(b"M 100644 inline %s\n" % path.encode() + blob(text))
    for ref, n in dict(refs).items():
        stream.append(b"reset %s\nfrom :%d\n\n" % (ref.encode(), n))
    marks = repo / ".git" / "marks"
    subprocess.run(
        ["git", "-C", str(repo), "fast-import", "--quiet", f"--export-marks={marks}"],
        input=b"".join(stream),
        check=True,
        capture_output=True,
    )
    ids = dict(line.split() for line in marks.read_text(encoding="utf-8").splitlines())
    marks.unlink()
    if checkout:
        git(repo, "reset", "-q", "--hard")
    return [ids[f":{n}"] for n in range(1, len(commits) + 1)]


# --- the module as a whole ------------------------------------------------------


class Test_module:
    def test_a_script_copied_alone_exits_2_and_names_what_it_misses(self, tmp_path):
        """S4 of #1482. A copy of this script taken without its siblings
        exits 2, with the loader's one sentence naming the absent
        `lib/sibling.py` by its path: 2 means nothing was read, and a
        sibling that is not beside the command is that kind. It printed a
        line of its own before."""
        alone = tmp_path / "alone"
        alone.mkdir()
        copy = alone / TARGET.rsplit("/", 1)[1]
        with open(os.path.join(ROOT, *TARGET.split("/")), encoding="utf-8") as f:
            copy.write_text(f.read(), encoding="utf-8")
        repo = tmp_path / "repo"
        repo.mkdir()
        done = subprocess.run(
            [sys.executable, str(copy), "--base", "x"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(repo),
        )
        assert done.returncode == 2, (done.returncode, done.stderr)
        lib = os.path.join(str(alone), "..", "..", "..", "lib", "sibling.py")
        said = gate.sibling.MISSING.format(path=os.path.normpath(lib))
        assert done.stderr == said + "\n", done.stderr

    def test_the_gate_reads_the_given_base_exactly_once(self):
        """Every check asks the resolved commit; `args.base`, the spelling
        the caller typed, is read once, by the resolution, so a consumer
        written later cannot take the unresolved value unseen (#423)."""
        tree = ast.parse((ROOT / TARGET).read_text(encoding="utf-8"))
        reads = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr == "base"
            and isinstance(node.value, ast.Name)
            and node.value.id == "args"
        ]
        assert len(reads) == 1, [node.lineno for node in reads]

    def test_a_file_the_gate_wrote_is_read_by_the_check(self, tmp_path):
        """#1198, *Scope* item 2: the run block the gate appends is the one
        `chain_check.py#broad_gate` reads, through the same reader."""
        path = gate.write_gate_file(str(tmp_path), "abc1234", "def5678")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        (run,) = found.blocks
        assert run.fields[chain.FIELDS.RUN].match["commit"] == "abc1234"


# --- which copy runs ----------------------------------------------------------------


def a_plugin(directory, version):
    write(directory, ".claude-plugin/plugin.json", json.dumps({"version": version}))
    return str(directory)


class Test_shipped_gate:
    def test_accepts_a_tree_that_ships_its_own_copy(self, tmp_path):
        write(tmp_path, gate.GATE_REL, "print('a copy')\n")
        assert gate.shipped_gate(str(tmp_path)) == str(tmp_path / gate.GATE_REL)

    def test_refuses_a_tree_without_one_and_the_running_file_itself(self, tmp_path):
        assert gate.shipped_gate(str(tmp_path)) is None
        assert gate.shipped_gate(str(ROOT)) is None


class Test_plugin_version:
    def test_accepts_the_version_plugin_json_names(self, tmp_path):
        assert gate.plugin_version(a_plugin(tmp_path, "9.8.7")) == "9.8.7"

    def test_refuses_a_file_that_is_missing_or_names_no_version(self, tmp_path):
        assert gate.plugin_version(str(tmp_path)) == "?"
        write(tmp_path, ".claude-plugin/plugin.json", "[1, 2]")
        assert gate.plugin_version(str(tmp_path)) == "?"
        write(tmp_path, ".claude-plugin/plugin.json", "{}")
        assert gate.plugin_version(str(tmp_path)) == "?"


class Test_copy_origin:
    def test_accepts_a_copy_under_the_root_as_the_trees(self, tmp_path):
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        running = str(tmp_path / "repo" / "broad_gate.py")
        assert gate.copy_origin(str(tmp_path / "repo"), plugin, running) == "tree 1.2.3"

    def test_refuses_to_call_a_copy_elsewhere_the_trees(self, tmp_path):
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        running = str(tmp_path / "plugin" / "broad_gate.py")
        assert gate.copy_origin(str(tmp_path / "repo"), plugin, running) == (
            "plugin 1.2.3"
        )
        assert gate.copy_origin(None, plugin, running).startswith("plugin ")


class Test_gate_copy:
    def test_accepts_a_tree_copy_whose_bytes_differ_from_the_invoked(self, tmp_path):
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/gate.py", "mine\n")
        write(tmp_path, "installed/gate.py", "theirs\n")
        running, installed = tmp_path / "repo/gate.py", tmp_path / "installed/gate.py"
        root = str(tmp_path / "repo")
        assert gate.gate_copy(root, plugin, str(running), str(installed)) == (
            "tree 1.2.3"
        )
        assert gate.gate_copy(root, plugin, str(running), None) == "tree 1.2.3"

    def test_refuses_a_copy_outside_the_root_or_one_equal_to_the_invoked(
        self, tmp_path
    ):
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/gate.py", "same\n")
        write(tmp_path, "installed/gate.py", "same\n")
        running, installed = tmp_path / "repo/gate.py", tmp_path / "installed/gate.py"
        root = str(tmp_path / "repo")
        assert gate.gate_copy(root, plugin, str(running), str(installed)) is None
        outside = str(tmp_path / "elsewhere")
        assert gate.gate_copy(outside, plugin, str(running), None) is None


# --- which base -------------------------------------------------------------------


@pytest.fixture(scope="module")
def refs(tmp_path_factory):
    """One repository, read and never written by the cases that take it:
    `base` tracks `other/base`, a remote's copy one commit ahead; `solo` has
    no upstream and `origin/solo` stands one commit ahead of it; `gone`
    exists only as `origin/gone`; and `origin/HEAD` points at `solo`."""
    d = tmp_path_factory.mktemp("refs") / "repo"
    first, second = history(
        d,
        ("base", None, {"a.txt": "1\n"}),
        ("refs/remotes/origin/base", "base", {"a.txt": "2\n"}),
        head="base",
        refs={
            "refs/heads/solo": 1,
            "refs/remotes/other/base": 2,
            "refs/remotes/origin/solo": 2,
            "refs/remotes/origin/gone": 2,
        },
        checkout=False,
    )
    git(d, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/solo")
    # The upstream and the remote written into the config file git reads, as
    # `git config` writes them.
    with open(d / ".git" / "config", "a", encoding="utf-8") as config:
        config.write(
            '[branch "base"]\n\tremote = other\n\tmerge = refs/heads/base\n'
            '[remote "other"]\n\turl = .\n'
            "\tfetch = +refs/heads/*:refs/remotes/other/*\n"
        )
    return str(d), first[:7], second[:7]


def short(repo, rev):
    return git_out(repo, "rev-parse", "--short", rev)


class Test_Base:
    def test_accepts_two_commits_apart_as_moved(self):
        assert gate.Base("base", "aaa1111", "origin/base", "bbb2222").moved
        assert gate.Base("gone", None, "origin/gone", "bbb2222").moved

    def test_refuses_one_commit_as_moved(self):
        assert not gate.Base("base", "aaa1111", "base", "aaa1111").moved


class Test_moved_line:
    def test_accepts_a_base_the_runner_reads_ahead_of_the_local_one(self, refs):
        root = refs[0]
        base = gate.Base(
            "solo", short(root, "solo"), "origin/solo", short(root, "origin/solo")
        )
        line = gate.moved_line(root, base)
        assert line == (
            f"agentic gate: --base solo is {base.given_commit} in this checkout; CI "
            f"reads origin/solo, which is {base.commit} — origin/solo is 1 ahead "
            "and 0 behind solo. Every check below was asked about origin/solo."
        )

    def test_accepts_an_upstream_that_is_not_the_runners_and_names_both(self, refs):
        root = refs[0]
        base = gate.Base(
            "base", short(root, "base"), "other/base", short(root, "other/base")
        )
        line = gate.moved_line(root, base)
        assert "this checkout says base tracks other/base" in line
        assert "not the origin/base a runner reads" in line

    def test_accepts_a_spelling_that_names_no_commit_here(self, refs):
        root, _first, _second = refs
        base = gate.Base("gone", None, "origin/gone", short(root, "origin/gone"))
        assert gate.moved_line(root, base).startswith(
            "agentic gate: --base gone names no commit in this checkout; CI reads"
        )

    def test_accepts_a_spelling_no_runner_could_hold_without_naming_one(self, refs):
        root, _first, _second = refs
        base = gate.Base("@{-1}", None, "other/base", "abc1234")
        line = gate.moved_line(root, base)
        assert "a runner's checkout has no counterpart for @{-1}" in line
        assert "origin/@{-1}" not in line

    def test_refuses_to_print_where_nothing_moved(self, refs):
        root, _first, _second = refs
        commit_of = short(root, "base")
        assert (
            gate.moved_line(root, gate.Base("base", commit_of, "base", commit_of))
            is None
        )


class Test_short_commit:
    def test_accepts_a_revision_naming_a_commit(self, refs):
        root, first, _second = refs
        assert gate.short_commit(root, "base") == short(root, first)

    def test_refuses_a_revision_naming_nothing(self, refs):
        root, _first, _second = refs
        assert gate.short_commit(root, "no-such-ref") is None


class Test_names_a_branch:
    @pytest.mark.parametrize("given", ["base", "release/v1.2.3", "abc1234"])
    def test_accepts_a_spelling_a_branch_could_have(self, refs, given):
        assert gate.names_a_branch(refs[0], given)

    @pytest.mark.parametrize("given", ["HEAD", "HEAD~1", "base@{u}"])
    def test_refuses_a_revision_expression(self, refs, given):
        assert not gate.names_a_branch(refs[0], given)


class Test_a_runner_could_hold:
    def test_accepts_a_remote_ref_name(self, refs):
        assert gate.a_runner_could_hold(refs[0], "origin/base")

    def test_refuses_a_name_no_ref_can_have(self, refs):
        assert not gate.a_runner_could_hold(refs[0], "origin/@{-1}")


class Test_resolve_base:
    def test_accepts_the_upstream_this_checkout_declares(self, refs):
        root, first, second = refs
        base = gate.resolve_base(root, "base")
        assert (base.given, base.ref) == ("base", "other/base")
        assert (base.given_commit, base.commit) == (
            short(root, first),
            short(root, second),
        )

    def test_accepts_origins_ref_where_no_upstream_is_declared(self, refs):
        root, _first, second = refs
        base = gate.resolve_base(root, "solo")
        assert (base.ref, base.commit) == ("origin/solo", short(root, second))

    def test_refuses_to_read_a_revision_expression_through_a_remote(self, refs):
        root, first, _second = refs
        base = gate.resolve_base(root, "HEAD")
        assert (base.ref, base.commit) == ("HEAD", short(root, first))
        assert not base.moved

    def test_refuses_a_base_that_resolves_nowhere(self, refs):
        base = gate.resolve_base(refs[0], "nowhere")
        assert (base.ref, base.commit) == ("nowhere", None)


# --- the row ------------------------------------------------------------------------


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
        with pytest.raises(gate.Refused, match="Nothing ran") as refused:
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
        with pytest.raises(gate.Refused, match=r"Nothing ran$") as refused:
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

    path = os.path.join(ROOT, "skills", "verify", "scripts", "broad_gate.py")
    spec = importlib.util.spec_from_file_location("agentic_broad_gate_text", path)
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


# --- running one check ----------------------------------------------------------------


class Test_Check:
    def test_accepts_a_zero_exit_as_passed_and_quotes_its_lines(self):
        check = gate.Check("x", 0, "a\n\n  \nb  \n", "/k/x.txt")
        assert not check.failed
        assert check.first_lines() == ["a", "b"]

    def test_refuses_a_nonzero_exit_as_passed(self):
        assert gate.Check("x", 3, "", "/k").failed


class Test_run:
    def test_accepts_a_command_and_keeps_both_streams_and_the_exit(self, tmp_path):
        code = "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)"
        check = gate.run(
            "x", [sys.executable, "-c", code], str(tmp_path), str(tmp_path)
        )
        assert (check.code, check.text.split()) == (3, ["out", "err"])
        kept = pathlib.Path(check.path).read_text(encoding="utf-8").splitlines()
        assert kept[1:3] == ["exit 3", ""]

    def test_refuses_the_row_only_under_cmd_exe_and_runs_it_on_the_real_platform(
        self, tmp_path
    ):
        """A fixture with the pair `bin/probe` (sh) and `bin/probe.cmd`, run
        through the real shell of whatever machine this is. Where the shell is
        `cmd.exe`, `bin/probe` is refused naming `bin\\probe`, and `bin\\probe`
        runs under `cmd` and resolves to `bin\\probe.cmd`; only CI's
        `windows-latest` leg runs that half. Elsewhere `bin/probe` is not
        refused and runs under `sh`."""
        repo = tmp_path / "repo"
        (repo / "bin").mkdir(parents=True)
        probe = repo / "bin" / "probe"
        probe.write_text("#!/bin/sh\necho probe ran under sh\n", encoding="utf-8")
        probe.chmod(probe.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        (repo / "bin" / "probe.cmd").write_text(
            "@echo probe ran under cmd\r\n", encoding="utf-8"
        )
        keep = tmp_path / "keep"
        keep.mkdir()
        said = gate.not_as_written(HOME, "bin/probe", str(repo))
        if gate.cmd_exe_reads():
            assert said is not None and "cmd.exe runs `bin\\probe`" in said, said
            row, under = "bin\\probe", "cmd"
        else:
            assert said is None, said
            row, under = "bin/probe", "sh"
        check = gate.run("suite", row, str(repo), str(keep), shell=True)
        kept = (keep / "suite.txt").read_text(encoding="utf-8")
        assert check.code == 0, kept
        assert f"probe ran under {under}" in check.text, kept
        assert f"probe ran under {under}" in kept, kept

    def test_a_switch_against_a_program_runs_on_the_real_platform(self, tmp_path):
        """#596. `where/q cmd`, a program that ships with Windows with a switch
        written straight against it, from a root with no `where` directory, is
        not refused, and run through `run(..., shell=True)` it exits 0: `/q`
        prints nothing and `where` finds `cmd`. Only CI's `windows-latest` leg
        executes it; elsewhere the shell is not `cmd.exe` and the row means
        nothing there."""
        repo = tmp_path / "repo"
        (repo / "bin").mkdir(parents=True)
        if not gate.cmd_exe_reads():
            # On Windows this case exists to run, and a skip there would let the
            # leg's green say nothing: so it fails instead, and a pass on
            # `windows-latest` means it ran.
            assert os.name != "nt", (
                "this is Windows and the shell the gate hands the row to is not "
                "cmd.exe, so the case cannot run the row under cmd.exe"
            )
            pytest.skip("the shell here is not cmd.exe")
        keep = tmp_path / "keep"
        keep.mkdir()
        row = "where/q cmd"
        assert gate.not_as_written(HOME, row, str(repo)) is None
        check = gate.run("suite", row, str(repo), str(keep), shell=True)
        kept = (keep / "suite.txt").read_text(encoding="utf-8")
        assert check.code == 0, kept


class Test_cmd_exe_reads:
    @pytest.mark.parametrize("comspec", [None, "", r'"C:\Windows\System32\CMD.EXE"'])
    def test_accepts_windows_with_cmd_exe_or_no_comspec(self, comspec, monkeypatch):
        monkeypatch.delenv("COMSPEC", raising=False)
        assert gate.cmd_exe_reads(True, comspec)

    def test_refuses_another_shell_and_another_platform(self):
        assert not gate.cmd_exe_reads(True, r"C:\msys64\usr\bin\bash.exe")
        assert not gate.cmd_exe_reads(False, "cmd.exe")


# --- the base comparison ----------------------------------------------------------------


class Test_record_key:
    def test_accepts_the_kind_before_sixteen_hex_digits(self):
        kind, digits = gate.record_key("head").split("-")
        assert kind == "head" and len(digits) == 16 and int(digits, 16) >= 0

    def test_refuses_to_give_two_runs_one_key(self):
        assert len({gate.record_key("base") for _ in range(8)}) == 8


class Test_recording_env:
    def test_accepts_what_the_caller_set_and_adds_the_recorder(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.chdir(tmp_path)
        monkeypatch.setenv("PYTHONPATH", "/theirs")
        monkeypatch.setenv("PYTEST_ADDOPTS", "-q")
        env = gate.recording_env("kept", "head-1")
        assert env["PYTHONPATH"] == os.pathsep.join([gate.RECORDER_DIR, "/theirs"])
        assert env["PYTEST_ADDOPTS"] == f"-q -p {gate.RECORDER}"
        assert env[gate.RECORD_KEY_VARIABLE] == "head-1"
        assert env[gate.RECORD_DIR_VARIABLE] == str(tmp_path / "kept" / "records")
        assert os.path.isdir(env[gate.RECORD_DIR_VARIABLE])

    def test_refuses_to_leave_an_empty_part_where_nothing_was_set(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.delenv("PYTHONPATH", raising=False)
        monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
        env = gate.recording_env(str(tmp_path), "k")
        assert env["PYTHONPATH"] == gate.RECORDER_DIR
        assert env["PYTEST_ADDOPTS"] == f"-p {gate.RECORDER}"


class Test_record_path:
    def test_accepts_a_path_under_the_worktree_as_relative(self, tmp_path):
        assert gate.record_path(str(tmp_path / "t" / "a.py"), str(tmp_path)) == "t/a.py"

    def test_accepts_a_worktree_spelled_through_a_link(self, tmp_path):
        (tmp_path / "real").mkdir()
        symlink_or_skip(tmp_path / "real", tmp_path / "link")
        path = str(tmp_path / "real" / "t.py")
        assert gate.record_path(path, str(tmp_path / "link")) == "t.py"

    def test_refuses_to_name_a_path_outside_relatively(self, tmp_path):
        outside = tmp_path / "other" / "t.py"
        assert gate.record_path(str(outside), str(tmp_path / "w")) == os.path.realpath(
            outside
        )


# The acts after pytest's run loop that turn a red session's row exit into 0
# (#1301, G1 of its frame), each a `tests/conftest.py`. The fourth, a part of
# the row after pytest, is the row's own composition, and `Test_gate` runs it
# through the gate as `ROW_OR_INTERPRETER`.
LATE_ACTS = {
    "late-pytest-exit-0": (
        "import pytest\n\n\n@pytest.hookimpl(trylast=True)\n"
        "def pytest_sessionfinish(session):\n"
        "    pytest.exit('late', returncode=0)\n"
    ),
    "early-exitstatus-0": (
        "import pytest\n\n\n@pytest.hookimpl(tryfirst=True)\n"
        "def pytest_sessionfinish(session):\n"
        "    session.exitstatus = 0\n"
    ),
    "unconfigure-os-exit-0": (
        "import os\n\n\ndef pytest_unconfigure(config):\n    os._exit(0)\n"
    ),
}


def a_stop(stop):
    """A test file whose first test runs STOP and whose second would fail."""
    return (
        "import os\n\nimport pytest\n\n\n"
        f"def test_a():\n    {stop}\n\n\n"
        "def test_b():\n    assert False, 'never reached'\n"
    )


def recorded(tmp_path, files, row=SUITE_ROW):
    """ROW run in a directory holding FILES and no repository, through `run`
    with the recorder loaded, as `gate` runs its row; the check and the
    record `read_record` reads back."""
    root = tmp_path / "root"
    for rel, text in files.items():
        write(root, rel, text)
    keep = tmp_path / "keep"
    keep.mkdir()
    key = gate.record_key("head")
    check = gate.run(
        gate.SUITE,
        row,
        str(root),
        str(keep),
        shell=True,
        env=gate.recording_env(str(keep), key),
    )
    return check, gate.read_record(gate.records_dir(str(keep)), key, str(root))


class Test_read_record:
    @pytest.mark.parametrize("act", list(LATE_ACTS), ids=list(LATE_ACTS))
    def test_refuses_a_red_session_an_act_after_the_run_loop_turned_to_exit_0(
        self, tmp_path, act
    ):
        """S1 and S2 of #1301, over a real pytest. A test fails, and a hook
        after the recorder's raises `pytest.exit(returncode=0)`, a hook before
        it sets the session's exit status, or a `pytest_unconfigure` ends the
        process. The row exits 0, and the record still reads a session that
        ran to its end at exit 1: it did not pass, it stopped nothing, and it
        names the file that failed. `failure_lines` reads such a record as
        `NOT_PASSED_AT_EXIT_0` with no `UNENDED_HERE`, and `Test_gate` runs
        the gate over a red session the row's own composition ends at 0."""
        check, record = recorded(
            tmp_path,
            {
                "tests/test_one.py": PASSING_TEST,
                "tests/test_two.py": FAILING_TEST,
                "tests/conftest.py": LATE_ACTS[act],
            },
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 1, 0)
        assert list(record.failing) == ["tests/test_two.py"]
        assert record.counts == {"failed": 1, "passed": 1}

    def test_refuses_a_session_a_test_ended_with_os_exit_0(self, tmp_path):
        """S2 of #883, over a real pytest. `os._exit(0)` in a test leaves the
        row at 0 with a later test never run, and writes no `end` line: the
        session stopped part-way and did not pass, and no file failed, so
        the gate has nothing to compare at the base."""
        check, record = recorded(
            tmp_path, {"tests/test_stop.py": a_stop("os._exit(0)")}
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 1, 1)
        assert record.failing == {}

    def test_accepts_a_green_session_a_late_hook_exits_with_0(self, tmp_path):
        """S3 of #1301, over a real pytest. A late `pytest_sessionfinish`
        hook runs after the run loop and cannot skip a test, so over a green
        session the record reads a session that passed and stopped
        nothing, and the gate passes it as it passes `a_recorded_run`."""
        check, record = recorded(
            tmp_path,
            {
                "tests/test_one.py": PASSING_TEST,
                "tests/conftest.py": LATE_ACTS["late-pytest-exit-0"],
            },
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 0, 0)
        assert record.counts == {"passed": 1}

    def test_accepts_its_keys_files_in_the_order_they_were_written(self, tmp_path):
        # Written b, c, a, last modified c, a, b, and named a, b, c: the order
        # read is the third, whatever the directory lists first.
        for name, at in (("b", 3), ("c", 1), ("a", 2)):
            jsonl(
                tmp_path,
                f"{name}.jsonl",
                session("k"),
                a_test(f"/w/{name}.py", "failed", "failed"),
                end(1),
                mtime=at * 1_000_000_000,
            )
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert record.sessions == 3
        assert list(record.failing) == ["c.py", "a.py", "b.py"]
        assert record.counts == {"failed": 3}
        assert record.unended == 0

    def test_accepts_one_collection_per_session_however_often_written(self, tmp_path):
        collect = {
            "kind": "collect",
            "nodeid": "t/c.py",
            "outcome": "failed",
            "path": "/w/t/c.py",
        }
        skipped = dict(collect, nodeid="t/s.py", outcome="skipped", path="/w/t/s.py")
        jsonl(tmp_path, "a.jsonl", session("k"), collect, collect, skipped, end(2))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert record.counts == {"error": 1, "skipped": 1}
        assert list(record.failing) == ["t/c.py"]
        assert record.collected == {"t/c.py", "t/s.py"}

    def test_refuses_another_runs_file_and_counts_none_of_it(self, tmp_path):
        jsonl(tmp_path, "a.jsonl", session("other"), a_test("/w/a.py", "failed"), "x")
        jsonl(tmp_path, "b.txt", session("k"))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.sessions, record.unread, record.failing) == (0, 0, {})
        assert gate.read_record(str(tmp_path / "missing"), "k", "/w").sessions == 0

    def test_refuses_to_trust_a_line_that_is_no_object(self, tmp_path):
        jsonl(tmp_path, "a.jsonl", session("k"), "not json", "[1]", "", end(0))
        assert gate.read_record(str(tmp_path), "k", "/w").unread == 2

    @pytest.mark.parametrize(
        "ending",
        [[], [end(0, stopped=["exit"])], [end(2)], [end(0, stopped=None)]],
        ids=["no-end", "stopped", "interrupted", "stopped-unknown"],
    )
    def test_refuses_to_call_a_session_that_stopped_part_way_ended(
        self, tmp_path, ending
    ):
        jsonl(tmp_path, "a.jsonl", session("k"), a_test("/w/a.py"), *ending)
        record = gate.read_record(str(tmp_path), "k", "/w")
        # A session that stopped part-way did not pass either (#1301).
        assert (record.unended, record.unpassed) == (1, 1)

    def test_refuses_to_call_a_session_that_ended_with_exit_1_passed(self, tmp_path):
        """S5 of #1301. An `end` line with `stopped` `[]` passed at exit 0 or
        5 alone: exit 1 adds one to `unpassed` and nothing to `unended`, and a
        stopped session adds one to each."""
        for name, ending in (
            ("a", end(0)),
            ("b", end(5)),
            ("c", end(1)),
            ("d", end(0, stopped=["exit"])),
        ):
            jsonl(tmp_path, f"{name}.jsonl", session("k"), a_test("/w/a.py"), ending)
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.sessions, record.unpassed, record.unended) == (4, 2, 1)

    def test_refuses_to_count_unplaced_reports_of_a_session_that_passed_as_red(
        self, tmp_path
    ):
        jsonl(tmp_path, "a.jsonl", session("k"), end(0, unplaced=2))
        jsonl(tmp_path, "b.jsonl", session("k"), end(1, unplaced=3))
        jsonl(tmp_path, "c.jsonl", session("k"), end(1, unplaced="3"))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.unplaced, record.unplaced_red) == (5, 3)


class Test_failing_files:
    def test_accepts_each_file_once_in_first_seen_order(self):
        text = (
            "FAILED tests/b c.py::t - x\nFAILED tests/a.py::t\n"
            "FAILED tests/b c.py::u - y\n  FAILED not/at/the/start.py::t\n"
        )
        assert gate.failing_files(text) == ["tests/b c.py", "tests/a.py"]

    def test_refuses_a_line_that_is_not_a_failure(self):
        assert gate.failing_files("PASSED tests/a.py::t\nERROR tests/b.py\n") == []


class Test_base_word:
    def test_accepts_a_file_the_base_fails_or_passes(self):
        record = a_record(
            sessions=1, failing={"a.py": None}, collected={"a.py", "b.py"}
        )
        assert gate.base_word(record, 1, "a.py") == gate.ON_BASE
        assert gate.base_word(record, 1, "b.py") == gate.NEW
        assert gate.base_word(a_record(sessions=1), 0, "c.py") == gate.NEW

    def test_refuses_new_where_the_base_did_not_measure_the_file(self):
        assert gate.base_word(a_record(), 0, "a.py") == gate.NO_RECORD
        assert gate.base_word(a_record(sessions=1), 4, "a.py") == (
            gate.NOT_REACHED.format(code=4)
        )

    @pytest.mark.parametrize(
        ("fields", "word"),
        [
            ({"unplaced_red": 2, "unended": 1, "unread": 1}, "UNPLACED_AT_BASE"),
            ({"unended": 3, "unread": 1}, "UNENDED_AT_BASE"),
            ({"unread": 4}, "UNREAD_AT_BASE"),
        ],
    )
    def test_refuses_new_from_a_record_that_left_something_out(self, fields, word):
        record = a_record(sessions=1, collected={"a.py"}, **fields)
        count = next(iter(fields.values()))
        assert gate.base_word(record, 1, "a.py") == getattr(gate, word).format(
            count=count
        )


class Test_words_of_two_runs:
    def test_accepts_a_file_one_run_fails_and_the_other_holds_passing(self):
        """S1 and S4 of #1716: a file the first run fails and the second
        holds passing with nothing left out reads `failing in one run of
        two`, and so does a file the second run alone fails that the first
        holds passing, or never collected in a run that exited 0."""
        first = a_record(sessions=1, failing={"f.py": None}, collected={"f.py", "g.py"})
        second = a_record(
            sessions=1, failing={"g.py": None}, collected={"f.py", "g.py"}
        )
        assert gate.words_of_two_runs(first, 1, second, 1) == {
            "f.py": gate.ONE_OF_TWO,
            "g.py": gate.ONE_OF_TWO,
        }
        late = a_record(sessions=1, failing={"h.py": None}, collected={"h.py"})
        assert gate.words_of_two_runs(a_record(sessions=1), 0, late, 1) == {
            "h.py": gate.ONE_OF_TWO
        }

    @pytest.mark.parametrize(
        ("fields", "code"),
        [
            ({"sessions": 0}, 1),
            ({"collected": set()}, 2),
            ({"unended": 1}, 1),
            ({"unplaced_red": 1}, 1),
            ({"unread": 1}, 0),
            ({"failing": {"f.py": None}}, 1),
        ],
        ids=[
            "no-record",
            "not-collected-at-a-non-zero-exit",
            "stopped-part-way",
            "left-reports-out",
            "unread-line",
            "failed-in-both",
        ],
    )
    def test_refuses_the_word_where_the_other_run_cannot_show_the_file_passing(
        self, fields, code
    ):
        """S2 and S5 of #1716: a file both runs fail, or that the other
        run's record cannot show passing, is sent to the base, which the
        words give as None; the same test holds a file the second run alone
        fails against the first run's record."""
        values = {"sessions": 1, "collected": {"f.py"}}
        values.update(fields)
        other = a_record(**values)
        failing = a_record(sessions=1, failing={"f.py": None}, collected={"f.py"})
        assert gate.words_of_two_runs(failing, 1, other, code) == {"f.py": None}
        if "failing" not in fields:
            assert gate.words_of_two_runs(other, code, failing, 1) == {"f.py": None}


# --- what the report reads --------------------------------------------------------


class Test_suite_counts:
    def test_accepts_the_counts_in_pytests_order_and_words(self):
        record = a_record(
            sessions=1, counts={"weird": 1, "error": 2, "passed": 3, "failed": 1}
        )
        assert gate.suite_counts(record) == "1 failed, 3 passed, 2 errors, 1 weird"

    @pytest.mark.parametrize(
        "fields",
        [{}, {"unread": 1}, {"unplaced": 1}, {"counts": {}}],
        ids=["no-session", "unread", "unplaced", "nothing-counted"],
    )
    def test_refuses_a_count_nobody_can_vouch_for(self, fields):
        values = {"sessions": 1, "counts": {"passed": 1}}
        values.update(fields)
        if not fields:
            values["sessions"] = 0
        assert gate.suite_counts(a_record(**values)) is None


def a_round(*verdicts):
    """A round record in `templates/records/sdd-round.md`'s shape, one finding per
    `verdict:` value, each closed by a close block reading it, none where it
    is `open`."""
    fence = "`" * 3
    found = "".join(
        f"### {n}. x\n\n{fence}iadd\nseverity: should\nlocation: `a:{n}`\n"
        f"evidence: read `a:{n}`\n{fence}\n\nwhy\n\n"
        + (
            ""
            if verdict == "open"
            else f"{fence}iadd\nverdict: {verdict}\nanswer:\n{fence}\n\n"
        )
        for n, verdict in enumerate(verdicts, 1)
    )
    return (
        "# r — review round 1\n\n"
        f"{fence}iadd\ntarget: abc1234 against base\n{fence}\n\n## Findings\n\n{found}"
        "## Probes\n\n| Command | Result |\n|---|---|\n"
    )


# A run block naming the run `write_gate_file(..., "aaa1111", "bbb2222")`
# writes, held as the last block of a gate record.
SAME_RUN = "`" * 3 + "iadd\nrun: aaa1111 against bbb2222\n" + "`" * 3 + "\n"


class Test_write_gate_file:
    def test_accepts_a_second_run_appended_below_the_first(self, tmp_path):
        """#1198, *Scope* item 2: each green run appends one run block below
        the blocks already there, so the last is the newest, and a file the
        record had no block in keeps its text above the first one."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        old = "| Field | Value |\n|---|---|\n| Broad gate | aaa1111 against base1 |\n"
        record.write_text(old, encoding="utf-8")
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        path = gate.write_gate_file(str(tmp_path), "ccc3333", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert path == os.path.join(str(tmp_path), "trail", "gate.md")
        assert text.startswith(old), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222",
            "ccc3333 against bbb2222",
        ]

    def test_accepts_a_first_run_under_the_work_items_heading(self, tmp_path):
        item = tmp_path / "1799000000-an-item"
        item.mkdir()
        path = gate.write_gate_file(str(item), "aaa1111", "bbb2222")
        assert pathlib.Path(path).read_text(encoding="utf-8") == (
            "# 1799000000-an-item \u2014 broad gate\n\n"
            "```iadd\nrun: aaa1111 against bbb2222\n```\n"
        )

    def test_refuses_to_record_one_run_twice(self, tmp_path):
        """A re-run over an unchanged checkout appends nothing where the last
        block names the same run; the same commit against another base is
        another run."""
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        once = pathlib.Path(path).read_text(encoding="utf-8")
        assert once.count("run: ") == 1, once
        gate.write_gate_file(str(tmp_path), "aaa1111", "ccc3333")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("run: aaa1111") == 2, text
        # The last block is the one asked: a re-run of the newest run appends
        # nothing, and a run an earlier block names is appended again.
        gate.write_gate_file(str(tmp_path), "aaa1111", "ccc3333")
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("run: aaa1111 against ccc3333") == 1, text
        assert text.count("run: aaa1111 against bbb2222") == 2, text

    @pytest.mark.parametrize(
        "held",
        [
            "# x\n\na note\n\n" + "`" * 3 + "\n",
            "<!-- a note -->\n\n# x\n",
            "# x\n\n" + SAME_RUN + "\n<!-- a note -->\n",
            "# x\n\n" + SAME_RUN + "\na note\n\n" + "`" * 3 + "\n",
        ],
        ids=[
            "a fence nobody closed",
            "a comment line",
            "a comment line below the same run",
            "a fence nobody closed below the same run",
        ],
    )
    def test_refuses_a_file_whose_new_run_the_reader_would_not_read(
        self, tmp_path, held
    ):
        """Round 1 of #1198, finding 2, and round 2, finding 1: the file as
        it will stand is read back, the held file itself where its last block
        already names the run. Below a fence nobody closed the new block's
        closer closes that fence and no run block reads; a comment line is
        refused at the pull request. Each is refused here, where a person can
        fix the file, and the file is left as it was."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        record.write_text(held, encoding="utf-8")
        with pytest.raises(gate.Refused, match="was not written"):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        assert record.read_text(encoding="utf-8") == held

    def test_accepts_a_grew_line_after_the_run_line(self, tmp_path):
        """A5 and H4 of #1727: a run given the files it read grown past the
        guide writes them as one `grew:` line after its `run:` line, in the
        block it appends, and the reader reads the line back. Seen red
        against `write_gate_file` before #1727, which took no such line."""
        grew = "past 3: `src/a.py` 4, `src/b c.py` 5"
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            f"```iadd\nrun: aaa1111 against bbb2222\ngrew: {grew}\n```\n"
        ), text
        (found,) = chain.FIELDS.read(text, chain.FIELDS.GATE).blocks
        assert found.fields[chain.FIELDS.GREW].value == grew

    def test_refuses_a_second_grew_line_for_one_run(self, tmp_path):
        """A15 of #1727: a second run of the tree and base the last block
        names appends nothing, so the record holds one `grew:` line for the
        run. Seen red with the reading of the last block's run taken out of
        `write_gate_file`, which appended a second block."""
        grew = "past 3: `src/a.py` 4"
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("grew: ") == 1, text

    def test_accepts_a_line_per_file_of_one_run_of_two_below_the_run_block(
        self, tmp_path
    ):
        """H2 and S10 of #1716: a run that passed on its second run here
        appends, directly below its run block, one line per file its first
        run failed, outside every block. The reader reads one run block per
        run and refuses no line, also where a later run is appended below
        those lines, and a re-run of the same run appends nothing."""
        once = ["tests/b.py", "tests/a`b.py"]
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", once=once)
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", once=once)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\n```\n"
            "`tests/b.py` failing in one run of two\n"
            '"tests/a`b.py" failing in one run of two\n'
        ), text
        gate.write_gate_file(str(tmp_path), "ccc3333", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222",
            "ccc3333 against bbb2222",
        ]
        assert text.count("failing in one run of two") == 2, text

    def test_refuses_a_run_the_reader_would_refuse(self, tmp_path):
        with pytest.raises(gate.Refused, match="does not read whole as `run: <value>`"):
            gate.write_gate_file(str(tmp_path), "HEAD", "main")
        assert not (tmp_path / "trail" / "gate.md").exists()

    def test_refuses_a_file_that_cannot_be_written_or_read(self, tmp_path):
        with pytest.raises(gate.Refused, match="could not be written"):
            gate.write_gate_file(str(tmp_path / "no-such-item"), "aaa1111", "bbb2222")
        (tmp_path / "trail").mkdir()
        (tmp_path / "trail" / "gate.md").write_bytes(b"\xff\xfe")
        with pytest.raises(gate.Refused, match="could not be read"):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")


class Test_write_failed_lines:
    def test_accepts_a_line_per_file_at_the_files_end_and_no_run_block(self, tmp_path):
        """H2, D10 and S14 of #1716: a run that failed appends no run block
        and, at the end of the file, one line per file it read `failing in
        one run of two`, naming the failed run. A file that was not opens
        with the work item's heading. A run that passes later appends its
        block below the lines, and the reader reads that block alone and
        refuses no line; a failed run after it appends below the block."""
        item = tmp_path / "1799000000-an-item"
        item.mkdir()
        files = ["tests/b.py", "tests/a`b.py"]
        path = gate.write_failed_lines(str(item), "aaa1111", "bbb2222", files)
        assert pathlib.Path(path).read_text(encoding="utf-8") == (
            "# 1799000000-an-item — broad gate\n\n"
            "`tests/b.py` failing in one run of two, in a failed run at "
            "aaa1111 against bbb2222\n"
            '"tests/a`b.py" failing in one run of two, in a failed run at '
            "aaa1111 against bbb2222\n"
        )
        gate.write_gate_file(str(item), "aaa1111", "bbb2222")
        gate.write_failed_lines(str(item), "ccc3333", "bbb2222", ["tests/c.py"])
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\n```\n\n"
            "`tests/c.py` failing in one run of two, in a failed run at "
            "ccc3333 against bbb2222\n"
        ), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222"
        ]

    def test_refuses_to_write_where_no_file_reads_one_run_of_two(self, tmp_path):
        """A failed run that read no file `failing in one run of two`
        writes nothing, and makes no file."""
        assert gate.write_failed_lines(str(tmp_path), "aaa1111", "bbb2222", []) is None
        assert not (tmp_path / "trail").exists()

    @pytest.mark.parametrize(
        "held",
        ["<!-- a note -->\n\n# x\n", "# x\n\n" + "`" * 3 + "iadd\n"],
        ids=["a comment line", "a block nobody closed"],
    )
    def test_refuses_a_file_the_reader_would_refuse(self, tmp_path, held):
        """The file as it will stand is read back: a line the reader refuses
        is refused at the pull request, and a block nobody closed hides the
        lines below it from the reader. Each is refused here, where a person
        can fix the file, and the file is left as it was."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        record.write_text(held, encoding="utf-8")
        with pytest.raises(gate.Refused, match="was not written"):
            gate.write_failed_lines(str(tmp_path), "aaa1111", "bbb2222", ["t.py"])
        assert record.read_text(encoding="utf-8") == held


def a_reading(*grew, guide=3):
    """A reading of `lib/file_length.py` naming GREW, `(path, count, count
    at the base)` each, grown past GUIDE."""
    return argparse.Namespace(grew=list(grew), guide=guide)


class Test_grew_value:
    def test_accepts_each_grown_file_in_the_readings_order(self):
        """H4 of #1727: `past <guide>: ` then each file as a backticked path
        and its count, joined by `, `, in the order the reading gives."""
        found = a_reading(("src/b.py", 5, 2), ("src/a b.py", 4, 0))
        assert gate.grew_value(found) == "past 3: `src/b.py` 5, `src/a b.py` 4"

    def test_refuses_a_path_holding_a_backtick_or_a_line_break(self):
        """H4 of #1727: a path that holds a backtick or a line break is left
        out of the line, and a reading whose every grown path is left out,
        like one that names none, gives no line. Seen red with the test of
        the path taken out, where the value held the path and the reader
        refused it."""
        found = a_reading(("src/a`b.py", 5, 0), ("src/ok.py", 4, 0), ("src/a\nb", 6, 0))
        assert gate.grew_value(found) == "past 3: `src/ok.py` 4"
        assert gate.grew_value(a_reading(("src/a\rb", 6, 0))) is None
        assert gate.grew_value(a_reading()) is None


class Test_grew_lines:
    def test_accepts_one_line_per_grown_file_with_its_count_and_the_guide(self):
        """A5 of #1727: one report line per grown file, in the reading's
        order, naming the file in backticks, its count and the guide, and
        none for a reading that names no file."""
        found = a_reading(("src/b.py", 4, 0), ("src/a b.py", 5, 1))
        assert gate.grew_lines(found) == [
            gate.GREW_LINE.format(guide=3, path="`src/b.py`", count=4),
            gate.GREW_LINE.format(guide=3, path="`src/a b.py`", count=5),
        ]
        assert gate.grew_lines(a_reading()) == []

    def test_refuses_a_path_the_grew_line_cannot_hold_naming_it_left_out(self):
        """H4 of #1727: a file whose path holds a backtick or a line break
        keeps its report line, with the path written as JSON writes a
        string so the line stays one line, and the line says the recorded
        run leaves it out. Seen red with the JSON spelling taken out, and
        with `LEFT_OUT` taken out, each where the line named the path as
        any other."""
        found = a_reading(("src/a`b.py", 5, 1), ("src/a\nb", 6, 0))
        assert gate.grew_lines(found) == [
            gate.GREW_LINE.format(guide=3, path='"src/a`b.py"', count=5)
            + gate.LEFT_OUT,
            gate.GREW_LINE.format(guide=3, path='"src/a\\nb"', count=6) + gate.LEFT_OUT,
        ]


# The table the old generator's records carried, which the check's reader
# refuses.
OLD_RECORD = (
    "# r — review round 1\n\n## Verdicts\n\n"
    "| # | Finding | Location | Verdict | Grounds |\n|---|---|---|---|---|\n"
    "| 1 | x | `a:1` | deferred #9 | g |\n"
)


class Test_rounds_rows:
    def test_accepts_the_count_and_every_records_deferred_homes(self, tmp_path):
        """`deferred` is counted through the check's reader, so a record it
        refuses adds nothing beneath `rounds`, and the records it reads add
        every home they name."""
        item = tmp_path / "1799000002-x"
        write(item, "trail/rounds/round-1.md", a_round("deferred #7", "fixed abc1234"))
        write(item, "trail/rounds/round-2.md", a_round("deferred #8"))
        write(item, "trail/rounds/round-3.md", a_round("deferred #9", "deferred"))
        write(item, "trail/rounds/round-4.md", a_round("**deferred** #9"))
        write(item, "trail/rounds/round-5.md", OLD_RECORD)
        write(
            item,
            "trail/rounds/round-6.md",
            a_round("deferred #9").replace("verdict:", "V:"),
        )
        rows = gate.rounds_rows(str(item))
        assert rows == [("rounds", "6"), ("", "2 deferred → #7, #8")], rows

    def test_refuses_a_deferral_row_where_nothing_was_deferred(self, tmp_path):
        item = tmp_path / "1799000003-y"
        assert gate.rounds_rows(str(item)) == [("rounds", "0")]
        write(item, "trail/rounds/round-1.md", a_round("fixed abc1234"))
        assert gate.rounds_rows(str(item)) == [("rounds", "1")]


def checks(suite=0, chain_code=0):
    return {
        gate.SUITE: gate.Check(gate.SUITE, suite, "", "/k/suite.txt"),
        gate.CHAIN_NAME: gate.Check(gate.CHAIN_NAME, chain_code, "", "/k/chain.txt"),
    }


class Test_panel:
    def test_accepts_a_run_with_counts_a_branch_and_a_ref(self, tmp_path):
        base = gate.Base("base", "aaa1111", "origin/base", "bbb2222")
        run = a_record(sessions=1, counts={"passed": 3, "skipped": 1})
        rows = gate.panel("ccc3333", base, checks(), None, branch="feature", run=run)
        assert rows == [
            ("tree", "ccc3333"),
            ("", "feature"),
            ("base", "bbb2222  origin/base"),
            None,
            ("suite", "✓ 3 passed · 1 skipped"),
            ("chain", "✓ exit 0"),
        ]

    def test_accepts_the_item_and_the_gate_row(self, tmp_path):
        base = gate.Base("main", "aaa1111", "main", "aaa1111")
        item = tmp_path / "1799000005-z"
        item.mkdir()
        rows = gate.panel("c", base, checks(), str(item), "tree 1.0")
        assert ("item", "1799000005") in rows
        assert ("gate", "tree 1.0") in rows
        assert rows[-1] == ("rounds", "0")

    def test_refuses_to_print_a_ref_that_is_the_commit_or_counts_it_has_not(self):
        base = gate.Base("aaa1111", "aaa1111", "aaa1111", "aaa1111")
        rows = gate.panel("c", base, checks(suite=0), None, run=None)
        assert ("base", "aaa1111") in rows
        assert ("suite", "exit 0") in rows
        assert not any(row and row[0] in ("", "item", "gate") for row in rows)

    def test_refuses_a_value_wider_than_the_frame_and_continues_a_list(self):
        width = stamp.PANEL_VALUE_WIDTH
        long_ref = "origin/" + "r" * 60
        base = gate.Base("x", "aaa1111", long_ref, "bbb2222")
        counts = {name: 1000 for name in ("failed", "passed", "skipped", "xfailed")}
        rows = gate.panel(
            "t" * 50,
            base,
            checks(),
            None,
            branch="b" * 60,
            run=a_record(sessions=1, counts=counts),
        )
        assert all(row is None or len(row[1]) <= width for row in rows), rows
        assert ("", "b" * (width - 3) + "...") in rows
        ((_, based),) = [row for row in rows if row and row[0] == "base"]
        assert based.startswith("bbb2222  ...") and based.endswith("rrr")
        suite = [row for row in rows if row and row[0] in ("suite", "")][1:]
        assert suite[0][1].startswith("✓ 1000 failed")
        assert suite[1][0] == "" and suite[1][1].endswith("1000 xfailed")
        assert long_ref.startswith("origin/") and len(based) == width

    def test_the_panel_prints_the_ref_on_the_base_row(self):
        """The ref beside the base commit is the half of the stamp a reader uses
        to tell a fresh base from a stale one. Since #832's S5a it is the `base`
        row itself, beside the commit, and the panel has no `from` row."""
        mod = gate_module()
        base = mod.Base("base", "aaaaaaa", "origin/base", "bbbbbbb")
        checks = {
            name: mod.Check(name, 0, "1 passed in 0.1s", "out.txt")
            for name in (mod.SUITE, mod.CHAIN_NAME)
        }
        rows = mod.panel("ccccccc", base, checks, None)
        labels = [row[0] for row in rows if row]
        assert "from" not in labels, f"the panel still has a `from` row: {labels}"
        assert ("base", "bbbbbbb  origin/base") in rows, rows


# Pinned verbatim, because a person reads it on the failure form and decides
# from it whether to open the kept file (contract rule 14). It names every
# cause of a missing record, never one as the only one (#825, #869).
NO_RECORD_HERE = (
    "no pytest the command ran here left a record of the gate's recorder (the "
    "command started no pytest, because a part before its runner failed or it has none; "
    "none it started loaded the recorder; or the one that did could not write "
    "its record and warned 'agentic_pytest_record: no record written' in "
    "suite.txt), so this exit code is not a count of failing tests"
)

# Pinned verbatim for the same reason (contract rule 14): it is the one line
# that says why a suite whose command exited 0 failed (#883, #1301).
NOT_PASSED_AT_EXIT_0 = (
    "the command exited 0, and the gate fails the suite all the same because a "
    "pytest session it ran did not pass by its own record: either it stopped "
    "part-way, and a stop such as pytest.exit() or os._exit() chooses the exit "
    "code itself, or it ended with exit 1, and a later hook or a part of the "
    "command after pytest chose the command's exit; so an exit of 0 says "
    "neither that "
    "the session ran every test it collected nor that nothing it ran failed"
)

# Pinned verbatim for the same reason (contract rule 14): the heading over a
# failing suite's files, the line naming the second run's output, and the
# heading over the files a run that passed on its second run names, each of
# which a person reads to tell which run a word came from (#1716).
COMPARED_AT_BASE = (
    "failing test files, run a second time here, then compared at the base "
    "unless they read `failing in one run of two`:"
)
AGAIN_LINE = (
    "the command's second run here: exit 1, 1 failed, 1 passed; full output: "
    "/k/suite-again.txt"
)
ONCE_HEADING = (
    "failing test files of the command's first run here, which its second run "
    "here passed:"
)
# The failure form's last line where a run that failed wrote its files of one
# run of two into `trail/gate.md`, which the orchestrator commits on (#1716,
# D10), at `RECORD_REL`.
LINES_UNCOMMITTED = (
    "agentic gate: this failed run's files of one run of two are written to "
    f"{RECORD_REL} and not committed; commit it before you spawn anything or "
    "run the gate again"
)


def a_counted_record(sessions=1, **counts):
    """A `RunRecord` of SESSIONS sessions whose counts are COUNTS."""
    record = gate.RunRecord()
    record.sessions, record.counts = sessions, dict(counts)
    return record


class Test_failure_lines:
    @pytest.mark.parametrize(
        "name, text, record, said",
        [
            # #448's case: the shell never reached the suite. The wording is
            # the machine's own language, which is why the line does not read it.
            (
                "suite",
                "'bin' is not recognized as an internal or external command,\n",
                None,
                True,
            ),
            ("suite", "", a_counted_record(sessions=0), True),
            # A printed summary is no record (#869): the form says no record.
            ("suite", "F\n1 failed in 0.01s\n", None, True),
            # A record's counts are what the form shows instead.
            ("suite", "", a_counted_record(failed=1), False),
            ("suite", "", a_counted_record(error=1), False),
            # Any other check's output was never a pytest run.
            ("ledger", "BROKEN a#b@c\n", None, False),
        ],
    )
    def test_a_failing_suite_with_no_record_says_it_is_not_a_count(
        self, name, text, record, said
    ):
        """A5. The line is keyed on what is missing, a record of the row's own
        pytest, and not on an exit code: `cmd.exe` exits 1 for a command it
        cannot find, which is pytest's own 1; nor on a summary the row printed,
        which anything the row runs can print (#869)."""
        gate = gate_module()
        lines = gate.failure_lines(
            gate.Check(name, 1, text, "/x/out.txt"), None, record
        )
        assert (NO_RECORD_HERE in lines) is said, lines
        assert lines[0] == "exit 1", lines
        assert lines[-1] == "full output: /x/out.txt", lines
        if name == "suite" and not said:
            assert gate.suite_counts(record) in lines, lines
        assert not hasattr(gate, "NO_SUMMARY")

    def test_accepts_a_failing_suite_compared_at_the_base_with_its_counts(self):
        check = gate.Check(gate.SUITE, 1, "first\nsecond\n", "/k/suite.txt")
        record = a_record(sessions=1, counts={"failed": 1}, unended=2, unpassed=2)
        lines = gate.failure_lines(check, {"t/a.py": gate.NEW}, record)
        assert lines[:4] == ["exit 1", "first", "second", gate.COMPARED_AT_BASE]
        assert lines[4] == "  t/a.py  new"
        assert lines[5] == gate.UNENDED_HERE.format(count=2)
        assert lines[-2:] == ["1 failed", "full output: /k/suite.txt"]
        assert NOT_PASSED_AT_EXIT_0 not in lines

    def test_accepts_a_suite_that_exited_0_and_says_why_it_failed(self):
        """S4 of #883 and #1301: the line comes for an exit of 0 alone, after
        the check's first lines and ahead of the count of stopped sessions,
        and a red session that stopped nothing gets it with no such count."""
        check = gate.Check(gate.SUITE, 0, "first\n", "/k/suite.txt")
        record = a_record(sessions=1, counts={"passed": 1}, unended=1, unpassed=1)
        lines = gate.failure_lines(check, None, record)
        assert lines == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            gate.UNENDED_HERE.format(count=1),
            "1 passed",
            "full output: /k/suite.txt",
        ]
        red = a_record(sessions=1, counts={"failed": 1}, unpassed=1)
        assert gate.failure_lines(check, None, red) == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            "1 failed",
            "full output: /k/suite.txt",
        ]
        finished = a_record(sessions=1, counts={"passed": 1})
        assert NOT_PASSED_AT_EXIT_0 not in gate.failure_lines(check, None, finished)

    def test_accepts_the_exit_0_line_above_the_files_and_at_no_other_exit(self):
        """#883 round 1: a test failed before the stop, so the suite at exit 0
        lists a file, and the line still comes directly under the check's
        first lines. An interrupt, an internal error or a usage error with a
        stopped session exits 2, 3 or 4, and the line is never said there."""
        record = a_record(
            sessions=1, counts={"failed": 1, "passed": 1}, unended=1, unpassed=1
        )
        check = gate.Check(gate.SUITE, 0, "first\n", "/k/suite.txt")
        lines = gate.failure_lines(check, {"t/a.py": gate.NEW}, record)
        assert lines[:5] == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            gate.COMPARED_AT_BASE,
            "  t/a.py  new",
        ]
        for code in (2, 3, 4):
            check = gate.Check(gate.SUITE, code, "first\n", "/k/suite.txt")
            assert NOT_PASSED_AT_EXIT_0 not in gate.failure_lines(check, None, record)

    def test_accepts_the_word_of_one_run_of_two_and_names_the_second_runs_output(
        self,
    ):
        """H1 of #1716: a file the two runs here read `failing in one run of
        two` stands in the row shape of every other word, and the form names
        where the second run's output is kept, with that run's exit and
        counts."""
        check = gate.Check(gate.SUITE, 1, "", "/k/suite.txt")
        again = gate.Check(gate.AGAIN_RUN, 1, "", "/k/suite-again.txt")
        lines = gate.failure_lines(
            check,
            {"t/f.py": gate.ONE_OF_TWO, "t/n.py": gate.NEW},
            a_counted_record(failed=2),
            (again, a_counted_record(failed=1, passed=1)),
        )
        assert lines[1:4] == [
            COMPARED_AT_BASE,
            "  t/f.py  failing in one run of two",
            "  t/n.py  new",
        ]
        assert lines[-2:] == ["full output: /k/suite.txt", AGAIN_LINE]

    def test_refuses_to_call_files_compared_where_no_record_was_left(self):
        check = gate.Check(gate.SUITE, 1, "", "/k/suite.txt")
        lines = gate.failure_lines(check, {"t/a.py": gate.NO_RECORD_AT_HEAD}, None)
        assert gate.NAMED_BY_FAILED_LINES in lines
        assert gate.COMPARED_AT_BASE not in lines
        assert lines[-2] == gate.NO_RECORD_HERE
        lost = gate.failure_lines(check, {"t/a.py": gate.NOT_CHECKED_OUT}, a_record())
        assert gate.BASE_NOT_CHECKED_OUT in lost

    def test_refuses_counts_for_a_record_that_passed_lines_over(self):
        check = gate.Check(gate.SUITE, 1, "", "/k/suite.txt")
        record = a_record(sessions=1, counts={"failed": 1}, unread=1, unplaced=2)
        lines = gate.failure_lines(check, None, record)
        assert gate.UNPLACED.format(count=2) in lines
        assert gate.UNREAD_HERE.format(count=1) in lines
        assert "1 failed" not in lines


class Test_failed_form:
    def test_accepts_each_failure_under_one_head(self):
        form = gate.failed_form("ccc", "aaa", [("suite", ["x", "y"])], "feat", "base")
        assert form == [
            "BROAD GATE FAILED   feat @ ccc against base @ aaa",
            "",
            "  suite    x",
            "           y",
        ]

    def test_refuses_to_set_a_long_name_a_column_out(self):
        form = gate.failed_form("c", "a", [("longer-arm", ["u"]), ("suite", [])])
        assert form[2:] == ["  longer-arm u", "  suite      (no output)"]


class Test_report_lines:
    def test_accepts_the_rows_as_padded_text(self):
        lines = gate.report_lines([("tree", "c"), None, ("suite", "✓ 1 passed")])
        assert lines == ["tree    c", "", "suite   ✓ 1 passed"]

    def test_refuses_the_owners_marks_where_ascii_is_asked(self):
        lines = gate.report_lines([("suite", "✓ 1 · 2 → x")], ascii_marks=True)
        assert lines == ["suite   + 1 . 2 > x"]


# --- the run, over a fixture repository ---------------------------------------------


@pytest.fixture(scope="module")
def _repo_template(tmp_path_factory):
    """A repository on `feature`, one commit ahead of `base`, which holds a
    one-test suite, the config key and an overview. Two branches start from
    `base` beside it and are never checked out: `red-base` adds a failing
    `tests/test_two.py`, and `red-elsewhere` a failing `tests/test_red.py`,
    the bases a comparison asks about. Built once, and copied for each case
    by `tests/conftest.py#repo`."""
    d = tmp_path_factory.mktemp("gate-template") / "repo"
    history(
        d,
        (
            "base",
            None,
            {
                "tests/test_one.py": PASSING_TEST,
                "agentory/config.json": config_of(),
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{ITEM}/gaps.md": OVERVIEW,
            },
        ),
        ("red-base", "base", {"tests/test_two.py": FAILING_TEST}),
        ("red-elsewhere", "base", {"tests/test_red.py": FAILING_TEST}),
        ("feature", "base", {"README.md": "# a fixture\n"}),
        head="feature",
    )
    return d


def failing_here(repo):
    """A failing `tests/test_two.py` in the working tree on `feature`, not
    committed: the row runs over the working tree, and the base's worktree
    is checked out at the base's commit, so no case about the run needs the
    file in a commit."""
    write(repo, "tests/test_two.py", FAILING_TEST)
    return repo


def fails_on_runs(repo, counter, **files):
    """In REPO's working tree, a `tests/conftest.py` that counts each pytest
    session into the file COUNTER, and for each of FILES a
    `tests/test_<name>.py` whose one test fails on the sessions its value
    lists, counted from 1: the gate's two runs here are sessions 1 and 2.
    Nothing is committed, so the base's worktree holds none of them."""
    write(
        repo,
        "tests/conftest.py",
        "import pathlib\n\n"
        f"COUNT = pathlib.Path({str(counter)!r})\n\n\n"
        "def pytest_sessionstart(session):\n"
        "    n = int(COUNT.read_text()) if COUNT.exists() else 0\n"
        "    COUNT.write_text(str(n + 1))\n",
    )
    for name, runs in files.items():
        write(
            repo,
            f"tests/test_{name}.py",
            "import pathlib\n\n\n"
            f"def test_{name}():\n"
            f"    n = int(pathlib.Path({str(counter)!r}).read_text())\n"
            f"    assert n not in {tuple(runs)!r}, n\n",
        )
    return repo


def arms_answered(monkeypatch, *names):
    """The arms NAMES answered as passed for the case, and every other run
    the gate starts real, the row again at the base among them. For a case
    whose fact is another arm: `a_recorded_run`, `a_cleared_run`, the
    preflight and the runs of a copied plugin keep every arm real."""
    real = gate.run

    def run(name, command, root, keep, shell=False, env=None):
        if name in names:
            return gate.Check(name, 0, "", os.path.join(keep, f"{name}.txt"))
        return real(name, command, root, keep, shell=shell, env=env)

    monkeypatch.setattr(gate, "run", run)


def suite_alone(monkeypatch):
    """`arms_answered` for the chain and mode arms, for a case whose fact is
    the suite arm."""
    arms_answered(monkeypatch, gate.CHAIN_NAME, gate.MODE_NAME)


def args_for(repo, keep, *extra):
    return ["--base", "base", "--root", str(repo), "--keep-output", str(keep), *extra]


def namespace(repo, keep, base="base", record=None, preflight=False):
    return argparse.Namespace(
        root=str(repo),
        base=base,
        record=record,
        preflight=preflight,
        keep_output=str(keep),
        shape=True,
    )


class Test_compare_at_base:
    """`compare_at_base` reads the base's commit and never `HEAD`'s, so a
    case gives it the base it asks about: `base`, which lacks
    `tests/test_two.py`, or `red-base` or `red-elsewhere` of
    `_repo_template`."""

    def test_accepts_a_file_the_base_never_had_as_new(self, repo, tmp_path):
        words = gate.compare_at_base(
            str(repo), "base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NEW}
        assert (tmp_path / "suite-at-base.txt").is_file()
        assert len(git_out(repo, "worktree", "list").splitlines()) == 1

    def test_accepts_a_file_the_base_fails_too(self, repo, tmp_path):
        words = gate.compare_at_base(
            str(repo), "red-base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.ON_BASE}

    def test_refuses_new_for_a_file_a_red_base_never_collected(self, repo, tmp_path):
        """The base's run exited non-zero and never collected the file, so it
        may have stopped before reaching it, and the word carries the exit."""
        words = gate.compare_at_base(
            str(repo), "red-elsewhere", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NOT_REACHED.format(code=1)}

    def test_refuses_to_compare_at_a_base_that_cannot_be_checked_out(
        self, repo, tmp_path
    ):
        words = gate.compare_at_base(
            str(repo), "0" * 40, SUITE_ROW, ["a.py", "b.py"], str(tmp_path)
        )
        assert words == {"a.py": gate.NOT_CHECKED_OUT, "b.py": gate.NOT_CHECKED_OUT}

    def test_refuses_to_let_a_removal_git_did_not_answer_replace_the_words(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1573: the scratch worktree is removed in a `finally`, and a
        removal past `lib/gitcmd.py#TIMEOUT` names the worktree it left on
        stderr while the words the run gave stand. Seen red against
        `broad_gate.py` before #1573, where `subprocess.TimeoutExpired`
        replaced them."""
        asked = unanswered(monkeypatch, "worktree", "remove")
        words = gate.compare_at_base(
            str(repo), "base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NEW}
        (held,) = asked
        scratch = held[-1]
        assert capsys.readouterr().err == (
            f"agentic gate: the scratch worktree {scratch} was not removed: "
            f"{past_the_bound(held)}\n"
        )
        shutil.rmtree(scratch, ignore_errors=True)
        git(repo, "worktree", "prune")


class Test_uncommitted_line:
    def test_accepts_a_written_file_git_sees_uncommitted(self, repo):
        path = gate.write_gate_file(str(repo / ITEM), "ccc3333", "bbb2222")
        assert gate.uncommitted_line(str(repo), path) == gate.CELL_UNCOMMITTED.format(
            path=RECORD_REL
        )

    def test_refuses_a_committed_file_and_no_file(self, repo):
        path = gate.write_gate_file(str(repo / ITEM), "ccc3333", "bbb2222")
        commit(repo, "the record")
        assert gate.uncommitted_line(str(repo), path) is None
        assert gate.uncommitted_line(str(repo), None) is None


# The row whose own composition turns a red session's exit into 0: the part
# after pytest, `||` and the interpreter, which `/bin/sh` and `cmd.exe` both
# read as "run this where the first part failed", so every leg runs it.
ROW_OR_INTERPRETER = f"{SUITE_ROW} || {sys.executable} -c pass"


@pytest.fixture(scope="module")
def a_recorded_run(tmp_path_factory, _repo_template):
    """One green run through `--record`, started as a person starts it, read
    by the cases that only read what it printed and kept. Under a directory
    whose name holds a space, so the paths it prints are read with one."""
    scratch = tmp_path_factory.mktemp("recorded")
    repo = scratch / "a checkout" / "repo"
    shutil.copytree(_repo_template, repo)
    keep = scratch / "out"
    out = subprocess.run(
        [
            sys.executable,
            str(ROOT / TARGET),
            *args_for(repo, keep, "--record", str(repo / ITEM)),
        ],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        env={**clean_env(), "PYTHONIOENCODING": "utf-8"},
    )
    return repo, keep, out


class Test_gate:
    def test_accepts_a_green_tree_and_runs_every_check_in_order(self, a_recorded_run):
        repo, keep, out = a_recorded_run
        assert out.returncode == 0, out.stdout + out.stderr
        tree, base = short(repo, "HEAD"), short(repo, "base")
        lines = out.stdout.splitlines()
        assert lines[0] == f"BROAD GATE PASSED   feature @ {tree} against base @ {base}"
        assert lines[1:4] == [
            f"tree    {tree}",
            "        feature",
            f"base    {base}  base",
        ]
        assert "suite   ✓ 1 passed" in lines
        assert lines[-1] == gate.CELL_UNCOMMITTED.format(path=RECORD_REL)
        for name in ("suite", "chain", "mode"):
            assert (keep / f"{name}.txt").is_file(), name
        # The unverified record's arm left with #945, and no run asks it.
        assert not (keep / "unverified.txt").exists()
        assert "unverified" not in out.stdout
        chain_kept = (keep / "chain.txt").read_text(encoding="utf-8")
        assert f"--baseline {base} --root" in chain_kept.splitlines()[0]
        # The chain arm passes the check's own flag, which `main` loads the
        # check for (#1575).
        assert chain_kept.splitlines()[0].endswith(f" {chain.INSPECTING}")
        # The gate draws nothing and queues no stamp (#975).
        assert not (repo / ".git" / "agentic-stamp").exists()
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert f"```iadd\nrun: {tree} against {base}\n```\n" in record
        assert f"agentic gate: `{ROW}` says: {SUITE_ROW}" in out.stderr

    def test_refuses_a_failing_test_the_base_lacks_as_new(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S2 of #1716: a file that fails in both runs here, and that the
        base's record holds passing or never collected at exit 0, reads
        `new`, and the form names where the second run's output is kept."""
        suite_alone(monkeypatch)
        failing_here(repo)
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep)) == 1
        out = capsys.readouterr().out
        assert "  tests/test_two.py  new\n" in out
        assert "1 failed, 1 passed" in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        again = keep / f"{gate.AGAIN_RUN}.txt"
        assert again.is_file()
        assert f"; full output: {again}\n" in out

    def test_accepts_a_file_that_fails_in_one_run_of_two(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1, H1 and H2 of #1716. A test fails in the first run here and
        passes in the second: the gate exits 0, runs nothing at the base,
        names the file with its word in the passing form, prints the second
        run's counts, and records the run block with the file's line below
        it, which the reader reads as one run and refuses no line of."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", once=(1,))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 0
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE PASSED   feature @ "), out
        assert f"\n\n{ONCE_HEADING}\n  tests/test_once.py  {gate.ONE_OF_TWO}\n" in out
        assert "suite   + 2 passed\n" in out
        assert (keep / f"{gate.AGAIN_RUN}.txt").is_file()
        assert not (keep / "suite-at-base.txt").exists()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(
            f"```iadd\nrun: {tree} against {base}\n```\n"
            "`tests/test_once.py` failing in one run of two\n"
        ), record
        found = chain.FIELDS.read(record, chain.FIELDS.GATE)
        assert (found.refusals, len(found.blocks)) == ([], 1)

    def test_refuses_two_runs_that_fail_different_files(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S4 of #1716: the first run fails one file and the second another,
        each run holding the other's file passing. Both read `failing in one
        run of two`, nothing runs at the base, and the gate fails because no
        run here passed. Under `--record` it appends no run block, and
        appends the failed run's line for each file (H2, D10), and the
        failure form ends by saying the file is not committed."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", first=(1,), second=(2,))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   "), out
        assert f"  tests/test_first.py  {gate.ONE_OF_TWO}\n" in out
        assert f"  tests/test_second.py  {gate.ONE_OF_TWO}\n" in out
        assert not (keep / "suite-at-base.txt").exists()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(
            "\n\n"
            f"`tests/test_first.py` failing in one run of two, in a failed run "
            f"at {tree} against {base}\n"
            f"`tests/test_second.py` failing in one run of two, in a failed run "
            f"at {tree} against {base}\n"
        ), record
        assert chain.FIELDS.read(record, chain.FIELDS.GATE).blocks == []
        assert out.splitlines()[-1] == LINES_UNCOMMITTED

    def test_accepts_a_passing_run_below_a_failed_runs_lines(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S14 of #1716: a run under `--record` fails with F read `failing
        in one run of two`, and the next run at the same `HEAD` passes. The
        record holds F's failed-run line above the passing run's block, the
        pull request check reads that block as the newest run, and the
        reader refuses no line."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", f=(1,), g=(2,))
        record = str(repo / ITEM)
        assert gate.gate(namespace(repo, tmp_path / "out", record=record)) == 1
        assert gate.gate(namespace(repo, tmp_path / "again", record=record)) == 0
        capsys.readouterr()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        text = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert text.endswith(
            f"`tests/test_g.py` failing in one run of two, in a failed run at "
            f"{tree} against {base}\n\n"
            f"```iadd\nrun: {tree} against {base}\n```\n"
        ), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            f"{tree} against {base}"
        ]
        # The records commit alone, so the newest run's commit is followed
        # by the work item's records and nothing else.
        git(repo, "add", "--", f"{ITEM}/trail/gate.md")
        git(repo, "-c", "user.name=e", "-c", "user.email=e@e", "commit", "-qm", "r")
        problems = chain.broad_gate(str(repo), ITEM, git_out(repo, "rev-parse", "base"))
        assert problems == [], problems

    def test_refuses_a_file_both_runs_fail_beside_one_that_fails_once(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S13 of #1716: the first run fails F and N, the second N alone,
        and the base never had N. F reads `failing in one run of two`, N
        reads `new`, the base runs for N alone, and the gate fails. Under
        `--record` it appends no run block and the failed run's line for F
        alone (H2, D10)."""
        suite_alone(monkeypatch)
        fails_on_runs(repo, tmp_path / "count", f=(1,), n=(1, 2))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert f"  tests/test_f.py  {gate.ONE_OF_TWO}\n" in out
        assert "  tests/test_n.py  new\n" in out
        assert (keep / "suite-at-base.txt").is_file()
        tree, base = short(repo, "HEAD"), short(repo, "base")
        record = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert record.endswith(
            "\n\n`tests/test_f.py` failing in one run of two, in a failed run at "
            f"{tree} against {base}\n"
        ), record
        assert "test_n.py" not in record

    def test_refuses_a_second_run_that_exits_0_and_cannot_show_the_file_passing(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S5 of #1716. The row's first part exits 0 once the counter file
        stands, so the second run here, and the base's, run no pytest and
        exit 0 with no record. The second run cannot show the file the first
        run failed passing, so the suite does not pass on it: the file goes
        to the base, which reads it `new?`, and the gate fails."""
        suite_alone(monkeypatch)
        counter = tmp_path / "count"
        fails_on_runs(repo, counter, once=(1,))
        probe = (
            f"{sys.executable} -c "
            f'"import os, sys; sys.exit(0 if os.path.exists({str(counter)!r}) else 1)"'
        )
        write(repo, "agentory/config.json", config_of(f"{probe} || {SUITE_ROW}"))
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert f"  tests/test_once.py  {gate.NO_RECORD}\n" in out, out
        assert gate.ONE_OF_TWO + "\n" not in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    def test_names_the_files_of_one_run_of_two_where_another_arm_fails(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """H1 of #1716: where the suite passed on its second run here and
        the chain arm failed, the failure form names no failing suite and
        names the file under `ONCE_HEADING` all the same. The run failed, so
        under `--record` the file's line is the failed run's (H2, D10)."""
        real = gate.run

        def run(name, command, root, keep, shell=False, env=None):
            if name in (gate.CHAIN_NAME, gate.MODE_NAME):
                code = 1 if name == gate.CHAIN_NAME else 0
                return gate.Check(name, code, "x\n", os.path.join(keep, f"{name}.txt"))
            return real(name, command, root, keep, shell=shell, env=env)

        monkeypatch.setattr(gate, "run", run)
        fails_on_runs(repo, tmp_path / "count", once=(1,))
        record = str(repo / ITEM)
        assert gate.gate(namespace(repo, tmp_path / "out", record=record)) == 1
        out = capsys.readouterr().out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert not re.search(r"^  suite ", out, re.M), out
        assert f"{gate.ONCE_HEADING}\n  tests/test_once.py  {gate.ONE_OF_TWO}\n" in out
        text = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert text.endswith(
            "\n\n`tests/test_once.py` failing in one run of two, in a failed run "
            f"at {short(repo, 'HEAD')} against {short(repo, 'base')}\n"
        ), text

    def test_refuses_a_suite_a_test_stopped_at_exit_0(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 of #883. The row exits 0 with a later test never run, and
        `pytest.exit()` writes an `end` line whose `stopped` names it. The
        suite fails, no `trail/gate.md` is written, and nothing runs at the
        base, because the record holds no failing file to compare. A test's
        `os._exit(0)`, which writes no `end` line, is
        `Test_read_record::test_refuses_a_session_a_test_ended_with_os_exit_0`."""
        suite_alone(monkeypatch)
        write(
            repo,
            "tests/test_stop.py",
            a_stop("pytest.exit('stopping here', returncode=0)"),
        )
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, record=str(repo / ITEM))) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   feature @ ")
        assert re.search(r"^  suite +exit 0$", out, re.M), out
        assert f"  {NOT_PASSED_AT_EXIT_0}\n" in out
        assert f"  {gate.UNENDED_HERE.format(count=1)}\n" in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        assert not (keep / "suite-at-base.txt").exists()

    def test_refuses_a_red_suite_an_act_after_the_run_loop_turned_to_exit_0(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """S1 and S2 of #1301. A test fails, and a part of the row after
        pytest turns the row's exit into 0. The `end` line still reads exit 1,
        so the suite fails, its failing file is compared at the base, and no
        `trail/gate.md` is written. The base is `red-base`, which fails the
        file too, so the line carries the word the base's own run gave. The
        acts inside pytest that end a red session at 0, a late hook, an early
        one and `pytest_unconfigure`, are
        `Test_read_record::test_refuses_a_red_session_an_act_after_the_run_loop_turned_to_exit_0`."""
        suite_alone(monkeypatch)
        failing_here(repo)
        write(repo, "agentory/config.json", config_of(ROW_OR_INTERPRETER))
        keep = tmp_path / "out"
        ran = namespace(repo, keep, base="red-base", record=str(repo / ITEM))
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        assert out.startswith("BROAD GATE FAILED   feature @ "), out
        assert re.search(r"^  suite +exit 0$", out, re.M), out
        assert f"  {NOT_PASSED_AT_EXIT_0}\n" in out
        assert "  tests/test_two.py  failing on base too\n" in out
        assert "1 failed, 1 passed" in out
        assert gate.UNENDED_HERE.format(count=1) not in out
        assert not (repo / ITEM / "trail" / "gate.md").exists()
        assert (keep / "suite-at-base.txt").is_file()

    def test_accepts_a_preflight_that_runs_no_row_and_writes_nothing(
        self, repo, tmp_path, capsys
    ):
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 0
        captured = capsys.readouterr()
        assert captured.out.startswith("PREFLIGHT PASSED   ")
        assert gate.PREFLIGHT_TAIL in captured.out
        assert gate.ROW_NOT_RUN in captured.err
        assert not (keep / "suite.txt").exists()
        assert (keep / "chain.txt").is_file()

    def test_refuses_a_preflight_where_a_verifying_round_is_owed(
        self, repo, tmp_path, capsys
    ):
        """#1620, S1 and S2: with no pull request, a branch whose last round
        record closes a finding `fixed` that no later record names fails the
        preflight, and the chain arm's quoted lines name the record and the
        verifying round owed. The broad run builds the same arms and skips
        only the command, so this case holds its chain arm too. Seen red
        against `chain_check.py` before #1620, whose `--inspecting` run judged
        no pull request and exited 0, so the preflight passed. The fix
        changes two files after the record's `target:`, so the commits after
        it are not small by count and the round is owed (#1725)."""
        write(
            repo,
            f"{ITEM}/routing.md",
            "| Axis | Answer |\n|---|---|\n"
            "| Review | through the review chain |\n"
            "| Destination | open the pull request |\n"
            "| Planning | the session |\n"
            "| Branch | feature |\n",
        )
        target = commit(repo, "routing")
        write(repo, "a", "the fix\n")
        write(repo, "b", "the fix's other half\n")
        fix = commit(repo, "the fix")
        write(
            repo,
            f"{ITEM}/trail/rounds/round-1.md",
            a_round(f"fixed {fix[:8]}").replace("abc1234", target),
        )
        commit(repo, "the round that read the fix")
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 1
        out = capsys.readouterr().out
        assert out.startswith("PREFLIGHT FAILED   "), out
        owed = [
            ln
            for ln in out.splitlines()
            if f"{ITEM}/trail/rounds/round-1.md:" in ln
            and "### 1." in ln
            and chain.VERIFYING_ROUND in ln
        ]
        assert len(owed) == 1, out

    def test_quotes_the_trailer_refusal_beside_more_notices_than_it_quotes(
        self, repo, tmp_path, capsys
    ):
        """#1739: a branch that declares no work item, with more commits
        reading `IADD-Routing: no work item` than the gate quotes lines, each
        a notice of the chain check, and one commit whose trailer names no
        declared work item, fails the preflight, and the chain arm's quoted
        lines hold that trailer's refusal. Seen red against `chain_check.py`
        before #1739, which printed every notice before the refusal, so the
        quote held notices alone."""
        identity = ["-c", "user.email=e@example.com", "-c", "user.name=e"]
        for n in range(gate.QUOTED + 1):
            git(
                repo,
                *identity,
                "commit",
                "-q",
                "--allow-empty",
                "-m",
                f"chore: {n}",
                "-m",
                "IADD-Routing: no work item",
            )
        git(
            repo,
            *identity,
            "commit",
            "-q",
            "--allow-empty",
            "-m",
            "chore: the one",
            "-m",
            "IADD-Routing: no-such-item",
        )
        keep = tmp_path / "out"
        assert gate.gate(namespace(repo, keep, preflight=True)) == 1
        out = capsys.readouterr().out
        assert out.startswith("PREFLIGHT FAILED   "), out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert "no-such-item" in out, out

    @pytest.mark.parametrize("preflight", [True, False], ids=["preflight", "broad"])
    def test_refuses_a_file_past_the_file_length_limit_through_the_chain_arm(
        self, repo, tmp_path, monkeypatch, capsys, preflight
    ):
        """A3 of #1727: a tree holding a counted file past the `File length`
        key's limit that no exception names fails the preflight and the
        broad run, its failing form names the chain arm with the check's
        refusal of the file among the lines it quotes, no other arm fails,
        and no `trail/gate.md` is written. The broad run's suite is
        answered, since the fact is the chain arm's. Seen red with the
        check's call of `lib/file_length.py` taken out of its chain arm."""
        value = {"limit": 2, "paths": ["src/**"]}
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/long.py", "a\nb\nc\n")
        commit(repo, "a file past the limit")
        if not preflight:
            arms_answered(monkeypatch, gate.SUITE)
        keep = tmp_path / "out"
        ran = namespace(repo, keep, record=None if preflight else str(repo / ITEM))
        ran.preflight = preflight
        assert gate.gate(ran) == 1
        out = capsys.readouterr().out
        head = "PREFLIGHT FAILED   " if preflight else "BROAD GATE FAILED   "
        assert out.startswith(head), out
        assert re.search(r"^  chain +exit 1$", out, re.M), out
        assert not re.search(r"^  mode ", out, re.M), out
        refused = (
            "src/long.py:0  3 lines, past the `limit` of 2 that `File length` sets"
        )
        assert any(refused in line for line in out.splitlines()), out
        assert not (repo / ITEM / "trail" / "gate.md").exists()

    @pytest.mark.parametrize(
        ("preflight", "limit", "head", "code"),
        [
            (True, None, "PREFLIGHT PASSED   ", 0),
            (True, 3, "PREFLIGHT FAILED   ", 1),
            (False, None, "BROAD GATE PASSED   ", 0),
            (False, 3, "BROAD GATE FAILED   ", 1),
        ],
        ids=["preflight passed", "preflight failed", "broad passed", "broad failed"],
    )
    def test_names_each_file_the_change_grew_past_the_guide_in_every_form(
        self, repo, tmp_path, monkeypatch, capsys, preflight, limit, head, code
    ):
        """A5 of #1727: a file the branch grew past the `File length` key's
        guide is one line, with its count and the guide, in the preflight's
        passing and failing output and in the broad run's passing and
        failing report, the failing runs failing on the limit through the
        chain arm. The broad run that passes and records writes the `grew:`
        line into the run block it appends, and a run that fails writes no
        record. The broad run's suite is answered, since the fact is the
        reading's. Seen red against the gate before #1727, which printed no
        line for a grown file and took no `grew:` line."""
        value = {"guide": 2, "paths": ["src/**"]}
        if limit:
            value["limit"] = limit
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/long.py", "a\nb\nc\nd\n")
        commit(repo, "a file the branch grew past the guide")
        if not preflight:
            arms_answered(monkeypatch, gate.SUITE)
        record = None if preflight else str(repo / ITEM)
        ran = namespace(repo, tmp_path / "out", record=record, preflight=preflight)
        assert gate.gate(ran) == code
        out = capsys.readouterr().out
        assert out.startswith(head), out
        said = gate.GREW_LINE.format(guide=2, path="`src/long.py`", count=4)
        assert said in out.splitlines(), out
        written = repo / ITEM / "trail" / "gate.md"
        if head.startswith("BROAD GATE PASSED"):
            tree, base = short(repo, "HEAD"), short(repo, "base")
            run = f"run: {tree} against {base}\ngrew: past 2: `src/long.py` 4\n"
            assert run in written.read_text(encoding="utf-8")
        else:
            assert not written.exists()

    def test_names_no_file_where_none_grew_past_the_guide(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """A5 of #1727: where the reading names no file grown past the
        guide, the report holds no line for one and the run block no
        `grew:` line. Seen red with the reading's test of the guide turned
        to take every count, where the file under the guide was named."""
        value = {"guide": 10, "paths": ["src/**"]}
        write(
            repo, "agentory/config.json", config_of(SUITE_ROW, ("File length", value))
        )
        write(repo, "src/short.py", "a\nb\nc\n")
        commit(repo, "a file under the guide")
        arms_answered(monkeypatch, gate.SUITE)
        ran = namespace(repo, tmp_path / "out", record=str(repo / ITEM))
        assert gate.gate(ran) == 0
        out = capsys.readouterr().out
        assert "src/short.py" not in out, out
        written = (repo / ITEM / "trail" / "gate.md").read_text(encoding="utf-8")
        assert "grew:" not in written, written

    def test_refuses_a_preflight_with_a_record(self, repo, tmp_path):
        with pytest.raises(gate.Refused) as said:
            gate.gate(
                namespace(repo, tmp_path, record=str(repo / ITEM), preflight=True)
            )
        assert str(said.value) == gate.PREFLIGHT_RECORD

    @pytest.mark.parametrize(
        ("config", "said", "cmd_exe"),
        [
            (config_of(None), "has no `Broad gate` key", False),
            (
                config_of(f"`{SUITE_ROW}`"),
                "is the whole command wrapped in backticks",
                False,
            ),
            (
                config_of(OLD_KEY),
                "starts a command name in a directory with `/`: `bin/test`",
                True,
            ),
        ],
        ids=["no-row", "wrapped-row", "cmd-exe-row"],
    )
    def test_refuses_a_row_it_cannot_run_and_runs_nothing(
        self, repo, tmp_path, monkeypatch, config, said, cmd_exe
    ):
        """The `cmd-exe-row` row is #1577's: the gate asks `cmd_exe_reads`
        with this machine's platform, patched here to answer `cmd.exe`, and
        asks about `bin/` in the repository it gates, from a working
        directory that holds no `bin/`."""
        if cmd_exe:
            monkeypatch.setattr(gate, "cmd_exe_reads", lambda *_: True)
            (repo / "bin").mkdir(exist_ok=True)
            monkeypatch.chdir(tmp_path)
        write(repo, "agentory/config.json", config)
        keep = tmp_path / "out"
        with pytest.raises(gate.Refused, match=said):
            gate.gate(namespace(repo, keep))
        assert not keep.exists()

    def test_refuses_a_base_that_does_not_resolve(self, repo, tmp_path):
        with pytest.raises(gate.Refused, match="--base nowhere does not resolve"):
            gate.gate(namespace(repo, tmp_path / "out", base="nowhere"))

    def test_refuses_to_read_a_git_that_did_not_answer_as_no_repository(
        self, repo, tmp_path, monkeypatch
    ):
        """#1573: a git past `lib/gitcmd.py#TIMEOUT` for the repository's top
        raises the runner's `Unrun`, which `main` writes as the refusal, and
        is not `Refused` as a root outside any repository. Seen red with
        `lib/optin.py#repo_root` asked in place of `toplevel`."""
        asked = unanswered(monkeypatch, "rev-parse", "--show-toplevel")
        with pytest.raises(gate.gitcmd_module().Unrun) as raised:
            gate.gate(namespace(repo, tmp_path / "out"))
        assert raised.value.line == past_the_bound(asked[0])

    def test_refuses_a_root_that_is_no_repository_or_not_opted_in(self, tmp_path):
        with pytest.raises(gate.Refused, match="is not in a git repository"):
            gate.gate(namespace(tmp_path, tmp_path / "out"))
        git(tmp_path, "init", "-q")

        # The refusal names the two places `optin.home_paths` gives under the
        # repository git resolves, the shared one and then the local one.
        top = os.path.realpath(str(tmp_path))
        said = re.escape(
            "has no agentory/ root at either place a root lives "
            f"(`{os.path.join(top, 'agentory')}`, "
            f"`{os.path.join(top, '.git', 'agentory')}`, its "
            "README.md opening with the marker)"
        )
        with pytest.raises(gate.Refused, match=said):
            gate.gate(namespace(tmp_path, tmp_path / "out"))
        # An `agentory/` with no marker is the project's own and no root, and the
        # refusal names the same two places (#1651).
        write(tmp_path, "agentory/config.json", config_of("bin/test -q"))
        with pytest.raises(gate.Refused, match=said):
            gate.gate(namespace(tmp_path, tmp_path / "out"))


CONFIG = config_json(("Mode", "shared"), ("Broad gate", f"{sys.executable} -c pass"))


@pytest.fixture(scope="module")
def _clearable_template(tmp_path_factory):
    """A repository on `feature`, one commit ahead of `base`, on which every
    arm passes; built once. A run of the gate with no `--record` writes
    nothing into it, so a case that only runs the gate reads it as it
    stands, and `clearable` copies it for a case that writes."""
    repo = tmp_path_factory.mktemp("clearable") / "repo"
    history(
        repo,
        (
            "base",
            None,
            {
                "src/service.py": "def handler(x):\n    return x + 1\n",
                "agentory/config.json": CONFIG,
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{ITEM}/gaps.md": OVERVIEW,
            },
        ),
        ("feature", "base", {"src/service.py": "def handler(x):\n    return x + 2\n"}),
        head="feature",
    )
    return repo


@pytest.fixture
def clearable(tmp_path, _clearable_template):
    """A copy of `_clearable_template` for the case to write into."""
    repo = tmp_path / "repo"
    shutil.copytree(_clearable_template, repo)
    return repo


def run_gate(repo, keep, base="base", script=GATE):
    return subprocess.run(
        [
            sys.executable,
            str(script),
            "--base",
            base,
            "--root",
            str(repo),
            "--shape",
            "--keep-output",
            str(keep),
        ],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        env=clean_env(),
    )


@pytest.fixture(scope="module")
def a_cleared_run(tmp_path_factory, _clearable_template):
    """One run of the shipped gate over `_clearable_template`, started as a
    person starts it, read by the cases that only read what it printed."""
    return run_gate(_clearable_template, tmp_path_factory.mktemp("cleared") / "out")


def gated(repo, keep, capsys):
    """`main` run in this process over REPO against `base`, as `run_gate`
    runs the script; its exit code, stdout and stderr."""
    code = gate.main(args_for(repo, keep, "--shape"))
    said = capsys.readouterr()
    return code, said.out, said.err


FIXTURE_WORKFLOW = """\
name: hygiene

on:
  pull_request:

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: a declared review chain has the round record it claimed
        run: true
      - name: the milestone this release claims is the work it carries, and a patch carries no feat
        run: |
          if [ "${{ github.base_ref }}" != "main" ]; then
            echo "not a release"; exit 0
          fi
      - name: both READMEs move together
        run: true
"""


def with_workflow(repo):
    """The fixture, given a hygiene workflow whose `release` job runs three
    named steps, one of them only on a pull request into `main`, in its
    working tree, where the gate would read it if it read one."""
    write(repo, ".github/workflows/hygiene.yml", FIXTURE_WORKFLOW)
    return repo


# The panel of a run, as it has stood release to release.
# `gate` joined it in 0.15.1 (#475), and since #666 it prints only where the
# copy that ran is not the one invoked, so a run handed no `copy` has none.
# #666 also moved the ref from `from` to the row under `base` (`""`), and the
# row's exit code from `row` to the row under `suite` — which this fixture's
# empty output, carrying no pytest counts, does not have. No row here is
# about a workflow: #1483 took the `CI also` row off with the gate's copy of
# the plugin's `release` steps, and the gate reads no workflow. #717 took
# `chain` off, because a drawn panel is green by construction and its title
# already said its exit was 0. #832's S5a, the owner's design of 2026-10-07,
# put it back with a `✓`, and the base's ref beside its commit on one row.
# #944 took the `ledger` row off with the ledger, and #975 the title row, when
# the rows became the gate's printed report and no stamp's.
HISTORICAL_ROWS = (
    "tree",
    "base",
    "suite",
    "chain",
)


class Test_main:
    def test_accepts_the_trees_own_copy_with_the_same_arguments(self, repo, tmp_path):
        stub = "import sys\nprint('STUB GATE RAN', sys.argv[1:])\nsys.exit(3)\n"
        write(repo, gate.GATE_REL, stub)
        out = subprocess.run(
            [sys.executable, str(ROOT / TARGET), *args_for(repo, tmp_path, "--x")],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            env=clean_env(),
        )
        assert out.returncode == 3
        assert "STUB GATE RAN" in out.stdout and "'--x'" in out.stdout
        assert f"agentic gate: {repo} ships its own gate; running" in out.stderr

    def test_refuses_to_leave_the_invoked_path_for_a_check_to_read(
        self, tmp_path, monkeypatch, capsys
    ):
        git(tmp_path, "init", "-q")
        monkeypatch.setenv(gate.INVOKED_AS_VAR, "/somewhere/broad_gate.py")
        assert gate.main(["--base", "base", "--root", str(tmp_path)]) == 2
        assert gate.INVOKED_AS_VAR not in os.environ
        err = capsys.readouterr().err
        assert f"agentic gate: gate {os.path.realpath(ROOT / TARGET)} (plugin " in err

    @pytest.mark.parametrize(
        "words",
        [
            ("rev-parse", "--show-toplevel"),
            ("rev-parse", "--short", "HEAD"),
            ("check-ref-format", "--branch"),
        ],
        ids=["toplevel", "head", "base"],
    )
    def test_refuses_a_git_that_did_not_answer_in_one_line(
        self, repo, tmp_path, monkeypatch, capsys, words
    ):
        """#1573: a git command past `lib/gitcmd.py#TIMEOUT`, asked for the
        repository's top, for HEAD or while the base resolves, is the gate's
        refusal at 2 in the runner's one line, and a git that hung is not
        read as no repository. Seen red against `broad_gate.py` before
        #1573, which raised `subprocess.TimeoutExpired` out of `main`."""
        asked = unanswered(monkeypatch, *words)
        assert gate.main(args_for(repo, tmp_path / "out")) == 2
        err = capsys.readouterr().err
        assert err.endswith(f"agentic gate: {past_the_bound(asked[0])}\n"), err
        assert len(asked) == 1 and "not in a git repository" not in err

    def test_refuses_a_copy_without_the_git_helper_in_a_sentence(self, tmp_path):
        """#1283, round 1's finding 1. The gate builds every git command with
        `lib/gitcmd.py#argv`, and `main` asks git for the root before
        anything runs. A copy whose `stamp.py` loads and whose plugin
        holds no helper exits 2 with the loader's sentence, not 1 in a
        traceback, which reads as a gate that ran and failed. The copy holds
        `lib/console.py`, which the gate loads at import since #1575, and
        whose load needs no helper."""
        scripts = tmp_path / "plugin" / "skills" / "verify" / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy(ROOT / TARGET, scripts / "broad_gate.py")
        (tmp_path / "plugin" / "lib").mkdir()
        for name in ("sibling.py", "console.py"):
            shutil.copy(ROOT / "lib" / name, tmp_path / "plugin" / "lib")
        write(scripts, "stamp.py", "def is_utf8(stream):\n    return True\n")
        keep = tmp_path / "out"
        out = subprocess.run(
            [
                sys.executable,
                str(scripts / "broad_gate.py"),
                "--base",
                "x",
                "--keep-output",
                str(keep),
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            cwd=tmp_path,
        )
        assert out.returncode == 2, out.stderr
        helper = tmp_path / "plugin" / "lib" / "gitcmd.py"
        assert gate.sibling.MISSING.format(path=str(helper)) in out.stderr
        assert "Traceback" not in out.stderr and not keep.exists()

    def test_refuses_a_copy_without_its_chain_check_before_any_arm(
        self, tmp_path, _clearable_template
    ):
        """#1575 S6. The chain arm passes `chain_check.py#INSPECTING`, and the
        gate loads the check for it before the first arm runs. A copy of the
        plugin without the check, run over the fixture branch every arm
        passes, exits 2 with the loader's sentence naming it, and runs no
        arm, so no arm's output is kept. Seen red against the gate before
        #1575, which ran the suite and failed the chain arm at exit 1."""
        plugin = tmp_path / "plugin"
        for part in ("lib", "skills", ".claude-plugin"):
            shutil.copytree(
                ROOT / part,
                plugin / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        check = plugin / "skills" / "code-review" / "scripts" / "chain_check.py"
        check.unlink()
        keep = tmp_path / "out"
        out = run_gate(_clearable_template, keep, script=plugin / TARGET)
        assert out.returncode == 2, out.stdout + out.stderr
        assert gate.sibling.MISSING.format(path=str(check)) in out.stderr
        assert "Traceback" not in out.stderr and not keep.exists()

    def test_accepts_the_command_a_person_types(self):
        wrapper = ROOT / "bin" / "agentic"
        command = (
            [
                os.environ.get("COMSPEC", "cmd.exe"),
                "/c",
                f"{wrapper}.cmd",
                "gate",
                "--help",
            ]
            if os.name == "nt"
            else [str(wrapper), "gate", "--help"]
        )
        out = subprocess.run(
            command,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        assert out.returncode == 0, out.stderr
        assert out.stdout.startswith("usage: agentic gate")

    def test_the_description_names_no_round_as_the_moment_alone(self):
        """#1710: `agentic gate --help` opened with a run "after the rounds
        settle", so a person whose work item has no round read no moment
        there. It names the build and any rounds (contract rule 14)."""
        out = subprocess.run(
            [sys.executable, str(ROOT / TARGET), "--help"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        assert out.returncode == 0, out.stderr
        shown = " ".join(out.stdout.split())
        assert (
            "The one broad run, once the build and any review rounds have ended"
            in shown
        )

    def test_the_fixture_branch_passes(self, a_cleared_run):
        """The other cases' starting point: every arm passes on the fixture, so a
        refusal below is the one thing each case changed."""
        result = a_cleared_run
        assert result.returncode == 0, result.stdout + result.stderr
        assert result.stdout.startswith("BROAD GATE PASSED   "), result.stdout

    def test_a_malformed_sprite_leaves_the_verdict_and_the_report_as_they_were(
        self, tmp_path, _clearable_template, a_cleared_run
    ):
        """#1582 S1. The gate draws nothing, so the disc's mark sprite is no
        input of its verdict: a copy of the plugin whose `stamp-mark.txt` is
        cut to one line passes the fixture branch and prints the report the
        shipped gate prints over it in `a_cleared_run`. It exited 2 before,
        because loading `stamp.py` read the sprite and refused it."""
        plugin = tmp_path / "plugin"
        for part in ("lib", "skills", ".claude-plugin"):
            shutil.copytree(
                ROOT / part,
                plugin / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        copy = plugin / TARGET
        sprite = copy.parent / "stamp-mark.txt"
        first = sprite.read_text(encoding="utf-8").split("\n")[0]
        sprite.write_text(first + "\n", encoding="utf-8")
        cut = run_gate(_clearable_template, tmp_path / "cut", script=copy)
        shipped = a_cleared_run
        assert shipped.returncode == 0, shipped.stdout + shipped.stderr
        assert cut.returncode == 0, cut.stdout + cut.stderr
        assert cut.stdout == shipped.stdout

    def test_a_mode_row_that_disagrees_with_the_folder_fails_the_gate(
        self, clearable, tmp_path, monkeypatch, capsys
    ):
        """A3's behavioural half for the other arm #468 added. `agentory/config.json`
        says the root lives under the git directory and the root is committed in
        the tree, which is the one direction of that disagreement CI can ever
        reach — and the gate said nothing about it until this arm existed. The
        key is written in the working tree, which the mode arm reads, and the
        chain arm is answered for the case.

        Red against the gate as it stood: this fixture passed green."""
        arms_answered(monkeypatch, gate.CHAIN_NAME)
        write(
            clearable,
            "agentory/config.json",
            CONFIG.replace('"Mode": "shared"', '"Mode": "local"'),
        )
        code, out, err = gated(clearable, tmp_path / "out", capsys)
        assert code == 1, out + err
        assert out.startswith("BROAD GATE FAILED   "), out
        assert gate.MODE_NAME in out, (
            f"the failure form does not name the `{gate.MODE_NAME}` arm:\n{out}"
        )

    def test_a_workflow_with_a_release_job_leaves_the_run_as_it_was(
        self, clearable, tmp_path, monkeypatch, capsys
    ):
        """#1483's S3, the issue's third *Done when*. The gate reads no
        workflow, so a repository whose `hygiene.yml` holds a `release` job is
        gated as one with none: its report carries `HISTORICAL_ROWS` and its
        stderr names neither the workflow, nor the job, nor a step of it.

        Seen red against the gate that kept a copy of the plugin's `release`
        steps, which printed a `CI also` row and a line counting the steps for
        this fixture. The searched names are the job as that line spelled it,
        the workflow's path and the fixture's step names, never a bare
        `release`, which a checkout under a `release/` directory carries
        (#499). The chain and mode arms are answered for the case: what an
        arm prints goes to its kept file, so stderr and the report are the
        gate's own, and the copy #1483 removed was the gate's."""
        arms_answered(monkeypatch, gate.CHAIN_NAME, gate.MODE_NAME)
        code, out, err = gated(with_workflow(clearable), tmp_path / "out", capsys)
        assert code == 0, out + err
        steps = re.findall(r"^\s*- name: (.+)$", FIXTURE_WORKFLOW, re.M)
        assert steps, "the fixture names no step"
        for names_the_workflow in (
            os.path.join(".github", "workflows", "hygiene.yml"),
            "`release`",
            *steps,
        ):
            assert names_the_workflow not in err, (
                f"the gate names {names_the_workflow!r} for a repository whose "
                f"workflow it does not read:\n{err}"
            )
        # The report's rows as the run printed them under its head line: each
        # label padded to the stamp's width, a branch's row and a blank one
        # carrying none.
        _head, *rows = out.splitlines()
        labels = tuple(
            label
            for label in (row[: stamp.LABEL_WIDTH].strip() for row in rows)
            if label
        )
        assert labels == HISTORICAL_ROWS, (
            f"the report of a run over a workflow is not the report it was: {labels}"
        )


test_census = census_case(TARGET)
