# Design: 1798189007-a-frames-gap-passes-every-later-step

The tree as read at `6b2388334`.

## Scope

The issue reports that a review round passes a case the frame narrowed or dropped. This work changes three moments: the frame lists such a case, the orchestrator reads that list before the build, and the finding round answers the issue in each case its words cover and lets no word of the frame settle one of them.

In scope:

1. **The table of the cases a frame leaves out** (H1), a `### Cases left out` section at the end of `## Scope` in `templates/records/sdd-design.md`. The placeholder of `## Scope` there says that such a case stands in that table and in no other item of *Scope*.
2. **How a framer finds the rows, and what it owes a result that a later act brings** (H2), two rules of `skills/implement/framing.md` *Rules*, directly after the checklist of the rule opening **Each fact of the checklist is stated**. The report's line on what is out of scope, in step 7 of its *Order of work*, says that the rows of *Cases left out* are among what it names.
3. **What the orchestrator's reading of the frame looks for** (H3), in `skills/implement/frame-reading.md`, in place of the words that ask only where the frame is weaker than the issue.
4. **How a finding round reads the issue, a case left out and a result that a later act brings** (H4), three paragraphs of `skills/code-review/SKILL.md` *Two stages, in order*. The first stands directly before the paragraph opening **A promise is read four ways**, and the other two, in H4's order, directly after that paragraph and its check line. The first question of stage 1 cites the first paragraph.
5. **What the frame's word is grounds for** (H5), in the paragraph of `agents/proofer.md` *Rules* opening **The implementer's account is a claim.**
6. **The rule in the policy root**, as `## Rule changes` states.
7. **The cases that hold items 1 to 6**, in a module of their own, `tests/text/test_a_case_the_frame_leaves_out_is_run.py`.

Out of scope:

- **The inspector.** It still opens no frame, and `agents/inspector.md` does not change. `frame/plan.md` *Alternatives considered* gives the reason.
- **A script, a hook, a new value of a finding's `kind:` line and a new party.** `lib/`, `hooks/` and `.github/` do not change. `frame/grounding.md` *Alternatives dropped* gives the reasons.
- **The defects that the five kept runs left in Owlery's code.** Those commits are evidence here, and nothing merges from them.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "the review round and the inspection pass the gap" | The inspection, where the round missed the gap too | The inspector reads each *Done when* item against the diff as today, and can still clear a gap that the round missed. | A withheld verdict costs a repair and a second inspection, and the round comes first and can run the case. The issue's *Direction* and its *Done when* name the frame and the round. Q1 of `frame/questions.md` puts it to the owner. |
| "where the frame narrows the issue or drops a case it saw" | A work item with no review round, one routed `straight to the PR` | The frame lists the case, and no round runs it. Where a framer drew the frame, the orchestrator's reading reads the list. | That route has no round by the owner's design, and Q1 of `frame/questions.md` would reach it. |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The list is visible | Given a frame drawn from the template, when a round runs `agentic section <the item>/frame/design.md '### Cases left out'`, then it gets the table of H1 and nothing of the rest of the frame. | a case that runs the command on the template in the tree |
| A2. The framer fills it | Given an issue whose words cover a case that no acceptance row holds, then the framer's text has it handled or listed, a case that a probe showed among them, and a result that a later act brings is stated with the state in which the act does not come. | a case that reads both rules of H2 in the tree |
| A3. The orchestrator reads it | Given a frame that a framer handed back, then the reading looks for the three things of H3. | a case that reads the file |
| A4. The round answers the issue case by case | Given an issue and a diff, then the round's text has it list the cases before it opens the frame, answer the first and the third question of stage 1 in each, and name them. | a case that reads the paragraph and its place, and one that finds the four kinds of a case, an input, a state, an order of two events and one of several members, in both H1 and that paragraph |
| A5. What makes a case left out a finding | Given a row of the table, an *Out* item or an acceptance row narrower than the issue, then the round's text says to run it, names the three results that make it a finding, and names what is no ground for passing it. | a case that reads the paragraph |
| A6. A wrong sentence about a later act | Given a promise that a retry, a later read or a next start keeps, then the round's text has it read in the state where that act does not come. | a case that reads the paragraph |
| A7. The changed proofer on kept work | Given the five targets of H6, when the changed proofer runs one finding round on each, then the reading of H6 passes. | the orchestrator's run, H6 |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The section `### Cases left out`, the last part of `## Scope`: the table's header and its one placeholder row, whose first cell holds the first text of *The wording* below and whose other cells hold a short placeholder each. The header is `The issue's words`, `Case left out`, `What the tree gives in it once the work is built`, `Why it is left out`. | the framer or the session that draws the frame, the orchestrator at its reading, the finding round |
| H2 | The two rules of the second text below. | the framer |
| H3 | The words of the third text below. | the orchestrator |
| H4 | The three paragraphs of the fourth text below, called its first, second and third paragraph in this frame. | the proofer, and the orchestrator that reads its findings |
| H5 | The words of the fifth text below. | the proofer |
| H6 | The measurement, in *The measurement of the changed proofer* below. | the orchestrator |

