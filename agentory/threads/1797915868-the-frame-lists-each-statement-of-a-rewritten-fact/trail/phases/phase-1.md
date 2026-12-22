# Phase 1: 1797915868-the-frame-lists-each-statement-of-a-rewritten-fact

## What this phase found

The frame held at HEAD, each `stands` row of `frame/design.md` `## Statements of a rewritten fact` read against what the phase wrote. The phase made no departure and filled no gap.

The `left to the build` row of `frame/plan.md` *Alternatives considered*, further places outside the policy root: the searches below printed no further statement of R1 to R5 to rewrite, and no further place in the policy root.

seen red: the eight cases of `tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py` and the changed case of `tests/text/test_a_frame_names_what_the_build_fills.py`, against the texts as the frame's commit holds them.

```
agentic red --from 62cada7ed --tests "bin/test tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py tests/text/test_a_frame_names_what_the_build_fills.py -q -p no:xdist" agents/crafter.md agents/framer.md agents/proofer.md docs/running/the-agent-set.md skills/implement/SKILL.md skills/implement/frame-reading.md skills/implement/framing.md skills/implement/sentences-against-the-code.md templates/records/sdd-design.md templates/records/sdd-plan.md
agentic red: red (exit 1 with the paths as 62cada7ed holds them, exit 0 at HEAD 6855aecd7; 0 of 10 paths did not stand at 62cada7ed, and 0 files of HEAD's were taken out; 4.7s)
```

The seams broken are the two citations that send the builder to *The statements the frame lists* (step 5 of `agents/crafter.md`, the paragraph of `skills/implement/SKILL.md`), the crafter's write in *Job*, the section's heading, the frame section among the builder's sources of facts, and the `removed` clause. Each was held by a case of the new test file. In the first call, mutant 1 reworded words after the citation that no case pins, so it broke no seam, and its `SURVIVED` is expected. Mutant 2 is the *Job* seam and mutant 3 the step 5 seam.

```
agentic mutate agents/crafter.md --replace "lists* and do what it states" "lists* later and read what it states" --replace "cites an \`R<n>\`, the rewrite" "cites a row, the rewrite" --replace "   \`skills/implement/sentences-against-the-code.md\` *The statements the frame
   lists*" "   \`skills/implement/sentences-against-the-code.md\` *The sentences the change
   wrote*" --tests "bin/test tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py -x -q -p no:xdist"
agentic mutate: 3 mutants, 2 red, 1 SURVIVED, 0 with no verdict (9.4s)
agentic mutate skills/implement/SKILL.md --replace "*The statements the frame
lists* states" "*The sentences the change wrote* states" --tests "bin/test tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py -x -q -p no:xdist"
red: the cases failed against the mutation (exit 1) (6.7s)
agentic mutate skills/implement/sentences-against-the-code.md --replace "## The statements the frame lists" "## The listed statements" --replace "\`## Rule changes\`, \`## Statements of a rewritten fact\`" "\`## Rule changes\`" --replace "takes out each it
marks \`removed\`" "keeps each it
marks \`removed\`" --tests "bin/test tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py -x -q -p no:xdist"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (9.4s)
```

**The account of the search.** A place that `frame/design.md`'s tables mark `stands` and that the build left so is not named.

R1, where a frame names each other place:

```
git grep -n -i -E 'another place that states|why the place holds|further place|each place the search prints' -- . ':!agentory/threads' ':!docs/experiments'
```

- `tests/text/test_a_frame_names_what_the_build_fills.py`, the asserts on "further place": they pin clauses the checklist item keeps.

R2, the sections of `frame/design.md`:

```
git grep -n -i -E 'of `frame/design.md`, \*Scope\*|frame/design.md`, including|the frame.s files other than|for the sections that|statements of a rewritten fact|Statements of a rewritten' -- . ':!agentory/threads' ':!docs/experiments' ':!tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py'
```

R3, which facts the builder's search lists and what its account names:

```
git grep -n -i -E 'lists the facts|facts from its diff|account of (the|its) search|account of that read|for each fact the builder searched|searches the tree for each fact' -- . ':!agentory/threads' ':!docs/experiments'
```

R4, the steps at which the builder opens the file of the two reads:

```
git grep -n -i -E 'sentences-against-the-code|opens this file at|in the plan.s last phase and in a fix pass' -- . ':!agentory/threads' ':!docs/experiments' ':!tests'
```

- `skills/code-review/SKILL.md`, `skills/code-review/file-length.md`, `skills/code-review/when-a-case-acts.md`, `skills/implement/framing.md`, `skills/verify/failing-on-base.md` and `skills/verify/one-run-of-two.md`, their "opens this file at": each is another file's opening.
- `skills/implement/SKILL.md`, the citations of the two reads and of the account: the reads and the account stay where they were.

R5, what a phase's *Delivers* cell cites:

```
git grep -n -i -E 'Delivers\*? (cell )?(cites|opens)|cites the design.s|handovers by number|handovers the phase delivers|\*Delivers\* cell|Delivers\*? cell' -- agents skills docs templates CONTRIBUTING.md README.md
```

What the orchestrator's reading of the frame looks for:

```
git grep -n -i -E 'reading of the frame|reads the frame|frame is read against|read against the issue' -- agents skills docs templates CONTRIBUTING.md README.md README.ko.md
git grep -n -i -E 'for a gap of the frame|it looks for' -- agents skills docs
```

- `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "The orchestrator reads the frame against the issue": it lists none of what the reading looks for.
- The other places printed cite the reading, its row of *Judgments of the run* or its exchange, none of which changed.

The sections a frame's readers name together:

```
git grep -n -i -E 'crafter and the inspector (do not|open no)|`## Rule changes` and `## Removes`|## Rule changes`, `## Removes|## Removes`, `## Rule changes' -- agents skills docs templates CONTRIBUTING.md README.md
```

- `agents/framer.md`, `skills/implement/SKILL.md` and `skills/verify/SKILL.md`, "the crafter and the inspector": they speak of `frame/grounding.md` and of files those agents do not open, which the work leaves.
