# code-review, the record of the gate's run

The inspector opens this file at step 5 of `agents/inspector.md` *Order of
work*, where `Test runner` at the audited commit reads `local` or is absent,
and not otherwise. Each step this file names is a step of
`agents/inspector.md`, and *Job*, `<root>`, `<base>` and `<item>` are read as
that definition gives them.

Where your prompt names the gate's PID, wait for the run to end before you
open the record. Take foreground shell calls that each end once
`kill -0 <PID>` fails or at a bound below 600,000 ms, and take another while
the PID stands, as the paragraph of `skills/verify/SKILL.md` *Scope: cheap
and often, broad and once* opening
**A suite's command runs to its exit code in one call.** gives the bound and
the next call. Wait on the PID alone: the call names it as a number and no
path, and of the gate's run you open `trail/gate.md` alone, by any tool.
Where your prompt names no PID, no gate runs beside your spawn, and you read
at once. Open `trail/gate.md` at the path your prompt names for it, in the
branch's working tree where the gate writes, or in the work item's directory
where the prompt names none. Read it once, after that wait and before
anything is written to `inspection.md`. Read in it, as step 3 reads them,
the lines naming a file `failing in one run of two` that the run added after
step 3 read the file. Take its newest run's commit, the first word of the
`run:` line in its last `aicd` block, and run the command below with that
commit as `<named>` and the audited commit step 1 names as `<audited>`. Its
flag keeps a submodule's path in the listing whatever the repository's
settings say, as `lib/gitcmd.py#FLAGS` does for the scripts; the rule it
applies is the one `skills/code-review/scripts/chain_check.py#follows`
reads.

```
git -C <root> log --ignore-submodules=none --no-merges --name-only <named>..<audited> ^<base>
```

- **At the audited commit, or followed only by paths under
  `agentory/threads/<item>/`**: go on to the writing of `inspection.md` at
  step 5. Where that last block holds an `on-base:` or an `on-base-by-hand:`
  line, the run failed only in the files they name: open
  `skills/verify/failing-on-base.md` and read it as that file states, and
  open it for no other record.
- **Absent, a commit that does not resolve or is not an ancestor of the
  audited commit, or followed by any other path, where your prompt
  named the gate's PID**: the run beside you ended with no run recorded
  at the audited commit, and its exit code has told the orchestrator,
  which answers the failure and starts an inspector again beside the
  next run. Write nothing to `inspection.md`, queue no stamp, and hand
  back a report that says the gate's run ended with no run recorded at
  the audited commit, naming that commit, and the record's newest
  commit and the path that follows it where they stand.
- **The same, where your prompt named no PID**: the verdict is
  `Verdict: withheld reason: no broad run at HEAD`, naming the commit
  and the path where one follows, and after it each reason the audit
  found. The rows of the audit stand in `inspection.md` all the same,
  and nothing broad is run in its place (contract rule 2). A file that holds
  no run block at the audited commit is such a record under either bullet.
