# Review round 1: 1796017517-an-ended-run-keeps-the-hook-on

```iadd
target: f9fb5ed8a against 523bbc6ee
```

The target is the branch at `f9fb5ed8a` against the release branch at `523bbc6ee`, which the branch merged cleanly at `526aa1249`. No earlier round exists, so no fact is carried; every coordinate below was opened at the target. The work item's records were read whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-1.txt`, `gaps.md`, `changelog.md`, `pr.md` and `trail/phases/phase-1.md`. `Commit and pull request language` and `Record language` both read English, so no `pr.<lang>.md` is owed. No `agentory/parity.json` stands.

## Findings

### 1. The hook's docstring names three wrong allows of the new reading where design D4 names four, and D4's fourth covers git commands that read as not cleared

```iadd
severity: should
location: `hooks/ask-under-automation.py:67-70`, `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/design.md:56`, `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/gaps.md:10`
evidence: executed `git grep -n -F -i "wrong allow" f9fb5ed8a -- hooks lib docs/running skills/code-review/scripts/pr_body.py agentory/threads/1796017517-an-ended-run-keeps-the-hook-on`; read `skills/code-review/scripts/chain_check.py:1018-1032`, `skills/code-review/scripts/pr_body.py:698-700`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* asks a gate change to state its failure direction, and design G5 names the hook's docstring paragraph opening **It fails toward letting the call through** as where the hook states it. The next framer of this hook reads that paragraph as the hook's whole list of wrong allows, as this work's framer did.

The orchestrator folded a fourth wrong allow into D4 at `9ed4a07ef`. Phase 1's departure paragraph and `gaps.md` row 4 claimed it. The claim holds: where the `rev-list` at `chain_check.py:1025` exits non-zero, `chain_check.py#git` returns `None` and the loop at line 1027 reads no later commit. Where a `diff-tree` exits non-zero, `touched` returns `None`, and line 1028 reads no path. `pr_body.py:700` then answers cleared, and the hook lets the call through.

The fold left three statements of the fact apart:

- The hook's docstring says "That reading's wrong allows are" the window after a clean verdict, a merge whose resolution changed something, and a merge of another branch (`hooks/ask-under-automation.py:67-70`). It names no fourth, so the list it states as whole is not.
- D4 says the fourth arises "where a `git` command inside `skills/code-review/scripts/chain_check.py#follows` exits non-zero" (`frame/design.md:56`). Two of the four commands `follows` starts do not read that way. A `rev-parse` that exits non-zero returns `("unseen", ...)` at line 1018. An ancestry check that exits non-zero returns `("off", ...)` at line 1022, and a non-zero exit is that check's ordinary "no". `pr_body.py:698` reads both as not cleared. The inspector reads D4 against the code and finds it states a reading the code does not make.
- `gaps.md` row 4 asks "whether a `rev-list` or `diff-tree` ... adds a wrong allow that design D4 does not list" and stands open. D4 at the target lists it, so the row's question has been answered, and its text states something the target contradicts.

The search printed design lines 13, 54 and 56, `gaps.md:10` and the hook's line 67. Lines 13 and 54 state no list and stand. It is a sample under contract rules 12 and 19: a statement of the same fact in other words escapes it. `docs/running/what-a-script-gates.md:107`, read for the same fact, says only that a git command that does not start keeps the work item, and its first clause already says the call goes through where git cannot be read, so it stands.

```text
hooks/ask-under-automation.py, lines 67 to 70, in place of the sentence
opening "That reading's wrong allows are":

not read takes none. That reading's wrong allows are a question in the
window after a clean verdict and before the run's next commit, one after a
merge of the base whose resolution changed something and still owes the
inspector, one after a merge of a branch other than the base, and one where
the `rev-list` or a `diff-tree` that `chain_check.py#follows` starts exits
non-zero, which it reads as no later commit. A wrong

frame/design.md D4, in place of "and a question where a `git` command inside
`skills/code-review/scripts/chain_check.py#follows` exits non-zero, which that
reader takes as no later commit and so as cleared, as `agentic pr-body`'s
mark already does.":

and a question where the `rev-list` or a `diff-tree` that
`skills/code-review/scripts/chain_check.py#follows` starts exits non-zero,
which that reader takes as no later commit and so as cleared, as
`agentic pr-body`'s mark already does; a `rev-parse` or an ancestry check
there that exits non-zero reads as not cleared.

gaps.md, row 4, its Item cell opening with the word `closed` and its second
cell saying what closed it:

