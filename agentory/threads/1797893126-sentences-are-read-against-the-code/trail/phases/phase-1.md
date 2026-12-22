# Phase 1: 1797893126-sentences-are-read-against-the-code

## What this phase found

**The frame does not hold at one line.** `frame/grounding.md` F10 (line 111) names a commit that no `main` or release ref contains, so `bin/test tests/text tests/behaviour -q` fails `test_every_cited_commit_outlives_the_squash` at HEAD, and the broad run will. The line is the framer's, and the orchestrator repairs it. The phase opened `frame/grounding.md` at that line only, to read the failure.

**Gaps filled.** Each is read by the orchestrator and the round.

- `agents/crafter.md` *Job* gained the rewrites the two reads ask for, and `skills/implement/SKILL.md`'s list of the files the builder writes gained documents and those rewrites. Without them a crafter may not rewrite a docstring outside its phase, which row *Last phase* of `frame/design.md` requires. Judged against `frame/design.md` *Scope* item 1.
- `skills/implement/fix-pass.md` *Read the round records first* states the repair's rule too. Row *Repair* names a fix pass, and a crafter's fix pass opens no file of the orchestrator's (`skills/implement/SKILL.md`, its preface).
- `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* lists the new file among those whose change owes a process row, since it holds text of the way of working that `fix-pass.md`, a listed file, held.

**Choices from `left to the build` rows.** A11: the headings *The sentences the change wrote* and *Each fact the change removed or changed*. A12: `git log --first-parent --no-merges -p <start>..HEAD`. A13: the fragment is read after the drawing. A14: the cases stand in `tests/text/test_a_change_reads_its_sentences_against_the_code.py`, and the new file joined `COVERED`. A15: the account below.

**Cases seen red** against the texts before the change, `seen red`:

```
bin/agentic red --from af95e65cc --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py tests/text/test_a_moved_rule_leaves_its_definition.py -q" agents/crafter.md skills/implement/SKILL.md skills/implement/fix-pass.md skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md skills/implement/sentences-against-the-code.md
agentic red: red (exit 1 with the paths as af95e65cc holds them, exit 0 at HEAD 0ed1d4cfc; 1 of 6 paths did not stand at af95e65cc, and 1 files of HEAD's were taken out; 5.5s): a file HEAD holds under the paths did not stand at af95e65cc, so a case that loads one fails at its import whatever the change did; read the failing line above
```

**Seams broken**, one citation or rule of each citing text, each failing `test_a_change_reads_its_sentences_against_the_code.py`: the last phase's call in `agents/crafter.md`, the earlier phase's rule in `skills/implement/SKILL.md`, both citations of the fix pass, the orchestrator's read and the repair's rule.

```
bin/agentic mutate agents/crafter.md --replace "make its two reads over" "read over" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

```
bin/agentic mutate skills/implement/SKILL.md --replace "phase that a later row follows makes neither." "phase makes nothing." --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

```
bin/agentic mutate skills/implement/fix-pass.md --replace "wrote* states. After its last commit it runs" "After its last commit it runs" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.5s)
```

```
bin/agentic mutate skills/implement/fix-pass.md --replace "removed or changed* states, and corrects each sentence or says in the" "and corrects each sentence or says in the" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

```
bin/agentic mutate skills/implement/orchestration.md --replace "It then reads `changelog.md` whole" "It then reads nothing" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

```
bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace "adds no clause the reason did not name, for" "adds what helps, for" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

**The account of the search.** Every command excludes `agentory/threads`, whose other records state a named moment. A place holding a matched word in another sense stands for that reason and is not named. The lists are samples: the searches for the subjects `phase`, `fix pass` and `changelog` left out `tests`, `evals`, `docs/experiments` and `*.py`, and their lines were read cut at 230 columns; the subjects `orchestrator` and `crafter` were not searched alone.

Fact 1: a phase closed with no read of what its change wrote.

```
git grep -n -i -e 'agentic range' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'read of its range' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'read of the range' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'range file' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'phase closes' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'read of a range' -- :/ ':(exclude)agentory/threads' ':(exclude)tests/skills/test_range_read.py' ':(exclude)tests/text/test_a_moved_rule_leaves_its_definition.py'
git grep -n -i -e 'no read' -e 'round that follows' -e 'phase closes' -- :/ ':(exclude)agentory/threads' ':(exclude)evals/behaviour/crafter'
git grep -n -i -e 'phase' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments' ':(exclude,glob)**/*.py'
```

- `skills/code-review/orchestration.md`, `agentory/follow-up.md`, `docs/running/what-a-script-gates.md`, `skills/verify/SKILL.md`: they state the fix pass's read of its range, which stands.
- `tests/skills/test_agentic.py`: it says a phase makes no read of its range with `agentic range`, which stands.

Fact 2: a fix pass searched for each rule its range reworded or removed, and now searches for each fact.

```
git grep -n -i -e 'reword' -e 'other places' -e 'across the tree' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments'
git grep -n -i -e 'fix pass' -e 'changelog' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments' ':(exclude,glob)**/*.py'
```

- `skills/code-review/orchestration.md`: its hand-back account names the sample of statements across the tree, which the fix pass still writes.

Fact 3: a repair of a `withheld` reason had no bound on what it added.

```
git grep -n -i -e 'withheld' -- agents skills docs templates README.md README.ko.md ':(exclude)docs/experiments'
git grep -n -i -e 'repairs\? ' -- agents skills docs README.md ':(exclude)docs/experiments' ':(exclude)*.py'
```

- `skills/implement/fix-pass.md` *The close blocks, last* and `docs/running/the-agent-set.md` on a phase record: each lets a repair correct a sentence that was false, which adds no clause to the reason.

Fact 4: the phase record's members, the crafter's writes and the files that owe a process row, each a list that gained a member.

```
git grep -n -i -e 'What this phase found' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments'
git grep -n -i -e 'write not named' -e 'Your writes are' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments'
git grep -n -i -e 'when-a-case-acts.md' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments'
git grep -n -i -e 'step 6' -- :/ ':(exclude)agentory/threads' ':(exclude)tests' ':(exclude)evals' ':(exclude)docs/experiments'
```

- `docs/running/the-agent-set.md`, `agents/framer.md`, `templates/records/sdd-plan.md`: each sends one thing to the phase record and lists no whole set of its members.
