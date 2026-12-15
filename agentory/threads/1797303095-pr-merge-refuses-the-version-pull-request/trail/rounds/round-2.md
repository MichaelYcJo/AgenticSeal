# Review round 2: 1797303095-pr-merge-refuses-the-version-pull-request

```iadd
target: 98c9db06, fixes 4491546e..98c9db06
```

This is a verifying round. It reviews the fix diff `4491546e..98c9db06`: the frame correction at `1ab5f490`, the fixes at `e0aa7a5c`, `cdb5645d` and `d7bc57fc`, and the record of round 1 at `98c9db06`. The range holds no merge commit (`git log --merges 4491546e..98c9db06` printed none). In this record, `<clone>` is a `git clone --no-local` of the branch's worktree in the round's scratch directory, checked out at `98c9db06`, with its own virtual environment built there by `bin/test`.

Carried from round 1, not re-established: the coordinate `lib/routing.py:448-488` for the three cases in which `own_declarations` returns none (HEAD names no branch, the `Branch` row names another branch, git fails), and round 1's stage 1 verdicts on the code outside the fix diff, which this round did not review again. Every verdict below was reached at the target.

The chain check, run over the worktree against `release/next` at `ead72190`, printed one notice at a line of `frame/design.md`, the one round 1 weighed. The notice reads: "this `to` repeats a passage of `skills/implement/routing-question.md`: 1 of its runs of 15 words stand there, one of them "row of frame/questions.md waits on the person's look at the result ( section-citation ), and"". The fix diff does not touch that operation. The run stands in the operation's own `from` (`frame/design.md:96-101`) up to its closing parenthesis, and the `to` adds only the word "and" to it, so the round weighs it as no finding, as round 1 did.

The round leaves nothing open. What comes due is the orchestrator's: the runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

Two observations stand outside the findings, since neither changes what the merged tree does or what a reader acting at a step does. First, `test_merges_the_version_move_through_main` (`tests/skills/test_pr_merge.py:1000`) calls `MERGE.main` and now stands in `Test_reads`, while the module docstring (`tests/skills/test_pr_merge.py:1`) says "one class per function" and `Test_main` holds the other end-to-end cases. `agentic layout --check tests` accepts it where it stands. Second, the `agentic red` command that `trail/phases/phase-1.md` quotes selects `-k 'Test_the_texts or version_pull or narrows or bound_fails'` in `tests/skills/test_pr_merge.py`. At the target the two text cases stand in `tests/text/test_the_version_pull_request_is_delegated_in_the_texts.py` and no class is named `Test_the_version_pull_request`, so a re-run of that command at HEAD would select only some of the cases it selected at `84466085`. The fix pass's close of finding 2 states its own red for the moved text cases.

## Findings

No finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the docstring bullet of `skills/code-review/scripts/pr_merge.py:103-121` now says the one-file bound keeps the grant from a pull request of more than one file, and that a one-file change outside the records root that no work item carries passes it whatever it changes, a change taken `direct` among them. It leaves the judgment of whether such a pull request is the version move to the orchestrator, citing `docs/running/what-a-script-gates.md` *The checks*. `docs/running/what-a-script-gates.md:112`, the `agentic pr-merge` row, names that judgment in its `Agent` cell. `_bound` (`:307-323`) reads the count and the records-root clause and nothing more, so the sentence matches the code. The frame's first out-of-scope bullet (`frame/design.md:59`) is rewritten in place. The last row of `frame/plan.md` *Judgments of the run* (`:67`) opens with the words of a correction row and states the same. That row governs `frame/plan.md:24` and `:25` too, which say the bound keeps the grant to the version move, so neither sentence is a statement of the frame. Class: `git grep -n -F 'direct' 98c9db06 -- skills/code-review/scripts/pr_merge.py <the work item's frame>` printed the corrected docstring line `:114` and the frame lines the close lists. The search over the lines the branch adds to `docs`, `skills`, `lib` and both READMEs for `direct`, `bound`, `one file` and `no work item` printed no sentence that says the bound refuses a change taken `direct`. `docs/running/the-run.md` states the one-file read as the code makes it. These searches are a sample, since a sentence in other words escapes them. Executed and read.

```iadd
confirms: round-1#2
```
What holds: `_bound` (`skills/code-review/scripts/pr_merge.py:311-316`) refuses a count other than one with `no routing.md names the branch checked out here, and the pull request changes <n> files, not one, so it is no version move alone, and no delegation of its merge was read`. `reads` calls `_bound` only in the branch where `own_declarations` gave no declaration (`:497-505`), so the opening clause holds on every path into the unit. Each of the three cases the close lists reaches that line first, the detached checkout among them. The records-root line (`:317-322`) still says `no work item delegated its merge`. It is reached only by a pull request of one file under the records root, which a work item's pull request is not, as the close says. The round broke the new opening back to the old words in `<clone>`, and four cases failed (`## Probes`): the narrowed case, both count parameters of the bound case, and the case that names each refusal together. Those four are the places the finding's `location:` and its search named. The narrowed case's docstring (`tests/skills/test_pr_merge.py:574-578`) now says the refusal names the missing declaration beside the count. `frame/design.md` `## Removes`, row 1 (`:172`), is rewritten in place to say the bound's refusal opens with the same diagnosis. `git grep -n -F 'no work item delegated its merge' 98c9db06 -- skills tests docs` prints only the records-root line at `pr_merge.py:321` and its case at `test_pr_merge.py:893`. A search of `docs`, `skills`, the READMEs and `lib` for the refusal's words printed no text outside `pr_merge.py` and its cases that quotes the bound's line, so no document the orchestrator reads holds the old wording. Executed and read.

