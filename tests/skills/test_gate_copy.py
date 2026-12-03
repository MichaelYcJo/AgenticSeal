"""`skills/verify/scripts/gate_copy.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 2 moved the
units with them."""

import json
import os
import pathlib

import conftest
import pytest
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


class Test_release:
    def test_accepts_the_version_of_a_copy_outside_the_gated_tree(self, tmp_path):
        """#1584, S1: a copy that stands outside the gated root names the
        release its manifest holds, as the run block's `plugin:` line."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        running = str(tmp_path / "plugin" / "broad_gate.py")
        assert gate.release(str(tmp_path / "repo"), plugin, running) == "1.2.3"

    def test_refuses_to_name_the_release_of_the_trees_own_copy(self, tmp_path):
        """#1584, S2: a copy under the gated root is the tree's, whose
        manifest names the last release until the release's own pull request
        moves it, so it names none. Seen red with the test of the copy's
        place taken out, which named the manifest's version."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        running = str(tmp_path / "repo" / "broad_gate.py")
        assert gate.release(str(tmp_path / "repo"), plugin, running) is None

    @pytest.mark.parametrize(
        "manifest",
        [
            None,
            "[1, 2]",
            "{}",
            '{"version": 3}',
            '{"version": "1.2"}',
            '{"version": "v1.2.3"}',
        ],
        ids=[
            "no manifest",
            "a manifest that is no object",
            "no version",
            "a version that is no string",
            "a version of two numbers",
            "a version with a v",
        ],
    )
    def test_refuses_a_manifest_that_names_no_release(self, tmp_path, manifest):
        """#1584, S3: a manifest that cannot be read, holds no version, or
        holds one that is not three whole numbers names no release, and the
        run does not stop for it."""
        if manifest is not None:
            write(tmp_path, "plugin/.claude-plugin/plugin.json", manifest)
        running = str(tmp_path / "plugin" / "broad_gate.py")
        plugin = str(tmp_path / "plugin")
        assert gate.release(str(tmp_path / "repo"), plugin, running) is None

    def test_accepts_a_release_where_the_gate_has_no_root(self, tmp_path):
        """No root, as `copy_origin` reads it, is no gated tree the copy lies
        under, so the copy stands outside it and names its release."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        running = str(tmp_path / "plugin" / "broad_gate.py")
        assert gate.release(None, plugin, running) == "1.2.3"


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

    def test_accepts_an_installed_copy_that_cannot_be_listed_as_different(
        self, tmp_path
    ):
        """Row A10. A copy whose directory cannot be listed counts as
        different, so the row prints."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/broad_gate.py", "root\n")
        root = str(tmp_path / "repo")
        running = str(tmp_path / "repo/broad_gate.py")
        missing = str(tmp_path / "gone/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, missing) == "tree 1.2.3"

    def test_accepts_a_part_of_the_installed_copy_that_cannot_be_read_as_different(
        self, tmp_path
    ):
        """Row A10. A copy that lists, with a part that cannot be opened as a
        file, counts as different, so the row prints. The part is a directory
        under the part's name, which needs no permission bits: `open` raises
        `IsADirectoryError` on POSIX and `PermissionError` on Windows, both
        `OSError`, and the case holds for root and on either platform."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/broad_gate.py", "root\n")
        write(tmp_path, "repo/gate_report.py", "part\n")
        write(tmp_path, "installed/broad_gate.py", "root\n")
        (tmp_path / "installed/gate_report.py").mkdir()
        root = str(tmp_path / "repo")
        running = str(tmp_path / "repo/broad_gate.py")
        installed = str(tmp_path / "installed/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"

    def test_accepts_a_part_withheld_by_its_permission_bits_as_different(
        self, tmp_path
    ):
        """Row A10. The same given by the other way a file cannot be read: its
        mode is 0. It needs a platform where mode bits stop the reader and a
        user they stop, so it skips on Windows and under root, where the case
        above holds the given."""
        plugin = a_plugin(tmp_path / "plugin", "1.2.3")
        write(tmp_path, "repo/broad_gate.py", "root\n")
        write(tmp_path, "repo/gate_report.py", "part\n")
        write(tmp_path, "installed/broad_gate.py", "root\n")
        write(tmp_path, "installed/gate_report.py", "part\n")
        withheld = tmp_path / "installed/gate_report.py"
        withheld.chmod(0)
        if os.access(withheld, os.R_OK):
            pytest.skip("mode bits do not stop this user or platform from reading")
        root = str(tmp_path / "repo")
        running = str(tmp_path / "repo/broad_gate.py")
        installed = str(tmp_path / "installed/broad_gate.py")
        assert gate.gate_copy(root, plugin, running, installed) == "tree 1.2.3"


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
