# Review round 1: 1796161678-a-merge-after-the-inspection-lapses-it

```iadd
target: fcb7d7592 against release/next
```

The base is `release/next` at `806484e08`, and the round read the range `806484e08..fcb7d7592`. This is the first round, so no fact was carried from an earlier record: every coordinate below was opened at `fcb7d7592`. No `agentory/parity.json` stands, so no parity comparison was owed. `agentory/config.json` holds no `File length` key, and the chain check printed no notice at `frame/design.md` naming a test pin or a copy.

## Findings

### 1. A merge that a merge driver or a merge setting of the merging machine resolved reads at the pull request's check as a resolution that changed the path, while the module and the owner section say every reader lists the same paths

```iadd
severity: should
kind: unforeseen defect
location: `lib/merge_resolution.py:5-11`, `skills/code-review/orchestration.md:449-458`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/changelog.md:3`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/design.md:89`
evidence: executed `sh <scratch>/test_tmp_merge_driver.sh <scratch>/driver` (see `## Probes`); executed `git grep -n -F "on its own" fcb7d7592 -- lib/merge_resolution.py skills/code-review/orchestration.md agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it` and `git grep -n -F "git's own merge" fcb7d7592 -- lib skills hooks agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it`; read `lib/merge_resolution.py:5-11`, `skills/code-review/orchestration.md:449-458`, `lib/gitcmd.py:28-48`
```

Why it matters: `--remerge-diff` compares the committed merge with the merge that the reading's own git makes, and that git merges under the configuration it runs with. A merge driver named in `.gitattributes` and defined in the merging machine's `.git/config`, such as a lockfile driver, resolves a conflict there with no hand in it. The pull request's runner clones the repository without that config, so its git falls back to the built-in merge, and the listing names the path. The probe built such a merge: on the merging repository the command printed nothing, and in a plain clone of it the same command printed `f.lock`. The same holds for a `merge.*` key that changes git's own merge, such as `merge.directoryRenames`. `lib/gitcmd.py#KEYS` holds `log.*` and `status.*` keys with `-c` and no `merge.*` key, and a driver's command cannot be held that way at all.

So at the pull request's check the inspection arm says the inspection has lapsed, and names `f.lock` as changed in the resolution. Meanwhile the orchestrator's own run of the command printed nothing, `agentic gate` passed on the same machine, and no inspector was spawned. The texts the orchestrator acts on say this cannot happen. `lib/merge_resolution.py:9-10` says the orchestrator, the proofer and the check "list the same paths". `skills/code-review/orchestration.md:452` says the readers "run the same command on the merge and read it so", and `:456-458` says a merge whose command names nothing leaves the work item cleared for those readers. The check fails closed, so nothing unread reaches the base. The cost is a pull request refused for a reason its orchestrator's reading contradicts, and a diagnosis with no text to point it at the cause. `skills/core/SKILL.md` *The first value* names a script that answers "these differ" where the meaning is the same as the worst result, and these sentences hide that this one can.

The statements of the fact, by the two `git grep` lines on the `evidence:` line, are `lib/merge_resolution.py:1-3` and `:9-11`, `skills/code-review/orchestration.md:379-383` and `:452-458`, `changelog.md:3` (the sentences "It prints each path where the committed merge differs from git's own merge of the two parents, and nothing for a merge git made on its own" and "A merge git made on its own leaves the inspection cleared, as before"), and the first `to` of `frame/design.md` `## Rule changes` at line 89 ("which prints nothing for a merge git made on its own"). The search is a sample by contract rules 12 and 19: a statement of the fact in other words escapes it. The snippet below covers the module and the owner section. The changelog sentence and the `## Rule changes` `to` are owed by the same fix, and since `changelog.md` and `frame/design.md` are not the crafter's to write, the orchestrator and the framer write those two.

