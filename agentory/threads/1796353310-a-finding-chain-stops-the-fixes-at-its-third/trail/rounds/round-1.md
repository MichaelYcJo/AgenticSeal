# Review round 1: 1796353310-a-finding-chain-stops-the-fixes-at-its-third

```iadd
target: 2bd5531f4 against release/next
```

The round reviewed the branch against its base, `f05a03845` on the release branch. The range is the phase 1 range `737516311..2bd5531f4` plus the routing and frame commits before it. This is the first round, so no fact was carried from an earlier one. Every verdict below was reached at `2bd5531f4`, in a `git clone --no-local` of the branch worktree.

Stage 1 compared the build with these: the policy clauses `frame/design.md` *Grounding* names, the *Scope* items, the rows S1 to S10, the handover H1, and the `chosen` rows A1, A4, A8, A10, A11, A12, A15 and A16. Stage 2 covered these axes: inputs, exclusions and boundaries, error paths and response shape. For this change, inputs means a reference to a later round, the same round, a round with no finding or a refused finding. Boundaries means a chain of two, three and four findings, and a tie. The response shape is the notice's message, path and line. The round also read which runs print the notice, and the order of the orchestrator's steps around the fix pass. Concurrency and security add nothing here: the module is a pure function over findings the record reader has already parsed. It opens no file and crosses no process boundary.

## Findings

### 1. No case shows that a finding the record reader refused joins no chain, which S6 promises

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_chain_check.py:6187`, `tests/skills/test_chain_check.py:6468`
evidence: executed `bin/test tests/skills/test_tmp_chain_probe.py -q -p no:xdist -s` at the target and again with `chain_check.py#finding_of` returning a finding whose blocks it refused; read `agentory/threads/1796353310-a-finding-chain-stops-the-fixes-at-its-third/frame/design.md:60`, `agentory/threads/1796353310-a-finding-chain-stops-the-fixes-at-its-third/trail/phases/phase-1.md:19`, `skills/code-review/scripts/chain_check.py:892`
```

Why it matters: S6 (`frame/design.md:60`) promises that a finding the record reader refused joins no chain. Its *Verifiable how* cell names the module's case. The build says, in `trail/phases/phase-1.md:19`, that `chain_check.py#round_of` hands the module no refused finding, so the module's cases cannot hold it, and that "The entry-point cases do not hold the refused finding either." That claim is correct. The three `test_chain_notice_*` cases (`tests/skills/test_chain_check.py:6449`, `:6468` and `:6477`) build every round 3 finding as one the reader reads. No case in `tests/skills/test_chain_check.py` asserts that a refused finding is left out of `round_read`'s list, either. So no test holds this part of the promise.

The code keeps the promise today. This round's probe built round 3's finding with a `reopens: round-2#1` line and a second finding block. The reader refused it, the run exited 1 and no notice printed. The case can also fail. With the guard in `chain_check.py#finding_of` changed so that a finding with errors is still returned, the same probe printed `` `round-3#1` a chain of findings joined by reopens: or recurs: lines has reached its third finding: `round-1#1`, `round-2#1`, `round-3#1` `` and failed. The notice then named a chain built through a finding the check had refused. That is the defect S6 rules out, and nothing in the suite would catch it coming back.

The fix belongs beside the three entry-point cases, where `three_rounds` already builds the records. The frame's S6 *Verifiable how* cell, which names the module's case, is the orchestrator's to fold. The fix pass does not edit it.

```python
# tests/skills/test_chain_check.py, in three_rounds: the docstring's last
# sentence and the third branch.
    """Three round records of the branch's work item, committed with the
    closing records naming HEAD: round 1's finding fixed, round 2's
    reopening it and fixed, and round 3's finding as THIRD says, a
    `reopens:` line naming round 2's finding, that line in a finding the
    reader refuses for a second finding block, or a confirmation of it."""
    ...
    if third == "reopens":
        body = record(code, [finding(1, "deferred #9", reopens="round-2#1")], n=3)
    elif third == "refused":
        reopened = finding(1, "deferred #9", reopens="round-2#1")
        second = block("severity: must", "location: `f.txt:1`")
        body = record(
            code,
            [reopened.replace("\nWhy it matters.", second + "\nWhy it matters.", 1)],
            n=3,
        )
    else:
        body = record(code, confirmations=confirm("round-2#1"), n=3)

# tests/skills/test_chain_check.py, Test_records, after
# test_chain_notice_prints_no_notice_for_a_finding_reopened_once.
    def test_chain_notice_prints_no_notice_for_a_finding_the_reader_refused(
        self, branch, ready, capsys
    ):
        """S6 of #1829: round 3's finding reopens round 2's and holds a
        second finding block, so the reader refuses it, and the chain it
        would have ended stops at two findings."""
        root, code = branch
        three_rounds(root, code, "refused")
        status, out = check(root, capsys, "--worktree")
        assert "reached its third finding" not in out, out
        assert status == 1, out
```

