# Review round 1: 1798208121-the-inspector-waits-for-a-run-it-does-not-need

```aicd
target: 470982a30553a0ae2fc94160aa450b1d7125a512 against fbbe725fc
```

## Findings

### 1. Under a `Test runner` that reads `local`, one sentence releases the opening from every dispatched run and another holds it

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/dispatch-and-opening.md:242`, `skills/code-review/dispatch-and-opening.md:263`
evidence: executed `git grep -n -F "of the key's name" -- skills docs`; read `skills/code-review/dispatch-and-opening.md:240`, `skills/code-review/dispatch-and-opening.md:263`
```

Why it matters: the paragraph opening **Where no run can be read** says that neither the spawn nor the opening is held where "the run lists no job of the key's name". It names no key it is limited to. Under `local`, or with the key absent, no job bears a name the key gives, so the condition holds for every run. The last paragraph of the section says of the same run that "the opening does" wait on it. An orchestrator that follows the first sentence opens the pull request while the platform run is in progress or after it has failed, which is the one risk that dispatch was made for. The build saw that no job bears the key's name under `local` and wrote a pass for that key (`trail/phases/phase-1.md`, the item on S14), and left this neighbouring condition as it was. At the base the condition released the inspector alone, and the paragraph on `local` read the result before the broad run. The change made both sentences speak of the opening.

The command printed three lines of the section. Line 95 stands under a key that names a check. Line 154 is the definition of a pass, which line 265 replaces for `local` with "passes here". Line 243 is the one to correct. The search is on the words, so it is a sample.

```markdown
Where `gh` refuses the
dispatch, no dispatched run of the branch can be found, or, where `Test
runner` names a check, the run lists no job of the key's name or lists it
skipped, the orchestrator says so in its report, and `agentic pr-wait` stays
the gate at the pull request.
```

`tests/text/test_ci_is_dispatched_before_the_inspector.py#test_a_run_that_cannot_be_read_holds_nothing_and_an_open_pull_request_dispatches_none` then asserts the condition with its key.

```aicd
verdict: fixed 3204eb663
answer: The condition on the key's job name now reads only where `Test runner` names a check, and `no dispatched run of the branch can be found` reads `a dispatch leaves no run of the branch that can be found`. The same read found the definition of a pass, the section's first paragraph, the lead on the dispatch, the lead on the opening, the `local` paragraph and the open-pull-request release each limiting or releasing the opening in words another sentence contradicted, and each now names its exception. `git grep -n -F "of the key's name" -- skills docs` at 3204eb663 prints three lines of the section: line 93 and line 248 stand under a named check, and line 155 now says `under a named check`. `changelog.md` names the releases.
location: `skills/code-review/dispatch-and-opening.md`, `tests/text/test_ci_is_dispatched_before_the_inspector.py`, `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/changelog.md`
```

### 2. No case holds what a pass is under `local`, or when the opening waits on no run

```aicd
severity: should
kind: promise not shown
location: `skills/code-review/dispatch-and-opening.md:145`, `skills/code-review/dispatch-and-opening.md:265`, `tests/text/test_ci_is_dispatched_before_the_inspector.py`
evidence: executed `bin/agentic mutate skills/code-review/dispatch-and-opening.md --replace 'A dispatched run passes here' REMOVED --replace 'Where no dispatch was made' REMOVED --replace 'except under a `Test runner`' REMOVED --replace 'dispatch after a fix pass' REMOVED --tests 'bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist'`
```

Why it matters: the four replacements survived, in one run with six others that were red. The sentences are the build's answers to the gaps it found in S4 and S14: which run the opening reads under `local`, what passes there, and that the opening waits on none where none was dispatched. The last was already corrected once in `ab916db5d`, because its first wording held the opening where no run exists. An edit that takes any of them back leaves an orchestrator waiting for a run that never comes, or opening on one that failed, and no case fails.

```python
# in test_the_pull_request_opens_on_a_cleared_verdict_and_a_passed_run, on _opened()
        "except under a `Test runner` that reads `local` or is absent",
        "Where no dispatch was made, or a paragraph below leaves the opening "
        "unheld on the run, the opening waits on none",
# in test_a_local_key_keeps_the_judgment_of_a_platform_risk, on _local()
        "since this key owes no dispatch after a fix pass",
        "A dispatched run passes here where it completed with the conclusion "
        "`success`",
```

