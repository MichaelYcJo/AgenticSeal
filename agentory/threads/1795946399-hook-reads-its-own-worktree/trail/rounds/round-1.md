# Review round 1: 1795946399-hook-reads-its-own-worktree

```iadd
target: 0167cd11 against 03c98e14
```

This is a finding round over `03c98e14..0167cd11`. It is the first round, so no earlier round's coordinates were carried, and every fact below was established at the target. The records read whole at `0167cd11` are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md` and `trail/phases/phase-1.md`. No `pr.<lang>.md` stands, since both language keys of `agentory/config.json` read English. No `agentory/parity.json` is declared.

## Findings

### 1. The pull request will carry no prompt budget and no platform statement for a change to a gate

```iadd
severity: must
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/gaps.md:3`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:31`, `agentory/threads/1795946399-hook-reads-its-own-worktree/pr.md:5`, `CONTRIBUTING.md:392`, `CONTRIBUTING.md:402`
evidence: read `CONTRIBUTING.md:376`, `CONTRIBUTING.md:386`, `CONTRIBUTING.md:392`, `CONTRIBUTING.md:402`, `skills/code-review/orchestration.md:419`, `skills/code-review/scripts/pr_body.py:11`, `lib/routing.py:396`, `tests/lib/test_routing.py:657`; executed `grep -n -i "windows\|platform\|budget"` over every file of the work item's directory, which printed nothing
```

Why it matters: the hook refuses a step of a run, so it is one of the gates `CONTRIBUTING.md` *What a change to a gate must carry* governs. Its opening line says the gates "decide whether someone's pull request or run goes ahead". That section asks the pull request to state a prompt budget (`CONTRIBUTING.md:392`) and to name each platform the contributor could not test (`CONTRIBUTING.md:402`). The body is composed by `agentic pr-body` from `pr.md` and the records. `skills/code-review/scripts/pr_body.py:11` lists what it copies: the changelog fragment, the plan's `## Phases`, the round and broad-run blocks, `gaps.md`'s two sections and the rows of `frame/questions.md`. None of them states either item. The grep over the work item's directory found no mention of Windows, of a platform, or of a budget.

The records do hold the other items. The test was seen red (phase 1, *Seen red*). The failure direction is design G1 and Q1's default. What the change removes is design *Removes*.

The platform item has a concrete reason here. `lib/routing.py:396` normalises git's top directory because git prints it with `/` on Windows. #1608's first round found that same spelling defect in this function's predecessor, and only the Windows legs of the `tests` workflow caught it. This phase ran on macOS. `tests/lib/test_routing.py:657` skips the case of a git that exits non-zero on Windows. No leg starts the command's `py -3` half.

The budget item applies because the change lets more questions reach a person. That is the cost G1 weighs, and the body does not state it in those terms. `pr.md` may hold only quotes of the records (`skills/code-review/orchestration.md:419`), so the sentence goes into a record first and `pr.md` quotes it.

A row added to `gaps.md` `## Not verified`, below the broad gate's row:

