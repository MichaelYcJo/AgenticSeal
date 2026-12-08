# Review round 1: 1796702508-a-clean-base-merge-owes-no-round

```iadd
target: aea87effd against 23ece0501
```

This is the first round, so no fact was carried from an earlier record: every coordinate below was opened at `aea87effd` in a `git clone --no-local` of the branch worktree. The repository declares no `agentory/parity.json`, so no comparison with an original is owed.

## Findings

### 1. The records arm names only the first merge that owes a round, and stops reading the merges after it

```iadd
severity: must
kind: handover mismatch
location: `skills/code-review/scripts/chain_check.py:1153-1171`, `skills/code-review/scripts/chain_check.py:1726-1762`, `skills/code-review/orchestration.md:449-450`, `tests/skills/test_chain_check.py:6455`
evidence: executed `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist -k two_owing` in the round's clone at `aea87effd` (see `## Probes`); read `skills/code-review/scripts/chain_check.py:1153-1171`, `skills/code-review/scripts/chain_check.py:1754-1762`, `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/frame/design.md:76`; executed `git grep -n -F -e "first such merge" -e "naming the merge" -e "merge_owing" -- .`
```

Why it matters: H1 of `frame/design.md` says that every merge after the last record's `target:` is read, whatever commit stands before it. It then says of the merges that owe a round: "For each, the arm refuses the last record at line 0 with the sentence `chain_check.py#follows_reason` gives that merge". `merge_owing` (`chain_check.py:1153-1171`) returns at the first merge that owes a round, so a later merge is never read. `records` (`chain_check.py:1754-1762`) appends one line for that one answer. The probe built a branch with two merges of the base after the last round, each resolved by hand in `f.txt`. The records arm printed one line, naming the first merge `f6a21568`. The second merge `d5d1cf70` was named nowhere.

The orchestrator acts on that line. `skills/code-review/orchestration.md:449-454` has it read the arm's answer, which names the merge, and spawn a verifying round "on the resolution". A round spawned on the merge the line names can pass a second resolution that nobody reads, and once that round's `target:` is HEAD the check passes. That is the row *No fix that no round reads* of `skills/core/SKILL.md`, which H1 exists to hold.

The phase record says "Departures from the frame: none" (`trail/phases/phase-1.md:15`), and its decision list names no choice to read one merge. The `merge_owing` docstring states the first-merge reading ("for the first such merge, oldest first"). So the build changed the handover without recording it.

The search on the fact's words (`git grep -n -F -e "first such merge" -e "naming the merge" -e "merge_owing" -- .`) printed the `merge_owing` docstring (`chain_check.py:1155`), the `records` docstring (`chain_check.py:1666`, `chain_check.py:1688`), the module docstring (`chain_check.py:82`), `orchestration.md:450` ("naming the merge"), `lib/merge_resolution.py:9`, the test docstring at `tests/skills/test_chain_check.py:1671`, and three lines of this work item's records. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it. Of the places it printed, the snippet below reaches the `merge_owing` docstring, the code of `records` and `orchestration.md:450`. The other docstrings already speak of "a merge" or "each merge" and stay true. The phase record is a record no later step acts on.

Each kind of input the replaced lines decide is kept: a merge that cannot be read, a merge whose resolution changed a path outside `item/`, a merge whose resolution stayed under `item/`, a clean merge, and the guard that `merge_owing` is not asked for an `unseen` or `off` target. The snippet changes only how many owing merges are kept.

```python
# skills/code-review/scripts/chain_check.py
def merge_owing(root, sha, base, item):
    """[(kind, merge, said)] for each merge commit after `sha` that HEAD
    holds and BASE does not and that owes a round, oldest first, an empty
    list where none does: `("merged", merge, path)` where its resolution
    changed `path` outside `item/`, or `("unread", merge, why)` where
    `lib/merge_resolution.py#read` cannot read it. Every merge is read,
    whatever commit stands before it: `follows` answers with the first
    commit that does not hold, so a merge behind it would never be asked. A
    merge git made on its own, and one whose resolution changed only paths
    under `item/`, owe nothing; the base's commits a merge brings are not
    the branch's."""
    out = git(root, "rev-list", "--reverse", "--merges", "HEAD", f"^{sha}", f"^{base}")
    owing = []
    for merge in (out or "").split():
        reading = sibling.load(MERGE_RESOLUTION_READER).read(root, merge)
        if reading.why is not None:
            owing.append(("unread", merge, reading.why))
            continue
        outside = [p for p in reading.paths if not p.startswith(f"{item}/")]
        if outside:
            owing.append(("merged", merge, outside[0]))
    return owing

