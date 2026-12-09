# Questions for the planner: 1796850564-a-crafter-reads-one-short-call-at-a-time

The issue left these judgments open, and the tree, the transcripts or a probe answered each; they are not reopened here:

- Which of the issue's candidates are built, and which are not: `frame/plan.md` *Alternatives considered*, the rows on holding an output, on the reads line and on the opening read, with `frame/design.md` G2 to G5.
- What the 2026-12-10 reading got wrong: `frame/design.md` G2.
- The target for the context per call and the weight per spawn: `frame/design.md` *User scenarios & acceptance*, row *A/B run*, and `frame/plan.md` *Alternatives considered*, row *The targets of row A/B run*.
- Which Owlery item the A/B builds: `frame/plan.md` *Alternatives considered*, the two rows on the A/B's item, with `frame/design.md` G12.
- Where a held output is kept: `frame/plan.md` *Alternatives considered*, the three rows on H2's file.
- Whether a hook can act for the crafter alone: `frame/design.md` G8 to G10.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | A held file read outside the worktree and a permission prompt | Does a crafter's read of a held file under the clone's common git directory, which stands outside a linked worktree's directory, go through under a person's permission settings, or does it wait on a prompt? The tree cannot say, since the permission rules are the person's, and no probe of this framer runs under them: the probes of `frame/design.md` G8 and G9 ran with `--allowedTools`. | a measurement | **Goes through**: H2 stands as framed. **Waits on a prompt**: under automation the run stops at the read, so H2 moves to a place the crafter reads without one, a fold of the frame | **Goes through**, since the crafters of the Owlery transcripts read the plugin's texts in its cache (`frame/design.md` G2 and G3) and the harness's own files (`frame/design.md` G6) outside their worktree, by `Bash` and by `Read`; the A/B of `frame/plan.md` *Phases* runs side B with no permission bypass and names each read of a held file a permission refused | open |
