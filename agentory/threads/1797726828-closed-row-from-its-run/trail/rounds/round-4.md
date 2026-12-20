# Review round 4: 1797726828-closed-row-from-its-run

```aicd
target: 93957fc89, fixes 85e23d1b9..93957fc89
```

This is the verifying round after round 3. Its range runs from `85e23d1b9`,
the commit that holds round 3's record, to `93957fc89`. It holds the
orchestrator's fix `4930d9504` and its close block (`93957fc89`). The fix
adds the hand route to the refusal of `close_row.py#refusals_before` for
another work tree whose HEAD is not the checkout's, pins it in
`test_refuses_a_run_from_a_work_tree_of_another_repository`, and writes
A8's commit into `skills/implement/before-the-preflight.md` and the
changelog fragment. It also lists the refusal of a work item outside the
repository in the sixth operation's `to` and in the row of
`docs/running/what-a-script-gates.md`, with a correction row
(`frame/plan.md:152`). The range holds no merge. `<scratch>` below is this
round's scratch directory, and `<clone>` is `<scratch>/clone`, a
`git clone --no-local` of the repository checked out at `93957fc89`, where
every run of this round took place.

Carried from earlier rounds, not established again: the seams round 1
broke, the call of `closings` in `gate_records.py#main` and the
`close-row` entry of `skills/implement/scripts/agentic.py#TOOLS`, which
the range does not touch; round 3's confirmations of round-2#1 and
round-2#2; and round 3's reading that the records arm refuses a hand-written
`ran` naming another repository's HEAD. The orchestrator's `seen red` claim,
`agentic red --from 85e23d1b9` on the case it changed, was read as a claim:
at `85e23d1b9` the message lacks the new clause, and the asserted words
stand nowhere else in `close_row.py` (read, `close_row.py:398`).

## Findings

### 1. A run in a fresh repository's tree, whose HEAD names no commit, is still refused with no route to closing its row by hand

```aicd
severity: should
kind: handover mismatch
location: `skills/implement/scripts/close_row.py:383-388`, `tests/skills/test_close_row.py:351-365`
evidence: executed `bin/test tests/skills/test_tmp_round4.py -q -p no:xdist -s` in `<clone>`, the cases `test_tmp_unborn_repository_names_no_route` and `test_tmp_unborn_repository_clean_names_no_route`; executed `git grep -n -F "closed by hand" -- .` in `<root>`; read `skills/implement/scripts/close_row.py:376-409`, `skills/implement/scripts/close_row.py:520-535`, `tests/skills/test_close_row.py:351-365`, `agentory/threads/1797726828-closed-row-from-its-run/frame/design.md:278`
reopens: round-3#1
recurs: round-3#1
```

Why it matters: the close of round-3#1 covered one branch of the class and
left another. Both findings stand in `close_row.py#refusals_before`. H3 says
the command "does not ask which repository that tree belongs to, and a run
taken in another repository's tree is closed by hand"
(`frame/design.md:278`). The fix put that route into the line for a tree
whose HEAD names another commit (`close_row.py:391-401`). The line for a
tree whose HEAD names no commit (`close_row.py:383-388`) still names no
route: "the work tree the working directory stands in names no commit at
HEAD (git rev-parse exited 1), so the cell would name a commit whose tree
the run did not read". A fresh `git init` under `--scratch` is such a tree.
It is the place a run on the real path of a setup on a new repository
stands in. The probe ran the command from one, clean and with one file
written. It exited 1 with that line, and with "holds changes: `f.txt`" for
the second. Neither line names the hand, so the orchestrator meets H3's
route only if it already knows it (executed, `## Probes`). The same probe
from another repository with a commit printed the route (executed).

Round-3#1 carried `recurs: round-2#1`, so its close owed each path into and
out of `refusals_before` with the case that holds it
(`skills/implement/fix-pass.md` *A finding with a `recurs:` line is owed the
whole class of its unit*). The `answer:` names no path. The paths a run in
another repository's tree can take are these, read from
`close_row.py:376-409` and from `main`'s read after the run
(`close_row.py:520-535`):

- HEAD names no commit: no route. This is the finding.
- HEAD names another commit: the route, held by
  `test_refuses_a_run_from_a_work_tree_of_another_repository`.
- A tree with changes, or a status git does not give: each line stands
  beside one of the two lines above, since another repository's HEAD is
  never the checkout's commit.
- The reads after the run: reached only where that tree's HEAD named the
  checkout's commit before the run, so no other repository reaches them.

A search for the route printed `close_row.py:398` alone in the code, and
the frame's statements of the hand at `frame/design.md:278` and
`frame/plan.md:149` (`git grep -n -F "closed by hand" -- .`). A search on words is a sample, and
the list above was read from the unit's code. The snippet covers the code
and the case of the unborn tree, and changes no record: H3, *Scope* item 6
and `before-the-preflight.md` already state the route for any run in
another repository's tree.

