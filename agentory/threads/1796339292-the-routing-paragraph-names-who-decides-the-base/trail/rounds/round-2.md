# Review round 2: 1796339292-the-routing-paragraph-names-who-decides-the-base

```iadd
target: 67087290b, fixes 4d7fd4a1e..67087290b
```

This is a verifying round. It answers finding 1 of round 1, closed `fixed 9c0cb1e72`, over the diff of the fix range `4d7fd4a1e..67087290b`: the fold `95a535ee0`, the fix `9c0cb1e72`, the closing memo commit `88ac87075` and the close commit `67087290b`. The range holds no merge of the base. The diff changes `skills/implement/orchestration.md`, and of the work item's records `changelog.md`, `frame/design.md`, `gaps.md` and `trail/rounds/round-1.md`. The round worked in a `git clone --no-local` of the worktree checked out at `67087290b`. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md` whole at the target. No `agentory/parity.json` is declared.

Carried from round 1, not re-established: the base `origin/release/next`, the merge base `f8d890656`, and where the paragraph and its citation stand. Every verdict below is this round's own.

## Findings

### 1. The fix joined two lines of the round's snippet into one 103-column line, and the suite's wrap case for `skills/implement/orchestration.md` now fails

```iadd
severity: must
kind: unforeseen defect
location: `skills/implement/orchestration.md:593`
evidence: executed `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` at `67087290b`, which failed `test_prose_stays_within_the_wrap_limit[skills/implement/orchestration.md]` with "skills/implement/orchestration.md:593 is 103 columns (limit 88)", and at `4d7fd4a1e`, which passed 54; executed `bin/test $(cat modules.txt) -q` at `67087290b` over every test module `git grep -l -F 'implement/orchestration.md' -- tests` lists, 1 failed and 628 passed
regression: round-1#1
```

Why it matters: the unit is the paragraph's opening sentence at `skills/implement/orchestration.md:592-594`, which `9c0cb1e72` rewrote. *Scope* item 1 of `frame/design.md` asks that sentence to name the orchestrator and to say the base is not put to the person. Round 1's snippet gave it wrapped, with "release" ending its second line and "branch is not a release: its" on the third. The fix kept the words and joined those two lines, so line 593 now reads "puts no question about it to the person.** A pull request into the release branch is not a release: its", which is 103 columns. `tests/behaviour/test_docs_line_wrap.py` lists `skills/implement/orchestration.md` in `COVERED` and holds its prose to 88 columns. The case fails at the target and passes at `4d7fd4a1e`, so the fix introduced the failure. The broad gate's `uv run --no-project tests/run_tests.py -q` runs that case, so the orchestrator's broad run refuses this tree.

Claimed in the close's `answer:`: "9c0cb1e72 applies the snippet" and "Narrow set at 9c0cb1e72: `uv run --no-project tests/run_tests.py tests/text -q` 391 passed." The run was real, but `tests/text` does not hold the wrap case, which lives under `tests/behaviour/`. The applied text also differs from the snippet in its line breaks. The phase's *Verified by* cell in `frame/plan.md` names the same `tests/text` run, so neither the build's run nor the fix pass's run reads the module that covers this file's wrap.

The class is every line over the limit in a covered file the fix range changed. The run over the whole `COVERED` list printed this one line. `skills/implement/orchestration.md` is the only file of the range on that list, so the list is whole for the class.

```markdown
**The orchestrator decides which branch the pull request lands on, and
puts no question about it to the person.** A pull request into the release
branch is not a release: its
entry accumulates unreleased. Whether it moves the version is the
```

```iadd
verdict: fixed acdccc3c9
answer: acdccc3c9 puts back the line break after "lands on, and" … "into the release", as the round's snippet gives it, so `skills/implement/orchestration.md:593` is 74 columns and the next line opens "branch is not a release: its". `uv run --no-project tests/run_tests.py tests/text tests/behaviour -q` at acdccc3c9 passed 1081, skipped 19, which runs `tests/behaviour/test_docs_line_wrap.py`, the case that failed; the pass ran the behaviour suite the round named because `frame/plan.md` *Phases* gave only `tests/text`. The fix changed no word, so the search of round 1's finding and S2's `git grep -n -F 'The orchestrator decides'` print as round 2 read them.
```

