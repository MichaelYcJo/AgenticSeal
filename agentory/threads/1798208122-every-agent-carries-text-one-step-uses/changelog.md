### Changed

- **Each agent carries less text that one step uses or no step uses (#2158).** No rule is dropped, and each text now stands in a file opened at the step that uses it.
  - The core's table of invariants keeps each invariant and what it protects. What holds each one stands in `docs/running/what-a-script-gates.md` *What holds each invariant*, for whoever changes a mechanism. The core's hook output has room for further text again.
  - Contract rule 22 keeps what a run of another commit's code never writes and never uses. The forms for running such code by hand stand in `skills/agent-contract/another-commits-code.md`, which an agent opens before such a run. A run of `agentic red` in its own worktree uses none of them and does not call for opening the file.
  - The inspector's rule for an inspection after an earlier verdict stands in `skills/code-review/later-inspection.md`, which it opens only on such a run. The wait for the gate's run and the reading of its record stand in `skills/code-review/gate-record.md`, which it opens only where `Test runner` reads `local` or is absent.
- A text of your own that cites `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* cites a rule that now stands in `skills/code-review/later-inspection.md`.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | What holds each invariant of the core is named in a document for whoever changes a mechanism, and the core keeps the invariants | every party carried the mechanisms through each of its calls, and the core's output stood close to the cap | https://github.com/MichaelYcJo/AgenticSeal/issues/2158 |
| 2026-12-25 | The forms for running another commit's code stand in a file an agent opens before such a run, and contract rule 22 keeps the prohibitions | every agent carried forms that only a run of another commit's code uses | https://github.com/MichaelYcJo/AgenticSeal/issues/2158 |
| 2026-12-25 | The inspector opens the rule for a later inspection and the reading of a gate's record only where each applies | a first inspection, and a repository whose CI holds the broad gate, carried text they never used | https://github.com/MichaelYcJo/AgenticSeal/issues/2158 |