```markdown
| The reader on Windows. Git prints the top directory with `/` there, which `lib/routing.py#own_declarations` normalises, and `tests/lib/test_routing.py` `test_accepts_a_worktree_path_git_spells_otherwise_in_its_native_spelling` imitates that spelling on macOS. Phase 1 ran on macOS alone, `test_refuses_a_listing_from_a_git_that_exited_non_zero` skips on Windows, and no leg starts the command's `py -3` half | the `tests` workflow's Windows legs at the pull request, read by the orchestrator; the `py -3` half, the repository owner on Windows hardware, as `README.md` *Limits* names for every hook |
```

A paragraph added to the end of `frame/plan.md` *Operational impact*:

```markdown
The change makes the hook allow more. It adds no question of its own: a call it now lets through asks what its run would have asked. Where it is wrong, a session whose calls are made from a worktree other than the one its run is checked out in puts each question of that run to a person who may not be there, at minute thirty rather than in the batch before the first edit.
```

A line added to `pr.md` after the Q1 default's quote:

```markdown
- "The change makes the hook allow more. It adds no question of its own: a call it now lets through asks what its run would have asked." (`frame/plan.md` *Operational impact*)
```

```iadd
verdict: fixed e0a7404f
answer: Applied as written. `gaps.md` `## Not verified` holds the Windows row below the broad gate's, `frame/plan.md` *Operational impact* ends with the paragraph on what the hook now allows, and `pr.md` quotes its first two sentences after the Q1 default's quote. The prompt budget is stated in those terms: the change adds no question, and a wrong allow moves a question of the run to minute thirty.
```

### 2. G1, Q1, the changelog and the memo say the step-1 case stops refusing, while the tree says a session's calls start in its own directory

```iadd
severity: should
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/design.md:15`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/questions.md:5`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:7`, `agentory/threads/1795946399-hook-reads-its-own-worktree/changelog.md:3`, `agentory/threads/1795946399-hook-reads-its-own-worktree/gaps.md:8`, `agentory/threads/1795946399-hook-reads-its-own-worktree/gaps.md:12`
evidence: read `skills/implement/orchestration.md:25`, `skills/implement/SKILL.md:227`, `README.md:376`, `lib/routing.py:385`, `hooks/ask-under-automation.py:179`; executed `git grep -n -E "refusing each other|no longer refused|is not refused|not refused" 0167cd11 -- agentory/threads/1795946399-hook-reads-its-own-worktree lib/routing.py hooks skills/implement/orchestration.md README.md README.ko.md CONTRIBUTING.md docs`
```

Why it matters: the owner decides Q1 on what the frame says each option costs, and under option (a) the frame names only half of that cost.

G1 says "A session in a worktree of its own then answers only for its own run, so parallel sessions in worktrees of one clone, as step 1 provides for, stop refusing each other". Step 1 (`skills/implement/orchestration.md:25`) has the orchestrator make a worktree "only where another session works in the same clone at the same time". It does not have the orchestrator work from that worktree. `skills/implement/SKILL.md:227` says "Your shell starts in the session's directory at every call, so a command reaches your worktree through a `cd`".

Take an orchestrator that follows step 1 from the main checkout, while the other session has its branch checked out there. Where the call's `cwd` is the session's directory, which is the question `gaps.md:8` leaves open, the code (`lib/routing.py:385` and `hooks/ask-under-automation.py:179`) reads the main checkout's branch. That is the other session's. So this orchestrator is refused for the other session's `Automation` `yes` run, which is the deny #1690 reports, and nothing refuses it for its own run. The parallel sessions that do stop refusing each other are those started each in its own worktree, as `README.md:376` advises.

The issue's *Done when* holds as written, because it is stated by the payload's `cwd`. What overreaches is the frame's account of the step-1 case. Q1's option (a), "so that orchestrator is not refused", is false where the main checkout holds another run's `yes` branch. Plan *Technical context* names only the wrong allow. `changelog.md:3` and `gaps.md:12` say without condition that the session "is no longer refused" and "is not refused". The search printed these lines and also `frame/plan.md:33`, which is conditioned on "a session in a worktree of its own" and stands. The search runs on the claim's words, so it is a sample under contract rules 12 and 19: a statement of the same claim in other words escapes it.

In `frame/design.md` G1, the second sentence becomes:

```markdown
A session whose calls are made from a worktree of its own then answers only for its own run, so parallel sessions started each in its own worktree, as `README.md` *What runs on your machine* advises, stop refusing each other. A session's shell starts in the session's directory at every call (`skills/implement/SKILL.md` *A commit names its repository in the command that makes it*). So where the call's `cwd` is that directory (`gaps.md`, the row on `cwd`), an orchestrator that makes a worktree under step 1 while another session works in the main checkout asks from the main checkout: it is refused for that session's `Automation` `yes` run, and not for its own.
```

In `frame/questions.md` Q1, the *Options* cell's option (a):

```markdown
(a) read the calling worktree alone, so that orchestrator is not refused for its own run, and is refused for the run of whichever session the main checkout's branch names
```

At the end of the failure scenario in `frame/plan.md` *Technical context*:

