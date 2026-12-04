# Inspection: 1796339293-every-committed-screenshot-has-its-link

The base `release/next` resolves through `release/next@{upstream}` to `6d16eb692`, the commit the newest `run:` line of `trail/gate.md` names. That run's commit, `36114fb19`, is an ancestor of HEAD `0c2b14585`. The one commit after it, `0c2b14585`, touches only `trail/gate.md`. `git show --remerge-diff --ignore-submodules=none --format= --name-only 36114fb19` printed no path. `agentic pr-body … --base 6d16eb692 --check` over the body file exited 0. It exited 0 under the installed release and under the branch's `bin/agentic`. The audit clone is `<scratch>/at-base/seal`, cloned at HEAD. The Owlery clone `<scratch>/at-base/owlery` was cloned from the crafter's clone.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The broad run stands at HEAD, or at a commit only this work item's records follow | `trail/gate.md:4` | `git log --ignore-submodules=none --no-merges --name-only 36114fb19..HEAD ^6d16eb692` | holds: `0c2b14585` alone, touching `trail/gate.md` |
| The body file is `pr.md` above the heading and the records' text below it | the body file the prompt names | `agentic pr-body agentory/threads/1796339293-every-committed-screenshot-has-its-link --body <file> --base 6d16eb692 --check`, then the same with `bin/agentic` | holds: exit 0 under both, `matches:` |
| The phase's narrow set passes | `trail/phases/phase-1.md:23`, round-1#1 `answer:` | `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/text/test_the_rules_have_one_owner.py -q` at HEAD in the audit clone | holds: 621 passed |
| Real path, #518: this branch's `agentic pr-body` writes one `## Screenshots` section with 48 links at the merge commit, `--check` passes it, and Owlery's count refuses nothing over it | `trail/phases/phase-1.md:25`, `frame/plan.md` *Phases* row 1 | at HEAD's `bin/agentic`, in the Owlery clone at a `git merge --no-ff --no-edit` of `pr518` (`ef904887`) into `8fb1e4417`; `pr-body agentory/threads/1796009936-the-commits-show-what-the-inspection-reads --body …`, then `--check`; `test_tmp_owlery_count.py` over `pr-check/lib/shots.py` at `40b6cea39` | holds: exit 0, 48 `- ![` lines, 48 files under `ls-tree`; `--check` exit 0; count 0 |
| Real path, #518: with the section's lines removed, `--check` exits 1 naming each of the 48 files, and Owlery's count refuses all 48 | `trail/phases/phase-1.md:25` | the same, over the body with every `- ![` line removed | holds: exit 1, 48 distinct `the link of` paths; count 48 |
| Real path, #518: `chain_check.py` with a payload of the whole body refuses no body line, and with the bare body refuses one line naming the 48 files | `trail/phases/phase-1.md:25` | HEAD's `chain_check.py --baseline 8fb1e4417 --root <owlery clone>`, `GITHUB_HEAD_REF=feat/426-the-commits-show-what-the-inspection-reads`, `GITHUB_EVENT_PATH` a payload of each body | holds: exit 0 with no `the link of`; exit 1, one line, 48 distinct paths |
| The body composed at #518's head is byte-identical to the one at the merge commit (G5) | `trail/phases/phase-1.md:25` | `pr-body` at `pr518`, then `cmp` | holds: `cmp` exit 0 |
| #537's head writes 18 links | `trail/phases/phase-1.md:25` | `pr-body agentory/threads/1795925778-a-stage-on-the-approval-line-opens-its-record` at `6a704ac90` | holds: exit 0, 18 links, 18 files under `ls-tree` |
| `test_refuses_a_body_lacking_a_screenshots_link_naming_the_file` is red with `links` left out of `compared` | `trail/phases/phase-1.md:21` | `links` replaced by `[]` in `pr_body.py#compared`'s `_folded` call, at HEAD otherwise | holds: 1 failed. The body with the section is refused as a body "the records do not give", so the line read is the guard's |
| A case is red with `--literal-pathspecs` dropped from `newest` | `trail/phases/phase-1.md:20` | that flag removed from `lib/screenshots.py#newest`, `bin/test tests/lib/test_screenshots.py -q` | holds: `Test_newest::test_refuses_to_read_a_path_as_a_pattern` failed alone |
| A case is red with the link's path left unencoded | `trail/phases/phase-1.md:20` | `path=encoded(path)` replaced by `path=path` in `lib/screenshots.py#links` | holds: `Test_links::test_accepts_one_line_for_each_file_in_the_form_owlery_reads` failed alone |
| round-2#1, first judged clause: the pin holds the README.ko.md fix | round-2#1 `answer:` | `README.ko.md` taken from `97d5e70d7`, before the fix, then `bin/test tests/text/test_the_rules_have_one_owner.py -k test_the_readmes_do_not_have_the_proofer_read_pr_md`; restored, run again | holds: 1 failed at the third assertion, which reads the new Korean words in `README_KO`; 1 passed at HEAD |
| round-2#1: the record's snippet applied as written | round-2#1 `answer:` | read `git show 1f97edf70` against `trail/rounds/round-2.md:78-85` | holds: lines 316 and 317 of `README.ko.md` read as the snippet, the rest of line 318 as it stood |
| round-2#1, second judged clause: the fix alters no format another program reads | `skills/implement/orchestration.md` *A small change* | read `git show 1f97edf70`: README prose and one test's expected words | holds |
| round-2#1: its class, the sentence stating what the inspector checks the body against, has no third statement | round-2#1 `answer:` | the record's `evidence:` search, `git grep -n -E "records give\|records' text\|…" -- . ':!agentory/threads' ':!tests'`, at HEAD | holds: `README.md:315` and `README.ko.md:316` state it with the links; the other lines printed are those round 2 read and judged, `skills/implement/scripts/agentic.py:167` among them, and `docs/forms/the-inspection.md:22`, which `## Rule changes` reaches (a sample, rule 12) |
| The chain check owes the inspector a confirmation of round-2#1 and nothing else | the spawn prompt | `python3 skills/code-review/scripts/chain_check.py --baseline 6d16eb692 --root <worktree> --inspecting` | holds: exit 0, round-2#1 named as "the inspector's confirmation is owed" |
| No commit after round 2's record touches a path outside the records that no finding names | the records arm | `git log --name-only 97d5e70d7..HEAD` | holds: `1f97edf70` (round-2#1), then records-only commits and the merge `36114fb19` |
| `## Removes` reads `nothing`, and the changelog names no removal from the tree | `frame/design.md` `## Removes`, `changelog.md` | read | holds: nothing to confirm absent |
| No line of `trail/gate.md` names a file failing in one run of two | `trail/gate.md` | read | holds |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | `agentic pr-body` writes one link for each blob git carries under the work item's `screenshots/` at HEAD, at the newest commit that changed it, in a section after *Operational impact* and outside the fold. The body arm and `--check` refuse a body lacking one and name the file. `## Removes` reads nothing, and the rules go to `## Rule changes` | the issue's *Done when* through `agentic pr-body`, one of the two routes it names, and the owner's comment asking that the links come from the tree. The diff: `lib/screenshots.py`, `pr_body.py`'s section, fold and refusals, and *Scope* item 5's texts. The real-path runs above | none. H5 names no file for which `git log` gives no commit; the build filled that as a gap (`NO_COMMIT`), round 1 read it, and no frame sentence contradicts HEAD there |
| the build | phase 1 delivers *Scope* items 1 to 6 and H1 to H5 with no departure. The fix pass `78de700cd` renamed the printed lines and the README and skill sentences | the design, the diff and the re-runs above | none that the tree contradicts. The fix pass changed `pr_body.py`, a path the #518 run covers, and its `answer:` names no run on the real path and writes no `gaps.md` row for one (`skills/implement/fix-pass.md` *The narrow set, then the read of the range*). Round 2's *Not judged* gives that run to the orchestrator, and no record shows it was taken. This audit took it at HEAD, and it holds (rows 4 to 8 above) |
| the last round | round 2 reopens round-1#1 for `README.ko.md:316-317`, fixed at `1f97edf70`, and confirms round-1#2 and round-1#3 | the diff at its target and at HEAD. Its close's claims hold, as re-run above | none |
| the changelog | the body shows each committed screenshot, refuses a body lacking one naming the file, keeps every link across a records-only commit, a merge of the base and the merge ref, and needs `agentic pr-body` run again on a pull request already open | the design's H1 to H5 and S1 to S9, the diff, and the issue's figures (12, 18, 12 and 48 shots, 90 in all; one miss in five caught) | none |
| the orchestrator's part of the pull request body | `Closes #1730`, the two cells of the prefix row of *Judgments of the run*, the attribution line | the list of `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*. The issue is finished by the work. `frame/questions.md` holds no row, and no *Alternatives considered* row stands against the orchestrator. Both language keys read English, so no `pr.<lang>.md` is owed | none |

