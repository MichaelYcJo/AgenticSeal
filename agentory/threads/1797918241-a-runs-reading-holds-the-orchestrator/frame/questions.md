# Questions for the planner: 1797918241-a-runs-reading-holds-the-orchestrator

The judgments the issue left open that the tree or a probe answered, each with where its grounds stand:

- How `agentic cost` finds the orchestrator's calls of a run's window: `frame/plan.md` *Alternatives considered* A1 and A3, on `frame/grounding.md` *Facts* G4 and G8.
- Whether a script divides the orchestrator's cost among the work items of a concurrent run: `frame/plan.md` *Alternatives considered* A2, on G4.
- How a session's transcript is laid out after a `/clear`: `frame/grounding.md` *Facts* G1 and G2.
- Whether the run that builds this work item is the first started from a cleared session, and who takes the issue's second *Done when* item: G3, and `frame/plan.md` *Alternatives considered* A12.
- Whether a clear needs a record of the batch's answers: `frame/plan.md` *Alternatives considered* A10, on G19.
- What the hook prints, to whom, and how one call is the first: `frame/plan.md` *Alternatives considered* A6 and A7.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | What the harness gives and takes at `PreToolUse` of an `Agent` call | Does the payload of a main session's `PreToolUse` hook on `Agent` hold `transcript_path`, and does the harness take an object that holds `systemMessage` and `hookSpecificOutput.additionalContext` with no permission decision as a report, starting the agent and showing the line to the session and the person? No probe could run in the framer's environment: a subagent cannot make the main session's hook fire with a payload it captures, and no transcript or debug log on the machine holds one (`frame/grounding.md` *Facts* G10). | a measurement | **as documented**: the payload holds the path and the object is a report, as G9 reads Claude Code's documentation; the hook is built as H1 of `frame/design.md` states. **no path**: the payload holds no `transcript_path`, so the hook prints nothing in every session, and the print needs another source for the figure, which is a new design. **the object changes the call**: the harness reads the object as a decision or shows neither field, so H1 takes another form, which is a new design. | **as documented**. The run on the real path of row 2 of `frame/plan.md` *Phases*, which the orchestrator takes, measures it. | answered 2026-12-22 by the orchestrator's run on the real path: **as documented**, the payload holds `transcript_path` and the harness takes the object as a report, shown to the session as additional context |