```text
lib/merge_resolution.py, the module docstring's first paragraph after the
heading, in place of "Both run `COMMAND` with the merge after it, so the
orchestrator, the proofer and the check list the same paths.":

Both run `COMMAND` with the merge after it, so the orchestrator, the
proofer and the check list the same paths where their git merges under the
same configuration. git's own merge is the one the reading's git makes: a
conflict that a merge driver, or a `merge.*` key, of the merging machine
resolved, and that the runner of the pull request's check does not hold,
is listed there as a path the resolution changed, and the inspection the
merge follows has lapsed at that check while the orchestrator's command
prints nothing.

skills/code-review/orchestration.md, the paragraph opening **A merge after
the inspector's verdict owes**, after "and `agentic pr-merge` refuses to
merge.":

The pull request's check runs the command on its runner, whose git holds
no merge driver and no `merge.*` key of the orchestrator's machine. So a
path such a driver or key resolved is named there and not here, the
inspection arm refuses, and the inspector is owed as for a path resolved
by hand (`lib/merge_resolution.py`).

changelog.md, in place of "A merge git made on its own leaves the
inspection cleared, as before,": A merge git made on its own leaves the
inspection cleared, as before, unless a merge driver or a `merge.*` setting
of the merging machine, which the check's runner lacks, made it,

frame/design.md `## Rule changes`, first `to`, in place of "which prints
nothing for a merge git made on its own.": which prints nothing for a merge
git made on its own under the configuration the check runs with.
```

```iadd
verdict: fixed 252c824dd
location: `lib/merge_resolution.py`, `skills/code-review/orchestration.md`, `skills/code-review/scripts/pr_merge.py`, `hooks/ask-under-automation.py`, `tests/skills/test_chain_check.py`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/changelog.md`
answer: Built to the fold `4e4782911` (*Scope* item 5, H1, S13), in the pass's own words where the snippet ran past the fold: the module docstring says the readers list the same paths where their git merges under the same configuration, defines git's own merge as the running git's, and says the check's listing holds the gate; the owner section's paragraph **What a merge owes a round** says the command prints what the running git's merge differs from and that a driver or `merge.*` setting of the orchestrator's machine resolves a path that machine's run does not print, and the paragraph **A merge after the inspector's verdict owes** says the check runs the command on its runner, names such a path there and not in the orchestrator's run, owes the inspector as for a hand's path, and that `agentic pr-body` and `agentic pr-merge`'s read 6 read it with the orchestrator's git while `agentic pr-merge` refuses at read 7, the checks; `pr_merge.py`'s bullet **The inspection is the inspection arm's own reading** says the same of read 6 and read 7; the hook's docstring adds the wrong allow after such a merge; the changelog fragment's entry adds the qualifier after "as before" and its `### Process changes` row adds the sentence (`fe2591015`). S13 is `Test_inspection::test_refuses_at_a_clone_a_merge_a_driver_of_this_repository_resolved`: a clean merge brings `.gitattributes` naming a driver the repository's config alone defines, a conflict in `f.txt` is then resolved by it, the reading in the repository names nothing and the arm stays silent, and in a `git clone` the arm refuses with H2's line; it was seen red by `bin/agentic mutate skills/code-review/scripts/chain_check.py --replace "only=CLOSING_RECORDS, merges=True" "only=CLOSING_RECORDS, merges=False"`, which read `red` at the clone's assertion, and no mutant survived. The evidence line's two `git grep` commands, run again at `fe2591015`, still print: `changelog.md:3`, whose "nothing for a merge git made on its own" the same entry now qualifies; `frame/design.md:65`, `:73` and `:93`, the framer's, which the fold left standing or qualified; `trail/phases/phase-1.md:57`, a run at `99347b1c3` on one machine; this record's own lines; `skills/code-review/orchestration.md:228`, another subject; `lib/merge_resolution.py:2` and `:14`, the first naming git's own merge and the second defining it as the running git's; `skills/code-review/orchestration.md:470`, inside the paragraph that now says the listing is the check's. The search is a sample (contract rule 12); a statement of the fact in other words escapes it. The narrow set, the phase's 102 files under `bin/test`, exited 0 at `c048c5001` (3065 passed, 12 skipped), and the keep-file search of phase 1 printed nothing and exited 0.
```

### 2. The new process case took the `last-record-at-head` rule mark from the follow-up row case it was inserted above

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_chain_check.py:5317-5320`, `tests/skills/test_chain_check.py:5338`
evidence: executed `git show 806484e08:tests/skills/test_chain_check.py | grep -n -B3 -A12 'def test_refuses_a_follow_up_row_after_the_last_record'` and `git grep -n 'last-record-at-head' 806484e08` and `git grep -n 'last-record-at-head' fcb7d7592`; read `tests/skills/test_chain_check.py:5310-5345`, `skills/settle/scripts/rules.py#markers`, `docs/checks/the-pull-request-check.md:54`
```

Why it matters: at `806484e08` the line `@pytest.mark.rule("last-record-at-head")` stood at 5067, directly above `test_refuses_a_follow_up_row_after_the_last_record`. The build inserted `test_refuses_a_merge_resolved_by_hand_after_the_inspection_alone` between that decorator and the `def`, so at `fcb7d7592` the decorator at 5317 marks the new case, and the follow-up row case at 5338 carries no mark. The phase record does not name this move, and the diff shows no line removed, so it reads as an accident of where the case went in. `skills/settle/scripts/rules.py#markers` reads these decorators as the cases that hold a rule's `check:` line. So the case that holds #1630's half of the rule at `docs/checks/the-pull-request-check.md:54` (a commit after the last record that touches `agentory/follow-up.md` is counted) left the rule's list. A case about the inspection arm joined it. That arm's rule is `ready-needs-cleared` at `docs/forms/the-inspection.md:31`, and the case asserts only one thing of the records arm, that it names nothing. Whoever reads the rule's cases, the settle or the next change to that rule, reads the wrong set.

