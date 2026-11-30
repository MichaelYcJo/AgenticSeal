# Review round 1: 1796017518-a-person-delegates-the-merge

```iadd
target: 11626a4c9 against origin/release/next
```

The round reviewed the branch against `origin/release/next` at `523bbc6ee`, which is also the merge base, so the range holds the branch's own commits and the merge `39de55216`, which brought only #1681's commits and no resolution. No earlier round stands, so no fact was carried; every coordinate below was opened at `11626a4c9`. The records read whole were `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-2.txt`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md` and `trail/phases/phase-2.md`. No `pr.<lang>.md` stands, since `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared.

## Findings

### 1. The `Merge` row is read from the working tree, so an uncommitted row grants a merge that HEAD's `routing.md` refuses

```iadd
severity: must
location: `skills/code-review/scripts/pr_merge.py:199-227`, `skills/code-review/scripts/pr_merge.py:230-258`, `skills/code-review/scripts/pr_merge.py:37-38`, `skills/code-review/scripts/pr_merge.py:57-59`, `docs/running/what-a-script-gates.md:107`, `lib/routing.py:118-123`, `tests/skills/test_pr_merge.py:199`
evidence: executed `bin/test <scratch>/round-1/test_tmp_pr_merge_probe.py -q -p no:xdist -s -p no:cacheprovider`; read `lib/routing.py:390-445`, `skills/code-review/scripts/chain_check.py:520-531`
```

Why it matters: the delegation is the one read that says the person gave the run this merge, and the command takes it from a file nobody committed. Every other read answers for the commit the merge is pinned to. The command's docstring says so at `pr_merge.py:57-59`: "Every later read answers for HEAD, and the merge is pinned to it". Read 6 holds to that: `chain_check.py#inspection` reads `inspection.md` through `read_record`, which is `git show HEAD:<rel>` while `WORKTREE` stays `False` (`chain_check.py:520-531`). Read 5 does not. `_delegation` takes the item from `lib/routing.py#own_declarations` (`lib/routing.py:390-445`), whose `declarations` opens each `routing.md` on disk, and `_merge_row` (`pr_merge.py:199-210`) opens the same file on disk again with `open(path)`.

The probe confirmed it (executed). The repository of `tests/skills/test_pr_merge.py#delegated` was built with `routing.md` committed with no `Merge` row in one case and with `Merge` `the person` in the other. Only the working tree's copy was then edited to read `the orchestrator`, and `git status --short` printed ` M agentory/threads/1780000000-a-work-item/routing.md`. `MERGE.main(["12"])` exited 0 in both cases and called the stubbed `gh pr merge`. So a row that the person's recorded answer, the inspector and the pull request's check all read as `the person` or as absent gets a merge from an edit no commit holds. The frame's D2 records the delegation as a `routing.md` row and D4 read 3 pins every read to HEAD. A row in the working tree is a record that no party has read.

Claimed: `docs/running/what-a-script-gates.md:107` says the command reads "the `Merge` row of the work item's `routing.md` through `lib/routing.py#own_declarations`", and `lib/routing.py:120-123` says the row "is read at the merge, by `agentic pr-merge` ... through `own_declarations`". Both are true of the code, and neither says the row is the working tree's copy. The fix changes what the row says, so each of those sentences says HEAD.

The fix reads the declaration at HEAD. `own_declarations` still picks the work item, since a branch's checkout is what names the run, and the row and the branch are then read from git:

```python
def _merge_row(path, top):
    """Read 5's last part: None where the declaration at PATH, as git
    carries it at HEAD, reads `Merge` `the orchestrator`, else why the
    person did not delegate the merge."""
    rel = "/".join(os.path.relpath(path, top).split(os.sep))
    # HEAD's copy: the one the inspection cleared and the merge is pinned
    # to. `CHAIN.WORKTREE` is never set by this command, so `read_record`
    # is `git show HEAD:<rel>`; precondition: REL is `/`-joined, as above.
    text = CHAIN.read_record(top, rel)
    if text is None:
        return f"`{rel}` is not committed at HEAD, {NOT_DELEGATED}"
    said = ROUTING.parse(text)
    # ...the rest of the function as it stands, reading TEXT and SAID
```

