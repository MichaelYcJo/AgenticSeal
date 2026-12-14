# verify, `agentic mutate`

A party that proves condition 2 of `skills/verify/SKILL.md` *2. Able to
fail* for one unit opens this file before it runs `agentic mutate`. Who runs
it, and at which step, is the row of `agentic mutate` in
`docs/running/what-a-script-gates.md` *The checks*. This file holds the
command, its verdicts with their exit codes, and its bound.

## `agentic mutate` asks condition 2 of one unit, one break at a time

The unit an implementer has just added can be a constant, a flipped
comparison or a sentence a case pins. The break is whatever makes that unit
wrong, and each break is written, run and restored alone. A call takes one
break, as below, or the batch that **Several mutants of one file go in one
call** states:

```
agentic mutate <file> --replace "<old>" "<new>" --tests "<the runner> tests/<module>.py -q -k <cases> -p no:xdist"
```

`<the runner>` stands for the repository's own test command, and the
example shows a repository whose tests run under pytest.

`<old>` is literal text and must occur exactly once in the file, or nothing
is written; `<new>` may be empty, which deletes. Any UTF-8 text file can be
the target.

**`--tests` is one command, split into words and run with no shell.** A
quote groups a word, and on POSIX a backslash escapes the next character;
on Windows it is a path's separator. Nothing else a shell does happens: no
operator, redirect or expansion. So a `--tests` holding `;`, `&`, `|`, `<`,
`>` or a newline outside quotes, and on POSIX not after a backslash, is
`refused`, with nothing written, and the line names each operator. Blank
space at either end of the line, a final newline among it, separates no
two commands and is not read. Run as
written, the first program would get the operator as its argument, and the
cases after it would never run, so each mutant would read `SURVIVED` for a
run that measured nothing. A line that needs a shell is passed to one on
purpose, as `--tests "sh -c '<command>'"`, where a POSIX shell is there to
run it.

**A `.py` mutant that does not compile is refused before anything is written
or run.** Cases that load the module fail on the syntax error whatever the
unit does, and that red would read as a case noticing the break. For a target
whose name ends in `.py`, the command compiles each mutant with the builtin
`compile` over the bytes the write would put on disk, and refuses at the
first `SyntaxError`, naming its line. The file as it is is compiled first.
Where it does not compile under the interpreter running `agentic`, no mutant is
compiled, the verdict comes from the cases' exit code alone, and the first
line printed says the mutants were not compiled, with that interpreter's
version and the error's line: the cases may run under another interpreter
that reads the file. No other kind of file is compiled or parsed, a `.md`,
a `.yml`, a JSON or TOML file and a script with no `.py` suffix among them,
so a mutant its loader cannot parse can still read `red`. Two limits stay
beside the limit that no file but a `.py` file is compiled. The compile
uses the grammar of the interpreter running `agentic`, not the cases', so a
construct only one of the two accepts is read wrongly in one direction or
the other. And a mutant that compiles and then fails at import, a misspelt
module-level name for one, is not refused: whether its red watches the unit
is for the reader of the run, and running that one pair alone shows the
output.

The command first runs `--tests` against the file as it is, and
goes on only if that passes. A `-k` that selects nothing, a mistyped module
and a case that already fails each exit non-zero, and without that run each
would read `red` for a unit no case ran against. Then it writes the break,
removes that file's cached bytecode
for every interpreter tag, runs `--tests` with `PYTHONDONTWRITEBYTECODE=1`,
puts the file back from the copy it wrote before the baseline run and
compares the sha256 of what it wrote, and removes the bytecode again. The
script is `skills/verify/scripts/mutation_check.py`.

