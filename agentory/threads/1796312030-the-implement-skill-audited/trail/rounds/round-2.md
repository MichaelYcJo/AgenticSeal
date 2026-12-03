# Review round 2: 1796312030-the-implement-skill-audited

```iadd
target: 312a893c8, fixes b438210be..312a893c8
```

This is a verifying round. Its range is the fix pass after round 1: `e9c48d157`, `e57633a64` and `5f9aa55c1`, then `312a893c8`, which writes the closes into `trail/rounds/round-1.md` (executed, `git log --oneline 4e20d75e5..312a893c8`). The range holds no merge of the base. The code under review is the fix diff, `git diff b438210be 5f9aa55c1`. It changes `skills/implement/SKILL.md`, `skills/implement/bootstrap.md`, `skills/implement/orchestration.md`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py` (executed, `git diff --stat`). The round worked in a `git clone --no-local` of the worktree at `312a893c8`.

Carried from round 1 as coordinates, not re-derived: the frame's facts dated to `1cdf4cd01` (G6's citing files, G8's cases, G9's preload sums), round 1's read of rows F1 to F41, and where the case of G3 and the case of the crafter's bar stand. The fix diff changes no file under `agents/`, `skills/core/SKILL.md` or `skills/agent-contract/SKILL.md` (executed, `git diff --stat b438210be 312a893c8 -- agents skills/core skills/agent-contract` printed nothing), so S6 is not owed again (`frame/plan.md` *Phases*). Re-derived at the target: S2 and S3 each exit 1 (executed, `git grep -n -e '—' -- 'skills/implement/*.md'` and `git grep -n -E '#[0-9]+' -- 'skills/implement/*.md'`). The fix diff changes no heading line and no bold-lead line, so H1 and H2 stand as round 1 read them (executed, the fix diff's added and removed lines filtered for a leading `#` or `**` printed nothing).

The fix pass reported two claims: `bin/test tests/text tests/behaviour -q` printed `1081 passed, 19 skipped` at `5f9aa55c1`, and an `agentic mutate` red for each changed case. The round ran the same narrow set at the target and got `1081 passed, 19 skipped` (executed). It wrote round 1's probe again from its `## Probes` row and ran it; see `## Probes`. It reran one of the two mutations. `agentory/parity.json` is not declared. `agentory/config.json` holds no `File length` key, and the fix diff does not change that file.

## Findings

No finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: in `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, the lower-case entry at line 533 and its place in the expected dangling list at line 551 now read `*commit before a mutation run*`. The fixture's lead is **Commit before a mutation run, and restore.**, so the entry differs from it in case alone, and the case once more holds the case-for-case match of `resolves` (line 193). Round 1's probe was written again from its `## Probes` row. Monkeypatching `resolves` to a case-folding match makes the case fail on the dangling-list assertion. Under the module's own `resolves` it passes (executed, `bin/test tests/behaviour/test_tmp_case_probe.py -q -p no:xdist -s`, `2 passed`; the probe asserted the failure). The close claims a red from `agentic mutate` on the same guard. That agrees with the probe. The close claims that its evidence search prints nothing, and it prints nothing (executed, `git grep -n -F 'commit before you mutate' -- . ':!agentory/threads'`, exit 1). The fix edits two lines of a case and replaces no mechanism. It is no race, and no mutant survived. So the close owes none of the lists in `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class*.

```iadd
confirms: round-1#2
```
What holds: `skills/implement/SKILL.md:170` now reads "The rows left in `agentory/follow-up.md` are the remaining scope." So F10's kept fact names its file, and S4 holds for that sentence (read). The evidence search prints only that line (executed, `git grep -n -F -e 'remaining scope' -e 'rows left in that file' -- . ':!agentory/threads'`). The close says its pass found four more such pointers and gave each the name it points to. The round read each one against the files its paragraph names before it (read):
- `skills/implement/SKILL.md:20-21` now reads `skills/implement/orchestration.md`, the orchestrator's file the crafter does not open. The crafter does open this file.
- `skills/implement/SKILL.md:345` reads `<file>`, the `--out` file of the sentence before it.
- `skills/implement/bootstrap.md:164` and `:174` read `config.json`, the file the steps write the keys into.
- `skills/implement/orchestration.md:493-494` reads `skills/implement/routing-question.md`, the file whose contents that sentence lists.

