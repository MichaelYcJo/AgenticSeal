# Review round 1: 1796686613-old-code-runs-without-git-stash

```iadd
target: 8239a01ae against e8a519ff1
```

The round read the branch at `8239a01ae` against its base `e8a519ff1` in a `git clone --no-local` of the branch worktree. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole, and the diff of `agents/crafter.md`, `skills/agent-contract/SKILL.md`, `skills/verify/SKILL.md`, `skills/verify/orchestration.md` and the two test files. This is the first round, so no earlier round record exists and no fact was carried. The repository declares no `agentory/parity.json`, and `agentory/config.json` holds no `File length` key.

## Findings

### 1. `agents/crafter.md` cites the new rule as `contract rule 22`, where H1 has `agents/` cite it as `rule 22`

```iadd
severity: must
kind: handover mismatch
location: `agents/crafter.md:149`, `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:251`
evidence: executed `git grep -n "contract rule [0-9]" -- agents` at 8239a01ae; read `agentory/threads/1796686613-old-code-runs-without-git-stash/frame/design.md:76`, `agentory/threads/1796686613-old-code-runs-without-git-stash/frame/design.md:45`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py:1184-1187`
```

Why it matters: H1 (`frame/design.md:76`) fixes the citation: rule 22 is "cited as `contract rule 22`, and as `rule 22` inside the contract and `agents/`". *Scope* item 4 (`frame/design.md:45`) spells the crafter's sentence the same way: the `new?` file "runs as rule 22 states". The build wrote "as contract rule 22 states" at `agents/crafter.md:149`. The search `git grep -n "contract rule [0-9]" -- agents` prints that line alone, so it is the one citation in `agents/` that takes the `contract` prefix. Every other citation of a contract rule in `agents/crafter.md` is bare (rules 2, 3, 4, 11 and 17 at lines 89 to 145). The contract's own opening paragraph and the citation case's comment (`tests/behaviour/test_a_cited_section_stands_in_its_file.py:1184-1187`) give the same convention. A handover is held word for word, so the difference is a finding. The case at `:251` pins the wrong spelling, so the fix changes it too. The sentence in `skills/verify/orchestration.md:75` and the one in `skills/verify/SKILL.md` stand outside the contract and `agents/`, and keep `contract rule 22`.

```diff
--- a/agents/crafter.md
+++ b/agents/crafter.md
@@ -148,3 +148,3 @@
 a `failing in one run of two` file either, and run a `new?` file at the
-base yourself, as contract rule 22 states, before treating it as `new` or
-as `failing on base too`.
+base yourself, as rule 22 states, before treating it as `new` or as
+`failing on base too`.
--- a/tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py
+++ b/tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py
@@ -249,3 +249,4 @@
     opening = "**The broad gate is not yours, and its label is.**"
