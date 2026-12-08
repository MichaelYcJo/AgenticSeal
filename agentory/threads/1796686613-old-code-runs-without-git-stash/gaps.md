# Closing memo: 1796686613-old-code-runs-without-git-stash

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow suites of phase 1's cell ran | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| S6's promise of what a crafter does under rule 22: the first crafter of a run on the release that carries this work shows a case red against another commit's code by a way of rule 22, and no other worktree's stash list, ref or worktree entry changes; the act applies the promise first, since a crafter spawned in this run reads the installed release's contract, which has no rule 22 | the later act of the phase's *Verified by* cell: that crafter shows the case red under the release that carries this work and writes how it ran the old code in its phase record, which that run's proofer reads |
| The cases of `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` on the Linux and Windows legs: the build ran on macOS with Git 2.50.1 only, and the cases skip where `posix_row_shell_or_skip` finds no POSIX shell | the orchestrator, through the pull request's CI runs |

## Not done

Nothing of phase 1's *Delivers* cell is left. The policy paragraph `frame/design.md` *Rule changes* states for `docs/running/the-agent-set.md` is the settle's, and no file under `docs/` is in this diff. The clone's missing dependencies, for a party that does not build and re-runs a case at the base and for any party whose run's code reads git and so takes the clone (`frame/design.md` *Scope*, out of scope, and H1 (b)), stay as the frame left them.
