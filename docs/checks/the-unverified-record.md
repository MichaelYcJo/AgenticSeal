# The unverified record

What `skills/verify/scripts/unverified_check.py` reads, for a person who
changes it.

**Handed an `agentory/` root's own `threads` path that holds no work item,
`agentic unverified` exits 0 and names the settled root.** That is the state
a complete settle ends in, an empty directory on disk or none in a fresh
checkout, and a session runs the command after the settle. Every other
path holding no `gaps.md` is exit 2, a tree with no `agentory/` root and work
items none of which carries a `gaps.md` among them, which keeps a
misspelt path from passing in silence. No workflow runs the command.
check: tests/skills/test_unverified_check.py

**A `## Not verified` row whose first word looks like `closed` and is
not it is counted open, and the reader names it with the spelling that
closes a row.** The first word is the Item cell's text up to its first
whitespace. It looks like `closed` where, in any case, it is `closed`
alone or `closed` followed by a character that is no letter, digit or
underscore, as `closed:`, `closed.` and `Closed` are.
`agentic unverified` prints the line beneath the row's `open` line, and
`agentic settle` prints it beneath the row's `open in gaps.md:` line.
Neither changes a count or an exit code for it. In milestone
`release: 0.60.0` a row written `closed: <text>` stood open with no line
saying why, and finding the cause took a read of `lib/gaps.py`. Whether
the row meant to close is the judgment of whoever reads it.
check: tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py
