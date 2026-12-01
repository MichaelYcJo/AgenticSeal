# Review round 2: 1796161678-a-merge-after-the-inspection-lapses-it

```iadd
target: 98eec3a78, fixes 4cf7bdada..98eec3a78
```

This is a verifying round. The range holds the framer's fold `4e4782911`, the orchestrator's `pr.md` repair `ef9924e13`, the fix pass's commits `252c824dd`, `c048c5001` and `fe2591015`, the close record `d0cf19d32`, and the merge `98eec3a78` of `origin/release/next` at `27192b579`, which brought #1731 and #1692. The code reviewed is what `git log --ignore-submodules=none --no-merges -p 4cf7bdada..98eec3a78 ^origin/release/next` prints, and the merge's resolution, which `git show --ignore-submodules=none 98eec3a78` prints. That resolution is empty: the combined diff prints no line, and `git show --remerge-diff --ignore-submodules=none --format= --name-only 98eec3a78` printed nothing and exited 0. #1731's and #1692's own text was not reviewed. This work item's diff and its records were held against the tree as merged, where the six narrow test modules named under `## Probes` passed, `tests/text/test_the_rules_have_one_owner.py`, which git auto-merged, among them.

The records read whole at `98eec3a78` were `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-1.txt`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`. No `pr.<lang>.md` stands, since `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared. `agentory/config.json` holds no `File length` key, and the chain check printed no notice at `frame/design.md` naming a test pin or a copy.

