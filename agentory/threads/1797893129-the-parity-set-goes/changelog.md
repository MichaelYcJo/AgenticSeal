### Removed

- **The parity set leaves the plugin, since no port from another codebase is planned (#2076).** The skills `legacy-parity` and `parity-setup` (with the command `/agentic:parity-setup`), the agent `tracer`, `templates/setup/parity.json`, the pull request check's parity arm, the `original:` line of a round block and of a verdict block, and the first setup's question about a port are gone. The review document that held the parity arm is now `docs/running/the-routing-declaration.md`.

  If your repository declared `agentory/parity.json`:

  - Nothing reads the file any more. Delete it.
  - Nothing reads `~/.claude/agentic/parity-paths.json`. You may delete it.
  - The check now refuses an `original:` line, as no field of its block, in a record of a work item that is still open. Remove the line in a new commit.
  - A workflow that runs an earlier release's check, by its pin or by a gate record that names that release, still asks for the `original:` line while `agentory/parity.json` stands. Deleting the file ends that. To move the pin, run `agentic pr-checks remove` and then `agentic pr-checks install`.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The first setup asks no question about porting from an existing codebase | no port is planned, so the set the question led to is gone | https://github.com/MichaelYcJo/AgenticSeal/issues/2076 |
| 2026-12-22 | A review round and an inspection compare with no original codebase | the same | https://github.com/MichaelYcJo/AgenticSeal/issues/2076 |
| 2026-12-22 | The `Implementation` row of the routing names no finding-out step sent to an agent | the agent that took the step is gone | https://github.com/MichaelYcJo/AgenticSeal/issues/2076 |
