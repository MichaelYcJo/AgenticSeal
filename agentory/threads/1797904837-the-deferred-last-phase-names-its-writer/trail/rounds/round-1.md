# Review round 1: 1797904837-the-deferred-last-phase-names-its-writer

```aicd
target: f3ae37d94 against origin/release/next
```

This is the work item's first round, so it carries no fact from an earlier round. In the commands below, `<clone>` is the round's own clone at the target and `<scratch>` is the round's scratch directory.

## Findings

### 1. Two sentences of the tree name different commits for the version's move when a fragment already stands

```aicd
severity: must
kind: unforeseen defect
location: `skills/implement/orchestration.md:454`, `skills/implement/sentences-against-the-code.md:41`, `tests/text/test_a_change_reads_its_sentences_against_the_code.py:292`
evidence: executed `git grep -n -E "commit (that adds|adding) (the )?(\`changelog|entry|fragment)|adds \`changelog.md\`|commit that rewrites it" -- . ':(exclude)agentory/threads'`; read `skills/implement/orchestration.md:454`, `skills/implement/sentences-against-the-code.md:41`
```

Why it matters: issue #2097 *Done when* item 1 asks that each other statement of the fragment's writer agree with the one sentence. The owner's rule of 2026-12-21, which binds this change, says one issue's change must not end with two sentences of the tree that say different things. The diff rewrote the sentence at `skills/implement/orchestration.md:454`. As rewritten, it says that the party writing the changelog entry moves the version "in the commit that adds the entry", and it names no exception. The deferred case at `skills/implement/sentences-against-the-code.md:41` says something else: where the branch already holds the fragment without the move, the move rides "in the commit that rewrites it". In that case the entry's adding commit lies in the past, so it can no longer carry the move. The orchestrator reads `skills/implement/orchestration.md` *Orchestrator: how the work is routed* for the move, and there it learns of one commit. The other commit stands only in the deferred paragraph.

The search above printed `agents/crafter.md:37`, which holds, because a crafter adds the fragment and makes no rewrite of this kind. It also printed `templates/records/sdd-plan.md:29`, which asks a framer, before any deferral, for "the phase whose commit adding `changelog.md` carries it"; `frame/grounding.md` F5 judged that it holds, and this round leaves it there. The search is a sample under contract rules 12 and 19: a sentence that names the commit in other words is not printed. Claimed in `trail/phases/phase-1.md` *Account of the search*: every place the search printed and the build left standing is listed. Found: the build rewrote the sentence at `skills/implement/orchestration.md:454`, but it kept the old commit there, and its own *Gap filled* paragraph had already moved the move to the rewriting commit. The frame shows the same split. *Scope* item 1 was folded at f3ae37d94 to name the rewriting commit, while *Scope* item 4 and `frame/plan.md` A3 still have this sentence keep "the commit that carries the move". So the fix also owes the orchestrator's rewrite of *Scope* item 4 in place (`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*).

```markdown
The party that writes that work item's changelog entry moves it, in the commit that adds the
entry, and `docs/layout/the-record-layout.md` *A change writes fragments, never a shared
file* names that party. Where the last rows of *Phases* are deferred and the branch already
holds the entry without the move, the commit that carries it is the one
`skills/implement/sentences-against-the-code.md` *implement, the sentences read against the
code* names. The orchestrator chooses which work item carries the move.
```

The case at `tests/text/test_a_change_reads_its_sentences_against_the_code.py:292` reads the sentence between "The party that writes that work item's changelog entry" and "The orchestrator chooses which". It should also hold "the commit that carries it is the one" and the citation, and it should still assert that no "crafter" stands in the sentence. Before it is committed, it is seen red with the new clause deleted. Rewrap the lines to 88 columns, which `tests/behaviour/test_docs_line_wrap.py` holds.

```aicd
verdict: fixed b155f1adb
answer: The sentence on the version's move now takes the round's exception, worded to the deferred case (`Where the orchestrator defers the last rows of *Phases* after the phase before them closed and the branch already holds the entry without the move`), and cites the paragraph of `skills/implement/sentences-against-the-code.md`; the case holds it and went red with the clause deleted. The `evidence:` search prints `agents/crafter.md:37`, which stands since a crafter adds the fragment; `skills/implement/sentences-against-the-code.md:42-43`, which is the source; `templates/records/sdd-plan.md:29`, which asks a framer before any deferral for the phase that carries a move (`frame/grounding.md` F5); `tests/skills/test_gate_records.py:1184`, a fixture of another work item's plan row; and lines of the case file, which pin these sentences. `trail/phases/phase-1.md` states what its phase built at its Status commit and stays.
```

### 2. No case holds the rewriting commit that the *Deferred after a closed phase* row promises

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_a_change_reads_its_sentences_against_the_code.py:231`, `skills/implement/sentences-against-the-code.md:42`
evidence: executed `cd <clone> && bin/agentic mutate skills/implement/sentences-against-the-code.md --replace "in the commit that rewrites it" "in a later commit" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist" --out "<scratch>/mut-rewrites"`
```

Why it matters: the row *Deferred after a closed phase* of `frame/design.md` *User scenarios & acceptance* promises that the text names the orchestrator as the writer of the version's move "in the commit that adds or rewrites the fragment". The case `test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment` holds only "the orchestrator makes it in the commit that adds the fragment". The mutation above replaced the rewriting commit, and the case file stayed green (SURVIVED, 13 passed). `trail/phases/phase-1.md` *Mutation claims* lists no mutant of this clause. The clause was written in the build, and the frame's row was folded to it at f3ae37d94, after the case was written. As things stand, a later edit can take back the case the frame promises with the suite still green. Where finding 1's fix changes the clause, the new case holds the clause as that fix leaves it.

```python
            "Where `frame/plan.md` *Operational impact* names a version move, the "
            "orchestrator makes it in the commit that adds the fragment, or, where "
            "the branch already holds the fragment without the move, in the commit "
            "that rewrites it",
