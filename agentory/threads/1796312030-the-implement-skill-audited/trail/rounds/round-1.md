# Review round 1: 1796312030-the-implement-skill-audited

```iadd
target: 4e20d75e5 against origin/release/next
```

The round reviews the branch against its base, `origin/release/next` at `5b3e54bc7`, which is the merge base (executed, `git merge-base HEAD 5b3e54bc7`). The range holds one merge of the base, `4e20d75e5`. It brought the commits of #1815 (`lib/core.py` and `tests/lib/test_core.py`) and #1817 (another work item's records). Its resolution changed nothing (executed, `git show --remerge-diff --ignore-submodules=none --format= --name-only 4e20d75e5` printed no line). So the code under review is the branch's own commits, `e143e79d1`, `2e44d5c4e`, `45706582b` and `78f733f40`, with the records commits after them, and the work item is held against the tree as merged. No earlier round exists, so no verdict is carried from one. The facts the frame dates to `1cdf4cd01` are claims about that commit: G6's list of citing files, G8's list of cases and G9's preload sums at `25c8efa25` and `1cdf4cd01`. The round carried them without re-deriving them, and it re-derived S2, S3 and S6 at the target. The orchestrator's narrow run, `1104 passed, 19 skipped`, is a claim. The round ran two of its modules again (see `## Probes`) and did not repeat the rest. The round read the diff of `skills/implement/` word by word against each row F1 to F41, *Scope* items 1 to 3 and 5, H1 to H3 and `## Removes`. It also read the re-pointed citations outside `skills/implement/`, the test diffs, and the work item's records whole. `agentory/parity.json` is not declared, and `agentory/config.json` holds no `File length` key. The chain check's run printed no notice at a line of a `frame/design.md`.

## Findings

### 1. The case that holds the bold-lead citation's case-for-case match no longer fails when the match ignores case

```iadd
severity: should
kind: promise not shown
location: `tests/behaviour/test_a_cited_section_stands_in_its_file.py:533`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py:551`
evidence: executed `bin/test tests/behaviour/test_tmp_case_probe.py -q -p no:xdist` (the probe in `## Probes`); executed `git grep -n -F 'commit before you mutate' -- . ':!agentory/threads'`; read `tests/behaviour/test_a_cited_section_stands_in_its_file.py:193-199`, `:500-556`, and the same lines at `58ba5c799`
```

Why it matters: *Scope* item 5 promises that "a case keeps what it holds" when it follows words this work rewrites. Phase 1 (`e143e79d1`) rewrote the fixture lead of `test_a_bold_rule_lead_resolves_outside_a_fence_and_case_for_case` from **Commit before you mutate, and restore.** to **Commit before a mutation run, and restore.**. It also rewrote the capitalised citation `*Commit before you mutate*` to the new words. The lower-case citation `*commit before you mutate*` at line 533, and its place in the expected dangling list at line 551, kept the old words. Before the change, that entry differed from the lead only in case. The case's name ("case for case"), its docstring ("in its own case") and the docstring of `resolves` (line 195, "case for case") say that this difference is what the entry tests. Now the entry also differs in its words, "you mutate" against "a mutation run". So it dangles under any matcher, and the case holds nothing of the case-for-case match. The probe made `resolves` compare case-folded text, and the case passed (`1 passed`). At `58ba5c799` the same matcher would have resolved `*commit before you mutate*` to the fixture's lead, and the assertion on the dangling list would have failed. The search on the evidence line prints the two lines and no other place in the tree. The fixture is a string inside a temporary repository, so the case of G3 never read it as a citation, and the phase had no need to rename it at all. Renaming only the capitalised entry is what broke the pin.

```python
    cited = [
        "*First line lead*",
        "*Commit before a mutation run*",
        "*commit before a mutation run*",
        "*Mid paragraph*",
        "*Clean up only what you started*",
        "*A lead that wraps across two lines*",
        "*An unclosed lead*",
        "*Fenced lead*",
        "*Fenced heading*",
    ]
```

```python
    assert [c for *_, c in found.dangling] == [
        "*commit before a mutation run*",
        "*Mid paragraph*",
        "*An unclosed lead*",
        "*Fenced lead*",
        "*Fenced heading*",
    ]
