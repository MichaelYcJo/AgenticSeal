# Design: a later part of a work item keeps the rounds its base already holds (#2145)

The tree as read at `7d05d32ad`.

## Scope

A *part* is one pull request of a work item that merges in more than one. An *earlier part* has merged into the base. A *later part* is a branch that holds a commit of the base in which the earlier part's records stand, with the records in the same directory and the later branch named in `routing.md`.

In:

1. **A module of its own, `lib/earlier_part.py`,** reads what the base already holds of an earlier part's records: H1, and the judgments H2 and H3 make on it. Its test file is `tests/lib/test_earlier_part.py`, as `CONTRIBUTING.md` *The test layout* asks.
2. **The chain check takes a later part** (H2; S1 to S10): `skills/code-review/scripts/chain_check.py`, in its records arm.
3. **The records arm of `agentic gate` takes the memo's closed rows of an earlier part** (H3; S11, S12): `skills/verify/scripts/gate_records.py`. It refuses the same later part for the same cause, so the preflight would stop a branch that the chain check takes.
4. **The method says how a later part goes on** (H4; S13): a new file, `skills/implement/merged-in-parts.md`, and the sentence of `skills/implement/orchestration.md` that sends the orchestrator to it.
5. **The core's row *No review without a build*** says what the check now takes (H5).
6. **The policy documents** of `## Rule changes`, and the statements of R1 and R2.

Out:

- **A join of the earlier branch's commits, made by a command of the plugin.** `frame/grounding.md` *Alternatives dropped* gives the reason. A branch that holds the commits, by a join or a merge commit, is judged as today (S4).
- **The gate run and the inspection of an earlier part.** Neither stands for a later part, whose tree is another. The arms that read them ask for new ones, as today, and `agents/inspector.md` already audits as a first run where the newest block names a commit HEAD does not descend from.
- **`agentic close-row` and `agentic status-cell`.** Each writes a row or a cell about a commit of the branch it runs on, so each keeps asking that HEAD descends from it.
- **An issue's parts routed as separate work items** (`skills/implement/agentic-route.md` *Under agentic*). Each part has records of its own there, and nothing is refused.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "a work item merges in two pull requests and the first is squashed into the base" | `agentic path` on a later part that has no inspection of its own yet | It refuses nothing. It draws the steps that have a record and, after the earlier part's `cleared` inspection, no round, gate or inspection to come. One line on stderr says that the inspection names a commit HEAD does not descend from. Once the later part has its own round, gate run and inspection, the drawing is whole. | The chain check, which the preflight runs, says what is owed, and the file of *Scope* item 4 sends the orchestrator there. The command is handed no base: it takes the one `lib/merged_base.py` gives, which in a repository whose base holds merge commits can be older than the earlier part's merge. A right answer needs another way to find the base, which is a change of its own. |
| the same words | The work item's directory was moved or renamed between the two parts | Each `fixed` close of the earlier part is refused, as today. | The check reads the record at the same path. A record under another path is no evidence that the base holds this one, and no procedure of the plugin renames a work item's directory. |

## User scenarios & acceptance *(mandatory)*