```aicd
verdict: fixed 3204eb663
answer: Cases added on the four sentences, the first on the reworded lead. The four were broken again with the others the fix added, `agentic mutate` over `skills/code-review/dispatch-and-opening.md` with 12 `--replace` pairs: 12 red, 0 survived.
```

### 3. A row of `gaps.md` closes on a passed run that does not cover the code the row is closed at

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/dispatch-and-opening.md:221`, `skills/code-review/dispatch-and-opening.md:236`, `skills/code-review/preflight.md:54`, `skills/implement/before-the-preflight.md:25`, `skills/implement/before-the-preflight.md:51`
evidence: executed `git grep -n -E 'dispatched run' -- skills/implement/before-the-preflight.md skills/code-review/preflight.md`; read `skills/code-review/dispatch-and-opening.md:109`, `skills/code-review/dispatch-and-opening.md:219`, `skills/implement/before-the-preflight.md:109`
```

Why it matters: the paragraph on the rows asks only that "the run has passed" at the read before the preflight's commit. Between the last dispatch and that read, the orchestrator may commit a fix of its own, a row of `agentory/follow-up.md` or a merge of the base, which the paragraph on what a run covers lists. The new dispatch comes only after the preflight. So at the read the newest run is the earlier one, it has passed, and each row it answered closes on it, though it never read the later commit. `agentic close-row` then writes the current HEAD into the `closure:` line, not the run's commit.

For a row spelt `the broad run` or `the pull request checks`, the record is wrong until the pull request's checks read the tree. For a row spelt `before the preflight` that a dispatched run alone answers, the later paragraph has the orchestrator wait on "that run" with no word on coverage, and by its own definition no later check answers the row. A defect the later commit brought on that leg reaches the base with the row closed. At the base a newer dispatch at the later commit had to pass before the inspector was spawned.

The command printed the two citing files' statements. In both, the read finds a run "passed", and they owe the same condition. *Scope* S11 and S12 of `frame/design.md` state it without coverage too, and follow by a change of the frame.

```markdown
<!-- dispatch-and-opening.md, the paragraph on the rows -->
For an open row spelt `the broad run` or `` the pull request checks, `<path>` ``,
where a run that covers HEAD has passed at the read before that commit, each
`gaps.md` row the run answered closes through `agentic close-row` ...
Where no such run has passed by then, the rows stay open ...

An open row spelt `before the preflight` that a dispatched run alone answers
is another case: the orchestrator waits on a run that covers HEAD, dispatching
it first where none does, and closes the row before the preflight.

<!-- preflight.md -->
unless a dispatched run of `skills/code-review/dispatch-and-opening.md` that
covers HEAD had passed at the read before the preflight's commit, which then
closes the row the run answered.

<!-- before-the-preflight.md, both statements -->
found a dispatched run of `skills/code-review/dispatch-and-opening.md` that
covers HEAD passed, so that this commit closed the row
...
the orchestrator waits on such a run that covers HEAD and closes the row
before the preflight
```

The cases that pin the replaced words, in `tests/text/test_ci_is_dispatched_before_the_inspector.py` and `tests/behaviour/test_the_inspector_inspects.py`, change with them.

```aicd
verdict: fixed 3204eb663
answer: A row closes only on a run that covers HEAD, and a row only a dispatched run answers is waited on such a run, dispatched first where none does, in the owner, `preflight.md` and `before-the-preflight.md`, whose wording differs from the paste-ready fix because the duplicate-passage case refuses one text in two files. The definition of covering now speaks of any commit, with the audited commit named after it. `git grep -n -E 'dispatched run' -- skills/implement/before-the-preflight.md skills/code-review/preflight.md` prints preflight lines 55, 68 and 77 and before-the-preflight lines 26 and 50: 55, 26 and 50 carry the coverage condition, and 68 and 77 are on the spawn's wait and close no row.
location: `skills/code-review/dispatch-and-opening.md`, `skills/code-review/preflight.md`, `skills/implement/before-the-preflight.md`, `tests/text/test_ci_is_dispatched_before_the_inspector.py`, `tests/behaviour/test_the_inspector_inspects.py`
```