```

With both lines changed, the case fails under a case-folding `resolves`, because `commit before a mutation run` then begins the lead and is followed by a comma. It passes under the module's `resolves`, which compares case for case. Contract rule 15 asks that the fix pass show it red with the case-folding matcher.

```iadd
verdict: fixed e9c48d157
answer: Both lines take the paste-ready fix as written, so the lower-case entry differs from the fixture's lead in case alone again and the case holds the case-for-case match. Shown red with only that guard removed (executed): `agentic mutate tests/behaviour/test_a_cited_section_stands_in_its_file.py --replace "t == said or (t.startswith(said) and not t[len(said)].isalnum())" "t.lower() == said.lower() or (t.lower().startswith(said.lower()) and not t[len(said)].isalnum())" --tests "bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist -x -k test_a_bold_rule_lead_resolves_outside_a_fence_and_case_for_case"` printed `red: the cases failed against the mutation (exit 1)`, failing on the dangling-list assertion with `At index 0 diff: '*Mid paragraph*' != '*commit before a mutation run*'`, the entry this finding names; the file was restored from the command's copy. The fix replaces no mechanism and no mutant survived. The evidence line's `git grep -n -F 'commit before you mutate' -- . ':!agentory/threads'` printed nothing after the fix (executed, exit 1). The narrow set ran after the last fix commit `5f9aa55c1`: `bin/test tests/text tests/behaviour -q` printed `1081 passed, 19 skipped` and `bin/test <files> -q` over the nine files `git grep -l -e 'skills/implement' -e '"implement"' -- tests ':!tests/text' ':!tests/behaviour'` lists printed `966 passed, 1 skipped` (executed); `uvx ruff check` and `uvx ruff format --check` on the changed test files exited 0 (executed). The broad gate stays `unverified`, the orchestrator's, as `gaps.md` `## Not verified` holds.
```

### 2. The sentence of F10 that names the remaining scope says "that file" after three files are named

```iadd
severity: should
kind: promise not shown
location: `skills/implement/SKILL.md:169-170`
evidence: read `skills/implement/SKILL.md:155-170`, `agentory/threads/1796312030-the-implement-skill-audited/frame/design.md` F10, F21 and S4; executed `git grep -n -F -e 'remaining scope' -e 'rows left in that file' -- . ':!agentory/threads'`
```

Why it matters: S4 promises that each sentence a row names, once rebuilt, reads one way. F10's last cell keeps the fact "that the rows left in the file are the remaining scope". The rebuilt bullet names `agentory/follow-up.md` in its first sentence. It then names `skills/implement/framing.md`, and `skills/implement/orchestration.md` twice. The second of those comes in the sentence just before the closing one, "The rows left in that file are the remaining scope." (lines 169-170). This is the same defect F21 names for step 1 of `skills/implement/orchestration.md`, "that file" following the names of more than one file, and question 4 of the issue refuses it. The reader is the builder, who reads `agentory/follow-up.md` at the start of every phase and takes its rows as the work's remaining scope. The search on the evidence line prints only this line. That search is a sample under contract rules 12 and 19, and the round read the rest of the bullet for another statement of the fact and found none.

```markdown
  the rows before the broad run, and keep the records* states of a row
  whose destination stands outside the work item's directory. The rows left
  in `agentory/follow-up.md` are the remaining scope.
