# Review round 2: 1796353312-the-pull-request-body-draws-the-path

```iadd
target: 3a3095b60, fixes 3a14a9299..3a3095b60
```

This is a verifying round. Its range runs from round 1's record, `3a14a9299`, to `3a3095b60`. It holds the framer's fold `e744b6011`, the fix pass `b5ad381cb` and `b89e1ea92`, the five close blocks `4a748a673`, and the merge of `origin/release/next` at `3a3095b60`. Since the range holds a merge of the base, the round followed `skills/code-review/merge-round.md`. It reviewed the branch's own commits, `git log --no-merges -p 3a14a9299..3a3095b60 ^a7563addb`, and the merge's resolution. `git show --remerge-diff 3a3095b60` printed nothing, so the resolution changed nothing. The work item was then held against the merged tree. The round worked in a fresh `git clone --no-local` at `3a3095b60` under its scratch directory. After the target, `0a7709a4d` rewrites `frame/plan.md` *Overlap with the release* and touches nothing else. The round read it outside its range. Its account of the merge matches the round's own: #1829 and this work both change only `chain_check.py` and `tests/skills/test_chain_check.py`, and the merge needed no hand resolution. The round opens no finding on it.

What the round carried from round 1: the coordinates of its five findings, and that the two overlapping files, `chain_check.py` and `tests/skills/test_chain_check.py`, merge without conflict. Every verdict below was reached again at the target. Round 1's probe rows were written again as `test_tmp_round2_probe.py` and run (Probes, rows 1 to 3). The narrow suites of `run_path.py`, `pr_body.py`, `chain_check.py`, `rule_cases.py` and `lib/finding_chain.py` passed at the merged target (597 passed). `ruff check` and `ruff format --check` passed over the three changed Python files.

The closes name four sentences of `trail/phases/phase-1.md` that HEAD makes false: the `fixed` field of `Step`, the marked-step sentence, the placement bullet and the severity bullet. The phase record is the build's account, which no later step acts on, so the round opens no finding on them. The close of finding 1 says a `WORKTREE` mutant survived until a case was added. The round ran that mutant, `WORKTREE` left as it stood, and `test_accepts_a_last_record_the_proofer_has_not_committed_yet` failed against it (Probes, row 6), so the claim holds.

## Findings

### 1. The command does not ask the chain check after a last round with no finding or only deferred ones, and marks the gate where a verifying round is owed

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/run_path.py:612-617`, `skills/code-review/scripts/run_path.py:533-541`, `tests/skills/test_run_path.py:208-316`
evidence: executed `bin/test tests/skills/test_tmp_round2_probe.py -q -s -p no:xdist -p no:randomly -k clean_or_deferred` (Probes, row 4); read `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:86`, `skills/code-review/scripts/chain_check.py:1681-1701`
reopens: round-1#1
recurs: round-1#1
```

Why it matters: the close of round 1's finding 1 does not hold for the whole class it names. Its `answer:` lists that class as the last record `fixed`, `rejected`, `deferred` or open. `run_path.py#flow` asks the chain check only where the last fix holds a `fixed` or a `rejected` close (`run_path.py:614`, `last_fix is not None and last_fix.owed`). So a last round with no finding is never asked about, and neither is one whose findings are all deferred.

The folded H1 (`frame/design.md:86`) says: "Whether a round is owed after the last round is the chain check's answer and no reading of a close's word." It also says the command asks "where each finding of the last round is closed and `inspection.md` holds no verdict block". A round with no finding meets that condition. The chain check owes a verifying round there too. Its records arm (`chain_check.py:1681-1701`) names the last record "behind HEAD … a verifying round is owed" where commits after the last record's `target:` touch code and are not small by count.

The probe tried both cases. In the first, a round had no finding and two code files were committed after its target. In the second, the round's one finding was closed `deferred #99`, with the same commits after it. In each case the arm printed "the last round's `target:` is behind HEAD: commit … touches `one.py` …; a verifying round is owed". In each case `agentic path` drew `round 1`, then `gate now`. This is a common state of a run. A clean verifying round is followed by a commit such as a fix from the orchestrator's real-path run. The person following the run is then told the run waits on the gate, while the chain check, which the orchestrator reads, owes another round.

The unit is `run_path.py#flow`, which round 1's finding 1 named. The frame says the next round is the chain check's answer, with the close's word only as the fallback where the check cannot be asked. The fix also used the close's word to decide whether to ask, and that is where this defect comes from. The fix pass owes the condition in `flow`, the docstring of `_round_owed`, and a case for each of the two closes.