Unless a row says otherwise, the earlier part closed a finding `fixed` by a commit of its own branch, a later round confirmed it, and the earlier branch merged by a squash.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a squash | Given a later part with a round, a gate run and a `cleared` inspection of its own, when the chain check judges it as a ready pull request, then it refuses nothing and exits 0 | a case that runs the check as CI does, over a history git built |
| S2 the commits are gone | Given S1 in a clone that holds none of the earlier branch's commits, as CI's runner does once that branch is deleted, then the answer is the same | a case that clones the later branch alone |
| S3 a rebase | Given S1 with the earlier part merged by a rebase, so that each of its commits stands on the base under another id, then the answer is the same | a case as S1's |
| S4 the commits are on the branch | Given a later part whose HEAD descends from the earlier commits, then the check judges as today, and a `fixed` commit still has to touch a path its `location:` names | the cases that stand, and one over a join |
| S5 a close the base does not hold | Given a later part that changes the commit or a `location:` of a close the base holds, or that closes by a commit off the branch a finding the base holds open, `rejected` or `deferred`, then that close is refused | a case for each |
| S6 a record the branch does not share with its base | Given a record that the base's tip holds and no commit shared by HEAD and the base does, or a base from which the earlier part was taken out, then each such close, and the last record's `target:`, is refused | a case for each |
| S7 a record that does not read | Given a record at the shared commit that the reader refuses a line of, then it holds no close and no `target:` | a case |
| S8 no round of its own, and not small | Given a later part whose own commits change code outside the records, are not small by count, and have no round, then the last record is refused as behind HEAD, in the words that a verifying round is owed, with the count of the later part's own commits alone | a case whose base also gained another commit |
| S9 no round of its own, and small | Given S8 with commits small by count, then no round is owed, and each `fixed` finding of the last record owes a `confirms:` line in the newest verdict block, but for one whose every `location:` path stands in the work item's records. Given commits that touch the records alone, then the same | a case for each |
| S10 several rounds, a third part | Given a later part with two rounds of its own, or a third part after two that merged, then the first round of each part has to name each `fixed` and `rejected` finding of the round before it, and the earlier closes stand as in S1 | a case for each |
| S11 a closed row of the memo | Given an earlier part's `gaps.md` with a row closed `` ran `<command>` at `<commit>` `` by a commit of its own branch, when the records arm of `agentic gate` reads the later part, then it does not refuse the row, in a clone that lacks the commit too | cases of the arm run as a command, after a squash and after a rebase |
| S12 a closed row the base does not hold | Given S11 where the later part changed the row's `item:` or `closure:` value, added the row itself, or closed a row the base holds open, by a commit off the branch, then the row is refused in today's words | a case for each |
| S13 the method | Given an orchestrator that cuts the branch of a later part, when it follows `skills/implement/orchestration.md`, then it is sent to the file that states H4 | a case that reads both files in the tree |
| S14 several shared commits | Given HEAD and the base with more than one newest shared commit, of which one holds the record, then S1 holds | a case over such a history |
| S15 git gives no answer | Given a `git merge-base` or a `git cat-file` of the new reading that exits non-zero, then nothing is held, and the close is refused as today. Given a git that does not start or does not finish, then the run ends as `lib/gitcmd.py#Failed` ends it today, at exit 2 in the chain check and 1 in the records arm | a case for each |
| S16 an older build | Given a workflow whose check is of a release before this work, then a later part is refused as today. No record changes its form, so each build reads every record | nothing to run: no form changes |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `lib/earlier_part.py#texts(root, base, path)` gives `[(commit, text)]`: for each commit that `git merge-base --all HEAD <base>` prints, in git's order, that holds a file at `path`, the commit's id and the file's text. `path` is from the repository's top, joined with `/`. The list is empty where git prints no commit, a command exits non-zero or no such commit holds the file. A git that gives no answer raises `lib/gitcmd.py#Failed`. A *shared commit* below is one of these commits: HEAD descends from it and the base holds it. | phase 2, whose reading of the memo calls it |
| H2 | The chain check's rule. **A held close**: HEAD does not descend from the commit of a `fixed` close, and a shared commit holds, at the same path, a record that the check's reader refuses nothing in, whose finding of the same number is `fixed` by the same commit, written the same, with the same paths in the same order on the finding's `location:` and on its close's. A held close is not refused, and what its commit changed is not read, so every clone gives one answer. In the last record it is a fix of the records alone where every one of those paths lies in the work item's directory. **A held last round**: HEAD does not descend from the last record's `target:` commit, and a shared commit holds, at the same path, a record the reader refuses nothing in that names the same commit, written the same. The commits after the last round are then read from that shared commit, the first in git's order where several hold it, by every reading of the records arm that starts at the `target:`: what follows it, the merges after it and the count of a small change. In every other case the arm judges as today. | the pull request check in this and each connected repository; the preflight; the later part's orchestrator |
| H3 | The records arm's rule. A closed row whose `closure:` opens `` ran `<command>` at `<commit>` ``, and whose commit does not resolve as one HEAD is or descends from, is not refused where a shared commit holds the work item's `gaps.md` with a closed row of the same `item:` value and the same `closure:` value, read by the memo's own reader. A row git gave no answer on is named as not read, as today. | `agentic gate`; the later part's orchestrator |
| H4 | What `skills/implement/merged-in-parts.md` states, in the section *What the file of a later part states* below. | the orchestrator that cuts a later part's branch |
| H5 | In the table of `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the last cell of the row *No review without a build* ends: "and HEAD descends from the last record's commit and from every `fixed` commit, or the base already holds the same record of it, as after an earlier part of the work item merged by a squash or a rebase". | every party |

### What the file of a later part states

The file opens by naming its reader and the step: the orchestrator, where a work item one of whose pull requests has merged goes on in another, before the first commit of the later branch. It then states each of these:

1. The later branch is cut from the base after the earlier part merged, keeps the work item's directory, and names itself in the `Branch` row of `routing.md`. Where the later branch was cut before that merge, the orchestrator merges the base into it first. An earlier part that merged by a merge commit leaves its commits on the later branch, so the check judges as on one branch, and only items 1, 4 and 6 apply.
2. The earlier rounds' closes stand by the record the base holds, as `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* states. The earlier branch may be deleted, and no commit of it is joined to the later one.
3. The later part leaves each round record and each closed row of `gaps.md` that the base holds as it merged. A change to a close's commit or `location:`, or to a closed row's `item:` or `closure:`, makes it a close the base does not hold. An earlier close that turns out not to hold is answered by a new finding of a new round.
4. What the later part owes is what commits after a last round owe on one branch, over the later part's own commits:
   - with no round of its own, nothing more where the commits touch the work item's records alone or are small by count, except that the inspector confirms each `fixed` finding of the last record that is not a fix of the records alone, on `confirms:` lines of the later part's own verdict block; and a round where they are more than that, or where the later branch holds a merge of the base whose resolution changed a path outside the work item's records or cannot be read, whatever the count;
   - with one round or several, the numbers go on from the last record. The first is a finding round over the later part's own commits, and names each `fixed` or `rejected` finding of the record before it on a `confirms:`, a `reopens:` or a `regression:` line. The rounds end as on one branch.
