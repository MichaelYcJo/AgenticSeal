# The inspector's verdict

The inspector writes this verdict, and the orchestrator and the pull request
check read it.

## The inspection

**The inspector is the final, independent party to judge the work**, and what it verifies
against is `agents/inspector.md` *Job*'s. It is spawned once the changelog fragment is
written, on both routing answers, and before the pull request body is written, it runs
nothing broad, and its order of work is `agents/inspector.md`'s. Where
`agentory/config.json` holds `Test runner` at `local`, or holds no such key, it is
spawned beside the orchestrator's broad run, and before its verdict it waits for that
run to end and reads the record the run writes to `trail/gate.md`. Where that run ends
with no run recorded at the audited commit, the inspector writes no verdict: the gate's
exit code has told the orchestrator, which answers the failure and starts the inspector
again beside the next run. Where the key names a check, no run stands beside it and it
reads no gate record, since the check the key names runs on the pull request's head
after the verdict.
check: tests/behaviour/test_the_inspector_inspects.py

**It checks a claim against the fact, and the change against the issue and
the tree.** The acts are `agents/inspector.md` step 3's and step 4's, and
this section names none of them, so the list has one home. Each act is one
row of `## Claims re-run` or `## The change against the issue` in
`inspection.md`, and a record of the run that HEAD contradicts is a row of
`## Notes`. It does not re-judge the design or the code's quality.
check: tests/behaviour/test_the_inspector_inspects.py

**The pull request body is a report of the result, written once the inspector has cleared the work, and no inspection reads it: it opens with the orchestrator's part, the work item's `pr.md`, and the records' copy follows it, the sections a reader must meet before the fold first and the rest in one fold.** `agentic pr-body` writes above the line
`skills/code-review/scripts/pr_body.py#HEADING` holds the work item's
`pr.<lang>.md`, where `agentory/config.json`'s
`Commit and pull request language` and `Record language` keys name different languages, and then
`pr.md`, each as its bytes stand; where the two keys name one language,
`pr.md` comes first and any `pr.<lang>.md` follows it. Below that line it
writes the copy of the work item's records, in this order, each section outside the fold until the last: the quotes of the rows a reader must not miss, which are the `Judgment` cell and then the `Grounds` cell of the row of `frame/plan.md` *Judgments of the run* that says why the title takes its prefix, and, for each row of `frame/questions.md` whose `Who can answer` cell reads `a person`, its `Question` cell and then its `Default until answered` cell, or its `Status` cell once the row is answered; the changelog fragment, whole; the
`## Removes` section of `frame/design.md` and the *Operational impact*
section of `frame/plan.md`, each whole, so that whoever decides the merge
meets what the work removes and what a deployer must not miss before the
fold; where git carries files under the work item's `screenshots/` at
HEAD, a section that shows each as an image; where the work item holds a
round record, a drawing of its path with what each step did listed under
it, in a `<details>` block of its own; and then the rest inside one
`<details>` block whose `<summary>` names the copy and is followed by a
blank line, with nothing inside it folded again. The screenshots' links
come from git's listing and the drawing from the reading `agentic path`
prints, and no record holds either as the body writes it. What `pr.md`
and `pr.<lang>.md` hold is stated in `skills/code-review/pr-first-part.md`
*Orchestrator: the pull request body's first part*, and
neither holds a sentence of the orchestrator's own account. The
orchestrator writes them at the place `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* gives, once `inspection.md` reading `cleared` is committed, so no round and no inspection reads them: `agentic pr-body` reads each quote of `pr.md` against the record its path names, and the reader of the rest is the pull request's.
`agentic pr-body` refuses where either language key is absent, so a body
is composed only for a repository that declared its languages. A reader
who stops after the first screen has the orchestrator's part, and the
squash commit keeps the blocks' tags as text. Before it spawns the inspector, the orchestrator runs `agentic pr-body --records`, which composes the part below the line and writes nothing, so a record the body would refuse is repaired before the audit and not after it. The inspector reads no body, and in the run of one release three verdicts were withheld on a hand copy of a row's cell (#1888).
check: tests/skills/test_pr_body.py tests/behaviour/test_the_inspector_inspects.py

**Its verdict is `inspection.md`, from `templates/records/sdd-inspection.md`**:
the claims re-run, the change read against the issue and the notes,
in tables the orchestrator and an inspector that runs again read,
and one `aicd` block per run of the inspector, appended below the blocks of
earlier runs and never edited after its run. A verdict block holds
`target: <sha> against <base>`, each one word, one
`confirms: round-<N>#<n>` line for each `fixed`
finding of the last round record whose close the inspector confirmed in
place of a verifying round, each naming one finding once, and one
`Verdict:` line, `cleared`,
`withheld reason: <the claim, its party, its coordinate>` or
`undecided question: <the question, for the owner>`,
written exactly so. The last block is the newest run and the others are
the earlier runs, which the stamp reads. An inspection with no verdict
block, or with a line of a block that does not parse, is refused naming
the file and the line. An undecided question is the owner's, and so is a
reason of a `withheld` verdict that only the owner can answer: the answer to
either goes on a line below the newest block, and the inspector runs again at
the new HEAD and appends its block. A question the inspector finds beside
another reason stands among the reasons of a `withheld` verdict.
check: tests/behaviour/test_the_inspector_inspects.py tests/skills/test_chain_check.py

