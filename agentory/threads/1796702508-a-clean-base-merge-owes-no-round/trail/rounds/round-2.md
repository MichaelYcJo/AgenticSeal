# Review round 2: 1796702508-a-clean-base-merge-owes-no-round

```iadd
target: 279e3c15c, fixes ca0968a89..279e3c15c
```

This round verifies the fix pass `40789f505` and the orchestrator's record commit `279e3c15c` after it. Every coordinate below was opened at `279e3c15c` in a `git clone --no-local` of the branch worktree. The code reviewed stays inside `git diff ca0968a89 279e3c15c`. These facts were carried from round 1 and not established again: where `merge_owing`, `records`, `follows_reason` and `run_path.py#_asked` stand and what each is for; that each operation of `## Rule changes` states the code; and that the S-cases of phase 1 and phase 2 were seen red against `34f0d451e`. The fix diff touches none of them except `merge_owing` and `records`, which were read again in full. Every verdict below is this round's own. The repository declares no `agentory/parity.json`, so no comparison with an original is owed.

## Findings

### 1. The closing memo's row on git 2.30 to 2.35 is read as open, since its Item cell opens with `closed:` and not the word `closed`

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/gaps.md:9`
evidence: executed `python3 -c "import sys; sys.path.insert(0,'lib'); import gaps; print(gaps.check_file('agentory/threads/1796702508-a-clean-base-merge-owes-no-round/gaps.md'))"` in the round's clone at `279e3c15c`; read `lib/gaps.py:16-20`, `lib/gaps.py:163-176`, `lib/gaps.py:180-187`, `skills/settle/scripts/settle.py:1111-1117`, `skills/settle/scripts/settle.py:2098`
reopens: round-1#2
```

Why it matters: finding 2's close does not hold at the target. At `40789f505` the row named the orchestrator and the owner as its answerers, and the close's `answer:` describes that row. The orchestrator's commit `279e3c15c` then rewrote the row as closed on two stand-in cases. It wrote the Item cell as `closed: The git from 2.30 to 2.35 case, ...`. The memo's reader, `lib/gaps.py#closing_word`, splits the cell at whitespace and takes `closed:` as the first word. `closed:` is not `CLOSED` (`lib/gaps.py:52`, `lib/gaps.py:163-176`), so the row is read as an open row. Its second cell, "the orchestrator ran `bin/test ...`: 2 passed", is then read as the party who answers it. That cell is an account of a run already taken, and nobody answers it. The module docstring states this direction: "Anything unmarked counts open" (`lib/gaps.py:18-19`).