| closed whether a `rev-list` or `diff-tree` of `chain_check.py#follows` that exits non-zero adds a wrong allow that design D4 does not list | design D4 lists it since `9ed4a07ef`, and the hook's docstring since <the fix commit> |
```

The `<the fix commit>` in the last line is the fix pass's own commit, written in when it is known.

```iadd
verdict: fixed d485e8177
answer: `e81f30c41` rewrites the hook's failure-direction paragraph to name the fourth wrong allow as the snippet gives it, with `chain_check.py#follows` written as `skills/code-review/scripts/chain_check.py#follows`, the path D4 and the docstring's other references use, and the lines after it rewrapped. `d485e8177` closes `gaps.md` row 4 as the snippet gives it, citing `e81f30c41` and adding that D4 has stood in this round's wording since `bdd7cf4b6`, and closes row 3 on this round's probe `test_tmp_git_count.py`. The D4 part of the snippet is the orchestrator's fold at `bdd7cf4b6`. The evidence search, run again at `d485e8177` with `HEAD` in place of `f9fb5ed8a`, still prints design lines 13, 54 and 56, `gaps.md:10`, this record's own lines, and the hook's lines 67 and 73. Design lines 13 and 54 state no list. Design line 56 and the hook's line 67 now name the same four wrong allows. `gaps.md:10` is the closed row. The hook's line 73 is the sentence on what a wrong allow costs, and this record's lines quote the finding.
```

### 2. The pull request body does not say what the changed gate reads, what it names as not read, or who judges that text

```iadd
severity: must
location: `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/pr.md:3-11`, `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/design.md:94-97`
evidence: executed `bin/agentic pr-body agentory/threads/1796017517-an-ended-run-keeps-the-hook-on --body <scratch>/body.md --base origin/release/next`; read `CONTRIBUTING.md:406-414`, `hooks/ask-under-automation.py:241`, `skills/code-review/scripts/pr_body.py:675-700`, `skills/code-review/scripts/chain_check.py:1718-1741`
```

Why it matters: the change adds a reading to a gate, the `PreToolUse` hook. `CONTRIBUTING.md` *What a change to a gate must carry*, its item **What it reads** (lines 406 to 414), asks the pull request to name three things. They are the form the gate reads, what the gate names as a line it did not read, and the agent and step that judge the meaning of the same text. The same section says what a suite cannot report "are answered in the pull request body or they are not answered".

The body `agentic pr-body` composes at the target carries the seen-red cases (the *Phases* row), the failure direction (D4's quotes), the prompt budget (D7's quote), the platforms (`gaps.md` row 2) and what it removes (the *Removes* quotes). It carries no statement of what the hook reads. The changelog paragraph names `pr_body.py#cleared_at_head` as the reader. It does not say what the hook names as not read, or who judges the verdict's text. #1681's `pr.md` carried this item for the same hook ("What it reads: the same form, ...", `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/pr.md:14`). This work changes more of what the hook reads, and carries none.

What the code does, read at the target: `_ended` discards the note `cleared_at_head` returns (`hooks/ask-under-automation.py:241`, `cleared, _note = ...`). In each of these cases the work item is kept, and nothing is named:

- a block `lib/fields.py` refuses (`pr_body.py:680-681`)
- a newest verdict other than `cleared` (`pr_body.py:683-684`)
- a base git cannot resolve (`pr_body.py:688-692`)
- a cleared commit HEAD does not hold (`pr_body.py:698-699`)

The refusal is then the one the hook made before this work. So the hook names no line of `inspection.md` as not read. The inspector writes the verdict at `agents/inspector.md` step 5. The chain check's inspection arm names a line `lib/fields.py` refuses at the ready pull request (`chain_check.py:1718-1741`). No record of the work item states any of this, so `pr.md` has nothing to quote. The fix pass writes the sentence into a record and quotes it. Where the fix pass judges instead that the hook should name the note in its refusal, that is a code change, and the sentence states what the change names.

```markdown
frame/design.md, *Data & interfaces*, a third bullet after line 97:

- What the hook names as a line of `inspection.md` it did not read: nothing. A block `lib/fields.py` refuses, a newest verdict other than `cleared`, a base git cannot resolve and a cleared commit HEAD does not hold each keep the work item, and the hook refuses as it would without the reading; the note `cleared_at_head` returns is not printed. The inspector writes the verdict at `agents/inspector.md` step 5, and the chain check's inspection arm names a block it cannot read at the ready pull request.

pr.md, two lines after the D4 quotes:

- "`hooks/ask-under-automation.py` reads, beside what it reads today, each kept work item's `inspection.md` through `cleared_at_head`, and the parents of the newest merge on HEAD's first-parent line through one `git rev-list`." (`frame/design.md` *Data & interfaces*)
- "What the hook names as a line of `inspection.md` it did not read: nothing." (`frame/design.md` *Data & interfaces*)
```

The second quote in the snippet assumes the bullet stands as written; the quote of line 97 is the line as it stands at the target.