```python
    @pytest.mark.rule("ready-needs-cleared")
    def test_refuses_a_merge_resolved_by_hand_after_the_inspection_alone(
        self, branch, ready
    ):
        ...

    @pytest.mark.rule("last-record-at-head")
    def test_refuses_a_follow_up_row_after_the_last_record(self, branch, monkeypatch):
```

The `ready-needs-cleared` mark on the new case is the fix pass's judgment. It is right where that rule's paragraph states what the case holds, and otherwise the case takes no mark. The `last-record-at-head` mark goes back to the follow-up row case either way.

```iadd
verdict: fixed 252c824dd
answer: The `last-record-at-head` mark stands above `test_refuses_a_follow_up_row_after_the_last_record` again, and the process case takes `ready-needs-cleared`, since `docs/forms/the-inspection.md` *The three states*, the paragraph its `check:` line closes, says a lapsed inspection fails a ready pull request, which is what the case asserts at the check's exit and line. The narrow set exited 0 at `c048c5001`.
```

### 3. `pr.md` answers none of what the contribution guide asks a pull request that changes a gate to answer in its body

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md:3-10`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/plan.md:54`
evidence: read `CONTRIBUTING.md:370-428`, `.github/PULL_REQUEST_TEMPLATE.md`, `skills/code-review/scripts/pr_body.py:1-30`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md`; executed `git grep -n -i -E 'prompt budget|question to a person|platform|windows|linux' fcb7d7592 -- agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it`, which printed nothing
```

Why it matters: the change alters a gate. The inspection arm refuses more, `agentic pr-merge` refuses more, the hook keeps more work items, and a module is added under `lib/`, which `.github/PULL_REQUEST_TEMPLATE.md` names as a gate. `CONTRIBUTING.md` *What a change to a gate must carry* asks the pull request for a stated failure direction with why it is the cheaper mistake, a prompt budget, the platforms not tested, what the change removes and what it reads. It says the prompt budget and what the change removes "are answered in the pull request body or they are not answered". The repository's `CLAUDE.md` names that section as where a pull request here answers the core's rule a mechanism is kept against. The body `agentic pr-body` composes is `pr.md`, then the changelog fragment, `## Phases`, the phase records' paths, the round blocks, the gate's run, `gaps.md` and `frame/questions.md` (`skills/code-review/scripts/pr_body.py:17-24`). None of them carries `frame/design.md` `## Removes` or `frame/plan.md` *Alternatives considered*. `pr.md` quotes the prefix judgment and the three questions alone.

So the reader who merges, here `agentic pr-merge` acting for the orchestrator and then the person at the release pull request, gets a gate change with no prompt budget, nothing removed, and no reason the stricter direction is the cheaper one. The search on the `evidence:` line found no sentence of the work item that states a prompt budget or names a platform, so the orchestrator cannot quote those two until a record states them. The work items merged into this release that changed a gate quote each answer, for example `agentory/threads/1796017518-a-person-delegates-the-merge/pr.md`. The quotes below exist at `fcb7d7592`, with whitespace collapsed. The two lines marked NOT IN TREE need a sentence the framer adds to `frame/plan.md` *Operational impact* first, by a fold. The wording proposed for those sentences is in the second block.

