# Design: agentic pr-merge refuses the pull request that moves the version (#1986)

## Grounding

The tree as read at `ead72190`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-run.md` *The run*, the paragraph opening **A person may delegate at the outset the merge into the release branch** | The delegated merge goes through `agentic pr-merge` alone, and where the command refuses, the orchestrator merges nothing by other means. The rule names a work item's pull request only, so the pull request that moves the version has no delegated path today (G7). `## Rule changes` widens the rule to that pull request |
| `docs/releasing/branch-and-release.md` *Cutting a release*, the paragraph opening **The version moves at the end of a release** | In this repository the version moves in the last pull request into the release branch, to the number the release's commit subjects read when the release is cut. Outside a settle, that pull request moves the version alone, and its commit carries `IADD-Routing: no work item`. A work item's pull request leaves the version alone. This work keeps that structure (`frame/plan.md` *Alternatives considered*), and `## Rule changes` says who merges that pull request |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | `release/next` is cut from `main` once and merges into `main` as a merge commit at each release, so the merge base of the release branch and the default branch is the release branch's tip at the last release. G3 stands on it |
| `skills/implement/routing-question.md` *Question 3, the merge* | The person grants the delegated merge by their answer to question 3, and the orchestrator never grants it to itself. A permission is not granted on a default. *Scope* item 4 widens what the first answer says it grants, so that the person's answer is the grant for the version's pull request too (H2) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | Judgment is spent where meaning is the question, and a script answers the rest. A pull request that changes one version line holds no question of meaning that an inspector would answer. `frame/plan.md` *Alternatives considered* rejects a work item for the version move on this ground |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No pull request without a cleared inspection* | The row is held by the inspection arm of the pull request's check, which judges the work item the pull request declares. A pull request that carries no work item is outside the row, and this work leaves the row as it stands (G5) |
| `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in* | The orchestrator merges a work item through `agentic pr-merge` where the item delegated it, and the person merges it otherwise. *Scope* item 6 adds the version's pull request to that order |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The change widens what a merge check lets through, so `frame/plan.md` *Operational impact* states its failure direction, its prompt budget and what it reads, and `## Removes` names what goes |
| `skills/implement/SKILL.md` *Document layout* | `docs/` is the policy root. This work's subject is the code of `agentic pr-merge`, so the policy sentences it changes stand in `## Rule changes`, and the build writes them in this pull request. The settle at `ead72190` removed every released work item's directory. Of the release's other items, read on their branches on 2026-12-15, #1987's design holds two `change` operations on `docs/running/what-a-script-gates.md` *The checks*, on the rows of `agentic unverified` and `agentic settle`. Neither quotes a text this work's operations quote, so the policy in force for the row of `agentic pr-merge` is the root as `ead72190` holds it |

**G1. What produces the symptom (read).** Two things in the repository produce it, and the issue asks to change one of them. `skills/code-review/scripts/pr_merge.py`, read 5 of its docstring, takes the delegation from the one `routing.md` whose `Branch` names the branch checked out. Where none names it, `pr_merge.py#_delegation` refuses with `no routing.md names the branch checked out here, so no work item delegated the merge`, which is the refusal the issue quotes. `docs/releasing/branch-and-release.md` *Cutting a release* puts the version move in a pull request that carries no work item. So every release whose merges the person delegated ends in a pull request the command refuses. The issue's three questions ask which of the two to change. That makes the producer what the issue asks to change, and the frame changes the command, as the issue's first two questions ask (`frame/plan.md` *Alternatives considered*).

**G2. The version's pull request of milestone `release: 0.60.0` (executed).** `gh pr view 1976 --json number,title,state,baseRefName,headRefName,mergedAt,files,changedFiles,commits,statusCheckRollup`, run on 2026-12-15: base `release/next`, head `chore/version-0.60.0`, merged on 2026-12-14. `changedFiles` reads 1. `files` lists one entry, `.claude-plugin/plugin.json`, with `additions` 1, `deletions` 1 and `changeType` `MODIFIED`. One commit, `chore: plugin.json moves to 0.60.0`. Its checks: `release`, `version move only` and `lint` read `SUCCESS`, and the `pytest` legs, `durations` and `release-report` read `SKIPPED`. The squash commit on the release branch is `7b54b659`, whose message carries `IADD-Routing: no work item` (`git show --stat 7b54b659`). So the checks `agentic pr-merge` reads through `pr_wait.py#wait` passed or were skipped, and `gh pr view` names the pull request's files with the fields H1 reads.

