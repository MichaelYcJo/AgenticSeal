# Review round 1: 1797303092-one-boundary-set-read-two-ways

```iadd
target: 540952dc against release/next
```

This is the first round of the work item, so no fact was carried from an earlier round: every verdict below was reached at `540952dc` against the base `ead72190`. `agentory/parity.json` is not declared, so no parity comparison applies.

## Findings

### 1. The new paragraph calls two different rows "the row", so the sentence that decides the class still reads both ways

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:238`, `skills/verify/SKILL.md:242`, `tests/text/test_broad_gate_rule.py:402`
evidence: executed `git grep -n -F 'the row above' 540952dc -- skills/verify/SKILL.md tests/text/test_broad_gate_rule.py`; read `skills/verify/SKILL.md:237-248`, `skills/verify/SKILL.md:214`
```

Why it matters: the issue's *Done when* asks that the builder's texts give one reading. The paragraph at `skills/verify/SKILL.md:237-248` uses "the row" for the phase's plan row in "the cases and files the row names by name" (line 241) and "A file the row names by name" (line 245). The same paragraph uses "the row above" for the *Phase boundary* row of the table at line 214, in its lead (line 238) and in the sentence that decides the class (line 242): "A member of the class is in the set only where the row above keeps it there". A crafter that carries "the row" from line 241 into line 242 reads that the plan row keeps each member of the class it names. That is S6's reading, the 151 files the issue measured (`frame/design.md` G5). The paragraph that sits directly above line 237 is prose and not a row, so "above" does not fix the referent either. `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* names this defect: one word that carries two meanings makes the reader choose outside the sentence. The case's own docstring (`tests/text/test_broad_gate_rule.py:387`) and the item's `changelog.md` both name the referent as the *Phase boundary* row, and the shipped text does not.

The search printed lines 238 and 242 of the section and the pinned fact at line 402 of the test. Words that state the same fact differently would escape it, so the search is a sample. The fix below also covers the uses of "the row" that mean the plan row (lines 241 and 245, pinned at lines 400 and 405), so that each referent has one name.

```markdown
**A plan row that names a class of test files gives the last phase the
files it names by name, and no more of the class than the *Phase boundary*
row keeps.** A plan row names a class by a command that lists the files that
read given paths, or in words. For the plan's last phase, the cases of the
set are the cases and files the plan row names by name, and the files the
phase changed. A member of the class is in the set only where the *Phase
boundary* row keeps it there: a member that reads a path the phase changed,
or a tree-wide test file, goes to the broad run where the `Broad gate` key's
command runs its suite, and stays in the set where it does not. A file the
plan row names by name stays in the set whether or not it reads a changed
path. A phase a later phase builds on keeps the class, since its set already
holds each file that reads a changed path.
```

```python
    for fact in (
        "the cases of the set are the cases and files the plan row names by name",
        "the files the phase changed",
        "A member of the class is in the set only where the *Phase boundary* row keeps it there",
        "goes to the broad run where the `Broad gate` key's command runs its suite",
        "stays in the set where it does not",
        "A file the plan row names by name stays in the set whether or not it reads a changed path",
        "A phase a later phase builds on keeps the class",
    ):
        assert fact in named, f"the class paragraph lost {fact!r}"
