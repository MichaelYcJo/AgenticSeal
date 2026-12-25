# Design: 1798208122-every-agent-carries-text-one-step-uses

The tree as read at `fbbe725fc`.

## Scope

Every agent holds, through all of its calls, text that one step uses or no step uses, and the core's hook output stands about 150 characters under the cap. This work moves four such texts to the place where they are used. No rule is dropped, and no party is told to read less than its step needs.

In scope:

1. **The core's table of invariants keeps each invariant and what it protects.** Its column *Held by* moves to `docs/running/what-a-script-gates.md` (H1).
2. **Contract rule 22 keeps its rule and its prohibitions.** The forms for running another commit's code move to `skills/agent-contract/another-commits-code.md` (H2).
3. **The rule for an inspection after an earlier verdict** moves out of `agents/inspector.md` to `skills/code-review/later-inspection.md` (H3).
4. **The reading of a local gate's record** moves out of step 5 of `agents/inspector.md` to `skills/code-review/gate-record.md` (H4).
5. **Each moved text is named at the step that uses it**, in the text of each party H2, H3 and H4 name, and each new file opens by naming its reader and its step.
6. **Each citation of a moved text reaches it** (R1 to R4), and a test that reads a moved text reads it in its new place with its assertion unchanged. The cases that hold where a piece is named and what it holds extend `tests/text/test_a_moved_rule_leaves_its_definition.py`.

Out of scope:

- **A change of what any rule says.** A sentence changes only where H1 to H4 give the change.
- **When the inspector is spawned beside the dispatched run**, which #2156 changes.
- **Any other text of the preloaded files.** `frame/grounding.md` *Alternatives dropped* gives the parts weighed and kept.
- **`lib/core.py`, the hooks and the scripts' behaviour.** One docstring changes a citation (R4).

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "The core's hook output stands at least 1,000 characters under the cap" | A session in a clone of the plugin, whose path and whose installed plugin's root are both 200 characters long. The output then names both | The core is printed whole, about 830 characters under the cap. At `fbbe725fc` that session receives no core, since the output is 10,058 characters | The issue's figure is the output for the installed plugin's own core at `lib/core.py#ROOT_ROOM`, 9,846 characters today. The longest paths known are 141 and 146 characters, and at such paths the clone's output stands 939 characters under the cap |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The core has room | Given the tree's core as the installed plugin's own at a plugin root of `lib/core.py#ROOT_ROOM` characters, when the hook's whole output is made, then it stands at least 1,000 characters under `lib/core.py#CAP`. | the length, read once from `core.whole` by the builder, and one run of `hooks/core-start.py` on the tree |
| A2. An invariant still binds | Given a party that reads the core, when it reads *Judgment is not licence to skip a party*, then it finds the four invariants by their names, what each protects, that a mechanism holds each, and where the mechanisms are named. | the cases that read the core's rows, and one that reads the sentence with its citation |
| A3. The mechanisms are found | Given a person who changes a mechanism, when they open the section H1 names, then each invariant has a row that names what holds it. | the cases that read a `Held by` cell today, reading it there |
| A4. An agent that opens no further file keeps the shared state safe | Given an agent that is about to run another commit's code and has read only the contract, then it has read that the run writes no stash entry, no ref and no worktree entry, each command it never uses for it, that a link never replaces the copy, and which file to open first. | the cases on rule 22's body |
| A5. The forms are reached | Given a crafter, a proofer, a framer, an inspector or an orchestrator at a step of H2, then the text of that step names the file, and the file holds each form whole on one line. | an entry for each party in `tests/text/test_a_moved_rule_leaves_its_definition.py`, and the cases that run the forms, reading them in the file |
| A6. A first inspection where `Test runner` names a check | Given that key and no verdict block, then the inspector reaches its verdict and no step sends it to either file of H3 and H4. | a case that reads the condition at steps 2 and 5 |
| A7. A first inspection where `Test runner` reads `local` or is absent | Given that key, whether or not the prompt names a PID, then step 5 sends the inspector to `gate-record.md`, and it waits, reads and hands back or withholds as today. | the cases on the reading, in the new file, and the case on step 5's condition |
| A8. A later inspection | Given an `inspection.md` that holds a verdict block when the run starts, for an inspector spawned fresh and for one resumed, then step 2 sends it to `later-inspection.md` before it reads anything else, and it goes on at step 5. | the cases on the rule, in the new file, and the case on step 2's condition |
| A9. A verdict block an earlier release wrote | Given such a block, then the later inspection reads it as today, since the rule on it moves whole. | the same cases |
| A10. No rule is lost or doubled | Given the files before the cut and after it, when a reader runs the comparison, then each line it prints is one that H1 to H4 or a file's title and opening give. | the program of `agentory/threads/1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads/frame/design.md` *H2, the placement*, run by the builder at each phase and by the proofer |
| A11. A citation reaches its text | Given a citation of a moved text, when a reader follows it, then the file it names holds that text, or for rule 22 the rule that names the file. | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and the lists of R1 to R4 |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The core's table and the section that takes its column: *H1, what holds each invariant* below | Every party, in the core; whoever changes a mechanism, in the section |
| H2 | Rule 22 and the file of its forms: *H2, the forms for another commit's code* below | Each agent and the orchestrator, at the step the table there gives; phase 3, whose step 3 of `agents/inspector.md` already names the file |
| H3 | The rule for a later inspection: *H3, an inspection after an earlier verdict* below | The inspector; #2156 |
| H4 | The reading of a local gate's record: *H4, the record of the gate's run* below | The inspector; #2156 |