```

```iadd
verdict: fixed e57633a64
location: `skills/implement/SKILL.md:170`, `skills/implement/SKILL.md:20-21`, `skills/implement/SKILL.md:345`, `skills/implement/bootstrap.md:164`, `skills/implement/bootstrap.md:174`, `skills/implement/orchestration.md:493-494`, `tests/text/test_a_moved_rule_leaves_its_definition.py:715-716`
answer: The sentence takes the paste-ready fix and names `agentory/follow-up.md`. The class is a file pointer whose antecedent is more than one named file; the pass listed each sentence of the files `git ls-files 'skills/implement/*.md'` lists that holds "that file", "this file" or "the file" with `git grep -n -i -e 'that file' -e 'this file' -e 'the file' -- 'skills/implement/*.md'` and read each against the files its sentence names before it, a sample since a pointer also takes other words such as "it". Four more had two readings and now name the file: `skills/implement/SKILL.md:20-21` ("opens neither that file", after this file and `skills/implement/orchestration.md`) and `:345` ("reads that file", after `skills/implement/fix-pass.md` and `<file>`), and `skills/implement/bootstrap.md:164` ("that file's object", after `config.json`, `README.md` and `templates/setup/config.md`) in `e57633a64`; `skills/implement/orchestration.md:493-494` ("That file holds", after `skills/implement/routing-question.md` and `config.json`) in `5f9aa55c1`. `skills/implement/bootstrap.md:174` ("edits the file itself", after `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` and "the config"), which phase 3 wrote for F40, also names `config.json` now. Each other place the search printed has one antecedent and stands: `skills/implement/SKILL.md:305` (`<file>` of `git checkout -- <file>`), `skills/implement/framing.md:157-158` ("a file of the tree"), `skills/implement/orchestration.md:242` (`skills/implement/fold-and-reframe.md`, the paragraph's one file) and `:605` (`skills/implement/merge-order.md`, its sentence's one file), and each "this file" of a file's opening. The case `tests/text/test_a_moved_rule_leaves_its_definition.py::test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file` read the words of `SKILL.md:20-21` and follows them (Scope item 5); shown red with the old words put back (executed): `agentic mutate skills/implement/SKILL.md`, its one `--replace` pair putting "that file" back in place of the path before "nor", with `--tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -x -k test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file"`, printed `red: the cases failed against the mutation (exit 1)` on the assertion that names the bar. The evidence line's `git grep -n -F -e 'remaining scope' -e 'rows left in that file' -- . ':!agentory/threads'` printed only `skills/implement/SKILL.md:170`, the fixed sentence (executed). The narrow set is the one the close of finding 1 names, run after `5f9aa55c1`. `changelog.md` already says that sentences naming "that file" now name the thing they point to, so it comes along unchanged.
```

## Confirmations

What matched: H1 at `skills/implement/SKILL.md`. The title, the headings `## Document layout`, `### 4. The closing memo holds only what the diff cannot show` and `### 5. Incorporate review: read the round records first`, and the lead **Commit before a mutation run, and restore from `agentic mutate`'s copy.** are spelt exactly as H1 gives them. `git grep -n -E 'two roots, three|closing memo —|Incorporate review —|before you mutate|implement — spec'` outside `agentory/threads/` printed only the two fixture lines of finding 1 (executed). `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/lib/test_core.py -q` passed at the target (executed).

What matched: H2. A comparison of each heading and bold-lead line of the files `git ls-files 'skills/implement/*.md'` lists, at `1cdf4cd01` and at the target, shows changes only at the leads of F2, F7, F8, F30's opening words after its kept bold, the dash replacements inside kept leads and the H1 spellings, and no numbered step renumbered (executed, a `grep -n -E` of heading and lead lines at both commits, then `diff`). The lead of F8 matches the spelling H2 records at `45706582b`.

What matched: H3 and S3. `git grep -n -E '#[0-9]+' -- 'skills/implement/*.md'` exited 1 (executed). The added lines of the branch's own diff that hold an issue number are `#1313`, `#1148` and `#1312`, in test comments and docstrings that phase 1 and phase 3 rewrapped. Each is a case's provenance and no rule's ground (executed, `git diff 58ba5c799 4e20d75e5^1 -- . ':!agentory/threads' | grep '^+' | grep -E '#[0-9]+'`).

What matched: S2. `git grep -n -e '—' -- 'skills/implement/*.md'` exited 1 at the target (executed).

What matched: S6. At the target the preload sums read 31,448 for the crafter, 39,161 for the framer, 40,166 for the inspector, 35,478 for the proofer and 26,404 for the tracer. Each is below its sum at `25c8efa25` (31,483; 47,628; 40,548; 39,020; 26,669), and the sums equal those phase 1 quotes (executed, `cat agents/<name>.md skills/core/SKILL.md skills/agent-contract/SKILL.md | wc -c` at the target and `git show 25c8efa25:<file>` for the same three files).

