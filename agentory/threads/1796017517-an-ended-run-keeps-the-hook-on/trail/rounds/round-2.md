# Review round 2: 1796017517-an-ended-run-keeps-the-hook-on

```iadd
target: bfdbb5264, fixes f9fb5ed8a..bfdbb5264
```

This is a verifying round. The code it reviews is the fix diff `f9fb5ed8a..bfdbb5264`, which holds no merge. Its one code change is the hook's docstring paragraph at `hooks/ask-under-automation.py:56-83`, from `e81f30c41`. The other commits change records: `bdd7cf4b6` folds D4, a *Data & interfaces* bullet and a *Judgments of the run* row, `d485e8177` closes two `gaps.md` rows, `327ab199f` adds quotes to `pr.md`, and `bfdbb5264` closes round 1's findings. The release branch `origin/release/next` stands at `523bbc6ee`, which is the branch's merge base, so the base has not moved since round 1. The work item's records were read whole at `bfdbb5264`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-1.txt`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`. Both language keys read English, so no `pr.<lang>.md` is owed. No `agentory/parity.json` stands.

Carried from round 1 and not established again, since the fix diff does not change the code they rest on: `_ended` discards the note `cleared_at_head` returns (now `hooks/ask-under-automation.py:244`). The chain check's inspection arm names a block `lib/fields.py` refuses (`skills/code-review/scripts/chain_check.py:1718-1741`). Round 1's probe `test_tmp_git_count.py` counted one `git` with no `inspection.md` and seven with a cleared one. Round 1's seen-red probe against `526aa1249` reproduced the phase's five failures. None of these was run again.

## Findings

### 1. The pull request body says the hook allows more but leaves out which questions it lets through and why that direction is the cheaper one

```iadd
severity: should
location: `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/pr.md:6-7`
evidence: executed `bin/agentic pr-body agentory/threads/1796017517-an-ended-run-keeps-the-hook-on --body <scratch>/body.md --base origin/release/next`, `test_tmp_quotes.py`; read `CONTRIBUTING.md:379-384`, `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/design.md:13`, `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/design.md:56`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry*, its item **A stated failure direction** (lines 379 to 384), asks the pull request to say whether the change makes the gate block more or allow more, and why that direction is the cheaper mistake. The owner reads that answer at the merge, and the body is the only place it is given.

The body composed at the target gives the direction in its line 6: "The change makes the hook allow more, and a failure of the new reading refuses as the hook did before this work." Its next line is "Each costs one question that should have waited (G5)." In `frame/design.md` D4 (line 56), "Each" refers to the sentence just before it, the list "The wrong allows this adds: ...". `pr.md` does not quote that list. The body therefore tells the owner that each of something costs one question, and never says what those things are. The four questions the hook now lets through by mistake appear nowhere in the body. The grounds for each direction are also absent. For the wrong allows, design G5 (line 13) says a wrong deny under a hook that fires on every call is an outage. For a reading that fails, D4 says the reading only removes refusals and a fact that was not read removes none. The body quotes neither.

The defect predates the fix diff: `pr.md:6-7` stood at `f9fb5ed8a`, and round 1 read the body's failure direction as carried. `327ab199f` added quotes after these two lines and left them as they were. The finding carries no `regression:` or `reopens:` line, because round 1's finding 2 asked for **What it reads** and its close holds (*Confirmations*).

The probe `test_tmp_quotes.py` placed the three lines below into a copy of `pr.md`'s text. `pr_body.quote_lines` read all 21 lines as quotes with none unread, and `pr_body._unstood` found every quote held by the file it cites.

```markdown
pr.md, in place of lines 6 and 7:

- "The change makes the hook allow more, and a failure of the new reading refuses as the hook did before this work." (`frame/design.md` D4)
- "The reading only removes refusals, and a fact that was not read removes none (G1: a script holds a gate only on a fact it reads exactly)." (`frame/design.md` D4)
- "The wrong allows this adds: a question in the window after a clean verdict and before the run's next commit, a question after a merge whose resolution changed something and still owes the inspector (G4), a question after a merge of a branch other than the base, and a question where the `rev-list` or a `diff-tree` that `skills/code-review/scripts/chain_check.py#follows` starts exits non-zero, which that reader takes as no later commit and so as cleared, as `agentic pr-body`'s mark already does; a `rev-parse` or an ancestry check there that exits non-zero reads as not cleared." (`frame/design.md` D4)
- "Each costs one question that should have waited (G5)." (`frame/design.md` D4)
- "a wrong allow costs one question that should have waited; a wrong deny under a hook that fires on every call is an outage." (`frame/design.md` G5)
```

```iadd
verdict: fixed 9c441463d
answer: The orchestrator committed the `pr.md` repair at `9c441463d`, since no crafter writes `pr.md`. `pr.md` now quotes D4's sentence that the reading only removes refusals, D4's list of the four wrong allows, and G5's ground that a wrong deny under a hook that fires on every call is an outage, the three lines this finding gives. `bin/agentic pr-body` exited 0 on it.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the hook's failure-direction paragraph now lists four wrong allows (`hooks/ask-under-automation.py:67-73`): the window after a clean verdict, a merge that still owes the inspector, a merge of another branch, and a non-zero exit of the `rev-list` or a `diff-tree` that `skills/code-review/scripts/chain_check.py#follows` starts. These are the four of design D4 (`frame/design.md:56`). The docstring's claim was read against the code at the target (`read`). `chain_check.py#git` returns `None` on a non-zero exit (line 376). A `None` from the `rev-list` at line 1025 is read as an empty list at line 1027. A `None` from `touched` is read as no path at line 1028. In both cases `follows` returns `None`, which `pr_body.py:700` reads as cleared. A failing `rev-parse` returns `unseen` (line 1020), a failing ancestry check returns `off` (line 1023), and `pr_body.py:698-699` reads both as not cleared, as D4's last clause says. `gaps.md:10` opens its Item cell with `closed`. The `## Not verified` table of the composed body carries the row as closed (`executed`). Its second cell names `9ed4a07ef`, `bdd7cf4b6` and `e81f30c41`. `git show` of each prints an added line that holds the fourth wrong allow: D4's first wording ("a `git` command inside ... exits non-zero") at `9ed4a07ef`, and round 1's wording ("the `rev-list` or a `diff-tree`") in D4 at `bdd7cf4b6` and in the hook at `e81f30c41` (`executed`). The finding's search, run again at HEAD with round records left out, printed design lines 13, 54 and 56, `gaps.md:10` and the hook's lines 67 and 73. Lines 13 and 54 state no list, and line 73 is the sentence on cost (`executed`, a sample under contract rules 12 and 19). `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_gaps.py -q -p no:xdist` passed, and `uvx ruff check` and `uvx ruff format --check` on the hook exited 0 (`executed`).

```iadd
confirms: round-1#2
```
What holds: `pr.md:8-10` quotes the *Data & interfaces* bullets at `frame/design.md:97-98`, and the composed body carries them at its lines 8 to 10 (`executed`). That answers each of the three things the item **What it reads** asks (`CONTRIBUTING.md:406-414`). The form the hook reads is `inspection.md` through `cleared_at_head`, plus the newest merge's parents through one `git rev-list`. What it names as not read is nothing. Who judges the text is the inspector at `agents/inspector.md` step 5 (line 138, which writes `inspection.md`), with the chain check's inspection arm naming a block it cannot read. The bullet's four kept cases were read against `skills/code-review/scripts/pr_body.py` (`read`). A refused block is kept at lines 680 and 681, a newest verdict other than `cleared` at 683 and 684, an unresolved base at 688 to 692, and a cleared commit HEAD does not hold at 698 and 699. The bullet that the hook names nothing was weighed against `skills/core/SKILL.md` *The rule a mechanism is kept against*. The hook decides nothing on such a line: it keeps the work item and refuses as it did before this work. `cleared_at_head`'s docstring leaves every other way of not being cleared to the inspector and the pull request check (`pr_body.py:672-673`), and `agentic pr-body`'s mark reads it the same way.