-    # The citation for the run of a `new?` file at the base.
-    assert "as contract rule 22 states" in paragraph(text, opening)
+    # The citation for the run of a `new?` file at the base, bare in `agents/`.
+    assert "as rule 22 states" in paragraph(text, opening)
+    assert "contract rule 22" not in paragraph(text, opening)
```

```iadd
verdict: fixed b65410f39
answer: Both files now cite `rule 22` bare. `agents/crafter.md` reads "as rule 22 states", and `test_the_crafter_runs_a_new_file_at_the_base_as_rule_22_states` asserts that string and that `contract rule 22` is absent from the paragraph; `agentic mutate agents/crafter.md --replace "as rule 22 states, before" "as contract rule 22 states, before"` over that case printed `red`, the failing line `assert 'as rule 22 states' in paragraph(...)`. `git grep -n "contract rule [0-9]" -- agents` printed nothing after the fix. The sentence of `trail/phases/phase-1.md` (the line opening "Over `skills/verify/SKILL.md`, `agents/crafter.md` and `skills/verify/orchestration.md`") quotes the crafter's old assertion `assert 'as contract rule 22 states' in paragraph(...)`; it was true of the commit its Status cell names and is false of HEAD, and stands as it reads. The citations in `skills/verify/orchestration.md` and `skills/verify/SKILL.md` keep `contract rule 22`, as the finding says. The fix pass ran the narrow set: the contract text case, the new case file, `test_every_agent_reads_the_contract.py`, `test_a_cited_section_stands_in_its_file.py` and `test_every_tracked_file_meets_every_census.py` printed `125 passed, 1 warning`, and `ruff check` and `ruff format --check` passed on the case file. Account of the read: `agentic range agentory/threads/1796686613-old-code-runs-without-git-stash --from 8239a01ae --out <scratch>/range-fix.txt --fix-pass` at `b65410f39` printed `range: 8239a01ae8e149028e22215987076bb5a348434a..b65410f3953f8f5dcde18e9c4315c48f7783dde5` and 372 lines; the read reached line 372 (the lines of the round record's own hunk were skimmed, not read). The statement HEAD contradicts in a frame file the pass does not write: none; `frame/design.md` G15 still quotes "Two facts are pinned" as the tree read at `cbf2e208d`. The frame's own sentence that `FACTS` pins "H2's spellings" stands.
```

### 2. Rule 22 does not say that git, read during the run in the worktree, still reads HEAD's index

```iadd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:281-289`
evidence: executed `sh test_tmp_index_during_run.sh <scratch>/probe-repo`; read `tests/conftest.py:204-219`, `skills/agent-contract/SKILL.md:291-295`
```

Why it matters: rule 22's first way restores the commit's files under a scratch index, so the worktree's own index keeps HEAD's entries during the run. That is the point of the scratch index. But the run itself reads the worktree's own index whenever its code calls git, because `GIT_INDEX_FILE` stands only in front of the three restore forms. The probe ran the forms with `:/` in a linked worktree and called git between the two restores. `git ls-files` listed `new.py`, which was absent from disk, and left out `gone.py`, which was on disk. `git status --porcelain` printed ` M code.py`, ` D new.py` and `?? gone.py`. `git diff --name-only HEAD` printed `code.py` and `new.py`. So a run whose code reads git's index, a census, a diff check or a tracked-file walk, reads HEAD's file list over the commit's files. This repository's suite does that: `tests/conftest.py:204-219` (`on_disk`) exists because `git ls-files` lists the index, and a case that walks the corpus judges HEAD's list minus the missing files. A crafter that runs a `new?` file at the base with `:/` can then read `failing on base too` or `new` for a reason that is not the file's. That is the misreading rule 22 names for a clone (`skills/agent-contract/SKILL.md:291-295`), and the rule names it for the clone alone. Exporting `GIT_INDEX_FILE` to the run is no fix. It would reach every git a test runs in a temporary repository and write that repository's staging into the scratch index. So the rule states the limit and sends such a run to the clone.

The fact "the in-place way runs the code at the commit" is stated at `skills/agent-contract/SKILL.md:281-289` and in the `to` of `frame/design.md` `## Rule changes`, which says the way "keeps the dependencies installed there". This list comes from reading rule 22 and the frame's `## Rule changes`, `changelog.md` and `trail/phases/phase-1.md` for the claim, and it is a sample by contract rule 19. The snippet covers the rule. The fix pass weighs a clause in the `to` too, since the settle writes `docs/running/the-agent-set.md` from it.

```markdown
the worktree back. The worktree keeps the dependencies installed in it, and
the scratch index keeps the worktree's own index at HEAD, so a stop stages
nothing for your next commit. Without the scratch index the commit's code
stays staged, or a file HEAD deleted stays standing as untracked. The run
itself reads the worktree's own index, so code that calls git during the
run, such as `git ls-files`, `git status` or `git diff`, reads HEAD's
entries over the commit's files. Where the run's code reads git, run it in
a clone of your own.
```

