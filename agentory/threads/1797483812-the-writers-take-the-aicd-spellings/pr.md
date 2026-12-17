Part of #2017

The method is now called AICD everywhere the plugin writes or names it. The previous release taught the plugin to read the new spellings beside the old ones, so a record written either way already counted. This one switches what the plugin writes: every block in a review record, an inspection or a gate record opens with `aicd`, a session's commit ends with an `AICD-Routing` trailer, and the line the session-start hook prints opens with `AICD core from`. The documents, skills, agent definitions, templates and both READMEs name the method AICD, and its document moved from `docs/method/iadd.md` to `docs/method/aicd.md`.

Old records keep working. Every reader still takes `iadd` blocks and the `IADD-Routing` trailer, so threads and commits written before this release are read as before. The records folder's marker line is the one spelling still written the old way: a collaborator on an older plugin finds the folder only by that line, and a new spelling there would hide the folder from their plugin without a word.

A repository whose pull request workflow is pinned to a release from v0.50.0 through v0.61.1 breaks at this update. That workflow's step looks for an `iadd` block to learn which release to run, finds an `aicd` one, falls back to the old pinned check, and that check refuses each new review record as having no round block. Running `agentic pr-checks remove` and then `agentic pr-checks install` once writes the workflow again and repairs it. The READMEs, the pull request check's document, the config template and the workflow template now say so; earlier they said an update moves nothing in such a workflow. A run of the v0.61.1 and v0.62.0 readers over this release's records showed both the refusal and the repair.

The method's one-line description and its tagline are quoted in the two READMEs. The method document points to `README.md` for them instead of repeating them, because the check that refuses a passage pasted into a second document would otherwise have to be dodged or loosened.

Still open: the specification's links keep the old path until its own repository renames, which is why this is part of #2017 and not its close, and the owner takes a new baseline for the review and inspection graders, which now read both spellings.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
