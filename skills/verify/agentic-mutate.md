# verify, `agentic mutate`

A builder, a proofer or an inspector opens this file before it runs
`agentic mutate`, to break a unit or a seam or to run a claim's break again.
The docstrings of `skills/verify/scripts/mutation_check.py`, and of the
modules it loads from the same directory, hold the mechanics, and no step
needs them opened.

## `agentic mutate` asks condition 2 of one unit, one break at a time

The unit an implementer has just added can be a constant, a flipped
comparison or a sentence a case pins. The break is whatever makes that unit
wrong, and each break is written, run and restored alone. Each break is one
`--replace` pair, and one call takes the pairs of one file:

```
agentic mutate <file> --replace "<old 1>" "<new 1>" --replace "<old 2>" "<new 2>" --tests "<the runner> tests/<module>.py -x -q -k <cases> -p no:xdist" --out "<scratch>/mutants-<file>"
```

One mutant is the same call with one pair. `<the runner>` stands for the
repository's own test command, `<cases>` selects the cases, and `<scratch>`
is your scratch directory.

**The flags shown are pytest's, and `-x` stops a run at its first failing
case.** The command stops no case itself. Another runner takes its own flag
that stops at the first failure, such as `--bail 1` under Vitest or
`-failfast` under `go test`. Where the runner has none, the flag is left out,
and the verdict is the same. A stopped run shows nothing of the cases after
the first red one, so a run that has to show one named case failing selects
that case alone. A run that has to know every case that notices a mutant
leaves the flag out.

`<old>` is literal text and must occur exactly once in the file, or nothing
is written; `<new>` may be empty, which deletes. Any UTF-8 text file can be
the target.

**`--tests` is one command run with no shell.** A `--tests` that holds a
shell's operator outside quotes is `refused`, with nothing written, and the
line names each operator. A line that needs a shell is passed to one on
purpose, as `--tests "sh -c '<command>'"`.

**A `.py` mutant that does not compile is refused** before anything is written
or run, unless the first line printed says the mutants were not compiled. A
`red` does not prove that a case watches the unit where the mutant
fails at import, or where the file is of another kind and its loader cannot
parse the mutant: each of those also reads `red`. The cases' output, which
the call prints for one mutant and `--out` keeps, shows which failure it
was.

The command first runs `--tests` against the file as it is, and goes on only
if that passes.

**A run ended by `SIGKILL` or a power loss leaves the mutant in the file**,
and a copy of the original outside it. The next `agentic mutate` in the same
work tree, on any file, writes the original back before it reads its own
file. A `refused:` line on a left copy, and a `not restored` line, name the
copy and say what was written. The original's bytes follow the copy's first
line. The party that reads the line decides from it whether the file needs
restoring, restores the file from those bytes where it does, and removes the
copy once the file holds what it should.

The first line printed is the verdict, then the command's own output, unless
a start restored a file, refused a copy or failed to restore one, whose lines
come before it:

- `red`, exit 0: a case failed against the break, so the unit is watched.
- `SURVIVED`, exit 1: the cases passed, so nothing they run watches the unit.
- exit 2 for every run that measured nothing: `no baseline` (the cases fail
  without the break, so the break was never written), `timed out`, `could not
  start`, `could not run`, `refused` (nothing was written to any file: `<old>`
  does not land once, a `.py` mutant does not compile, `--tests` holds a
  shell's operator, the copy cannot be written, a start refused a left
  copy, which the line names, or `--out` names a directory the call cannot
  use), `not restored` (the restore did not land, so
  the file may hold the break or what the cases wrote; the copy is kept, the
  line names it, and the original's bytes follow its first line; a start's
  `not restored:` line says this of the file it wrote, and the start still
  restores the other copies), and `interrupted`.
- `restored:`, a start's line and no verdict: the file held a mutant its ended
  run's copy names, was written back from the copy, and the copy is removed.
  The run then goes on and prints its own verdict.

So `agentic mutate … && agentic mutate …` stops at the first unit nothing
watches, or at the first run that could not say.

**Several mutants of one file go in one call.** Give `--replace OLD NEW` once
per mutant. Every pair is checked before anything runs, and one that does not
land exactly once, or a `.py` mutant that does not compile, refuses the whole
call, naming the pair by its place. The baseline then runs once, and
each mutant is written alone, run once and restored, in the order given. The
call prints `mutant <n>: <verdict>` per pair and a line counting the
verdicts. A red line carries the cases' exit code, `mutant <n>: red (exit
<N>, <s>s)`, and the command decides nothing from it: under pytest a 2 is a
collection error, and a 1 is a failing case or an import error raised
inside one. The call exits 1 where any mutant survived, 2 where none did
and a run measured nothing, and 0 where every mutant is red.

**`--out <directory>` keeps each mutant's output, so no mutant runs a second
time to be read.** The lines above hold no output of a red or a surviving
mutant. The call writes `<directory>/mutant-<n>.txt` for each mutant whose run
ended, `<n>` the pair's place counted from 1. The file's first line is the
line the call printed for the mutant, and the cases' whole output follows it.
Each call takes a directory of its own under your scratch directory: a call
whose directory already holds a file named `mutant-<n>.txt` is `refused`,
exit 2, before the baseline runs.

**The cases inherit `PYTHONDONTWRITEBYTECODE=1`.** A case that needs a
`.pyc` to exist, such as one that plants a cache to show it is removed, has
to write it itself, with `py_compile` or with `sys.dont_write_bytecode`
switched off for the plant. An import made under the variable writes
nothing, and the case then goes red on its own precondition whatever the
break was.

**Each run is bounded.** `--timeout` is 300 seconds by default for each run,
and `0` removes the bound.

In a repository whose tests run under pytest with pytest-xdist starting
workers by default, `-p no:xdist` belongs on a handful of cases: starting
the workers takes longer than the cases do.