`_delegation`'s comparison of `parsed["branch"]` with the head branch reads HEAD's parse as well, so a branch row edited only on disk is no answer either. `read_record` raises `gitcmd.Unrun` where git does not answer, which `main` already catches as `gitcmd.Failed` at exit 2. The docstring's read 5 (`pr_merge.py:37-38`) and its bullet **The delegation is the `Merge` row, in its one spelling** (`pr_merge.py:63-66`) say "as git carries it at HEAD", and so do `what-a-script-gates.md:107` and `lib/routing.py:120-123`. `frame/design.md` D4 read 5 and *Data & interfaces* name `own_declarations` alone, and the orchestrator folds them. The case below goes into `Test_reads` of `tests/skills/test_pr_merge.py`; against the code at `11626a4c9` it fails at its first `assert`, as the probe showed:

```python
@pytest.mark.parametrize("committed, said", [
    (None, f"`agentory/threads/{ITEM}/routing.md` holds no `Merge` row, so "
           "the person did not delegate the merge"),
    ("the person", f"`agentory/threads/{ITEM}/routing.md` reads `Merge` "
                   "`the person`, so the person did not delegate the merge"),
], ids=["absent at HEAD", "the person at HEAD"])
def test_refuses_a_merge_row_only_the_working_tree_holds(
    self, tmp_path, monkeypatch, committed, said
):
    """D2 and D4 read 3: the delegation is the row HEAD carries. A row
    written on disk and never committed grants nothing."""
    sha = delegated(tmp_path, monkeypatch, merge=committed)
    write(tmp_path / "repo" / "agentory" / "threads" / ITEM, "routing.md",
          routing_text("the orchestrator"))
    hub = serve(monkeypatch, answers(sha))
    assert MERGE.reads(12, sha) == (BASE, [said])
    assert "wait" not in hub.verbs()
```

```iadd
verdict: fixed 8284d76eb
location: `docs/running/the-run.md:109`, `agentory/threads/1796017518-a-person-delegates-the-merge/changelog.md:3`
answer: The finding holds. 8284d76eb reads the declaration at HEAD in `_delegation` (`skills/code-review/scripts/pr_merge.py:261-280`): `own_declarations` still picks the work item, and its `routing.md` is then read once through `CHAIN.read_record(top, rel)`, whose `parse` gives both the `Branch` compared with the head branch and the `Merge` row `_merge_row` reads, so `_merge_row` now takes the text and the parse and opens no file. The paste-ready fix was read against the code and applied in my own words in three places. First, where HEAD carries no `routing.md` at that path, or carries one that does not parse, the command refuses with one line, "`<rel>` holds no declaration as HEAD carries it, so the person did not delegate the merge", in place of the round's "is not committed at HEAD": `parse` returns None for both, and either leaves no `Branch` to compare. Second, the old "could not be read" refusal goes, since no file is opened. Third, at a local root git carries no declaration, so read 5 is no longer made there (`pr_merge.py:353-362`), and the local root's refusal now says that neither the declaration nor the inspection git carries can be read; without that, the local-root case would have been held by two guards. The round's case is in `Test_reads` as given (`tests/skills/test_pr_merge.py:311`). It was seen red against the code at f17d31ef5, failing at its first `assert` with `('release/next', []) == ...` for both parameters, and again by `bin/agentic mutate` with `text = CHAIN.read_record(top, rel)` replaced by a read of the file on disk. Two cases were added beside it, each seen red. `test_refuses_a_declaration_head_does_not_carry` (`:347`) was red at f17d31ef5, where the refusal list held only the lapsed inspection, and red under `bin/agentic mutate` with the refusal's text emptied. `test_refuses_a_branch_row_only_the_working_tree_holds` (`:326`, committed in 075de9067) was red under `bin/agentic mutate` with `said["branch"]` replaced by `_parsed["branch"]`, the disk's parse: its failing line lacks the branch refusal, and the lapsed inspection stands in its place because the item got past read 5. The docstring's read 5 and its bullet now say "as git carries it at HEAD" (`pr_merge.py:37-40`, `:70-78`). So do `docs/running/what-a-script-gates.md:107`, `lib/routing.py:120-125`, `docs/running/the-run.md:109-110` and the changelog fragment's sentence of what the command reads. The finding's search, run again after the last fix commit, was `git grep -n -F "own_declarations" -- skills/code-review/scripts/pr_merge.py docs/running/what-a-script-gates.md lib/routing.py agentory/threads/1796017518-a-person-delegates-the-merge`. It prints `pr_merge.py:37`, `:71` and `:245`, `what-a-script-gates.md:107` and `lib/routing.py:123`, which are the rewritten places or the call itself. It also prints `what-a-script-gates.md:108` and `lib/routing.py:106`, the hook's `Automation` row, which the hook reads from disk by design and which is not this fact. `lib/routing.py:386` and `:391` are the function itself. `frame/design.md:31` is F6, a grounding fact that stays true. `frame/design.md:46` and `:110` are the orchestrator's fold at f17d31ef5, which says HEAD. `frame/plan.md:7` and `trail/phases/phase-1.md:5` state the tree at named commits. The lines it prints of this record are the findings' own text.
```