```

```iadd
verdict: fixed 8dc464e4
answer: The paragraph of `skills/verify/SKILL.md` and the pinned facts of the case now name the plan's row "the plan row" and the table's row "the *Phase boundary* row", each in every sentence that uses it; the case's docstring and the item's `changelog.md` carry the same two names. The round's paste-ready text was read against the frame and applied as written. The case was seen red against the paragraph of `43580c54` with the new pinned facts (`restore --source=43580c54` of `skills/verify/SKILL.md` through a scratch index, then back from HEAD, clean status): `AssertionError: the class paragraph lost 'the cases of the set are the cases and files the plan row names by name'`. `git grep -n -F 'the row above' HEAD` over the section and the test prints none, and `git grep -n "the row names"` over the same two files prints none. The sample reaches the paragraph, its case and the changelog; the phase record's quoted `agentic mutate` command holds the old wording of one mutated sentence and stands as the record of that run. Narrow set at `8dc464e4`: `uv run --no-project tests/run_tests.py -q tests/text/test_broad_gate_rule.py` printed `16 passed`; `uvx ruff check` and `uvx ruff format --check` over that file passed.
```

### 2. Scope item 1 keeps a class member that reads no changed path in the set, and the shipped paragraph drops it

```iadd
severity: must
kind: promise not shown
location: `skills/verify/SKILL.md:242`, `tests/text/test_broad_gate_rule.py:399`, `agentory/threads/1797303092-one-boundary-set-read-two-ways/frame/design.md:58`
evidence: executed `git grep -n -F 'neither' 540952dc -- skills/verify/SKILL.md agentory/threads/1797303092-one-boundary-set-read-two-ways` and `git grep -n -F 'only the members' 540952dc -- agentory/threads/1797303092-one-boundary-set-read-two-ways`; read `frame/design.md:58`, `frame/plan.md:15`, `skills/verify/SKILL.md:214`, `skills/verify/SKILL.md:242-245`
```

Why it matters: *Scope* item 1 of `frame/design.md` closes its statement of the set with "A member of the class that is neither of those stays in the set". "Those" are a member that reads a path the phase changed and a tree-wide test file. The shipped paragraph has no such sentence. It says a member is in the set "only where the row above keeps it there". The *Phase boundary* row's clause for the last phase (`skills/verify/SKILL.md:214`) keeps only the files that read a changed path and the tree-wide files. So under the build, a member that is neither is not in the set, while under the promise it is. The case at `tests/text/test_broad_gate_rule.py:399-408` pins no such sentence. The first search printed no line of `skills/verify/SKILL.md` that keeps such a member. Such a member exists wherever the class is listed over paths the phase did not change, as a listing "for the phase's paths" of a planned phase can be (`frame/design.md` G3). A crafter then runs fewer files than the frame promised.

The frame does not agree with itself here. The `chosen` row of `frame/plan.md` *Alternatives considered* (line 15) says "A class it names gives the set only the members the row would keep there anyway", and the build follows that row. The item's `changelog.md` follows it too. The section's own paragraph at `skills/verify/SKILL.md:273-276` says that a test file that reads no changed path cannot have its result moved by the change. Under that rule, keeping such a member costs runs that cannot fail on the change, and that is the cost the issue measured. Two answers close this finding. The orchestrator can write a correction row that withdraws the last sentence of *Scope* item 1, and then the build stands as it is. Or the build keeps the promise with the text below, which is written on top of the fix of finding 1. In that case the paragraph's lead and its "only where" sentence change with it, and so do the item's `changelog.md` and the pinned facts of the case.

```markdown
**A plan row that names a class of test files gives the last phase the
files it names by name, and of the class each member the *Phase boundary*
row does not give to the broad run.** A plan row names a class by a command
that lists the files that read given paths, or in words. For the plan's last
phase, the cases of the set are the cases and files the plan row names by
name, and the files the phase changed. A member of the class that reads a
path the phase changed, or that is a tree-wide test file, goes to the broad
run where the `Broad gate` key's command runs its suite, and stays in the set
where it does not. A member of the class that is neither stays in the set. A
file the plan row names by name stays in the set whether or not it reads a
changed path. A phase a later phase builds on keeps the class, since its set
already holds each file that reads a changed path.
```

```iadd
verdict: fixed 43580c54
answer: The correction row of `43580c54` in `frame/plan.md` *Judgments of the run* withdraws the last sentence of `frame/design.md` *Scope* item 1 in favour of the `chosen` row of *Alternatives considered*, so the paragraph stands as built and no code changed for this finding.
location: `agentory/threads/1797303092-one-boundary-set-read-two-ways/frame/plan.md`
```

## Confirmations

What matched: whether what worked before still works, answered yes. `git diff ead72190..540952dc -- skills tests` adds lines and removes none, so the *Phase boundary* row at `skills/verify/SKILL.md:214`, the paragraph at lines 222-235 and every existing case of `tests/text/test_broad_gate_rule.py` stand as they did at the base. The new paragraph is read under the table, which `skills/verify/SKILL.md:16` and `agents/crafter.md` step 7 already send the crafter to (executed and read).

What matched: whether the tests protect the change, answered yes apart from finding 2. The new case at `tests/text/test_broad_gate_rule.py:381-408` reads the section in the tree and pins each sentence of the paragraph. It finds the paragraph by its lead, so a deleted paragraph fails it at the `next` call. The diff touches no seam of a row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: it moves no unit, wires no call and removes or narrows no assertion, so the round broke no seam (read).

## Nits

| What differs | Location |
|---|---|
| The sentence says a builder of a last phase "no longer runs that class at the phase", and "The broad run runs it". The paragraph keeps in the set each member whose suite the `Broad gate` key's command does not run, so the sentence leaves out that condition. | `agentory/threads/1797303092-one-boundary-set-read-two-ways/frame/plan.md` *Operational impact* |
| The `#1981` row calls this work's diff "one sentence and its pin". The diff adds a paragraph of six sentences. | `agentory/threads/1797303092-one-boundary-set-read-two-ways/frame/plan.md` *Overlap with the release* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second *Done when* item, a run of the same frame taking the one reading: the measured crafter run on the frame of owlery#1044's first part. It spawns an agent, and `gaps.md` gives it to the orchestrator, as the plan's phase 1 *Verified by* cell does. | `agentory/threads/1797303092-one-boundary-set-read-two-ways/gaps.md` `## Not verified` | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at the target. The phase record labels them the broad run's, and the label is honest (contract rule 2). | `agentory/threads/1797303092-one-boundary-set-read-two-ways/trail/phases/phase-1.md` | the orchestrator, at the broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F 'the row above' 540952dc -- skills/verify/SKILL.md tests/text/test_broad_gate_rule.py` | printed `skills/verify/SKILL.md:238`, `skills/verify/SKILL.md:242` and `tests/text/test_broad_gate_rule.py:402` |
| `git grep -n -F 'neither' 540952dc -- skills/verify/SKILL.md agentory/threads/1797303092-one-boundary-set-read-two-ways` | printed `frame/design.md:58` (the *Scope* item 1 sentence), `frame/questions.md:3`, `routing.md:26` and `skills/verify/SKILL.md:443` and `:449`, which sit outside the section; no line of the new paragraph |
| `git grep -n -F 'only the members' 540952dc -- agentory/threads/1797303092-one-boundary-set-read-two-ways` | printed `frame/plan.md:15`, the `chosen` row |
