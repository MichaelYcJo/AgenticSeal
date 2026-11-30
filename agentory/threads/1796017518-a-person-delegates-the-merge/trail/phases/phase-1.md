# Phase 1: 1796017518-a-person-delegates-the-merge

## What this phase found

**The frame holds for phase 1 against HEAD `39de55216`, the merge of the release branch that brought #1681.** Every coordinate of `frame/plan.md` *Technical context* that phase 1 builds on stood where the frame says, read at `39de55216`: `skills/code-review/scripts/pr_wait.py#wait`, `#gh`, `#head` and `Unanswered`; `skills/code-review/scripts/chain_check.py#inspection`, `#local_root` and `#resolves`; `lib/routing.py#parse` and `#own_declarations`; `skills/implement/scripts/agentic.py#TOOLS`; and the cases of `tests/skills/test_agentic.py`, `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, `tests/behaviour/test_waiver_decided_at_start.py` and `tests/behaviour/test_release_hygiene.py`. Line numbers moved where #1681's merge edited `lib/routing.py`, and those numbers are claims about `b6a79bb3b`. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**What HEAD contradicts in the frame, which phase 1 does not edit.** At `39de55216`, the second paragraph of `docs/running/the-run.md` *The run* excepts more than the work item's own branch and pull request. It also excepts "every write to the repository's own pull requests, issues and CI that those documents order of a run", and it names its writes as examples of that rule, not as a closed list. Three frame statements are written against the narrower exception of #1681's frame at `10eccdf1f`:

- `frame/plan.md` *Overlap with the release*, the first bullet under "What this work builds on": "whose one exception is the work item's own branch and pull request".
- `frame/design.md` *Scope* item 7: the paragraph "names, beside the work item's own branch and pull request, the merge the next paragraph allows". At HEAD the paragraph names the exception as a rule with examples, so the merge is to be placed among that rule's terms.
- `frame/design.md` *Grounding* G13 quotes #1681's frame at `10eccdf1f` and is true of that commit. It is the ground D8 and *Scope* item 7 stand on, so a reader of phase 2 takes the exception from HEAD.

HEAD also leaves one question open for phase 2. A merge into the release branch is a write to one of the repository's own pull requests, and it is also "a push to any branch other than the work item's own", which the same paragraph names among the acts that wait. Phase 2's paragraph decides which of the two governs a merge `agentic pr-merge` makes. The plan's other statement on the paragraph, that it names a push to a branch other than the work item's own among the acts that wait, holds at HEAD.

**Seen red** (executed).

- `tests/lib/test_routing.py`: with `MERGE` absent, the module failed at its import on `AttributeError: module 'agentic_routing' has no attribute 'MERGE'`. With the constants written and `parse` not yet reading the row, five cases failed on `KeyError: 'merge'`: `test_accepts_the_merge_row_where_it_is_there`, `test_refuses_an_unreadable_merge_answer`, `test_refuses_an_optional_label_written_twice_as_an_answer`, `test_refuses_any_optional_row_answering_for_another` and `test_an_absent_optional_row_reads_as_nothing_over_a_built_declaration`.
- `tests/behaviour/test_waiver_decided_at_start.py::test_the_template_PARSES_into_the_NEWEST_row_it_ships[Merge-answers1-merge]` failed on "the template has no single `Merge` row" before the template held it. Its `Automation` member passed.
- `tests/skills/test_pr_merge.py` failed at collection on `FileNotFoundError` for `skills/code-review/scripts/pr_merge.py` before the command existed.
- `tests/skills/test_agentic.py::Test_main::test_accepts_each_tool_and_hands_its_script_every_argument[pr-merge-…]` failed on argparse's "invalid choice: 'pr-merge'", and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py::test_every_shipped_command_is_classified` failed naming `agentic pr-merge` as classified and not shipped, both before the `TOOLS` entry.
- The `tests/behaviour/test_release_hygiene.py` row for `pr_merge.py` and `2.92.0`: with the row deleted in the process, `timers_in` over the command printed `[(91, 'v2.92.0')]`.

**Mutation runs** (executed). Each is `bin/agentic mutate <file> --replace <old> <new> --tests "bin/test <module> -q -p no:xdist -k <cases>"`, run once after commit `37bde81b6`, and each printed `red` with `git status --short` empty after it. The failing line was read for each, and each names the guard broken.