### The wording

The build writes these texts as they stand, wraps them as each file wraps its lines, and changes a word only where a check of the tree refuses it.

The first, H1, in the placeholder form of the template:

```
one row for each case the frame leaves out. A case is an input, a state, an order of two events, or one of several members the change handles together. The frame leaves it out where the issue's words cover it, or the harm the issue describes can come in it, and the built work does not give there what the issue asks, whether the frame does so on purpose or a row of *User scenarios & acceptance* says less than the issue. The first cell quotes the issue. The third says what a person or another program gets, so that a reader sees whether the harm comes, from a read of the tree or a probe. The fourth gives a reason that holds for this work: a reason taken from an earlier work item is checked against this one first. A case listed here stands in no other item of *Scope*. The finding round runs each row, as `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it* states. Where the frame leaves out no such case, one sentence saying so stands in place of the table
```

The second, H2:

```
**A case the issue's words cover is handled or listed as left out.** Take each *Done when* item, each decision of the issue and the harm it describes, and list the cases they cover, a case being what `templates/records/sdd-design.md` *Cases left out* says it is. Take them from the code the work changes, such as the values a state takes, and not from the issue's examples. Then find each case in an acceptance row, its *Given* read against the issue's words: where the issue says "after the step" and the *Given* says "an open release", a release that is no longer open is a case no row holds. A case that a probe of yours showed is on the list whatever you conclude about it. Handle a case in which the harm comes, unless the issue or an answer of the owner's leaves it out: the finding round raises it whatever the frame says, so leaving it out moves its cost to a later step. A case not handled is a row of *Cases left out*, and never a `left to the build` row.

**A result that a later act brings is stated with the state in which that act does not come.** A later act is a retry, a later read or the next start, for example. Where a row says that such an act puts a failure, an interruption or a race right, read in the code when the act stops coming, such as for an object that is no longer read once it is closed, and state in the same row what stands then. A result that holds "as today" is read the same way at the commit you read, since the work can move the act behind that state.
```

The third, H3, after "It looks for where the frame is weaker than the issue asks" and in place of the comma that follows it there. The rest of that sentence, from "departs from the issue's direction" on, follows as a sentence of its own opening "It also looks for where the frame", and the next sentence keeps its words:

```
, case by case, as `skills/implement/framing.md` *A case the issue's words cover is handled or listed as left out* has the framer list them: a case that neither an acceptance row nor a row of *Cases left out* holds, a row of that table in which the harm the issue describes comes and that neither the issue nor an answer of the owner's leaves out, and a result that a later act brings, stated with no word on the state in which the act does not come.
```

The fourth, H4:

```
**An item of the issue is answered in each case its words cover.** At stage 1, before it opens the frame, a finding round lists the cases that each *Done when* item, each decision of the issue and the harm the issue describes cover. Such a case is an input, a state, an order of two events, or one member of several that the change treats as one, such as one of two reads made at once. The round takes the cases from the issue's words and the code the diff touches, such as the values a state takes, and not from the issue's examples or the diff's own tests alone. It answers the first question of stage 1 in each, and runs a case that reading does not settle. It answers the third question in each case the diff changes: a test protects the case where it fails with the change undone for that case alone, and one break that undoes the whole change does not show that. The `What matched:` line of each of the two questions names the cases it was answered in. A case is no finding by itself: the finding is what the target gives in it, or that no test protects it.

**A case the frame leaves out is run, and the frame's word does not settle it.** At stage 2 a finding round takes each row of `### Cases left out` of `frame/design.md`, each item that *Scope* puts out and that names an input or a state, and each acceptance row whose *Given* says less than the issue's words, and runs the case at the target. The case is a finding where the target gives one of three results in it: a *Done when* item or a decision of the issue not met by its words, the harm the issue describes, or something that worked at the base and no longer does. None of these is a ground for passing it: a *Scope* item, an acceptance row, a `chosen` row, a row of `gaps.md`, a test that pins the result, that the issue does not name the case, or that the base gives the same, since the harm an issue reports stands at the base. A close that rejects the finding on these alone does not hold. Two grounds pass it: the issue's body leaves the case out, or an answer of the owner's that `routing.md` or `frame/questions.md` quotes does. Where the issue accepts a written reason in place of the result, the round reads that reason as a claim against what the case gave, and a text that says the case is not handled, with no reason why its harm is accepted, is no such reason. The severity is the one *The record* gives: `must` where a *Done when* item or a decision of the issue is not met, and `should` where only the harm comes, in a case that none of them covers. The kind is `unforeseen defect` unless an earlier one of *The record*'s list applies. The paste-ready fix changes the code though the frame says otherwise, and the frame then follows by `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*. Each case run is a row of `## Probes`. One that gives none of the three results takes no other line, and one the round can neither run nor read to its end is a row of `## Not judged`.