```python
# run_path.py#flow: ask the arm once the last round was read and each of its
# findings is closed, a round with no finding among them.
    if rounds and not inspected:
        last_round, last_fix = rounds[-1]
        closed = last_round.ended and (last_fix is None or last_fix.ended)
        if closed and _round_owed(item, rounds, last_fix, notes):
            number = last_round.round_number + 1
            order.append(_step(f"round {number}", False, round_number=number))

# run_path.py#_round_owed(item, rounds, last_fix, notes): the docstring's
# first sentence reads "after the last of ROUNDS, whose findings are each
# closed, a round with no finding among them"; where the arm cannot be
# asked, the closes' words answer, and only a drawn round is said on stderr:
    fallback = last_fix is not None and last_fix.owed
    if fallback:
        notes.append(CHAIN_NOT_ASKED.format(why=why))
    return fallback

# tests/skills/test_run_path.py, Test_flow:
    @pytest.mark.parametrize("close", [None, "deferred #99"])
    def test_accepts_the_next_round_after_a_last_round_with_nothing_to_fix(
        self, repo, close
    ):
        """S3, H1: a last round with no finding, or with each one deferred,
        and commits after its target that touch code and are not small by
        count, is owed a verifying round by the chain check, so the next
        round is the marked step."""
        base = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(repo, "built.py", "x = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "the build")
        target = git(repo, "rev-parse", "HEAD").stdout.strip()
        findings = [] if close is None else [{"verdict": close}]
        record = round_record(target=target, base=base, findings=findings)
        item = build(repo, phases=[1], rounds={1: record})
        for name in ("one.py", "two.py"):
            write(repo, name, "y = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "code after the last round")
        assert "round 2 now" in [n for _i, n in labels(item)]
```

```iadd
verdict: fixed 85b7376c7
answer: `run_path.py#flow` asks the chain check once the last round was read and each of its findings is closed, a round with no finding among them: `closed = last_round.ended and (last_fix is None or last_fix.ended)`, the condition the round's paste-ready fix gives. `_round_owed` takes the last fix; where the arm cannot be asked, the closes' words answer, true only where a close reads `fixed` or `rejected`, and only then does stderr say the chain check was not asked, so a round with no finding or with each finding deferred draws no round by the close's word and prints nothing. The class is every state of the last round that reaches this condition: no finding, each finding `deferred`, `fixed`, `rejected`, a mix, an open finding (the fix's marked step, as before), a round its reader refuses (no ask), with a verdict block (no ask), the arm asked and not asked. `Test_flow` holds the two new parametrised cases, each over a no-finding round and a `deferred #99` round, one with the arm asked (`round 2 now`, no stderr line) and one with the base unresolved (no round, no line), beside the `fixed`, `rejected`, small-by-count, verdict-block, uncommitted-record and newest-base cases of round 1's fix pass. Mutants of `agentic mutate` over `run_path.py` with `bin/test tests/skills/test_run_path.py -q -x`, each red: the old condition restored in front of the ask (`last_fix.owed`); `closed` demanding a fix step; the fallback answering true; the note written whatever the fallback gives. No sentence of a phase record or of `gaps.md` says less than HEAD: `trail/phases/phase-1.md` is already named in round 1's closes, and the changelog fragment states the rule this fix holds the code to. No frame change was needed, as the round says.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: a change of the frame now follows the latest phase whose `Status` cell is a commit, or the latest round's unit, whose commit its history holds, as the folded S7 states (`run_path.py#_phases`, `#_frame_steps`, `#flow`). On this branch at the target, `agentic path` with no argument draws `5 phase 1`, `6 frame changed 494ee64c5`, `7 phase 2`, and later `10 frame changed e744b6011` after `9 fix 1` (executed, Probes, row 7). `test_accepts_a_change_after_a_phase_placed_after_the_phase_its_status_names` holds the phase case, and the round case still stands (read, and run in the narrow suites).

```iadd
confirms: round-1#3
```
What holds: `findings?` counts `must`, then `should`, each left out at zero. A severity that opens with neither word is counted in neither and named on stderr (`run_path.py#_round`, `SEVERITIES`). Round 1's probe, written again, drew `d4 -->|"yes"| e4` for `must"x` and `높음`, with no word of either in a label (executed, Probes, row 3). `test_accepts_the_counts_of_must_and_should_in_that_order` and `test_refuses_to_count_a_severity_that_opens_with_neither_word` hold the order, the zero count and both words (read).

```iadd
confirms: round-1#4
```
What holds: `test_accepts_a_change_of_the_frame_with_its_edge_back` holds the `frame changed` step and its edge back in the section. The mutant from round 1, `section` dropping each `frame changed` step, failed that case and only that case (executed, Probes, row 5).

