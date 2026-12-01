# Questions for the planner: a new subject lives in a module of its own, and a file stays near the size its repository names (#1727)

The ticket left these judgments open, and the tree, the ticket's own text or a probe answered each. Nobody reopens them here: each line names where its grounds stand.

- The shape of the key in `agentory/config.json`: `frame/plan.md` *Alternatives considered* D1, on `frame/design.md` *Grounding* G1 to G3.
- Where the count runs, and which file holds it: D4 and D5, on G4, G5 and G9.
- How the guide's notice reaches the pull request body: D6, on G6 to G8.
- Whether the limit is judged for every counted file or only for a file the change grew: D2.
- Which glob the paths are read in: D3, on G10 to G12.
- Whether the proofer's rules stand in its definition or in the review skill: D8.
- What a subject is: D10.
- Which numbers the plugin sets: none, by the issue's own sentence, in `frame/design.md` *Scope*, out of scope.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does the installed workflow, run by GitHub Actions on a ready pull request, refuse a file past the limit in a repository whose committed `agentory/config.json` holds the key? This is the run on the real path of the issue's *Done when* line on the pull request check. The tree cannot answer it and no probe can: the run needs GitHub Actions on a pull request of a repository that set the key, a platform neither the framer's environment nor the build's machine has, and this repository takes no key (`frame/design.md` *Scope*, out of scope) | a person | (a) After the release that carries this work, the owner sets the key in a repository that runs the workflow, moves the workflow's version line, and reads the `hygiene` check on a ready pull request holding an unlisted file past the limit: a refusal there closes the row, and a pass or an error reopens phase 1. (b) The owner takes phase 1's run as enough, and the row closes with no run on GitHub | The work ships on phase 1's run of the workflow's own command line in the scratch repository, with a payload of a ready pull request (`frame/plan.md` *Phases*, phase 1) | open |