```markdown
Where the main checkout has another session's `Automation` `yes` branch checked out, the same orchestrator is refused for that run, the deny #1690 observed, and nothing refuses it for its own.
```

The last sentence of `changelog.md:3` up to its semicolon, and the same clause of `gaps.md:12`:

```markdown
A session whose calls are made from the main checkout while it builds a work item in a linked worktree is no longer refused for that work item, and is refused for the run whose branch the main checkout has checked out
```

`pr.md` quotes Q1's question and default and neither changes, so `pr.md` needs no edit for this finding.

```iadd
verdict: fixed e0a7404f
answer: Applied as written: G1's second sentence, Q1's option (a), the failure scenario of plan *Technical context*, `changelog.md:3` and the clause of `gaps.md` `## Not done` now name both halves of the cost. Re-run at HEAD (executed), the finding's `git grep -n -E "refusing each other|no longer refused|is not refused|not refused"` prints in the work item's records only the rewritten lines, `frame/plan.md:33`, which is conditioned on a session in a worktree of its own and stands, and this record's own text; it prints nothing in `lib/routing.py`, `hooks`, `skills/implement/orchestration.md`, the two READMEs, `CONTRIBUTING.md` or `docs`.
```

### 3. SECURITY.md still says the hook reads every work item open in the repository

```iadd
severity: should
location: `SECURITY.md:26`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/design.md:25`
evidence: executed `git grep -n -E "PreToolUse|AskUserQuestion" 0167cd11 -- . ':!agentory'`, `git grep -n -F "open in the session" 0167cd11`; read `SECURITY.md:23`
```

Why it matters: `SECURITY.md:26` is the inventory a reader opens to learn what runs without anybody asking. It says the `PreToolUse` hook "reads the work items open in the session's repository before each `AskUserQuestion` call". That was #1608's scope, where every worktree was read. At the target the hook reads only the work items whose branch is checked out in the worktree the call is made from.

Design *Scope* item 3 lists the statements of the scope it found with `git grep` on the old scope's words, and calls that list a sample. A `git grep` for the hook's event names lists every file that names the hook by its event, and `SECURITY.md:26` is among them. So the method missed a statement that a listing built from the hook's references holds. That listing is still a sample, because a statement that names neither the hook, its script, its event nor its reader escapes it. The second search printed `SECURITY.md:27` alone.

`SECURITY.md:26` to `SECURITY.md:28`, rewritten in place:

```markdown
  repository holds an `agentory/` root, the `PreToolUse` hook, which reads
  the work item checked out in the worktree a call is made from before each
  `AskUserQuestion` call and may refuse that call, and the `PostToolUse`
```

In design *Scope* item 3, `SECURITY.md` *What this project is, and where its risk actually sits* joins the list of statements of the scope.

```iadd
verdict: fixed 94586829
answer: `SECURITY.md:26` to `:28` rewritten as the paste-ready fix gives, and design *Scope* item 3 names `SECURITY.md` among the statements of the scope (folded at `e0a7404f`). Re-run at HEAD (executed), `git grep -n -F "open in the session"` prints nothing.
```

### 4. The reader's docstring says a released item's branch is checked out nowhere, and drops the cost the old one named

```iadd
severity: should
location: `lib/routing.py:369`
evidence: read `lib/routing.py:369`, `lib/routing.py:403`, `hooks/ask-under-automation.py:141`; executed `git grep -n -F "checked out nowhere" 0167cd11`, `git grep -n -F "merged branch" 0167cd11 -- lib hooks docs skills`
```

Why it matters: `own_declarations`'s docstring says a work item's directory outlives its run, and "a released item's `Automation` row still reads what its run answered, and its branch is checked out nowhere". The second half is a claim about every worktree, and it is false where a worktree was left on the merged branch. The code (`lib/routing.py:403`) reads that item's declaration from such a worktree, and the hook refuses there. The refusal's own text allows for this case: "Where its run has ended, checking out another branch in that worktree ends this refusal" (`hooks/ask-under-automation.py:141`).

