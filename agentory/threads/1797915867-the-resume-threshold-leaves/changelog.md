### Fixed

- **An agent is resumed for a later round, fix pass or inspection with no context threshold and no read before it (#2117).** The orchestrator was to resume an agent only while its largest context was below 806,241 tokens, and to run `agentic cost --segments` before the resume. In the 0.68.0 and 0.68.1 runs the largest context was 363,584 tokens and the command ran before none of the 20 resumes. `skills/code-review/orchestration.md` now has the orchestrator resume the agent, and gives a fresh spawn only where its cases name one, such as a session that no longer exists. `agentic cost --segments` keeps its `context` column, which `docs/running/measuring-a-run.md` states gates nothing.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The resume threshold of 806,241 tokens and the read of an agent's largest context before a resume are removed | no agent came near the threshold, and the read ran before none of the resumes counted | #2117 |