5. The spawn prompt of the first round, and of the inspector, says that git may hold no commit an earlier close names, so such a fix is read in the tree at HEAD, and that git may not hold the commit of the last earlier record's `target:`, in whose place a diff starts at a shared commit that holds the record.
6. The later part takes a gate run, or the check `Test runner` names, and an inspection of its own.
7. Until the later part has its own inspection, `agentic path` draws no step to come, so what is owed is read from the chain check that the preflight runs.

`skills/implement/orchestration.md` *What the answer writes* names the file in a paragraph of its own, directly after the one opening **A work item that commits in more than one repository**.

## Rule changes

| Rule | Document |
|---|---|
| A `fixed` commit, and the last record's `target:`, that HEAD does not descend from stand where a commit HEAD shares with the base holds the same record of them, as H2 gives it, since the pull request that brought the record there was judged on it; every other one is refused, and the base's tip is not read | `docs/checks/the-pull-request-check.md`, the heading *What the check reads at the pull request*, a paragraph of its own after the one opening **The last record is at HEAD**; the two paragraphs R1 names there cite it |
| After a squash or a rebase, the check reads the record the base holds in place of the commit a round record names | `docs/forms/the-round-record.md`, the heading *The round record*, the paragraph opening **`target:` names a commit** |
| The branch a work item squashed from can be deleted also where the work item goes on in a later pull request | `docs/releasing/branch-and-release.md`, the heading *Work accumulates on a release branch*, the two places R1 names |
| A closed row of the memo whose run is at a commit of an earlier part stands where the base holds the same row, as H3 gives it | `docs/running/the-broad-gate.md`, the heading *What the gate runs*, the paragraph R2 names |
| What the two checks read of the commits HEAD shares with the base | `docs/running/what-a-script-gates.md`, the heading *The checks*, the rows of `skills/code-review/scripts/chain_check.py` and `skills/verify/scripts/gate_records.py` |

## Statements of a rewritten fact

### R1 A `fixed` commit and the last `target:` have to be on the branch

*Scope* items 2, 5 and 6 change it.

