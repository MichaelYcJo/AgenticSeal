# implement, the reports and the lessons

The orchestrator opens this file once the batch is answered, before the
first reply of the run, and where a decision or a lesson is to be written.
It holds the status line each reply ends with and the home of each decision and
lesson.

## Orchestrator: what the person is told during a run

**Every reply of a run ends with one status line for each issue of the
request.** The rule starts with the person's answer to the batch and holds
for an issue until it has ended: its pull request has merged, the issue has
been handed over to the person, or the run has stopped. It holds under
`agentic` and under `manual` alike. A reply that carries news of one issue
still ends with the lines of all of them, since the person pieces the run
together from the last reply and not from the records.

**A status line holds four things, in this order:** the issue's number and a
few words of what it asks; the step that ended last; the step in progress,
or that none is; and what waits on the person, or that nothing does. The
orchestrator reads where each work item stands as the paragraph of
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
opening **Where a work item stands**
states, beside the spawns it has running and what it was refused, since a
refused merge leaves no record. A session that takes a run over, after a
usage limit or on another machine, reads its lines from where each work item
stands and not from a memory of the run. What waits on the person is what
the paragraph of `skills/implement/agentic-route.md` *Under agentic*
opening **After the batch, no question for the person holds an `agentic`
run.** lists, cited here and not listed again.
Each row of `frame/questions.md` the run went on by default is said as a
choice the person can still overturn.

**The words for the steps** are these, and a report gives a step no other
name. These words stand until the person gives others.

| Step | The words |
|---|---|
| the routing batch | deciding how the issue is run |
| the frame | planning |
| a fold or a reframe of the frame | revising the plan |
| phase N of M | building, part N of M |
| round N | review N |
| the fix after round N | fixing what review N found |
| the orchestrator's runs on the real path | trying the change as it will be used |
| the fix a failing run on the real path causes | fixing what that try found |
| the drain of the rows, the preflight and the body's dry run before the inspection | getting ready for the final check |
| the broad run | the full test run |
| the repair after the broad run failed | fixing what the full test run found |
| the inspection | the final check |
| the repair after the inspection held the work back or could not decide | fixing what the final check found |
| `pr.md`, the body and the pull request's opening | opening the pull request |
| the wait on the pull request's checks | the pull request's checks |
| the repair after a check of the pull request failed | fixing what the pull request's checks found |
| a merge of the base into the branch | bringing in the release branch's newer changes |
| the merge | merging into the release branch |

**The words a report leaves out** are the repository's own, which
`skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는 것*
rules out of every answer to the user and which this paragraph applies to a
run. They are a record's file name or path; a record's field, cell or
section name, such as `Verdict`, `target:`, `Status` or *Judgments of the
run*; a record's row, item or finding number, such as `Q1`, `H2` or a
round's finding; a verdict, severity or close word, such as `cleared`,
`withheld`, `undecided`, `must`, `should`, `fixed` or `deferred`; a check,
its arm or its script, such as `chain_check.py` or the records arm; the
plugin's names for its records' kinds and acts, such as a fold, a close
block or a run on the real path; and an agent's name.
What stays in a report is a command the person types, a pull request's or
an issue's number or link, and a quote of the paragraph below on a quoted
line.

**A step that failed is said once for the step, in one or two sentences,
and never once for each finding.** The steps are a review that found
something to fix, a full test run that failed, a final check that held the
work back or could not decide, a pull request check that failed, and a merge
that was refused. The first sentence says what failed, in terms of what the
change does or gets wrong, as the record's reason states it. The second says
what comes next and who takes it, the person among them where it waits on
the person.

**A quoted line follows one plain sentence.** Where another text has the
report quote a command's line as printed, or name files, the sentence before
the quote says what the line means, and the quote stands outside the status
lines, which hold none.

**The example** is one report after a final check that held the work back,
with the status line it ends on. It holds none of the words the paragraph
on the words left out lists.

```
The final check held the work back on #1869. The new text says nothing of a
merge that was refused, so a reply after one would tell you that nothing is
waiting when the merge is. The text gets that case added, and the final check
runs again after it.

#1869, reports to the person use plain words: last ended, the final check,
which held the work back; in progress, fixing what the final check found;
waiting on you, nothing.
```

A report in a language other than English says in that language what the
words of the table say.

## Orchestrator: where a decision or a lesson is written

**The orchestrator writes each decision, each lesson and each correction of a
run into the repository, never into a session's local memory.** The harness
keeps that memory on one machine, outside the repository, so a rule kept there
is unknown to a run on any other machine and to anyone who reads the
repository.

| What the orchestrator has | Where the orchestrator writes it |
|---|---|
| a decision about the work item in progress or a file it changes, with its grounds | the work item's records, as `skills/core/SKILL.md` *A judgment stands on a source document, and is written down with both* states |
| a lesson about how an act is done | the file the act is read from, through the work item in progress where that work item changes the file: a skill or an agent definition edited in place, or a policy document, edited in place in the work item's pull request and stated in its `## Rule changes` (`skills/implement/SKILL.md` *Document layout*) |
| a lesson or a decision whose home no work item in progress changes | an issue that names the home, in the tracker of the repository that holds the home. Where the home is a file the plugin ships and the run is in another repository, the orchestrator names the lesson and the file in its report to the person, who can take it to the tracker the plugin's `.claude-plugin/plugin.json` names under `repository`; it edits no installed copy, which stays on one machine and is replaced at the next update |
| a correction the person gives of an act a later run takes again | one row of `frame/plan.md` *Judgments of the run*, in the form `skills/implement/kept-corrections.md` *Orchestrator: a correction the person gives is kept* gives, a file the orchestrator opens as soon as the person gives a correction during a run |
| a reading of what a run cost | the place `skills/verify/orchestration.md` *Measure the run, and feed the flow log* names for that reading |

**A lesson seen once is given a home or judged not worth one.** The
orchestrator weighs it under `skills/core/SKILL.md` *The rule a mechanism is
kept against*. A lesson judged not worth a home leaves its grounds in the
work item's records, and nothing else keeps it. A lesson seen a second time
in one run takes the home the paragraph opening **A problem that recurs
within a run gets a prevention home at once** of
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
gives it.

Local memory holds what belongs to one machine, such as how that machine
stays awake or where its harness keeps the installed plugin, and what holds
for this person alone. A rule in it that another session has to follow is a
lesson, or a correction, with no home yet.
