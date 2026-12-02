# Questions for the planner: a crafter pays for the files it reads (#1751)

The issue left these open, and the tree or a probe answered them, so they are not rows:

- Whether the gate's module and its test file are split by subject: `frame/plan.md` *Alternatives considered*, D1, on `frame/design.md` *Grounding* G1, G3 and G4.
- Whether the split is a move apart from any behaviour change, and how a round reads it: D4 and D5, on G8 and G16.
- Whether rule 3 is cut into rows or a section: D7, on G11.
- Whether the crafter's guidance batches mutation runs, and whether the command allows it: D9, on G10.
- What the `context` line says: D10, on G9.
- Which run delivers the first *Done when* line's reading, who takes it and what it is compared with: D8, phase 4's *Verified by* cell, and G14.
- Which mechanisms were weighed beside a text rule: the rows of *Alternatives considered* that name a hook, a frontmatter field, a subcommand and a workflow.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does this repository set a `File length` key in `agentory/config.json`, and with which `guide`, `limit` and `paths`? The tree cannot answer it and no probe can: `templates/setup/config.md` *File length* makes each number and path the repository's own, and an entry of `exceptions` a person's to write. At `d6cc96733` the tree holds 36 Python files past 1,000 lines and 10 past 2,500 (G2) | a person | **No key**: nothing names a file that grows, and the split of this work can grow back unseen. **A `guide` alone over the shipped modules and the tests**: each pull request that grows a counted file past it prints the file in the gate's forms and in the pull request body, the proofer judges whether the file still holds one subject, and nothing is refused. **A `limit` too**: each counted file past it is refused at a ready pull request, so the pull request that sets it names every file already past it in `exceptions`, each with a reason in the owner's words | no key: the work sets none (*Scope*, out) | open |
| Q2 | What share of the context of the crafter that built phase 1 of #1716, which grew from 44,101 to 367,911 tokens, came from the results of its reads of `broad_gate.py` and `test_broad_gate.py`, against the output of its commands and its edits? The tree cannot answer it, and no probe could: the transcript the issue measured was not handed to the framer and was not found under `~/.claude/projects/` on this machine (G13). The issue gives the counts of the `Read` calls and not the size of their results | a measurement: `jq` over that transcript's tool results, summed by the file each `Read` and each ranged `Bash` read names, by whoever holds the transcript | **Most of the growth is those reads**: D1's saving is what the issue claims. **A small share**: the split saves a crafter less than the issue's title says, the growth is the turns' own, and the row of *Scope* item 7 is where that shows | the plan as framed: D1 stands on the module rule and G4 beside the cost, and *Scope* item 7 measures the result after the release | open |
