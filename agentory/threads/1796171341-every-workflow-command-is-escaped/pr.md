Closes #1740

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "The writers of workflow commands already meant each value they print as text, and a value holding `%`, a line break, `:` or `,` could point the runner at another file or read as a command; the change makes each line say what its writer meant and adds no behaviour." (`frame/plan.md` *Judgments of the run*)
- "What the pull request states for the failure direction, the prompt budget and what the checks read, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a check: no check blocks or allows more, no question is put to a person, and no check reads a form it did not read before." (`frame/plan.md` *Judgments of the run*)
- "Each writer prints the same line as before for a value that holds none of the escaped characters, and every exit code stays (S10). The change adds no prompt, hook or question. The hygiene step takes its fields from `rules.py`'s own readers in place of re-reading its printed line, so a path holding `:` or `,` is named where the old `sed` dropped or cut it, and the step stays a report that passes whatever the module exits (S5, S6)." (`frame/plan.md` *Judgments of the run*)
- "The `sed` that re-reads `rules.py`'s printed unread line, a second reader of that line" (`frame/design.md` *Removes*)
- "`.github/scripts/rules_notices.py` (*Scope* item 5), which takes the fields from `rules.py`'s readers. The module replaces the `sed` in the same step, so the work adds no step and no check." (`frame/design.md` *Removes*)
- "The value `$old` in the version refusal's annotation" (`frame/design.md` *Removes*)
- "The plain log line `version: $old -> $new` that the step prints before the refusal names it (G7)." (`frame/design.md` *Removes*)
- "The escape written inside the annotation writer's CI branch" (`frame/design.md` *Removes*)
- "*Scope* item 1's unit, which the annotation writer calls." (`frame/design.md` *Removes*)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
