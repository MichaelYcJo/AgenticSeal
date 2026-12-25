# implement, a correction the person gives

The orchestrator opens this file once the person gives, during a run, a
correction of an act the orchestrator or an agent takes. The fourth row of
the table of `skills/implement/reports-and-lessons.md` *Orchestrator: where a
decision or a lesson is written* names it, and that section holds the rest
of where a decision or a lesson is written. The paragraph on how a later run
reads the row this file has written stands in
`skills/implement/start-of-a-run.md` *Orchestrator: what needs a person is
asked in one batch, before the first edit*.

## Orchestrator: a correction the person gives is kept

**A correction the person gives during a run of an act that a later run takes
again, and that holds whoever runs it, is kept.** The act is one the
orchestrator or an agent takes, such as the checkout a wait on a pull
request's checks runs from. Three corrections are not kept by this paragraph.
A correction of what the work item in progress builds or states, where no later
run takes the corrected act again, is a decision of
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*, and no row keeps it. A correction of
how a record that every
work item holds is written, such as a line `pr.md` owes for each `a person` row
of `frame/questions.md`, corrects an act a later run takes again: the work item
records it as that decision, and a row keeps it as well. A correction the
person's words keep to this run is acted on in this run and written nowhere.
A correction that holds for this person and not for another who runs the plugin,
such as how often the orchestrator reports, is the person's way of being worked
with, and local memory may hold it. Where the person's words say which of these
a correction is, they decide it, and a correction the person says holds beyond
this run is kept whatever the orchestrator would have judged. Otherwise the
orchestrator judges it. How the person words a correction does not move it into
local memory: a correction of an act a later run takes again is no "how the
person wants to be worked with", whether the person puts it as a wish or as an
order.

**The correction is kept with one row and no question.** The orchestrator
acts on the correction in this run, writes one row of `frame/plan.md`
*Judgments of the run* of one work item of the run, and asks the person
nothing, in a run of any `Automation` answer. The row's `Judgment` cell
opens with `Which correction the person gave holds for the next run:`, spelt
so, and states after it, whole, what a later run does in place of what this
run did, naming the act, because the settle's dry run prints this cell as the
row's own line and its `Grounds` cell on a line below it.
Its `Grounds` cell gives the person's words, quoted where they are short,
and says whether those words said the correction holds beyond this run or the
orchestrator judged so. Its `Judged against` cell names the section the
corrected act is read from, as its backticked path and its heading in
italics, which is the group the dry run prints the row under. The row stands
in a work item whose inspection is not cleared at HEAD, because a commit that
adds a row to a plan after the verdict is no commit a ready pull request
allows (`skills/core/SKILL.md` *Judgment is not licence to skip a party*).
With several work items in progress the row stands in the one whose step the
person corrected, or, where the correction names no item's step, in one item
in progress, never a copy in two. The orchestrator commits the row at the next
point, which the paragraph opening **The orchestrator commits its records at
the points** of `skills/implement/orchestration.md` *Orchestrator: the order
inside a ticket* names, and before it spawns the inspector.
Its reply to the person says in plain words that the correction is kept for
the runs after this one and where, and that the person can say it was meant
for this run alone.

**The person's answer to that reply is taken up when it comes.** Where the
person says the correction was for this run alone, the orchestrator removes
the row if the work item's inspection is not cleared at HEAD, and the removal
reaches the branch at the next point, which the paragraph opening **The
orchestrator commits its records at the points** of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* names. Where it is cleared, the orchestrator changes no
record, and its report to
the person names the row, for the owner to strike at the settle's pull
request.

**Where no row can be written, the correction takes the table's third
row.** The table is the one of `skills/implement/reports-and-lessons.md`
*Orchestrator: where a decision or a lesson is written*. Where every work
item of the run is cleared and none is left to start,
the correction is an issue in the tracker of the repository that holds the
file the act is read from, and no row is written. Where the run is in a
repository other than the plugin's and the act is read from a file the plugin
ships, the orchestrator names the correction and the file in its report to
the person, as the third row states, and writes no row, because no settle of
that repository writes the plugin's file. Where the work item in progress
already changes the file the act is read from, the table's second row still
has that work item edit the file in place, and the row is written as well. A
slip that comes back in the same run takes the home the paragraph opening
*A problem that recurs within a run gets a prevention home at once* of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives it, and the row stays.
