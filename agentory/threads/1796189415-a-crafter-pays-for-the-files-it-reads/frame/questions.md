# Questions for the planner: a crafter pays for the files it reads (#1751)

The issue left these open, and the tree or a probe answered them, so they are not rows:

- Whether the gate's module and its test file are split by subject: `frame/plan.md` *Alternatives considered*, D1, on `frame/design.md` *Grounding* G1, G3 and G4.
- Whether the split is a move apart from any behaviour change, and how a round reads it: D4 and D5, on G8 and G16.
- Whether rule 3 is cut into rows or a section: D7, on G11.
- Whether the crafter's guidance batches mutation runs, and whether the command allows it: D9, on G10.
- What the `context` line says, and what it counts as a call's context: D10 and D15, on G9 and G14.
- Which run delivers the first *Done when* line's reading, who takes it and what it is compared with: D8, phase 4's *Verified by* cell, and G14.
- What share of a crafter's context its reads of the two files were: the transcript the issue measured is not on this machine (G13), three other crafters' transcripts were read in its place (G17), and no answer changes what this work builds, since D1 stands on the module rule and *Scope* item 7 of `frame/design.md` sends the comparison to the owner.
- Whether the builder's closing read or the read of a spilled result changes: D11 and D12.
- How the first *Done when* line stands at the pull request: *Scope* item 7 of `frame/design.md`.
- Which mechanisms were weighed beside a text rule: the rows of *Alternatives considered* that name a hook, a frontmatter field, a subcommand and a workflow.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does this repository set a `File length` key in `agentory/config.json`, and with which `guide`, `limit` and `paths`? The tree cannot answer it and no probe can: `templates/setup/config.md` *File length* makes each number and path the repository's own, and an entry of `exceptions` a person's to write. At `d6cc96733` the tree holds 36 Python files past 1,000 lines and 10 past 2,500 (G2) | a person | **No key**: nothing names a file that grows, and the split of this work can grow back unseen. **A `guide` alone over the shipped modules and the tests**: each pull request that grows a counted file past it prints the file in the gate's forms and in the pull request body, the proofer judges whether the file still holds one subject, and nothing is refused. **A `limit` too**: each counted file past it is refused at a ready pull request, so the pull request that sets it names every file already past it in `exceptions`, each with a reason in the owner's words | no key: the work sets none (*Scope*, out) | open |