**A ready pull request passes only where the newest verdict block of `inspection.md` names HEAD and reads `cleared`.** Only the closing records may follow the commit it names: `trail/gate.md` and `inspection.md`, and the files of the body's first part, `pr.md` and `pr.<lang>.md`, which the orchestrator writes after the verdict as a report of it. Every other file on the branch is one the inspector audited. A newest block reading `withheld` or `undecided`, an unfilled template, a block that does not parse or a lapsed inspection each fail naming the file; a draft prints them.
check: ready-needs-cleared

**How it errs.** It samples, so a false claim outside the sample passes, and
the sample is written in the file so the miss can be found afterwards.
Whether the change delivers an item of the issue is a judgment, so a
departure it does not see is missed. A record of the run written after the
last round is read by no round, so a wrong one reaches the merge unless the
inspector opened it and named it as a note.

**A pull request body carries the inspection mark only where the
repository turns it on and the work item is cleared at HEAD.**
`agentic pr-body` writes the mark, the plugin's icon at the default
branch of the plugin's repository, as the first line under the line
`skills/code-review/scripts/pr_body.py#HEADING` holds. It writes it
where `agentory/config.json`'s `Pull request inspection mark` key reads `yes` and
the newest verdict block of `inspection.md` reads `cleared` at a commit
that only the closing records follow, so the mark means what the stamp
means (`docs/checks/the-stamp.md` *The stamp*). It reads the row and HEAD in the work item's own
checkout, and, for a work item under the common git directory, in the
checkout the command runs in. It reads the inspection against the base `agentic pr-body --base`
names, the ref the pull request merges into, and against the base the
verdict block names where none is given. A base that git cannot resolve there, a cleared commit that
checkout's HEAD does not hold, and a command of the reading of the
commits after that commit that exits non-zero there, other than the one
that reads a merge's resolution, put no mark either, and are named,
since whether the inspection has lapsed cannot then be read. The key's other
values, and what the mark's address ties a body to, are
`templates/setup/config.md` *The inspection mark*'s. The orchestrator writes the body with `agentic pr-body` after it commits a `cleared` inspection, so that run writes the mark. A run after a later commit of the closing records changes no copied line, because the copy reads neither `inspection.md` nor a file of the first part. The pull request's check reads the body against what `agentic pr-body` composes at HEAD, so a body composed while the work item was not cleared fails a ready pull request on the mark's line (`docs/checks/the-pull-request-check.md` *What the check reads
at the pull request*).
check: tests/skills/test_pr_body.py

