#!/usr/bin/env python3
"""rules_notices -- the check lines `rules.py` did not read, as notices.

  rules_notices.py [ROOT]

`agentic rules --check` gates inside `tests/behaviour/
test_this_repository_passes_its_own_checks.py`, whose capture keeps its
output, so the hygiene workflow's step *the check lines rules.py did not
read* runs this to put each line that opens like a check line and is not one
on the pull request: `::notice file=<path>,line=<line>::not read: <heading>:
<why>`, one per line, and nothing else on stdout. Under
`lib/stop_commands.py` each line is queued through `lib/console.py#emit`
and the wrapper prints it after the runner's commands resume. The fields come from
`skills/settle/scripts/rules.py`'s own readers, `rule_files` and
`unread_lines`, so a path holding `:` or `,` is named exactly, and the line
is formed through `lib/console.py#workflow_command`, the one escape of a
workflow command (#1740).

ROOT is the repository to read, the current directory by default.

Exit code: 0 once the tree is read, whether or not any line was unread; 2
where `rules.py` cannot read it, with the reason on stderr and no notice
printed. The step is a report and passes whatever this exits.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from; it
# loads every other module this script reads.
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import sibling  # noqa: E402

console = sibling.load("lib/console.py")
rules = sibling.load("skills/settle/scripts/rules.py")


def notices(root):
    """`[line]`: the notice of each unread check line in the rule files of the
    tree at ROOT, in the order `rules.rule_files` lists the files."""
    return [
        console.workflow_command("notice", f"not read: {heading}: {why}", path, number)
        for path, text in rules.rule_files(root).items()
        for number, heading, why in rules.unread_lines(text)
    ]


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    root = os.path.abspath(args[0] if args else os.getcwd())
    try:
        found = notices(root)
    except rules.Unreadable as refused:
        sys.stderr.write(f"rules_notices: {refused}.\n")
        return 2
    for line in found:
        console.emit(line)
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
