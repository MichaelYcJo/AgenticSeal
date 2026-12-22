# Phase 1: 1797915869-independent-reads-take-one-call

## What this phase found

- **Departure from a frame statement.** `frame/design.md` *Scope* says a command that prints what a step names could save at most 2.5 % of the context summed. HEAD's measure gives 2.5 % (40 calls, 7.35 M tokens) for the three steps with two such calls or more for each agent, and 3.6 % (70 calls, 10.49 M tokens) for every step-named read of `frame/grounding.md` *Facts* M3. The experiment document and `changelog.md` state the bound with the steps it covers. The same unqualified figure stands in `frame/plan.md` *Alternatives considered*, in `frame/questions.md` Q1, which the owner answered, and in the measure posted on #2113.
- **Choice from the `left to the build` row (argument names and printed tables).** The probe takes `<transcripts> <work-item>...` and `--repo <clone>`, by default the clone it stands in, and prints the framer's tables unchanged. The experiment document states the command line.
- **The probe differs from the framer's script** in its arguments, and in these: the filter on a transcript's modification time is gone, the path pattern for a checkout reads `AgenticSeal/` where it read `GitHub/AgenticSeal/`, the records root is one constant, files are read as UTF-8, and a run that matches no transcript says so and exits 1. Over the measure's transcripts the two print the same tables except the listing *M2 files by step*, where a checkout outside `GitHub/` is now cut to its relative path. `frame/plan.md` *Done when* 1 is taken: the probe in the tree prints the totals of `frame/grounding.md` *Facts* M1 (25 agents, 1,797 model calls, 2,259 tool calls, 290.1 M tokens).
- **Mutation claim, `seen red`.** The breaks cover the count by `message.id`, the run's sort by known names, the exit on no match, the two argument refusals and the check that the source names no machine path; `<scratch>` is the build's scratch directory.

```
agentic mutate docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py --replace 'if mid not in msgs:' 'if True:' --replace 'K0 = run["Kd"] + run["Kp"] + run["Kr"] + run["Ko"]' 'K0 = "docs/unnamed.md " + run["Kp"]' --replace 'raise SystemExit("no agent transcript there names one of the work items")' 'pass' --replace 'if "-" not in name:' 'if False:' --replace 'nargs="+",' 'nargs="*",' --replace 'REPO = ""' 'REPO = "/Users/x/clone"' --tests "bin/test tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py -x -q -p no:xdist" --out "<scratch>/mutants-final"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (6.1s)
```

The case that reads the document's sections was `seen red` against a renamed heading.

```
agentic mutate docs/experiments/2026-12-22-which-reads-wait-on-nothing.md --replace '## What it did not establish' '## Limits' --tests "bin/test tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py -x -q -p no:xdist" --out "<scratch>/mutants-doc"
red: the cases failed against the mutation (exit 1) (6.1s)
```

- **Account of the search.** The change adds a document, a probe and its test, and removes or changes no fact, so it ran no search.
- **Suite commands.** `bin/test tests/docs -q`, 67 passed. The tree-wide test files and the files that read a changed path go to the broad run (`gaps.md`).
