### Changed

- **An agent prints a search's paths before its lines and opens a file at the section its step names (#2081).** `skills/agent-contract/SKILL.md` gains rule 24, which every agent receives at its start. A search over more than one file prints `git grep -l`, or `git grep -c` where the count in each file is what the step reads, and then the lines of only the files the step reads next. A file is opened from its section's heading to the next heading of the same or a higher level, by a `sed -n` range on the heading's words, or by `Read` with an offset and limit taken from `git grep -n -E '^#{2,6} ' <file>`. A search whose every matching line the step judges, a diff a round reviews, a probe's figures and a check's verdict lines stay whole. In the transcripts of one milestone's 20 agents, command output was 67 % of what their tools returned, and the line searches over more than one file printed 1,647,970 characters where the paths alone would have printed 79,254. Every spawn's payload grows by the rule's bytes. `docs/running/the-agent-set.md` *What a spawn costs* states the rule and why.

- **The framer's reading bound cites the rule.** `skills/implement/framing.md` *Bound each call, not the reading.* no longer gives its own `sed -n '<a>,<b>p'` form for part of a large file, since it would have told the framer a second way to read part of a file by line numbers. It cites rule 24.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-21 | `skills/implement/framing.md` *Bound each call, not the reading.* sends the framer to contract rule 24 for part of a large file, in place of a shell form by line numbers | two shell forms for part of one file, by line numbers and by heading, would leave the framer to choose between them | #2081 |
