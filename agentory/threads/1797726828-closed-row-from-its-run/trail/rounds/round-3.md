# Review round 3: 1797726828-closed-row-from-its-run

```aicd
target: e0efc281f, fixes 8445198bf..e0efc281f
```

This is the verifying round after round 2's fix pass. Its range runs from
`8445198bf`, the commit that holds round 2's record, to `e0efc281f`: the
orchestrator's correction rows on H3 and on the sixth operation's `to`, with
the row of `docs/running/what-a-script-gates.md` (`e30cd12bc`, closed in
`00b1c92dd`); the fix pass's commits (`e94d03235`, `1911b992d`, `e9cde74be`,
`ea5301480`) and its close block (`d74ef5605`); and the orchestrator's
`e0efc281f`, which adds three refusals to that row and the run in another
repository's tree to *Scope* item 6. The range holds no merge. `<scratch>`
below is this round's scratch directory, and `<clone>` is `<scratch>/clone`,
a `git clone --no-local` of the repository checked out at `e0efc281f`, where
every run of this round took place.

Carried from earlier rounds, not established again: the coordinates of the
two seams round 1 broke, the call of `closings` in `gate_records.py#main` and
the `close-row` entry of `skills/implement/scripts/agentic.py#TOOLS`, and
round 2's confirmation of round-1#2 in `gate_records.py#Closings.record`. The
fix range changes neither file. Round 2's `evidence: executed` probes were
written again from its `## Probes` rows and run at this round's target. The
fix pass's `seen red` and `agentic mutate` claims were read as claims and not
run again.

On the tests the range adds. The members `ahead` and `merged` of the case
opening "test_refuses_a_run_from_a_clone_whose_head_or_tree_is_not_the_checkouts",
and the case "test_refuses_a_run_from_a_work_tree_of_another_repository",
each reach the one branch `elif commit is not None and there != commit:`
(`close_row.py:391`) with a HEAD other than the checkout's. Since the
correction on H3 took out the test of which repository a tree belongs to,
no break of the present code tells `merged` from `ahead`. Each holds a case
named in the correction row's grounds (`frame/plan.md:149`), and a member of
a case that stood before the range is not read here as a new test, so this
round opens no finding on it.

## Findings

### 1. A run in another repository's tree is refused with a repair that repository cannot take, and the text that gives the run to the hand does not say which commit its cell names

```aicd
severity: should
kind: handover mismatch
location: `skills/implement/scripts/close_row.py:391-398`, `tests/skills/test_close_row.py`, `skills/implement/before-the-preflight.md:76-80`, `agentory/threads/1797726828-closed-row-from-its-run/changelog.md:9`
evidence: executed `bin/test tests/skills/test_tmp_round3.py -q -p no:xdist -s` in `<clone>`, the case `test_tmp_hand_written_ran_in_another_repository`; executed `git grep -n -F "another repository's" -- .` and `git grep -n -F "or run from the work item's checkout" -- .` in `<clone>`; read `skills/implement/scripts/close_row.py:391-398`, `skills/implement/before-the-preflight.md:76-80`, `skills/implement/SKILL.md:140-145`, `skills/implement/SKILL.md:729-731`, `skills/verify/scripts/gate_records.py:456-482`, `agentory/threads/1797726828-closed-row-from-its-run/frame/design.md:278`, `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md:47`
regression: round-2#1
recurs: round-2#1
```

Why it matters: the unit is the refusal of `close_row.py#refusals_before`
for another git work tree (`close_row.py:391-398`, `e94d03235`), and the
sentence of `skills/implement/before-the-preflight.md` that gives a run in
another repository's tree to the hand (`before-the-preflight.md:76-80`,
`ea5301480`). H3 as corrected says the command "does not ask which
repository that tree belongs to, and a run taken in another repository's
tree is closed by hand" (`frame/design.md:278`). The fix widened the branch
from a clone of the work item's repository to any work tree. It kept round
1's repair text, which was written for a clone: "check out `<commit>`
there, or run from the work item's checkout". The defect came from that
widening. Neither repair fits another repository: its tree cannot check out
a commit it does not hold, and a run from the work item's checkout is no
longer the run the row asks about. The line does not name the hand, so the
orchestrator meets H3's route only if it already knows it.

