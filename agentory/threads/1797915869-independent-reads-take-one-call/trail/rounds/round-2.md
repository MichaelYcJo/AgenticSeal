# Review round 2: 1797915869-independent-reads-take-one-call

```aicd
target: ef54e8b43, fixes 4ec8d7129..ef54e8b43
```

This round verifies the fixes. The proofer of round 1 was resumed for it and reviewed the fix diff `4ec8d7129..ef54e8b43` with the code it calls, in a clone at the target. The facts carried from round 1 are coordinates only: where the probe counts runs (`probe.py` `main` and `flush`), the transcripts and the six work items the measure reads, and which statements of the bound no later step acts on. Every verdict below was reached again at `ef54e8b43`. In the commands quoted here, `<transcripts>` is the directory Claude Code keeps this repository's sessions in, `<items>` the six work-item names the experiment document lists under *Method*, `<clone>` this round's clone at the target, and `<round-1 scratch>` round 1's scratch directory.

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the experiment document no longer calls a run-based figure an upper bound. Item 2 calls the 247 calls an estimate that can be high or low. Item 4 gives the runs' 2.5 % and 3.6 % and says they do not bound what a command would save. It then gives the first reads, in a run or not: 67 calls and 10.55 M tokens in the three steps, and 105 calls and 15.8 M over every step. The answer paragraph names 2.5 % as the figure put to the owner. The looser-count paragraph splits the 159 calls into 105 first reads and 54 others. The heuristic bullet and the probe's docstring call the figures estimates with no upper or lower bound. The probe prints the split itself in four new columns of the M2 table (`probe.py:628-646`, `probe.py:756-768`; the columns are printed at `probe.py:735`). Every figure it printed before is unchanged: its output up to the M2 table is identical to round 1's, and the first nine M2 columns match too. The new columns sum to the document's 105 calls and 15.78 M, 54 calls and 8.32 M, and 67 calls and 10.55 M in the three steps. The count differs from round 1's split, which gave 107 calls and 16.17 M (re-run, unchanged), because the fix also counts a path as read when an earlier call read it beside reads of another step. Only framer step 2 (9 to 8) and crafter step 1 (2 to 1) move, which is the more faithful count. The class is covered. `git grep -n -F '2.5 %' HEAD -- .` prints only sentences that name 2.5 % as what the runs hold, plus the four statements round 1 said no later step acts on. Reading the new case `test_the_looser_count_splits_first_reads_from_the_rest`, each of the four mutants the answer names changes the counts the asserted row holds: a non-read command's path counted as read, every path counted new, only step-only calls counted as seen, and the stretch's first call kept.

```aicd
confirms: round-1#2
```
What holds: `changelog.md:3` now says that the runs hold 2.5 % in the steps where they gather and the first reads hold 3.6 % in the same steps, and that the owner judged on the first figure. `frame/design.md:7` and `frame/plan.md:7` state about 2.5 % by the runs and about 3.6 % and 5.4 % once first reads are counted, call each figure an estimate with no upper or lower bound, and cite the probe at `85ea764cc`. The new columns reprint 5.4 % at HEAD (15.78 M of 290.1 M).

What matched: the fix diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It widens the tuple `stepcalls` hands to `flush` inside one module, and the new case asserts the old columns beside the new ones. It removes or narrows no case, so the round ran no break.

Round 1's three nits still stand at HEAD: `frame/questions.md` is unchanged in the range, and `frame/plan.md:29` is too. They remain the orchestrator's to rewrite before the broad run. One sentence of the document's item 2, "a read that a call that is no read parts from the others is outside the run", is hard to parse, but it is correct and is no finding.

## Nits

| What differs | Location |
|---|---|
| M2 still says the runs hold "at most" 247 calls and that "The count is an upper bound", and the paragraph under M3 still calls 2.5 % "the most the four texts ... can save". The document, `frame/design.md` and `frame/plan.md` now call these figures estimates with no upper or lower bound | `agentory/threads/1797915869-independent-reads-take-one-call/frame/grounding.md:29`, `agentory/threads/1797915869-independent-reads-take-one-call/frame/grounding.md:58` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the owner's answer to Q1 stands now that the frame gives about 3.6 % in the three steps and 5.4 % over every step beside the 2.5 % put to the owner, as round 1's row asked | `agentory/threads/1797915869-independent-reads-take-one-call/frame/questions.md:13` | the orchestrator, with the owner |
| The measure posted on #2113 still states the 2.5 % bound as "at most", and no comment there carries the owner's answer that the work ends at the measure | #2113 | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at HEAD, and the new case on Windows: `gaps.md` rows 1 and 2 still label them `unverified`, and the labels are honest | `agentory/threads/1797915869-independent-reads-take-one-call/gaps.md` | the broad run; the pull request checks |

## Probes

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py <transcripts> <items>` in `<clone>` | exit 0; 25 agents; output up to the M2 table identical to round 1's run; M2's first nine columns unchanged; the new columns give 105 first reads (15.78 M) and 54 others over every step, and 67 (10.55 M) in framer step 1 and proofer steps 5 and 6 |
| `python3 -I <round-1 scratch>/probe/test_tmp_split.py <transcripts> <items> --repo <clone>`, round 1's `evidence: executed` line run again | exit 0; 107 first-read calls, 16.17 M tokens, as in round 1 |
| `git grep -n -F '2.5 %' HEAD -- .` | `changelog.md:3`, `frame/design.md:7`, `frame/plan.md:7`, the document's `:35` and `:62`, each naming 2.5 % as what the runs hold or as the figure put to the owner; `frame/grounding.md:58` and `:113`, `frame/plan.md:29`, `frame/questions.md:13`, `trail/phases/phase-1.md:5` and the round-1 record |