The docstring at `03c98e14` named this case as a cost: "A worktree left on a merged branch keeps its item open, which is the cost of reading git rather than a guess". The rewrite replaced it with the false claim. The first search printed this line alone, and the second printed nothing, so no other text of the tree now names the cost.

`lib/routing.py:369` to `lib/routing.py:372`, rewritten:

```python
    makes a run of its own. A work item's directory outlives its run until
    the settle after its release, so the directory's presence says nothing
    about whether its run goes on: a released item's `Automation` row still
    reads what its run answered, and it is read only from a worktree that
    still has its branch checked out. A worktree left on a merged branch
    keeps reading it until another branch is checked out there, which the
    hook's refusal says, and that is the cost of reading git rather than a
    guess.
```

```iadd
verdict: fixed 94586829
answer: `lib/routing.py#own_declarations`'s docstring rewritten as the paste-ready fix gives: the item is read only from a worktree that still has its branch checked out, and a worktree left on a merged branch keeps reading it until another branch is checked out there, the cost of reading git. Re-run at HEAD (executed), `git grep -n -F "checked out nowhere"` prints only this record. The narrow set after the fix commits (executed): `uv run --no-project tests/run_tests.py -q tests/lib/test_routing.py tests/hooks tests/behaviour tests/text` passed, 1015 passed and 10 skipped, and `uvx ruff check` and `uvx ruff format --check` on `lib/routing.py` exited 0. The read of the range after `0167cd11` (executed): `git diff --stat 0167cd11 HEAD -- . ':!agentory'` names `SECURITY.md`, `lib/routing.py` and `skills/implement/orchestration.md`, the last brought by the merge of the base at `6827f46d`, whose `git show --remerge-diff --ignore-submodules=none --format= --name-only` printed nothing; each record of the work item was read whole against HEAD at `e0a7404f`.
```

## Confirmations

What matched: S1's case, `Test_main.test_accepts_a_call_from_a_worktree_another_runs_automation_from` in `tests/hooks/test_ask_under_automation.py:134`, fails against the base's hook and reader at the assertion `tests/hooks/test_ask_under_automation.py:145`. The call from the main checkout printed the deny object (executed). This confirms the first item of phase 1's *Seen red*.

What matched: the code matches the issue's *Done when*. `lib/routing.py:359` reads the branch with the one `rev-parse` G2 names, refuses a ref outside `refs/heads/` at `lib/routing.py:393`, and keeps a declaration only where its `Branch` names that branch (`lib/routing.py:403`). `hooks/ask-under-automation.py:179` is the one caller, as design *Data & interfaces* says (read). The case of a `yes` for a branch the calling worktree has not checked out, at `tests/hooks/test_ask_under_automation.py:186`, holds the issue's case of a session on a branch no work item names (read).

What matched: design *Scope* items 1, 2, 4 and 5 and the three rows of *Removes* stand in the diff. `WORKTREE_LINE`, `BRANCH_LINE`, `open_declarations` and the hook's dedupe are gone. `git grep -n -E "open_declarations|WORKTREE_LINE|BRANCH_LINE|Test_open_declarations" 0167cd11` prints only this work item's frame, routing and phase lines (executed). Those lines are dated to `03c98e14`, or name what the change replaced. `routing.md:16` names `lib/routing.py#open_declarations` as the reader the change touches. That sentence was written before the first edit, and I read it as true of the change. Item 3's statements in `skills/implement/orchestration.md:353`, `docs/running/what-a-script-gates.md:107`, `README.md:352`, `README.ko.md:352` and `CONTRIBUTING.md:493` state the new scope (read). `SECURITY.md` is finding 3.

What matched: the narrow runs pass at the target. `bin/test tests/lib/test_routing.py tests/hooks/test_ask_under_automation.py -q` printed 89 passed. `bin/test tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q` printed 30 passed. `bin/test tests/text tests/hooks -q` printed 306 passed. `uvx ruff check` and `uvx ruff format --check` over the six changed Python files exited 0 (executed). The case phase 1's *Verified by* names as failing for want of `gaps.md`, `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, passes at the target (executed). So the phase's run came before the commit it says it ran at. It names the case, so the account discloses this.

