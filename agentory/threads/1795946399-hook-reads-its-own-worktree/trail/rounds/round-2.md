# Review round 2: 1795946399-hook-reads-its-own-worktree

```iadd
target: 373de856, fixes 0167cd11..373de856
```

This is a verifying round over `0167cd11..373de856`. The range holds a merge of the base, `6827f46d`, so the code reviewed is what `git log --ignore-submodules=none --no-merges -p 0167cd11..373de856 ^origin/release/v0.42.1` prints, which is `94586829` and `e0a7404f` beside the two record commits `014c32a6` and `373de856`, and what `git show --ignore-submodules=none 6827f46d` prints for the resolution, which is nothing. `git show --remerge-diff --ignore-submodules=none --format= --name-only 6827f46d` also printed nothing, so the merge resolved no conflict (executed). The base's tip `7bf30352` is #1688's pull request. Its text, `skills/implement/orchestration.md` *Under agentic* and the directory `agentory/threads/1795946401-routing-for-a-persons-eye/`, was not reviewed. This work item's records were held against it as merged.

The records read whole at `373de856` are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`. No `pr.<lang>.md` stands, since both language keys of `agentory/config.json` read English. No `agentory/parity.json` is declared.

Carried from round 1 and not re-established: the reader's behaviour at `lib/routing.py#own_declarations` and the hook's caller at `hooks/ask-under-automation.py#main`, which the fix diff does not change apart from the docstring; the S1 case seen red; the unborn-branch input; and the reading of #1688's diff of `skills/implement/orchestration.md` at its branch. Re-derived this round: every close below, and each record sentence against the merged tree.

## Findings

### 1. `routing.md` still says this item merges first, and #1688 merged first

```iadd
severity: should
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/routing.md:18`
evidence: read `agentory/threads/1795946399-hook-reads-its-own-worktree/routing.md:18`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:29`, `skills/implement/merge-order.md:18`; executed `git log --oneline -1 origin/release/v0.42.1`, `grep -rn -F "merges first" agentory/threads/1795946399-hook-reads-its-own-worktree/`
```

Why it matters: the orchestrator merges the release's items in the order the records state (`skills/implement/merge-order.md:18`), and the inspector reads `routing.md` against the tree. `routing.md:18` says "this one carries the version move and merges first". The base's tip `7bf30352` is #1688's pull request, so #1688 merged first. The fix pass's fold at `e0a7404f` rewrote the order in `frame/plan.md:29`, whose *Merges first* cell now reads `#1688`. It left `routing.md:18` standing, so two records of this item now state opposite orders.

The clause was also a prediction of a state outside the branch when it was written: which item merges first is set by other pull requests' merges, which make no commit here (contract rule 19, its third paragraph). The fix states what the item decided and points to the record that holds the order. "This one carries the version move" stays, because the version file is written by this item's own commit.

The search printed `routing.md:18` alone. It runs on the clause's words, so it is a sample under contract rules 12 and 19: a statement of the order in other words escapes it.

The last sentence of `routing.md:18`, rewritten in place:

```markdown
The release holds two other work items of this request, #1689 and #1688; this one carries the version move (`skills/implement/merge-order.md`), and `frame/plan.md` *Overlap with the release* states the order they merge in.
```

```iadd
verdict: fixed 02b9f058
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/routing.md:18`
answer: Applied as written: the sentence names that this item carries the version move and cites `frame/plan.md` *Overlap with the release* for the order, and predicts no merge.
```

### 2. The new judgment row cites a clause of `merge-order.md` that does not reach this case, and says no other item could carry the move

```iadd
severity: should
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:42`
evidence: read `skills/implement/merge-order.md:24-34`, `docs/releasing/branch-and-release.md:30-37`, `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:29`; executed `git log --oneline origin/release/v0.42.1..fix/1689-clean-base-merge-keeps-inspection` in the main checkout, which printed six commits, `git show origin/release/v0.42.1:.claude-plugin/plugin.json`, which reads `0.42.0`
regression: round-1
```

Why it matters: `skills/core/SKILL.md` *A judgment stands on a source document* has the settle read the *Judgments of the run* rows against their sources, and write a source where a judgment had none. This row names a source that does not cover the case, so it hides that no source does.

