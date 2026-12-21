# Implementation Plan: 1797857752-command-output-is-read-short

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. One new contract rule, rule 24, holds the short forms and the class kept whole (*Scope* item 1, H1) | An agent that searches little still pays the rule's bytes on every spawn | chosen: every measured role read mostly command output (`frame/grounding.md` F1), and every role searches across files and opens sections of files. The contract is the one text every agent holds at every step. The rule's cost is weighed in `## Removes` of `frame/design.md` |
| A2. Short forms for a search over more than one file and for a file opened at a section, and none for a narrow test run and no new script | A repository whose test logs are most of its agents' command output gets no test-run form | chosen: the measure shows searches and file prints as most of command output (F2, F3, F4), and test runs and the plugin's scripts as a few per cent (F5, F6). The issue asks for a form only where the measure shows one, and the measure read is this repository's |
| A3. The class kept whole is stated by its principle, that the step acts on each line, with named examples | An agent prints only paths for a search whose every line it judges, such as a list of a fact's statements, and passes over a statement | chosen: the rule names those searches as kept whole (*Scope* item 1). So each form says what the step reads from it, and no step loses a line it acted on (*Done when* 2) |
| A4. The framer's bound cites rule 24 in place of its own shell form (*Scope* item 3) | The case that pins `sed -n` in the bound fails | chosen: the bound and rule 24 would otherwise give the framer two shell forms for part of a file. The case's assertion moves to the citation, and rule 24's pinned form holds the command (`## Removes` of `frame/design.md`) |
| A5. The texts *Scope* item 4 names stand, each agreeing with rule 24 | A reader of `skills/verify/SKILL.md`'s `executed` ("read the full output") takes it to forbid a short form | chosen: each short form is a command that prints less, and its whole output is read. So the label and rule 24 say one thing, as the owner asked on 2026-12-21. Each other text in the item names a search whose every line its step judges, which rule 24 keeps whole |
| A6. The rule change is written under *What a spawn costs* of `docs/running/the-agent-set.md` | A reader looks for the reason beside the contract's numbering, under *One contract every agent receives, and one definition each* | chosen: the reason is a cost every spawn pays on every later turn, and that section holds what a spawn costs |
| A7. Contract rule 23's item on a long output is kept, beside rule 24 | A long output's handling stands in two rules | chosen: the premise that keeps it was checked by reading the paragraph of `docs/running/the-agent-set.md` that gives rule 23's cause. The item answers a read of a file the harness saved outside the three directories, which rule 24 does not touch. Rule 24 sends a short form's long output to that item |
| A8. Each further place outside the policy root that tells an agent how to read a search's or a file's output, past the sample of F13, and each place of *Scope* item 4 that disagrees once the rule is written | | left to the build: the proofer of round 1 stands on which places the build found and what it did with each, and reads them in `trail/phases/phase-1.md` under `## What this phase found` |
| A9. *Done when* 1 is read by F1's method after the release, and no script reads it | The reading has no command of its own | chosen: the method is stated in F1, and a probe reruns it on the first work items' transcripts. A reading kept in `agentic cost` would be kept for one issue's measure |
| A10. Rule 24's heading and wording, the pattern that ends a section in the shell form, whether it also names the `Grep` tool's paths mode, and the description of its row of the contract's case | | left to the build: the plan has one phase, the case and the rule are written in one commit, and an agent of a later run reads whatever text the rule holds. The meaning of the text is the proofer's to read against *Scope* item 1 and H1, so no reader breaks on either wording |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Every agent is told, in one new contract rule, to search for paths before lines across files and to open a file at the section its step names, keeping whole what its step reads whole, and the framer's reading bound points to that rule. *Scope* items 1 to 5, H1 | `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_the_handoff_before_round_one.py tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, and `bin/test <file> -q` for each further file of `tests/text` and `tests/behaviour` that reads a file the phase changes; the `Fast checks` command of `agentory/config.json`, whose `agentic rules --check` reads the new `check:` line. *Done when* 2: the contract's case, reading `skills/agent-contract/SKILL.md` in the tree, pins each of rule 24's forms. *Done when* 1 is a promise a later act first applies. The reading that holds the rule before the merge is that same case. The later act is the reading of the first work items routed after the release that carries this work, from their agents' transcripts: each tool result's characters counted once for each tool-use id, the `Bash` tool's results as command output, by role, with each role's total tool output beside the share, set beside the issue's figures as context. The party that takes it is the repository owner | 7527c7df9 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2082, a later round or inspection resumes its agent, open on its branch as read on 2026-12-21 | No file both change as read: its branch changes `agents/inspector.md`, `agents/proofer.md` and `tests/text/test_every_agent_reads_the_contract.py`, which this work reads and does not change. The two meet only where A8 has this build rewrite a place in one of those files | #2082 | It is further on, with five round records on its branch as read, so the later item merges the release branch and keeps both changes inside rounds it spends anyway |
| #2071, absence pins of #2066, routed with no frame on its branch as read on 2026-12-21 | None as read: its issue names the text cases #2066 changed, and of those this work reads `tests/text/test_a_moved_rule_leaves_its_definition.py`, whose pin of the bound's opening words it keeps | either | Neither changes a file the other changes |
| #2086, `Pact signers` is the fifth key that refuses, open as read on 2026-12-21 | None: its branch changes `templates/setup/config.md` and `tests/text/test_the_settings_have_a_front_door.py` | either | Neither changes a file the other changes |

#2069, #2073 and #2075 had merged into the release branch when this frame was read on
2026-12-21, and this work is cut after them.

## Operational impact

Every agent's startup payload grows by rule 24's bytes on every spawn; `agentic payload`
reads the size. No migration, environment variable or dependency changes.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | What did the reading of the frame against #2081 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The orchestrator read *Scope*, *User scenarios & acceptance* and *Out* against the issue's *Asked* 1 to 3 and *Done when* 1 and 2. The measure is taken (F1 to F7), each short form names what its step reads, and the class kept whole answers *Done when* 2. The owner's correction of 2026-12-21, that no spawn prompt tells an agent to read less, sends a read-scope rule to a definition backed by a measure, which is this design: rule 24 narrows no read a step names whole, and a framer's reading of the documents that outrank the code is a read its step names whole. | #2081 *Asked*, *Done when* |
| 2026-12-21 | Which prefix the pull request's title takes: `perf:`. | The issue's own prefix: the change cuts what agents read, and no behaviour a person sees. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-21 | Which merge of the base did the run take before the inspection, and what did it owe? `e3f359078`, a clean merge of `origin/release/next` carrying #2082 and #2086, which owed no verifying round and owes the broad run as the `broad gate` check of the pull request's head. | `git show --remerge-diff e3f359078` printed no hunk; the merge brought `agents/proofer.md`, `agents/inspector.md`, `docs/running/the-agent-set.md` and other texts of #2082, each cleared by its own inspection, which say when a round or an inspection resumes its agent and name no reading form of rule 24. `bin/test tests/text tests/behaviour tests/lib tests/skills -q` gave 8069 passed, 28 skipped at the merge (executed). | `skills/code-review/merge-of-the-base.md` |
