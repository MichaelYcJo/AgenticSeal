"""`hooks/core-start.py`: a session whose repository holds an `agentory/` root
receives the core once, and any other session receives nothing, a session
whose environment holds a non-empty `OWLERY_CHAIN`, Owlery's variable for a
pane that carries its Owl Chain, among them (#1691).

The hook prints `lib/core.py#output` as plain text, and `hooks/hooks.json`
registers it for `SessionStart` with the matcher `startup|clear|compact`,
because a resumed session keeps what its start printed (#1177, #1430). The
cases run the hook's command as `hooks/hooks.json` spells it, its
`python3` half with this interpreter in place of `python3` and
`${CLAUDE_PLUGIN_ROOT}` filled in. The registration itself is held by
`tests/behaviour/test_chain_hooks_hardening.py`.
"""

import json
import os
import shlex
import shutil
import subprocess
import sys

import pytest
from conftest import ROOT, census_case, git_repo, load_lib_module, mark_root

TARGET = "hooks/core-start.py"

VARIABLE = "${CLAUDE_PLUGIN_ROOT}"


def command(where=ROOT, event="SessionStart", matcher=None, script=None):
    """The `python3` half of the EVENT command in `hooks/hooks.json`, as
    words: `python3` read as this interpreter, and `${CLAUDE_PLUGIN_ROOT}`
    as WHERE. An event that holds more than one entry is read at the entry
    whose `matcher` is MATCHER, as `PreToolUse` holds one for
    `AskUserQuestion` and one for `Agent`, or at the entry whose command
    names SCRIPT, as `Stop` holds two with no matcher.
    `tests/hooks/test_ask_under_automation.py`,
    `tests/hooks/test_spawn_marks_orchestrator.py` and
    `tests/hooks/test_wait_for_spawned_agents.py` run their hooks through
    it."""
    with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as f:
        entries = json.load(f)["hooks"][event]
    (entry,) = [
        e
        for e in entries
        if (matcher is None or e.get("matcher") == matcher)
        and (script is None or script in e["hooks"][0]["command"])
    ]
    (hook,) = entry["hooks"]
    first = hook["command"].split(" || ")[0]
    words = shlex.split(first)
    assert words[0] == "python3", words
    return [sys.executable] + [w.replace(VARIABLE, str(where)) for w in words[1:]]


def start(
    body,
    root=None,
    where=ROOT,
    cwd=None,
    event="SessionStart",
    matcher=None,
    environ=None,
):
    """The EVENT command, at its entry MATCHER names where the event holds
    more than one, run as the harness runs it, with BODY on stdin,
    `CLAUDE_PLUGIN_ROOT` set to ROOT, or unset where ROOT is None, the script
    found under WHERE and the process started in CWD; its stdout. The hook
    writes nothing to stderr and exits 0. The process holds the suite's own
    environment without `OWLERY_CHAIN` and then ENVIRON, a mapping of names
    to values, so a suite started in a chain pane reads the cases as one
    started anywhere (#1691)."""
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("CLAUDE_PLUGIN_ROOT", "OWLERY_CHAIN")
    }
    env.update(environ or {})
    if root is not None:
        env["CLAUDE_PLUGIN_ROOT"] = str(root)
    r = subprocess.run(
        command(where, event, matcher),
        input=body,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
        env=env,
        cwd=cwd,
    )
    assert (r.returncode, r.stderr) == (0, ""), (r.returncode, r.stderr)
    return r.stdout


