# code-review, an inspection after an earlier verdict

The inspector opens this file at step 2 of `agents/inspector.md` *Order of
work*, where `inspection.md` holds a verdict block when the run starts, for
a run it is resumed for too, and not otherwise. The steps, *Job*, `<root>`,
`<base>` and `<item>` here are those of `agents/inspector.md`.

**The inspection covers HEAD, and a re-run audits what came after.** The
closing records are `trail/gate.md`, `inspection.md`, `pr.md` and each
`pr.<lang>.md` beside it, the last two being the body's first part, which the
orchestrator writes after the verdict and which no party clears. A
commit of the branch's own after the one `inspection.md` names owes a new
audit (`docs/forms/the-inspection.md` *The inspection*), except a commit
that touches only the closing records. So does a merge of the base whose
resolution changed a path other than the closing records, as
`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base
into the branch* reads it. Where `inspection.md` holds a
verdict block when you start, the new audit reads that block's reasons and
what changed since it, and opens no other record, except a round record that
holds a close the check below names, and where the closing paragraph below
has the run take steps 2 and 4 whole or audit as a first run does:

- each reason of the newest verdict block, or its question, read against
  HEAD with each `Answered <date> by <who>:` line of `inspection.md`,
  whichever block it stands below, and with each other statement of the same
  fact in `changelog.md`, a claim it names re-run as step 3 re-runs one;
- the gate's record, by the step whose lead is **Read the gate's record.**,
  which reads none where `Test runner` names a check, and each line of it
  that names a file `failing in one run of two`, read as step 3 reads one;
- the branch's own commits since that block, `<target>` being the commit
  the newest block's `target:` line names. List them with the first
  command below, and read each one that touches a path outside
  `agentory/threads/<item>/` as step 4 reads a close or a fix no round
  read. Read each sentence that the second command adds or rewrites in
  `changelog.md` against HEAD as step 4 reads one.

  ```
  git -C <root> log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^<base>
  git -C <root> diff --ignore-submodules=none <target>..HEAD -- agentory/threads/<item>/
  ```

  Read the resolution of each merge of the base as this rule reads it
  above, and none of the base's commits the merge brings, since each passed
  its own inspection. Then re-run the touched claims. A claim is touched
  where one of those commits, or the resolution of a merge of the base,
  changes a file the claim names (the file of the unit it breaks, of a case
  it runs, or that it searches or reads), a file such a case loads, such as a
  helper or a fixture, or a file that decides how the claim's command runs,
  such as a lockfile or a runner's configuration. A claim a record makes of
  one of those commits is touched too, whether or not `## Claims re-run`
  holds a row for it. A claim you cannot tell to be untouched is touched.
  Step 3's exceptions still hold for a touched claim, so one the broad run
  answers is not re-run;
- the closes the earlier verdict left unconfirmed: take the check of step 4
  with `--inspecting`, and read each finding it names in the words of
  `skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED` as step 4
  reads a close, from the round record that holds it.

Where only the closing records follow `<target>`, the branch holds nothing
more to read, and a reason of the newest block stands unless the gate's
record or an answer below the block settles it. A close that a `confirms:`
line of the newest block names is named again on a line of the block you
append, since the check reads the newest block alone, and is read again as
step 4 reads a close where a listed commit touched its fix or its record. A
`no broad run at HEAD` reason stands on the audit whose rows the file
holds, and the gate's record settles it where the step whose lead is
**Read the gate's record.** goes on. A block
whose verdict was written before an audit, as *Job* writes one, or a
`no broad run at HEAD` block that `inspection.md`'s tables show no audit
for, as an inspector of an earlier release wrote one before its audit, or a
block whose `target:` names a commit HEAD does not descend from, stands on
no audit, and the run after it audits as a first run does, every step whole.
The same holds where the first command exits non-zero. Any other run after a
block where a commit the first command lists touches a path under
`agentory/threads/<item>/trail/rounds/`, since a round record was written or
changed after the block, and any other run where the records root stands under
the common git directory, as in local mode, since no commit holds a round
record there and the listing cannot show one, gives all that the list above
gives and takes steps 2 and 4 whole, the check step 4 runs among them. In place of step
3's sample it re-runs the touched claims alone. So it reads the round's record
and its closes as a first run reads them, judges no commit that round read as
a fix no round read, and carries a `confirms:` line only as step 4 carries
one, and none for a finding of an earlier record, which the check refuses.

An inspector resumed for a re-run reads what this rule gives, as one spawned
fresh does. What your context holds of the earlier audit tells you where to
look, and no row of it is a result at HEAD: each read and each run this rule
gives is taken again at HEAD, and a claim of the earlier audit that this rule
does not reach stands as it stands for an inspector spawned fresh.
