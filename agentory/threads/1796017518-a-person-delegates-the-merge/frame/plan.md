# Implementation Plan: 1796017518-a-person-delegates-the-merge (#1682)

## Technical context

The tree as read at `b6a79bb3b`.

Nothing in the tree merges a pull request (design F1). `skills/implement/scripts/agentic.py:115-177` holds `TOOLS`, one script per subcommand, and `bin/agentic` hands every argument to it. `skills/code-review/scripts/pr_wait.py` is the model for the new script: its docstring gives each read and why, `gh` is asked through `lib/gitcmd.py#gh`, `Unanswered` carries exit 2, and `wait(number, sha)` (`:304-342`) returns `(PASSED, …)` only where every check on SHA passed or was skipped. `skills/code-review/scripts/chain_check.py#inspection` (`:1718-1790`) returns the problems of a work item's `inspection.md` at HEAD against a base, and `#local_root` (`:1879-1887`) tells a local root. `pr_body.py` loads `chain_check.py` as a module. `lib/routing.py:95-111` holds the `Automation` row's constants and comment, `parse` (`:174-266`) reads the optional rows, and `own_declarations` (`:359-408`) gives the declarations of the branch checked out in a worktree.

The routing question stands in `skills/implement/routing-question.md`: the paragraph opening **Ask question 1 alone** at `:23-35`, which says that under `agentic`, `complete` and `direct` the boxes mean nothing, the order block at `:40-45`, question 1 at `:52-86`, question 2 at `:88-109`, **The ceiling** at `:111-116`, *What each answer writes* at `:118-126`. `skills/implement/orchestration.md:319-346` holds the table of rows and the paragraph on writing them, and `:452-561` *Under agentic*. `skills/code-review/gate-to-pull-request.md:24-46` holds pr-wait's paragraph and table, `skills/code-review/orchestration.md:354-369` the paragraph whose last sentence says no read of the orchestrator's holds the moment of the merge, and `skills/implement/merge-order.md:13-34` the order of a release's merges. `docs/running/the-run.md:33-58` holds the paragraph #1681 rewrites into two. `README.md:15-22`, `:107-160`, `:290-299`, `:333-420` and `:443-470`, and the same passages of `README.ko.md`, state the run's end, the batch, the review chain, what reaches a network, and the limits. `docs/method/iadd.md:12-28` states what IADD is.

The tests the build meets: `tests/skills/test_pr_wait.py` stubs `gh` and `git` for a script of this shape; `tests/lib/test_routing.py` reads the optional rows; `tests/behaviour/test_waiver_decided_at_start.py` parses the template and pins the routing question's text; `tests/skills/test_agentic.py:3715-3730` lists the tools; `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:57-92` classifies every shipped command; `tests/behaviour/test_release_hygiene.py:127-180` exempts a tool build a loaded file names, which a docstring naming gh 2.92.0 meets.