What matched: `frame/plan.md:68`, the new *Judgments of the run* row, answers round 1's third *Not judged* row. It keeps `Closes #1672` and gives no follow-up issue, on the grounds that no fact the hook reads tells the cases under *Scope*, *Out* apart. It names the leftover-finding homes of `docs/running/the-run.md` *The run* (line 24) as the document it judged against, and that paragraph stands there (`read`). `pr.md:15-20` quotes *Scope*, *Out* as the row says the body does. `agentic pr-body` exited 0, so each quote is held by the file it cites (`executed`).

What matched: `gaps.md:9`, closed, cites round 1's probe `test_tmp_git_count.py` with one `git` and seven. Round 1's *Probes* table at `trail/rounds/round-1.md:148` gives the same counts (`read`).

What matched: `trail/phases/phase-1.md:25` was read against the rewritten docstring. The phase record says the hook's docstring says "only that a git that does not start keeps the work item". At the target, the docstring still names only that as the git failure that keeps a work item (`hooks/ask-under-automation.py:63-66`). The lines that `e81f30c41` added name a non-zero exit of the `rev-list` or a `diff-tree` as a wrong allow. The phase record's own sentence before that one states the same reading. So the phase record and the code agree (`read`).

What matched: the fix diff's code change is docstring text alone, so it owes no case seen red (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*), and it adds no test to read against a group (`read`).

What matched: the composed body against `CONTRIBUTING.md` *What a change to a gate must carry*, apart from finding 1. A test seen red: the *Phases* row names the S1, S3 and S5 cases red against the hook as #1681 leaves it. A prompt budget: the D7 quote. Platform honesty: `gaps.md` row 2, Linux and Windows. What it removes: the two *Removes* quotes, under the design's statement that the work adds no mechanism (`frame/design.md:114`). What it reads: round 1's finding 2 above (`executed`, the composed body read at `<scratch>/body.md`).

A gap with no finding: in the composed body, the attribution line that ends `pr.md` stands directly above `## From the records`, at the body's lines 22 and 23, and not at the body's end. No repository rule governs where it stands, and this round did not weigh it.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check at the tree after the rounds (`unverified`; this round ran narrow modules alone, under contract rule 2) | `agentory/config.json` `Broad gate` | the orchestrator, by its one broad run |
| The hook's reading on Linux and Windows. This round ran on macOS alone | `hooks/ask-under-automation.py#_ended` | the orchestrator, reading the pull request's CI legs |
| Whether #1682's frame reads the inspection by the name `cleared_at_head`. Its frame is not in this tree, and this round carried round 1's row unchanged | `skills/code-review/scripts/pr_body.py#cleared_at_head` | the orchestrator, when #1682 is framed |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F -i "wrong allow" HEAD -- hooks lib docs/running skills/code-review/scripts/pr_body.py agentory/threads/1796017517-an-ended-run-keeps-the-hook-on ':!*/trail/rounds/*'` | design lines 13, 54 and 56, `gaps.md:10`, and the hook's lines 67 and 73 |
| `bin/agentic pr-body agentory/threads/1796017517-an-ended-run-keeps-the-hook-on --body <scratch>/body.md --base origin/release/next` | exit 0; the composed body read for both confirmations and finding 1 |
| `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_gaps.py -q -p no:xdist` | 96 passed, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` on `hooks/ask-under-automation.py` | both exit 0 |
| `test_tmp_quotes.py` under the round's scratch directory, run once through `bin/test`: `pr.md`'s text with finding 1's three lines inserted, read by `pr_body.quote_lines` and `pr_body._unstood` against the work item's directory | 1 passed: 21 quotes, no line unread, no quote refused |