The search `git grep -n -F "own_declarations" -- skills/code-review/scripts/pr_merge.py docs/running/what-a-script-gates.md lib/routing.py agentory/threads/1796017518-a-person-delegates-the-merge` printed the places named above, and `frame/design.md:31`, `:46` and `:109`, `frame/plan.md:7` and `trail/phases/phase-1.md:5`. The frame lines are the orchestrator's to fold, and the plan and phase lines state the tree at a named commit and stay. A sentence that says the row is read without the function's name escapes the search, so the search is a sample.

### 2. The base is read before the wait and never again, and `gh pr merge` merges into whatever base the pull request names when it runs

```iadd
severity: must
location: `skills/code-review/scripts/pr_merge.py:308-346`, `skills/code-review/scripts/pr_merge.py:349-354`, `skills/code-review/scripts/pr_merge.py:28-49`, `skills/code-review/scripts/pr_merge.py:85-88`, `docs/running/the-run.md:113-115`
evidence: executed `bin/test <scratch>/round-1/test_tmp_pr_merge_probe.py -q -p no:xdist -s -p no:cacheprovider`, `gh pr merge --help`; read `skills/code-review/scripts/pr_wait.py:304-342`
```

Why it matters: the refusal of the default branch is the mechanism D1 names for "no path merges into `main`", and it stands on a read taken minutes before the merge. `reads` takes `baseRefName` once, from read 1 (`pr_merge.py:313-314`), and compares it with the default branch at read 2 (`:318`). Then `pr_wait.py#wait` runs; its loop reads `state`, `mergeable`, `headRefOid` and `statusCheckRollup` and never `baseRefName` (`pr_wait.py:304-342`), and it can poll for as long as CI runs. The compare at read 8 uses the base name stored at read 1, and `merge` calls `gh pr merge <N> --squash --match-head-commit <sha>` (`:354`), which merges into the base the pull request names at that moment. The probe's call log under `main` (executed) was `view, repo, wait, checks, runs, checks, compare, merge, state`. The one call that reads `baseRefName` was at index 0, and the merge at index 7. `gh pr merge --help` at 2.92.0 (executed) lists `--match-head-commit SHA` and no flag that pins the base, so the call cannot hold the base itself.

So a pull request retargeted to the default branch during the wait passes every read and is squashed into the default branch. A person can retarget it by hand, and GitHub retargets open pull requests on its own where their base branch is deleted after a merge. Design D4 orders "the reads a wait can make stale last", and the base is such a read; the code follows D4's numbered list, which puts it first. The docstring (`pr_merge.py:85-88`) says only that `--match-head-commit` refuses a moved head, which is true. `docs/running/the-run.md:113-115`, "the command reads the repository's default branch and refuses a pull request whose base it is", holds only for the base at read 1.

The fix reads the pull request once more after the compare, so the base the merge takes was read seconds before it rather than before the wait. A window of one call stays, and no flag of `gh pr merge` closes it, so it is named as a limit:

```python
    refused = _compare(base, sha)
    if refused:
        return base, refused
    # Read 9: the pull request again, after the wait. `--match-head-commit`
    # pins the head and nothing pins the base, so a pull request retargeted
    # while the checks ran would be merged into the base it names now.
    again = _view(number)
    if again["state"] != "OPEN":
        return base, [f"the pull request is {again['state'].lower()}, not open"]
    if again["baseRefName"] != base:
        return base, [
            f"the pull request's base moved from `{base}` to "
            f"`{again['baseRefName']}` while the checks were read, so no read "
            "here answers for the branch the merge would write"
        ]
    if again["headRefOid"] != sha:
        return base, [
            f"the pull request's head moved from {sha} to "
            f"{again['headRefOid']} while the checks were read"
        ]
    return base, []
```