The run of `lib/gaps.py#check_file` over the memo at the target printed three open rows, at lines 7, 8 and 9, and one closed row, at line 10. That enumeration is whole for this memo, since the parser read every row of it. A search of the tree's memos for an Item cell opening `closed:` (`git grep -n -E "^\| closed:" -- 'agentory/threads/*/gaps.md'`) printed this row alone.

The readers act on the open row. `agentic unverified` counts it among the open rows. `skills/settle/scripts/settle.py:2098` holds the work item's directory while `lib/gaps.py#open_record_rows` lists a row of it, and the settle asks for a decision on a row the orchestrator meant as closed. So the old-git case comes back as an open question with no party to route it to, which is finding 2's symptom as the memo's reader sees it.

What the stand-in cases claim was checked and holds. The probe of `## Probes` made a clean merge of a moved base after the last round, with `--remerge-diff` replaced by an option git refuses. The records arm refused the last record once, saying the merge "cannot be read (fatal: unrecognized argument: --no-such-option)" and that a verifying round is owed. So the row's text is right, and only its closing word is misspelt. The fix touches that word and nothing else. The `answer:` of round 1's finding 2 still describes the row as it stood at `40789f505`. No check reads that answer, so this round names it here and opens no finding on it.

```markdown
| closed The git from 2.30 to 2.35 case, which `lib/gitcmd.py#OLDEST` admits: there every merge after the last round reads as one that cannot be read, so the records arm owes a round after a clean merge of the base. The suite ran on the macOS git of the build's machine only, and CI's runners carry a newer git | the orchestrator ran `bin/test "tests/lib/test_merge_resolution.py::Test_read::test_refuses_a_command_git_refuses_with_its_first_line" "tests/skills/test_chain_check.py::Test_records::test_refuses_a_merge_it_cannot_read_saying_why" -q` at `40789f505`: 2 passed. The first stands in for that git by having `--remerge-diff` refused, as git before 2.36 refuses it, and reads the merge as one that cannot be read; the second has the records arm refuse the last record for such a merge, saying why. So on such a git a clean merge of the base owes a verifying round, the cost and not a pass; no git from 2.30 to 2.35 ran |
```

```iadd
verdict: fixed 5849a7d06
answer: The Item cell of `gaps.md` row 9 now opens with the word `closed`, no colon, as `lib/gaps.py#closing_word` reads it; `gaps.check_file` on the file at 5849a7d06 lists rows 9 and 10 as closed and rows 7 and 8 as open. The row's text is unchanged.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `merge_owing` (`skills/code-review/scripts/chain_check.py:1153-1173`) returns one `(kind, merge, said)` for each merge that owes a round, oldest first, and an empty list where none does. `records` (`chain_check.py:1730-1764`) writes one refusal line per entry, and `held` reads `small and not owing`. `git grep -n merge_owing` at the target prints one caller, `chain_check.py:1733`, so the new list return reaches every reader. The docstrings that name `merge_owing` (`chain_check.py:82`, `chain_check.py:1668`, `chain_check.py:1690`, `lib/merge_resolution.py:9`, `tests/skills/test_chain_check.py:1671`) speak of a merge or each merge and stay true. `skills/code-review/orchestration.md:450` reads "naming each such merge". The fix replaces no mechanism, since it keeps the reading and changes only how many owing merges are kept. Each kind of merge the replaced lines decided is kept, as the probe shows: a merge resolved by hand and a merge of three parents after the last round were each named, and a clean merge between them was named on no line. Round 1's evidence probe, written again, now prints two lines, naming both merges. The new case `test_refuses_each_merge_resolved_by_hand_after_the_last_round` failed against `ca0968a89`'s `chain_check.py` with `assert 1 == 2` and passes at the target, as the close claims. The surviving mutant, the `continue` after an unread merge removed, is equivalent: each `Reading` that `lib/merge_resolution.py#read` returns with a `why` carries no path (`lib/merge_resolution.py:99`, `lib/merge_resolution.py:103-105`, `lib/merge_resolution.py:108`), so the branch the mutant falls into builds an empty `outside` and appends nothing. No surviving mutant is handed on. Executed and read, see `## Probes`.

```iadd
confirms: round-1#3
```
What holds: the changelog fragment (`changelog.md:3`) now says that where git does not start or does not finish while the base is read, or the base does not resolve, neither arm is asked. It says the round is drawn from the closes' words with a line on stderr where they draw it, and that no run of the gate to come is drawn, with no line. `run_path.py#_asked` (`run_path.py:934-962`) gives a `why` for each of those three causes. `_round_owed` (`run_path.py:965-990`) then takes `last_fix.owed` and writes `CHAIN_NOT_ASKED` only where that draws the round. `_gate_owed` (`run_path.py:1060-1078`) returns false and writes nothing. That is S9 of `frame/design.md`. Read.

What matched: the narrow modules of both phases, with the new case among them, passed at the target, 894 cases. The two tree-wide cases the caller named passed, 6 cases. `uvx ruff check` and `uvx ruff format --check` over `skills/code-review/scripts/chain_check.py` and `tests/skills/test_chain_check.py`, the code files the fix diff changes, ended clean. Executed, see `## Probes`.

What matched: the new case was read against its group in `Test_records`. It is the one case with two merges that owe a round, which no other case of the group holds. `bin/agentic layout --pairs` names it in no pair. Executed.

The `merge_owing` docstring line at `chain_check.py:1158` runs to 115 characters. `ruff.toml` selects no line-length rule and the formatter leaves docstrings as written, so no check refuses it, and this round opens no finding on it.

The fix diff does not change the frame, `routing.md` or `## Rule changes`. Its changes to the records a later step acts on are the changelog sentence of finding 3, read above, and the memo row of the finding above.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck at HEAD. The narrow modules of both phases and the two tree-wide cases passed, and ruff ended clean over the changed code files, but the suite stays `unverified` | the whole tree | the orchestrator, by its broad run |
| Whether a real git from 2.30 to 2.35 exits non-zero on `git show --remerge-diff`, which both the stand-in cases and this round's probe assume by replacing the option with one git refuses. No git of that range ran in the build, in round 1 or in this round | `lib/merge_resolution.py:106-108` | the orchestrator, who closed the row on the stand-in |
| What the records arm reads at the pull request's own merge ref, the commit CI checks out (S6), which no run reached | `skills/code-review/scripts/chain_check.py:1153` | the pull request's `hygiene` chain step, at the pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_broad_gate.py tests/text/test_the_rules_have_one_owner.py tests/lib/test_merge_resolution.py tests/lib/test_small_change.py tests/lib/test_merged_base.py tests/skills/test_pr_body.py tests/hooks/test_ask_under_automation.py -q`, in the round's clone at `279e3c15c` | 894 passed |
| `bin/test tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`, in the clone | 6 passed |
| `uvx ruff check skills/code-review/scripts/chain_check.py tests/skills/test_chain_check.py` and `uvx ruff format --check` over the same files, in the clone | all checks passed; 2 files already formatted |
| `git checkout ca0968a89 -- skills/code-review/scripts/chain_check.py`, then `bin/test tests/skills/test_chain_check.py -q -p no:xdist -k test_refuses_each_merge_resolved_by_hand_after_the_last_round`, then the file restored from HEAD, in the clone | 1 failed, on `assert len(lines) == 2` with `1 == 2` |
| `bin/test tests/skills/test_tmp_round2_probe.py -q -s -p no:xdist`, a probe with three cases: round 1's two merges resolved by hand; a merge by hand, a clean merge of a moved base and a merge of three parents; and a clean merge of a moved base with `--remerge-diff` replaced in `lib/merge_resolution.py#COMMAND` by an option git refuses | two lines naming both merges by hand; two lines, naming the merge by hand and the merge of three parents, and none naming the clean merge; one line naming the clean merge as one whose resolution "cannot be read (fatal: unrecognized argument: --no-such-option)", a verifying round owed |
| `python3 -c "...gaps.check_file(...)"` over this work item's `gaps.md`, in the clone | open rows at lines 7, 8 and 9; one closed row, at line 10; no error |
| `git grep -n merge_owing` and `bin/agentic layout --pairs`, in the clone | one caller of `merge_owing`, `chain_check.py:1733`; no pair names the new case |
