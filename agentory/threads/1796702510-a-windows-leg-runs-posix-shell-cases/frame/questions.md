# Questions for the planner: a Windows leg runs the POSIX shell cases (#1880)

The ticket left these judgments open, and the tree and the probes answered them:

- Whether a leg runs the cases or a reason is recorded: `frame/plan.md` *Alternatives considered*, the row opening "Record why no leg runs the cases".
- How a Windows leg reaches a POSIX shell: `frame/plan.md` *Alternatives considered*, the row opening "The guarded cases call a POSIX shell by its own `-c`", with the rows opening "Set `COMSPEC` to Git Bash" and "The probe looks up `bash` or `sh` on `PATH`", and `frame/design.md` G4 and G5.
- Where `test.yml` sets the variable so that the release report still reads each leg's job name: `frame/plan.md` *Alternatives considered*, the row opening "The pytest step's `env` sets H1's variable from the `runner` context", and `frame/design.md` G14 and G15.
- Whether the Windows run needs a person: `frame/plan.md` *Alternatives considered*, the row opening "The Windows run is the orchestrator's dispatch".
- Whether the cases that call `bash` by name come along: `frame/plan.md` *Alternatives considered*, the row opening "Also run the six cases".

The framing met one question that no read and no probe in the framer's environment answers, since its answer is a run on Windows:

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether contract rule 22's forms pass under Git Bash on the Windows legs | The five guarded cases have never run under Git Bash (`frame/design.md` G1). The forms hand Windows git a pathspec `:/`, a `GIT_INDEX_FILE=` assignment and absolute paths, and Git Bash may rewrite an argument that looks like a POSIX path before a Windows program reads it (unverified: MSYS2's argument conversion, which no run of this work has read). Once the five cases run on the Windows legs, do they pass? | a measurement | **they pass**: phase 1 closes as planned. **a form fails**: a form as contract rule 22 writes it fails under Git Bash, and the repair is this work item's, as `frame/design.md` *Scope* item 6 states, which meets #1883 as `frame/plan.md` *Overlap with the release* states. **the fill fails**: the case's own fill of a placeholder is what Git Bash reads wrongly, and the builder repairs the fill inside phase 1 | **they pass**, since the forms use no construct a POSIX shell reads otherwise, and the orchestrator's dispatched run shows otherwise before the broad run | answered: **they pass**. Run 47985861797 of `test.yml` at `34e3873b5`: the four Windows shards ran the guarded module through Git Bash, and none of its cases skipped or failed |