### 4. A resumed session that finds a `cleared` verdict and no run covering the audited commit has no next act

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/dispatch-and-opening.md:134`, `skills/code-review/dispatch-and-opening.md:143`
evidence: executed `git grep -n -E 'dispatches again|stands at HEAD' fbbe725fc -- skills/code-review/dispatch-and-opening.md`; read `skills/code-review/dispatch-and-opening.md:109`, `skills/code-review/dispatch-and-opening.md:134`, `skills/code-review/dispatch-and-opening.md:143`, `skills/code-review/dispatch-and-opening.md:240`
```

Why it matters: the state arises where `gh` refused the dispatch made in the spawn's turn and the session then stopped. The refusal stands in that session's report alone, since "The dispatch writes no record of its own". The session that resumes reads `cleared` in `inspection.md` and finds an earlier run of the branch, at a commit that does not cover the audited one. Three sentences then disagree on it. The lead of the opening's paragraph is satisfied where that earlier run passed, because it is the newest dispatched one. The next sentence says the run read covers the audited commit, and none does. The release for a run that cannot be read asks that "no dispatched run of the branch can be found", and one is found. A session that goes by the lead opens the pull request on a run of other code, which the issue's second *Done when* item rules out. The base had the act, "it dispatches again where none stands at HEAD", as the command printed, and its release read "no run of the branch at HEAD". The rewrite dropped both conditions on the commit.

```markdown
... reads the verdict from the newest block of `inspection.md`, and takes what
the two give. Where the pull request is not yet open and no dispatched run it
finds covers the audited commit, it dispatches at HEAD where the paragraph
opening **Where `Test runner` names a check** dispatches, and the opening waits
on that run.
```

In the paragraph opening **Where no run can be read**, "no dispatched run of the branch can be found" becomes "a dispatch leaves no run of the branch that can be found".

```aicd
verdict: fixed 3204eb663
answer: A resumed session with no run covering the audited commit dispatches at HEAD where a dispatch is owed, and the opening's lead names the covering run, so an older passed run satisfies nothing. The paste-ready fix named the named-check paragraph alone, and S15 says `where a dispatch is owed`, so the text follows S15 and says that under `local` a run it finds owes no second one. `git grep -n -E 'dispatches again|stands at HEAD' -- skills/code-review/dispatch-and-opening.md` at HEAD prints line 202, the dispatch at a repair of a failed run, which stands.
```

### 5. Nothing says whether the orchestrator still looks for a row's skipped cases when the run passes after the preflight

```aicd
severity: should
kind: frame gap
location: `skills/code-review/dispatch-and-opening.md:231`, `skills/code-review/dispatch-and-opening.md:234`
evidence: read `skills/code-review/dispatch-and-opening.md:219`, `skills/code-review/dispatch-and-opening.md:234`, `skills/code-review/scripts/pr_wait.py:48`
```

Why it matters: a dispatched run can pass while a leg skipped the very cases a row of `gaps.md` names. The section has such a platform take a row a person answers. At the base the run ended before every spawn, so the look at each row came with closing it. Now a run that passes later closes no row, and the text says only "Where the orchestrator reads that after the verdict and before the opening", without saying that it must read. It gives no act for a reading after the opening. The text says instead that `agentic pr-wait` reads the rows' answer, and that command reads each check's result and no list of skipped cases. So one orchestrator looks and pays another inspection, a second does not look, and the row stands as one the checks answered though no run reached its cases. The settle and the person who reads the body stand on that row.

The build took S11's words as they are, and S11 leaves the choice open.

```text
The choice the frame leaves open: whether, once the dispatched run has passed
after the preflight, the orchestrator owes a read of each open row for cases
that run listed as skipped.
- Where it owes the read: at which moment (directly after the wait that
  precedes `gh pr create`, or at the pull request's checks), and where the
  row goes when the pull request is already open.
- Where it does not: which party finds the skipped cases, and why the harm of
  a row read as answered is accepted.
```