| Unit broken | `-k` | What failed |
|---|---|---|
| read 2, `if base == _default_branch():` to `if False:` (S1) | `default_branch` | `Test_reads` S1 and `Test_main` S1, the reads holding and `main` merging |
| read 5, `if said and said["merge"] == ROUTING.MERGE_ORCHESTRATOR:` to `if True:` (S2) | `did_not_delegate` | all four S2 members, refusing nothing |
| read 6, `if item and not local:` to `if False:` (S3) | `does_not_clear_head` | both S3 members, refusing nothing |
| read 7, `if code == WAIT.PASSED:` to `if True:` (S4) | `failed_or_was_cancelled` | both S4 members |
| read 8, `if status in HOLDS_THE_TIP:` to `if True:` (S5) | `tip_head` | both S5 members |
| read 3, `if pr["headRefOid"] != sha:` to `if False:` (S6) | `whose_head_is_not` | the S6 head case, refusing nothing |
| read 4, `if local:` to `if False:` (S6) | `local_records_root` | the S6 local case, refusing nothing |
| the state after the merge, `if state == "MERGED":` to `if True:` (S7) | `github_leaves_open` | the S7 open case, exit 0 where 1 is owed |
| the merge call without `"--match-head-commit", sha` (S7) | `pinned_to_head` | the S7 call list, at its first entry |
| read 1, `if pr["state"] != "OPEN":` to `if False:` | `is_not_open` | both members |
| read 5, `if parsed["branch"] != branch:` to `if False:` | `another_branch_than_the_head` | the branch case, refusing nothing |
| read 5, `if not found:` to `if False:` | `no_declaration_names` | `IndexError` at `found[0]`, a crash and not the refusal; a second run that respelt the refusal's sentence printed `red` on the case's assertion of it |
| read 6, `if not CHAIN.resolves(top, ref):` to `if False:` | `git_cannot_resolve` | "DID NOT RAISE Unanswered" |
| `_merge_row`, `if len(values) > 1:` to `if False:` | `did_not_delegate` | the `twice` member, which read the row as not read |
| the state read after the merge, its prefix removed (S8) | `unread_after_the_merge` | the line without "`gh pr merge` exited 0, and then" |
| `lib/routing.py`, `"merge": merge if merge in MERGE_ANSWERS else None,` to `"merge": merge,` | `merge` over `tests/lib/test_routing.py` | `test_refuses_an_unreadable_merge_answer`, at `orchestrator` |

**Decision: the inspection is read against `origin/<base>`.** Design D4 read 6 names the inspection arm and no base. `chain_check.py#follows` leaves out the base's commits by the base it is given, and `agentic pr-body --base` reads the mark against `origin/<branch>` for the same reason (`pr_body.py` module docstring). A merge of the base that brought only the base's commits then leaves the inspection standing, as it does at the pull request. A base git cannot resolve is exit 2, because `follows` reads an unresolvable base as no later commit and would clear the inspection. A stale `origin/<base>` makes the command refuse more, never less. Judged against design D4 and G8.

**Decision: reads 2 to 6 are each made and each refusal named, and reads 7 and 8 run only where none refused.** Design D4 asks for exit 1 "naming each" read that did not hold, and orders the cheap reads first. The wait of read 7 can take minutes, and a merge an earlier read refuses is refused whatever the checks say. Read 1 stops the run where the pull request is merged or closed, since nothing else answers for it. Read 6 runs only where reads 4 and 5 held, since it needs a shared root and the work item. `Test_main`'s S1 case holds two refusals printed together.

**Decision: an unreadable `Merge` value is named from `lib/routing.py#table_rows`.** Design D2 asks that a value which is neither answer be named as not read. `parse` reads such a row as `None`, which is also what an absent row reads as, so the command reads the declaration's rows through the module's own splitter to name the value, and it tells a row written twice apart the same way.

**Decision: the command takes `gh`, `head` and `Unanswered` from `pr_wait.py`.** Design *Scope* item 1 names `lib/gitcmd.py` for its calls. The runners of `pr_wait.py` already wrap `lib/gitcmd.py#gh` and `#git` into the exit-2 lines the frame's S8 names, so the command reuses them rather than writing a second wrapper. It keeps a reader of its own for a JSON object, `_json`, because the cases replace the command's `gh` and the wait's `gh` separately, and `pr_wait.py#_answer` reads the wait's.

**Decision: the compare is asked with `--jq '{status: .status}'`.** GitHub's compare lists up to 300 commits and their files, and the command reads its `status` alone. `gh api` with that filter prints one JSON object, so the read stays a parser's result.