```python
# skills/implement/scripts/close_row.py, beside the other message constants:
BY_HAND = (
    "a run that has to stand in another repository's tree is closed by "
    "hand, as `skills/implement/before-the-preflight.md` *Orchestrator: the "
    "runs on the real path* states"
)

# refusals_before, in place of lines 383-401:
        if there is None:
            refusals.append(
                "the work tree the working directory stands in names no "
                f"commit at HEAD ({why}), so the cell would name a commit "
                f"whose tree the run did not read; {BY_HAND}"
            )
        elif commit is not None and there != commit:
            refusals.append(
                "the working directory stands in another git work tree, "
                f"whose HEAD names `{there}` while the work item's HEAD names "
                f"`{commit}`, so the cell would name a commit whose tree the "
                f"run did not read: check out `{commit}` there, or run from "
                f"the work item's checkout; {BY_HAND}"
            )

# tests/skills/test_close_row.py, test_refuses_a_run_from_a_work_tree_whose_head_names_no_commit:
# its docstring ends "is refused, as any HEAD that is not the checkout's is,
# and its run is closed by hand.", and after its last assertion
# (contract rule 14 pins the new words):
        assert "repository's tree is closed by hand" in err
```

Precondition: none at an operating-system boundary. The two lines stay one
stderr line each, and the text the existing case asserts for the
another-commit line is unchanged.

```aicd
verdict: fixed 5c33e0f2f
answer: The route to a hand-written close is now one constant, `close_row.py#BY_HAND`, appended to every refusal of the work tree the run starts in rather than written into one message. The paths into and out of `refusals_before` for that tree, read from the code at `5c33e0f2f`: a working directory in no git work tree, or in the checkout's own, takes no such refusal; in another work tree, a HEAD that names no commit, a HEAD that is not the checkout's, a tree whose status git does not give, and a tree with changes each refuse on a line of its own ending in `BY_HAND`; the refusals after the run in `main`, a HEAD the run moved or left naming no commit, take no route, since the run moved it and a hand-written close is no repair of that. Pins: the unborn-HEAD case and both members of the stale-clone case assert the route (`agentic red --from 7fa0579f6`: red, 2 failed); `agentic mutate` replacing the append with `refusals.extend(theirs)` went red.
```

## Confirmations

What matched: whether the change still does what the issue asks. The fix
range changes what one refusal says and one sentence of the orchestrator's
rule. It changes nothing of what `agentic close-row` writes or refuses, or
of what the records arm reads (read, `git diff 85e23d1b9 93957fc89 --
skills/implement/scripts/close_row.py`).

What matched: whether what worked before still works. The new words are
appended to the message of the branch at `close_row.py:391`, and no branch
or exit code moved. The same refusal still prints its two commits and both
repairs (executed, the case `test_tmp_other_repository_with_commit_names_route`
in `## Probes`).

What matched: whether the tests protect the change. The new assertion is
the only pin of the route's words, and it fails at `85e23d1b9` (read). The
fix diff touches no seam between modules: a message string, one assertion
and a document's sentence, so it owes no break. The `to` of the sixth
operation, its `to: ` taken off, is the same line as the row of
`docs/running/what-a-script-gates.md` (executed, a `diff` of the two lines),
and it now lists both causes of `NO_TOP` and `NOT_UNDER`
(`close_row.py:114-118`, read).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit. The memo labels them for the broad run, and that label is honest | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the orchestrator, by the broad run |
| The range's changed case on Linux and Windows; the memo's third row names the cases of `tests/skills/test_close_row.py` | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml`, read by `agentic pr-wait` |
| The issue's second *Done when* item, the count in the pull request body; *Operational impact* holds it, and the body's first part is written after the verdict | `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md` *Operational impact* | the orchestrator, then the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round4.py -q -p no:xdist -s` in `<clone>`, the runner's first call there, which built the clone's virtual environment; three probes | 3 passed. From a fresh `git init` under `--scratch` with one file written, the command exited 1, ran nothing, left the memo unchanged, and printed "names no commit at HEAD (git rev-parse exited 1), so the cell would name a commit whose tree the run did not read" and "holds changes: `f.txt`", neither naming the hand. From a clean fresh `git init`, the first line alone. From another repository with a commit and an untracked file, exit 1 with the line that ends "a run that has to stand in another repository's tree is closed by hand, as `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* states" |
| `git grep -n -F "closed by hand" -- .` in `<root>` | `close_row.py:398`, the docstring at `tests/skills/test_close_row.py:335`, `frame/design.md:278`, `frame/plan.md:149`, and lines of other subjects in `.github/` and `tests/` |
| A `diff` of `frame/design.md:311`, its `to: ` taken off, with the `agentic close-row` row of `docs/running/what-a-script-gates.md` | exit 0, the same line |
