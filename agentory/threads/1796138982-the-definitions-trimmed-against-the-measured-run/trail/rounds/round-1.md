# Review round 1: 1796138982-the-definitions-trimmed-against-the-measured-run

```iadd
target: 0056aa9d8 against 735df3f76
```

The round read the branch at `0056aa9d8` against `origin/release/next` at `735df3f76`, in the branch's worktree, and changed nothing there but this file. It is the first round, so no earlier round's coordinate is carried. The range holds a merge of the base, `0056aa9d8`. The round reviewed the branch's own commits, `9a52dc415` to `353bd86da`, and the merge's resolution, which `git show --remerge-diff --ignore-submodules=none --format= --name-only 0056aa9d8` prints as empty. What the merge brought in is #1749's work (#1758). The round held this work item against the merged tree and reviewed none of #1749's text. The crafter's account in `trail/phases/phase-1.md` was read as a claim. Its `agentic mutate` runs for the repointed cases were not re-run. The round read each repointed assertion and found that it can fail where its text goes.

## Findings

### 1. Three skill texts still cite a definition's section for a sentence `## Removes` took out of it

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:475-477`, `skills/implement/routing-question.md:52-55`, `skills/code-review/orchestration.md:83-85`
evidence: executed `git grep -n -o -E "agents/(proofer|inspector|framer)\.md\`?('s)? *(\`## [A-Za-z ]+\`|\*[^*]+\*|step [0-9]+|steps [0-9]+ (and|to) [0-9]+)?" -- . ':!tests' ':!agentory/threads' ':!evals' ':!agents'` at `0056aa9d8`, then read each citation of a section the diff changed; executed `git grep -n -F -e 'goes to the party that keeps the record' -e 'says where the' -e 'tells a framer that arrives' -e 'is the other half of this' -- tests skills docs` (no case pins the three sentences); read `git diff 735df3f76 HEAD -- agents/framer.md agents/proofer.md`, `frame/design.md:96`, `frame/design.md:109-110`
```

Why it matters: rows R17, R18 and R4 of `frame/design.md` `## Removes` took sentences out of a section that another shipped text cites for that very sentence. The frame checked citations of a heading, a lead or a step number (H1, S3), and pins under `tests/` (G6). It did not check a citation that names a section for what the section says. `skills/core/SKILL.md` *The rule a mechanism is kept against* and contract rule 19 have the change that removes a fact also remove or correct each citation of it. Each of these sentences is now false, and the orchestrator reads all three while it runs.

- `skills/implement/orchestration.md:476-477`, under *What the answer writes*, says "`agents/framer.md`'s `## Job` says where the framer runs." R17 (`frame/design.md:109`) removed that sentence, "You run where the ladder ...", from the framer's *Job*. The *Job* section at HEAD (`agents/framer.md:21-103`) no longer says where the framer runs. The orchestrator that opens it to see why the `Planning` row asks nobody finds nothing there. The fact still stands in two sections of the same file, the ones the removed sentence cited.
- `skills/implement/routing-question.md:52-55` says the framer's "`## Job` tells a framer that arrives to a missing `routing.md` to report it rather than write one". R18 (`frame/design.md:110`) took that clause out of *Job*. The fact now stands in step 1 of *Order of work* (`agents/framer.md:107-108`) and in the last bullet of *Never* (`agents/framer.md:234-235`).
- `skills/code-review/orchestration.md:83-85` sends an `acted-on record` finding "to the party that keeps the record it is located in, as `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them* names it". R4 (`frame/design.md:96`) removed the keeper named beside each record in that rule, which now only cites `skills/implement/SKILL.md` *3. The SDD file set* and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*. The rest of the same bullet names the keeper of each record itself, so this citation sends the orchestrator to a list that no longer holds what it is cited for.

The method that lists the class is the first command above: every citation spelt `agents/<name>.md` outside `tests/`, `evals/`, `agents/` and the work items, each read against what the diff removed from the section it names. That list is whole for that spelling. It covers no citation that names a definition in other words. A search for the possessive forms ("the framer's definition", "the proofer's *Job*") over `docs`, `skills`, `templates`, `lib`, `README.md` and `CONTRIBUTING.md` printed nothing, and that search is a sample. The other citations on the list name a heading, a lead or a step whose content the diff left in place, among them `skills/code-review/orchestration.md:186`, whose "read that stands beside the bound" still stands in the records rule's sentence "A finding round and a verifying round alike read these records" after R6. No case under `tests/` pins the three sentences.

