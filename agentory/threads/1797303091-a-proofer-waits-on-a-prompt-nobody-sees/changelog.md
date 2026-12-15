### Fixed

- **A background agent no longer waits on a prompt nobody sees when it reads a saved output (#1982).** In `release: 0.60.0`, #1938's round 2 proofer read with `sed -n` a file the harness had saved its own earlier output to, outside every working directory, and made no progress for 85 minutes. `skills/agent-contract/SKILL.md` gains rule 23, which every agent receives: a shell command reads no file outside the agent's worktree, its clone and its scratch directory; a file outside them, the plugin's own among them, is opened with `Read`, `Grep` or `Glob`; a command whose output may be long writes it to the scratch directory by its own redirect; and no tool opens a file the harness saved a result to, the agent making the call again instead. `skills/implement/framing.md` offers `sed -n` and `wc -l` only inside those three directories and pages any other file with `Read`. `docs/running/the-agent-set.md` states the rule, and `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins its spellings. An agent spawned under an earlier release carries no rule 23.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-15 | `skills/agent-contract/SKILL.md` rule 23 keeps an agent's shell reads inside its worktree, clone and scratch directory and opens no saved result; `skills/implement/framing.md` *Rules* gives the `sed -n` shell form only inside them | a shell read of a path outside the working directories can wait for a person's approval, and a background agent's prompt waits where nobody answers it, 85 minutes in #1938's round 2 | https://github.com/MichaelYcJo/AgenticSeal/issues/1982 |