What matched: the mutation phase 1 reports surviving is true, and it cannot be killed. `test_refuses_a_detached_head` at `tests/lib/test_routing.py:631` stays green without the `BRANCH_REF` guard. A detached `HEAD` slices to the empty branch, and `parse` refuses a declaration whose `Branch` row is empty (`lib/routing.py:245`), so no fixture can tell the guard from the slice (read). The case holds S3's outcome, and the phase says so. One gap is named here and is not a finding: the case has never been seen red under contract rule 15, at `tests/lib/test_routing.py:631`.

What matched: one input the frame does not name. On an unborn branch, `git rev-parse --show-toplevel --symbolic-full-name HEAD` prints the top and `HEAD`, then exits 128, while `git worktree list --porcelain` names the branch (executed). So the new reader answers `[]` there, and the base's reader read the branch. Design *Scope* item 1 lists `[]` for a git that exits non-zero, and step 1 branches from the release branch, which has commits, so no flow of the plugin reaches this input (read).

What matched: the other work item of the release with a pushed branch, #1688, changes `skills/implement/orchestration.md` at its `direct` signals under *Under agentic* and nowhere in *What the answer writes*. I read this with `git diff 03c98e14...origin/fix/1688-routing-for-a-persons-eye -- skills/implement/orchestration.md` on 2026-11-29 (executed). That is what plan *Overlap with the release* says. No `frame/design.md` of another work item in this tree cites a section this work changes (executed: `grep -l -F` on each section's heading over `agentory/threads/*/frame/design.md`).

What matched: G1's weighing against `hooks/ask-under-automation.py`'s paragraph opening **It fails toward letting the call through**. That paragraph weighs failures to read: a payload, a git or a root. G1 applies the same asymmetry to a choice of scope, and holds in kind. Under the base's scope every session of a clone was refused at every question while any worktree held a `yes` run, which is the outage the paragraph names. The weighing against step 1 is finding 2.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the harness's `PreToolUse` payload `cwd` follows a session's `cd` into a linked worktree. The tree says the shell starts in the session's directory at every call (`skills/implement/SKILL.md:227`), and the tree does not say what the harness writes as `cwd`. Finding 2 is written for the case where `cwd` is the session's directory | `gaps.md:8` | the repository owner |
| The broad gate: the full suite, the repository-wide lint and the format check, which contract rule 2 leaves out of a round; `gaps.md:7` labels it unverified, which is honest | `gaps.md:7` | the orchestrator |
| The new reader on the Windows legs of the `tests` workflow | `lib/routing.py:396` | the orchestrator, reading the pull request's run |

## Probes

| Command | Result |
|---|---|
| `git checkout 03c98e14 -- hooks/ask-under-automation.py lib/routing.py`, then `bin/test tests/hooks/test_ask_under_automation.py -q -p no:xdist -k test_accepts_a_call_from_a_worktree_another_runs_automation_from`, then `git checkout 0167cd11 --` on the same two files, in the clone | 1 failed at `tests/hooks/test_ask_under_automation.py:145`, the deny object printed from the main checkout; the two files restored, `git status --short` clean |
| `git init -q -b feature/x .` in an empty scratch directory, then `git rev-parse --show-toplevel --symbolic-full-name HEAD` and `git worktree list --porcelain` | `rev-parse` exited 128 after printing the top and `HEAD`; the listing printed `branch refs/heads/feature/x` |
| `bin/test tests/lib/test_routing.py tests/hooks/test_ask_under_automation.py -q` | 89 passed |
| `bin/test tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q` | 30 passed |
| `bin/test tests/text tests/hooks -q` | 306 passed |
| `bin/test tests/behaviour -q -k test_every_spec_directory_that_reached_the_ladder_has_an_overview -p no:xdist` | 1 passed |
| `uvx ruff check` and `uvx ruff format --check` over `hooks/ask-under-automation.py lib/routing.py tests/behaviour/test_chain_hooks_hardening.py tests/conftest.py tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py` | both exited 0 |
| `bin/agentic layout --pairs` | no pair names a case of `Test_own_declarations` or of `tests/hooks/test_ask_under_automation.py` |
