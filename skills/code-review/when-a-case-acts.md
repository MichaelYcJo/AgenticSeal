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
