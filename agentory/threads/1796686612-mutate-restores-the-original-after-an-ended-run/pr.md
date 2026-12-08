Closes #1863

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "`agentic mutate` left a mutant on disk where its run ended before the restore, a defect #1863 reports against what the command's verify file promised; the command now keeps the original in a copy and a later start restores it, and it adds no command and no argument." (`frame/plan.md` *Judgments of the run*)
- "The Windows legs of `tests` skip the cases of a kill or Ctrl-C of `agentic mutate` and its next start, of the copy read under the run's `msvcrt` lock, of a run ending between a start's open and lock, and of a start's own restore that does not land, S19 (run 47959611681), and the orchestrator's machine is macOS, so no run of this release reaches them on Windows: does the work merge into the release branch without those runs?" (`frame/questions.md` Q1)
- "**merge without those Windows runs**, since a merge into the release branch is undone by a revert before the release, and the owner merges the release into `main`" (`frame/questions.md` Q1)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