The added sentences assume no precondition beyond the rule's own. They name git commands only as examples and pin no spelling.

```iadd
verdict: fixed b65410f39
answer: Applied the finding's sentences in rule 22 of `skills/agent-contract/SKILL.md`, widened as `frame/design.md` H1 (b) states after the fold of `d8aa8eae4`: the git the run calls still reads HEAD and the worktree's own index, so where the run's code lists the tracked files, reads a status or a diff, git answers with HEAD's commit and entries, and a run whose code reads git takes the clone. The sentence names git commands only as examples and pins no spelling; the fold names no case and rejects one of its own, since S2's assertion that A's `git ls-files --stage` reads as before holds the fact the limit stands on, so the sentence is prose and no `FACTS` pin was added. A mutation run deleting the new final sentence printed `SURVIVED` over `tests/text/test_the_agent_contract_holds_the_universal_rules.py`; that is the fold's decision, a prose limit no case holds, and the proofer reads it. Of the three files the fold's hand-back names as lagging: `gaps.md` `## Not done` now states the clone's missing dependencies for a party whose run reads git too, and `changelog.md` line 3 and its process row now state the limit; the `## Not verified` rows needed no change. Phase 1's record names no sentence of this limit. Other places: `git grep -n -E "scratch index|GIT_INDEX_FILE" -- skills agents` printed rule 22 only, so no other text states the way in place.
```

### 3. The open row of S6 in `gaps.md` names the settling session, where the *Verified by* cell names the crafter that takes the later act

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796686613-old-code-runs-without-git-stash/gaps.md:8`
evidence: read `agentory/threads/1796686613-old-code-runs-without-git-stash/frame/plan.md:38`, `agentory/threads/1796686613-old-code-runs-without-git-stash/gaps.md:8`, `agents/inspector.md:140-155`, `agents/crafter.md:74-83`, `skills/implement/framing.md:168-181`
```

Why it matters: phase 1's *Verified by* cell (`frame/plan.md:38`) gives S6 to a later act and names its party: "a crafter spawned under the release that carries this work shows a case red against another commit's code. ... The party that takes the act is that crafter, which writes how it ran the old code in its phase record, read by that run's proofer". The row at `gaps.md:8` names the act in its `Item` cell. Its `Who must answer` cell names another party: "the settling session, which reads that crafter's phase record for how it ran the old code". `agents/crafter.md:74-83` has the row name "that act and its party in the `Who must answer` cell". `agents/inspector.md:140-155` clears an open later-act row only where the cell and the row "name the same act and party". A row that "names another act or party" is a `withheld` reason. So the inspector, acting on this row, withholds the inspection. `skills/code-review/SKILL.md` *Two stages, in order* counts a row whose party differs from the cell's as a finding. The orchestrator's spawn prompt also described the row as open "for the settling session". That is the row's wording, and the cell does not give the act to the settle. The fix writes the row from the cell. Where the run meant the settle to take the act, the fix changes the cell instead, and the row follows it.

```markdown
| S6's promise of what a crafter does under rule 22: the first crafter of a run on the release that carries this work shows a case red against another commit's code by a way of rule 22, and no other worktree's stash list, ref or worktree entry changes; the act applies the promise first, since a crafter spawned in this run reads the installed release's contract, which has no rule 22 | the later act of the *Verified by* cell: that crafter shows the case red under the release that carries this work and writes how it ran the old code in its phase record, which that run's proofer reads |
```

```iadd
verdict: fixed b65410f39
answer: The `gaps.md` row of S6 now names in its `Who must answer` cell the later act of phase 1's *Verified by* cell: that crafter shows the case red under the release that carries this work and writes how it ran the old code in its phase record, which that run's proofer reads. The `Item` cell kept its text, since it already says the act applies the promise first. The cell was not changed, because it is the frame's and gives the act to that crafter. The orchestrator's spawn prompt named the settling session for the row; it was the prompt's error, as the fix pass's prompt says.
```

### 4. `test_the_forms_read_from_the_contract_carry_the_scratch_index` covers nothing its group does not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:218-222`
evidence: executed `python3 test_tmp_carry_case_redundant.py <clone>`, which ran `bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k "not carry"` once per mutant
```

Why it matters: the case asserts that each of the three fence lines of rule 22 opens with `GIT_INDEX_FILE=<scratch>/index ` and that the fence holds three lines. Its docstring says it keeps `test_forms_without_the_scratch_index_are_caught` from being vacuous. The probe took the prefix out of each fence line in turn and ran the file's other cases. Each mutant failed `test_the_forms_leave_the_worktree_and_the_clone_as_they_were` for both path sets: 2 failed for the read-tree line, and 3 failed for each restore line, with `test_a_stop_after_the_restore_from_the_commit_is_put_back` failing as well. `FACTS` in `tests/text/test_the_agent_contract_holds_the_universal_rules.py` also pins each prefixed spelling inside rule 22's body. This was read, not run under the mutants. A fence of any other line count fails the unpacking in `Clone.faults` and in the stop case. So every state in which this case fails also fails a case of its group, and the rule in `agents/proofer.md` *Each new test is read against its group* makes it a `should`. The fix removes the case. `test_forms_without_the_scratch_index_are_caught` keeps its meaning, since a fence without the prefix already fails the run case.

```diff
--- a/tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py
+++ b/tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py
@@ -216,9 +216,2 @@
-def test_the_forms_read_from_the_contract_carry_the_scratch_index():
-    """The edit above removes something: each index form holds the
-    scratch index in the contract's spelling."""
-    _, lines = forms()
-    assert [line.startswith(SCRATCH_INDEX) for line in lines] == [True] * 3
-
-
 # --- the places that ask for a run of old code point to the rule ------------