Each name is the right one, and no sentence lost an act or a condition. The fix of `SKILL.md:20-21` changed words that `tests/text/test_a_moved_rule_leaves_its_definition.py::test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file` reads, so the case follows them (*Scope* item 5). Putting "that file" back makes the case fail on the assertion that names the bar (executed: `bin/agentic mutate skills/implement/SKILL.md` with one `--replace` pair that puts "that file" back in place of the backticked `skills/implement/orchestration.md` before "nor", and `--tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -x -k test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file"`. It printed `red: the cases failed against the mutation (exit 1)`, and the file was restored from the command's copy). The fix replaces no mechanism and is no race. No mutant survived, and the finding carries no `recurs:` line. So the close owes none of the lists in *A close is confirmed only where the fix covered its class*. The close labels its class list a sample, and contract rule 12 asks for that label.

What matched: the close's account of its search and what the search prints. The close claims that each other place `git grep -n -i -e 'that file' -e 'this file' -e 'the file' -- 'skills/implement/*.md'` printed has one antecedent and stands, and it names five such places. Run at the target, the search prints more lines than the close accounts for (executed). The round read those that point back to a file (read). `skills/implement/SKILL.md:347`, `:397-398` and `:420`, `skills/implement/bootstrap.md:18`, `:121` and `:167`, `skills/implement/orchestration.md:509` and `:570`, `skills/implement/multi-repository.md:22` and `skills/implement/routing-question.md:192` each have one reading, either from their paragraph or from what the sentence says the file holds. The nearest to the shape the pass rewrote is `skills/implement/routing-question.md:192`: "writes both keys into the file's object" follows `config.json`, `templates/setup/config.md` and `skills/implement/bootstrap.md`. Of those three, only `config.json` holds an object, so the sentence has one reading. The line predates the branch (executed, `git blame -L 182,194 312a893c8 -- skills/implement/routing-question.md`, commit `ce915f17e` of 2026-11-10). So it is no instance of the cause behind round-1#2, which was a rewrite by the build. The close's list is short of what its search printed. That shortfall is in a record that no later step acts on, so the round names it here and opens no finding.

What matched: the fix pass and *Scope*, Out. Three of the sentences the pass changed predate the branch and are named by no row of *Scope* item 4 (executed, `git blame` at `b438210be`): `skills/implement/SKILL.md:345` (`cf9212d51`), `skills/implement/bootstrap.md:164` (`7a343fd4b`) and `skills/implement/orchestration.md:493` (`be18441c6`). *Scope*, Out, says such sentences are named in a phase record and changed by no phase. The pass is no phase. Each change swaps a pointer for the name it already pointed to, so no reading changes and no reader acts differently. `gaps.md` `## Not done` still says no phase changed such a sentence, which is true. Neither phase record names any of the three (executed, `grep` over `trail/phases/*.md`), so no record a later step acts on is now wrong.

What matched: the fix diff keeps the prose of each changed file within the line-wrap and passage checks. `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_first_setup_asks_once.py tests/behaviour/test_waiver_decided_at_start.py -q` printed `303 passed` (executed).

What matched: the acted-on records at the target. The fix pass did not change `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` or `changelog.md` (executed, `git diff --stat b438210be 312a893c8` lists only `trail/rounds/round-1.md` under the work item). Read against the fix diff, the line of `changelog.md` that says each rewritten sentence "names the thing it points to where it said 'it', 'that file' or 'a late one'" covers the pass's changes. The `gaps.md` row that labels the broad gate `unverified` and names the orchestrator still holds (read). The closes' `verdict:` lines name `e9c48d157` and `e57633a64`, each an ancestor of the target that touches a path its finding's `location:` names (executed, `git log --oneline 4e20d75e5..312a893c8`; read, the fix diff).

The round leaves nothing open. Next, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*: the orchestrator's runs on the real path, then its broad run, then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the target. The fix pass and this round each ran only the narrow set, so it stays `unverified` | the whole tree at `312a893c8` | the orchestrator, at its broad run (contract rule 2) |
| What a crafter, a framer and an orchestrator do under the rewritten texts: no run starts an agent on the built texts | `skills/implement/*.md` | the repository owner, who declined an eval comparison for #1772 (`gaps.md` `## Not verified`) |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_tmp_case_probe.py -q -p no:xdist -s`. This is round 1's probe, written again: one case replaces `resolves` with a case-folding match through `monkeypatch` and asserts that `test_a_bold_rule_lead_resolves_outside_a_fence_and_case_for_case` raises, and another calls the case under the module's own `resolves` | `2 passed`. Under the case-folding match the case failed on `assert ['*Mid paragr...ced heading*'] == ['*commit bef...ced heading*']`, and under the module's match it passed. The probe file stays in the round's scratch clone |
| `bin/agentic mutate skills/implement/SKILL.md`, putting "that file" back before "nor" at line 21, with the case of the crafter's bar as its `--tests` | `red: the cases failed against the mutation (exit 1)`, failing on the assertion "the sentence under the title no longer bars both orchestrator's files". The file was restored from the command's copy |
| `bin/test tests/text tests/behaviour -q --deselect tests/behaviour/test_tmp_case_probe.py` | `1081 passed, 19 skipped` at the target, the count the fix pass reported |
