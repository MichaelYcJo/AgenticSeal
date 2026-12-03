#!/usr/bin/env python3
"""Which copy of `agentic gate` runs, and what the report says of it: the tree
the gate judges can ship its own gate, `shipped_gate` finds it, and
`copy_origin`, `gate_copy`, `running_line` and `redirect_line` say which copy
ran and which one the caller invoked, and `release` says which release a
record names for the run, where the copy that ran is no tree's own.
"""

import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")


# --- which copy of the gate runs, and the stamp says which ------------------
#
# `agentic gate` on the Bash tool's PATH is the installed plugin's, and this
# root script resolves every arm relative to itself (`PLUGIN` of `gate_pieces.py`). So a branch
# that changes the gate would be measured by the copy that predates the
# change: an installed copy can run fewer arms than the tree holds, and refuse
# a state the branch has repaired. CI runs the checkout's
# scripts (`.github/workflows/hygiene.yml`), and the gate exists to say what CI
# will say (`docs/running/the-broad-gate.md`), so the checkout's copy is the one that
# asks the question the merge is judged by. Where the gated tree ships one,
# `main` runs it in place of the running copy, with the same argument vector, and
# says so; every run's stderr names which copy ran, `tree` or `plugin`, with
# its version, and the panel's `gate` row says `tree <version>` where that
# copy's files differ from the one the caller invoked, or where no invoked
# copy was handed over to compare — the tree's copy run directly, or
# redirected by an installed copy that sets no `INVOKED_AS_VAR`
# (`gate_copy`). A
# tree that breaks an arm passes itself — that is the stated cost, named
# in the report by `tree` and caught at the pull request by the same scripts.

GATE_REL = os.path.join("skills", "verify", "scripts", "broad_gate.py")
# The running copy: the root script, which stands at `GATE_REL` under the
# plugin that loaded this part. Every function below compares it, and none
# reads this module's own `__file__`, which is not the copy that ran.
RUNNING = os.path.join(gate_pieces.PLUGIN, GATE_REL)
# `lib/core.py`, the one reader of a plugin's `.claude-plugin/plugin.json`.
CORE = "lib/core.py"


def shipped_gate(root):
    """The gate the tree at `root` ships, or None.

    None where the tree has no `skills/verify/scripts/broad_gate.py`, which is
    every repository that installs the plugin rather than developing it — for
    them nothing about the run changes. None too where that file IS the running
    one (`RUNNING`) by `os.path.realpath`, which is what keeps the tree's own copy from
    re-running itself: the redirected-to copy finds itself under the root and
    goes on to `gate()`.
    """
    candidate = os.path.join(root, GATE_REL)
    if not os.path.isfile(candidate):
        return None
    if os.path.realpath(candidate) == os.path.realpath(RUNNING):
        return None
    return candidate


def plugin_version(plugin):
    """`version` from `<plugin>/.claude-plugin/plugin.json`, or `?` where the
    file cannot be read or does not say -- a run never stops on the
    manifest. The manifest is read by `lib/core.py#manifest`, which loads
    as every other `lib/` module does: absent, it is the loader's sentence
    and exit 2."""
    version = sibling.load(CORE).manifest(plugin).get("version")
    return str(version) if version else "?"


def copy_origin(root, plugin=gate_pieces.PLUGIN, running=None):
    """`tree <version>` where the running copy lies under the gated root,
    `plugin <version>` otherwise, the version read from the running copy's
    own `plugin.json` — which copy ran, as the stderr line says it on every
    run (`running_line`) and the panel's `gate` row says it where it differs.

    A path does not fit `PANEL_VALUE_WIDTH`; a version alone does not tell a
    branch cut from the tag apart from the tag. The pair says where the copy
    came from and which release it belongs to, and the line `main` writes to
    stderr carries the path in full, the way `moved_line` carries what the
    panel cannot. Elided at the frame (`fit`), so a long
    version is a shorter label and never a wider row. `running` is the
    running copy (`RUNNING`) unless a case names another. The two paths are compared resolved.
    """
    running = RUNNING if running is None else running
    tree = root is not None and gate_pieces.gitcmd_module().inside(
        os.path.realpath(running), os.path.realpath(root)
    )
    origin = "tree" if tree else "plugin"
    return gate_pieces.stamp_module().fit(f"{origin} {plugin_version(plugin)}")