The snippet restores round 1's line breaks and leaves the lines after it as they stand. A fix pass that reflows the rest of the paragraph instead keeps every line at 88 columns or fewer.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the opening sentence no longer names a source of the base. At `skills/implement/orchestration.md:592-593` it reads "The orchestrator decides which branch the pull request lands on, and puts no question about it to the person." It names the actor and the refusal to ask, which S1 asks, and adds nothing the paragraph states again, which the `chosen` row of `frame/plan.md` *Alternatives considered* asks. "The release branch is the default." still stands at lines 610-611, so a repository that keeps a release branch bases there. `git grep -n -F 'release branch the repository keeps'` at `67087290b` prints lines of `trail/rounds/round-1.md` alone. *Scope* item 1 of `frame/design.md` and `changelog.md:3` no longer carry the phrase, so the frame, the changelog and the code agree. A search for the fact in other words, `git grep -n -i -e 'from the release branch' -e 'release branch the work item' -e 'release branch it keeps'` at the target, printed `docs/releasing/branch-and-release.md:336`, a test docstring at `tests/skills/test_chain_check.py:5627`, a plan row of another work item and lines of `round-1.md`. None of them says the orchestrator takes the base from a release branch the repository keeps. That search is a sample: a statement of the fact in other words escapes it. The fix replaces no mechanism, fixes no race, reports no mutation run, and the finding's block holds no `recurs:` line, so the close owes none of the lists `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names. Finding 1 above is a separate defect in the same lines. Executed and read.

What matched: S2 and *Scope* item 2 after the fix. `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `67087290b` printed line 23, the citation in step 1, and line 592, the paragraph's opening, and the cited words are the paragraph's. Executed.

What matched: the fold. `95a535ee0` cut "from the release branch the repository keeps" from *Scope* item 1 of `frame/design.md` and changed nothing else in the frame. S1, the `## Removes` row and the `chosen` row read against the sentence at the target without contradiction. Read.

What matched: the `gaps.md` diff. No row of `## Not verified` left, and the broad gate row still names the orchestrator. The bullet added under `## Not done` quotes "The release branch is the default.", which stands at `skills/implement/orchestration.md:610-611`. It says that the paragraph gives no base for a repository that keeps no release branch, which agrees with round 1's *Not judged* row. The bullet names the repository owner as its answerer, where round 1's row named the orchestrator. `## Not done` is prose, not among the records a later step acts on, so the change of answerer is no finding. Read.

What matched: the `changelog.md` line after the fix. It says the sentence names the orchestrator and asks the person nothing about the base. The sentence at the target does that. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check. This round ran only the modules that read `skills/implement/orchestration.md`. Finding 1 says the suite fails until it is fixed | the tree at `67087290b` | the orchestrator, before the inspector |
| Where the pull request of a repository that keeps no release branch lands. The fix range moved this from round 1's *Not judged* to `gaps.md` `## Not done`. It stays outside this item's *Scope* | `skills/implement/orchestration.md:610-611` | the repository owner, as `gaps.md` names |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` at `67087290b` | exit 1; 1 failed, 53 passed; `skills/implement/orchestration.md:593 is 103 columns (limit 88)` |
| the same command at `4d7fd4a1e` | exit 0; 54 passed |
| `bin/test $(cat modules.txt) -q` at `67087290b`, the list being `git grep -l -F 'implement/orchestration.md' -- tests` | exit 1; 1 failed, 628 passed; the failure is the wrap case above |
| `git grep -n -F 'release branch the repository keeps'` at `67087290b` | lines of `trail/rounds/round-1.md` alone |
| `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `67087290b` | lines 23 and 592 |