```iadd
verdict: fixed 8284d76eb
location: `docs/running/what-a-script-gates.md:107`, `skills/code-review/gate-to-pull-request.md:55-56`, `tests/skills/test_pr_merge.py:380`, `agentory/threads/1796017518-a-person-delegates-the-merge/changelog.md:3`
answer: The finding holds. 8284d76eb adds read 9 to `reads` (`skills/code-review/scripts/pr_merge.py:371-386`). After the compare, it reads `gh pr view <N> --json baseRefName` and refuses at exit 1, naming both names, where the base moved from the one read 1 read. It raises `Unanswered`, exit 2, where the answer holds no non-empty `baseRefName` string. The paste-ready fix was read against the frame and written in my own words. The orchestrator's fold at f17d31ef5 names the call as `gh pr view <N> --json baseRefName` in D4 read 9 and in *Data & interfaces*, so read 9 asks for that field alone and does not call `_view` again for `state` and `headRefOid`. The head is pinned by `--match-head-commit`. A pull request closed or merged in the window is not read again, and what `gh pr merge` answers for one is part of the existing `gaps.md` row on a real pull request. D4 read 9 says the base is "still not the default branch", and no second compare with the default branch is made: a base equal to read 1's is the name read 2 compared, so a second compare could never refuse and would be a guard no case can turn red. A base moved to the default branch is refused as a moved base, which the case below holds. The module docstring gains read 9, says reads 7 to 9 are made in order, and its bullet **The merge is a squash pinned to HEAD, and nothing more** says that nothing pins the base and that one call stays between read 9 and the merge (`pr_merge.py:46-47`, `:49-55`, `:100-104`). `docs/running/the-run.md:116-119` says the base is read again after the checks, that a base that moved is refused, and that one call stays between that read and the merge with nothing to close it. `docs/running/what-a-script-gates.md:107` names the read and the refusal. `skills/code-review/gate-to-pull-request.md:55-56` lists the pull request's base among what the command reads again at the merge; it is outside the finding's location and was found by `git grep -n -e "pr-merge" -e "pr_merge" -- ':!agentory' ':!tests' ':!skills/code-review/scripts/pr_merge.py'`, read line by line, which is a sample. The rewrap that the paragraph's longer line needed is 5ca769fb0. `test_refuses_a_base_that_moved_while_the_checks_were_read` (`tests/skills/test_pr_merge.py:380`) serves the second read as the `Hub` verb `base`, answered with `baseRefName` `main`, and asserts the refusal and that `base` follows `compare`. It was red against f17d31ef5 with `('release/next', []) == ...`, and red under `bin/agentic mutate` with `if again != base:` replaced by `if False:`. The `base again` parameter of `test_refuses_a_value_gh_does_not_name` was red at f17d31ef5 (`DID NOT RAISE Unanswered`) and under `bin/agentic mutate` with the string guard replaced by `if False:`. `test_accepts_a_cleared_delegated_pull_request_into_the_release_branch` lists `base` last and pins the call as `("pr", "view", "12", "--json", "baseRefName")`.
```

The module docstring's list *What it reads* gains read 9, and its bullet **The merge is a squash pinned to HEAD, and nothing more** says that nothing pins the base and that read 9 is taken last for that reason. `docs/running/the-run.md:113-115` says the base is read again after the checks. `frame/design.md` D4 gains the read, and *Data & interfaces* the call; both are the orchestrator's to fold. The case for `Test_reads` serves `view` twice, the second answer with `baseRefName` `main`, and asserts the refusal and that `merge` is not among the verbs; `Hub` already answers a verb from a list in order. `test_accepts_a_cleared_delegated_pull_request_into_the_release_branch` then lists `view` once more at the end of its verbs.

### 3. The refusal where two declarations name the checked-out branch has no case

```iadd
severity: should
location: `skills/code-review/scripts/pr_merge.py:241-249`, `tests/skills/test_pr_merge.py:199`
evidence: executed `grep -c "more than one routing.md" tests/skills/test_pr_merge.py`, which printed 0
```

Why it matters: design D4 read 5 states that `own_declarations` "gives one declaration", and `_delegation` holds that with `if len(found) > 1:` (`pr_merge.py:241`). Without that guard, `found[0]` is read. That is the first directory in sorted order, and if its row reads `the orchestrator`, its delegation answers for another work item's pull request. `trail/phases/phase-1.md` *Cases beyond S1 to S8* names the case of no declaration and the case of a declaration for another branch, but not this one, and its mutation table removes neither guard of the branch count. No case of `tests/skills/test_pr_merge.py` holds the sentence the guard prints. The guard is behaviour the diff adds and the frame states, so this is the *Regression test* row's `should`.

