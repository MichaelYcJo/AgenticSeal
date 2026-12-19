# Issues and milestones

What the issue tracker's fields mean here, and which of them anything reads.
`docs/releasing/branch-and-release.md` owns the merge rules, `docs/running/the-run.md`
the round cap, and this document the tracker's conventions.

## A milestone answers when, and takes three shapes

**A milestone answers *when* and never a release's size, which is decided by
what has to be in effect before the next work item starts.**

| Prefix | Holds | Ends |
|---|---|---|
| none: the goal, named by what it builds | the work planned toward one goal, which ships in whichever release it has merged into when that release is cut | closed when its last issue closes |
| `release: X.Y.Z` | the issues one release is being built from, once a run has started and the owner has approved its number | closed after the release reaches `main` |
| `backlog:` | work with no release yet, bucketed by area | closed when the area is empty |

**A goal milestone is named by what it builds and carries no number**,
because work is planned before any run has started, when nobody can
number the release that will ship it. A goal milestone is a pool: an
issue stays in it until a run takes the issue into a release, and it is
closed once its last issue closes. What a run builds a release from is
the `release:` shape, and *A release milestone names the release while it
is built* below holds that rule.

**A release is sized by what has to be in effect before the next work item
starts, and not by a count.** One change that decides how the next ticket runs
is a release on its own.

**No number caps a milestone: whoever places an issue in a goal or
release milestone judges whether it has grown past what its description
can make clear.** A number is read as a limit whatever it is called. It
stops a release on the count while the description could still say what
the release is about, and it says nothing of a release that grows too far
under it. The description shows the judgment. Once it can no longer name
the one purpose its issues share, or the grounds for their order, the
release carries more than a reader can follow. An issue that does not
have to be in effect before the next work item starts then moves to a
later goal's milestone. The judgment weighs work items rather than
ticket numbers.
One branch's leftovers arrive as several ticket numbers that a reader
takes for several releases' worth of work, so a ticket set that will be
one branch is judged as one item.

**What the criterion does not change.** It decides a release's size and nothing
else. A goal milestone is still a pool and not a release, `backlog:` below
is still the unscheduled pool, nothing schedules from either, and no
script reads a goal or a `backlog:` milestone for a release's number.

`backlog:` is the unscheduled pool, and an issue leaves it in one act: the milestone
changes. **A goal or release milestone's description states the goal and
the grounds for the order its issues sit in**, and grounds belonging to
one ticket sit on that ticket. No label or field holds the goal, and no
script reads it. So "what is this goal, and why in that order" is answered
without opening a file, and what a release shipped is its note.

**The durable performance log carries no milestone.** It is the open
`flow-baseline` issue, whose body is the current state. It is a record kept
rather than work finished, so no *when* applies to it: it is found by its
label and pinned. It can roll to a new issue, which carries the label and
no milestone. An issue the log's readings send to be built goes to a goal
or `backlog:` milestone like any other work.

## A release milestone names the release while it is built

**A run that builds a release opens one milestone, `release: X.Y.Z`, and
the number in it is the owner's approval, given in the batch the run
asks.** A goal milestone says when work was planned and never which
release ships it, so without this milestone the tracker states no
release an issue is in until the release's note does. The title is the
owner's word and no copy of what the commit subjects read:
`.github/scripts/release_milestone.py` prints where the two differ and
decides nothing on it. The release still takes the number its commit
subjects read when it is cut (`docs/releasing/branch-and-release.md`
*Cutting a release*), and the milestone names the number approved at the
start. A title is exactly the word `release:`, one space and three
decimal numbers joined by dots, with nothing before or after, and one
open milestone carries such a title for the release being built.

**The orchestrator proposes the number in the batch, with its grounds,
and the owner answers once.** Where a request's work lands on the release
branch and no release milestone is open, the batch holds one question
that proposes the number: the next minor of the version the release
branch's `plugin.json` holds where an issue the request names, or a
subject already merged for the release, carries `feat:`, and the next
patch otherwise. The question names each issue's prefix as its grounds.
The owner answers with the number proposed or another number, and a
major, whose minor and patch are 0, is the owner's word alone. A batch
that reaches no person opens no milestone and moves no issue: the
orchestrator writes the proposal as a row of `frame/questions.md` that a
person answers in the request's first work item, and the release check
prints `milestone absent:` until the owner answers.

