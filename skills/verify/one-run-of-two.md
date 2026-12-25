# verify, a file the gate read `failing in one run of two`

The inspector opens this file at step 3 of `agents/inspector.md` *Order of
work*, where `trail/gate.md` holds a line that names a file `failing in one
run of two`, and not otherwise. `skills/code-review/broad-run.md`
*Orchestrator: what the broad run covers and how it is read* says what the
word means and how the gate writes the line. This file
holds what the inspector does with each such line.

## The inspector reads each such line against the diff

Read every line of `trail/gate.md` that names a file `failing in one run of
two`, wherever it stands in the file. A line that ends in those words stands
directly below a run block, in the shape
`skills/verify/scripts/gate_file.py#once_line` writes, and names a file that
run's first run at `HEAD` failed and its second passed. A line that goes on
to name a failed run's tree and base, in the shape
`skills/verify/scripts/gate_file.py#failed_line` writes, names a file that
a failed run read as `failing in one run of two`, and is read whichever run
came after it. Either names
the path in backticks, or as JSON writes a string where the path holds a
backtick or a line break. For each such file, read whether the diff changes
the file or the code its tests exercise, and give it a row of `## Claims
re-run`. Where the diff does, a change of this work may have made the test
fail only some of the time, and that is a `withheld` reason that names the
file's path and `failing in one run of two` and says the diff reaches it.
Where the diff reaches neither, the line is no reason to withhold.
