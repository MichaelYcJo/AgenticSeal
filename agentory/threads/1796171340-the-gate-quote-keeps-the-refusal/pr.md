Closes #1739

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "`agentic gate` already quoted a failing chain arm's first lines so that the orchestrator sees why the arm failed, and notices printed ahead of a refusal pushed that refusal out of the quote; the change restores what the quote was for and adds no behaviour." (`frame/plan.md` *Judgments of the run*)
- "`CONTRIBUTING.md` *What a change to a gate must carry*" (`frame/design.md` *Grounding*)
- "a case seen red before the fix, and a stated failure direction. The direction is neither: the check refuses and passes exactly what it did, so no exit code moves (*User scenarios & acceptance*, *Exit codes stand*)" (`frame/design.md` *Grounding*)
- "H1" (`frame/design.md` *Data & interfaces*)
- "The chain check's output, in this order: (a) the line naming how the run was judged, and under `--worktree` the line saying so; (b) every refusal, the file-length arm's first and then the other arms' in the order they run, as at `25c8efa25`; (c) where the run ends with exit 2, the reason, on stderr; (d) every notice the run prints, last: on stdout where the run ends with 0 or 1, and on stderr after the reason where it ends with 2 or an exception leaves `main`. The notices keep the order the arms produce them in, the file-length arm's last, as #1727's cases pin. No notice line prints before a refusal or a reason" (`frame/design.md` *Data & interfaces*)
- "The file-length arm's own statement that its refusals print first and its notices last, so that they push nothing out of the gate's quote" (`frame/design.md` *Removes*)
- "the docstring's `Exit:` paragraph, which states H1 for every arm (*Scope* item 2)" (`frame/design.md` *Removes*)
- "The `Exit:` paragraph's clause that the file-length arm's notices follow an exit 2's reason" (`frame/design.md` *Removes*)
- "the same paragraph's statement of H1, which places every notice after the reason" (`frame/design.md` *Removes*)
- "The comment above the file-length arm stating that arm's order" (`frame/design.md` *Removes*)
- "the docstring's statement of H1; the comment may cite it" (`frame/design.md` *Removes*)
- "the `tests` workflow's legs on Linux and Windows for the new cases. The build ran them on macOS alone" (`gaps.md` *Not verified*)
- "the orchestrator, reading the `tests` workflow on the pull request" (`gaps.md` *Not verified*)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
