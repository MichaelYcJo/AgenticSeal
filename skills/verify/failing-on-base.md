# verify, a run block that names files failing at the base

The inspector opens this file from `skills/code-review/gate-record.md`, which
step 5 of `agents/inspector.md` *Order of work* opens, where the last `aicd`
block of `trail/gate.md` holds an `on-base:` or an `on-base-by-hand:` line,
and not otherwise. `docs/running/the-broad-gate.md` *What the gate runs* says
when the gate records such a run, and `templates/setup/config.md` *What the
gate reads when a test fails* says what it read. This file holds what the
inspector does with each line. The broad run answers no claim that a file
either line names passes, so a row of `## Claims re-run` over such a file
cites no gate record as what answered it.

A block that holds either line records a run that failed only in the files its
lines name. The commit of its `run:` line is the one
`skills/code-review/gate-record.md` compares with the audited commit, as for
any block, and the lines are read once that comparison goes on. Each file of a
line is a row of `## Claims re-run`.

## An `on-base:` line names files the gate's own run at the base failed

The gate read each such file failing in the record of its run of the whole
command at the base, so the file is not shown passing at any commit of this
work. For each file, read whether the diff changes the file or the code its
tests exercise. Where it does, run the file at the base's code and at the
audited commit, as contract rule 22 states, by the forms of
`skills/agent-contract/another-commits-code.md`. A case that fails at the
audited
commit and does not fail at the base, a case the base does not hold among
them, is a `withheld` reason that names the file and the case. Where the diff
reaches neither, the line is no reason to withhold.

## An `on-base-by-hand:` line names files an agent ran at the base

No record of the gate shows such a file failing at the base: the orchestrator
ran it and named it. Do not take its word. For each file:

1. Open the row of `frame/plan.md` *Judgments of the run* that names the file,
   in the form `skills/code-review/broad-run.md` *Orchestrator: what the broad
   run covers and how it is read* gives it, and
   take the command its `Grounds` cell holds. A file with no such row, or a
   row with no command, is a `withheld` reason that names the file and what is
   missing.
2. Run that command at the base's code and at the audited commit, as contract
   rule 22 states, in a way `skills/agent-contract/another-commits-code.md`
   gives. A file that passes at the base, or a case that fails at the
   audited commit and does not fail at the base, a case the base does not hold
   among them, is a `withheld` reason that names the file and the case.
3. Read the command's output at the audited commit, the file `suite.txt` in the
   directory your spawn names for it. A failure there outside the files the
   block names is a `withheld` reason that names it, and so is a file the line
   names that the output shows no failure of, since the command failed under
   no named file's name. A spawn that names no directory, or a directory with
   no `suite.txt`, is a `withheld` reason that names what is missing. The directory lies under the orchestrator's scratch
   directory, which your spawn names, and you read no other path outside the
   repository.

Where the command starts no pytest, the gate read no file's result, so nothing
but your own runs and this reading stands behind the line.

## A part of the command after the runner was shown by no run

Where the block holds either line, read the `Broad gate` key of
`agentory/config.json`. A part that stands after the test runner, as `&&`, `;`
or `||` joins it, did not run, or its exit was hidden, in a run whose suite
failed, so no run showed that part passing. Where the key runs a script of the
repository, read the order of the script's parts the same way, and a part the
script runs after its tests is read as a part of the key is. A part so placed
is a `withheld` reason that names the part. The person reorders the key, or the
script, so the runner comes last (`templates/setup/config.md` *What the gate
reads when a test fails*). A key whose runner is last, and whose script runs
nothing after its tests, owes nothing here.
