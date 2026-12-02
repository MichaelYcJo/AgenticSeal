"""`skills/verify/scripts/gate_copy.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 2 moved the
units with them."""

import json
import os
import pathlib

import conftest
from conftest import (
    census_case,
    load_module,
    write,
)

TARGET = "skills/verify/scripts/gate_copy.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_copy_under_test")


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

    def test_accepts_a_tree_whose_roots_agree_and_one_part_differs(self, tmp_path):
        """Row A10. The root and every other part hold the same bytes, and one
        `gate_*.py` part differs, so the tree's parts ran and the row prints. A
        part that stands in one copy and not in the other is a difference too."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        for side in ("repo", "installed"):
            write(tmp_path, f"{side}/broad_gate.py", "root\n")
            write(tmp_path, f"{side}/gate_key.py", "key\n")
        write(tmp_path, "repo/gate_report.py", "mine\n")
        write(tmp_path, "installed/gate_report.py", "theirs\n")
        running = str(tmp_path / "repo/broad_gate.py")
        installed = str(tmp_path / "installed/broad_gate.py")
        root = str(tmp_path / "repo")
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"

        (tmp_path / "installed/gate_report.py").unlink()
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"

        write(tmp_path, "installed/gate_report.py", "mine\n")
        assert gate.gate_copy(root, plugin, running, installed) is None
        (tmp_path / "repo/gate_report.py").unlink()
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"

    def test_refuses_two_copies_whose_every_gate_file_agrees(self, tmp_path):
        """Row A10. Equal bytes over the root and each part print no row, and a
        file that is no part of the gate and differs does not print one."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        for side in ("repo", "installed"):
            write(tmp_path, f"{side}/broad_gate.py", "root\n")
            write(tmp_path, f"{side}/gate_key.py", "key\n")
        write(tmp_path, "repo/chain_check.py", "mine\n")
        write(tmp_path, "installed/chain_check.py", "theirs\n")
        running = str(tmp_path / "repo/broad_gate.py")
        installed = str(tmp_path / "installed/broad_gate.py")
        root = str(tmp_path / "repo")
        assert gate.gate_copy(root, plugin, running, installed) is None

    def test_accepts_an_installed_copy_that_cannot_be_read_as_different(self, tmp_path):
        """Row A10. A directory that cannot be listed, or a file that cannot be
        read, counts as different, so the row prints."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/broad_gate.py", "root\n")
        root = str(tmp_path / "repo")
        running = str(tmp_path / "repo/broad_gate.py")
        missing = str(tmp_path / "gone/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, missing) == "tree 1.2.3"


class Test_running_line:
    def test_accepts_a_root_the_running_copy_lies_under_as_the_trees(self):
        running = os.path.realpath(gate.RUNNING)
        version = gate.plugin_version(gate.gate_pieces.PLUGIN)
        assert gate.running_line(str(ROOT)) == (
            f"agentic gate: gate {running} (tree {version})"
        )

    def test_refuses_to_call_the_copy_the_trees_under_another_root(self, tmp_path):
        running = os.path.realpath(gate.RUNNING)
        version = gate.plugin_version(gate.gate_pieces.PLUGIN)
        assert gate.running_line(str(tmp_path)) == (
            f"agentic gate: gate {running} (plugin {version})"
        )


test_census = census_case(TARGET)