The unit is the row the fix pass added at `e0a7404f`. The frame's earlier *Overlap with the release* row chose this item to carry the move and merge first. The fix recorded that #1688 merged first without the move, and gave grounds that misread `skills/implement/merge-order.md`. The grounds say the file "gives the move to an item whose rounds still read it where the chosen item's have ended". That clause, at `skills/implement/merge-order.md:30-34`, applies only where the chosen item's rounds have ended. This item was the chosen item, and its rounds go on, so the clause does not reach it. The grounds then say "#1688 had merged, so no other item of the release can carry it". #1689 is an item of the release that has not merged. Its branch holds six commits past the base, so the merge of #1688 does not make #1689 unable to carry the move.

The case the row records is one that neither `skills/implement/merge-order.md` nor `docs/releasing/branch-and-release.md:30-37` covers. The release's first pull request merged without the move, which *Cutting a release* puts in the first pull request. The base's `.claude-plugin/plugin.json` still reads `0.42.0`. The conclusion stands: this item's phase 1 commit holds the move. The grounds should say that keeping it is the cheaper choice, and that the sources leave the case open.

The row at `frame/plan.md:42`, rewritten in place:

```markdown
| 2026-11-29 | Whether this item keeps the version move after #1688's pull request merged into the release branch first, without it: yes. | The plan chose this item to carry the move and merge first, and #1688's pull request merged before it, so the release's first pull request did not carry the move, which `docs/releasing/branch-and-release.md` *Cutting a release* puts there. Neither that section nor `skills/implement/merge-order.md` states what follows: its clause that moves the move to another item reaches only a chosen item whose rounds have ended, and this item's rounds go on. This item's phase 1 commit holds the move, so keeping it costs no commit, where moving it to #1689 would cost a commit there and the verifying round `skills/implement/merge-order.md` owes a move. The merge of the base at `6827f46d` brought #1688's commit and resolved nothing. | `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in* and `docs/releasing/branch-and-release.md` *Cutting a release*, neither of which holds a clause for this case |
```

```iadd
verdict: fixed 02b9f058
location: `agentory/threads/1795946399-hook-reads-its-own-worktree/frame/plan.md:42`
answer: Applied as written: the row cites no clause that does not reach the case, names #1689 as the item the move could go to and what that would cost, and states that neither `skills/implement/merge-order.md` nor `docs/releasing/branch-and-release.md` *Cutting a release* holds a clause for it.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `gaps.md:8` holds the Windows row as round 1's fix gave it, below the broad gate's row. `frame/plan.md:35` ends *Operational impact* with the paragraph on what the hook now allows. `pr.md:5` quotes its first two sentences word for word (read). The coordinates the row names stand at the target. `tests/lib/test_routing.py:552` is `test_accepts_a_worktree_path_git_spells_otherwise_in_its_native_spelling`. `tests/lib/test_routing.py:650` is `test_refuses_a_listing_from_a_git_that_exited_non_zero`, which skips where `os.name == "nt"`. `.github/workflows/test.yml:1` names the workflow `tests`, and `.github/workflows/test.yml:81-84` are its Windows legs. `README.md:463-466` says the hooks and their `py -3` fallback have not run on Windows (read). `bin/agentic pr-body --body <scratch>/body.md` composed the body from the records at the target. The body holds the Windows row and the quote of the budget (executed). So the pull request will state a platform and a prompt budget, which `CONTRIBUTING.md:392` and `CONTRIBUTING.md:402` ask for. The budget asks how many questions the change puts in front of a person. The quote answers that it adds none.

```iadd
confirms: round-1#2
```
What holds: G1 at `frame/design.md:15`, Q1's option (a) at `frame/questions.md:5`, the failure scenario at `frame/plan.md:7`, the last sentence of `changelog.md:3` and the clause at `gaps.md:13` each now name both halves of the cost, as round 1's fix gave them (read). G1's new citations stand. `README.md:377` says "give each concurrent session its own worktree" under *What runs on your machine*. `skills/implement/SKILL.md:227` says the shell starts in the session's directory at every call, under the paragraph *A commit names its repository in the command that makes it* at `skills/implement/SKILL.md:222`. `gaps.md:9` is the row on `cwd` (read). `frame/plan.md:33` is conditioned on a session in a worktree of its own, and stands, as round 1 found.

