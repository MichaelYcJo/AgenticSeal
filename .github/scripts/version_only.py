#!/usr/bin/env python3
"""version-only -- whether a pull request changes `.claude-plugin/plugin.json`
and no other path (#1822).

  version_only.py [--base REF] [--head REF]

The `tests` workflow runs it on a pull request into a branch under
`release/`, on the checkout of the pull request's merge ref, where `HEAD^1`
is the base's tip and `HEAD` is the merge. The list it judges is every path
the diff of `--base` (default `HEAD^1`) to `--head` (default `HEAD`) adds,
modifies or deletes, from `git diff --name-only --no-renames -z`. With
renames off, a rename lists both its paths, so a file renamed to or from
`.claude-plugin/plugin.json` is a list of two paths and no skip.

The skip is reported for the list of exactly one path, `VERSION_FILE`, and
for no other: an empty diff, one other path, the version file with any other
path, and a rename are not it. The version file's own deletion is it, since
the release pull request into `main` runs every leg on that tree. The
answer goes to `$GITHUB_OUTPUT` as `skip=true` or `skip=false` where the
runner sets it, and one line to stdout either way.

The reason is the release's: the pull request that moves the version is the
last into the release branch, and the release pull request into `main` runs
every `pytest` leg on the same tree, so the legs of the pull request before
it read nothing the release does not read again
(`docs/releasing/release-checklist.md` *The release pull request*).

**A list it cannot read is a red run, never a skip.** Where `git diff` does
not run or exits non-zero, the script names the command's line on stderr,
writes no output and exits 2. The workflow reads no output as no skip, so
every leg runs, and the red job is the sign that the read broke.

Exit codes: 0 the list was read and the answer printed -- 2 the list could
not be read.

Standard library only.
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from; it
# loads every other module this script reads.
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import sibling  # noqa: E402

console = sibling.load("lib/console.py")
gitcmd = sibling.load("lib/gitcmd.py")

VERSION_FILE = ".claude-plugin/plugin.json"


def changed_paths(root, base, head):
    """The paths of the diff of BASE to HEAD in the repository at ROOT, one
    entry each, a rename as the two paths it names. `gitcmd.Failed` where
    git gave no answer."""
    done = gitcmd.git(
        root, "diff", "--name-only", "--no-renames", "-z", base, head, "--", check=True
    )
    return [path for path in done.stdout.split("\0") if path]


def is_version_only(paths):
    """True for the list of exactly the version file, and for no other."""
    return list(paths) == [VERSION_FILE]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--base", default="HEAD^1")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--root", default=".")
    args = parser.parse_args(argv)
    try:
        paths = changed_paths(args.root, args.base, args.head)
    except gitcmd.Failed as problem:
        print(f"the changed paths could not be read: {problem.line}", file=sys.stderr)
        return 2
    skip = is_version_only(paths)
    console.write_output("skip", "true" if skip else "false")
    print(
        f"{len(paths)} changed path(s): "
        + ("the version file alone, skip" if skip else "not the version file alone")
    )
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