```

```iadd
verdict: fixed b65410f39
answer: Removed `test_the_forms_read_from_the_contract_carry_the_scratch_index`. Every state it failed in also fails `test_the_forms_leave_the_worktree_and_the_clone_as_they_were` and `FACTS`' pins, as the finding's probe shows. `test_forms_without_the_scratch_index_are_caught` stays, and `SCRATCH_INDEX` stays in use by `without_scratch_index`. `bin/test` over the file and the contract's text case passed after the removal.
```

## Confirmations

What matched: H2's placement. The phase record claims the status check is spelt once, in the prose, and not twice in the fence. `skills/agent-contract/SKILL.md:268-269` reads "Run the forms below in order, with `git -C <worktree> status --porcelain` before the first and after the last". The fence holds the three index forms in H2's spelling with `# the run` between the restores. H2 asks only that each form be "spelt in rule 22's body exactly as here", which a single occurrence meets. H1 (b)'s order (status check, scratch index from HEAD, restore from the commit, the run, restore from HEAD, status check) is what the sentence and the fence state together. H1 (b)'s other clauses stand in rule 22's prose at lines 281 to 289: commit first, run the restore and the check whatever the run gave, recover after a stop, and why the scratch index is used. H1 (a), (c) and (d) stand at lines 262 to 265 and 291 to 301. Read.

What matched: S1 and S5. The narrow command `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` printed `125 passed, 1 warning` at `8239a01ae`. The warning is `skills/code-review/SKILL.md:397`, which the phase record names as standing before this work. `FACTS[22]` pins H2's six spellings in rule 22's body, and the four S5 cases read rule 15, condition 2 of `skills/verify/SKILL.md`, the crafter's paragraph and the orchestrator's paragraph in the tree. Executed.

What matched: S2 to S4 and the `seen red` claim for the scratch index. The run cases run rule 22's forms, read from the contract in the tree, through `sh` with real git in two linked worktrees. The probe of finding 4 took the scratch index out of each fence line, and the run case went red each time. Taking it out of all three forms is what `test_forms_without_the_scratch_index_are_caught` asserts, and its assertion names the guard. The crafter's other mutants were not replayed. Executed for the scratch index, read for the rest.

