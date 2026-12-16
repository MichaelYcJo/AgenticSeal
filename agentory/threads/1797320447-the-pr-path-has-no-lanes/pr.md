Closes #1872

The path of a work item in the pull request body is now drawn in lanes, one for each kind of party that took a step. A work item whose frame says it changes a flow a user follows also carries the builder's drawing of that flow, which the body shows and the inspector checks against the code.

Before merging, look at this pull request's two drawings on GitHub. GitHub draws Mermaid in the browser, and no command here showed the result. Two questions stand on their defaults and are quoted below:
- Q1: do the lanes read?
- Q2: should the body also draw withheld inspections?

This run's own inspection withheld once, over a lane that could be drawn empty. A lane with no step is now not drawn at all.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