Failure scenario of the chosen approach, six months on: a repository whose default branch is an integration branch, `develop`, and whose releases reach another branch has the command refuse every delegated merge into `develop`, and read a pull request into its release target as an ordinary base. The first half is a refusal the person answers with a hand merge. The second half merges into a release target, and only where the orchestrator routed a work item there with a delegation the person gave for it, which the plugin's routing does not do by default (`skills/implement/orchestration.md` *Orchestrator: how the work is routed*: "The release branch is the default"). A session that types `gh pr merge` itself is refused by nothing, and the rule of *Scope* item 7 is what holds it.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One `agentic pr-merge` command that reads the base against the default branch, the delegation row, the inspection arm, the checks and the base's tip, and pins the squash to HEAD | a merge typed outside the command is not refused; a repository whose releases reach a branch other than its default one is read with the default branch as `main` (*Technical context*) | chosen: each refusal stands on a value `gh`, git or a parser returns (design D1, D4) |
| A ruleset on `main` that only the person may merge through | the orchestrator and the person merge with one `gh` token, so the ruleset refuses both or neither (#1682's body) | rejected: it cannot tell the two apart |
| A `PreToolUse` hook on `Bash` that refuses a `gh pr merge` whose base is `main` | it reads the command's words: `gh pr merge` spelt through a variable, `gh api` on the merge endpoint, or a merge with no base named is let through, and a command that only names the words is refused | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* reports such a reading and never blocks on it |
| No command; the orchestrator runs `gh pr merge --squash --match-head-commit` after reading pr-wait and the chain check itself | nothing refuses `main`, and the three conditions are a sequence the orchestrator has to remember at each merge | rejected: "A rule with no mechanism is guidance" (#1682's body, `skills/core/SKILL.md` *Judgment is not licence to skip a party*) |
| A merge queue, or the `release` ruleset's up-to-date rule, so that GitHub tests the tree it merges | a setting outside the tree that only the owner changes; the up-to-date rule makes the second of two items merge the base in after its broad run (`docs/releasing/branch-and-release.md` *Work accumulates on a release branch*) | rejected: the command's base read (design D4 read 8) holds the moment of the merge for a delegated merge, and the owner's earlier answer on the setting stands (`agentory/threads/1795849900-merge-owes-what-it-can-catch/frame/questions.md` Q2) |
| Record the delegation in `agentory/config.json` as a key of the repository | a grant given for one milestone's run holds for every later run, and a later request's person never sees the question | rejected: "A rule a person gave for an earlier run bound that run alone" (`skills/implement/orchestration.md` *Orchestrator: what needs a person is asked in one batch, before the first edit*); the issue's delegation is for one run |
| Record the delegation in `routing.md` *Why this way* as a sentence | the command would read prose, which is a judgment of meaning and not an exact read | rejected: a row in one spelling is what a script may hold a gate on (design D2) |
| A fifth box of question 2 | breaks question 2's shape, and is shown only under `manual`, where the delegation applies under three answers of question 1 | rejected: `skills/implement/routing-question.md` **The ceiling** (design D3) |
| Question 3 in a call of its own after question 1 | a second call under `agentic` and `complete`, where one call carries both today | rejected: it means something under three of question 1's four answers, so it goes beside question 1 (design D3) |
| Under `agentic`, the orchestrator chooses the `Merge` row as it chooses the others | the run grants itself a permission the person never gave | rejected: a delegation is a permission only the person grants (design D3) |
| Mark **merge into the release branch** as recommended | the mark proposes a grant of permission at the moment it is asked | rejected: design D3 |
| `agentic pr-merge` waits on nothing and requires a prior `agentic pr-wait` exit 0 | a push between the wait and the merge is read by no check, unless the command reads the checks again | rejected: the command takes pr-wait's reading itself, through `pr_wait.py#wait`, and pins the merge to the commit it read (design D4) |
| Leave the base's tip unread, since the release pull request into `main` runs every check again | the squash puts onto the release branch a tree no check tested, after another item moved the base | rejected: `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* counts the checks only while the base's tip is in HEAD, and #1682's body asks each other item to merge the base in |
| Read the inspection from a local root as well | at a local root the pull request's check judges no work item, and the inspection arm reads git, so the condition #1682 names cannot hold as it names it | rejected: the command refuses at a local root (design D4 read 4) |
| State the rewrite of `docs/running/the-run.md` *The run* in `## Rule changes` for the settle | between this pull request and the settle, the shipped policy says a push to another branch waits while the shipped skills merge | rejected: design D8 |
| Delete the merged branch with `--delete-branch` | the rounds and the verdict stop being readable on a branch nobody merged, and the worktree the run stands in loses its branch | rejected: `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* gives a kept branch's worth (design F3) |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 6 | the S1 case red with the default-branch read removed and green after; each other case of S2 to S8 red with its guard removed; `bin/test tests/skills/test_pr_merge.py tests/lib/test_routing.py tests/skills/test_agentic.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_release_hygiene.py -q`; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed | `bc756713` |
| 2 | design *Scope* items 7 to 19 | the S9 case red against the text of `b6a79bb3b`, and green after; `bin/test tests/behaviour/test_waiver_decided_at_start.py -q`; `bin/test tests/text tests/behaviour -q`; `bin/agentic rules --check`; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P2* below prints nothing | |

*Command P2*, run from the repository's top level. Its pattern holds the sentences of design *Scope* items 13 to 16 that say the run never merges or that a person merges, and `frame/keep-2.txt` holds the line it keeps, of the one kind design *Lines the phase 2 search keeps* gives.

```
git grep --no-color --no-line-number -P 'It never merges|Merging is yours|머지는 하지 않습니다|머지는 사용자가 합니다|presses merge comes after this read|^merges it\.$|The orchestrator merges the items in the order|never at a merge|머지에서 끝나지 않습니다|^a merge\.\*\*$' -- . ':!agentory/threads/1796017518-a-person-delegates-the-merge' | LC_ALL=C sort | diff - agentory/threads/1796017518-a-person-delegates-the-merge/frame/keep-2.txt
```

## Overlap with the release

The spawn names two other work items of the release, #1681 with #1675 and #1672. Both meet this work. The owner's decisions of 2026-11-30, folded into #1682's body, order #1681 into the release branch before this item. #1672 had a routing commit, `2c80cd96b`, and no frame when read on 2026-11-30 (design F9).

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1681 with #1675 | `docs/running/the-run.md` *The run*, whose paragraph on acts that leave the machine this work extends with the delegated merge (*Scope* item 7); `skills/implement/routing-question.md` *Question 1, the mode*, *Question 2, the boxes*, **The ceiling** and *What each answer writes*; `skills/implement/orchestration.md` *What the answer writes* and *Under agentic*; `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*; `README.md` and `README.ko.md`, the opening paragraph and *Your first work item*; `lib/routing.py`, the comment above the row constants and `parse`'s docstring; `tests/behaviour/test_waiver_decided_at_start.py` | #1681 | the owner's order; and this work builds on the paragraph #1681 writes, which names a push to a branch other than the work item's own among the acts that wait, so the exception is written against that text and not against the paragraph #1681 replaces |
| #1672 | `lib/routing.py`, where #1672's reading of an ended run and this work's `Merge` row meet in one module; `docs/running/what-a-script-gates.md` *The checks*, where #1672 changes the hook's row and this work adds a row; `README.md` and `README.ko.md` *What runs on your machine* | #1672 | its issue names a hook firing where it should not, and its scope is the hook and its reader, likelier to be cleared first; this work merges the release branch in before its first round, so the conflict in `lib/routing.py` is resolved inside rounds this work spends anyway, and its `parse` key is added beside whatever #1672 leaves |

What this work builds on, as #1681's frame at `10eccdf1f` states it:

- `docs/running/the-run.md` *The run* holds two paragraphs, the second on acts that leave the machine, whose one exception is the work item's own branch and pull request.
- An act left for the person is a `frame/questions.md` row that `pr.md` quotes. A delegated merge the command refuses is not such a row, because the pull request is already open for the person and a record written after the verdict would owe the inspector again (design D5).
- Question 2 keeps four boxes, so question 3 is a question of its own.

## Operational impact

No migration, environment variable or dependency. A pull request into the release branch leaves `.claude-plugin/plugin.json` alone (`CONTRIBUTING.md` *Opening a pull request*), so this pull request carries no version move.

- A `routing.md` with no `Merge` row reads as never asked, and the command refuses to merge its pull request. That holds for every work item routed before the row exists, this one's among them: its `routing.md`, committed at `b6a79bb3b`, holds no `Merge` row, though the owner's answer of 2026-11-30 delegated the merge for this milestone's run. Whether the orchestrator writes that answer into a `Merge` row of an item's `routing.md` before its broad run, or merges such an item under the three conditions without the command, is the orchestrator's judgment, and a row of `## Judgments of the run`.
- The command refuses more than it allows: any read it cannot make leaves the merge to the person, as before this work.
- Prompt budget: question 3 adds one question to the batch, once per request whose pull requests go into a branch other than the default branch, in the call question 1 already takes. It adds no question during the run, and takes out the wait for each hand merge where the person delegated it.
- Platforms: the command asks `gh` and `git` through `lib/gitcmd.py`; the build runs on macOS, and Linux and Windows run in CI on the pull request.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