An agent reaches each `skills/` path as contract rule 11 gives: under the plugin's root, two directories above the base directory the harness printed with the contract. It opens the file with `Read`, by contract rule 23. The orchestrator opens a `skills/` path as it opens the file that names it.

### H1, what holds each invariant

- The core's table has two columns, `Invariant` and `What it protects`. Both cells of each row keep their words.
- The core's sentence "Each names what it protects and is held by a mechanism" gains, after "mechanism", that `docs/running/what-a-script-gates.md` *What holds each invariant* names it. The rest of the sentence stays.
- `docs/running/what-a-script-gates.md` gains the section `## What holds each invariant` before `## The checks`. It holds one rule sentence, a table with the header `| Invariant | Held by |` and the four rows in the core's order, and a check line. Each invariant's name and each `Held by` cell keeps its words, with one change in the row *No review without a build*, whose "every record" becomes "every round record", since the cell that stays in the core named the record, and two in the row *No merge without the broad gate*: "the key" becomes "`Test runner`", which the cell that stays in the core named, and "`agents/inspector.md` step 5" is followed by the file it reads by, `skills/code-review/gate-record.md`.

### H2, the forms for another commit's code

Rule 22 keeps its number, its heading and these parts:

- its first paragraph, with one change: "Two ways keep that." names the two ways, the worktree the agent works in while no other party works in it, and a clone of its own. After that it says that the agent opens `skills/agent-contract/another-commits-code.md` before the first run of another commit's code, and before the first run of the repository's code in a clone, whoever made the clone. The sentence on `agentic red` stays, and the paragraph ends by saying that a run of `agentic red` in the agent's own worktree uses none of the file's forms and does not call for opening it;
- its last paragraph, the prohibitions, whole. It gains the text of the item opening "A link is never made", reworded as one more prohibition.

The new file takes the rest: the paragraphs opening **In the worktree you work in, while no other party works in it.** and **In a clone of your own.**, the fenced forms, the paragraph under them, and the list without the item on the link. "rule 17" becomes "contract rule 17" there. Its opening names its readers and their step, and says that contract rule 22 holds what such a run never writes.

| Party | Named at |
|---|---|
| each agent | rule 22, before the act |
| crafter | `agents/crafter.md` *Rules*, the paragraph opening **The broad gate is not yours, and its label is.**, at the run of a `new?` file |
| proofer | `agents/proofer.md` *Order of work* step 2, before the first run of the repository's code in the clone; and *Rules*, the paragraph opening **Runs are narrow, through the repository's runner.**, whose "rule 22 copies no dependency directory" names the file in place of the rule |
| framer | `agents/framer.md` *A question a command answers is answered by running it*, in the sentence on a probe that runs the repository's code from a clone |
| inspector | `agents/inspector.md` *Order of work* step 3, before the first run in a clone, which the rule opening **A `seen red` is re-run against the code before the change.** and a mutation claim both take; and `skills/verify/failing-on-base.md`, at both runs at the base's code |
| orchestrator | `skills/code-review/broad-run.md` *Orchestrator: what the broad run covers and how it is read*, at both runs of a file at the base by hand |

Each of these places keeps its citation of rule 22, except the proofer's second, and names the file beside it.

### H3, an inspection after an earlier verdict

- `skills/code-review/later-inspection.md` takes the text of `agents/inspector.md` *Rules* from the lead **The inspection covers HEAD, and a re-run audits what came after.** to the file's end, with its words and its lead unchanged.
- Its opening says that the inspector opens it at step 2 of `agents/inspector.md` *Order of work*, where `inspection.md` holds a verdict block when the run starts, for a run it is resumed for too, and not otherwise. It says that the steps, *Job*, `<root>`, `<base>` and `<item>` are those of `agents/inspector.md`.
- Step 2 opens the file on that condition, a resumed run included, and takes the rule it holds in place of the step and of steps 3 and 4, and goes on at step 5, as today.
- Step 4's sentence on a close to name again, and the paragraph opening **`cleared` is earned by the audit**, cite the rule by the file's path. Nothing else of the rule stays in `agents/inspector.md`.