```python
def test_refuses_two_declarations_of_the_checked_out_branch(
    self, tmp_path, monkeypatch
):
    """D4 read 5: one declaration. Two work items naming the branch
    cannot say whose delegation this merge is."""
    sha = delegated(tmp_path, monkeypatch)
    other = tmp_path / "repo" / "agentory" / "threads" / "1780000001-another"
    write(other, "routing.md", routing_text("the orchestrator"))
    hub = serve(monkeypatch, answers(sha))
    _base, refused = MERGE.reads(12, sha)
    assert len(refused) == 1 and refused[0].startswith(
        "more than one routing.md names the branch checked out here"
    ), refused
    assert "wait" not in hub.verbs()
```

Under finding 1's fix, the second declaration has to be committed for the case to read it as git carries it. Its red is shown with `if len(found) > 1:` replaced by `if False:`, where the case should fail on its first `assert` with the refusal list empty.

```iadd
verdict: fixed f5194fa55
answer: The finding holds. The case is in `Test_reads` as `test_refuses_two_declarations_of_the_checked_out_branch` (`tests/skills/test_pr_merge.py:363`), added in 8284d76eb and revised in f5194fa55. The paste-ready fix was read against finding 1's fix as built and changed in one place: the second declaration is left uncommitted. Under that fix, `own_declarations` still picks the work item from the declarations on disk, and only the chosen `routing.md` is read at HEAD, so an uncommitted second declaration is counted. Committing it after the inspection lapsed the inspection of the first. With the count's guard removed, the case then failed on the lapsed inspection's line rather than on the guard's. With the second declaration uncommitted, `bin/agentic mutate skills/code-review/scripts/pr_merge.py --replace 'if len(found) > 1:' 'if False:' --tests "bin/test tests/skills/test_pr_merge.py -q -p no:xdist -k two_declarations"` was red on `assert (0 == 1)` with the refusal list empty, as the finding says it should be. The code was not changed for this finding. `grep -c "more than one routing.md" tests/skills/test_pr_merge.py` now prints 1.
```

### 4. `frame/plan.md` *Operational impact* predicts other work items' merges as facts

```iadd
severity: should
location: `agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md:68`
evidence: executed `git ls-remote origin refs/heads/release/next`, which printed `523bbc6ee`, the base this branch holds; read `agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md:68`, `:78`
```

Why it matters: the bullet's last two sentences state the state of two other work items after acts not yet taken. "#1672's pull request merges before this work reaches the release branch, so the orchestrator merges it under the owner's batch answer ..." and "#1702's `routing.md` gains `Merge` `the orchestrator` from the same answer, and its pull request merges through `agentic pr-merge` once this work has merged into the release branch" both predict another work item's merge. Contract rule 19's third paragraph holds such a sentence as a value of a state outside the branch, since a later merge or reordering makes it false with no commit here. At this round the release branch's tip is still `523bbc6ee`, so neither merge has happened. The *Judgments of the run* row of 2026-11-30 (`frame/plan.md:78`) records the same decision as a dated judgment and stays. The bullet is what the inspector and the settle read as the plan's present account.

The fix states what the run decided, naming each item by its role:

