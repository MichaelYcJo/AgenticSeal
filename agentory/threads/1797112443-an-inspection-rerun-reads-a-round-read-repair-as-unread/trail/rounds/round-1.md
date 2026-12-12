# Review round 1: 1797112443-an-inspection-rerun-reads-a-round-read-repair-as-unread

```iadd
target: a64f600d4 against release/next
```

## Findings

### 1. In local mode a run after a verdict block still reads a repair a verifying round read as a fix no round read

```iadd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:378`, `agents/inspector.md:384`, `tests/behaviour/test_the_inspector_inspects.py:875`
evidence: executed `sh <scratch>/test_tmp_local_mode_listing.sh`; read `agents/inspector.md:348`, `agents/inspector.md:378`, `skills/core/SKILL.md:20`, `skills/implement/SKILL.md:80`, `skills/code-review/orchestration.md:460`
```

Why it matters: #1954's *Done when* asks that "a run whose newest block's target precedes a round record's target audits as a first run does". The issue names no mode. The new sentence at `agents/inspector.md:378` detects that case by one signal only: a commit that the rule's first command lists touches a path under `agentory/threads/<item>/trail/rounds/`. In local mode the records root stands under the common git directory, and its files are never committed (`skills/core/SKILL.md:20`, `skills/implement/SKILL.md:80`). The same holds for a repository whose own `agentory/` belongs to something else. So the listing never prints a round record there, and the new condition never fires.

The probe built a branch whose root stands under the git directory. It held a verdict block at the build commit, a repair commit after it, and a `round-2.md` written for that repair. The rule's first command printed the repair commit with `code.txt` alone, and exited 0. So the run takes the re-run reading of `agents/inspector.md:348` to `:353`. That reading judges the repair, which touches a path outside `agentory/threads/<item>/`, against the two judged clauses of *A small change*, and it opens no round record. This is the defect #1954 reports, unchanged for this mode. Local mode is no edge the inspector can skip: `skills/code-review/orchestration.md:460` states that there "the check judges no work item, the inspector and the orchestrator hold all four rows". So no `chain_check.py` run catches the round's unread closes.

The build follows the frame here. `frame/design.md` *Data & interfaces* H1 and the `chosen` row of `frame/plan.md` *Alternatives considered* fix the condition as the listing, and neither weighs a root that no commit holds. Scenario A1 says "the round's record committed", so no acceptance row covers this mode. In shared mode the change does what the issue asks, as the confirmations below say.

The fact this finding corrects is "a round record after the block shows in the listing". `git grep -n -F 'trail/rounds/' -- agents/inspector.md tests/behaviour/test_the_inspector_inspects.py agentory/threads/1797112443-an-inspection-rerun-reads-a-round-read-repair-as-unread/` printed these statements of it: `agents/inspector.md:380`, `tests/behaviour/test_the_inspector_inspects.py:878` and `:891`, the work item's `changelog.md:3`, `frame/design.md:50` (A3) and `:57` (H1), `frame/plan.md:13` (the `chosen` row) and `frame/questions.md:6`. The `## Scope` *Out* bullet of `frame/design.md` on "The re-run's reading where no commit since the block touches a round record" states the same fact in other words. The search is a sample under contract rules 12 and 19. The snippet below covers the definition and its case. The frame statements are the orchestrator's to correct by a correction row. The `changelog.md` sentence ending "A run with no round record since the block reads as it did" gets one added clause, which the fix pass owes.

```markdown
<!-- agents/inspector.md, after "The same holds where that command exits non-zero." -->
The same holds where the records root stands under the common git
directory, as in local mode, since no commit holds a round record there and
the listing cannot show one.
```

```python
# tests/behaviour/test_the_inspector_inspects.py,
# test_a_run_after_a_round_read_repair_audits_as_a_first_run_does,
# one more fact in its tuple, and the docstring naming the case:
            # A root no commit holds, where the listing shows no round record.
            "The same holds where the records root stands under the common git "
            "directory, as in local mode",
```

```markdown
<!-- changelog.md, the last sentence of the ### Fixed entry -->
A run whose records root no commit holds, as in local mode, audits as a
first run does too. A run with no round record since the block reads as it did.
```