The fix pass shows the new case red with only the guard it names removed. That guard is the `if errors:` return of `chain_check.py#finding_of`. The fix pass then reads the failing line for the notice, as contract rule 15 asks.

```iadd
verdict: fixed 23681e418
answer: The paste-ready fix was applied as written in `tests/skills/test_chain_check.py`: `three_rounds` gains the `refused` branch, and `test_chain_notice_prints_no_notice_for_a_finding_the_reader_refused` asserts no notice and exit 1. The frame part, S6's cell and *Scope* item 4, was carried by the fold b02e02dbf, which this pass built to. Seen red with only the guard it names changed: `agentic mutate skills/code-review/scripts/chain_check.py` replacing the `if errors:` of `finding_of` with `if errors and not finds:` makes the case fail at its notice assertion, `'reached its third finding' is contained here: ... `round-1#1`, `round-2#1`, `round-3#1``, the notice for the refused finding; the tool restored the file. The class: the entry-point cases are the only place a refused finding reaches the chain, and `lib/finding_chain.py` is handed no refused finding, so no other case owes one. `trail/phases/phase-1.md` carried two claims the round found false, that the entry-point cases hold no refused finding and that the reopened-once case was shown red by the `WORKTREE` and `problems` mutants; both now say what was run. `gaps.md` held neither sentence and is unchanged.
```

## Confirmations