```markdown
- "The orchestrator's reading as the one thing that says a merge after the verdict owes the inspector again." (`frame/design.md` *Removes*)
- "The paragraphs *Scope* item 5 names say what `chain_check.py#inspection` reads." (`frame/design.md` *Removes*)
- "The oldest git stays 2.30, and a git older than 2.36 reads each merge after the inspection as one it cannot read" (`frame/plan.md` *Alternatives considered*)
- "chosen: a merge that cannot be read counts as changed, as the issue asks, and a refusal with git's error costs less than a check that passes a merge it did not read." (`frame/plan.md` *Alternatives considered*)
- "The command is `git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>`, the one the owner section gives the orchestrator." (`frame/design.md` *Data & interfaces*)
- "Prompt budget: the change puts no question to a person." (`frame/plan.md` *Operational impact*)   NOT IN TREE until the fold below
- "Platforms: the reading starts git through `lib/gitcmd.py#git` on every platform; the build ran on macOS with git 2.50.1, and Linux and Windows run in CI on the pull request." (`frame/plan.md` *Operational impact*)   NOT IN TREE until the fold below
```

```markdown
frame/plan.md *Operational impact*, appended to its paragraph:

Prompt budget: the change puts no question to a person. The hook refuses an agent's question in a worktree whose inspection a merge lapsed, and the marker with a reason passes it, as before the verdict. Platforms: the reading starts git through `lib/gitcmd.py#git` on every platform; the build ran on macOS with git 2.50.1, and Linux and Windows run in CI on the pull request.
```

```iadd
verdict: fixed ef9924e13
location: `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md`
answer: The framer's fold `4e4782911` wrote the failure direction, the prompt budget, the platforms and what the gate reads into `frame/plan.md` *Operational impact*, and the orchestrator's `ef9924e13` quotes them in `pr.md`, beside the quotes of `frame/design.md` *Removes* and of the `chosen` row on git 2.30. The fix pass made no change for it.
```

### 4. `Test_lapsed::test_refuses_to_name_a_state_other_than_lapsed` covers nothing the case beside it does not

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_chain_check.py:1774-1779`
evidence: read `tests/skills/test_chain_check.py:1749-1779`, `skills/code-review/scripts/chain_check.py:1887-1930`
```

Why it matters: `test_accepts_each_kind_with_its_commit_and_what_follows` at 1750 asserts the whole line `lapsed` returns for each of `after`, `merged` and `unread`, the three members of `chain.LATER`. Each literal opens with "the inspection has lapsed: " and holds no "the work item is not cleared". The case at 1774 iterates the same three kinds and asserts only that each opens with `LAPSED` and lacks `NOT_CLEARED`. Any change that fails it fails the first case too. A change to `LAPSED`'s value fails the first case and passes this one, since both sides read the constant. A kind added to `LATER` that `lapsed` does not handle falls to its last branch, which still opens with `LAPSED`. So no defect of `lapsed` turns this case red alone. H2, the fact it holds, is held by the first case.

```python
# tests/skills/test_chain_check.py: delete the method
#     Test_lapsed.test_refuses_to_name_a_state_other_than_lapsed
# (lines 1774-1779); test_accepts_each_kind_with_its_commit_and_what_follows
# keeps H2's opening words and the absence of another state's words for
# every kind of `chain.LATER`.
```

```iadd
verdict: fixed c048c5001
answer: The method is gone (`252c824dd`), and the paste-ready deletion was not taken as it stood: it left `Test_lapsed` with no `test_refuses_` case, which `CONTRIBUTING.md` *The test layout* asks of each class and `bin/agentic layout --check` refused, failing `tests/behaviour/test_this_repository_passes_its_own_checks.py::Test_agentic_layout::test_accepts_this_repositorys_tests` in the narrow set at `252c824dd`. So `c048c5001` moves the first case's assertion for the `unread` kind, a merge whose resolution cannot be read, into `test_refuses_a_merge_it_cannot_read_saying_why`, and the first case keeps `after` and `merged`; no assertion was added, so the two cases share none. The moved case was seen red by `bin/agentic mutate skills/code-review/scripts/chain_check.py --replace "resolution cannot be read ({said}), so" "resolution cannot be read, so"`, which read `red` at its one assertion, and no mutant survived. `bin/agentic layout --check tests/skills/test_chain_check.py` exited 0, and the narrow set exited 0 at `c048c5001`.
```

## Confirmations

What matched: *Scope* item 1 and H1. `lib/merge_resolution.py#read` takes the parents from `git rev-list --no-walk --parents` and no word of the warning. It answers that a commit of any count but two cannot be read, that a non-zero exit cannot be read with git's first stderr line, and otherwise the printed paths. `COMMAND` is H1's command word for word, and `SEPARATED` (`-z`) is the separator option the `left to the build` row allows. Read at `lib/merge_resolution.py:47-97`, and executed in `tests/lib/test_merge_resolution.py` by the narrow run in `## Probes`.