```iadd
verdict: fixed 327ab199f
answer: The orchestrator folded the *Data & interfaces* bullet at `bdd7cf4b6` and committed the `pr.md` repair at `327ab199f`, since no crafter writes `pr.md`. `pr.md` now quotes the bullet on what the hook reads, naming the reader `cleared_at_head`, and the bullet's sentence that the hook names nothing as not read. It adds that bullet's sentence naming the inspector at `agents/inspector.md` step 5 and the chain check's inspection arm, for the third thing `CONTRIBUTING.md` *What a change to a gate must carry* item **What it reads** asks. It also quotes design *Scope*, *Out*, as `frame/plan.md` *Judgments of the run* asks. The D1 quote at `pr.md:5` keeps the name `_cleared_at_head`, faithful to the dated D1. The quotes were checked with `pr_body.quote_lines` and `pr_body._unstood` against the item directory, and the orchestrator's `bin/agentic pr-body` exited 0 on the committed file.
```

## Confirmations

What matched: design *Scope* item 1. `skills/code-review/scripts/pr_body.py:654` defines `cleared_at_head` with the same parameters and answers. Its docstring names the hook as its second reader (lines 657 to 659). Its call and `inspection_mark`'s docstring use the new name (lines 740 and 750). *Command P1* printed nothing at the target (`executed`).

What matched: design *Scope* item 2 and D2. `_ended` (`hooks/ask-under-automation.py:217-244`) returns `False` before any import or git where `inspection.md` does not stand. It loads `PR_BODY` inside `sibling.going_on()`. It takes `parents[2]` from `NEWEST_MERGE` where three or more commits print, and `None` otherwise. It catches `Exception` and `SystemExit`, so `lib/sibling.py#Absent` and `lib/gitcmd.py#Unrun` keep the work item. `main` drops a pair only where `_ended` is true (lines 260 to 264) (`read`). The departure of phase 1, that a non-zero exit of `NEWEST_MERGE` reads as no merge, matches *Scope* item 2's "or `None` where it prints fewer than three commits" (`read`).

What matched: design D7 and `gaps.md` row 3, which asked this round to read `_ended`. Claimed: a run before its inspection starts no added git command. The probe `test_tmp_git_count.py` counted one `git` with no `inspection.md` and seven with a cleared one, and those seven are the commands the hook's docstring lists at lines 74 to 78 (`executed`). The `os.path.isfile` guard that survived the phase's mutation run is what holds that count. The row is the orchestrator's to close.

What matched: design *Scope* item 3. The refusal's sentence at `hooks/ask-under-automation.py:186-190` says a work item cleared at HEAD is not read, and that a branch switch ends the refusal for a run that ended without such an inspection. #1681's marker example stays at line 199 (`read`).

What matched: design *Scope* items 4 and 5. Phase 1 claimed S1, S3 and S5 were red against the hook as #1681 left it, and the reason-pin case and S6 failed there too. The probe against `526aa1249`'s hook reproduced the five failures on the lines the phase record names (`executed`). The mutation table of `trail/phases/phase-1.md` was read and not run again. `lib/routing.py` lines 105 to 109, 211 to 215 and 376 to 380 state the exception (`read`).

What matched: each new case against its group. S2 and S4 assert refusals the old hook also made. They are the cases that hold `_ended`'s `return cleared`, which the phase's mutation `return True` turned red on them alone. `tests/skills/test_pr_body.py` reaches `cleared_at_head` only through `inspection_mark`, so neither duplicates it (`read`). `agentic layout --pairs` printed no pair for the hook's test file (`executed`).

What matched: design *Scope* item 6, with the orchestrator's fold at `9ed4a07ef`. Claimed: the hook row's third cell names `inspection.md` and the commits after its target, and its fourth cell gives the new reading's failure direction. `docs/running/what-a-script-gates.md:107` holds both (`read`). The other six statements, at `docs/running/the-run.md:51-56`, `skills/implement/orchestration.md:357-364`, `README.md:362-371`, `README.ko.md:361-370`, `CONTRIBUTING.md:484-488` and `SECURITY.md:24-30`, each name the cleared inspection (`read`). The census re-run listed no other sentence stating when the hook refuses (`executed`, a sample under contract rule 12).

What matched: design D6. The work item edits the policy root's description of the hook in place, with `## Rule changes` holding the no-change block. #1690's design did the same (its `## Rule changes` `why:`). No other unsettled design's `## Rule changes` names `docs/running/the-run.md` *The run*, or the hook's row of `docs/running/what-a-script-gates.md` *The checks*. `1795849901-number-read-at-cut` changes the release check's row of that section, which this work does not touch (`executed`, `awk` over each `frame/design.md`'s `## Rule changes`).

