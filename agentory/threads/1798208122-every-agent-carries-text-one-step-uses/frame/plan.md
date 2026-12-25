# Implementation Plan: 1798208122-every-agent-carries-text-one-step-uses

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. Move the *Held by* column to `docs/running/what-a-script-gates.md`, and have the core say that a mechanism holds each invariant and where it is named (H1) | A party reads an invariant as advice | chosen: the sentence still says a mechanism holds each, and the document is the account of which gate a script holds |
| D2. Rule 22 keeps the rule and every prohibition, the one on a link among them, and the forms move (H2) | An agent runs old code and does not open the file | chosen: what it could then do to another worktree is still barred by text it holds |
| D3. The condition that opens the forms covers the first run of the repository's code in any clone, not only another commit's code | A proofer whose clone stands at the target runs no other commit's code, and does not learn how the clone gets its dependencies | chosen: the forms for the dependencies serve that clone, and proofers and inspectors use them there |
| D4. The file of the forms stands under `skills/agent-contract/`, and the inspector's two under `skills/code-review/` | None | chosen: a supporting file stands beside the skill whose rule it holds, and the inspector's other file of a review step, `skills/code-review/when-a-case-acts.md`, stands there |
| D5. The key opens `gate-record.md`, and not the PID in the prompt (H4) | An inspector opens a file that has it read at once | chosen: `frame/grounding.md` F7 |
| D6. The later inspection's rule moves whole, with its lead | A sentence that also serves a first run leaves with it | chosen: its condition is a verdict block that stands at the start, and no step of a first run cites it |
| D7. The comparison is run at the build and at the round, and no such check is committed | A later edit drops a rule | chosen: the round of that edit reads it, as #2155 decided |
| The wording of the new files' openings, of rule 22's changed sentences and of the clauses H2 to H4 add, and where a line wraps | The core's added clause takes more characters than the room of A1 allows | left to the build: A1 bounds the core's clause, the design fixes each file, condition and part, and the cases that quote a sentence are the same phase's |
| Which case holds each re-pointed path, beyond the files the searches of `frame/design.md` print | None | left to the build: the citation check and the suites of the phase name each case that reads a text in its old place |
| Each further statement of R1 to R4 the searches do not print, outside the policy root | A sentence still says that a text stands in the old file | left to the build: the proofer of the first round stands on it and reads each such place in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

The comparison is the program A10 of `frame/design.md` names. Its arguments are the worktree, `fbbe725fc`, and the two lists each cell gives. Where the base has been merged into the branch, the old commit is the base's tip in HEAD. The phase record holds the output, and accounts for each line by its handover.

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The core keeps each invariant and what it protects, and a document for whoever changes a mechanism says what holds each, so the core has room for the next sentence. *Scope* items 1 and 6; H1, whose `Held by` row that names `gate-record.md` gains that path in phase 3; R4, with the first, the fourth and the fifth `## Rule changes` rows; the first `## Removes` row | The suites: `bin/test tests/text tests/behaviour tests/lib tests/hooks tests/skills/test_payload_meter.py tests/skills/test_passages.py tests/skills/test_chain_check.py -q`. The comparison with `skills/core/SKILL.md,docs/running/what-a-script-gates.md` in both lists. Room under the cap: the length A1 gives, read from `core.whole`, and one run of `hooks/core-start.py` with `CLAUDE_PLUGIN_ROOT` set to the worktree and a payload whose `cwd` is the worktree, whose first line opens `AICD core from` | 95d3f089d |
| 2 | nothing | An agent holds what a run of another commit's code never does, and opens the forms at the step that runs it. *Scope* items 2, 5 and 6; H2; R1, with the second `## Rule changes` row; the second `## Removes` row | The suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_payload_meter.py tests/skills/test_passages.py -q`. The comparison with old `skills/agent-contract/SKILL.md` and new `skills/agent-contract/SKILL.md,skills/agent-contract/another-commits-code.md`. Named at its step: the entries A5 gives, which read the tree. The orchestrator takes one run, since it spawns an agent: a session whose plugin directory is a clone of the branch spawns a proofer on a small committed change of a repository with an installed dependency, and the proofer opens the file before its first run in the clone, and leaves the stash list, the refs and the worktree list as they were | e2c945bec |
| 3 | H2 | An inspector opens the rule for a later inspection only on one, and the reading of a gate's record only where its repository takes a local broad run. *Scope* items 3, 4, 5 and 6; H3, H4; the path H1 gives the row *No merge without the broad gate*; R2, R3, with the third and the sixth `## Rule changes` rows; the last two `## Removes` rows; `changelog.md` with its `### Process changes` | The suites: `bin/test tests/text tests/behaviour tests/lib tests/evals tests/skills/test_payload_meter.py tests/skills/test_passages.py tests/skills/test_chain_check.py -q`. The comparison with old `agents/inspector.md` and new `agents/inspector.md,skills/code-review/later-inspection.md,skills/code-review/gate-record.md`; the sentence phase 2 added to step 3 is one of its lines. Named at its condition: the entries for both files, which read the tree. Each citation: `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and a read of the places of R3 that name a step. The orchestrator takes two runs, since each spawns an agent from a session whose plugin directory is a clone of the branch. In a repository whose `Test runner` is absent, an inspector is spawned on a work item with a recorded gate run and no verdict block, and it opens `gate-record.md` at step 5 and not `later-inspection.md`. Then that inspector is resumed after one more commit, and it opens `later-inspection.md` before it reads anything else, and appends a second verdict block | 385d37035 |

## Overlap with the release

Read on 2026-12-25 from the issue and from the item's frame, as it stood in its worktree, not yet committed.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2156 | `skills/code-review/dispatch-and-opening.md`, in other paragraphs than the one R3 rewrites; `tests/behaviour/test_the_inspector_inspects.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`, in other cases. Its frame changes no line of `agents/inspector.md`, of the core or of contract rule 22 | #2156 | It is one phase of text and likelier cleared first, and its frame states the same order. The citation check and the searches of R1 to R4 then read its sentences in the phases and rounds this work owes anyway |

The orchestrator merges the base into this branch once #2156 has landed, before the next round, and the searches of R1 to R4 are run again at the merge.

## Operational impact

- No migration, no new environment variable, no new dependency and no new configuration key.
- A repository whose own text cites `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* cites a rule that now stands in `skills/code-review/later-inspection.md`.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: no gate changes what it refuses. An agent that opens none of the new files still holds the prohibitions of rule 22 and the condition that names each file.
  - Prompt budget: no question is put to a person.
  - Platforms: the forms are run by the cases that ran them before, which skip where no POSIX shell stands. Nothing else depends on a platform.
  - What it removes: `frame/design.md` `## Removes` names it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. A1 holds the issue's first *Done when* item, A2 to A10 the second and A11 the third. H4 opens the gate's record on the key and not on a PID, which is wider than the issue's words and serves the inspector that has no PID. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | Each agent carries less text through its calls and every rule stays. No command, key or option is added. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What the frame takes from round 1's two findings and its nit? H2 excepts `agentic red` from the opening of the forms, H1 names `Test runner` in the moved cell, and *Cases left out* states the clone's measured room. | `agentic red` runs an earlier commit's code by the rule's own words and uses none of the forms, so each crafter would have opened the file. "The key" was named by the cell that stayed in the core. | The issue's text: no agent carries text it does not use |
| 2026-12-25 | Whether the frame takes the two further words the fix pass of round 1 found leaning on text they left, "every record" and "go on"? Yes, in H1 and H4. | Each named its object through a neighbour that stayed in the core or the definition. | Finding 2 of round 1 |