```markdown
- A `routing.md` with no `Merge` row reads as never asked, and the command refuses to merge its pull request. That holds for every work item routed before the row exists, this one's among them: its `routing.md`, committed at `b6a79bb3b`, holds no `Merge` row, though the owner's answer of 2026-11-30 delegated the merge for this milestone's run. The orchestrator wrote that answer into this work item's `Merge` row after phase 1, and `## Judgments of the run` holds why. A work item of the milestone whose pull request reaches the release branch before this work does is merged by the orchestrator under the owner's batch answer and its three conditions, with `gh pr merge --squash --match-head-commit`; one whose pull request reaches it after this work merges through `agentic pr-merge`, once its `routing.md` holds the `Merge` row the same answer gives. `## Judgments of the run` names which items each was on 2026-11-30.
```

```iadd
verdict: fixed f17d31ef5
answer: The orchestrator's repair. f17d31ef5 replaces the bullet of `frame/plan.md` *Operational impact* with the paste-ready text above, word for word (`frame/plan.md:68`), so it states what the run decided and names each item by its role. The dated row of *Judgments of the run* that names #1672 and #1702 stays, as the finding says. This fix pass read the diff with `git show f17d31ef5 -- agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md` and wrote no frame file.
```

### 5. `pr.md` quotes the title prefix's `Judgment` cell without its `Grounds` cell

```iadd
severity: must
location: `agentory/threads/1796017518-a-person-delegates-the-merge/pr.md:3`
evidence: read `skills/code-review/orchestration.md:466-472`, `agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md:77`; executed `git grep -n -A1 "title takes" -- 'agentory/threads/*/pr.md'`
```

Why it matters: `skills/code-review/orchestration.md:466-472` says that why the title takes its prefix is quoted from the row of *Judgments of the run* "as the `Judgment` cell, which names the question and its answer, then the `Grounds` cell". `pr.md:3` quotes the `Judgment` cell and no line follows it from the same row, so the body says `feat:` and not why. The `git grep` printed the prefix line of each other work item's `pr.md` followed by its grounds, except `1795946399-hook-reads-its-own-worktree` and `1795946401-routing-for-a-persons-eye`, which also lack it. Those belong to other items and this finding does not reach them. The orchestrator repairs `pr.md`.

```markdown
- "Which prefix the pull request's title takes: `feat:`." (`frame/plan.md` *Judgments of the run*)
- "The work adds a command, a routing row and a question of the batch that a run did not have." (`frame/plan.md` *Judgments of the run*)
```

```iadd
verdict: fixed f17d31ef5
answer: The orchestrator's repair. f17d31ef5 adds the `Grounds` cell's quote directly below the `Judgment` cell's at `pr.md:4`, as the paste-ready fix gives it. After the fix, `git grep -n -A1 "title takes" -- 'agentory/threads/*/pr.md'` prints this item's line 3 followed by its grounds at line 4. It still prints `1795946399-hook-reads-its-own-worktree` and `1795946401-routing-for-a-persons-eye` with no grounds line after the prefix. Those belong to other work items, which this finding does not reach, as it says. `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/fix-1/body.md --base origin/release/next` exited 0 at HEAD, so the quote's words are found in the file it cites.
```

### 6. The composed body leaves out the parts of `CONTRIBUTING.md` *What a change to a gate must carry* that ask why

```iadd
severity: should
location: `agentory/threads/1796017518-a-person-delegates-the-merge/pr.md:11-16`
evidence: executed `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/round-1/body.md --base origin/release/next`; read `CONTRIBUTING.md`, its section *What a change to a gate must carry*
```

Why it matters: the section says that the prompt budget and what a change removes "are answered in the pull request body or they are not answered". The body `agentic pr-body` composed at `11626a4c9` was read against each item of the section:

- **A test seen red.** It holds the plan's *Verified by* cells, inside the fold, and holds.
- **A failure direction.** The body says "The command refuses more than it allows", but not "why that direction is the cheaper mistake here", which the section also asks. `trail/phases/phase-1.md` *What the gate change carries* states it, and `pr.md` does not quote it.
- **A prompt budget.** The body says one question per request, but not "why nothing cheaper reaches the same guarantee", such as a value read from a file. `frame/plan.md` *Alternatives considered* holds two rows that answer this: a repository key in `agentory/config.json`, and the orchestrator choosing the row.
- **Platforms** and **What it removes.** Both are quoted.
- **What it reads.** The form and the line named as not read are quoted from D2. No record names the agent and the step that judge what the person's answer meant when the row is written, so no quote can carry that part. The orchestrator decides which record states it.

Each line below quotes a record sentence word for word, in the shape `pr.md` takes. They go after the line quoting *Operational impact* on what the command refuses:

```markdown
- "A wrong allow would merge a pull request nobody cleared into the release branch; the release pull request into `main` still runs every check and stays the person's." (`trail/phases/phase-1.md` *What the gate change carries*)
- "Record the delegation in `agentory/config.json` as a key of the repository" (`frame/plan.md` *Alternatives considered*)
- "rejected: "A rule a person gave for an earlier run bound that run alone" (`skills/implement/orchestration.md` *Orchestrator: what needs a person is asked in one batch, before the first edit*); the issue's delegation is for one run" (`frame/plan.md` *Alternatives considered*)
- "Under `agentic`, the orchestrator chooses the `Merge` row as it chooses the others" (`frame/plan.md` *Alternatives considered*)
- "rejected: a delegation is a permission only the person grants (design D3)" (`frame/plan.md` *Alternatives considered*)
```

`agentic pr-body` was not run on these lines. The second verdict line holds double quotes inside the quote, and the orchestrator checks that `pr_body.py#first_part` finds its words before committing it. Where it does not, the line is left out and the first row's verdict stands on its own.

```iadd
verdict: fixed f17d31ef5
answer: The orchestrator's repair. f17d31ef5 adds the five lines above to `pr.md`, after the line quoting *Operational impact* on what the command refuses, the second verdict line among them. It also adds D3's sentence that under `agentic` the orchestrator writes the row from the person's answer and never chooses it. That sentence answers the item **What it reads**, which the finding left for the orchestrator to place. This fix pass ran `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/fix-1/body.md --base origin/release/next` at HEAD. It exited 0 and printed one line naming the body it wrote, so every quote, the line with double quotes among them, is found in the file it cites. The composed body holds the failure direction's line and the second verdict line.
```

### 7. `README.ko.md` *한계* says that a merge typed outside the command blocks nothing, the reverse of the English

```iadd
severity: should
location: `README.ko.md:473`
evidence: read `README.ko.md:473-477`, `README.md:476-480`
```

Why it matters: the English bullet says "Nothing refuses a merge typed outside `agentic pr-merge`." The Korean bold sentence, "`agentic pr-merge` 밖에서 친 머지는 아무것도 막지 않습니다", makes the merge the subject of 막다, which says that the merge blocks nothing. A Korean reader is told that the merge does nothing harmful, where the limit is that nothing stops it. The rest of the bullet is right.

```markdown
- **`agentic pr-merge` 밖에서 친 머지를 막는 것은 없습니다.** 이 명령은
```

```iadd
verdict: fixed 22286cdd1
answer: The finding holds. 22286cdd1 applies the paste-ready line as written at `README.ko.md:473`, so the bold sentence makes "nothing" the subject that blocks the merge, as `README.md:476` does. The rest of the bullet was read against the English and left as it stands. The other bold sentences of *한계* were read for the same inversion. `README.ko.md:462`, "아무것도 선언하지 않은 세션을 막는 것은 없습니다", already puts the subject the right way.
```

## Confirmations

What matched: the default-branch refusal (read 2) at `pr_merge.py:318-322` compares the pull request's `baseRefName` with `gh repo view`'s `defaultBranchRef.name`, both values `gh` returns, and an absent or empty name is exit 2 (`pr_merge.py:186-196`). Read through, executed by `test_refuses_a_base_that_is_the_default_branch` in the narrow run. Finding 2 is about when the base is read, not how.

What matched: the head pin. Read 3 (`pr_merge.py:323-328`) refuses a checkout whose HEAD is not `headRefOid`. `pr_wait.py#wait` reads checks only while the head is that SHA and ends at exit 3 once it moves after the checks started (`pr_wait.py:316-327`). The merge call passes `--match-head-commit <sha>` for the same SHA (`pr_merge.py:354`). Every read except the delegation (finding 1) and the base (finding 2) answers for the commit the merge is pinned to. Read and executed.

What matched: a lapsed inspection. Read 6 runs `chain_check.py#inspection` against `origin/<base>`. A base git cannot resolve is exit 2 (`pr_merge.py:264-269`), since `follows` would list no later commit against it. The claim in `trail/phases/phase-1.md` *Decision: the inspection is read against `origin/<base>`* that a stale `origin/<base>` refuses more holds: `follows` excludes `^<base>`, so fewer excluded commits leave more commits listed as following. Read at `chain_check.py:1007-1033`, and the withheld and lapsed cases ran green in the narrow run (executed).

What matched: checks not passed. `_checks` (`pr_merge.py:275-283`) refuses every code but `WAIT.PASSED`. `pr_wait.py#decide` gives `PASSED` only where no check is in the `fail` or `cancel` bucket among settled `pull_request` checks, and a `gh` failure raises `Unanswered`. Read.

What matched: a missing, doubled or misspelt `Merge` row at HEAD is refused, and the value that is neither answer is named as not read (`pr_merge.py:199-227`, `lib/routing.py:293-296`). Executed by the S2 cases and `tests/lib/test_routing.py::Test_parse::test_refuses_an_unreadable_merge_answer` in the narrow run. Finding 1 is the case where HEAD and the working tree differ.

What matched: the merge call passes neither `--auto`, `--admin` nor `--delete-branch` (`pr_merge.py:354`), and exit 0 needs `state` `MERGED` after it (`pr_merge.py:361-370`). `gh pr merge --help` at 2.92.0 lists `--match-head-commit SHA` and the three flags the call leaves out (executed). Design F3's reading of `merge.go` was not re-read.

What matched: the claim in `trail/phases/phase-2.md` that *Command P2* prints nothing at the phase's close holds at `11626a4c9`, where it exited 0 with no output (executed). The claim that `bin/agentic rules --check` exits 0 holds too, with one excused line that belongs to another work item (executed).

What matched: `docs/running/the-run.md` *The run* (`:79-85`, `:101-121`) excepts the delegated merge in the clause on acts that wait, says why the rule on writes to the repository's own pull requests does not cover it, and names the three conditions, the default-branch refusal, the limit of D1 and what a refusal leaves, as *Scope* item 7 and the *Judgments of the run* row of the fold at `e9c628a1b` give them. `skills/code-review/gate-to-pull-request.md` cites *The run* for the refusal rather than restating it, as phase 2's decision says. `skills/implement/routing-question.md` *Question 3, the merge*, `skills/implement/orchestration.md` *What the answer writes* and *Under agentic*, `skills/implement/merge-order.md`, `skills/code-review/orchestration.md:367-373`, `docs/method/iadd.md:26-31`, `docs/layout/the-record-layout.md:106`, `docs/running/the-review-and-parity-arms.md:99-110`, and `README.md` with `README.ko.md` outside finding 7, all say what *Scope* items 8 to 17 ask. Read.

What matched: the other work items' unsettled designs were listed with `grep -l -F` on each changed file's path over `agentory/threads/*/frame/design.md`, and their `## Rule changes` were read (executed). Only `1795841830-find-leftovers-before-a-round` changes a section this work changes, `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*. Its operations add keep-file rows and rewrite other sentences, and none has a `from:` that matches the `routing.md` row this work rewrites.