**The original is kept in a copy, and the next start restores a file an ended
run left.** The copy stands at `<git dir>/agentic-mutate/<name>.copy`, where
`<git dir>` is what `git rev-parse --absolute-git-dir` prints in the file's
directory, and beside the file as `<file>.agentic-mutate` where git cannot
say. That is the one thing the command reads from git. It writes the copy
there and nothing else to git, and to the work tree it writes the file it is
named and, at its start, a file an ended run left holding a mutant. The run
holds a lock on
the copy and removes the copy once its last restore has landed. A `SIGKILL`,
an out-of-memory kill or a power loss ends the run with no restore, and
leaves the mutant on the file and the copy beside it. The next `agentic
mutate` in the same work tree, on any file, decides each such copy before it
reads its own file: it writes the original back where the file holds a mutant
the copy names, removes a copy whose file holds the original, and prints a
`restored:` line ahead of its own lines. It prints a `refused:` line, ends at
exit 2 and writes nothing to any file, where the file holds neither, is gone
or stands and cannot be read, where a copy cannot be opened or read or its
bytes are not the original it names, where another run holds the file, and
where the copy of its own run cannot be written, and the line names the copy or
the place. A copy that is gone from its path when the start opens it is no left
copy and is skipped. Where the start wrote a file and the bytes did not land,
it prints a `not restored:` line instead, keeps that copy, restores the other
copies, and ends at exit 2. A start that cannot remove a copy after it wrote a
file ends as `could not run`, after the `restored:` lines it printed, and
names that file and the copy that stands. The
original's bytes follow the copy's first line, and the person or the builder
reading a `refused:` or `not restored:` line restores the file from them and
removes the copy.
`SIGTERM` and `SIGHUP` end a run on POSIX as Ctrl-C does, and the file is
restored before anything is printed. On Windows there is no `SIGHUP`, and a
run ended by anything but Ctrl-C is restored by the next start.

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
and a run measured nothing, and 0 where every mutant is red. Put `-x` in `--tests`, so
each mutant's run stops at the first case that notices it; the command does
not stop the cases itself.

**`--out <directory>` keeps each mutant's output, so no mutant runs a second
time to be read.** The lines above hold no output of a red or a surviving
mutant. A party that needs the case that noticed a mutant, or its failing
line, passes `--out` in the batch call, with a directory of its own for that
call under its scratch directory, and opens `<directory>/mutant-<n>.txt`,
`<n>` the pair's place counted from 1. The file's first line is the line the
call printed for the mutant, and the cases' whole output follows it. Every
mutant whose run ended has one, a timed-out run's among them, and the
baseline has none. The call prints what it prints without the option, and
one pair writes `mutant-1.txt`. A relative directory is read from where the
call starts, not from `--cwd`. The call makes the directory where it is
absent, and is `refused`, exit 2, before the baseline runs, where the path
stands as something other than a directory, where the directory cannot be
made or written, and where it already holds a file named `mutant-<n>.txt`,
since the earlier call's file of a higher number would read as this one's. A
file that cannot be written once the batch runs ends the call at `could not
run`, with the target restored. A batch cut by an interrupt, a `no baseline`
or a `not restored` leaves the files of the mutants whose runs had ended.

**The cases inherit `PYTHONDONTWRITEBYTECODE=1`.** A case that needs a
`.pyc` to exist, such as one that plants a cache to show it is removed, has
to write it itself, with `py_compile` or with `sys.dont_write_bytecode`
switched off for the plant. An import made under the variable writes
nothing, and the case then goes red on its own precondition whatever the
break was.

**The bound ends the run, not only the process it spawned.** `--timeout` is
300 seconds by default for each of the two runs, and `0` removes it. On
POSIX the command runs in a session of its own and a timed-out run's whole
process group is killed, so a wrapper's pytest does not outlive the verdict.
The group of a run that exited is ended too, and the wait is on the process
rather than on its output, so a child the cases leave behind neither
outlives the verdict nor holds it back. A process that put itself in yet
another session is outside the group and outlives the kill; the verdict
names that as the bound's limit, and cannot tell whether one did. Ctrl-C
reaches this command rather than the cases, and it ends the group before the
restore. On Windows only the direct child is ended, and the verdict says that
anything it started was not.

In a repository whose tests run under pytest with pytest-xdist starting
workers by default, `-p no:xdist` belongs on a handful of cases: starting
the workers takes longer than the cases do.
