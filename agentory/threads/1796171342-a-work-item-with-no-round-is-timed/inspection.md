# Inspection: 1796171342-a-work-item-with-no-round-is-timed

The audit read the branch at `db1943c3f` against `origin/release/next`, which
resolves to `25c8efa25`. `trail/gate.md`'s last run block names `bd7e8ae97`,
an ancestor of HEAD. `git log --ignore-submodules=none --no-merges --name-only
bd7e8ae97..HEAD ^25c8efa25` lists one commit after it, `db1943c3f`, and that
commit touches `gaps.md` and `trail/gate.md` under the work item's directory
alone. `agentic pr-body <item> --body <file> --base 25c8efa25 --check` exited 0.
No line of `trail/gate.md` names a file `failing in one run of two`. Git
carries no `agentory/parity.json`. The runs below were taken in a
`git clone --no-local` of the branch under the inspector's scratch directory,
never in the tree under audit.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The five new cases fail against the old texts on a positive assertion | `trail/phases/phase-1.md:19` | In the clone, every changed path outside `tests/` and `agentory/` restored from `25c8efa25` and HEAD's tests kept. Then `bin/test` on the three cases of `tests/text/test_broad_gate_rule.py`, `tests/skills/test_agentic.py::Test_main::test_the_gate_line_names_no_round_as_the_moment_alone` and `tests/skills/test_broad_gate.py::Test_main::test_the_description_names_no_round_as_the_moment_alone`, with `-p no:xdist -q` | holds: 5 failed, each on a positive assertion, in the order the record names them (the section's opening phrase, the review skill's subject, the drain's citation of step 2, the `agentic --help` gate line and the `agentic gate --help` description). With HEAD's texts back, the same files and `tests/text/test_the_rules_have_one_owner.py` gave 89 passed |
| Each clause finding 2's fix added turns its case red when it is broken alone | `trail/rounds/round-1.md` finding 2 `answer:`; `trail/phases/phase-1.md:19` | In the clone at HEAD, a script under the scratch directory broke one clause at a time, asserted that its text matched exactly once, ran the covering case and restored the file. The clauses: the review skill's subject set back to "A session orchestrating a review run opens"; the drain's first-paragraph no-round sentence deleted; "where rounds run" deleted from the doable row; "Where no round runs" of the third paragraph changed to "Where a round runs"; the drain's citation of step 2 replaced by the old wording | holds: each run exited 1 on the assertion naming that clause. The messages were "the opening addresses no orchestrator of a work item with no round", "a row outside the directory has no moment where no round runs", "the doable row owes a verifying round where no round runs", "a row that arises late names no case with no round" and "the drain no longer cites the owner of the moment" |
| The phase's search prints nothing against `frame/keep-1.txt` and exits 0, and it can fail | `frame/plan.md` *Phases*; `trail/phases/phase-1.md:23` | The search of `frame/plan.md` *Phases* from the top level at HEAD, then the same search over the tree at `25c8efa25` against the same keep file | holds: nothing printed, `diff` exit 0. At `25c8efa25` it prints 26 lines opening with `<`, the count `frame/design.md` G5 gives |
| The line-split instances of G6 and G7 are rewritten, and none is left that times a step by the rounds alone | `frame/design.md` G6, G7; *Scope* item 5 | A whitespace-flattened search, `python3` over every file `git ls-files` lists outside `agentory/`, printing only the matches a line break splits | holds: five matches. One is the new phrase in `skills/verify/scripts/broad_gate.py`. Two are "a fix written after the last round" in `skills/code-review/orchestration.md` and `skills/implement/SKILL.md`, the keep table's first kind. Two are test docstrings, the keep table's fifth kind. By contract rule 12 the search is a sample: it finds only the wordings its pattern names |
| `agentic --help` and `agentic gate --help` name no round as the moment alone | `trail/phases/phase-1.md:27`; `frame/design.md` S5 | `bin/agentic --help` and `bin/agentic gate --help` from the top level | holds: "the one broad run, taken once the build and any review rounds have ended" and "The one broad run, once the build and any review rounds have ended:" |
| The modules' suite command passes | `trail/phases/phase-1.md:27` | `bin/test tests/skills/test_agentic.py tests/skills/test_broad_gate.py tests/test_run_tests.py -q` in the clone at HEAD | holds: 689 passed, 1 skipped |
| The text and behaviour suites pass | `trail/phases/phase-1.md:27` | `bin/test tests/text tests/behaviour -q` in the clone at HEAD | holds: 995 passed, 11 skipped, 1 warning |
| The broad run passed at `bd7e8ae97` | `gaps.md` `## Not verified`; `trail/gate.md` | Read the orchestrator's gate log under the work item's scratchpad, and compared it with the run block | holds: `BROAD GATE PASSED ... @ bd7e8ae97 against origin/release/next @ 25c8efa25`, suite 6225 passed and 11 skipped, chain exit 0, exit 0. That is the row's account. No broad run was taken here (contract rule 2) |
| Each `## Removes` row of `frame/design.md` is gone from the tree | `frame/design.md` `## Removes` | Read each coordinate at HEAD. `git grep -n -i "after the rounds settle"` outside `agentory/`; `git grep -n -F "orchestrating a review run"` over `skills agents docs` | holds: the drain's "once the last round record has no finding open" is gone. The review skill's sentence that opens `skills/code-review/gate-to-pull-request.md` has the subject "The orchestrator of any work item" and cites the owner. "A session orchestrating a review run" stands only in the sentence on `skills/code-review/orchestration.md` before round 1, which the row does not remove. The verify section's one-record definition and the `skills/verify/SKILL.md` label are gone, and "after the rounds settle" stands nowhere outside `agentory/`. Every other spelling of item 5 is covered by the phase's search above |
| The two `from` values of `## Rule changes` stand in the policy root, unedited by the build | `frame/design.md` `## Rule changes` | Read `docs/running/the-broad-gate.md:1-16` at HEAD; the diff's file list | holds: both sentences stand word for word across their line breaks, and the diff touches no file under `docs/` |
| Finding 1's close: the six absence assertions are deleted with lines 24, 27 and 31 to 33 of the keep file, and each case still fails on a positive assertion | `trail/rounds/round-1.md` finding 1 `answer:` | `git diff 25c8efa25...HEAD -- tests`, keeping the added lines that hold `not in`; `git diff 8ea7cc7d1..HEAD` of `frame/keep-1.txt`; the red run of the first row | holds: no added test line holds `not in`. The keep file lost those five lines, from 38 lines at `8ea7cc7d1` to 33 at HEAD. The search exits 0, and the five cases fail on positive assertions. The class is the absence assertions the diff added, and the diff adds tests in those three files alone |
| Finding 2's close: the review skill's case holds the subject and the citation, and the drain's case reads its own section through `section` and holds each clause | `trail/rounds/round-1.md` finding 2 `answer:` | Read `tests/text/test_broad_gate_rule.py:455-503` at HEAD; the mutant runs of the second row | holds: the `flat`-then-split body is replaced by `section(...)`, which ends at the next heading. The one item the replaced lines handled that the fix drops is the read past the section, the defect the finding names. The citation and the late-row "Where no round runs" they held are each held again, in their own paragraph |
| The two judged clauses of *A small change* hold for the pass `114056261` | `frame/plan.md` *Judgments of the run*, third row | Read the diff of `114056261`, and the mutant runs above | holds. First clause: each changed assertion fails with its clause taken out. Second clause: the pass changes cases and lines of the phase's keep file, and no format another program reads |
| Finding 3's close: the phase record shows the runs of its *Verified by* cell | `trail/rounds/round-1.md` finding 3 `answer:`; `trail/phases/phase-1.md:27` | Read the record at HEAD against what the finding asked; the help and suite runs above | holds: both help commands are named with what each printed, and both suite commands with their counts, at `114056261`. The re-runs above at HEAD print the same |
| The records the finding asked about, and the records the fix pass and the orchestrator changed since round 1's target, agree with HEAD | `git diff 8ea7cc7d1..HEAD -- agentory/threads/1796171342-a-work-item-with-no-round-is-timed/` | That diff; `git grep -n -F` over the work item's acted-on records for `not in`, `keep-1`, `seven`, `six`, `absence`, `mutat`, `bd7e8ae97`, `gate.md`, `Not verified`, a sample by contract rules 12 and 19 | holds: the keep file, the third row of *Judgments of the run*, the closed `## Not verified` row and `trail/gate.md` each agree with HEAD. No other statement of a fact the fix pass changed stands in those records |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* owns the moment for both routes. The drain, the review skill's opening and the verify section cite it. The texts that only describe the broad run's moment use "once the build and any review rounds have ended". The policy root's two sentences go to `## Rule changes`. `README.md` and the `pr.md`-by-first-round texts are out of scope | The issue's *Asked*, *Rewritten in place, not added to* and both *Done when* lines. The diff. `frame/plan.md`, whose A1, A7, A12 and A16 to A18 the phase record follows | none. The frame read against itself states no fact in two places that disagree. Its tree statements (G5 to G10) are dated to the framer's commit |
| the build | The three texts and the class of *Scope* item 5 are rewritten in place. Five cases hold them, each seen red. The phase's search exits 0. The help texts and suites pass | The diff, the re-runs above, the design's *Scope* items 1 to 7 and `## Removes` | none that changes an act. Two sentences are read loosely. `trail/phases/phase-1.md:23` says the six absence assertions "printed seven lines", but they printed five of the seven, and the other two are case docstrings that stay in `frame/keep-1.txt`. A phase record is not among the records a later step acts on. `gaps.md` *Not done* says of `docs/running/the-broad-gate.md` and the gate's docstring "the sense is the same". That reads true of the policy in force, the baseline plus `## Rule changes`, which `frame/plan.md` A12 states |
| the last round | Three `should` findings, each closed: 1 and 2 by `114056261`, 3 by `962a76a42`. The other confirmations hold at `8ea7cc7d1` | The re-runs above. Findings 1 and 2 are confirmed here, and finding 3's records-only close was read here | none |
| the changelog | A no-round work item now has a moment for its drain, its gate file and its broad run. Step 2 stays the one owner, and the three texts cite it. The descriptive texts and both help texts carry the phrase. The policy root changes at the settle | The diff, line for line; the issue | none |
| the orchestrator's part of the pull request body | `Closes #1710`, the `fix:` judgment and its grounds, and the `gaps.md` *Not done* note that the policy root's two sentences wait for the settle and the READMEs narrate the chain route | `frame/plan.md` *Judgments of the run*, `gaps.md`, the tree. Each quote stands word for word at its coordinate | none that changes an act. The quoted note says the policy root "still says "after the review rounds settle" in its two sentences". The first sentence says exactly that, and the second says "once the rounds settle". Both are round-only, as the note means, and the settle reads the `from` values of `## Rule changes`, which match word for word |