def release(root, plugin=gate_pieces.PLUGIN, running=None):
    """The release the run block's `plugin:` line names for a run of the
    copy RUNNING (the running copy unless a case names another) over the
    tree at ROOT, the version of PLUGIN's manifest, or None.

    None where the running copy lies under ROOT, because the tree's manifest
    names the last release until the release's own pull request moves it, so
    its version names a tag whose code is other code. None too where the
    manifest cannot be read, names no version, or names one that is not
    `lib/fields.py#PLUGIN`'s shape: the run does not stop for it, and its
    record names no release. A version is read here and judged by that shape
    alone, the one the reader of the record holds the line to."""
    running = RUNNING if running is None else running
    if root is not None and gate_pieces.gitcmd_module().inside(
        os.path.realpath(running), os.path.realpath(root)
    ):
        return None
    version = sibling.load(CORE).manifest(plugin).get("version")
    fields = sibling.load("lib/fields.py")
    shape = fields.RUN_BLOCK.keys[fields.PLUGIN].shape
    if isinstance(version, str) and shape.fullmatch(version):
        return version
    return None


def gate_files(script):
    """The base names of the gate's own files in the directory of `script`:
    the root and each `gate_*.py` part, sorted. The copy that runs is these
    files, so a branch that changed a part changed the copy. Raises
    `OSError` where the directory cannot be listed."""
    root = os.path.basename(script)
    return sorted(
        name
        for name in os.listdir(os.path.dirname(script))
        if name == root or (name.startswith("gate_") and name.endswith(".py"))
    )


def _same_bytes(mine, theirs):
    """Whether the two files hold the same bytes. Raises `OSError` where
    either cannot be read, which `gate_copy` reads as different."""
    with open(mine, "rb") as a, open(theirs, "rb") as b:
        return a.read() == b.read()


def gate_copy(root, plugin=gate_pieces.PLUGIN, running=None, installed=None):
    """The panel's `gate` row, or None where it would say nothing.

    In this repository every run is redirected to the tree's copy, so a row
    printed on every run would read `tree <version>` every time and tell
    nobody anything. It prints only where the copy that measured the tree is
    NOT the copy the caller invoked:

      - the running copy lies under the gated root, AND
      - its files differ from `installed`, the copy the caller invoked, whose
        path the redirect hands the child in `INVOKED_AS_VAR` and `main`
        passes here; or `installed` is None — the tree's copy invoked
        directly, or redirected by an installed copy that sets no
        `INVOKED_AS_VAR`, either way with no path handed over — which is the
        direction that says more when it cannot tell.

    A repository that ships no gate runs the invoked copy, which is not under
    its root, so it gets no row: there the row would carry no information.

    **Two bounds, named rather than claimed.** It compares the gate's own
    files, the root and each `gate_*.py` part beside it (`gate_files`), so a
    tree that changed a sibling arm (`chain_check.py`, say) or the recorder's
    directory and none of them prints no row although the arms it runs are
    the tree's, and a file named `gate_<x>.py` that is no part of the gate
    counts as one; and an installed copy that cannot be listed or read counts
    as different, so the row prints. A part that stands in one copy and not
    in the other counts as different. Versions are not compared: within a release cycle the tree's
    `plugin.json` equals the installed one until the release bumps it, so a
    branch that changed the gate would print nothing exactly when it matters.
    """
    running = RUNNING if running is None else running
    if root is None or not gate_pieces.gitcmd_module().inside(
        os.path.realpath(running), os.path.realpath(root)
    ):
        return None
    if installed:
        try:
            names = gate_files(running)
            if names == gate_files(installed) and all(
                _same_bytes(
                    os.path.join(os.path.dirname(running), name),
                    os.path.join(os.path.dirname(installed), name),
                )
                for name in names
            ):
                return None
        except OSError:
            pass
    return copy_origin(root, plugin, running)


def running_line(root):
    """The one stderr line every run carries once the root has resolved:
    the running copy's absolute path and which copy it is."""
    return f"agentic gate: gate {os.path.realpath(RUNNING)} ({copy_origin(root)})"


def redirect_line(root, shipped):
    """What `main` writes before handing the run to the tree's own copy."""
    return (
        f"agentic gate: {root} ships its own gate; running {shipped} "
        f"(tree {plugin_version(root)}) in place of "
        f"{os.path.realpath(RUNNING)} (plugin {plugin_version(gate_pieces.PLUGIN)})"
    )