### H4, the record of the gate's run

- `skills/code-review/gate-record.md` takes the text of step 5 from "Where your prompt names the gate's PID, wait for the run to end" to the end of the last of the three bullets, with the fenced command. The indentation of the step goes, "rule 2" becomes "contract rule 2", and "go on" in the first bullet names what it goes on to, the writing of `inspection.md` at step 5.
- Its opening says that the inspector opens it at step 5 of `agents/inspector.md` *Order of work*, where `Test runner` at the audited commit reads `local` or is absent, and not otherwise. It gives the steps and the placeholders the same meaning as H3's opening does.
- Step 5 keeps its lead **Read the gate's record.**, its sentences on a key that names a check and on a key that will not read, and the paragraph opening **Write `inspection.md`**. Where the key reads `local` or is absent it opens the file, whether or not the prompt names a PID.
- **Write `inspection.md`** excepts the case in which `gate-record.md` has the inspector hand back with nothing written, in place of "the first of the two bullets above".
- Step 2's words on the flag of "step 5's listing" name the listing of `gate-record.md`.

## Rule changes

| Rule | Document |
|---|---|
| What holds each invariant of the core stands in one table for whoever changes a mechanism, and the core names the invariants and what they protect | `docs/running/what-a-script-gates.md` *What holds each invariant*, a new heading |
| Contract rule 22 holds what a run of another commit's code never writes and never uses, and the forms stand in the file an agent opens before such a run; the forms stay pinned there | `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **Contract rule 22 names the ways** |
| What a later inspection reads is cited where the rule now stands | `docs/forms/the-inspection.md` *The inspection*, the paragraph opening **The inspector withholds on the change alone** |
| The rule the check applies to the last record's findings is cited from the table that names the check as its holder | `docs/checks/the-pull-request-check.md`, the sentence "Those are the rule the row *No fix that no round reads*" |
| The table of the core names the links no party skips, and the new section names the mechanism of each | `docs/method/aicd.md`, the item opening "Some links of the chain no party may skip" |
| The files whose change owes a process row gain `skills/code-review/gate-record.md` and `skills/code-review/later-inspection.md` | `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, the paragraph opening **A change to the way of working writes its process row in its own fragment.** |

## Statements of a rewritten fact

A search reads one line at a time, so a statement that wraps can escape it. The citation check reads a file as running text and fails on each citation that still names a moved lead in its old file.

### R1 Where the forms for another commit's code stand

*Scope* item 2.

```
git grep -n -E 'rule 22([^0-9]|$)' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -E 'git clone --no-local|bodies\(read|FACTS\[' -- agents skills docs tests/text tests/behaviour ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes* | rewritten, by H2 |
| `agents/crafter.md`, "base yourself, as rule 22 states"; `agents/proofer.md`, "Work in the clone your prompt names" and "rule 22 copies no dependency directory"; `agents/framer.md`, "A probe that runs the repository's code runs from"; `skills/code-review/broad-run.md`, "A file run at the base by hand runs as" and "runs each failing file at the base's"; `skills/verify/failing-on-base.md`, both sentences on a run at the base's code | rewritten: names the file, by the table of H2 |
| `docs/running/the-agent-set.md`, **Contract rule 22 names the ways an agent runs the code of another commit** | rewritten, by `## Rule changes` |
| `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, the facts of rule 22 and the cases on one line | rewritten: the prohibited spellings stay pinned in the rule, and each other form is pinned in the file |
| `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`, the forms it runs | rewritten: read from the file. Its cases on the places that cite rule 22 stand |
| `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, "rule 22 copies no dependency directory into the clone" | rewritten with the proofer's sentence |
| `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`, "as contract rule 22 states" in two cases | rewritten only where the sentence it quotes gains words inside the quote |
| `skills/settle/scripts/earlier_counts.py`, `tests/skills/test_earlier_counts.py` and `tests/skills/test_settle.py` | stands: they quote the words as an example of a cell |
| `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py`, "#1868's case of contract rule 22's forms" | stands: the case still runs those forms |
| `tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py`, on the clone's shape | stands: the proofer's words on it stay |

### R2 Where the rule for a later inspection stands

*Scope* item 3.