**Where the body `agentic pr-body` composes, counted in UTF-16 code units
with room for the inspection mark's line, would pass GitHub's limit of 65,536
characters, the sections of the records' copy after the changelog's, but
the screenshots' links, are folded, the longest first and the path's
section last, until the body fits.** A folded section keeps its heading,
and a fixed line in place of its text names the record that holds it, by
its path in the work item. The quotes' section, the changelog's section and the screenshots' links are never folded, and a body that passes the limit with every other section folded is refused, with nothing written and the length of the first part's files, of the quotes' section, of the changelog and of the screenshots' section named, so one of them is cut first. The fold leaves room for the inspection mark's line whether or not the mark is written, so a run while the work item is cleared folds what a run after its inspection lapsed folds, and the mark's line is the one line that differs. GitHub refuses a longer body, and the pull request's check
reads the body as `agentic pr-body` composes it, so without the fold a work
item whose records pass the limit has no body both accept (#1559).
check: tests/skills/test_pr_body.py

**Every file git carries under the work item's `screenshots/` at HEAD has
its link in the body, because `agentic pr-body` writes the links from the
tree and the pull request's check refuses a body that is not what the
command composes.** Each link reads
`- ![<path under screenshots/>](../blob/<commit>/<path>?raw=true)`,
written by
`lib/screenshots.py`, with each path percent-encoded and `<commit>` the
newest commit of HEAD's history that changed the file. So a later commit
that touches only the records, a merge of the base, and GitHub's merge of
the branch into the base, which a pull request check checks out where its
workflow's checkout names no `ref:`, leave every link as it was, and the
run after a `cleared` inspection changes no link. A work item with no such file has no such
section. The links name commits of the work item's branch, which the pull
request's own ref keeps after the squash and after the settle removes the
directory. Which work items take screenshots, and what each shows, is the
repository's own policy, and the plugin asks for none. A count of links
over a body written by hand would read a fact the comparison already
holds, so no script counts them. One repository's release opened four pull
requests, which committed 90 screenshots between them, with no link, each
on the full route of framer, crafter, review rounds and inspection (#1730).
check: tests/lib/test_screenshots.py tests/skills/test_pr_body.py

**Where a work item holds a round record, its body draws the path the work
item took and lists what each step did, because `agentic pr-body` composes
both from the reading `agentic path` prints, and each step carries the
number `agentic path` gives it.** The steps are the routing, the frame,
each question of `frame/questions.md` with its answer, each commit after
the first that changed `frame/design.md` or `frame/grounding.md`, each judgment of the run, each
phase, each round with the decision whether it found anything, and each
fix, with one edge back for each `regression:`, `reopens:` and `recurs:`
line. The flowchart draws the steps in lanes, one for each kind of party
that took a step, time running left to right: the person and the
orchestrator (the routing, each question and each judgment), the parties
that build (the frame, each change of the frame, each phase and each fix),
and the parties that check (each round with its decision). A reader sees
that the parties that check built nothing, and that a round's findings go
to the lane that fixed them. Each lane is a Mermaid `subgraph`, so GitHub
draws the lanes from the body's text, the body's comparison reads them line
by line, and the plugin needs no renderer and keeps no image beside the
records (#1872). The flowchart holds each step's number and kind, the
answers of the decisions, coloured for a pass or a refusal, and the edges
back, and the list under it, in the same block
and keyed by the same numbers, holds one short line for each step, taken
from a short form the record's writer wrote and never from text a script
cut: a question's `Summary` cell and the option its `Status` cell names in
bold, a round's count of findings by severity, the findings a fix closed
under the word of each close, the headings a change of the frame changed,
the routing's answers, and the design's title, a phase's `Delivers` cell,
a judgment's `Judgment` cell and a withheld inspection's reason, each
whole. A question's whole row copied into the list ran it to a paragraph
a step, and the body's `## Questions` and `## Review rounds` sections
already hold those rows whole (#1873). A sentence inside a flowchart's
node is wrapped into a tall narrow box, and cut short tells nothing
(#1852). A change of the frame names the level-2 headings of the frame's
files under which its commit changed a line that is not blank, and copies
no row it changed, because a commit's subject says nothing of what
changed in the frame (#1852) and the frame's files hold the rows.
Each character of a question's number and of an edge's label that is no
letter, digit or space is written as a Mermaid entity code, so a quote, a
bracket, a pipe, a tag or a closing keyword in a record breaks neither the
block nor the body. A line of the list is refused, naming its record,
where a line copied from a record would be refused, so a `details` tag or
a closing keyword in a record neither ends the block nor closes an issue.
The drawing composes no commit's id. A fix holds each finding's number and
the word of its close, with the home of a `deferred`, and no word of the
close's `answer:` line, because that line is where a fix pass names its
commits and a commit tells this reader nothing. A commit that a writer put
into a heading, a cell or a reason is copied with the line, and no script
takes it out, because which run of characters is a commit is a reading
guessed from words. The section holds no run of the gate, no inspection
and no step in progress, so a later commit that touches only the closing
records, a merge of the base, and GitHub's merge of the branch into the
base, which a pull request check checks out where its workflow's checkout
names no `ref:`, leave it as it was. It stands after the screenshots' links, outside the fold, in a
`<details>` block of its own. Where the body passes GitHub's limit it
folds last, after every other section a fold shortens, because it is what
a reader reads the run by on the page, and its list is one short line for
each step (#1852, #1873). A work item with no round record has no such
section. A person follows a run that is still going with `agentic path`, which draws the
same flow and the same list, and adds each run of the gate and each
inspection, in the lane of the parties that check, and the step that has no
record yet. An inspection answered `undecided` waits on a person, so its
decision is coloured neither as a pass nor as a refusal. A run of the gate and an
inspection carry their own number and no number of the drawing, so a step
that the body numbers is the step `agentic path` gives that number, and a
reader moves between the two by it (#1847).
check: tests/skills/test_run_path.py tests/skills/test_pr_body.py

**Where a work item's frame says the work changes a flow a user follows, its body draws that flow, as the builder drew it from the code after the last round and as the inspector read it against the tree and the issue.** The frame says so in `frame/design.md` `## User flow`, and a design without that section owes no drawing. The builder writes `user-flow.md` at the work item's top, from `templates/records/sdd-user-flow.md`, once no round follows and before the inspector runs. A reviewer then reads what the merged work gives a user from a drawing, where before the diff was the only source. The builder draws it and the inspector checks it, so the party that checks drew nothing (`docs/running/the-agent-set.md` *What each party writes, and when*). `agentic pr-body` copies every line of the file after its title into a section of its own, after the path's drawing and before the fold, outside every fold and never folded, and refuses a line of it where it refuses a line copied from any record. A work item with no such file has no such section. The drawing is Mermaid source, which GitHub draws from the body's text, so the body's comparison reads it line by line and no image stands beside the records (#1872).
check: tests/skills/test_pr_body.py

**The inspector withholds on the change alone, and an inspection after an
earlier verdict reads that verdict's reasons and what changed since.** The
grounds are the rule of `agents/inspector.md` *Rules* that opens **A withhold
names the change**: the diff against the issue and its *Done when*, a defect of
the code or its tests that no round named, the release note's fragment
`changelog.md`, and the gate's record. A record that only describes the run is
no ground: a sentence of one that the inspector read and that HEAD contradicts
is a note, and the verdict does not depend on it. Of the 88 grounds the
inspector withheld on between `v0.60.0` and 2026-12-19, 62 named a record or a
step of the process and 9 a defect of the code or its tests that no round had
named (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`),
and a withhold costs a fix, a broad run and a second inspection (#2064, #2066).
An inspection after an earlier verdict, unless it audits as a first run does,
re-runs the claims that the commits since that verdict touched, also where a
round record was written in between, and reads that round's record and its
closes whole. Which claims are touched, and what else such a run reads,
`skills/code-review/later-inspection.md` *The inspection covers HEAD, and a
re-run audits what came after* states (#2147).
check: tests/behaviour/test_the_inspector_inspects.py

**The body names, outside every fold, each test file the newest run block of
`trail/gate.md` names as failing at the base's code.** `agentic pr-body`
composes the naming from the block's `on-base:` and `on-base-by-hand:` lines
and says of each line what named its files, the record of the gate's run at
the base or the orchestrator's own run. The run the work item is cleared on
failed in those files, so whoever decides the merge meets them before the
fold, and `pr.md` holds none of it. A block with neither line adds nothing to
the body.
check: tests/skills/test_pr_body.py

**A run block the gate appends after the verdict owes the inspector again where
it names, on its `on-base:` or its `on-base-by-hand:` line, a file that the
block the inspector read does not name.** `trail/gate.md` may follow the commit
the verdict names, since a block that records a run that passed holds nothing
for the inspector to read. A block that names a file the run failed in does:
the inspector's reading of that file (`skills/verify/failing-on-base.md`) is
part of what it clears. No script holds this rule. The orchestrator reads the
two blocks and starts the inspector, whose step 5 reads the newest block. A
later block whose lines name no file beyond those of the block the inspector
read owes no inspector.
check: tests/text/test_a_run_that_failed_only_at_the_base_is_read.py

## The three states

**A work item's inspection is in one of three states, read from the
newest verdict block of `inspection.md`.** It is *cleared* where that
block reads `cleared` and names HEAD or a commit that only the closing
records follow. It has *lapsed* where that block reads `cleared` and a commit of
the branch's own that touches any other path follows the commit it
names, and the inspector runs again at HEAD. A merge of the base is not a
commit of the branch's own: the base's commits it brings were each
inspected in their own pull request. After such a merge the inspection
has lapsed only where the merge's resolution changed a path other than
the closing records, or where the resolution cannot be read.
`chain_check.py` reads the resolution of each merge commit after the
inspected commit through `lib/merge_resolution.py`, which runs the command `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* states. The command
prints nothing for a merge that git, under the configuration the check
runs with, makes the same way on its own. A path that a merge driver or a
`merge.*` setting of the merging machine resolved, and that the check's
git does not hold, is one the command lists there. A merge of more than
two parents, and one the command fails on, as a git older than 2.36 does
for every merge, cannot be read. It is *not cleared* in every other case: no
`inspection.md`, a newest block reading `withheld` or `undecided`, a block that does not parse, a commit HEAD does not descend from, or a
commit whose later commits git does not read, where a command of that
reading other than the one that reads a merge's resolution exits
non-zero, since whether the inspection has lapsed is then not read. A ready pull
request passes, and a body carries the inspection mark, only where the
work item is cleared. A message of `chain_check.py`, `pr_body.py` or the
stamp that describes one of these states names it in these words.
check: tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_stamp.py
