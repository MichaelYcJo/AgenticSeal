# Closing memo: 1797253036-records-alone-commits-did-not-fall

## Not verified

| Item | Who must answer |
|---|---|
| The reopening's promise on the real path: that the commits of records alone fall on a run of the release that carries this work (`frame/design.md` row A1). The next re-run of #1940's three issues on a release that carries this work applies the promise first. Before the merge, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py` holds the paragraph and each sentence that cites it | the session that runs #1940's re-run on that release |
| closed G4: the orchestrator's read of whether a round follows a fix pass, run with `chain_check.py --worktree` over a round record that is uncommitted (`frame/design.md` G4) | Run by the orchestrator before the preflight, in a clone of this branch at `27fd8a1d8` under `<scratch>`: an uncommitted `trail/rounds/round-4.md` with one finding, a probe fix committed, and a `verdict: fixed` close appended to the uncommitted record. `python3 skills/code-review/scripts/chain_check.py --baseline a0f29b167 --root <clone> --worktree` read the record and printed for its finding "the commits after it are small by count, so no verifying round is owed: the inspector's confirmation is owed"; the same command without `--worktree` named no line of `round-4.md`. The condition the row gave, a record of this work item's own rounds left uncommitted, named rounds that had ended, so the record was made for the run; the inspection at `27fd8a1d8` ran the same read and saw the same |
| The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck | the orchestrator, in the broad gate (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The phase's cases on Linux and Windows: every run of this phase was on one macOS machine | the pull request's CI |

## Not done

- Closed: `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md` hold the three `to` texts of `frame/design.md` `## Rule changes`, written by this work item's build as the `docs/` row of `skills/implement/SKILL.md` *Document layout* states.
- The search for other places that state when a record is committed was a sample (`trail/phases/phase-1.md` names its method). A sentence that states a commit's place in words the search did not meet is not found by it. The part it did not reach stands in the files `frame/design.md` G10 reads whole and this phase read whole where its diff touched them; `skills/implement/bootstrap.md` and `docs/layout/one-root-by-lifetime.md` keep the phrase "the routing commit", which H1 now names as the first commit.
- `agentic path`, `agentic pr-body` and `chain_check.py` were not run over a record committed under the old rules (`frame/design.md` row A10). The frame's G7 reads that none of them reads which commit carries a record, and the phase changes none of them.