# in `records`
    owing = (
        []
        if last.target is None or (behind and behind[0] in ("unseen", "off"))
        else merge_owing(root, last.target, base, item)
    )
    ...
    held = small and not owing
    ...
    for found in owing:
        problems.append(
            (
                last.path,
                0,
                follows_reason(found, f"the last round's `{FIELDS.TARGET}`")
                + f"; {VERIFYING_ROUND}",
            )
        )
```

```markdown
skills/code-review/orchestration.md, the paragraph opening **What a merge owes a round is read from the merge commit**:

arm refuses the last record, naming each such merge, in the words that a
verifying round is owed, whatever the count of the branch's own commits.
```

```python
# tests/skills/test_chain_check.py, Test_records
    @pytest.mark.rule("last-record-at-head")
    def test_refuses_each_merge_resolved_by_hand_after_the_last_round(
        self, branch, monkeypatch
    ):
        """#1884, H1: two merges of the base after the last record's
        `target:`, each resolved by hand in `f.txt`: the records arm refuses
        the last record once for each, naming both merges."""
        root, _code = branch
        first = by_hand(root, "feature/x")
        git(root, "switch", "-q", "main")
        write(root, "f.txt", "the base's, again\n")
        commit(root, "f.txt on the base, again")
        git(root, "switch", "-q", "feature/x")
        assert conftest.git(root, "merge", "-q", "main", check=False).returncode == 1
        write(root, "f.txt", "resolved by hand, again\n")
        second = commit(root, "merge the base again, resolved by hand")
        said = [why for _r, _n, why in records_read(monkeypatch, root)]
        lines = [w for w in said if "merge " in w and chain.VERIFYING_ROUND in w]
        assert len(lines) == 2, said
        assert first[:8] in lines[0] and second[:8] in lines[1], said
```

```iadd
verdict: fixed 40789f505
answer: `merge_owing` now returns one `(kind, merge, said)` per merge that owes a round, oldest first, an empty list where none does, and `records` writes one refusal line for each; `held` reads `small and not owing`. The two-merge case `test_refuses_each_merge_resolved_by_hand_after_the_last_round` was shown red against the code at `ca0968a89`, which printed one line naming the first merge, and is green now. `agentic mutate` over `chain_check.py` with three mutants (break after the first owing merge, `held = small`, the `continue` after an unread merge removed) ran red for the first two; the third survived and is an equivalent mutant, since an unread merge carries no paths, so the branch it falls into appends nothing. The evidence command `git grep -n -F -e "first such merge" -e "naming the merge" -e "merge_owing" -- .` prints no `first such merge` and no `naming the merge` now; `orchestration.md:450` says "naming each such merge". It still prints the other `merge_owing` mentions (module docstring, the two `records` docstring lines, `lib/merge_resolution.py:9`, `pr_merge.py:86`, the test docstring at `tests/skills/test_chain_check.py:1671`), each of which already speaks of a merge or each merge and stays true. `trail/phases/phase-1.md` still holds its first-merge account as written, a record no later step acts on.
```

### 2. A row of the closing memo's `## Not verified` names no party to answer it

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/gaps.md:9`
evidence: read `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/gaps.md:9`, `lib/gitcmd.py:402`, `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/frame/plan.md:57`
```

Why it matters: the row on a git older than 2.36 puts "Nobody ran it; the suite ran on the macOS git of the build's machine only, and the frame's *Operational impact* states it" in its `Who must answer` cell. That cell names no party. Contract rule 4 asks that what is `unverified` name who answers it, and `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* writes the row with who has to answer it. The orchestrator routes each open row of `## Not verified` to the party its cell names, and here it has none to route to.

The gap is real and not hypothetical. `lib/gitcmd.py:402` sets `OLDEST = (2, 30)`, so a git from 2.30 to 2.35 runs the check. On such a git every merge after the last round reads as one that cannot be read, so `agentic gate`'s preflight refuses the records arm after any merge of the base, a clean one included. *Operational impact* (`frame/plan.md:57`) states this direction, which covers what the change does. It does not say who confirms it on such a git.