def plugin(where, core="# scratch core\n\nA value — kept.\n"):
    """A scratch plugin root at WHERE, holding a manifest and a core."""
    os.makedirs(os.path.join(where, ".claude-plugin"))
    with open(
        os.path.join(where, ".claude-plugin", "plugin.json"), "w", encoding="utf-8"
    ) as f:
        json.dump({"name": "agentic", "version": "0.25.0"}, f)
    os.makedirs(os.path.join(where, "skills", "core"))
    with open(
        os.path.join(where, "skills", "core", "SKILL.md"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as f:
        f.write(core)
    return str(where)


def printed(cwd, root):
    """What a session receives where the hook prints `output(cwd, root)`."""
    core = load_lib_module("core.py", "core_for_the_start")
    return core.rendered(core.origin(cwd, root), root) + "\n"


def marked_repo(where):
    """A scratch repository at WHERE holding a marked `agentory/` root."""
    repo = git_repo(where)
    mark_root(repo / "agentory")
    return repo


class Test_main:
    def test_accepts_each_matched_source_and_prints_the_core_as_plain_text(
        self, tmp_path
    ):
        """A `startup`, `clear` and `compact` payload from a repository with
        a root each print the output whole, as plain text, ending with the
        closing line."""
        root = plugin(tmp_path / "plugin")
        repo = marked_repo(tmp_path / "repo")
        for source in ("startup", "clear", "compact"):
            body = {"hook_event_name": "SessionStart", "source": source}
            body["cwd"] = str(repo)
            out = start(json.dumps(body), root)
            assert out == printed(str(repo), root), (source, out)
            assert out.startswith("AICD core from "), out
            assert "# scratch core\n\nA value — kept.\n" in out, out
            assert "*Orchestrator: the order inside a ticket*" in out, out

    def test_accepts_a_session_in_a_clone_of_the_plugin_with_the_clones_core(
        self, tmp_path
    ):
        """A session started in this repository, a clone of the plugin that
        holds a marked root, receives this tree's core whatever plugin root
        runs, and its closing line names the running plugin's root. Whether
        the core is printed whole or named for the session to open depends on
        where this checkout and the scratch root stand, and the first line
        names the tree's core either way."""
        core = load_lib_module("core.py", "core_for_the_clone")
        root = plugin(tmp_path / "plugin")
        body = {"hook_event_name": "SessionStart", "source": "startup", "cwd": ROOT}
        out = start(json.dumps(body), root)
        assert out == printed(ROOT, root), out.split("\n", 1)[0]
        path = core.origin(ROOT, root)
        assert os.path.samefile(
            path, os.path.join(ROOT, "skills", "core", "SKILL.md")
        ), path
        assert path in out.split("\n", 1)[0], out.split("\n", 1)[0]
        assert out.endswith("\n" + core.closing(root) + "\n"), out[-400:]

    def test_refuses_to_print_into_a_repository_with_no_root(self, tmp_path):
        """#1430. A session in a repository with no marked `agentory/` root, or
        in a directory outside git, is doing other work and receives
        nothing."""
        root = plugin(tmp_path / "plugin")
        bare = git_repo(tmp_path / "bare")
        outside = tmp_path / "outside"
        outside.mkdir()
        for cwd in (bare, outside):
            body = {"hook_event_name": "SessionStart", "source": "startup"}
            body["cwd"] = str(cwd)
            assert start(json.dumps(body), root) == "", cwd

    def test_accepts_a_root_whose_readme_opens_with_the_aicd_marker(self, tmp_path):
        """S8. A repository whose `agentory/README.md` opens with the line
        naming AICD receives the core, as one opening with the IADD line does."""
        root = plugin(tmp_path / "plugin")
        repo = git_repo(tmp_path / "repo")
        (repo / "agentory").mkdir()
        (repo / "agentory" / "README.md").write_text(
            "# What AICD keeps in agentory/\n", encoding="utf-8"
        )
        body = {"hook_event_name": "SessionStart", "source": "startup"}
        body["cwd"] = str(repo)
        out = start(json.dumps(body), root)
        assert out == printed(str(repo), root), out[:200]
        assert "# scratch core\n\nA value — kept.\n" in out, out

    @pytest.mark.parametrize(
        "line",
        [
            "# What aicd keeps in agentory/",
            "\N{BYTE ORDER MARK}# What AICD keeps in agentory/",
        ],
        ids=["lower case", "after a byte order mark"],
    )
    def test_refuses_to_print_for_a_readme_whose_first_line_is_near_the_aicd_marker(
        self, tmp_path, line
    ):
        """S10. A line near the AICD marker declares nothing: the directory is
        the project's own, and the session receives nothing."""
        root = plugin(tmp_path / "plugin")
        repo = git_repo(tmp_path / "repo")
        (repo / "agentory").mkdir()
        (repo / "agentory" / "README.md").write_text(line + "\n", encoding="utf-8")
        body = {"hook_event_name": "SessionStart", "source": "startup"}
        body["cwd"] = str(repo)
        assert start(json.dumps(body), root) == "", line

    def test_refuses_to_print_for_a_payload_with_no_readable_cwd(self, tmp_path):
        """A payload the hook cannot read names no repository, so it prints
        nothing and still exits 0."""
        root = plugin(tmp_path / "plugin")
        for body in (
            "not json",
            "[1]",
            json.dumps({"cwd": 7}),
            json.dumps({"cwd": ["/"]}),
            json.dumps({"cwd": ""}),
        ):
            assert start(body, root) == "", body

    def test_refuses_to_fail_where_its_library_is_gone(self, tmp_path):
        """A copy of the script with no `lib/` beside it raises at the
        import, and still exits 0 with nothing on either stream, so the
        `py -3` half never runs on a script that started."""
        alone = tmp_path / "alone"
        (alone / "hooks").mkdir(parents=True)
        shutil.copy(os.path.join(ROOT, *TARGET.split("/")), alone / "hooks")
        repo = marked_repo(tmp_path / "repo")
        body = json.dumps({"cwd": str(repo)})
        assert start(body, root=None, where=alone) == ""

    def test_accepts_a_run_with_no_plugin_root_variable_as_its_own_plugins(
        self, tmp_path
    ):
        """Without `CLAUDE_PLUGIN_ROOT` the plugin root is the one the hook's
        own file sits in, not the directory the process started in."""
        repo = marked_repo(tmp_path / "repo")
        elsewhere = tmp_path / "elsewhere"
        elsewhere.mkdir()
        out = start(json.dumps({"cwd": str(repo)}), cwd=str(elsewhere))
        assert out == printed(str(repo), ROOT), out.split("\n", 1)[0]

    def test_refuses_to_print_into_a_pane_that_carries_the_owl_chain(self, tmp_path):
        """#1691. A session whose environment holds `OWLERY_CHAIN` with a
        value receives nothing for each source the matcher takes, whether
        its repository holds a marked root or not, since Owlery's own head
        names the session's first step. The same session without the variable
        receives the core, so the silence is the variable's."""
        root = plugin(tmp_path / "plugin")
        repo = marked_repo(tmp_path / "repo")
        bare = git_repo(tmp_path / "bare")
        chain = {"OWLERY_CHAIN": "/run/owl/chain"}
        for source in ("startup", "clear", "compact"):
            for where in (repo, bare):
                body = {"hook_event_name": "SessionStart", "source": source}
                body["cwd"] = str(where)
                assert start(json.dumps(body), root, environ=chain) == "", (
                    source,
                    where,
                )
        body = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
        assert start(body, root) == printed(str(repo), root)

    def test_accepts_a_session_whose_chain_variable_is_empty_or_absent(self, tmp_path):
        """#1691. An empty `OWLERY_CHAIN`, and a pane of a work item on the
        direct route, whose environment holds Owlery's other variables and not
        this one, each receive the core as a session anywhere does."""
        root = plugin(tmp_path / "plugin")
        repo = marked_repo(tmp_path / "repo")
        body = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
        direct = {
            "OWLERY_PANE_ID": "7",
            "OWLERY_HOOK_SOCKET": "/run/owl/hook.sock",
            "OWLERY_RUN": "/run/owl/owl-run",
        }
        for environ in ({"OWLERY_CHAIN": ""}, direct):
            out = start(body, root, environ=environ)
            assert out == printed(str(repo), root), environ
            assert out.startswith("AICD core from "), environ


test_census = census_case(TARGET)