The fix rewrites each citation to name where the fact stands at HEAD. The frame's *Scope* names only the three definitions and the cases, so the fix pass names these three files in its close, and the orchestrator judges whether the fold names them in *Scope*.

```markdown
<!-- skills/implement/orchestration.md:475-477 -->
It is a record, not a box. The question grows only where a decision is a
person's, and this one is not: *Orchestrator: when a work item is
required* and *Under agentic* say where the framer runs. The orchestrator
fills the row from what happened:

<!-- skills/implement/routing-question.md:52-55 -->
`agents/framer.md`'s rule *You ask nobody anything* is the other half of this,
and its step 1 and its *Never* tell a framer that arrives to a missing
`routing.md` to report it rather than write one: a declaration written from
a guess is a recorded answer nobody gave.

<!-- skills/code-review/orchestration.md:83-85 -->
- An `acted-on record` finding, located in a record `agents/proofer.md`
  *A round reads the records a later step acts on, for what their reader
  will do with them* lists, goes to the party that keeps that record, as
  the rest of this bullet names it. A
```

```iadd
verdict: fixed ca9d75709
answer: Each of the three sentences was rewritten in place to name where its statement stands, as `frame/design.md` *Scope* item 7 (the fold at `fbad9d427`) lists them, and the wording follows the paste-ready forms, which held when read against that item and against the sections they name: *Orchestrator: when a work item is required* calls for a `frame/design.md` on its ladder and *Under agentic* gives the orchestrator's choice of a framer, the framer's step 1 has a missing `routing.md` reported and its last *Never* bullet bars writing one, and the proofer's rule lists the records while the rest of the bullet in `skills/code-review/orchestration.md` names each keeper. One difference from the paste-ready form: `skills/implement/routing-question.md` cites the framer's `## Never` and not *Never*, the spelling the sentence used for `## Job`. The fix adds no unit, and no case pinned the old words (the finding's second command, run again at `ca9d75709`, prints only lines of other sentences). The fix changes what the release ships, so `changelog.md` names the three skill files in its opening item (`docs/layout/the-record-layout.md` *A commit after the build brings its changelog fragment along*). The finding's first command, run again at `ca9d75709`, prints 65 lines where it printed 66 at `0056aa9d8`: `diff` of the two listings shows `skills/implement/orchestration.md:476` gone, `skills/code-review/orchestration.md:83` holding the rewritten citation, which cites the proofer's rule for the list of the records that rule still holds, and every other line the same citation one line lower or unchanged, each of which round 1 read against the cuts and left standing, among them `skills/implement/routing-question.md:52`, whose rule *You ask nobody anything* stands. The narrow set, `bin/test tests/text tests/behaviour tests/lib/test_core.py tests/skills/test_chain_check.py tests/skills/test_pr_merge.py tests/skills/test_session_cost.py tests/skills/test_settle.py -q`, the tree-wide files and each test file outside them that reads one of the three changed skill files, under the unit runner the phase's *Verified by* cell names, printed `1826 passed, 11 skipped`. The fix changes no file of the three agents' preloads, so no run on the real path the cell names covers it, and the open rows of `gaps.md` `## Not verified` stand as they were.
location: `skills/implement/orchestration.md`, `skills/implement/routing-question.md`, `skills/code-review/orchestration.md`, `agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run/changelog.md`
```

### 2. `pr.md` quotes Q2's default but carries none of what that default says makes the inspector's *Done when* item met

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run/pr.md:8-9`
evidence: executed `bin/agentic pr-body --body <scratch>/body.md --base 735df3f76 agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run` (exit 0) and `grep -n -E 'R1[1-6]|40,548|inspector|every sentence left|no other text the inspector' <scratch>/body.md`; executed a check that each quote of the fix below stands in its record with whitespace folded (each printed True); read `frame/questions.md:15`, `trail/phases/phase-1.md:33-43`, `changelog.md:3`
```

Why it matters: the inspector's preload is 40,548 bytes at the target, above its 40,266 at `v0.45.0` (*Probes*). So the issue's first *Done when* item, "Each definition's preload is smaller than at v0.45.0, or the pull request says why nothing in it could go", is met for the inspector only by Q2 of `frame/questions.md`. Q2 stands open on its default. Its option (a), which the default takes, reads: "The item is met where the pull request states the three byte counts, each row that went, and that every sentence left states a rule no other text the inspector opens holds." The default adds that "the pull request body states them at its top with this row quoted".

`pr.md` quotes the Q2 row and its default at lines 8-9, and nothing of the three things (a) asks for. In the body `agentic pr-body` composes at the target, the counts stand only in the changelog fragment, below the line `HEADING` holds and so below the body's top. No line of the body names the rows that went from the inspector's definition: R11 to R16 and the sentence *Scope* item 5's read added. No line states that every sentence left holds a rule no other text the inspector opens holds. The changelog says only that #1752's rule "is no second statement". A person who reads the body to accept or refuse Q2's default meets the default and not the facts it rests on. The inspector, reading at step 4 whether the frame leaves the issue's *Done when*, finds the item unmet by the reading the run went on, and that is a `withheld` reason after the broad run.

The fix quotes the records that hold each fact, below the two Q2 lines, so `agentic pr-body` reads each quote against its file. Each quote below was checked against its record at the target.

```markdown
- "The preload of each agent, the definition with the two skills it preloads, measured by `.github/scripts/release_report.py`: the proofer's went from 40,811 bytes at `v0.45.0` and at `cbebc186c` to 39,020; the framer's from 48,200 at both to 47,628; the inspector's from 40,266 at `v0.45.0` and 41,380 at `cbebc186c` to 40,548." (`changelog.md`)
- "R11. Three repeats about the stamp: in step 6 the words that the values file is the one write beside `inspection.md` and that the inspector draws nothing; in the first bullet of *Never* the sentence that the values file stands outside the tree; in the last bullet of *Never* the words that the inspector queues the stamp once from its `cleared`" (`frame/design.md` `## Removes`)
- "R12. The words that say again what `<base>` is, from "and `<base>` the commit the opening resolved" to "report names"" (`frame/design.md` `## Removes`)
- "R13. The sentence "That rule also says how a frame section dated to the framer's commit reads."" (`frame/design.md` `## Removes`)
- "R14. The bullet opening "Take a party's account as a fact"" (`frame/design.md` `## Removes`)
- "R15. The clause "and appends its own verdict block below the earlier ones, which stay as they were"" (`frame/design.md` `## Removes`)
- "R16. The sentence opening "Bind the result to a tree state"" (`frame/design.md` `## Removes`)
- "In `agents/inspector.md` *Rules*, **Name the command before you run it, and show the check can fail.** lost "Each claim's row names the command you re-ran"." (`trail/phases/phase-1.md`)
- "The read met no other sentence that passes the first `chosen` row's test and that no case holds on a recorded ground." (`trail/phases/phase-1.md`)
```

```iadd
verdict: fixed b7620dd32
answer: The orchestrator's commit `b7620dd32` adds to `pr.md`, below the two Q2 lines, the nine quote lines of this finding's paste-ready fix, each as the finding gives it: the three preload counts from `changelog.md`, rows R11 to R16 from `frame/design.md` `## Removes`, and the two sentences of `trail/phases/phase-1.md` on the cut *Scope* item 5 added and on the read finding no other. Read in `git show b7620dd32`, which changes `pr.md` alone. Run again at `ca9d75709`, `bin/agentic pr-body --body <scratch>/body.md --base 735df3f76 agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run` exits 0, so each quote stands in the record it names, and the composed body holds the counts and the six rows above the line `HEADING` holds. This pass's edit to `changelog.md` left the quoted sentence on the counts as it was.
location: `agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run/pr.md`
```

## Confirmations

What matched: S1 holds at the target. The release table run against the `agents/` and `skills/` trees of `v0.45.0` prints `preload proofer` 40,811 then 39,020, `preload framer` 48,200 then 47,628, and `preload inspector` 40,266 then 40,548. These are the counts `changelog.md:3` and `trail/phases/phase-1.md` state. The merge changed no file of the three preloads (`git diff --stat e9922ad8c HEAD -- agents skills/core skills/agent-contract` printed nothing), and the merged `release_report.py` still takes G1's arguments. Executed (*Probes*).

What matched: H1 holds. For each of the three definitions, the headings, the bold leads that open a line and the numbered steps, each cut after its lead or number, are the same at `cbebc186c` and at HEAD (`diff` exited 0 three times). H2 holds: `git diff --name-only cbebc186c HEAD -- evals/behaviour` printed nothing. Executed.

What matched: *Scope* items 1 to 3 and S2. Each row R1, R2 and R4 to R19 of `frame/design.md` `## Removes` was read in the diff and at the coordinate its last cell names. The words are gone, and the rule stands there, in a text the same agent opens. The proofer's rules stand in its own *Rules* and in `skills/code-review/SKILL.md` *The record* and *Earlier rounds*. The inspector's stand in its *Job*, steps 4 to 6, the last bullet of *Never* and contract rule 4. The framer's stand in its step 1, *Never* and the table in *Job*. The cut *Scope* item 5 added rests on the `Command` column of `templates/records/sdd-inspection.md`, which the inspector fills at step 5. Read.