```markdown
| The git from 2.30 to 2.35 case, which `lib/gitcmd.py#OLDEST` admits: there every merge after the last round reads as one that cannot be read, so the records arm owes a round after a clean merge of the base. The suite ran on the macOS git of the build's machine only, and CI's runners carry a newer git | The orchestrator: it names this row to the owner in the pull request's account, and the owner decides whether a run on such a git is owed before the release |
```

```iadd
verdict: fixed 40789f505
answer: Row 3 of `gaps.md` `## Not verified` now reads as the round's replacement text: the git from 2.30 to 2.35 case that `lib/gitcmd.py#OLDEST` admits, with the orchestrator naming the row to the owner in the pull request's account and the owner deciding whether a run on such a git is owed. Nothing ran on such a git; the row stays `unverified` with its answerer named.
```

### 3. The changelog says the drawing reports every arm it cannot ask, and it reports none for the broad gate arm

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702508-a-clean-base-merge-owes-no-round/changelog.md:3`
evidence: read `skills/code-review/scripts/run_path.py:965-990`, `skills/code-review/scripts/run_path.py:1060-1078`, `skills/code-review/scripts/run_path.py:96`, `tests/skills/test_run_path.py`, the S9 case `test_refuses_the_arms_where_the_merged_base_cannot_be_read`
```

Why it matters: the changelog fragment becomes the release note a person reads. It says: "Where git does not start or does not finish while the base is read, or the base does not resolve, the arm is not asked and the drawing says so, as it does for any arm it cannot ask." The code says something else for each arm.

- `_gate_owed` (`run_path.py:1060-1078`) returns false where the broad gate arm cannot be asked, and writes nothing. Its docstring and the module docstring (`run_path.py:96`) say "nothing is written".
- `_round_owed` (`run_path.py:965-990`) writes its line only where the closes' words draw the round (`fallback`).

The S9 case asserts one line, the round's. So a person who follows a run where no close reads `fixed` or `rejected` sees no line at all and no run of the gate to come. Relying on the changelog, that person reads the drawing as both arms having answered.

```markdown
Where git does not start or does not finish while the base is read, or the base does not resolve, neither arm is asked, as for any arm the drawing cannot ask: the round is drawn from the closes' words, with a line on stderr saying the chain check was not asked where they draw it, and no run of the gate to come is drawn, with no line for it.
```

```iadd
verdict: fixed 40789f505
answer: The changelog fragment now says that where git does not start or finish while the base is read, or the base does not resolve, neither arm is asked: the round is drawn from the closes' words with a stderr line where they draw it, and no run of the gate to come is drawn, with no line. I took the finding's wording and left the code alone, because `frame/design.md` S9 states the behaviour as "each arm is the one that cannot be asked, as before this work", the round's line on stderr and no gate line, which is what `run_path.py` does; the changelog was the sentence that disagreed with the frame.
```

## Confirmations

What matched: the five new cases of `Test_records` and the rewritten S8 case of `Test_main` hold S2 to S5, S8 and the `unseen` or `off` guard. Against `34f0d451e`'s `chain_check.py`, restored in the round's clone, five of them failed and two passed, as `trail/phases/phase-1.md:17-19` claims: the S4 case and the off-branch case pass against the old code, and the build pins them by its mutation run. Executed, see `## Probes`.

What matched: the S1 and S9 cases of the drawing, and the S1 case run as the script `agentic path` runs, failed against `34f0d451e`'s `run_path.py` and `lib/merged_base.py`, restored in the round's clone, as `trail/phases/phase-2.md:14` claims. Executed, see `## Probes`.

What matched: H2 holds in `skills/code-review/scripts/run_path.py:934-962`. `_asked` takes `lib/merged_base.py#second_parent` where it gives a base and the caller's base otherwise. A `GITCMD.Failed` raised while the base is read is a reason the arm cannot be asked. `_round_owed` and `_gate_owed` ask their arms with the base `_asked` returns. `lib/merged_base.py` imports `gitcmd` by the stem `lib/sibling.py#load` registers, so the `GITCMD.Failed` that `_asked` catches is the class `second_parent` raises. Read.

What matched: S7 holds. `broad_gate` still asks `follows` without `merges` (`chain_check.py:1971`), and `test_reads_no_merge_resolved_by_hand_after_the_run` passed. Executed in the narrow run.