```
git grep -n -E 'The inspection covers HEAD|the rule below gives|An inspector resumed for a re-run' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `agents/inspector.md` *Rules*, **The inspection covers HEAD, and a re-run audits what came after.** | removed: `agents/inspector.md` *Rules* |
| `agents/inspector.md`, step 2, step 4 and "after the reading the rule below gives" | rewritten, by H3 |
| `docs/forms/the-inspection.md` *The inspection*, "Which claims are touched, and what else such a run reads" | rewritten: the path |
| `skills/code-review/broad-run.md`, "which reads the gate's record and the earlier verdict's reasons as" and "it reads that block and the commits since" | rewritten: the path |
| `tests/behaviour/test_the_inspector_inspects.py`, each case that cuts the definition at the rule's lead or quotes a citation of it | rewritten: the rule is read in its file, and what stays in the definition is read there |
| `tests/text/test_a_later_round_resumes_its_agent.py`, "An inspector resumed for a re-run reads what this rule gives" | rewritten: the path |

### R3 Where the reading of a local gate's record stands

*Scope* item 4.

```
git grep -n -E "[Rr]ead the gate's record|step 5 (names|reads|compares)|step 5's listing|inspector\.md. step 5|its step 5|whose step 5|no broad run at HEAD" -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `agents/inspector.md` *Order of work*, step 5, with "no broad run at HEAD", and step 2, "as step 5's listing does" | rewritten, by H4 |
| `agents/inspector.md` *Order of work*, step 1, "names it at step 5"; *Rules*, "by the step whose lead is **Read the gate's record.**" | stands: step 5 keeps its lead, writes `target:` and sends the inspector to the file |
| `agents/inspector.md` *Rules*, the two sentences of the later inspection that name the lead or `no broad run at HEAD` | stands: they move with H3, and name a step that sends the inspector to the file |
| `skills/code-review/broad-run.md`, "it writes no verdict and hands back with nothing written" and "writes nothing to `inspection.md` and hands back" | rewritten: cites `skills/code-review/gate-record.md` for what the inspector does there |
| `skills/code-review/broad-run.md`, "its step 5 reads the record at once", "An inspector that reached its step 5", and the two sentences that quote `no broad run at HEAD` | stands: the step and the verdict stay |
| `skills/code-review/dispatch-and-opening.md`, "The step of `agents/inspector.md` whose lead is" | rewritten: the rule it speaks of is read in `skills/code-review/gate-record.md` |
| `skills/verify/failing-on-base.md`, "The inspector opens this file at step 5" and "is the one step 5 compares" | rewritten: `gate-record.md`, which step 5 opens, sends the inspector there and holds the comparison |
| `skills/core/SKILL.md`, the row *No merge without the broad gate* | removed: `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, with the column (H1) |
| `skills/code-review/preflight.md`, "whose step 5 reads the gate's record" and "which reads no gate record"; `docs/running/the-broad-gate.md`, "reads both before its verdict"; `docs/forms/the-inspection.md`, "whose step 5 reads the newest block"; `templates/records/sdd-inspection.md`, "one of the three shapes"; `README.md` and `README.ko.md`, the step in local mode | stands: each says what the inspector does at step 5, which opens the file or, where the key names a check, reads none |
| `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py` and `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`, the cases that read the wait, the listing, the bullets or the verdict `no broad run at HEAD` in step 5 | rewritten: read in the file |
| `tests/text/test_a_declaring_repository_takes_no_broad_run.py` and the cases on step 5's lead and on what it writes | stands: that text stays |

### R4 What holds each invariant

*Scope* item 1.

```
git grep -n -E 'Held by|held_by = row|protects, held_by|No fix that no round reads\* of|licence to skip a|mechanism holds' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "Each names what it protects and is held by a mechanism", and the table | rewritten, by H1 |
| `docs/checks/the-pull-request-check.md`, "Those are the rule the row"; `docs/method/aicd.md`, "Some links of the chain no party may skip" | rewritten, by `## Rule changes` |
| `skills/code-review/scripts/chain_check.py`, the docstring's "This is the rule the row *No fix that no round reads* of" | rewritten: the row of `docs/running/what-a-script-gates.md` *What holds each invariant* cites it |
| `README.md` and `README.ko.md`, the sentence that the pull request's checks fail a ready pull request without a cleared inspection at its head commit | rewritten, in both editions: cites the new section, since the core no longer says what the check refuses |
| each other citation of *Judgment is not licence to skip a party* or of one of its rows, in `README.md`, `README.ko.md`, `agents/`, `docs/`, `skills/` and `tests/` | stands: it names an invariant, or who reads a change by the column *What it protects*, and both stay |
| `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`, the cases that read a `Held by` cell, "a commit that only `trail/gate.md`" among them | rewritten: the cell is read in the new section, and the cell on what a row protects in the core |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The column *Held by* of the table of invariants | `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | `docs/running/what-a-script-gates.md` *What holds each invariant* |
| The forms of the two ways to run another commit's code | `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes* | `skills/agent-contract/another-commits-code.md` |
| The rule for an inspection after an earlier verdict | `agents/inspector.md` *Rules* | `skills/code-review/later-inspection.md` |
| The wait for the gate's run and the reading of its record | `agents/inspector.md` *Order of work*, step 5 | `skills/code-review/gate-record.md` |

The work adds no gate, check, hook or rule, so no mechanism goes out in return.

Framed 2026-12-25 by framer, before the build.