Facts carried from round 1 and not established again: the callers of `chain_check.py#follows` outside `tests/` (G1, and round 1's `git grep` over `follows(`, `follows_inspection` and `cleared_at_head`), which this round checked again only for a caller the merge might add: `skills/verify/scripts/stamp.py` reads `chain_check.py` through `FIELDS` alone (`stamp.py:1174-1187`, `:1297-1300`, `:1527`), as G13 says. Also carried: G4's listing on git 2.50.1, and round 1's reading that `pr_merge.py` and the hook change no code.

`frame/plan.md` *Overlap with the release* says neither #1731 nor #1692 meets this work. At the merged tree #1731 also changed `tests/text/test_the_rules_have_one_owner.py`, which this work changed too. The merge is made and was clean, so no reader of that sentence would now order anything otherwise, and the round opens no finding for it.

## Findings

### 1. `pr.md` still leaves out what the removed reading caught against its cost, and which party judges the meaning of what the gate reads

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md:11-14`
evidence: read `CONTRIBUTING.md:399-428`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/design.md:114`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/plan.md:64`, `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md:1-24`; executed `grep -n -F -e "Its record as that catch is empty" -e "inspector's to judge" -e "keeps the command" pr.md changelog.md` in the work item's directory at `98eec3a78`, which printed nothing and exited 1
reopens: round-1#3
```

Why it matters: the close of `round-1#3` does not hold whole. `ef9924e13` added the failure direction, the prompt budget, the platforms and what the gate reads, and each quote stands in its source at `98eec3a78`. Two asks of `CONTRIBUTING.md` *What a change to a gate must carry* still have no answer in the body. *What it removes* (`CONTRIBUTING.md:399-406`) asks the pull request to name the mechanism it removes "and with either answer what that one caught against what it costs". `pr.md:13-14` names the removed reading and where it lands. It does not quote the sentence of the same `## Removes` cell that states its catch, "Its record as that catch is empty" (`frame/design.md:114`). It also leaves out the sentence that says the reading's cost stays, since the orchestrator keeps the command. `CONTRIBUTING.md:423-426` says what a change removes is answered in the body "or it is not answered". *What it reads* (`CONTRIBUTING.md:407-417`) also asks for "the agent and the step that judge the meaning of the same text". `pr.md:11-12` quotes the form the gate reads and what it names as not read. It leaves out `frame/plan.md:64`'s sentence that the inspector judges a listed resolution at its next run, and the proofer where a round is spawned on it. The changelog fragment, which `agentic pr-body` copies below `pr.md`, states neither. So the person who weighs the gate change at the release pull request finds no catch record for what it removes and no party named for the meaning. The gap began in round 1's own snippet, which quoted these two `## Removes` cells alone, and `ef9924e13` applied that snippet as it stood.

The sentences below stand in their sources at `98eec3a78`, with whitespace collapsed. They go after `pr.md:14` and `pr.md:12` in that order, or anywhere in the quote list, since the body arm reads `pr.md` as its bytes stand.

```markdown
- "Its record as that catch is empty: the issue names no merge after an inspection that resolved a path by hand." (`frame/design.md` *Removes*)
- "The orchestrator keeps the command for the round and for its row of *Judgments of the run*." (`frame/design.md` *Removes*)
- "Whether a listed resolution is right is the inspector's to judge at its next run, and the proofer's where the orchestrator spawns a round on it." (`frame/plan.md` *Operational impact*)
```

```iadd
verdict: fixed 7db2fec2b
location: `agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/pr.md`
answer: The orchestrator's `7db2fec2b` added the three quote lines the finding proposed to `pr.md`, and the fix pass made no change for it. Read against the sources at HEAD `7db2fec2b`, whitespace collapsed, each quote stands in `frame/design.md` or `frame/plan.md`, executed by a Python read of both. The evidence command, `grep -n -F -e "Its record as that catch is empty" -e "inspector's to judge" -e "keeps the command" pr.md changelog.md` in the work item's directory, run again at `7db2fec2b`, prints three places and exits 0, where it printed nothing at `98eec3a78`. `pr.md:12` is the quote naming the inspector, and the proofer where a round is spawned, as the party that judges a listed resolution (`frame/plan.md` *Operational impact*). `pr.md:16` is the quote of the `## Removes` sentence that its record as the catch is empty. `pr.md:17` is the quote that the orchestrator keeps the command, which says the reading's cost stays. Each stands because it is the quote the finding asked for, and the command prints nothing from `changelog.md`, which the finding said states neither. The command is a search for three sentences, not a list of the places stating a fact, so it makes no class of its own and the fix owes no further list.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the readers of the merge listing are now told it is the running git's. `lib/merge_resolution.py:9-21` says the readers list the same paths only where their git merges under the same configuration, defines git's own merge as the running git's, and says the check's listing holds the gate. `skills/code-review/orchestration.md:381-387` and `:460-471` say a driver's or a `merge.*` setting's path is printed at the check and not by the orchestrator's run, and that the inspector is owed as for a path resolved by hand. `pr_merge.py:86-90` and `hooks/ask-under-automation.py:70-73` say the same of read 6 and of the hook's wrong allow. Read at `98eec3a78`. `pr_merge.py`'s claim that read 7 then refuses stands on read 7 being `pr_wait.py#wait` returning `PASSED` (`pr_merge.py:43`), read. The class: `git grep -n -i -e "remerge" -e "git's own merge" -e "same paths" -e "merged on its own" -e "made on its own" -e "merge git made"` over `agents docs hooks lib skills templates CONTRIBUTING.md`, executed at `98eec3a78`, printed only the module and the owner section, each qualified. That is a sample by contract rules 12 and 19. The record statements, `changelog.md:3` and the first two `## Rule changes` `to` texts at `frame/design.md:93` and `:98`, carry the qualifier, read. The finding replaced no mechanism and is no race, and its block holds no `recurs:` line, so the close owed none of those lists. S13 is held by `Test_inspection::test_refuses_at_a_clone_a_merge_a_driver_of_this_repository_resolved`, which builds round 1's probe as a case. It passed in the narrow run. Re-running the fix pass's mutation turned it red at the clone's assertion, `tests/skills/test_chain_check.py:3458`. Both executed, see `## Probes`.

```iadd
confirms: round-1#2
```
What holds: `@pytest.mark.rule("last-record-at-head")` stands directly above `test_refuses_a_follow_up_row_after_the_last_record` at `tests/skills/test_chain_check.py:5372`. The process case at `:5351` carries `ready-needs-cleared`, whose rule paragraph at `docs/forms/the-inspection.md:28-31` says a lapsed inspection fails a ready pull request, which is what the case asserts. Read. `bin/agentic rules --check` exited 0 at `98eec3a78`, executed.

```iadd
confirms: round-1#4
```
What holds: the redundant method is gone. The close declined round 1's paste-ready deletion, and that holds. `CONTRIBUTING.md:232-233` asks every class for a `test_refuses_` case, and the deletion left `Test_lapsed` with none, so the check that refused it was right and rule 18 asked for no change to it. `c048c5001` moves the `unread` assertion out of the first case into `test_refuses_a_merge_it_cannot_read_saying_why` (`tests/skills/test_chain_check.py:1771-1780`). A merge whose resolution cannot be read is the bad input of `lapsed`'s three kinds. The two cases now share no assertion, and neither covers what the other does. Read. `bin/agentic layout --check tests/skills/test_chain_check.py` exited 0, and `bin/agentic layout --pairs` names no pair in `Test_lapsed` or in `Test_inspection`'s new case, executed. The case's `seen red` claim was re-run: the mutation that drops `({said})` from the line read `red` at `:1776`, executed.

What matched: the merge `98eec3a78` against this work's diff. #1692's `stamp.py` reads `chain_check.py` through `FIELDS` alone, so no new reader of the inspection bypasses `follows_inspection`. #1731's paragraph in `skills/implement/orchestration.md` and its `RULES` entry in `tests/text/test_the_rules_have_one_owner.py` state nothing about a merge's resolution. The auto-merged test file keeps this work's docstring change and #1731's entry in separate hunks. Read, and executed by the narrow run.

What matched: every quote of `pr.md` stands in the file it names, with whitespace collapsed. Executed by a Python read of `pr.md` against `frame/plan.md`, `frame/design.md` and `frame/questions.md`.

What matched: phase 1's keep-file search, rerun from the top level at `98eec3a78`, printed nothing and exited 0. Executed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `git show --remerge-diff` honours a merge driver on a git from 2.36 to 2.49, and whether the S13 case's driver `true` runs under Git for Windows. Round 1's row on the listing between those versions stands, and it now covers the S13 case too. | `tests/skills/test_chain_check.py:3433-3465`, `lib/merge_resolution.py#read` | the orchestrator, from the pull request's Linux and Windows legs of `.github/workflows/test.yml` |
| The broad gate: the full suite, the repository-wide lint and the format check. The suite stays `unverified` here by contract rule 2. | the tree at `98eec3a78` | the orchestrator, after the rounds settle, as `gaps.md` names |
| `frame/questions.md` Q1, Q2 and Q3, each open on its default, and Q2's run with the real `gh` | `frame/questions.md`, `gaps.md` `## Not verified` | a person for each question; the orchestrator for Q2's run once the pull request opens |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_merge_resolution.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_pr_merge.py tests/hooks/test_ask_under_automation.py tests/text/test_the_rules_have_one_owner.py -q`, in a `git clone --no-local` at `98eec3a78` | exit 0: 593 passed |
| `bin/agentic mutate skills/code-review/scripts/chain_check.py --replace "only=CLOSING_RECORDS, merges=True" "only=CLOSING_RECORDS, merges=False" --tests "bin/test tests/skills/test_chain_check.py -q -p no:xdist -k test_refuses_at_a_clone_a_merge_a_driver_of_this_repository_resolved"` | `red`: the case failed at `tests/skills/test_chain_check.py:3458`, the clone's assertion, which got no problem |
| `bin/agentic mutate skills/code-review/scripts/chain_check.py --replace "resolution cannot be read ({said}), so" "resolution cannot be read, so" --tests "bin/test tests/skills/test_chain_check.py -q -p no:xdist -k Test_lapsed"` | `red`: `test_refuses_a_merge_it_cannot_read_saying_why` failed at `:1776`, and the other case passed |
| `bin/agentic layout --check tests/skills/test_chain_check.py`; `bin/agentic layout --pairs tests/skills/test_chain_check.py`; `bin/agentic rules --check` | exit 0, no file refused; one pair, in `Test_main`, outside this work's cases; all 192 check lines hold |
| `git show --remerge-diff --ignore-submodules=none --format= --name-only 98eec3a78`; `git show --format= 98eec3a78` | printed nothing, exit 0; the combined diff holds no line |
| `git grep --no-color --no-line-number -P 'reads no merge commit\|passes that merge\|resolution changed something and still owes' -- agents docs hooks lib skills templates tests ':!agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it' \| LC_ALL=C sort \| diff - agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/keep-1.txt` | printed nothing, exit 0 |