What matched: `## Removes`. `skills/verify/orchestration.md:75-76` now reads "A file run at the base by hand runs as contract rule 22 states", and `git worktree add` and `git stash` no longer stand in *The broad gate*. The `## Removes` row and *Operational impact* ask nothing that `CONTRIBUTING.md` or `.github/PULL_REQUEST_TEMPLATE.md` would refuse, since no gate under `lib/` or `.github/workflows/` changes. Read.

What matched: the gaps the crafter filled, judged as code. The skip where `posix_row_shell_or_skip` finds no POSIX shell asks the same `shell=True` call the cases make (`tests/conftest.py:573`), so a Windows leg whose `COMSPEC` is `cmd.exe` skips rather than failing on a form `cmd.exe` cannot read. The checks per path set test S3's whole tree and S2's code paths, each by what the frame states. `encoding="utf-8"` on each `subprocess.run` follows the census. None of them is a choice another party breaks on, so none is a `frame gap`. Read.

What matched: G15 quotes the docstring "Two facts are pinned" as it read at `cbf2e208d`, and *Grounding* dates itself to that commit (`frame/design.md:5`). The target now reads "Three facts are pinned", which does not contradict a coordinate dated to the commit the framer read. "Three facts are pinned" opens the list it counts, which contract rule 19 allows. Read.

What matched: the rule-12 search for other places that state how a party runs another commit's code. `git grep -n -i -E 'git stash|worktree add|stash' -- docs templates hooks lib CONTRIBUTING.md README.md` printed only `docs/running/the-run.md:109`, which names `git stash drop` as a destructive act and holds. A search for `checkout <base>`, `at the base by hand` and `before the change` over `*.md` found no further place beyond those G10 and the phase record list. This is a sample by contract rule 12, covering the spellings of those two patterns. Executed.

The broad gate's label is honest. `gaps.md:7` names the orchestrator for the full suite, the lint and the typecheck, and cites *Orchestrator: the order inside a ticket*. The round ran only the narrow command above. The row at `gaps.md:9`, for the Linux and Windows legs, does not cite that section. Its reader still knows to read the pull request's CI runs, so it is no finding. On the Windows legs, where `COMSPEC` is `cmd.exe`, the cases skip rather than run. Whoever closes that row reads a skip there, not a pass.

When the fix pass and a verifying round leave nothing open, the orchestrator's runs on the real path come due, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether H2's forms behave the same under a Git older than 2.50.1. `git restore` exists from Git 2.23, and the frame and the build ran 2.50.1 alone (`frame/plan.md` *Operational impact*) | `skills/agent-contract/SKILL.md:274-279` | the orchestrator, through the Git of the pull request's Linux CI leg |
| The full suite, the repository-wide lint and the typecheck, which contract rule 2 keeps from every agent | the branch at `8239a01ae` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `sh test_tmp_index_during_run.sh <scratch>/probe-repo`, run once in the round's scratch directory | Rule 22's forms ran with `:/` in a linked worktree of a fresh repository. Between the restores, `git ls-files` printed `.gitignore`, `code.py` and `new.py`, while the disk held `code.py` and `gone.py`. `git status --porcelain` printed ` M code.py`, ` D new.py` and `?? gone.py`, and `git diff --name-only HEAD` printed `code.py` and `new.py`. The status before and after printed nothing. |
| `python3 test_tmp_carry_case_redundant.py <clone>`, run once against the clone at `8239a01ae` | For each of the three fence lines of rule 22, the prefix `GIT_INDEX_FILE=<scratch>/index ` was taken out, and the file's cases other than `carry` ran. The read-tree mutant gave 2 failed, 7 passed. Each restore mutant gave 3 failed, 6 passed. Each mutant failed the run case for both path sets, and the stop case also failed for the restore mutants. The contract was restored, and the clone's status printed nothing. |
