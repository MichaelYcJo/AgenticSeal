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

No question is open.