The routing grounds (`routing.md` *Why this way*) describe a change to text
in several files that orchestrators act on, and the diff is that: prose,
two help strings and the cases that hold them. `routing.md` answers
`Implementation` with `crafter`, and phase 1, whose Status cell holds
`a22e2b487`, has `trail/phases/phase-1.md`. `gaps.md` `## Not verified` holds
one row, now closed. `frame/plan.md` *Overlap with the release* orders #1739
to merge first. #1739 is not on the base at `25c8efa25`, and that order is
the orchestrator's to keep at the merge into the release branch, not a claim
HEAD contradicts.

```iadd
target: db1943c3f against 25c8efa25
confirms: round-1#1
confirms: round-1#2
Verdict: cleared
```

## Re-inspection at `7252db05f` against `313a92766`

The block above lapsed when `bb92cd022` touched `frame/keep-1.txt`. The base
`release/next` now resolves to `313a92766` through `release/next@{upstream}`.
That commit is the squash of #1739, PR #1773. Since `db1943c3f` the branch
carries four commits:
- `531cc2282`, the earlier `inspection.md`;
- `f3a2f071f`, a merge of `313a92766`, whose `git show --remerge-diff
  --ignore-submodules=none --name-only` names no path;
- `bb92cd022`, the crafter's integration, which touches `frame/keep-1.txt` and
  `trail/phases/phase-1.md` alone;