**The orchestrator opens the milestone on the owner's answer.** It opens
a milestone titled as above, moves each issue the request names into it
from its goal or `backlog:` milestone, and writes the description. The
number and the approval, with its date, are also written in `routing.md`
*Why this way* of each work item the request opens. A goal milestone is
not closed at the move: the release checklist closes it after the
release merges, once no open issue is left in it.

**The description holds five parts in this order, each a paragraph that
opens with its label.**

- `Goal:` the one purpose the release's issues share.
- `Number:` the number, the version it is the next minor or patch of, the
  prefix of each issue it was read from, and the owner's approval with
  its date.
- `Order:` the order the run takes the issues in with the grounds for
  each, and where issues run side by side, that they do and where their
  merge order is stated, which the description does not restate.
- `Taken in during the run:` each issue a later request added, with its
  date, or `none yet`.
- `Left to a later release:` each issue left, with why, or `none yet`.

The description holds no cut point: `release/next` is cut once and not
per release, so the commit the release's range starts at is a fact
`git merge-base` gives for `main` and the release branch, and a copy in a
description goes stale at the next merge into `main`. A rename adds its
reason to the `Number:` part.

**A later request joins the open milestone and opens no second one.** A
request whose batch finds a release milestone open proposes no number: the
orchestrator moves the request's issues in and adds each to *Taken in
during the run* with the date. A session that finds the milestone open
with an issue of its own request not yet in it, as after an interruption,
does the same.

**An issue whose prefix would change the number is the owner's decision,
and the prefix is never lowered to fit a number.** Where an issue's
prefix, with the prefixes already in the milestone, reads another number
than the title's, the orchestrator at a batch asks the owner whether the
release takes it. The two answers are the title renamed or the issue left
to a later release. After the batch, where a work item's pull request
takes such a prefix, the prefix stays, the orchestrator retitles the
issue as *An issue is titled like a commit* below says, does not merge
the pull request into the release branch, and writes a row of
`frame/questions.md` that a person answers. Where the owner takes the
issue, the orchestrator renames the milestone and writes the reason in its
description in one act. An issue left is named in *Left to a later
release* and stays in, or returns to, its goal or `backlog:` milestone.

**The release's milestone is read at the cut and closed after the
merge.** `docs/releasing/release-checklist.md` *The release pull request*
says what the orchestrator does with the lines of the release check, and
*After the merge* closes the milestone with the goal milestones the move
emptied.
check: tests/text/test_a_release_milestone_names_the_release.py

## A label answers *what it is about*, and survives the move

GitHub gives an issue one milestone. That field is spent on *when*, so a
concern that outlives a schedule needs a label instead: `measurement` is
carried by the open `flow-baseline` issue and by the scheduled work that
came out of the readings, whichever milestone each one sits in. Query the
concern by label and the release by milestone; neither substitutes for the
other.

**`from-review` marks an issue a review round filed.** A round that hands a
finding to the tracker puts it on the new issue, and nothing reads the label;
it exists for one query. `--label from-review --state all` beside
`--state closed` gives the share of filed findings anybody went on to act on,
and that share is why the filing decision is a ladder rather than a reflex.
**Quote the date with the number.** The label set moves, so a share written
without its as-of date goes false quietly, and a reader re-taking the query
cannot tell which of the two changed.
`docs/running/the-run.md` *The run* owns where a filed finding goes; this
section owns what the label means.

**`flow-baseline` is a label that is not a topic.** It is the lookup key
that finds the durable log: `agentic cost --label flow-baseline` posts a
reading to it, and the settling session posts its finding counts to it
(`docs/releasing/release-checklist.md` *Settle what earlier releases left
behind*). It carries one invariant: exactly one issue carrying it is open.
A reading of `--label measurement` finds everything and answers no lookup.

**`size: now` says this ticket has to be in effect before the next work item
starts.** It is where the sizing judgment above is written down, so the next
release is cut without re-reading every open issue body. Two states and no
more: a ticket carries it or it does not, and not carrying it means the ticket
rides the next release that happens to carry it. There is no second level and
no scale, because the sizing question has two answers and a taxonomy with four
levels is one nobody maintains.