What matched: H2 against `skills/code-review/scripts/chain_check.py#lapsed`, word for word. The line opens with `LAPSED`, names the merge by eight characters as a merge, then names the path or why the resolution cannot be read, cites `MERGE_OWES`, and ends with the inspector's run, at `inspection.md` line 0 (`chain_check.py:1902-1925`, `:1964-1965`). Read, and executed by `Test_lapsed` and `Test_inspection` in the narrow run.

What matched: *Scope* item 2, and the `chosen` row that has both readers go through one unit. `chain_check.py#inspection` at 1962 and `pr_body.py#cleared_at_head` at 698 both call `follows_inspection`, which is `follows(..., only=CLOSING_RECORDS, merges=True)`. Read. Also executed: `git grep -n "follows(\|follows_inspection\|cleared_at_head" -- '*.py' ':!tests'` lists no other caller of the inspection's reading.

What matched: *Scope* item 3 and S8. `follows` with `merges` false starts `git rev-list --reverse --no-merges HEAD ^<sha> ^<base>`, the command it started at `806484e08`, and the records arm (1653) and the broad gate arm (1878) call it without `merges`. Read in the diff.

What matched: the four `from` values of `frame/design.md` `## Rule changes` each stand in the named document at `fcb7d7592`, with whitespace collapsed. Executed by a Python read of `git show fcb7d7592:<doc>` for each.

What matched: the search of phase 1's *Verified by* cell, rerun from the top level at `fcb7d7592`, printed nothing and exited 0 against `frame/keep-1.txt`. Executed.

What matched: S11, which the frame gives to the proofer. The body arm composes the expected body with the check's own `pr_body.py` (`chain_check.py:2032`). So a check that holds this work and an installed plugin that does not compose different marks after S1's merge, and the body arm refuses beside the inspection arm, as S11 says. Read.

What matched: the changelog's sentence that a repository whose `hygiene.yml` names an earlier release reads no merge until the line moves. `templates/setup/hygiene.yml:79` clones the plugin at the pinned `v<version>` tag, and the check it runs is that tag's. Read.

What matched: the phase record's claim that `pr_merge.py` and the hook change no code. The diff of both is docstring alone. Read.

What matched: the `seen red` claim of the hook's new case. Before this work, `cleared_at_head` called `follows` with no merge read, so S1's merge read as cleared, the work item was dropped and the call went through, which fails the case's `refused(...)`. Read at `806484e08:skills/code-review/scripts/pr_body.py`.

The phase record's account of the build order, its mutation table and its suite count of 3064 were read as claims. The round reran only the narrow selection named in `## Probes`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The listing `git show --remerge-diff --name-only -z` prints on a git from 2.36 to 2.49. G4 and the build measured git 2.50.1 alone, and S10 rests on the runner's git reading GitHub's test merge as clean. | `lib/merge_resolution.py#read` | the orchestrator, from the pull request's own `hygiene` run at its test merge (S10), and its Linux and Windows legs |
| The broad gate: the full suite, the repository-wide lint and the format check. The suite stays `unverified` here by contract rule 2. | the tree at `fcb7d7592` | the orchestrator, after the rounds settle, as `gaps.md` names |
| `frame/questions.md` Q1, Q2 and Q3, each open on its default | `frame/questions.md` | a person, as each row names |

## Probes

| Command | Result |
|---|---|
| `sh <scratch>/test_tmp_merge_driver.sh <scratch>/driver`: a repository whose `.gitattributes` names a driver for `f.lock` that `.git/config` defines as `true`, a conflicting change to `f.lock` on each side, `git merge` on the branch, then the H1 command in the repository and in a `git clone` of it | the merge exited 0 with no conflict; the command printed nothing and exited 0 in the repository; it printed `f.lock` and exited 0 in the clone, which holds no driver |
| `bin/test tests/lib/test_merge_resolution.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_pr_merge.py tests/hooks/test_ask_under_automation.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k "merge or lapsed or follows or mergeable or follow_up_row"` | exit 0: 86 passed, 504 deselected |
| `git grep --no-color --no-line-number -P 'reads no merge commit\|passes that merge\|resolution changed something and still owes' -- agents docs hooks lib skills templates tests ':!agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it' \| LC_ALL=C sort \| diff - agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/keep-1.txt` | printed nothing, exit 0 |