```iadd
verdict: fixed f16a30062
answer: Applied the paste-ready fix as written after reading it against H1 and the correction row ef7b8076d. It names no count and no universal, and the sentence holds in either records root. agents/inspector.md gains "The same holds where the records root stands under the common git directory, as in local mode, since no commit holds a round record there and the listing cannot show one", and the case gains that fact and its docstring names round-1#1. The changelog fragment gains the local-mode sentence, and a later commit adds it to the process row. The fix adds a sentence to a body and replaces no mechanism, and needs no unit. Shown red with agentic red --from a64f600d4 on agents/inspector.md, failing on the new local-mode fact. After the commit, bin/test tests/text tests/behaviour -q gave 1228 passed, 23 skipped. The sample git grep -n -F 'trail/rounds/' over agents/inspector.md, the test file and the work item still prints the rule at line 380 and the case, which state the shared-mode condition and stand beside the local-mode clause, round-1.md and the frame lines the correction row of ef7b8076d states. The range read is agentic range from a64f600d4, read to its last line; the sample of other statements is not whole. No gap of the frame was filled.
location: `agentory/threads/1797112443-an-inspection-rerun-reads-a-round-read-repair-as-unread/changelog.md`
```

## Confirmations

What matched: whether the change does what the issue asks in shared mode. A commit after the block that adds or changes a round record now sends the run to steps 2 to 4 whole. Step 4 judges only the commits after the last record's `target:` against the judged clauses (`agents/inspector.md:224` to `:227`), so a repair before the verifying round's `target:` is not judged as a fix no round read. Step 4 carries a `confirms:` line only for a finding of the last record (`agents/inspector.md:203`). The check refuses a `confirms:` line that names an earlier record (`skills/code-review/scripts/chain_check.py:1862` to `:1874`). Read at `agents/inspector.md:378` to `:386`. Local mode is finding 1.

What matched: whether what worked before still works. A run whose listing shows no round record takes the re-run reading as it did at `5f6a980a7`. The rule's earlier sentences are unchanged apart from the exception clause at `agents/inspector.md:338`. `bin/test tests/behaviour/test_the_inspector_inspects.py -q` passed 38 cases in the clone, the cases that pin the re-run reading among them (executed). Every place that cites the rule, which are `agents/inspector.md` steps 2 and 4 and `skills/code-review/gate-to-pull-request.md:164` and `:242`, still reads true. A first run reads the whole diff (read).

What matched: whether the tests protect the change. `agentic red --from 5f6a980a7` showed the new case red against the definition at the base. It failed on its first fact, the condition (executed). The diff splits no module and removes, moves or narrows no test, so it touches no seam that this round breaks. The line-wrap module and the script-reach module, which the phase record names as checks the first wording failed, passed in the clone (executed).

The round carried two facts from `frame/design.md` without re-establishing them. G4: in shared mode the rule's first command prints a round record a commit after the block wrote or changed. G5: the counts of verdict-block pairs.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The run on the real path in the *Verified by* cell of `frame/plan.md` *Phases* row 1: an inspector carrying the branch's definition, spawned at a repository built as G4's probe built one. The row stands open and names the orchestrator, as the cell gives it | `gaps.md` *Not verified* | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The broad gate. The build hands it over as `unverified`, naming the orchestrator, and that label is honest. The phase record's `tests/text tests/behaviour` run is no broad gate run and claims to be none | `gaps.md` *Not verified* | the orchestrator, contract rule 2 |

## Probes

| Command | Result |
|---|---|
| `bin/agentic red --from 5f6a980a7 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k round_read_repair" agents/inspector.md` | red: exit 1 with `agents/inspector.md` as `5f6a980a7` holds it, failing at `tests/behaviour/test_the_inspector_inspects.py:904` on the condition's fact; exit 0 at `a64f600d` |
| `bin/test tests/behaviour/test_the_inspector_inspects.py -q` | 38 passed |
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py -q` | 117 passed, 22 skipped |
| `sh <scratch>/test_tmp_local_mode_listing.sh`: a branch with its root under the git directory, a verdict block at the build commit, a repair commit, then `round-2.md` written under the root | the rule's first command printed the repair commit with `code.txt` alone and exited 0; `round-2.md` stood on disk and in no commit |