**The prefix is what keeps it inside the rule this section opens with.** A
label answers *what it is about*, and this one is about sizing, a concern that
outlives every schedule, since every release is sized. What the release spends
is the value, `now`, and not the subject. Two states means the subject never
appears on the tracker carrying a second value, so a spent label is removed
whole rather than re-valued. So the subject sits in the prefix and the verdict
in the value, which is the shape `chain: capped` already has here, and
`flow-baseline` above stays the one label that is not a topic at all. A
bare `now` would be a schedule answer with no subject, and it reads as the
ordinary adverb.

**Nothing schedules from this label**: no workflow, no check and no script
reads it to decide what happens next, so a stale one costs a reader a wrong
answer about what has to go next and costs no automation anything.

**One thing reads it, and only to spend it.**
`.github/workflows/close-issues-on-release.yml` removes `size: now` from each
issue it closes when the release reaches `main`. The removal rides the close
rather than preceding it, so a label write that fails cannot cost an issue its
close.

**The judgment is made at filing, and again when an issue moves milestone.**
Those are the two moments somebody is already reading the body, which is the
whole argument for the label: the reading is cheap while it is happening
anyway and expensive when it has to be repeated from scratch at a cut. A
ticket filed without it is not a ticket judged *not now*: it is one nobody
has judged, and the absence reads the same either way, which is the price of
two states.

**No sweep of the standing backlog is owed, and none should be done.** The
judgment is cheap at filing and expensive in a batch; a sweep is the batch,
performed once, by the very party the label exists to spare. An old ticket
gets the label the next time somebody opens it for another reason.
**`merged: next` goes on earlier inside that same release**, at the
squash onto `release/next`: *A label says a ticket is already in, before the
release ships* is that mechanism. It answers *is this in yet* while the
release is being assembled; this one is spent only once the work is out. A
label is the right home for the judgment for exactly that reason: it makes
the answer durable without making it a gate anybody has to satisfy.

**What it does not decide is which release the ticket lands in.** The criterion
answers *now or not now*; ordinary scheduling answers the rest, and a ticket
without the label can still be the next thing somebody picks up.
check: tests/behaviour/test_a_declared_label_reaches_the_tracker.py

## A label says a ticket is already in, before the release ships

**An issue a pull request into `release/next` claimed carries
`merged: next` until the release ships.**
An issue's state does not move until `main` moves, and `main` moves once per
release. Without the label, for the length of a release a finished work item
and one nobody has started look identical on the tracker.

`.github/scripts/label_merged_on_release_branch.py` runs on a push
to `release/*` and, where the branch is `release/next`, puts
`merged: next` on every issue the arriving pull requests claimed,
creating the label the first time. One query answers *what is already
in*: `gh issue list --label "merged: next"`. The label carries no
number, because the number is read only when the release is cut.

Three things about it are worth knowing before anyone tidies it.

- **It never closes anything.** An issue closed at the release-branch merge
  is closed for something nobody has received; the close stays on `main`.
- **`merged: next` comes off an issue when the release closes it**,
  taken off by the close-issues workflow as `size: now` is, so the label
  names only what is in and not yet shipped. The `merged: X.Y.Z` labels
  of the releases before #1671 stay where they are: deleting one deletes
  it from every issue that ever carried it, which falsifies the record
  it was created to leave.
- **A label is a cache and the commits are the truth.** The release
  check, `.github/scripts/release_completeness_check.py`, recomputes what
  the release carries from the branch itself and never asks the labels,
  so a label write that failed cannot block a release. It does compare
  the two and says which way they disagree: a `merged: next` on an issue
  the release does not carry **fails**, because that is a hand-edit, a
  squash subject that lost its `(#N)`, or a label the last release's
  close did not take off, and one command repairs each, while a
  missing label only **reports**, because a release must not be held for a
  failure of the signal rather than of its contents.

check: tests/github/test_label_merged_on_release_branch.py

## A keyword claims the one number after it

**A closing keyword claims the one number after it.**
`Closes #153 and #150` claims #153. The second number carries no keyword of
its own, so nothing reads it as a claim: not GitHub, and not
`lib/closing.py`, the reader the closer, the label workflow and the release
check share, whose own comment says `Closes #1, #2` is not read as two
either.

**Write the keyword in front of every number**: `closes #153 and closes #150`.

