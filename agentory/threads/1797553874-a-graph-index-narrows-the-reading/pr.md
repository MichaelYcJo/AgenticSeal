Closes #1554

The question was whether the review agents should read a code-review-graph index, where a repository keeps one, to choose which files to open. The answer is no, and nothing in the plugin changes.

The reviewing agent was told to check for an index and read it. In the measured run it did so in 15 of its 16 recorded reviews. Over the same eight recorded review cases, it read 3.3% more tokens than a reviewer without the instruction, fewer in only 4 of the 8 cases. Two of the defects the cases are built to find were found in fewer reviews. The bar the owner set before the run was fewer tokens in at least 7 of the 8 cases with no finding lost, so the instruction is not shipped.

The first attempt at this question could not have answered it either way. Its instruction only permitted the read, and no reviewer took it up. This run also found that the measurement harness's sandbox would not run the tool from a temporary directory: two short pilot runs saw the command refused or not found. It does run from inside each case's own checkout, so each case installed the tool there for the run, and the cases were put back as they were afterwards.

The run cost 70.18 USD in all: three one-review pilots, then the reviewer suite twice at Opus, with and without the instruction.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
