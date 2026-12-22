# Review round 2: 1797904837-the-deferred-last-phase-names-its-writer

```aicd
target: 8425cfdfc, fixes f3ae37d94..8425cfdfc
```

This round answers the three findings of round 1, which its fix pass closed `fixed b155f1adb`. The code it reviews is the fix diff: `skills/implement/orchestration.md`, `tests/text/test_a_change_reads_its_sentences_against_the_code.py` and `changelog.md` in b155f1adb. It also reads the frame rewrites the orchestrator made in f76595922. It re-establishes every verdict at the target and carries none from round 1. The one fact carried from round 1 is a coordinate: the citations between texts are this change's seams, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` is the check that reads them. In the commands below, `<clone>` is this round's clone at the target and `<scratch>` is this round's scratch directory.

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/implement/orchestration.md:457` now has the exception that round 1 asked for. Where the orchestrator defers the last rows after the phase before them closed, and the branch already holds the entry without the move, the commit that carries the move is the one named in `skills/implement/sentences-against-the-code.md` *implement, the sentences read against the code*. That paragraph names the rewriting commit at `skills/implement/sentences-against-the-code.md:42`. So the two sentences no longer name different commits. I re-ran round 1's `evidence:` search at the target. It printed the fixed sentence and its source. It also printed `agents/crafter.md:37` and `templates/records/sdd-plan.md:29`, which hold as round 1 found, plus a fixture of another work item at `tests/skills/test_gate_records.py:1184` and the pins of the case file. No other statement names the commit. The search is a sample (contract rules 12 and 19).

The case at `tests/text/test_a_change_reads_its_sentences_against_the_code.py:297` holds the new clause and its citation. A mutant replacing "the commit that carries it" with "the commit that adds it" turns it red (*Probes*). With the cited H1 renamed, `tests/behaviour/test_a_cited_section_stands_in_its_file.py` now fails on the new citation at `skills/implement/orchestration.md:460` as well as at `docs/layout/the-record-layout.md:80`. The orchestrator's rewrite at f76595922 brings *Scope* item 4 and A3 into agreement with the fixed sentence. The fix replaced no mechanism and is not a race, and the finding carried no `recurs:` line, so the class owes no further list.

```aicd
confirms: round-1#2
```
What holds: `test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment` at `tests/text/test_a_change_reads_its_sentences_against_the_code.py:245` now holds the clause "or, where the branch already holds the fragment without the move, in the commit that rewrites it". I re-ran round 1's `evidence:` mutation at the target, and that case went red (*Probes*). In round 1 the same mutation survived.

```aicd
confirms: round-1#3
```
What holds: the last sentence of `changelog.md:3` no longer states a universal. It names three texts, and each one does what the sentence says at the target:
- `docs/layout/the-record-layout.md:77` cites `skills/implement/sentences-against-the-code.md`.
- `skills/implement/orchestration.md:456` cites that list.
- `skills/code-review/gate-to-pull-request.md:157` cites that list.

I re-ran round 1's `evidence:` searches. They still print `agents/proofer.md:150` and `agents/crafter.md:37`, and the new sentence makes no claim about either one.

What matched: the frame records the range changed agree with the target. *Scope* item 1 of `frame/design.md` now says the rewriting commit carries the move only where the fragment stands "without the move", which matches `skills/implement/sentences-against-the-code.md:43`. That closes round 1's nit. *Scope* item 4, `frame/plan.md` A3 and the new row of *Judgments of the run* describe the sentence at `skills/implement/orchestration.md:457` as built.

What matched: each line the fix diff adds to `skills/` fits within 88 columns, which `tests/behaviour/test_docs_line_wrap.py` holds (read with `git diff -U0 f3ae37d94..8425cfdfc -- skills`).

What matched: the suite is still labelled honestly. The broad run's row in `gaps.md` is still open, with the orchestrator's broad run as its answerer.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit, contract rule 2's broad gate | the whole tree | the orchestrator, in its broad run |

## Probes

| Command | Result |
|---|---|
| `cd <clone> && git grep -n -E "commit (that adds\|adding) (the )?(\`changelog\|entry\|fragment)\|adds \`changelog.md\`\|commit that rewrites it\|commit that carries it" -- . ':(exclude)agentory/threads'` | printed `agents/crafter.md:37`, `skills/implement/orchestration.md:459`, `skills/implement/sentences-against-the-code.md:42-43`, `templates/records/sdd-plan.md:29`, `tests/skills/test_gate_records.py:1184`, `tests/skills/test_stamp.py:1739` (a docstring about another subject), and two lines of the case file |
| `cd <clone> && bin/agentic mutate skills/implement/sentences-against-the-code.md --replace "in the commit that rewrites it" "in a later commit" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist" --out "<scratch>/mut-rewrites"` | red: `test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment` failed |
| `cd <clone> && bin/agentic mutate skills/implement/orchestration.md --replace "holds the entry without the move, the commit that carries it is the one" "holds the entry without the move, the commit that adds it is the one" --tests "bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -x -p no:xdist" --out "<scratch>/mut-orch"` | red: `test_the_version_move_cites_the_one_list_of_fragment_writers` failed |
| `cd <clone> && bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist`, with the H1 of `skills/implement/sentences-against-the-code.md` edited to `# implement, the sentences read against HEAD`, then restored | exit 1: 2 failed, 42 passed, on the citations at `docs/layout/the-record-layout.md:80` and `skills/implement/orchestration.md:460`; `git status --porcelain` printed nothing after the restore |
| `git grep -n -F "kept by the builder" -- agents/proofer.md` and `git grep -n -F "the version's move in the commit that adds" -- agents/crafter.md`, in `<clone>` | printed `agents/proofer.md:150` and `agents/crafter.md:37` |
