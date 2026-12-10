Closes #1925

The inspector keeps its step and its judgment on what a run shows. It now compares only the records that leave the work item against the tree and the issue:
- the parts of the frame a script reads;
- `changelog.md`;
- the open rows of `gaps.md` *Not verified*;
- the row that names the title's prefix.

It reads every other record sentence as a claim that tells it what to re-run, so a difference that stands in those records alone no longer withholds.

After a withheld verdict:
- a repair that is small by count goes to the inspector with no round;
- the next inspection reads the earlier reasons and the branch's own commits since, and not a base merge's commits;
- the broad run and the inspector start side by side.

The reading of 828 verdicts over 510 work items grounds the change (#1925, issuecomment-7591528705):
- 166 of the 246 withheld verdicts stood on a record sentence alone;
- none of the 27 defects the inspector caught that no round had caught came from comparing record sentences.

The core's invariants are unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
