# code-review, a case that drives a window or a process it does not own

The proofer opens this file at step 4 of `agents/proofer.md` *Order of
work*, and the inspector at step 3 and step 4 of `agents/inspector.md`
*Order of work*, where the diff they read holds a case, new or changed, that
drives a window or a process it does not own, and not otherwise: the
inspector at step 3 for such a case it runs for a claim of its sample, and
at step 4 for such a case a fix after the last round adds or changes. The
builder, the crafter or the session that builds, opens it before it writes
or changes such a case, as `skills/implement/SKILL.md` *2. Implement
test-first, and let each rule name its test* states, and step 5 of
`agents/crafter.md` *Order of work* and `skills/implement/fix-pass.md` *A fix
covers the class, not the coordinate* send it here. A case drives a window or
a process when it sends the program an act, such as a press, a keystroke, a
command or a signal, and then reads what the program did. The case does not
own the program when another program runs it and answers in its own time: a
built application, a daemon, a browser, a subprocess that works after the act
returns.

**A case of this class is read for when it acts, besides what it asserts.**
Its cause is one: the case's next act or its next read stands on a state
that the other program reaches in its own time, and the case goes on without
seeing that state reached. The case then holds only while the program is
ahead of it. The agents run a case on a fast machine, one file at a time,
where the program is always ahead, so a pass there shows nothing of this
class. A slower runner, or the suite's own load, lets the case get ahead of
the program, and the case fails there, on a run no agent took. A pass of the
case at full speed on your own machine is therefore no ground to clear it.

Read the case for three forms of the cause. A form outside the three is read
by the same cause: ask what state the next line of the case stands on, and
what in the case shows that state reached.

- **An act sent before the state it assumes is reached.** A press on a
  control before the program drew it, enabled it and let it stand still, a
  keystroke before the editor measured its lines, an act before a chain of
  earlier acts came to rest. The program drops the act or takes it at the wrong place, and the
  case's next read finds nothing wrong with the case. It fails on a machine
  where the program was one step behind.
- **A state awaited on a deadline shorter than the harness's own bound, or
  on a span of time.** A wait that gives up at five seconds where the
  harness would wait longer, or that sleeps a span and then reads. A span
  fits the machine it was chosen on. On a slower one the state arrives after
  the deadline, and the case fails for the program's speed and not for a
  defect of it.
- **A state outside the program read before the program that changes it has
  answered the act that changed it.** What git, a file or a socket holds
  moves when the other program has finished its act, which the case's act
  returning does not say. On a fast machine the program has finished before
  the case reads, so the read finds the result. On a slower one the read
  lands while the program is still mid-act. A read between the program's
  own two steps, such as the index between an add and a commit, sees a state
  that was never the program's result.

A case that waits for its state to stand, through the harness's own wait for
a condition the program sets, reaches its next act or read on the state and
not on the clock, and holds on any machine. Where the case does that, it is
no finding of this class.

**What a round's reading finds is a finding of the round.** The proofer takes
its severity and `kind:` as `skills/code-review/SKILL.md` *The record*
states, and its `location:` is the line of the case's act or read that stands
on the unreached state. For the inspector, a case that passes only where the
program is fast holds no changed behaviour by the first judged clause of
`skills/implement/start-of-a-run.md` *A small change*: its pass shows the
machine's speed and not the change. At step 3 the claim the case was run for
does not hold for it, and at step 4 the reason gives the case with its line
and asks no verifying round unless the second judged clause fails.
For the builder the reading is no finding: the builder writes the wait into
the case.

## The statement of a case

The statement is what the builder leaves in its record, and what a round
leaves in its own, on the line `Cases that drive another program:`: what each
act and read of a case of this class waits for, and what the changed cases of
each other changed test file drive. A test file is a file that holds test
cases, or a helper only the tests read. The builder writes it where
`templates/records/sdd-phase.md` or `skills/implement/fix-pass.md` *A fix
covers the class, not the coordinate* puts it, and a round where
`templates/records/sdd-round.md` puts it.

**A case is changed where the diff changes any line of it**, its title or one
assertion alone among them. A case whose changed lines carry only a rename or
a move is not changed. A helper only the tests read is read as part of each
case that acts or waits through it, and a changed helper that sends an act or
holds a wait is an item of its own.

**The party reads the case whole**, in the file as the commit it judges holds
it, from the case's first line to its last, with the helpers it acts and waits
through. A diff shows the changed lines and a few around them, and the act
that comes too early can stand outside them.

**An item of the statement** reads:

```
- `<path>` "<the opening words of the case's title>": <the act or read, at its line> stands on <the state>, shown reached by <the wait, at its line>
```

The item names each act and each read that stands on a state the other program
reaches in its own time, parted by `;`. Steps that follow each other and stand
on one wait share one entry. In a round, an act or read with no such wait ends
`shown reached by nothing: finding <n>` in place of the wait.

**Every other test file the statement answers for stands in one entry**, on
the label's line where the statement holds no item and as the last list item
where it holds some: `` none in `<path>`: <what its changed cases drive, in a
few words> ``, the files parted by `;`. Files whose cases drive the same thing
are listed before one `:`, each by its whole path, and a file that was only
renamed or moved says so in place of what it drives. The label
`Cases that drive another program:` and the words `none` and `none in` stay as
spelt in every record language.

**The statement answers for each test file that the commits or the diff it
answers for add or change**, a deleted file and a file that only a merge of
the base brought in excepted. A test file of which no changed case is of the
class is named after `none in`, also where the statement holds items for
other files, since an item for one file says nothing of the next. A bare
`none` stands only where the statement answers for no test file.

**The builder writes the statement from the case as it stands before the commit
that holds it.** Where an act or a read has no wait, the builder writes the
wait into the case first.

**A round reaches its own statement from the cases, and never from the
builder's.** It drafts the statement at step 4 of `agents/proofer.md` *Order of
work*, and a proofer resumed for a verifying round where it reads the fix diff
with the code it calls, in both before it opens a phase record at this target.
It compares the builder's with its own at step 5. A verifying round has by then
read the fix pass's line, which stands in a close block of the record it opens
first, and a resumed proofer also holds the records it read at an earlier
target. It takes each such line as a claim. A builder's line that is absent, as
in a record of an earlier release, or that leaves out a case or a test file, is
no finding and no nit, since the round's own statement covers both.

**A round delays the other program where reading does not show the wait.** For
each act or read that no wait in the case or its helpers precedes, and for each
whose wait reading cannot tie to the state, the round runs the case in its
clone with that state reached late. The delay goes into the command or the
stand-in the case starts, or into the clone's copy of the program. It is longer
than the case takes to reach that act or read, and shorter than the harness's
own bound. A case that fails so is the finding's `executed` evidence. A pass
clears the act or read only where the run shows that the state came after the
delay, since a delay that did not reach the state leaves the program as fast as
before. Where no place takes a delay, the reading decides, and the finding's
evidence is `read`. An act or read whose wait the reading shows is not run.
Each run is a row of the round record's `## Probes`.
check: tests/text/test_a_record_states_what_each_case_waits_for.py