```iadd
confirms: round-1#3
```
What holds: the docstring now ends the bullet with "The declarations are read at HEAD before the checks, and read 8 then refuses a head that does not hold the base's tip, so no merge is made unless every declaration of the base was among them" (`skills/code-review/scripts/pr_merge.py:118-121`). `reads` takes the declarations at `:505` and calls `_compare`, read 8, at `:511`, after the checks, and it refuses unless the compare's `status` reads `ahead` or `identical`, as the docstring's read 8 (`:54-55`) states. `git grep -n -F 'read 3' 98c9db06 -- skills/code-review/scripts/pr_merge.py` prints nothing. Executed and read.

What matched: whether the change does what #1986 asks, within the fix diff. The fix diff changes the bound's refusal wording, two docstring sentences and where cases stand, and no read of the version path. `gh pr view 1976 --json files` lists one file, `.claude-plugin/plugin.json`, so the version's pull request of the last release passes the bound the fix diff left as it was. Executed and read.

What matched: whether what worked before still works. The move lost no case: the two modules ran 59 cases at the target, the count round 1 ran in `tests/skills/test_pr_merge.py` alone at `4491546e`, now 57 there and 2 in the new text file. `Test_reads` holds no method name twice, so no moved case shadows another. The moved class defined no fixture and no class attribute, so no case gained or lost one. `bin/agentic layout --check tests` exits 0 at the target, the check whose refusal the move answers. Executed.

What matched: whether the tests protect the change at the seams the fix diff touches. The seams are the bound's refusal, which the orchestrator reads, and the cases' new places. The round broke the refusal's opening, and four cases failed. The moved cases ran at their new places in the baseline run. The fix pass's red for the two text cases, made by removing each pinned sentence, is a claim that an `in` assertion of the whole sentence settles on reading. Executed and read.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite beyond the two modules the round ran, the repository-wide lint and the typecheck: `unverified`, since no agent runs them (contract rule 2) | the whole tree at `98c9db06` | the orchestrator, at the broad run |
| The run on the real path, the first merge of a version's pull request through `bin/agentic pr-merge <N>` after this work item merges. `gaps.md` names that act and its party as the phase's *Verified by* cell does, so the open row is no finding | `agentory/threads/1797303095-pr-merge-refuses-the-version-pull-request/gaps.md` | the orchestrator of the run that opens that pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_merge.py tests/text/test_the_version_pull_request_is_delegated_in_the_texts.py -q -p no:xdist` in `<clone>` at `98c9db06`, unchanged, the baseline the break is read against | 59 passed |
| `bin/test tests/skills/test_pr_merge.py -q -p no:xdist` in `<clone>`, with the opening `no routing.md names the branch checked out here, and the pull ` of `_bound`'s count refusal (`skills/code-review/scripts/pr_merge.py:313`) cut back to `the pull `, restored after through the `Edit` tool, `git status --porcelain` empty after | 4 failed: `Test_reads::test_refuses_a_branch_no_declaration_names_where_the_bound_fails`, `Test_reads::test_refuses_a_pull_request_the_bound_does_not_hold[none]` and `[two]`, and `Test_reads::test_names_each_refusal_together_and_waits_on_nothing`; 53 passed |
| `bin/agentic layout --check tests` in `<clone>` at `98c9db06` | exit 0, `201 files read, 0 refused`; the new text file is reported as declaring no `TARGET`, as other files under `tests/text/` are |
| `awk` over `class Test_reads` to `class Test_main` of `tests/skills/test_pr_merge.py`, the method names through `sort` and `uniq -d` | no name printed |
| `gh pr view 1976 --json files,title,baseRefName` | one file, `.claude-plugin/plugin.json`, base `release/next` |