What matched: the paragraph *Scope* item 3 names is rewritten in place (`skills/code-review/orchestration.md:431-465`). It states the command as what the arm reads, keeps the sentence that the broad gate arm reads no merge, and drops the orchestrator's own run of the command, as `## Removes` lists. The search of *Grounding* G10, with `frame/keep-1.txt` taken out, printed nothing. Executed.

What matched: each operation of `## Rule changes` was read against the tree at the target. Each `from` stands in its document, and each `to` states what the code at `aea87effd` does. This answers the second row of `gaps.md` `## Not verified` for this round. Read.

What matched: the class of statements that the records arm reads no merge, or that the orchestrator runs the command, outside the policy root. Searches on `remerge-diff`, `records arm`, `no merge` and `--no-merges` over `skills`, `agents`, `templates`, `hooks`, `lib` and `docs` printed no such statement outside `docs/`. The two kept sentences of `frame/keep-1.txt` are the only exceptions. The statements in `docs/` are those `## Rule changes` names for the settle. This is a sample under contract rule 12. Executed.

What matched: the first commit `69b22b3bd` carries `feat:` in its subject. `.github/scripts/release_completeness_check.py` reads `feat:` subjects to set the release's number, and the release this item ships in is already a minor by the routing's account. So no check refuses the subject. Read.

The new tests were read against their groups. `bin/agentic layout --pairs` names no new case of `tests/skills/test_chain_check.py` or `tests/skills/test_run_path.py` in a pair.

Out of the frame's scope and named here only: `merge_owing` reads a `git rev-list` that exits non-zero as no merge, as `follows` does. Asked with a base that does not resolve, it answered `None` over a merge resolved by hand. *Scope* gives a failed git inside the commit walk to #1885, and the plan's *Overlap with the release* names the new reader for that item.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck at HEAD. The narrow suites of both phases and the two tree-wide cases the caller named were run, and `ruff check` and `ruff format --check` over the seven changed code and test files ended clean, but the suite stays `unverified` | the whole tree | the orchestrator, by its broad run |
| What the records arm prints on a git from 2.30 to 2.35, which `lib/gitcmd.py#OLDEST` admits and on which every merge reads as one that cannot be read | `skills/code-review/scripts/chain_check.py:1153` | the orchestrator, by naming a party with such a git, as finding 2 asks |
| What the records arm reads at the pull request's own merge ref, the commit CI checks out (S6), which no run of the build or of this round reached | `skills/code-review/scripts/chain_check.py:1153` | the pull request's `hygiene` chain step, at the pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_broad_gate.py tests/text/test_the_rules_have_one_owner.py tests/lib/test_merge_resolution.py tests/lib/test_small_change.py tests/lib/test_merged_base.py tests/skills/test_pr_body.py tests/hooks/test_ask_under_automation.py -q`, in the round's clone at `aea87effd` | 893 passed |
| `bin/test tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`, in the clone at `aea87effd` | 6 passed |
| `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist`, a probe that builds two merges after the last round, a merge by hand then an octopus merge, and a merge by hand asked with the base `nowhere` | the first case failed in its own fixture: a second `by_hand` writes the text `main` already holds, so nothing was committed. The octopus case printed one line, naming the merge by hand alone. `merge_owing` answered `None` with the base `nowhere` and `('merged', <merge>, 'f.txt')` with `main` |
| `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist -k two_owing`, the first case written again with a second text on `main` | one refusal line, naming the first merge `f6a21568`; the second merge `d5d1cf70` was named on no line |
| `git checkout 34f0d451e -- skills/code-review/scripts/chain_check.py`, then `bin/test tests/skills/test_chain_check.py -q -p no:xdist -k "after_the_last_round or small_by_count or inside_the_work_items_records or cannot_read_saying_why or owes_no_confirmation or target_is_off_the_branch or inspection_on_two_arms"`, then the file restored from HEAD, in the clone | 5 failed, 7 passed |
| `git checkout 34f0d451e -- skills/code-review/scripts/run_path.py lib/merged_base.py`, then `bin/test tests/skills/test_run_path.py -q -p no:xdist -k "clean_merge_of_a_moved_base or merged_base_cannot_be_read"`, then the files restored from HEAD, in the clone | 4 failed, 1 passed, the passed one being the older lapse case of #1856 |