What matched: S4 and S5 for F1 to F9, F11 to F41, item 2 and item 3, read against each row's last cell at `skills/implement/SKILL.md`, `skills/implement/orchestration.md`, `skills/implement/bootstrap.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `skills/implement/merge-order.md` and `skills/implement/routing-question.md` (read). Each coordinate a rewritten sentence cites resolves to text that holds what the sentence attributes to it (read):
- `templates/setup/config.md` *What no key governs* lists the checker's words, `closed` and code (F3).
- *Under agentic* gives a part that does not finish its issue `Part of #N` (`skills/implement/orchestration.md:755`, F22).
- `skills/implement/fold-and-reframe.md:18-20` folds an owner's decision, the move and a home as made, and names a conflict (F23).
- `docs/running/the-run.md:24` gives the paragraph on a leftover finding (F26).
- `docs/running/the-run.md:33` states when the hook refuses and what lets a call through (F29).
- `skills/implement/orchestration.md:91` folds a scope a spawn gives beyond a plan row (F10).
- `skills/implement/orchestration.md:830-836` commits a `agentory/follow-up.md` row before the round (F10).
- `**Then record the answer**` of `skills/implement/bootstrap.md` holds the `Mode` key's trace (F39).
- `templates/setup/agentory-README.md` *Export rules* cites the drain section (F37).
- `agents/crafter.md:133` holds **A stop at three failed fixes is handed back.** (F15).
- The first paragraph of the batch section names a permission the session does not have (F25).

For F28, `Planning` written as `framer` under `complete` and `manual` agrees with the `description` of `agents/framer.md`, which spawns the framer where the ladder calls for a design. For F21, the sentence follows the cell, and the paragraph it cites, *The builder is the party that builds a phase or makes a fix pass*, carries the qualification on the acts the contract withholds. S5 holds for every removed sentence R3 names: each fact stands in the place its row names.

What matched: *Scope* item 1 and S7. The `to` values G7 names in `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md` match `docs/layout/the-record-layout.md:110` and `:154` character for character (read). Every other old spelling in a `## Rule changes` section stands in a `why:` field, which the settle writes nowhere (executed, an `awk` over each `agentory/threads/*/frame/design.md`).

What matched: `## Rule changes`. The `from:` of the operation matches `docs/running/the-agent-set.md:248-249` under *What a spawn costs*, and no other unsettled design holds an operation on that section (read; executed, a search of each design's `## Rule changes` for `file: docs/running/the-agent-set.md`).

What matched: R1 and R2. `test_the_rung_cites_the_issue_that_measured_the_count` is gone with its docstring clause, and `#1786` has left `test_a_fold_is_a_fresh_framer_spawn` with its comment and docstring clause (read, the test diff). Phase 3's red for `test_the_skill_names_where_a_late_finding_goes` holds by reading: its mutation takes `on a leftover finding` out of the one string the new assertion reads (read, `tests/behaviour/test_waiver_decided_at_start.py:1172-1176`).

What matched: the label of the broad gate. `gaps.md` `## Not verified` labels the broad gate `unverified` at the commits of phases 1 to 3 and names the orchestrator, and labels the agents' behaviour under the built texts `unverified` and names the repository owner (read). Both labels are honest. The phase records label each suite they ran `executed` and S6 `executed` or not owed with its grounds (read).

What matched: the acted-on records. The round read the following at the target and found no sentence a reader would act on wrongly (read):
- `routing.md`;
- *Scope*, *User scenarios & acceptance*, *Data & interfaces*, `## Rule changes` and `## Removes` of `frame/design.md`;
- the `chosen` and `left to the build` rows, *Phases* with its Status cells `e143e79d1`, `45706582b` and `78f733f40`, *Overlap with the release*, *Operational impact* and *Judgments of the run* of `frame/plan.md`;
- Q1 of `frame/questions.md`;
- `gaps.md` and `changelog.md`.

*Operational impact* answers `CONTRIBUTING.md` *What a change to a gate must carry*: the diff changes no file under `lib/`, `hooks/` or `.github/workflows/`. The `PULL_REQUEST_TEMPLATE.md` asks nothing further of a pull request that changes no gate.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the target | the whole tree at `4e20d75e5` | the orchestrator, at its broad run (contract rule 2) |
| What a crafter, a framer and an orchestrator do under the rewritten texts: no run starts an agent on the built texts | `skills/implement/*.md` | the repository owner, who declined an eval comparison for #1772 (`gaps.md` `## Not verified`) |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_tmp_case_probe.py -q -p no:xdist`, a probe that replaced `resolves` of `tests/behaviour/test_a_cited_section_stands_in_its_file.py` with a case-folding match through `monkeypatch` and called `test_a_bold_rule_lead_resolves_outside_a_fence_and_case_for_case` | `1 passed`: the case does not fail when the match ignores case. The probe file was deleted after the run |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/lib/test_core.py -q` | `87 passed, 1 warning` at the target |