```iadd
confirms: round-1#3
```
What holds: `SECURITY.md:26-28` now says the `PreToolUse` hook reads "the work item checked out in the worktree a call is made from" before each `AskUserQuestion` call. Design *Scope* item 3 at `frame/design.md:25` names `SECURITY.md` among the statements of the scope, and `changelog.md:3` names it among the files that state the new scope (read). `bin/test` over `tests/behaviour/test_docs_line_wrap.py`, `tests/behaviour/test_the_release_check_watches_what_ships.py` and `tests/skills/test_passages.py`, the tests that name `SECURITY.md`, passed with the rest of the narrow set (executed).

```iadd
confirms: round-1#4
```
What holds: the docstring at `lib/routing.py:369-376` now says a released item is read only from a worktree that still has its branch checked out. It also says that a worktree left on a merged branch keeps reading the item until another branch is checked out there, and it names that as the cost of reading git. Both are what the code does: `lib/routing.py:403-407` keeps a declaration whose `branch` is the one checked out in the calling worktree, and nothing else (read). The refusal the docstring cites says this at `hooks/ask-under-automation.py:140-142` (read). `uvx ruff check` and `uvx ruff format --check` on `lib/routing.py` exited 0 (executed).

What matched: the merge's resolution, and this item's records held against the merged tree. #1688's change to *Under agentic* raises the `direct` signals from four to six and adds the paragraph on work whose done is a person's eye. `routing.md:16` chose the rows under *Under agentic*. Its ground, that a change touching a hook takes a work item, still stands in the merged text, and the new signals read the same way here: a test decides that the work is done, and a wrong result is behaviour a later run inherits (read). *What the answer writes*, the section this work changes, stands with its heading at `skills/implement/orchestration.md:319`. The paragraph opening **Which branch the pull request lands on**, which `routing.md:18` cites, is untouched by the merge (read). Finding 1 is the one sentence the merged tree contradicts.

What matched: no unsettled design's `## Rule changes` changes a section this item cites, except `agentory/threads/1795841828-settle-only-release-note/frame/design.md`, which changes `docs/releasing/branch-and-release.md` *Cutting a release*. That change is about a release note for a range of settles alone, and leaves the version move that `frame/plan.md:33` cites as it stands (executed: an `awk` over every other `agentory/threads/*/frame/design.md` printing its `## Rule changes`).

What matched: the new paragraph of *Operational impact* at `frame/plan.md:35`. "At minute thirty rather than in the batch before the first edit" is the cost `CONTRIBUTING.md:400-401` names for a question asked late. The paragraph's condition, "where it is wrong", limits its claim to a wrong allow (read). The new `## Overlap with the release` paragraph at `frame/plan.md:25` drops the branch name it gave for #1688. That name did not match the branch `origin/fix/1688-routing-for-a-persons-eye`, and the sentence is dated 2026-11-29 (read).

What matched: the narrow set after the fix commits. `bin/test tests/lib/test_routing.py tests/hooks tests/text tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_the_release_check_watches_what_ships.py tests/skills/test_passages.py -q` printed 468 passed (executed). The fix diff adds no test, so no new case is read against its group.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the harness's `PreToolUse` payload `cwd` follows a session's `cd` into a linked worktree. The tree still does not say what the harness writes as `cwd`, and no case runs the harness | `gaps.md:9` | the repository owner |
| The broad gate: the full suite, the repository-wide lint and the format check, which contract rule 2 leaves out of a round. `gaps.md:7` labels it unverified, which is honest | `gaps.md:7` | the orchestrator |
| The new reader on the Windows legs of the `tests` workflow | `lib/routing.py:399-402` | the orchestrator, reading the pull request's run |

## Probes

| Command | Result |
|---|---|
| `git show --remerge-diff --ignore-submodules=none --format= --name-only 6827f46d` and `git show --ignore-submodules=none 6827f46d` | both printed no file: the merge resolved nothing |
| `bin/agentic pr-body --body <scratch>/body.md agentory/threads/1795946399-hook-reads-its-own-worktree` | exited 0; the body holds the Windows row of `gaps.md` and the quote of `frame/plan.md` *Operational impact* |
| `bin/test tests/lib/test_routing.py tests/hooks tests/text tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_the_release_check_watches_what_ships.py tests/skills/test_passages.py -q` | 468 passed |
| `uvx ruff check lib/routing.py` and `uvx ruff format --check lib/routing.py` | both exited 0 |
| `git log --oneline origin/release/v0.42.1..fix/1689-clean-base-merge-keeps-inspection`, in the main checkout | six commits, the last a merge of the base |
| `git show origin/release/v0.42.1:.claude-plugin/plugin.json` | `"version": "0.42.0"` |