The hand then has no single reading of the commit to write.
`before-the-preflight.md:76-80` gives `ran` "for a run ... taken in another
repository's tree, whose command and commit a command read". The commit
that a command reads in that tree is the other repository's HEAD. The
records arm refuses that commit. The probe wrote
`` ran `bin/agentic gate` at `<the other repository's HEAD>` `` into a memo
and read it through `gate_records.py#closings`. The arm returned "git reads
`7fa7b66…` as no commit of this repository, where the opening names a commit
of the work item's branch, which HEAD is or descends from" (executed,
`## Probes`). The same cell at the checkout's HEAD passed. The frame's answer
is A8 (`frame/plan.md:47`, `chosen`): such a run "names the commit of the
work item's branch that stood when it ran, and the cell's own words say what
was built". No shipped text carries that answer. `skills/implement/SKILL.md:140-145`
asks that the commit be read with `git merge-base --is-ancestor` in a
checkout of the branch, and the form (`SKILL.md:729-731`) names "the commit
of the work item's branch whose tree the run read". An orchestrator that
reads either sentence for a run in another repository's tree first writes
that repository's HEAD, and learns the branch's commit from the preflight's
refusal.

The two searches printed `before-the-preflight.md:78`,
`changelog.md:9`, `frame/design.md:196`, `frame/design.md:278` and the
correction rows at `frame/plan.md:149` and `frame/plan.md:151` for the hand,
and only round 1's record for the repair text, which `close_row.py:396-397`
states with a line break between its words. They are searches on words, so
they are a sample. *Scope* item 6 and H3 need no correction: read with A8,
they say what the snippet below says. The snippet covers the code, its case
and `before-the-preflight.md`. The fix pass owes `changelog.md:9` the same
clause. The form's sentence at `SKILL.md:729-731` is left as it stands: A8
reads it as the branch's commit that stood when the run was taken, and the
fix pass says whether it adds a clause there or why none is owed.

```python
# skills/implement/scripts/close_row.py, refusals_before, in place of lines 391-398.
        elif commit is not None and there != commit:
            refusals.append(
                "the working directory stands in another git work tree, "
                f"whose HEAD names `{there}` while the work item's HEAD names "
                f"`{commit}`, so the cell would name a commit whose tree the "
                f"run did not read: check out `{commit}` there, or run from "
                "the work item's checkout; a run that has to stand in another "
                "repository's tree is closed by hand, as "
                "`skills/implement/before-the-preflight.md` *Orchestrator: the "
                "runs on the real path* states"
            )

# tests/skills/test_close_row.py, test_refuses_a_run_from_a_work_tree_of_another_repository,
# after its last assertion (contract rule 14 pins the new words):
        assert "repository's tree is closed by hand" in err
```

```markdown
<!-- skills/implement/before-the-preflight.md, in place of the sentence at lines 76-80 -->
`recorded in`, on a record of the work item that holds what closed the
item, and `ran` for a run taken before, too costly to take again, or taken
in another repository's tree, whose command and commit a command read, as
`skills/implement/SKILL.md` *A record names a commit, a pull request or a
workflow's run only after a command read it* states. For a run in another
repository's tree, the commit is the one HEAD named in the work item's
checkout when the run was taken, and never that repository's own HEAD,
which the records arm refuses as no commit of the branch; the words after
the colon name that repository and what the run was built from.
```

Precondition: none at an operating-system boundary. The line stays one
stderr line, and the case that pins it runs on every platform the suite runs
on. The cases of `tests/text` that read `before-the-preflight.md` for S14 cite
the home and pin no sentence of this paragraph's last clause (read,
`frame/design.md` S14); the fix pass runs them over the edited file.

```aicd
verdict: fixed 4930d9504
answer: The orchestrator took the round's paste-ready message and its pin (`agentic red --from 85e23d1b9` with the case `test_refuses_a_run_from_a_work_tree_of_another_repository`: red), and wrote the commit a hand-written `ran` names for a run in another repository's tree, the branch's commit that stood when it ran as `frame/plan.md` A8 has it, into `skills/implement/before-the-preflight.md` and the changelog fragment. The form's home, `skills/implement/SKILL.md` *The second cell of a closed row names exactly what closed the item*, keeps its sentence: it names the branch's commit whose tree the run read, and before-the-preflight states the one case where the run read another tree. The nit's missing refusal is added to the sixth operation's `to` and the checks row, with a correction row.
```

## Confirmations

```aicd
confirms: round-2#1
```
What holds: a run from another git work tree is refused before the run
where its HEAD is not the checkout's, names no commit, holds a change or
gives no status, and after the run where its HEAD moved or names no commit
(`close_row.py:379-407`, `close_row.py:514-530`). Round 2's three executed
probes, written again, exit 1 with the memo unchanged: a clone with a commit
of its own, a clone holding a merge, and a run that commits in the clone it
starts in, whose line names the clone's two commits (executed, `## Probes`).
The close replaced a mechanism and lists what the replaced lines handled,
with the case that holds each kept item (read against
`git diff 8445198bf e0efc281f -- skills/implement/scripts/close_row.py`).
Its one surviving mutant, `elif there != commit:`, fails the case opening
"test_refuses_a_repository_whose_head_names_no_commit_from_another_tree_once",
which asserts one stderr line where the mutant adds a second (read,
`tests/skills/test_close_row.py:600-620`). Each case the `answer:` names for
a path into or out of `refusals_before` and the after-run read of `main`
stands in `tests/skills/test_close_row.py` (executed, a `grep -c` of each
name). The repair text that the same fix kept is finding 1, which is why
this round names round-2#1 by two lines.

