Part of #1554

The measured run ships nothing, and #1554 stays open. With a sentence in the proofer's definition allowing it to read a code-review-graph index, 18 proofer runs at Opus built the index each time and called it in none. That rules out a saving from the sentence, so the comparison side was not run and both the sentence and the eval setup were reverted.

The run did not test what the issue asks. The sentence applied only where the prompt names a worktree with an index, and every eval case names "the clone" instead. A later measurement needs case prompts that meet that condition.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