```
git grep -n -e 'descends from' -e 'does not descend' -e 'only while the branch' -e 'only as HEAD or an ancestor' -e 'fixed. commit is on the branch' -- skills docs agents templates lib tests CONTRIBUTING.md ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, "It fails, too, while a finding has no close block; for a `fixed` naming a commit HEAD does not descend from" | rewritten |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, "The last record is at HEAD, or only the work item's own records follow it" (found by reading) | rewritten |
| `docs/forms/the-round-record.md` *The round record*, "A squash orphans the commit after the merge" | rewritten |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, the paragraph opening "The `target:` line in every `round-N.md` names a commit" | rewritten |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, the item opening "A squashed feature branch can be deleted once its pull request merged" | rewritten |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, "every record carries one `target:` line" | rewritten |
| `skills/code-review/scripts/chain_check.py`, the module docstring, "finding has a close block; a `fixed` commit is on the branch" | rewritten |
| `skills/code-review/scripts/chain_check.py`, the docstring opening "[(path, line, problem)] for one finding's verdict" | rewritten |
| `skills/code-review/scripts/chain_check.py`, the message "HEAD does not descend from": its closing words, "a `fixed` names a commit on this branch" | rewritten: the words before them stay |
| `skills/code-review/scripts/chain_check.py`, the docstring opening "[(path, line, problem)] for a work item declared through the review" | rewritten |
| `skills/code-review/scripts/chain_check.py`, the comment "target is one HEAD descends from and git answered the reading" | rewritten |
| `skills/code-review/scripts/chain_check.py`, the docstring line "`("off", sha, "")` for one HEAD does not descend from" and the sentence "which HEAD does not descend from" | stands: it says what the reading of one commit answers, and the caller now hands it the shared commit |
| `tests/skills/test_chain_check.py`, the lines the search prints | stands: each reads a commit that no shared commit's record holds, and is refused as before |
| `agents/inspector.md`, "block whose `target:` names a commit HEAD does not descend from"; `docs/forms/the-inspection.md` *The three states*, "a commit HEAD does not descend from"; `tests/behaviour/test_the_inspector_inspects.py`; `tests/skills/test_pr_body.py` | stands: each is about the inspection, which *Scope* leaves out |
| `docs/running/what-a-script-gates.md` *The checks*, the rows of `agentic status-cell` and `agentic close-row`; `skills/implement/scripts/status_cell.py`; `skills/implement/scripts/close_row.py`; `tests/skills/test_status_cell.py`; `tests/skills/test_close_row.py` | stands: *Scope* leaves the two commands as they are |
| `skills/implement/scripts/agentic.py`, "`os.walk` does not descend into a linked"; `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, "either the listing does not descend" | stands: about directories |

The lines the search printed of `docs/running/the-broad-gate.md`, `skills/verify/scripts/gate_records.py` and `tests/skills/test_gate_records.py` are R2's.

### R2 A closed row's run is at a commit HEAD is or descends from

*Scope* item 3 changes it.

```
git grep -n -e 'descends from' -e 'does not descend' -e 'lib/closed_row.py' -- docs/running skills/implement/SKILL.md skills/verify templates tests/skills/test_gate_records.py
```

| Statement | The build |
|---|---|
| `docs/running/the-broad-gate.md` *What the gate runs*, "`` ran `<command>` at `<commit>` `` resolves where git reads" | rewritten |
| `docs/running/what-a-script-gates.md` *The checks*, the row of `skills/verify/scripts/gate_records.py` | rewritten |
| `docs/running/what-a-script-gates.md` *The checks*, the rows of `agentic status-cell` and `agentic close-row` | stands: as R1 gives them |
| `skills/verify/scripts/gate_records.py`, the module docstring, "than one, or as a commit HEAD does not descend from" | rewritten |
| `skills/verify/scripts/gate_records.py`, the docstring opening "`[(path, line, sentence)]` for the `closure:` value" | rewritten |
| `skills/verify/scripts/gate_records.py`, "a commit of the work item's branch, which HEAD is or descends from", "HEAD does not descend from", and the docstring "commit that HEAD is or descends from" | stands: each words the refusal or the reading of one commit, which `agentic close-row` takes too |
| `skills/verify/scripts/gate_records.py`, `"closed": "lib/closed_row.py"` | stands: the reader is the same |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, "`closure:` value of each closed row through `lib/closed_row.py`, refusing" | stands: it cites the list of `docs/running/the-broad-gate.md` *What the gate runs*, which is rewritten |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, "`lib/closed_row.py`, as that paragraph states" | stands: it cites the paragraph |
| `templates/setup/config.md`, "which `lib/closed_row.py` reads" | stands: about the opening's language |
| `tests/skills/test_gate_records.py`, the lines the search prints | stands: each commit is one no shared commit's memo holds |

## Removes

- nothing
  why: the work adds a reading to two checks that stand. The rule that a commit has to be on the branch still refuses every close the base does not hold, and it is what catches a close by a commit nobody can open. No older reading does what the new one does.

Framed 2026-12-25 by framer, before the build.