**G3. The declarations the release branch brought are the release's work items (executed).** This is the structural assumption H1's delegation read stands on. At the version move of 0.60.0, `git merge-base v0.59.0 7b54b659` gives `99a5f12e`, the commit that moved the version to 0.59.0, which is the release branch's tip at the release before. `git diff --diff-filter=A --name-only 99a5f12e 7b54b659 -- 'agentory/threads/*/routing.md'` lists five declarations, the five work items of milestone `release: 0.60.0` that PR #1976's body names. `git show 7b54b659:<path> | grep '^| Merge'` reads `| Merge | the orchestrator |` in each. At `ead72190` against `origin/main` the same diff lists none, because the settle removed the released directories, and a settle adds no declaration. `v0.59.0` is `059c1e4f`, the default branch's tip before the release of 0.60.0. Each commit named here is held by `main` or by `release/next` (`git for-each-ref --contains`).

**G4. CI already tells the version's pull request by its one file (read).** `.github/workflows/test.yml`, the job `version-only`, runs on a pull request into `release/*` whose event payload counts one changed file, and `.github/scripts/version_only.py` reports a skip where that file is `.claude-plugin/plugin.json` (`CONTRIBUTING.md`, the paragraph listing the jobs CI runs). The bound H1 states reads the same shape, without the file's name, which is this repository's and not the plugin's.

**G5. A pull request that carries no work item passes the pull request's check (read).** `skills/code-review/scripts/chain_check.py#inspection` reads the `inspection.md` of the work item the pull request declares. A commit whose trailer reads `no work item` is printed as a notice (`chain_check.py`, its docstring and `NO_WORK_ITEM`), and #1976's checks passed (G2). So the person's merge of the version's pull request today reads the checks and no inspection, which is what H1 reads.

**G6. The person's grant names a work item's pull request (read).** `skills/implement/routing-question.md` *Question 3, the merge*: answer 1 reads "Once a work item's pull request is cleared by the inspector, every check on its head passed, and no question waits on your look at the result, the session merges it into the release branch with `agentic pr-merge`". It names no pull request that carries no work item, so a grant for the version's pull request needs that description to name it (H2). `tests/behaviour/test_waiver_decided_at_start.py`, `test_question_3_offers_the_two_merge_answers_the_parser_reads`, reads the table's `Writes` and `Label` cells and not the description.

**G7. What the run does at a refusal (read).** `docs/running/the-run.md` *The run*: "Where the command refuses, the orchestrator merges nothing by other means … the merge is then the person's". The merge of #1976 with `gh pr merge`, which the issue reports, was outside that rule.

**G8. Other places that state or cite what the work changes (executed).** `git grep -n -e 'pr-merge' -e 'pr_merge' ead72190 -- . ':!agentory/threads'`, and `git grep -n -i -e 'version alone' -e 'no work item' ead72190 -- docs/releasing docs/running skills/implement skills/code-review`. Both are samples of the class, since a sentence can state the delegated merge in other words. Each place the search printed is one of these:

- Changed by a *Scope* item: `skills/code-review/scripts/pr_merge.py` (item 1); `tests/skills/test_pr_merge.py` (item 2); `skills/implement/scripts/agentic.py`, the description of `pr-merge`, which reads "merge a cleared pull request into the release branch where the person delegated it" (item 3); `lib/routing.py`, the comment above `MERGE`, which says the command takes the work item checked out from `own_declarations` (item 3); `skills/implement/routing-question.md` *Question 3, the merge* (item 4); `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **Where the work item's `routing.md` reads `Merge` `the orchestrator`** (item 5); `skills/implement/merge-order.md` (item 6); `README.md` and `README.ko.md`, the bullet **Nothing refuses a merge typed outside `agentic pr-merge`.**, which says the command refuses "one whose checks or inspection do not hold" (item 7).
- Changed by `## Rule changes`: `docs/running/the-run.md` *The run*; `docs/releasing/branch-and-release.md` *Cutting a release*; `docs/running/what-a-script-gates.md` *The checks*, the row of `agentic pr-merge`.
- Holding as they stand, because each states the work item's path, which H1 keeps: `lib/routing.py#parse`'s docstring on the `Merge` row; `tests/lib/test_routing.py`; `docs/running/the-review-and-parity-arms.md` *The declaration, and where the check went*, whose sentence that an absent `Merge` row leaves each merge to the person stays true, since H1 refuses an absent row among the release's declarations, and whose sentences on a change no work item owns state the trailer, which H1 does not change; `skills/implement/routing-question.md`, the paragraph opening **Neither answer is marked.** and the answer `direct` of question 1; `skills/implement/orchestration.md` *What the answer writes*, the **Merge** bullet of *Under agentic* and its table of combinations, whose row on a pull request without a cleared inspection names `direct` and no merge; `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, on a merge of the base after the verdict; `tests/behaviour/test_waiver_decided_at_start.py` (G6); `skills/code-review/scripts/chain_check.py`, `checks_release.py`, `run_path.py` and `pr_body.py`, whose sentences on no work item are about the pull request's check, the release the checks run from, the path drawing and the body; `skills/config/SKILL.md`, `templates/setup/config.md`, `lib/rerun_wait.py` and `tests/text/test_the_settings_have_a_front_door.py` on `Rerun wait`, which H1 reads as today; `tests/behaviour/test_release_hygiene.py` and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`; `tests/skills/test_agentic.py`, which maps the subcommand to its script; `docs/releasing/release-checklist.md`, whose box on the version move cites *Cutting a release* and states no merge; `skills/settle/SKILL.md` and `skills/settle/scripts/settle.py`, which list a version move among the commits that add no work item, which it still is; `docs/experiments/2026-12-10-iadd-against-vanilla/timeline.py`, a record of a dated measurement.

**G9. What the checks of the whole tree hold the commit to (executed and read).** `tests/behaviour/test_docs_line_wrap.py` holds `skills/code-review/gate-to-pull-request.md`, `skills/implement/routing-question.md`, `skills/implement/merge-order.md` and both READMEs to 88 columns (`LIMIT`), and it holds the two READMEs as a pair, one changed with the other (`README_PAIR`). `agentory/config.json` declares no `File length` key, so no file of the code is counted. Its `Document token ceiling` is 25000 for the policy root, which `agentic fold` reports and does not refuse. `skills/settle/scripts/fold_check.py#tokens` gives 19794 for `docs/running/what-a-script-gates.md`, 8759 for `docs/running/the-run.md` and 15526 for `docs/releasing/branch-and-release.md` at `ead72190` (executed). No policy document named here has a `.ko.md` edition (`ls docs/running docs/releasing`, executed).

**G10. `agentic` runs the scripts beside it (read).** `bin/agentic` resolves `skills/implement/scripts/agentic.py` relative to itself, and `agentic.py` maps `pr-merge` to `skills/code-review/scripts/pr_merge.py` in the same tree. A session's `agentic` is the installed plugin's, so H1 applies once a session runs a tree that holds this work (`frame/plan.md` *Operational impact*).

## Scope

In scope, numbered for `frame/plan.md` *Phases*:

1. **`agentic pr-merge` merges a pull request that carries no work item, under the reads of H1.** `skills/code-review/scripts/pr_merge.py` gains the reads, and its docstring states them beside reads 1 to 9: which reads stand for such a pull request, which take the place of reads 5 and 6, and why each is there. Its `argparse` description names such a pull request beside a cleared one. The new reads live in `pr_merge.py`, as `frame/plan.md` *Alternatives considered* decides.
2. **Cases hold each row of *User scenarios & acceptance*** in `tests/skills/test_pr_merge.py`, on a repository git builds and with `gh` answered as the file's `Hub` answers it today. The case `## Removes` names is narrowed there.
3. **The two other places in the code that say what the command reads.** `skills/implement/scripts/agentic.py`'s description of `pr-merge` names the version's pull request beside a cleared one. The comment above `MERGE` in `lib/routing.py` names the release's declarations beside the work item checked out.
4. **The person's grant names the version's pull request (H2).** `skills/implement/routing-question.md` *Question 3, the merge*, the description of answer 1.
5. **The orchestrator's step names the version's pull request.** `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **Where the work item's `routing.md` reads `Merge` `the orchestrator`**: where every work item the release branch brought delegated its merge, the orchestrator runs `agentic pr-merge <N>` for the pull request that moves the version alone, from a checkout of that pull request's branch, after `agentic pr-wait <N>` exits 0. At exit 1 or 2 it takes what the paragraph gives a refusal today.
6. **The version's pull request in the release's merge order.** `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in*: where no work item carries the move, the pull request that moves the version alone merges after every work item of the release, through `agentic pr-merge` where the reads of H1 hold, and by the person otherwise.
7. **The READMEs.** `README.md` and `README.ko.md`, the bullet **Nothing refuses a merge typed outside `agentic pr-merge`.**, say that for the version's pull request the command reads the checks and the release's delegation and no inspection. The two editions change together (G9).
8. **The policy sentences of `## Rule changes`**, written into `docs/` by the build.
9. **The changelog fragment** of the work item states the change, as every work item's does.

Out of scope:

- **A pull request no work item carries that is not the version move**, such as a change the orchestrator takes `direct` for. The bound of H1 refuses it where it changes more than one file or a file under the records root, and its merge stays the person's. A one-file change outside the records root passes the bound, and the rule of `docs/running/the-run.md` *The run*, which delegates the version's pull request alone, with the orchestrator's judgment of what the pull request is, keeps the command off it (`frame/plan.md` *Operational impact*). The issue's *Done when* names the version's pull request alone, and question 3's grant names nothing wider (H2).
- **The settle's pull request**, which moves the version where the release settles. It changes more than one file, so H1 refuses it and the person merges it, as today.
- **The version move riding in a work item's pull request**, and a work item made for the version move. `frame/plan.md` *Alternatives considered* rejects both.
- **The number the version moves to.** The `hygiene` workflow reads it at the release pull request into the default branch (`docs/releasing/branch-and-release.md` *Cutting a release*), which the person merges. H1 reads no version.
- **CI.** The `version-only` job and the checks of the version's pull request stay as they are (G4).
- **`skills/core/SKILL.md`.** The row *No pull request without a cleared inspection* is held by the inspection arm for a declared work item, and a pull request no work item carries stays outside it (G5).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The version's pull request, delegated | Given a checkout of a pull request's branch into a branch other than the default branch, at the pull request's head, where no `routing.md` names the branch, where GitHub lists one changed file outside the records root, and where each declaration the head carries and the merge base of the head and `origin/<default>` does not carry reads `Merge` `the orchestrator`, when every check on the head passed or was skipped, the base's tip is in the head, and the base did not move, then `agentic pr-merge <N>` merges it, squashed and pinned to the head, and exits 0 | A case of *Scope* item 2 |
| S2 A declaration of the release did not delegate | Given S1, when one or more of those declarations reads `Merge` `the person`, holds no `Merge` row, holds it twice or holds another value, then the command merges nothing, exits 1, and names each such declaration by its path with what its row reads, as read 5 names a work item's row today | A case of *Scope* item 2 |
| S3 The release brought no declaration | Given S1, when the head carries no declaration that the merge base does not carry, then the command merges nothing, exits 1, and says that no work item of the release delegated the merge | A case of *Scope* item 2 |
| S4 A declaration that will not parse | Given S1, when one of those declarations does not parse as a declaration at the head, then the command merges nothing, exits 1, and names its path as not read | A case of *Scope* item 2 |
| S5 More than one file | Given S1, when GitHub lists the pull request as changing no file or more than one, as a settle's pull request does, then the command merges nothing, exits 1, and names the count | A case of *Scope* item 2 |
| S6 A file under the records root | Given S1, when the one file the pull request changes lies under the records root, then the command merges nothing and exits 1, since that file could be a declaration the delegation read takes | A case of *Scope* item 2 |
| S7 The default branch cannot be read | Given S1, when `origin/<default>` names no commit in the checkout, or the head and it have no merge base, then the command exits 2, merges nothing, and says to fetch the default branch | A case of *Scope* item 2 |
| S8 The reads that stand for both kinds | Given a pull request no work item carries, when its base is the default branch, its head is not this checkout's HEAD, the records root is local, a check failed, the base's tip is not in the head, or the base moved while the checks were read, then the command refuses as it refuses a work item's pull request today, with the same lines | Cases of *Scope* item 2, the existing cases run on such a pull request where the build finds one fits |
| S9 Refusals named together | Given a pull request no work item carries, when reads 2 to 4 and the reads of H1 each refuse, then each refusal is named on its own line, and the checks are not waited on, as read 7 is not waited on today after an earlier refusal | A case of *Scope* item 2 |
| S10 A work item's pull request | Given a branch one `routing.md` names, then the command reads it as today: reads 5 and 6 on that work item, and none of the reads of H1. Two declarations naming the branch are refused as today | The existing cases of `tests/skills/test_pr_merge.py`, which stay |
| S11 Interruption and a later run | Given a refusal or an exit 2, then nothing is merged and no file is written, so the orchestrator runs the command again after it repairs the cause, and the second run reads everything again | The existing cases on a refusal, which assert no merge call |
| S12 The person's grant | Given the batch of a run, when the person reads question 3, then answer 1 says that it also delegates the merge of the pull request that moves the release's version alone, read on its checks and not on an inspection (H2) | A case reading `skills/implement/routing-question.md` in the tree |
| S13 The orchestrator's step | Given a release whose work items each read `Merge` `the orchestrator`, when the orchestrator opens the pull request that moves the version alone, then `skills/code-review/gate-to-pull-request.md` and `skills/implement/merge-order.md` tell it to merge that pull request through `agentic pr-merge` after every work item, and to leave it to the person where the command refuses | A case reading the two files in the tree; the later act of `frame/plan.md` *Phases* |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **`agentic pr-merge <N>` for a pull request no work item carries.** The command takes this path where read 4 holds and `lib/routing.py#own_declarations` names no declaration for the branch checked out. One declaration keeps reads 5 and 6, and two keep today's refusal. On this path the reads of H1 take the place of reads 5 and 6, and reads 1 to 4 and 7 to 9 are made as for a work item's pull request. The new reads are made where read 4 holds, beside reads 2 to 4, and each refusal among them is named; reads 7 to 9 follow only where none refused. **The bound:** GitHub lists the pull request as changing exactly one file, and that file's path lies outside the records root. **The delegation:** the declarations are the `routing.md` files of the root's work items that git carries at HEAD and that git does not carry at the merge base of HEAD and `origin/<default>`, `<default>` being the branch read 2 names. There is at least one, each parses as a declaration, and each one's `Merge` row reads `the orchestrator` in its one spelling, as `lib/routing.py` reads it. Each declaration that fails one of these is named by its path. **Exit codes:** 0 merged, 1 a read did not hold, 2 could not ask, each as the docstring gives them today. A `gh` answer that names no file list, an `origin/<default>` git cannot resolve and a missing merge base are exit 2. **Output:** the one line opening `agentic pr-merge: pull request #<N> at <sha>:` with the outcome, and indented lines below it, as today | The orchestrator, at the step of *Scope* item 5, which reads the exit code and names the lines in its report; the person, through the READMEs and the docstring; the policy sentences of `## Rule changes` |
| H2 | **Question 3's answer 1 grants the version's pull request.** Its description names, beside a work item's pull request cleared by the inspector, the pull request that moves the release's version alone and carries no work item. It says the session merges that pull request once every check on its head passed and every work item of the release answered this way, and that no inspector reads it. The `Label` and `Writes` cells stay as they are | The person, in the batch before the first edit; the orchestrator, which writes the `Merge` row from the answer as today |

## Rule changes

- change
  file: docs/running/the-run.md
  section: The run
  from: **A person may delegate at the outset the merge into the release branch,
    and the run then merges a work item's pull request only through
    `agentic pr-merge`, and only where the work item's `routing.md` reads
    `Merge` `the orchestrator` and no row of `frame/questions.md` waits on
    the person's look at the result (`skills/implement/orchestration.md`
    *Under agentic*).**
  to: **A person may delegate at the outset the merge into the release branch,
    and the run then merges a pull request into it only through
    `agentic pr-merge`: a work item's only where its `routing.md` reads
    `Merge` `the orchestrator` and no row of `frame/questions.md` waits on
    the person's look at the result (`skills/implement/orchestration.md`
    *Under agentic*). It merges the one that moves the release's version
    alone only where each work item the release brought reads so.**
- change
  file: docs/running/the-run.md
  section: The run
  from: The command reads the `Merge` row as git carries it at the
    pull request's head, and merges only where every check on that head
    passed or was skipped, where the work item's `inspection.md` reads
    `cleared` at that head, and where the base's tip is in that head; it
    squashes, pinned to the head it read, and deletes no branch.
  to: The command reads the `Merge` row as git carries it at the
    pull request's head, and merges only where every check on that head
    passed or was skipped, where the work item's `inspection.md` reads
    `cleared` at that head, and where the base's tip is in that head; it
    squashes, pinned to the head it read, and deletes no branch. The pull
    request that moves the version carries no work item, so no inspection
    and no `routing.md` of its own are read. In their place the command
    reads that the pull request changes one file, outside the records
    root, and that each `routing.md` that git carries at its head and not
    at the merge base of its head and the default branch reads `Merge`
    `the orchestrator`, with one such `routing.md` at least. Those are the
    work items the release brought, and the person's answer for them is
    the grant.
- change
  file: docs/releasing/branch-and-release.md
  section: Cutting a release
  from: The `release` ruleset takes no direct push and has no bypass
    actor, so the move is a pull request: the settle's, where the release
    settles, and otherwise one the orchestrator opens that moves the
    version alone, titled `chore:`, whose commit carries
    `IADD-Routing: no work item`.
  to: The `release` ruleset takes no direct push and has no bypass
    actor, so the move is a pull request: the settle's, where the release
    settles, and otherwise one the orchestrator opens that moves the
    version alone, titled `chore:`, whose commit carries
    `IADD-Routing: no work item`. Where each work item of the release reads
    `Merge` `the orchestrator`, the orchestrator merges that pull request
    through `agentic pr-merge`, which reads its base, its head and its
    checks, and otherwise the owner merges it (`docs/running/the-run.md`
    *The run*).
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the orchestrator, from a checkout of the work item's branch, where it would otherwise hand the pull request over
  to: the orchestrator, from a checkout of the work item's branch, or of the branch of the pull request that moves the release's version alone, where it would otherwise hand the pull request over
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the row in its one spelling; `inspection.md` through `chain_check.py#inspection`, against `origin/<base>`;
  to: the row in its one spelling; `inspection.md` through `chain_check.py#inspection`, against `origin/<base>`; where no `routing.md` names the branch checked out, in place of that row and of `inspection.md`, the files `gh pr view` lists for the pull request, and the `Merge` row, in its one spelling, of each `routing.md` under the records root that git carries at HEAD and not at the merge base of HEAD and `origin/<default>`;
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: where a `Merge` row is absent, reads `the person`, is written twice or holds another value, which it names as not read; a `gh` or `git` call that fails, a value `gh` does not name, a base git cannot resolve,
  to: where a `Merge` row is absent, reads `the person`, is written twice or holds another value, which it names as not read; for a pull request no `routing.md` names, where it changes no file, more than one, or one under the records root, and where no `routing.md` stands at HEAD that the merge base does not hold, or one of them does not parse or holds such a row; a `gh` or `git` call that fails, a value `gh` does not name, a base git cannot resolve, an `origin/<default>` git cannot resolve or a merge base it does not find,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: whether to merge the base in and run it again after a refusal, and which read to repair: the orchestrator,
  to: whether a pull request no `routing.md` names is the one that moves the version alone, whether to merge the base in and run it again after a refusal, and which read to repair: the orchestrator,

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The refusal of a branch no declaration names as a refusal of its own, `no routing.md names the branch checked out here, so no work item delegated the merge` | `skills/code-review/scripts/pr_merge.py#_delegation` | Such a branch now takes the reads of H1, and their refusals (S2 to S7) say why a merge was not delegated. The bound's refusal of more than one file opens with the same diagnosis, `no routing.md names the branch checked out here`, beside the count, so a work item's pull request read from a detached checkout or another branch still names the missing declaration. Two declarations naming the branch keep their refusal |
| The case that pins that refusal, narrowed | `tests/skills/test_pr_merge.py#Test_reads.test_refuses_a_branch_no_declaration_names` | It held that a pull request whose branch no declaration names is merged by nothing. After the change, the cases of S2 to S7 hold that such a pull request is merged by nothing wherever the bound or the release's delegation fails, the case of S1 holds where it is merged, and the cases of S10 hold that a branch one declaration names still takes reads 5 and 6 |

The work widens a gate, so `CONTRIBUTING.md` *What a change to a gate must carry* asks what it takes out. What it takes out is the orchestrator's merge with `gh pr merge` outside every read, which is no mechanism of the tree (G7). Nothing else can go: reads 1 to 4 and 7 to 9 are what H1 stands on, and read 5 and read 6 still hold every work item's pull request (S10).

Framed 2026-12-15 by framer, before the build.