- `7252db05f`, the broad run's record.

`git diff --name-only 313a92766...HEAD` outside `agentory/` lists the same
files `25c8efa25...db1943c3f` listed, so the branch's own diff is unchanged.
`db1943c3f..HEAD` outside `agentory/` changes only the files #1739 brought:
`skills/code-review/scripts/chain_check.py`, `tests/skills/test_broad_gate.py`
and `tests/skills/test_chain_check.py`. The runs below were taken in the
scratch clone, checked out at `7252db05f`.

### Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The newest broad run stands at HEAD or is followed by the work item's records alone | `trail/gate.md`, its last block | `git log --ignore-submodules=none --no-merges --name-only bb92cd022..HEAD ^313a92766` | holds: `bb92cd022` is an ancestor of HEAD, and the one commit after it, `7252db05f`, touches `trail/gate.md` alone. No line names a file `failing in one run of two` |
| The body's copy of the records is what the records give at HEAD | the body file the orchestrator names | `agentic pr-body <item> --body <file> --base 313a92766 --check` | holds: exit 0 |
| The broad run passed at `bb92cd022` against `313a92766` | `trail/gate.md`, its last block | Read the orchestrator's `gate2.log` under the work item's scratchpad | holds: `BROAD GATE PASSED ... @ bb92cd022 against origin/release/next @ 313a92766`, 6231 passed and 11 skipped, chain exit 0, exit 0. No broad run was taken here (contract rule 2) |
| The phase's search prints nothing against the keep file after the merge, and the line `bb92cd022` adds is the one the merge brought | `trail/phases/phase-1.md`, the paragraph `bb92cd022` adds; `frame/keep-1.txt` | The search of `frame/plan.md` *Phases* from the top level at HEAD; `git grep -n -F 'a change after the last round, and files that are no round' -- tests` | holds: nothing printed, `diff` exit 0. The fixture line stands once, at `tests/skills/test_chain_check.py:5950`. It names a commit a fixture makes after the last round record, the first kind of `frame/design.md` *Scope* item 8's table |
| The cases in the files the merge touched, and the five new cases, pass at HEAD | `trail/phases/phase-1.md:27`; `trail/rounds/round-1.md` findings 1 and 2 | `bin/test tests/skills/test_broad_gate.py tests/skills/test_agentic.py tests/test_run_tests.py tests/text/test_broad_gate_rule.py tests/text/test_the_rules_have_one_owner.py -q`; `bin/agentic gate --help` | holds: 777 passed, 1 skipped. The description still opens "The one broad run, once the build and any review rounds have ended:" |
| The closes the earlier block confirmed still hold | the `confirms:` lines of the block above | The search above, which would print finding 1's removed assertion in `tests/skills/test_broad_gate.py` if the merge had brought it back; `python3 skills/code-review/scripts/chain_check.py --baseline 313a92766 --root <clone> --inspecting` | holds: the search exits 0, and the cases of finding 2 pass in the run above. The merge touched no line of `tests/text/test_broad_gate_rule.py` or `tests/skills/test_agentic.py`, so the red and mutant runs above still describe them. The check exits 0, names no finding with `CONFIRMATION_OWED` and reads the inspection as lapsed by `bb92cd022` alone |

### The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | As in the earlier table. *Overlap with the release* orders #1739 to merge first, and puts its integration of the test file and a re-run of the search inside this item | The base: #1739 landed in `313a92766` before this branch's merge, and the integration was one keep line and a re-run of the search | none |
| the build | `trail/phases/phase-1.md` adds that the merge brought one fixture line, which the search printed once and which now stands in the keep file | The search and the grep above | none |
| the last round | As in the earlier table | The re-runs above | none |
| the changelog | Unchanged since the earlier block | The diff, which is unchanged outside the records | none |
| the orchestrator's part of the pull request body | Unchanged `pr.md` | The body check above | none. `gaps.md` `## Not verified` still names the run at `bd7e8ae97`, and that run block still stands in `trail/gate.md`. The run after the merge is the newer block beside it, which the body's copy of `trail/gate.md` carries |

```iadd
target: 7252db05f against 313a92766
confirms: round-1#1
confirms: round-1#2
Verdict: cleared
```