The hygiene workflow reports the split on every pull request.
`.github/scripts/issue_claims_check.py` prints every issue the body claims,
every one it merely mentions, and a warning for any sentence that claims one
number and names another beside it. It reports and never fails, so the
correction is the author's to make while the pull request is open. A body
quoting the failing shape inside a fence or a code span, the way this section
does, is not an instance of it.

The prose around those spans keeps its keywords out for the same reason. A
past-tense narrative keyword is still a keyword, so a sentence that used one
with a second number beside it would earn the warning like any body.
check: tests/behaviour/test_a_body_naming_two_issues_claims_one.py tests/github/test_issue_claims_check.py

**A keyword inside a fence, a code span or an HTML comment claims nothing,
whatever the fence or the span is made of.** A fence opens with backticks or
tildes at any indent and closes on its own delimiter, a span is one backtick
or two, and a comment is `<!--` to the first `-->` after it; whichever of
the three opens first hides the other two inside it. Masking more closes
fewer, and that is the safe direction: an issue left open is visible and a
re-run reaches it, while a wrong close is a false record. GitHub's reading
of a comment was measured on throwaway pull requests into `main`, and the
closer reads it the same way where one line's text can: a comment that
closes hides its text wherever it stands, and a `<!--` that never closes
hides everything below it where nothing but spaces, tabs and block markers
stand before it on its line, and is text where other text does (#1404).
That line-start test reads one line's own text, with no block model, so
where CommonMark's block rules make GitHub read on past such an opener, the
closer masks to the end of the body all the same and closes fewer. The
measured shapes are examples of that one rule, not a list of cases: GitHub
hides what follows an opener behind a list or quote marker as the closer
does (#1408, #1409), and reads on past one indented four spaces (#1410).
Two shapes are still read as claims, each pinned by a case so a later
widening is a deliberate red: a keyword in a four-space indented block,
because this repository's pull request bodies indent a bullet's
continuation that way and masking it would drop a real `Closes #N`, and
one after a `<!--` that never closes with other text before it on its line,
because GitHub reads what follows it. `.github/scripts/issue_claims_check.py`
and the closer import their patterns from `lib/closing.py` rather than
spelling their own, so the check and the closer read one body the same way.
check: tests/lib/test_closing.py tests/github/test_issue_claims_check.py

## An issue is its body and its comments together

Corrections, measurements and improvements land as comments, and the body is
what answers *what does this ticket now ask for*.

How a decision is folded into the body is `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket*'s, and how it stands in the frame once
the item is framed is `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed*'s.

An issue that is a **log rather than a ticket**, the open `flow-baseline`
issue, keeps its body the same way with different comments: the body is the
current state of a measurement, a better baseline replaces the table, an
observation that gets an answer is rewritten where it stands, and the
comments are the readings a change was made on rather than decisions. The
open `flow-baseline` issue's own body says so at the top, because the
distinction is not guessable from the outside.

## An issue is titled like a commit

Same prefix vocabulary as commits and pull requests (`feat:`, `fix:`,
`docs:`, `chore:`, `test:`, `refactor:`, `perf:`), and the subject is the
**symptom**, not the classification.
`skills/commit-pr-convention/SKILL.md` is the authority for the vocabulary;
this is only the note that issues use it too.

```
good   fix: the round cap is a ceiling and has been spent like a budget
bad    Round cap improvements
```

**An issue takes the prefix the pull request that closes it will take, by the same
table, and `chore:` is never its default.** A title read in the tracker, the
milestone and the release note says what kind of change is coming, and a `chore:` on
a change to what a party does makes a design change read as housekeeping. Who
retitles an issue whose pull request takes another prefix is
`skills/commit-pr-convention/SKILL.md` *Commit messages*. An issue in an
open release milestone whose new prefix changes the release's number is
held as *A release milestone names the release while it is built* says.

## Reconstructing a missing milestone

The signal is the tag, not the branch or the milestone. For a closed
issue whose milestone names no release, because it is a goal milestone or
the issue closed before a release milestone was opened for it,
find the pull request whose body names it with `Closes #N`, take that pull
request's merge commit, and read the **first tag that contains it**: that is
the release it shipped in.

A branch name is not that signal: the branch `release/v0.3.0` shipped as
0.2.0, and its own release pull request says so in its title. Where no pull
request names the issue at all, the close date against the publication
dates of the GitHub Releases is what is left, and it is a guess rather than a
reading.