```

This tuple item replaces the existing item that ends "in the commit that adds the fragment" in `test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment`. It is seen red with "in the commit that rewrites it" deleted.

```aicd
verdict: fixed b155f1adb
answer: The case `test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment` now holds the rewriting-commit clause, with the round's paste-ready item. The mutant replacing "in the commit that rewrites it" with "in a later commit" is red, so none survives.
```

### 3. The changelog says every other text that names the writer cites one of two files, and two texts do not

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797904837-the-deferred-last-phase-names-its-writer/changelog.md:3`
evidence: executed `git grep -n -F "kept by the builder" -- agents/proofer.md`, `git grep -n -F "the version's move in the commit that adds" -- agents/crafter.md`
```

Why it matters: the fragment's last sentence says "the other texts that name the writer cite it or `docs/layout/the-record-layout.md`". HEAD contradicts it. `agents/proofer.md:150` names the writer as "kept by the builder, and by the orchestrator in its own commits after the build", and it cites neither file. `agents/crafter.md:37` names the crafter as the one who makes the version's move, and it cites neither file. Both hold as statements of the writer (`frame/grounding.md` F5). The sentence is the false part. The inspector reads `changelog.md` against HEAD, and a sentence HEAD contradicts is a `withheld` reason of ground (c) (`agents/inspector.md` step 4). The sentence is also a universal about the tree, which contract rule 19 asks a change not to write, since a later change can make it false without editing it. Naming the files that cite the one sentence keeps the claim true.

```markdown
`skills/implement/sentences-against-the-code.md` states this. The list of writers in `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* cites it, and the sentences on the version's move in `skills/implement/orchestration.md` and on the fragment's writer in `skills/code-review/gate-to-pull-request.md` cite that list.
```

This replaces the sentence that opens "`skills/implement/sentences-against-the-code.md` states this". No other sentence of the fragment states the universal (`git grep -n -F "other texts" -- agentory/threads/1797904837-the-deferred-last-phase-names-its-writer/changelog.md` prints line 3 alone).

```aicd
verdict: fixed b155f1adb
answer: The fragment's last sentence is replaced by the round's paste-ready text, which names the texts that cite instead of claiming every other one does. `agents/proofer.md:150` and `agents/crafter.md:37` stand as true statements of the writer (`frame/grounding.md` F5).
```

## Confirmations

What matched: whether the change names the writer that issue #2097 asks for. `skills/implement/sentences-against-the-code.md:33` names the orchestrator, as the builder that closes the build, as the writer of `changelog.md`, its `### Process changes` table and the version's move. It orders the fragment before the two reads, at the paragraph's moment. `docs/layout/the-record-layout.md:77` adds the deferred case as the one exception and cites that paragraph. `skills/implement/orchestration.md:455` and `skills/code-review/gate-to-pull-request.md:157` now cite the policy's list in place of their copies of it. Read across the statements the searches above printed and across `grep1.txt` in `<scratch>` (`git grep -n -i -E 'changelog|fragment|Process changes'` over `agents/`, `skills/`, `docs/`, `templates/`, `CONTRIBUTING.md`, `README.md` and the pull request template). No statement names a writer other than the orchestrator for the deferred case. Finding 1 is the one disagreement, and it concerns the commit, not the writer.

What matched: whether what worked before still works. The writer for a crafter's last phase and for `the session` is unchanged at `docs/layout/the-record-layout.md:75`. `agents/crafter.md` *Job* and step 6 are untouched. The count in `skills/code-review/orchestration.md:193` still holds, since `skills/implement/sentences-against-the-code.md:44` makes the deferral's commit one of the build's.

What matched: whether the tests protect the change at the seams it touches. The seams are the new citations between texts. With the H1 of `skills/implement/sentences-against-the-code.md` renamed in the clone, `tests/behaviour/test_a_cited_section_stands_in_its_file.py` failed on the citation at `docs/layout/the-record-layout.md:80` (*Probes*). The citations of *A change writes fragments, never a shared file* in `skills/implement/orchestration.md` and `skills/code-review/gate-to-pull-request.md` are read by the same check. Finding 2 is the clause that no case holds.

What matched: whether the build's labels are honest. `gaps.md` keeps the broad run's row open with the orchestrator's broad run as its answerer, and no record claims the suite passed.

## Nits

| What differs | Location |
|---|---|
| *Scope* item 1 makes the move in the rewriting commit "where the branch already holds a committed fragment". The build does so only where the branch holds the fragment "without the move". Where a fragment with the move already stands, the result is the same. | `agentory/threads/1797904837-the-deferred-last-phase-names-its-writer/frame/design.md` *Scope* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit, contract rule 2's broad gate | the whole tree | the orchestrator, in its broad run |

## Probes

| Command | Result |
|---|---|
| `cd <clone> && bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -p no:xdist`, with the H1 of `skills/implement/sentences-against-the-code.md` edited to `# implement, the sentences read against HEAD`, then restored | exit 1: `test_every_cited_section_stands_in_its_file` and `test_every_cited_section_stands_in_what_the_archive_holds` failed on `docs/layout/the-record-layout.md:80`; 55 passed; `git status --porcelain` printed nothing after the restore |
| `cd <clone> && bin/agentic mutate skills/implement/sentences-against-the-code.md --replace "in the commit that rewrites it" "in a later commit" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist" --out "<scratch>/mut-rewrites"` | exit 1, SURVIVED: 13 passed against the mutation |