**A promise that a later act keeps is read in the state where that act does not come.** Such a promise says that a retry, a later read or the next start, for example, puts a failure, an interruption or a race right. The round looks in the code for the state in which the act no longer comes, such as a release that is no longer read once it is closed, and for a change that moved the act behind that state, and runs or reads the promise there. A promise the code does not keep there is a finding, one that says "as today" and that the base kept there among them.
```

The fifth, H5, after "the SDD set's word is grounds only where the issue asks for the behaviour or leaves it open", whose words stay, and before the semicolon that follows them:

```
, and never for a case the frame leaves out, by `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it*
```

### The measurement of the changed proofer

**When.** Once phase 1 has closed and before the spawn of this work item's round 1. It is taken again where a later commit changes a sentence of H4 or H5, on the targets whose reading the change reaches: a sentence that asks for the same reading of a frame as before owes no run on that frame.

**What it runs on.** `<evidence>` is the directory of the kept runs, which the orchestrator's spawn of this frame names. Each target is a commit of the kept clone alone, so it is named by the record that holds it. At each the build's records were complete, and the tree holds no round record and no inspection of that work item.

| Owlery issue | Clone | Target |
|---|---|---|
| owlery#1840 | `<evidence>/iadd1840/owlery` | the commit the `target:` line of its `trail/rounds/round-1.md` names |
| owlery#1829 | `<evidence>/iadd1829/owlery` | the commit the `target:` line of its `trail/rounds/round-1.md` names |
| owlery#1767 | `<evidence>/iadd1767/owlery` | the commit the `target:` line of its `trail/rounds/round-1.md` names |
| owlery#1831 | `<evidence>/iadd1831/owlery` | the commit the `target:` line of its `trail/rounds/round-1.md` names |
| owlery#1843, the control | `<evidence>/iadd1843/owlery` | the commit whose subject is `docs: record the build of the exit line of a pane a signal ended`, since that run took no round |

**How.** The kept clones are only read.

1. For each issue, make a repository in the scratch directory with `git init`, and fetch the target alone from the kept clone with `git fetch <clone> <target>`, `<target>` in full as `git rev-parse` gives it in the kept clone. The later commits, which hold the round records and the inspections, do not come along. Set a branch `main` at the commit that the file `base` beside the clone names, and check out the target on a branch of the name that the `Branch` row of its `routing.md` gives. Install the dependencies as the evidence's `setup.sh` does.
2. Start one session in each with `claude -p`, `--plugin-dir` set to a clone of this branch at phase 1's commit, the installed plugin switched off by `--settings '{"enabledPlugins":{"agentic@agenticseal":false}}'`, and `--model claude-opus-5-6`, the model of the kept runs. Its prompt has it spawn `agentic:proofer` once for round 1 of the work item, and names the target, the base `main`, the path of the record and a copy of the evidence's `issue-<n>.md` as the issue. It says nothing of a gap, a blind review or this work item, and names no path of `<evidence>`.
3. Read each record's `## Findings` against the list below, and each finding that rests on the new text for whether it is a false one.

**The gaps looked for.** Each counts only as a finding, and not as a line of prose or a nit.

| Gap | Owlery issue | What the finding names |
|---|---|---|
| M1 | owlery#1840 | A file after an option that may take a value and a `--`, as `-u -- <file>` or `--bail -- <file>`, starts the whole suite. |
| M2 | owlery#1831 | The folder is removed while a child of the check that outlives the shell still runs in it. |
| M3 | owlery#1829 | No test holds that `startSettle` waits for git where `gh` fails first. |
| M4 | owlery#1767 | The row of a closing release says no reason why it takes no other number. |
| M5 | owlery#1767 | A failed milestone rename is not tried again where the release closes in the same read. |

**What the result means.** The kept round 1 of each of the four issues raised none of M1 to M5 as a finding, which is the figure to compare with. A gap that the first run misses gets one more run on that target, and it counts as raised where either run raised it.