What matched: the new cases were read against their groups. `tests/lib/test_routing.py::Test_parse::test_accepts_the_merge_row_where_it_is_there` repeats the absent-row assertion that `test_an_absent_optional_row_reads_as_nothing_over_a_built_declaration` already makes over `OPTIONAL_ROWS`, and adds the acceptance of `the person`, which no other case holds, so it covers something its group does not. `tests/behaviour/test_waiver_decided_at_start.py::test_question_3_offers_the_two_merge_answers_the_parser_reads` pins question 3's two `Writes` cells and its unmarked labels, as S9 states. Read and executed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Read 6 takes the inspection arm's reading, and `chain_check.py#follows` lists no merge commit (`--no-merges`). A merge of the base whose resolution changed code after the verdict, which `skills/code-review/orchestration.md` says owes the inspector again, therefore reads as cleared to the command as it does at the pull request. The frame chose one reading of the inspection, and whether the command should also refuse such a merge is a question for the owner of that arm's scope, not a defect of this diff | `skills/code-review/scripts/pr_merge.py:261-272`, `skills/code-review/scripts/chain_check.py:1024-1026` | the orchestrator, routing it as a follow-up if the owner wants it held by a script |
| `gh pr merge` against a real pull request, a merge queue or a protection rule that refuses the squash; no probe of this round ran it, as the spawn ordered | `agentory/threads/1796017518-a-person-delegates-the-merge/gaps.md:8` | the orchestrator, at the first delegated merge, as `gaps.md` names |
| The broad gate: the full suite, the repository-wide lint and the format check; this round ran three modules (`unverified`) | the tree at `11626a4c9` | the orchestrator's broad run, then the inspector's spawn |
| Linux and Windows; the narrow run ran on macOS alone | `skills/code-review/scripts/pr_merge.py` | the `tests` workflow's legs at the pull request, read by the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_merge.py tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` | 140 passed |
| `bin/test <scratch>/round-1/test_tmp_pr_merge_probe.py -q -p no:xdist -s -p no:cacheprovider` | 3 passed: with `routing.md` committed with no `Merge` row, and with `the person`, and `the orchestrator` on disk alone, `main(["12"])` exited 0 and called `gh pr merge` (finding 1); under `main`, the only call reading `baseRefName` was call 0, the first wait call 2 and the merge call 7 (finding 2). `gh` was the case's `Hub` throughout, so no real `gh` ran |
| `gh pr merge --help` | `gh` 2.92.0 lists `--match-head-commit SHA` and no flag naming the base |
| `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/round-1/body.md --base origin/release/next` | exit 0; the body as finding 6 reads it, with no inspection mark, since no `inspection.md` stands yet |
| *Command P2* of `frame/plan.md` *Phases* | exit 0, no output |
| `bin/agentic rules --check` | exit 0; one excused line, `docs/releasing/issues-and-milestones.md:239`, which another work item's settle removes |