What matched: S6 and the fold. R3 stays in step 7, `tests/text/test_review_axes.py#test_step_seven_sends_each_line_on_the_key_to_the_rules_that_weigh_it` holds it, and the phase record names the row and the case. `c2ec82401` took R3 out of `## Removes`, *Scope* item 1 and *Scope* item 6, and HEAD agrees with each. *Scope* item 6's answer to the row *Order of work*, the steps, now names what went and says nothing of step 7's `File length` sentence, which #1741 added to that row and which stays. #1756 asks each row for what it removed or why it stayed, and the row names what it removed, so this is no finding. Read.

What matched: *Scope* item 4. The three repointed cases and the one comment hold the statement each row names as standing, and the narrow run passed: `bin/test` over `tests/text/test_review_axes.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_the_record_is_written_in_words.py`, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/behaviour/test_waiver_decided_at_start.py` and `tests/behaviour/test_the_inspector_inspects.py` printed 237 passed. The labels case's assertion on contract rule 4 is held by no other case. The assertion on `decision changed` in the placement case repeats in part `test_the_review_skill_names_the_six_kinds_as_the_reader_spells_them` (`tests/text/test_review_axes.py:283`), and it adds the bullet's opening words and the pairing of that value with a `chosen` row. Executed and read.

The name of `test_the_proofer_names_each_record_a_later_step_acts_on_and_its_keeper` (`tests/text/test_review_axes.py:243`) still says the rule names each record's keeper. After R4 the rule names the two sections that own the keepers, and the case asserts those two citations. No party acts on a case's name, so this is no finding.

What matched: S4 and the open rows. `gaps.md` `## Not verified` names the orchestrator for the eval comparison of each of the three agents and for the broad gate, which `frame/plan.md` *Phases* gives to the orchestrator. Those runs come after the last round, so the open rows are no finding. Read.

