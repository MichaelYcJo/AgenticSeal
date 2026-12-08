# Questions for the planner: 1796686612-mutate-restores-the-original-after-an-ended-run

The judgments the issue left open that the tree answered, and where their
grounds stand:

- Whether a start that finds a copy left by an ended run restores it or
  names the file and refuses to start: the `frame/plan.md` *Alternatives
  considered* row that is `chosen` for the copy, beside the two rows of a
  start that always refuses and one that always restores; the cases are
  `frame/design.md` S7 to S10 and S19.
- Where the copy stands, given that the command writes no output of its
  own for it to stand beside: `frame/design.md` G3 and H1, and the
  `frame/plan.md` rows of the copy beside the target, in the temporary
  directory and in the cache directory.
- Which ends of a run restore the target inside the run and which leave it
  to the next start: `frame/design.md` G2 and *Scope* item 2, and the
  `frame/plan.md` row of `SIGTERM` and `SIGHUP`.
- How two runs at once are kept apart: `frame/design.md` H1's lock and S11
  to S13, and the `frame/plan.md` row of the process number.

The run met one question after the frame, which the tree does not answer, and which `docs/running/the-run.md` *The run* has the run proceed on by its default while the owner may overturn it:

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the pull request merges without a Windows run of a killed run and the lock's edges | The Windows legs of `tests` skip the cases of a kill or Ctrl-C of `agentic mutate` and its next start, of the copy read under the run's `msvcrt` lock, of a run ending between a start's open and lock, and of a start's own restore that does not land, S19 (run 47959611681), and the orchestrator's machine is macOS, so no run of this release reaches them on Windows: does the work merge into the release branch without those runs? | the owner | **merge without those Windows runs**: the work merges with the Linux and macOS runs of the same cases and the Windows runs of the rest; **hold for a Windows run**: the work waits for a person to run those cases on Windows, and may leave the release | **merge without those Windows runs**, since a merge into the release branch is undone by a revert before the release, and the owner merges the release into `main` | open |