```aicd
verdict: fixed 3204eb663
answer: The frame settled it and the text states it: the look is taken where the rows close, and once directly after the wait where the run passed later, none where the opening waits on no run or the pull request is open. The opening's paragraph and `open-pull-request.md` no longer say the wait stands directly before `gh pr create` with nothing after it.
location: `skills/code-review/dispatch-and-opening.md`, `skills/code-review/open-pull-request.md`, `tests/text/test_ci_is_dispatched_before_the_inspector.py`
```

### 6. "That run writes the inspection mark" now follows a sentence about the dispatched CI run

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/open-pull-request.md:18`
evidence: executed `git grep -n -F 'That run writes the inspection mark' -- skills docs tests`; read `skills/code-review/open-pull-request.md:11`
```

Why it matters: "That run" meant the run of `agentic pr-body` in the sentence before it. The change put a sentence between the two whose subject is the dispatched run, so the nearest run is now the CI run, which writes no mark. An orchestrator that reads it so looks for the mark in the wrong place when the pull request's check refuses the body. `skills/core/SKILL.md` *The first value: efficient development through the AICD process* asks that a sentence an agent reads have one reading. The command printed this line alone.

```markdown
The run of `agentic pr-body` writes the inspection mark
where the repository turns it on (`docs/forms/the-inspection.md` *The
inspection*).
```

```aicd
verdict: fixed 3204eb663
answer: The sentence names the run of `agentic pr-body`, and a case pins it. `git grep -n -F 'That run writes the inspection mark' -- skills docs tests` prints none.
location: `skills/code-review/open-pull-request.md`, `tests/text/test_ci_is_dispatched_before_the_inspector.py`
```

## Confirmations

What matched: whether the change does what the issue asks, read at `skills/code-review/dispatch-and-opening.md:123`, `skills/code-review/preflight.md:69` and `skills/implement/orchestration.md:98`. No spawn waits on the run. Under a key that names a check, one next act is given for a run in progress, passed, failed for a defect, failed in a file the diff does not reach, and taken by no runner, each with the inspector still working, `cleared`, `withheld` and `undecided`; for a merge of the base that keeps the verdict; and for an open pull request. The states that do not hold are findings 1, 4 and 5. An `undecided` verdict's answer is a commit before a preflight, so the second read of the run catches a failure there.

What matched: whether what worked before still works, read against the section at `fbbe725fc`. The dispatch keeps its moments, the listing of the jobs and the one rerun keep their conditions, and a failure for a defect keeps its reader and its count as a return. The exceptions are findings 3, 4 and 6.

What matched: whether the tests protect the change, by the breaks under `## Probes`, for the wait directly before `gh pr create`, the repair before any spawn, the superseded run, no edit beside a working inspector, no closing after the audited commit, and a defect that opens no pull request. Finding 2 names what is not protected.

The build's three answers to the frame's gaps: the pass under `local` and the opening's two exceptions are right, and findings 1 and 2 name what each still lacks. The dispatch after a `withheld` repair outside the records, under a named check alone, agrees with the paragraph on what a run covers.

## Nits

| What differs | Location |
|---|---|
| S8 says "S7's dispatch supersedes the run" after a repair outside the records, where S7's dispatch belongs to a failed run. The text says a new dispatch does, under a named check | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/frame/design.md` *User scenarios & acceptance* |
| S14 does not say what a passing run is under `local`, and the text does | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/frame/design.md` *User scenarios & acceptance* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a session given the six states names the act the text gives | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator, before the preflight |
| Whether the next work item's spawn comes under a minute after the later of the dispatch and the preflight's exit 0 | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator of that run |
| The full suite, `unverified`, and the dispatched run 51799913236, not read by this round | `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/gaps.md` *Not verified* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate skills/code-review/dispatch-and-opening.md`, with the `--tests` command of finding 2 and `--replace <text> REMOVED` for each of: `` --exit-status` directly before ``, `defect comes before any spawn`, `A dispatched run passes here`, `Where no dispatch was made`, `edits and commits nothing`, `No commit closes a row`, `` except under a `Test runner` ``, `dispatch after a fix pass`, `has superseded is left to finish`, `A failure for a` | 10 mutants: 6 red; the third, fourth, seventh and eighth survived, so no case failed on them |
