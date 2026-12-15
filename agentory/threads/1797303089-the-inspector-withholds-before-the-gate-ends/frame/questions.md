# Questions for the planner: the inspector withholds before the gate ends (#1983)

The issue left these judgments open, and the tree and the run data answered each. Each line points at its grounds and restates none:

- Asked 1, which of the gate and the inspector finished first, and by how many minutes: `frame/design.md` G1.
- Asked 2, whether the inspector waits for the gate's record or the orchestrator starts it after the gate: `frame/plan.md` *Alternatives considered*, the `chosen` row on the wait at step 5 and the `rejected` row on spawning after the gate; `frame/design.md` G1 and G3.
- Whether the ground on which #1925 rejected a wait still holds: `frame/design.md` G3 and G4.
- What the inspector does where no gate runs beside its spawn: `frame/design.md` G6 and S5.
- How the inspector's wait stands under #1982's contract rule 23: `frame/design.md` G11 and *Scope* item 2; `frame/plan.md` *Alternatives considered*, the rows on the `Read` tool, the inspector's scratch directory and a wider rule 23.

One question is open, a person's:

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the inspector's wait holds in a session whose shell is PowerShell on Windows | The inspector waits on the gate's PID with `kill -0`, the POSIX shell form of `skills/verify/SKILL.md` (`frame/plan.md` *Operational impact*). No machine of this run has Windows, so no run showed the wait in a session whose shell is PowerShell. Does a Windows user's session hold it? | a person | **It holds**: nothing changes. **It does not**: the inspector on such a session reads at once, as where no PID is named, and may withhold for a gate still running, the cost #1983 removes on POSIX; a later issue gives the wait a PowerShell form. | **It holds**: the wait ships as written for every platform, and Windows stays not tested, as *Operational impact* states | open |
