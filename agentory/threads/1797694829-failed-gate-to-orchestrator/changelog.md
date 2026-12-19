### Changed

- **A broad gate that records no run beside the inspector reaches the orchestrator, and the inspector writes no verdict for it (#2041).** Of the 88 grounds of the `withheld` verdicts written in this repository and in Owlery since `v0.60.0`, 17 named the broad gate or its timing and nothing the inspector found (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`). The gate and the inspector still start side by side. Where the gate's exit code is not 0, the orchestrator stops the inspector's spawn before it repairs anything, expects no verdict block and commits none, and takes the order again from the preflight. An inspector whose prompt named the gate's PID and whose record holds no run block at the audited commit once that PID has ended writes nothing to `inspection.md` and hands back (`agents/inspector.md` step 5). An inspector spawned with no gate beside it still gives `withheld reason: no broad run at HEAD` to a record with no run block.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-20 | The orchestrator stops the inspector spawned beside a broad gate whose exit code is not 0, and commits no verdict block for that run (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*) | a `withheld` verdict beside a failed gate restated the exit code the orchestrator already held, and cost a second inspection | #2041 |
| 2026-12-20 | The inspector beside a gate that ended with no run recorded at the audited commit writes nothing to `inspection.md` and hands back (`agents/inspector.md` step 5) | the stop may reach the inspector after its wait has ended, and no verdict is owed for a run the orchestrator answers | #2041 |
