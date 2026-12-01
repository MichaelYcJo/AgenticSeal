Closes #1705

- "Which prefix the pull request's title takes: `fix:`" (`frame/plan.md` *Judgments of the run*)
- "The command already printed each hunk with the text around it, and the defect is that the widening had no bound, so a one-line change printed thousands of lines; the work bounds what exists and adds no command, and the issue's title carries `fix:`" (`frame/plan.md` *Judgments of the run*)
- "A diff driver the repository declares, a `diff=` attribute in `.gitattributes`" (`frame/plan.md` *Alternatives considered*)
- "rejected" (`frame/plan.md` *Alternatives considered*)
- "The bound is 40 lines" (`frame/plan.md` *Alternatives considered*)
- "chosen: in design F3 it cuts the lines printed beyond the changed ones by 59% for the cited repository, from 811,475 to 331,955, and by 46% for this one, from 808,560 to 437,576, while the widening of more than half of this repository's hunks still prints whole. For the cited repository the cut is 70% at 20 lines, where fewer than one hunk in five keeps its widening whole, and 42% at 100 lines. `frame/questions.md` Q1 holds what a later measurement would change" (`frame/plan.md` *Alternatives considered*)
- "The bound holds a `.md` path too" (`frame/plan.md` *Alternatives considered*)
- "chosen: the widening with no bound is one defect with three instances, the unit, the paragraph of a path that is not `.md` and the paragraph of a `.md` path, and design F2 shows the second at 8,983 lines. One rule then states what a hunk prints with, and the mark tells the reader of a cut table that rows were kept out" (`frame/plan.md` *Alternatives considered*)
- "Whether 40 lines is the bound that costs builders least." (`frame/questions.md` Q1)
- "40 lines, the `chosen` row of `frame/plan.md` *Alternatives considered* on the bound" (`frame/questions.md` Q1)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
