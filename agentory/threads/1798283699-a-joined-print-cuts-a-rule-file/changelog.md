### Fixed

- **The rule that a rule file is printed in a command of its own now stands in the core, which every agent holds, and a session in a repository with an `agentory/` root holds from its start (#2182).** The shell shows about 30,000 bytes of one command's output and saves the rest to a file, so a party that joined several files in one command read some of them only in part. The rule stood at one step of the orchestration file, which a session reads only after it has opened that file, and in the opening of the review skill. It now covers each file whose rules a party follows, the plugin's, the repository's or the user's. A file or section longer than the shell shows is printed in parts to its end. Nobody is asked to read less. The openings of `implement`, `code-review`, `settle` and the orchestration file send a session whose context does not hold the core to it before a supporting file. The agent contract and the framing rules now ask for independent reads in one message of several calls, where "one call" could be taken as one command that joins the files. Nothing enforces the rule: a joined command is cut as before. Two cases are left as they were. A session that a text outside the plugin sends straight to a plugin file by its path may still join that first file with another. A session doing work outside the AICD process is not sent to the rule.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-26 | The core states that each rule file is printed in a command of its own, a session without the core is sent to it first, and batched reads are asked for as one message of several calls | a rule at one step was read too late, and sessions kept cutting their own output | https://github.com/MichaelYcJo/AgenticSeal/issues/2182 |
