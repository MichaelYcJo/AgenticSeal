# Phase 1: 1797904837-the-deferred-last-phase-names-its-writer

## What this phase found

**The frame holds at HEAD.** Its statements about the tree read true at 534e40054. Its search (`frame/grounding.md` F5) did not print `skills/code-review/gate-to-pull-request.md`, which listed the crafter and the session's orchestrator as the fragment's writers. `frame/plan.md` A6 leaves such a place to the build.

**Choices taken from `left to the build` rows.**

- A5: the reason clause of *A commit after the build brings its changelog fragment along* names no party. It reads "The build writes the fragment". Reader: the round.
- A6: the list of writers in `skills/code-review/gate-to-pull-request.md` gave way to a citation of *A change writes fragments, never a shared file*, judged against *Scope* item 4, which does the same for the version's move. Readers: the proofer and the inspector.

**Gap filled.** *Scope* item 1 places the version's move in the commit that adds the fragment, and a branch can already hold a committed fragment without the move, since item 1 also rewrites a standing fragment. `skills/implement/sentences-against-the-code.md` then places the move in the commit that rewrites the fragment. Readers: the orchestrator that defers rows, and the round.

**Wording.** The new sentences stand in the deferred case's own paragraph, so they cannot be read as general. The policy's list calls the deferred case "the one exception" and not a third case, since under `the session` the named writer is still the orchestrator.

**Departure from the records' order.** `changelog.md` reached the branch in 6811b736b beside a correction, not in this records commit (`skills/implement/SKILL.md` *A phase's records reach the branch in one commit, after the phase's runs*). The branch is not rewritten. No version move rides on the commit, since *Operational impact* names none.

**Seen red.** Each new case was seen red against the tree before the change:

```
agentic red --from HEAD~1 --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -p no:xdist" skills/implement/sentences-against-the-code.md docs/layout/the-record-layout.md skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md
agentic red: red (exit 1 with the paths as 534e40054 holds them, exit 0 at HEAD 5d14c1334; 0 of 4 paths did not stand at 534e40054, and 0 files of HEAD's were taken out; 1.4s)
```

**Mutation claims.** Each pinned sentence was broken and a case went red. `<T>` is `bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist`, and `<scratch>` the phase's scratch directory. The seams the change touches are the citations between these texts, and the breaks below are of them.

The deferred case's paragraph:

```
agentic mutate skills/implement/sentences-against-the-code.md --replace "before the round that reads
them, or, where no round runs, before the preflight." "soon." --replace "also writes the work item's \`changelog.md\` in
that case" "waits in
that case" --replace "takes it as the working tree holds it. The fragment" "takes it. The fragment" --replace "and nothing of the deferred rows, " "" --replace "is rewritten in place to that" "stays" --replace "With it the orchestrator writes
the \`### Process changes\` table" "With it the orchestrator skips
the \`### Process changes\` table" --replace "makes it in the commit that adds the fragment" "leaves it" --replace "commit is one of the build's, and no commit after the build." "commit is a commit." --tests "<T>" --out "<scratch>/mut-sentences-2"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (7.9s)
```

The policy's list and reason clause:

```
agentic mutate docs/layout/the-record-layout.md --replace "the last phase's crafter where
a crafter builds the work item" "a crafter" --replace "The one exception is a work item whose" "Also a work item whose" --replace "there the writer is the one" "the writer is the crafter, or" --replace "The build writes the fragment," "The build's last phase writes the fragment," --tests "<T>" --out "<scratch>/mut-layout-2"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (8.8s)
```

The version's move:

```
agentic mutate skills/implement/orchestration.md --replace "entry, and \`docs/layout/the-record-layout.md\` *A change writes fragments,
never a shared file* names that party." "entry." --replace "entry, and \`docs/layout/the-record-layout.md\`" "entry: the last phase's crafter, and \`docs/layout/the-record-layout.md\`" --tests "<T>" --out "<scratch>/mut-orch"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.7s)
```

The list at the preflight:

```
agentic mutate skills/code-review/gate-to-pull-request.md --replace "file* names the party that writes that fragment." "file*." --tests "<T>"
red: the cases failed against the mutation (exit 1) (0.7s)
```

The count of commits after the build:

```
agentic mutate skills/code-review/orchestration.md --replace "**Two commits after the build are the orchestrator's, not the crafter's**:" "**Three commits after the build are the orchestrator's**:" --tests "<T>"
red: the cases failed against the mutation (exit 1) (0.8s)
```

**Account of the search.** The facts: who writes the fragment and its table, which changes for the deferred case; the list of writers on the version's move, removed; the reason clause naming the build's last phase, removed; the list of writers in `gate-to-pull-request.md`, removed. The search is a sample (contract rule 12).

```
git grep -n -i -E "writes (the|that|its)( work item's)? (changelog|fragment|table)|writes .changelog\.md|write .changelog\.md|changelog\.md. in the last phase|kept by the builder" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E "changelog entry moves|writes that work item's changelog entry|version's move|in the commit that adds" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E "last phase's crafter|build's last phase|The build writes the fragment" -- . ':!agentory/threads' ':!docs/experiments'
```

Places printed that stand:

- `CONTRIBUTING.md`: cites the policy's heading for the file a change writes, and names no writer.
- `agents/crafter.md`: the crafter's own writes in the plan's last phase and a fix pass, and the deferred case is neither (*Scope*, out).
- `agents/proofer.md`: "kept by the builder" holds, since the orchestrator writes the deferred fragment as the builder.
- `skills/implement/before-the-preflight.md` and `skills/implement/orchestration.md`, "once the build's last phase has closed": a moment, not a writer. In the deferred case it is the last phase that closed.
- `tests/text/test_a_change_reads_its_sentences_against_the_code.py`: the pins of the crafter's step 6 and of the new sentences.
- `tests/text/test_a_moved_rule_leaves_its_definition.py`: pins the moment above.
- `tests/text/test_the_rules_have_one_owner.py`: pins the moment above and the command that writes the fragment into the body.