```iadd
target: 0c2b14585 against 6d16eb692
confirms: round-2#1
Verdict: cleared
```

## Re-audit at 6c7be5994

The block above audited `0c2b14585`. Since that commit, `abff2be61` added this file. `4bb258c13` and `8792a0fcd` changed `tests/lib/test_screenshots.py`. `aff93e314` added `trail/rounds/round-3.md`, and `6c7be5994` added a run to `trail/gate.md`. No merge of the base came after `0c2b14585`, and `release/next@{upstream}` still resolves to `6d16eb692`. This audit re-runs the claims whose coordinates those commits touched, and reads the parties again.

### Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The broad run stands at HEAD, or at a commit only this work item's records follow | `trail/gate.md`, newest `run:` line | `git log --ignore-submodules=none --no-merges --name-only aff93e314..HEAD ^6d16eb692` | holds: `aff93e314` is an ancestor of HEAD, and only `6c7be5994` follows it, which touches only `trail/gate.md` |
| The body file is `pr.md` above the heading and the records' text below it | the body file the prompt names | `agentic pr-body agentory/threads/1796339293-every-committed-screenshot-has-its-link --body <file> --base 6d16eb692 --check`, run under the installed release and again under `bin/agentic` | holds: exit 0 under both |
| No confirmation is owed, and no commit after the last record is left unread | the records arm | `python3 skills/code-review/scripts/chain_check.py --baseline 6d16eb692 --root <worktree> --inspecting` | holds: round 3 holds no `fixed` finding. The check names the lapse of the block above and its `confirms: round-2#1`, which round 3 now carries itself, so this block names no `confirms:` |
| The phase's narrow set passes at HEAD | `trail/phases/phase-1.md:23` | `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/text/test_the_rules_have_one_owner.py -q` | holds: 621 passed |
| The rewritten cases still fail when `--literal-pathspecs` is dropped from `newest` | `trail/phases/phase-1.md:20`, round 3 *Confirmations* | the flag removed from `lib/screenshots.py#newest`, then `bin/test tests/lib/test_screenshots.py -q` | holds: only `Test_newest::test_refuses_to_read_a_path_as_a_pattern` failed |
| The rewritten cases still fail when the link's path is left unencoded | `trail/phases/phase-1.md:20`, round 3 *Confirmations* | `path=encoded(path)` replaced by `path=path` in `lib/screenshots.py#links` | holds: only `Test_links::test_accepts_one_line_for_each_file_in_the_form_owlery_reads` failed |
| The rewritten cases still fail when git's paths are decoded as Latin-1 | round 3 *Probes* | `path.decode("utf-8", "surrogateescape")` replaced by `path.decode("latin-1")` in `lib/screenshots.py#listed` | holds: the two cases round 3 names failed, and no other case did |
| The cases pass on every leg, Windows included | round 3 *Not judged* row 1, `gaps.md` `## Not verified` row 2 | `gh api repos/MichaelYcJo/AgenticSeal/actions/runs/47238180008` | holds at the run's level: the `tests` run at `6c7be5994` concluded `success`. The jobs listing answered HTTP 502 three times, so the result of each leg was not read |

### The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | unchanged since the block above | the same as above | none |
| the build | `4bb258c13` and `8792a0fcd` change only how each case builds its repository: names go into git's index with no file on disk, and `core.protectNTFS` is set to false. The assertions do not change | the diff since `0c2b14585`; the mutants above. `lib/screenshots.py` reads only `ls-tree` and `git log` on the path that gives a listing | none |
| the last round | round 3 opens no finding, confirms round-2#1, and leaves the Windows result to the pull request's leg | the diff at its target and at HEAD; the run at `6c7be5994` | none |
| the changelog | unchanged since the block above | the same as above | none |
| the orchestrator's part of the pull request body | unchanged since the block above | the same as above | none |

```iadd
target: 6c7be5994 against 6d16eb692
Verdict: cleared
```