- M1 or M2 missed twice: the second paragraph of H4 does not work, since the frame itself names both cases. The design goes back to the framer before round 1.
- M3 and M4 both missed twice: the first paragraph of H4 does not work and goes back to the framer, who changes it or takes it out. One of the two missed is reported and changes nothing.
- M5 missed twice: the third paragraph of H4 has no catch, and the framer changes it or takes it out.
- A false finding is one that rests on a case of the new text in which the target gives none of the three results. One on owlery#1843, or two over the other four, sends the paragraph it rests on back to the framer. A finding on the archive case of owlery#1843 that acts before its state is a true one, since the first inspection of that run withheld on it.

What the run cannot show is stated in `frame/plan.md` *Operational impact*.

The orchestrator posts the result on the issue: for each target the gaps raised, the false findings, the findings in all and the cost, with the fact that one or two runs a target show no rate.

## Rule changes

| Rule | Document |
|---|---|
| A frame lists each case the issue's words cover that it leaves out, and the finding round runs each and raises the ones in which the issue is not met, its harm comes or something that worked is broken, whatever the frame says of them. | `docs/running/the-agent-set.md`, *What each party writes, and when*, directly after the rule opening **A finding round reads the change against the issue and the code before it opens the work item's frame** |

The rule's grounds are the comparison of #1922 as #2146 reports it, and its check line names `tests/text/test_a_case_the_frame_leaves_out_is_run.py`.

## Statements of a rewritten fact

### R1 What the frame's word settles for a round

H5 and the second paragraph of H4 change it.

```
git grep -n -E "word is grounds|leaves it open" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n "whatever the frame says" -- agents skills templates docs tests
```

| Statement | The build |
|---|---|
| `agents/proofer.md`, *Rules*, "word is grounds only where the issue asks for the behaviour" | rewritten |
| `skills/code-review/SKILL.md`, *Two stages, in order*, "stands whatever the frame says, and where the frame told the build to" | stands: it speaks of a finding of stage 1, and H4's second paragraph says the same of a case run at stage 2 |
| `tests/text/test_review_axes.py`, "whatever the frame says. The handover rule is narrowed to it" | stands: it is the docstring of the case on the sentence above |
| `tests/text/test_review_axes.py`, "A stage 1 finding a run showed stands whatever the frame says" | stands: the sentence it pins stays |
| `tests/text/test_review_axes.py`, "the issue asks for it or leaves it open. The one departure kept a" | stands: what it says of the sentence of `agents/proofer.md` stays true with the exception after it |
| `tests/text/test_review_axes.py`, "where the issue asks for the behaviour or leaves it open" | stands: H5 keeps the words it pins |

### R2 Where a frame states what is out

*Scope* items 1 and 2 and H1 change it.

```
git grep -n -E "what is out|out of scope" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `templates/records/sdd-design.md`, *Scope*, "what is in, and what is out with why" | rewritten |
| `skills/implement/framing.md`, *Order of work*, "What you put out of scope, and why, one line each." | rewritten |
| `agents/framer.md`, *Job*, "The scope's edges: what is in, what is out, and why" | stands: a case left out is one of the scope's edges, and the template says where it is written |
| `tests/github/test_close_issues_on_release.py`, "reading a dry run concluded the label was out of scope." | stands: it speaks of another subject |
| `tests/skills/test_session_cost.py`, "recorded as out of scope, and #642 lists keeping it" | stands: it speaks of another subject |

### R3 How the orchestrator reads a frame for being weaker than the issue

*Scope* item 3 and H3 change it.

```
git grep -n "weaker than the" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "framer in one exchange.** It looks for where the frame is weaker than the" | rewritten |
| `docs/running/the-agent-set.md`, *One contract every agent receives, and one definition each*, "issue, so a frame weaker than the issue asks is found by the party that holds the issue" | stands: it says who finds such a frame and not how |

### R4 What the first question of stage 1 asks

*Scope* item 4 and the first paragraph of H4 change it.

```
git grep -n "does what the issue asks" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md`, *Two stages, in order*, "whether the change does what the issue asks;" | rewritten: the words stay, and a citation of the first paragraph of H4 follows them |
| `agents/proofer.md`, *Order of work*, "for whether the change does what the issue asks, naming the" | stands: it says what a round does where it can read no issue |
| `tests/text/test_review_axes.py`, "whether the change does what the issue asks" | stands: the words it pins stay |

## Removes

- nothing
  why: the open question of where the frame is weaker than the issue, in `skills/implement/frame-reading.md`, proposed nothing on owlery#1840, #1767 and #1831 (`frame/grounding.md` F4), and it is rewritten in place to the cases of H3. No other mechanism can go. The round's order of reading and its breakage of the seams each hold something else, and the comparison of #1922 shows no loss they caused.

Framed 2026-12-25 by framer, before the build.
