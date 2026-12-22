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

**`agentic unverified` names a memo of the old form at its head's line, with
the rewrite, and exits 1, and names a fence like a block as not read without
changing its exit code.** The old form is a memo holding the line
`| Item | Who must answer |`, the head of the table a memo held before its
rows were blocks. A count of such a memo's rows would be a reading of a form nothing
reads, so the command says which line it is and that each row is rewritten as
a block. A fence whose info string opens `aicd` or `iadd` and whose line is
not the opener may hold a row its writer meant, so it is named for the reader
of the line, and no script guesses what it holds.
check: tests/lib/test_gaps.py tests/skills/test_unverified_check.py