What matched: H1, word for word. `lib/finding_chain.py#chains` joins a finding to the findings its `reopens:` and `recurs:` lines name in an earlier round. It keeps the longer joined chain and reads no `regression:`, `severity:`, `verdict:` or `kind:`. `notices` gives one entry for each finding that ends a chain of `THIRD` or more, at `here.path` and `f.heading_line`. The message holds the finding, the constant `REACHED` (which matches H1's words exactly), and the chain oldest first joined by `, `. The `: ` between the constant and the chain is L1's to choose. Executed: `bin/test tests/lib/test_finding_chain.py tests/text/test_review_axes.py -q` (46 passed) and the three `test_chain_notice_*` cases (passed).

What matched: *Scope* item 2 and S8. The call stands under `if WORKTREE and notices is not None` (`skills/code-review/scripts/chain_check.py:1671`), inside `records`, which `main` calls only for a declaration whose `Review` row answers the review chain. `skills/verify/scripts/broad_gate.py:393` runs the check with `--inspecting` and without `--worktree`, so the broad gate's run prints no notice. Read. Both of the module docstring's hunks, the `FINDING_CHAIN_READER` constant and the call were opened. These are the four hunks the crafter's hand-back left unopened.

What matched: the subject stands in its own module (A16 and A17). The chain logic is in `lib/finding_chain.py`. `chain_check.py` adds one constant and one call, which is wiring. Read.

What matched: *Scope* item 3. The paragraph at `skills/code-review/orchestration.md:272-299` holds each fact item 3 lists, and the row of signals at `:223` keeps every earlier signal and adds the chain. Executed: `test_the_orchestrator_stops_the_fixes_at_a_chains_third_finding` passes at the target. It fails on the row assertion against `f05a03845`'s `skills/code-review/orchestration.md`. So its docstring's claim "Seen red against the file before the row and the paragraph were written" holds, even though the phase record says the case was written after the text.

What matched: the claim that A11 and *Scope* item 3 disagree. A11 says "never rung 4 alone" and the paragraph, like *Scope* item 3, says "never rung 4". Rung 4 of `docs/running/the-run.md` *The run* is "the round record alone, and the pull request body". Both wordings rule out the same home, so an orchestrator acting on either does the same thing. The paragraph's "never a fix" is wider than A11's "never a fix the core's row gives to the inspector". It matches *Scope* item 3, and no reader of A11 acts otherwise. Read. No finding.

What matched: the claim that S6's `confirms:` part has no case. A `confirms:` line stands in a confirmation block outside every finding. `round_read` hands it to `Round.confirms` and never to a finding (`skills/code-review/scripts/chain_check.py:789`), so it cannot end or join a chain. The reopened-once entry-point case runs exactly that record. Read. The refused-finding part is finding 1.

What matched: the claim about `b6fe282a1`. Its diff removes the `said[1] is None` guard from `lib/finding_chain.py` and adds the case for a same-round reference to `tests/lib/test_finding_chain.py`, and its message names neither. The phase record states it. The guard's removal is sound: `lib/fields.py` spells `reopens:` and `recurs:` only as `round-<N>#<n>`, and `ended` holds no key without a finding number. Read. A commit message is no record a later step acts on, so this is no finding.

What matched: the phase record's seen-red claim for `test_chain_notice_prints_no_notice_for_a_finding_reopened_once`. The claim is that `agentic mutate` showed this case red, once with the `WORKTREE` condition removed and once with the notices routed to `problems`. Executed: with each of those two mutants in the clone, this case stayed green. The first mutant failed only `..._prints_none_without_worktree_...`, and the second failed `..._reopened_twice` and `..._prints_none_without_worktree_...`. With `THIRD = 2` in `lib/finding_chain.py`, this case failed. So the claim names the wrong mutants. The case can still fail, and it pins the threshold through the entry point.

What matched: the L4 sample. The crafter's keyword search did not list `skills/code-review/orchestration.md:340`: "A finding of that round that carries a `reopens:` line gets its fix pass". Read against the chain's stop, the paragraph opening **A row that judges the run excessive binds every row after it** governs it. That paragraph says "A later row spends no round on a finding that is not a `must`, whatever document it cites" (`:255`), and the new paragraph binds every later row by it. So an orchestrator under the stop defers a `should` that carries a `reopens:` line. The sentence states nothing new for this work to amend. Read. The keyword search is a sample (contract rule 12). The round's own search was the keyword `reopens:` in `skills/code-review/orchestration.md`, `skills/implement/orchestration.md` and `skills/implement/fix-pass.md`, and it is a sample too.

What matched: the order of the orchestrator's steps. The new paragraph has the orchestrator run the read "Once the orchestrator has committed a round's record, and before it obtains that round's fix pass". This agrees with `skills/code-review/orchestration.md:63` *A round's findings go where their `kind:` line sends them, before the fix pass*. The run also reads the working tree, so it does not depend on that commit. Read.

What matched: the records a later step acts on. `changelog.md` states the notice, its runs and what joins no chain as the code does. `gaps.md` `## Not verified` names the orchestrator for the broad gate and for S7's run on the real path, which S7's *Verifiable how* cell gives to the orchestrator, so the open row is no finding. `## Rule changes` holds one `change` whose `to` makes an issue the home of a finding that is not a `must`, as the paragraph does, and the installed check's `--worktree` run named no pin and no copy for it. `## Removes` and *Operational impact* answer each item of `CONTRIBUTING.md` *What a change to a gate must carry*: the failure direction, the prompt budget, the platforms not tested, what the notice reads and who judges it, and what goes in return. `docs/running/what-a-script-gates.md:92` lists no `--worktree` output among the runs its row covers, so leaving the notice off that row fits the row's scope. Read.

What matched: the test groups. `bin/agentic layout --pairs` names no pair holding a new case. Each new module case covers a join, a refusal or a length that no other case of its class covers. The three entry-point cases cover the notice under `--worktree`, its absence at two findings, and its absence without `--worktree`. Executed and read.

What matched: the narrow commands of the phase's *Verified by* cell. Executed at the target: the six test modules passed (526 passed, 18 skipped), `bin/agentic layout --check` exited 0, and `uvx ruff check` and `uvx ruff format --check` passed on the five Python files the phase touches. The suite is labelled `unverified` in `gaps.md`, with the orchestrator named, and that label is honest: no party has run the broad gate.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck at the target | `agentory/threads/1796353310-a-finding-chain-stops-the-fixes-at-its-third/gaps.md` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S7 on the real path: an orchestrator that meets a chain of three findings writes the stop row, gives an open `must` its fix pass and defers each other open finding to an issue | `skills/code-review/orchestration.md:272-299` | the orchestrator, at the next run that meets a chain, as the `gaps.md` row states |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_chain_probe.py -q -p no:xdist -s`, at the target | 3 passed. Round 3's finding with its `severity:` line removed and the same finding with a second finding block: the run exited 1 and no notice printed. The same finding as written: the notice printed |
| the same command, with `chain_check.py#finding_of` returning a finding whose blocks it refused | `test_tmp_second_block_refused_joins_nothing` failed: the run exited 0 and printed the notice at `round-3.md:9` naming `round-1#1`, `round-2#1` and `round-3#1` |
| `bin/test tests/skills/test_chain_check.py -q -p no:xdist -k chain_notice`, with `WORKTREE and` removed from the call in `records` | 1 failed (`..._prints_none_without_worktree_...`), 2 passed, among them `..._reopened_once` |
| the same command, with the notices extended into `problems` | 2 failed (`..._reopened_twice`, `..._prints_none_without_worktree_...`), 1 passed (`..._reopened_once`) |
| the same command, with `THIRD = 2` in `lib/finding_chain.py` | 1 failed (`..._reopened_once`), 2 passed |
| `bin/test tests/text/test_review_axes.py -q -p no:xdist -k chains_third`, with `f05a03845`'s `skills/code-review/orchestration.md` checked out | 1 failed: "skills/code-review/orchestration.md names no chain of findings as a signal" |
