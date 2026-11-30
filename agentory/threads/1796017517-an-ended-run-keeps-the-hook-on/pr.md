Closes #1672

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "The automation hook refused a question in a worktree whose run had ended, which it was not meant to do; the work corrects that refusal and adds no behaviour a run did not have." (`frame/plan.md` *Judgments of the run*)
- "A work item's run has ended where its `inspection.md` is cleared at HEAD, as `skills/code-review/scripts/pr_body.py#_cleared_at_head` reads it, and the hook drops that work item before it decides." (`frame/design.md` D1)
- "The change makes the hook allow more, and a failure of the new reading refuses as the hook did before this work." (`frame/design.md` D4)
- "Each costs one question that should have waited (G5)." (`frame/design.md` D4)
- "Prompt budget: the change puts no question to a person." (`frame/design.md` D7)
- "the refusal of an `AskUserQuestion` call made in a worktree whose work item's inspection is cleared at HEAD" (`frame/design.md` *Removes*)
- "the run has ended (D1, G2), and the refusal caught nothing there (G1)" (`frame/design.md` *Removes*)
- "One whose run ended without a cleared inspection refuses as before." (`frame/plan.md` *Operational impact*)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
