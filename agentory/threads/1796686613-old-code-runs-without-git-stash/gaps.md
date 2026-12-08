# Closing memo: 1796686613-old-code-runs-without-git-stash

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow suites of phase 1's cell ran | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| S6's promise of what a crafter does under rule 22: the first crafter of a run on the release that carries this work shows a case red against another commit's code by a way of rule 22, and no other worktree's stash list, ref or worktree entry changes; the act applies the promise first, since a crafter spawned in this run reads the installed release's contract, which has no rule 22 | the later act of the phase's *Verified by* cell: that crafter shows the case red under the release that carries this work and writes how it ran the old code in its phase record, which that run's proofer reads |
| closed the cases of `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` on the Linux legs, which the build had run on macOS with Git 2.50.1 only | `gh workflow run test.yml --ref fix/1868-old-code-runs-without-git-stash`, run 47952615937 at `ece788e82`, read with `gh run view --job <id> --log`: on the ubuntu 3.12 and 3.14 legs and the macOS 3.12 leg, run with `-rfEs`, no case of the file is listed failed or skipped, and each leg's two failures were the census cases `e68c7d07d` repaired; `git diff --quiet ece788e82 HEAD` over the case file, `tests/conftest.py`, `skills`, `agents` and `tests/text` exits 0 |

## Not done

Nothing of phase 1's *Delivers* cell is left. The policy paragraph `frame/design.md` *Rule changes* states for `docs/running/the-agent-set.md` is the settle's, and no file under `docs/` is in this diff. The clone's missing dependencies, for a party that does not build and re-runs a case at the base and for any party whose run's code reads git and so takes the clone (`frame/design.md` *Scope*, out of scope, and H1 (b)), stay as the frame left them. No run of this release reaches H2's forms on Windows, and the frame promises none: on the Windows leg of run 47952615937 the five run cases of `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` are listed `SKIPPED ... shell=True here is not a POSIX shell`, and the pull request's CI skips them the same way; a leg that runs them needs a POSIX shell on the Windows runner, which an issue opened at the end of this release's run asks for.
