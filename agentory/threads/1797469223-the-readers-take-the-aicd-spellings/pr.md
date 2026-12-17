Part of #2017

The method is being renamed from IADD to AICD, and this is the first of two steps: the plugin now reads the new spellings, and still writes only the old ones. A record's block may open with `aicd` as well as `iadd`, and a commit's routing trailer may read `AICD-Routing` as well as `IADD-Routing`. The pull request check, `agentic close`, `agentic stamp`, `agentic pr-body` and the settle read either spelling alike, and a message that quotes a line quotes it as the record or the commit carries it. Nothing a command or a template writes changes, so a check pinned to an older release still reads what this release writes. The second step, moving the writers and renaming the method in the skills, agents and README, waits for a release that carries this one.

The readers' spellings are written apart from the writers', so the second step's one-line change to what a command writes takes nothing from what the checks read. Two review rounds found places where the reader's list was built from the writer's constant, and each now has a case that moves the writer and asserts the reader still takes both spellings.

The core's rule that a script reads a form's line "in the one spelling the form gives it" is rewritten: a form gives a line a second spelling only across a rename. The owner chose to rewrite it rather than leave it. The core sits at the 10,000-character cap of what the session-start hook prints, so the sentence is shorter than the frame proposed, and the longer reason stands in `docs/running/what-a-script-gates.md`.

The owner also chose to leave the eval graders and the dated experiment's reader on `iadd` until the second step, when the templates they grade move. Whether the records root's marker, which names IADD, is renamed at all is still open, for the second step's frame to weigh.

The new spellings were checked on the real path in a scratch clone. With 15 block openers rewritten to `aicd`, both checks printed and exited exactly as before. Commits carrying `AICD-Routing` were judged like `IADD-Routing` under a stand-in for GitHub's pull request event, so no real pull request was read. The settle listed the `no work item` commit and neither of the others.

The first inspection cleared, then lapsed when a record outside the closing set was committed after it. A second inspection read the record-only commits since and cleared again.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
