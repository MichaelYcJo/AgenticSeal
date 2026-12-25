# Grounding: a later part of a work item keeps the rounds its base already holds (#2145)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | "No review without a build" protects that a round reads a committed tree. D1 and D2 keep it: a close stands only by a record that a commit HEAD descends from and the base holds. "No fix that no round reads" gives D4. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate on a fact it reads exactly, so H2 and H3 compare values and read no subject line, committer or patch. Nothing is stored beside the tree to say what merged. |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | "An item is judged at the pull request that carries it" is the premise of D1: the base's record was judged where it merged. |
| `docs/forms/the-round-record.md` *The round record* | Every finding a record closes `fixed` or `rejected` is named by the next record, whichever part that record is of (S10). |

## Facts

- F1. What produces the symptom: the records arm of `skills/code-review/scripts/chain_check.py` asks of each `fixed` commit in every record, and of the last record's `target:`, whether HEAD descends from it. A squash and a rebase put none of those commits on the base. The issue asks to change this producer.
- F2. The refusal on a later part, on a repository a script built: a squashed first part and, apart from it, a rebased one, each followed by a second branch. `executed`: `python3 skills/code-review/scripts/chain_check.py --root <scratch repository> --baseline main --inspecting` refused the `fixed` close and the last `target:` alike after the squash and after the rebase. With a round, a gate run and an inspection of the second part's own, it refused the `fixed` close still, at exit 1.
- F3. The records arm of `agentic gate` refuses the same later part. `executed`: `python3 skills/verify/scripts/gate_records.py --root <scratch repository> --base main` refused the first part's closed row with "HEAD does not descend from" after the squash and after the rebase, and with "as no commit of this repository" in a clone of the second branch alone.
- F4. A prototype of H2 answers as S1 to S3, S5, S6, S8 and S9 state. `executed` in a scratch clone with the arm changed. The later part with its own round, gate run and inspection exits 0. So does it in a clone that lacks the first part's commits, and there with the body that `agentic pr-body` composed in the full clone. An edited `location:` and a record copied from a base tip the branch does not hold are refused. 60 lines with no round say that a verifying round is owed, and two lines owe none.
- F5. The prototype on the case the issue reports, `MichaelYcJo/owlery` pull request 1818 at the commit `ade081461`, against the base `9ba280f65`. `executed` in a scratch clone: the tree's check refused eight `fixed` closes of rounds 1 and 2, and the prototype refused none of the eight. What it still named was owed there: the open finding of round 3, and what the inspection had yet to write.
- F6. With more than one shared commit, `git merge-base HEAD <base>` names one, which can be the one that lacks the record. `executed` on a scratch history: it named the commit without the record, `git merge-base --all` listed both, and the prototype over the list refused nothing.
- F7. `agentic path` refuses nothing on a later part and draws no step to come after the earlier part's `cleared` inspection. `executed` on the repository of F2. It takes its base from `lib/merged_base.py`, the second parent of the newest merge on HEAD's first-parent line. In this repository that line holds merges older than the branch (`git rev-list --merges --first-parent HEAD`, `executed`).
- F8. The other readers of the records do not refuse a later part. `skills/verify/scripts/gate_records.py` compares no `Status` cell with git. `skills/code-review/scripts/chain_check.py` reads a gate run or an inspection off HEAD's history as one to take again. `skills/code-review/scripts/run_path.py` asks the records arm, so it takes H2 with it. `lib/small_change.py` counts from the commit it is handed, against the base, so it needs no change.
- F9. The core's hook output stands at 9,722 characters of the 10,000 that `tests/lib/test_core.py` holds it to, read with that case's own reading (`executed`). With H5's words it stands at 9,845 (`executed` the same way).
- F10. `chain_check.py` takes `--baseline` and `gate_records.py` takes `--base`, so both hold the base that H1 needs.
- F11. A new file cut for the step that opens it is named in two lists: `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, of the files whose change owes a `### Process changes` table, and `tests/behaviour/test_docs_line_wrap.py`, of the files whose lines it holds to a width.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| A command joins the earlier branch's head to its squash | The earlier branch is deleted, or stands on another machine; and the later pull request lists every commit of the earlier part | what refuses the later part stays, and each run pays for a commit whose one purpose is to satisfy the check |
| Read the record at the base's tip | The base gained the record after the branch left it, so the branch holds neither the fix nor a commit that holds it | the check would take a fix that the pull request's head does not contain |
| Take every `fixed` commit that git cannot find, or of a record older than the branch | A close edited on the later branch passes by a commit nobody can open | the branch's own word would settle it |
| Find the squash by its committer and subject, as `carried_by` does, or match commits by `git patch-id` | A rebase leaves no such subject, a person's squash has another committer, and a squash of several commits matches no patch | the record at the shared commit answers for a squash and a rebase alike, and is compared exactly |
| Ask that the whole record equals the base's | A later part closes a finding the earlier part deferred, and every other close of that record is refused | the finding is what a commit answers for |
| Take the one commit `git merge-base` prints | F6 | a list of the shared commits costs the same command |
| Merge several shared commits into one tree, as Owlery's `shared_state.py` does | It writes objects into the repository and needs `git merge-tree --write-tree`, newer than `lib/gitcmd.py#OLDEST` | each shared commit is held by HEAD and by the base, so a record at any one of them is evidence enough |
| A held close of the last record owes nothing in a later part with no round | The part's own small commits change the same place, and nobody reads the fix again | one branch's rule already says who reads it, and one `confirms:` line is its cost |
| Every later part owes a round | A part that changes the records alone, or one line, pays for a round | the count of a small change answers it, as on one branch |
| The reading inside `chain_check.py` | The records arm of the gate needs the same reading, and the file answers for another subject | a subject of its own takes a module, and two callers read it |
| Leave the memo's closed rows out | F3: the preflight refuses the later part | the issue's harm would stay one step earlier |
| The method in `skills/implement/merge-order.md` | A run that starts any work item of a shared release reads a procedure that few of them need | a file is cut by the step that opens it |
