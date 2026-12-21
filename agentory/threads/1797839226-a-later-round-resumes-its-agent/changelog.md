### Changed

- **A verifying round and an inspection after the work item's first resume their agent while its context is small, and a finding round is always fresh (#2082).** The orchestrator had resumed a proofer or an inspector in one work item and spawned a fresh one in the next, with no text to say which. A verifying round now resumes the proofer that wrote the round record it answers, and an inspection after the work item's first resumes the inspector that ran last, each only while that agent's largest per-turn context is below the threshold the fix pass already reads with `agentic cost --segments`. A fresh spawn is owed for a finding round, for a context at or above the threshold, for an agent the harness can no longer resume, and for an act after the work item's cost reading has been posted. `agents/proofer.md` says what a resumed proofer reads again and has it reach every verdict again at the new target, and `agents/inspector.md` says a resumed inspector takes its earlier audit as a place to look and never as a result at HEAD. The two sentences that said a verifying round costs close to a finding round now say it of a verifying round run by a fresh proofer.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-21 | A verifying round and an inspection after the work item's first resume the agent that ran last for the work item below the fix pass's threshold, and a finding round stays fresh. `agents/proofer.md` and `agents/inspector.md` state what a resumed agent reads again | the orchestrator chose between a resume and a fresh spawn case by case, both ways in one milestone, and a fresh verifying round cost several million cache-read tokens more than a resumed one | #2082 |