What matched: `frame/plan.md` *Overlap with the release*, held against the merged tree. #1749 merged first as `735df3f76`, this work's diff changes no file #1749 changed, and S1's command still runs with G1's arguments on the merged script. Executed and read.

Carried and not re-established: G1 to G11 of `frame/design.md`, each dated to `cbebc186c`, and the crafter's `agentic mutate` runs. Re-established instead: G1's counts and the H1 comparison.

## Not judged

| What | Location | Who answers |
|---|---|---|
| S4, the eval comparison of the proofer, the inspector and the framer against their sides at `v0.45.0`, read as Q1 has it | `gaps.md` `## Not verified` | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the format check. The round ran a narrow set only, and the suite stands `unverified` | `gaps.md` `## Not verified` | the orchestrator |
| Whether the clause of `agents/inspector.md` *Job*, "the pull request opens with that body after your verdict, or is given it where already open", is stated in the orchestrator's text. `gaps.md` `## Not done` claims the build's search found it nowhere. *Scope* item 5 lets such a sentence go and does not require it, so the clause standing is no finding either way | `agents/inspector.md:37-39` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `python3 .github/scripts/release_report.py --against v0.45.0 --at <scratch>/v045 --root <the worktree>`, the `v0.45.0` trees extracted by `git archive v0.45.0 agents skills` | exit 0; `preload framer` 48,200 / 47,628, `preload inspector` 40,266 / 40,548, `preload proofer` 40,811 / 39,020 |
| `diff` of `grep -E '^(#+ \|\*\*\|[0-9]+\. )'` over each definition at `cbebc186c` and at HEAD, each line cut after its lead or number | exit 0 for each of the three |
| `bin/test` over the seven case files named under *Confirmations* `-q` | 237 passed, exit 0 |
| `bin/agentic pr-body --body <scratch>/body.md --base 735df3f76 agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run` | exit 0; the body names no row R11 to R16, and its counts stand only in the changelog fragment below `HEADING` |
| `git show --remerge-diff --ignore-submodules=none --format= --name-only 0056aa9d8` | printed nothing |