```aicd
confirms: round-2#2
```
What holds: the `agentic close-row` row of
`docs/running/what-a-script-gates.md:124` now names the HEAD before and after
the run and the status of another git work tree the run starts in, and
lists the refusals of S9, S10 and H3. The sixth operation's `to`
(`frame/design.md:311`) is the same line as the document's row (executed, a
compare of the two lines). Round 2's two searches, run again, print only
those two lines and round 2's record (executed).

What matched: whether the change still does what the issue asks. The fix
range narrows only when `agentic close-row` writes a row: the cell still
names the command as it ran and the commit read, and a run the command now
refuses goes to the hand, which the records arm reads as before
(`gate_records.py:456-482`, read). Finding 1 is about the route to the hand,
not about what the command writes.

What matched: whether what worked before still works. The new branch runs
only where `git rev-parse --show-toplevel` from the working directory names
another top than the checkout's (`close_row.py:380-381`), as at round 2. A
linked worktree of the checkout's repository at its HEAD, made with
`git worktree add` under `--scratch`, closes its row with the cell
`, in <scratch>/wt` (executed, `## Probes`).

What matched: whether the tests protect the change. Each new branch of the
range has a case that reaches it and no other case reaches: the other
tree's unborn HEAD, its status not given, its HEAD moved and taken away
after the run, the checkout's status not given, and the guard on a checkout
HEAD that names no commit (read, `tests/skills/test_close_row.py:322-427`
and `600-620`). The range narrows one behaviour a case held: a run in
another repository's tree, and one whose HEAD names no commit, which were
let through. The two cases that held it are turned into refusals, and the
fix pass's `seen red` claim, `agentic red --from 00b1c92dd` with 6 failed,
was read as a claim; at `00b1c92dd` both cases' new assertions of exit 1
meet an exit of 0 (read). The range splits no module.

## Nits

| What differs | Location |
|---|---|
| The correction row says the `agentic close-row` row "lists every refusal the command makes". It leaves out a work item that no repository holds, refused at exit 1 with "git names no repository holding the work item" (`close_row.py:350-356`, case "test_refuses_a_work_item_in_no_repository"). `docs/running/what-a-script-gates.md:124` leaves it out too. The refusal prints its own cause, so no reader of the row acts wrongly on the gap | `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md:151` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit. The memo labels them for the broad run, and that label is honest | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the orchestrator, by the broad run |
| The range's cases of `Test_main` on Linux and Windows, whose compare of two tops through `os.path.realpath` turns on how each platform spells a path; the memo's third row names that compare | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml`, read by `agentic pr-wait` |
| The issue's second *Done when* item, the count in the pull request body; *Operational impact* holds it, and the body's first part is written after the verdict | `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md` *Operational impact* | the orchestrator, then the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round3.py -q -p no:xdist -s` in `<clone>`, the runner's first call there, which built the clone's virtual environment; five probes, the first three round 2's executed probes written again | 5 passed. A clone with a commit of its own and a clone holding a merge each exited 1 with "the working directory stands in another git work tree, whose HEAD names … while the work item's HEAD names …", the command not run and the memo unchanged. A run of `git commit --allow-empty` from a clone at the checkout's HEAD exited 1 naming the clone's two commits. A linked worktree at the checkout's HEAD exited 0, the command run once, the cell ending `, in <scratch>/wt`. A closed row `` ran `bin/agentic gate` at `<another repository's HEAD>` `` read through `gate_records.py#closings` gave "git reads `7fa7b66…` as no commit of this repository", and the same row at the checkout's HEAD gave no line |
| `git grep -n -F "of the work item's checkout, and the commit HEAD names before and after the run" -- .` and `git grep -n -F "a tree not clean outside the work item's directory" -- .` in `<clone>`, round 2's searches | each printed `frame/design.md:311`, `docs/running/what-a-script-gates.md:124` and round 2's record |
| A compare in `<clone>` of `frame/design.md:311`, its `to: ` taken off, with `docs/running/what-a-script-gates.md:124` | the same line |
| `git grep -n -F "another repository's" -- .` and `git grep -n -F "or run from the work item's checkout" -- .` in `<clone>` | the first printed `before-the-preflight.md:78`, `changelog.md:9`, `frame/design.md:196` and `:278`, `frame/plan.md:149` and `:151`, a docstring of the test file, and lines of other work items and of the pact about other facts; the second printed round 1's record alone |