What matched: the security axis. A value from `inspection.md`'s `target:` line reaches git in two forms. It goes to `rev-parse --verify --quiet <base>^{commit}` (`pr_body.py:689`) and to `rev-list` as `^<base>` (`chain_check.py:1025`). Neither command writes. The reading predates this work in `agentic pr-body`. What is new is that the hook now runs it on every `AskUserQuestion` call where a declared item's `inspection.md` stands (`read`).

What matched: design G2, G3 and G5 against the target. `skills/verify/orchestration.md:147` opens **The run ends when the work item's last segment has handed back**. `docs/forms/the-inspection.md:82-92` states the three states. The hook's docstring paragraph opens **It fails toward letting the call through** at line 56 (`read`).

A gap with no finding: `pr.md:5` quotes D1, which names the reader `pr_body.py#_cleared_at_head`. D1 stands in `## Grounding`, dated to `2c80cd96b`, where that name was the tree's, so the quote is faithful. The body's reader still meets a name the target does not hold, and the fix pass may name the reader in its new quote by its present name.

A gap with no finding: `lib/routing.py:211-213` says the hook lets the question through "only where the row reads `no` or the work item's `inspection.md` is cleared at HEAD". The marker also lets it through. The sentence is about how the row is read, and it carried the same "only where" before this work.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check at the tree after the rounds (`unverified`; this round ran the narrow modules alone, under contract rule 2) | `agentory/config.json` `Broad gate` | the orchestrator, by its one broad run |
| The new reading on Linux and Windows. This round ran on macOS alone | `hooks/ask-under-automation.py#_ended` | the orchestrator, reading the pull request's CI legs |
| Whether `Closes #1672` owes a follow-up first. The issue's first *Done when* line asks that a run that has ended does not refuse. Its second asks that a new request's routing question is not refused by another work item's row. The design meets the first only for a run that ends through a cleared inspection, and the second only where no work item's branch is checked out. It puts the rest under *Scope*, *Out*, with grounds: no fact the hook reads tells such a run apart. `gaps.md` *Not done* reads `nothing`, and no follow-up holds the rest. Whether the issue closes on that reading or a follow-up row is owed is a judgment on the issue, not on the code | `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/design.md`, *Scope*, *Out*; `agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/gaps.md:12-14` | the orchestrator, or the owner where the orchestrator asks |
| #1682's frame is not in this tree, so whether it reads the inspection by the name `cleared_at_head` cannot be read here (`frame/plan.md` *Overlap with the release*) | `skills/code-review/scripts/pr_body.py#cleared_at_head` | the orchestrator, when #1682 is framed |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/lib/test_routing.py -q -p no:xdist` | 224 passed, exit 0 |
| `bin/test tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py tests/hooks -q` | 80 passed, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` on `hooks/ask-under-automation.py`, `lib/routing.py`, `skills/code-review/scripts/pr_body.py` and `tests/hooks/test_ask_under_automation.py` | both exit 0 |
| In a `git clone --no-local` of the target under the round's scratch directory, `hooks/ask-under-automation.py` taken from `526aa1249`, then `python -m pytest tests/hooks/test_ask_under_automation.py -q -p no:xdist` | 5 failed, 14 passed. The S1, S3 and S5 cases failed on their `== ""` line (231, 262, 295), the reason-pin case on `assert ends in reason` (186), and the S6 case on its first assertion (278) |
| `test_tmp_git_count.py` under the round's scratch directory, run once through `bin/test`: the hook under a `PATH` shim that logs each `git` it starts, for a declared `yes` work item with no `inspection.md`, then with a cleared one committed | with no `inspection.md`: one `git`, the `rev-parse --show-toplevel --symbolic-full-name HEAD` of `own_declarations`, and a refusal. With the cleared one: seven, that `rev-parse`, the `rev-list` of `NEWEST_MERGE`, two `rev-parse --verify`, one `merge-base --is-ancestor`, one `rev-list --reverse --no-merges` and one `diff-tree`, and no output |
| `git grep --no-color --no-line-number -P '_cleared_at_head' -- . ':!agentory/threads/1796017517-an-ended-run-keeps-the-hook-on' \| LC_ALL=C sort \| diff - agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/keep-1.txt` | no output, exit 0 |
| `git grep -n -l -e ask-under-automation -e own_declarations -e PreToolUse -- ':!agentory/threads'`, then `git grep -n -i` for "another branch", "merged branch", "run has ended" and "ended run" outside `agentory/threads` and `tests` | the files design F11 lists, with `skills/code-review/scripts/pr_body.py` added, and two test modules beside the five F11 counts. Every sentence that states when the hook refuses names the cleared inspection |
| `bin/agentic pr-body agentory/threads/1796017517-an-ended-run-keeps-the-hook-on --body <the round's scratch>/body.md --base origin/release/next` | exit 0; the composed body read for finding 2 |
