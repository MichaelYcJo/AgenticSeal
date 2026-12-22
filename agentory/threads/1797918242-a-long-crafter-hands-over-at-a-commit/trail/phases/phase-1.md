# Phase 1: 1797918242-a-long-crafter-hands-over-at-a-commit

## What this phase found

The measure stands in `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md` with `probe.py` beside it and its cases in `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py`. The frame holds, except for two sentences of `frame/design.md` *Scope* that the probe's output does not bear, and the document states what the probe printed (`frame/plan.md` *Alternatives considered*, the fourth `left to the build` row; both are for the orchestrator to rewrite in the frame):

- **E9.** "On the lowest start the saving in context summed keeps growing down to 175,000" holds for the hand-back two calls after the notice. For the hand-back at the next commit, the saving reads 5.52 M at 225,000, 5.07 M at 200,000 and 6.84 M at 175,000.
- **E2.** "The other five crafters changed files through the shell before any `Edit` or `Write` call" is not an output of the probe. The probe prints that the five show no such call before their first commit. How they changed files is `unverified`; nobody needs it for a later step.

Every other figure of E1 to E8 matched: the probe in the tree printed, byte for byte, what the framer's `final.txt` holds, over the transcripts with the oldest mtime 1797893000 and the six work items the document names. E10 is no output of the probe: a throwaway script over the transcripts found the hook's notes in the two framers' transcripts under harness 2.1.353 and 2.1.354.

**Choices taken from `left to the build` rows.** The argument names and table forms of the framer's script are kept. The helpers became private, `main` takes `argv` and returns a code, because the test layout asks a class for each public function. It ends 2 on a missing argument or an mtime that is no number, and 1 where a work item has no transcript or no crafter is found (S4 reads "no transcript names one of the work items" as any one of them). A transcript with no model call is passed over, a compaction notice before the first or after the last call is not listed, a crafter with fewer than ten calls or no commit prints `none`, and where no crafter gives a start the probe says so and simulates nothing.

**Seen red.** S1's case on the document and S5's case on the probe's source, each against a break:

```
agentic mutate docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md --replace '## Method' '## How' --tests "bin/test tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py -x -q -p no:xdist -k document"
red: the cases failed against the mutation (exit 1) (0.7s)
```

```
agentic mutate docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py --replace 'root, items = argv[0], argv[2:]' 'root, items = os.path.expanduser(argv[0]), argv[2:]' --tests "bin/test tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py -x -q -p no:xdist -k machine"
red: the cases failed against the mutation (exit 1) (0.5s)
```

**Mutation claim.** The nine mutants break the once-per-message count, the pass over a line that is no JSON, the hand-back as a whole (`and False:` in place of its calls-left condition), the commit as the hand-back point, the shed context, the compaction's reset of the shed context and of the notice, the lacking-item refusal and the argument check. The probe imports nothing of the tree, so no seam was broken beside them. `<scratch>` is the build's scratch directory:

```
agentic mutate docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py --replace <each of the nine pairs> --tests "bin/test tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py -x -q -p no:xdist" --out <scratch>/mutants
agentic mutate: 9 mutants, 9 red, 0 SURVIVED, 0 with no verdict (36.7s)
```

**The hand-back's two conditions, after the inspection.** The nine mutants above did not remove the calls-left condition, and with it removed every case passed, as `inspection.md` records; the condition that the context is still above the threshold survived too. A case for each was added, a commit at the crafter's last call and a context that falls under the threshold before two calls pass:

```
agentic mutate docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py --replace ' and i + 1 < len(a["calls"])' '' --replace 'if due and eff > t * 1000 and' 'if due and' --tests "bin/test tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py -q -p no:xdist"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (3.2s)
```

**Runs.** `bin/test tests/docs -q` passed 71 cases. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed 5 cases on this branch, which does not hold #2113's document; a read of the two documents against each other leaves only the six work item names shared as a long run. The `Fast checks` command exited 0 before the records commit.

**Sentences and facts.** The change's sentences were read against the probe and the printed tables. The change adds files only and removed or changed no fact, so no search was run.