```iadd
confirms: round-1#5
```
What holds: the fold took another fix than round 1's. `run_path.py#_phase_header` reads a `## Phases` table whose header opens with `Phase` and holds `Status`, with or without `Stands on`. So the plan of the inspector cases is read, and no class is left standing. `git grep -F 'phases not read'` over `evals` and the body fixture of `tests/skills/test_pr_body.py` printed nothing at the target. The five scaffolds now draw `4 round 1` after `3 phase 1` (executed). `agentic path` over `1796021870-a-frame-states-the-plan`, whose plan lacks `Stands on`, prints no stderr line (executed, Probes, row 8). `test_accepts_a_plan_whose_phase_header_lacks_the_stands_on_column` and `test_refuses_a_phase_table_with_no_status_cell` hold both shapes (read).

What holds of round 1's finding 1, which is reopened above for the class it left: the two cases round 1 named are now drawn right. A last round whose finding is closed `rejected` draws `round 2 now`, and the arm is asked with no stderr line. The cleared case, a `fixed` close with a gate run block and `Verdict: cleared`, draws no next round and marks nothing (executed, Probes, rows 1 and 2). `agentic path` over `1796021870-a-frame-states-the-plan` draws `21 fix 6`, `22 gate`, `23 inspection` and no `round 7` (executed, Probes, row 8). A run that asks the chain check writes nothing and prints nothing on stderr (executed, Probes, row 9).

What matched: the merged tree contradicts no unit of the diff and no record a later step acts on. #1829 adds to the records arm a notice under `--worktree` (`chain_check.py:1673-1674`). `run_path.py#_round_owed` runs that arm under `WORKTREE` and passes an empty list for notices. The notice goes to that list and does not change which problems the arm returns (read). #1830 changed `agents/inspector.md` and the placeholder of `templates/records/sdd-plan.md`, and the table header `_phase_header` reads is unchanged (read).

What matched: the changelog fragment's first bullet and the plan's four new rows of *Alternatives considered* state the folded H1, S3 and S7 (read). The fragment's "the next round where the chain check owes a verifying round" is the rule that finding 1 of this round holds the code to.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's page and a Markdown preview render the Mermaid block | `gaps.md` rows 1 and 3; `frame/questions.md` Q2 | the person of Q2 |
| The `tests` workflow's Windows and Linux legs, now also over `_round_owed`, which runs the chain check's records arm and git in a temporary repository | `gaps.md` row 2 | the orchestrator |
| The pull request's check over a body with the section at GitHub's merge ref | `gaps.md` row 4 | the orchestrator, from the pull request's own `hygiene` run |
| How the inspector cases behave in the real eval harness with the regenerated scaffolds | `evals/behaviour/inspector/` | the orchestrator, where it runs the inspector cases |
| The broad gate, which no record of this range claims as run | `gaps.md` `## Not done` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2_probe.py -q -s -p no:xdist -p no:randomly`, case 1: one round whose finding is closed `rejected` | `routing`, `frame`, `phase 1`, `round 1`, `fix 1`, `round 2 now`, `gate`, `inspection`; no stderr line |
| the same run, case 2: a round closed `fixed abcdef2`, a gate run block and `Verdict: cleared` | `routing`, `frame`, `phase 1`, `round 1`, `fix 1`, `gate`, `inspection`, with no step marked |
| the same run, case 3: a round with `severity: must"x` and `severity: 높음`, through `section` | the section held `d4 -->\|"yes"\| e4`, and neither word |
| the same file, `-k clean_or_deferred`: a last round with no finding, then one whose finding is closed `deferred #99`, each followed by a commit of two code files; `flow` and `chain_check.py#records` under `WORKTREE` with the record's base | each drew `round 1` then `gate now`; for each the arm printed "the last round's `target:` is behind HEAD … a verifying round is owed" |
| `run_path.py#section` patched to drop each `frame changed` step, then `bin/test tests/skills/test_run_path.py -q -p no:randomly`; file restored | 1 failed, 55 passed: `test_accepts_a_change_of_the_frame_with_its_edge_back` |
| `run_path.py#_round_owed` patched to leave `CHAIN.WORKTREE` as it stood, then the same run; file restored | 1 failed, 55 passed: `test_accepts_a_last_record_the_proofer_has_not_committed_yet` |
| `python3 skills/code-review/scripts/run_path.py` with no argument, on this branch at `3a3095b60` | exit 0, no stderr; `3` and `4` `frame changed`, `5 phase 1`, `6 frame changed 494ee64c5`, `7 phase 2`, `8 round 1` with `yes: 5 should`, `9 fix 1`, `10 frame changed e744b6011`, `11 round 2 now`, `12 gate`, `13 inspection` |
| `python3 skills/code-review/scripts/run_path.py agentory/threads/1796021870-a-frame-states-the-plan` | exit 0, no stderr; `21 fix 6`, `22 gate`, `23 inspection`, and no `round 7` |
| the same probe file, case 4: `run_path.main` over a work item whose last pass owes a verifying round, the directory and `git status` compared before and after | nothing differed, stderr empty, `round 2 now` printed |