**Departure: `tests/behaviour/test_release_hygiene.py` gains a row for `pr_merge.py` and `2.92.0`.** Design *Scope* item 5 does not name the file. `frame/plan.md` *Technical context* names its exemption for "a docstring naming gh 2.92.0", and the command's docstring names that tag of `cli/cli` as the build whose `pkg/cmd/pr/merge/merge.go` grounds the flags the merge call passes (design F3).

**Departure: the template case is the `Automation` case parametrised over `Merge`.** Design *Scope* item 5 asks that the template parse with `merge` unanswered. `test_the_template_PARSES_into_the_NEWEST_row_it_ships` already held that shape for `Automation`, and `skills/implement/SKILL.md` *A new test starts from its group* asks for the case in its group.

**Cases beyond S1 to S8.** `tests/skills/test_pr_merge.py` also holds a pull request merged or closed, a branch no declaration names, a declaration whose branch is not the head branch, three values `gh` does not name, and a base git cannot resolve. Each stands on a read of design D4 that S1 to S8 do not name.

**The live shapes of `gh`'s answers** (executed, `gh` 2.92.0, read-only). `gh repo view --json defaultBranchRef` printed `{"defaultBranchRef":{"name":"main"}}`. `gh api "repos/{owner}/{repo}/compare/release/next...<fdab25567 in full>" --jq '{status: .status}'` printed `{"status":"behind"}`. `gh pr view 1706 --json state,baseRefName,headRefName,headRefOid` printed the four keys with `"state":"MERGED"`. No case and no probe of this phase ran `gh pr merge`.

**The phase boundary** (executed). The plan's narrow command, `bin/test tests/skills/test_pr_merge.py tests/lib/test_routing.py tests/skills/test_agentic.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_release_hygiene.py -q`, printed 559 passed. The wider set ran under `bin/test -q`: `tests/text`, `tests/behaviour`, and each test file outside them that `git grep -l -e 'routing\.py' -e 'agentic\.py' -e 'sdd-routing' -e 'what-a-script-gates' -e 'pr_wait\.py' -e 'chain_check' -- 'tests/*.py'` listed. Its first run failed `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview` because this work item had no `gaps.md` yet, which this phase's close writes. `uvx ruff check` and `uvx ruff format --check` passed on the nine Python files the phase changed, and `bin/agentic layout --check` exited 0. Every file of the set belongs to the one suite `bin/test` runs.

**The range read corrected two sentences of the command's docstring** (executed). `bin/agentic range agentory/threads/1796017518-a-person-delegates-the-merge --from 39de55216`, read whole, showed the docstring saying that without a resolvable base every commit the base's merge brought would read as following the inspection. `chain_check.py#follows` lists no commit against a base git cannot resolve, so the inspection would clear, and the decision above already said so. The docstring also called the command the plugin's one merging command, a count no read here keeps true. Commit `bc756713a` rewrites both. `bin/test tests/skills/test_pr_merge.py tests/behaviour/test_release_hygiene.py -q` then printed 66 passed, and `uvx ruff check` and `uvx ruff format --check` on the file passed. A sample of the tree for counts of the optional rows, `git grep -n -i -e 'three optional' -e 'Planning` or `Automation`' -e 'Planning` and `Automation`' -- ':!agentory'`, printed one line: `tests/behaviour/test_this_repository_passes_its_own_checks.py:167`, "All three optional rows are swept", which the `Merge` row made false. Commit `956eb8f61` names `OPTIONAL_ROWS` there in place of the count, and `bin/test tests/behaviour/test_this_repository_passes_its_own_checks.py -q -k every_declaration_in_this_repository_still_parses` printed 1 passed. The sample is a sample: a sentence can count the rows in other words.

**What the gate change carries** (`CONTRIBUTING.md` *What a change to a gate must carry*).

- Failure direction: the command refuses more than it allows. Any read it cannot make, a `gh` or `git` call that fails, a value it does not name and a base it cannot resolve are exit 2 with nothing merged, and the merge stays the person's, as before this work. A wrong allow would merge a pull request nobody cleared into the release branch; the release pull request into `main` still runs every check and stays the person's.
- Prompt budget: phase 1 adds no question. Question 3 is phase 2's.
- Platforms: the build ran on macOS alone. Linux and Windows run in CI on the pull request.
- What it reads: the forms the table row of `docs/running/what-a-script-gates.md` *The checks* gives. It names a `Merge` row whose value is neither answer as not read, and reads no other spelling of the row and nothing of *Why this way*.
- What it removes: design *Removes* says why no mechanism can go, and phase 1 removes nothing.
