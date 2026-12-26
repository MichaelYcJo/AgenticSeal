# Phase 1: 1798280686-a-racing-case-still-reaches-the-inspection

## What this phase found

The frame held. The build made *Scope* items 1 to 10, H1 to H3, the rows of `## Rule changes` and each `rewritten` statement of R1, R2 and R3.

Gaps of the frame, filled:

- *Scope* item 3 says a pass of a delayed run clears the act only where "the state came after it". `skills/code-review/when-a-case-acts.md` reads "it" as the delay, and gives the ground that a delay which did not reach the state proves nothing. The other reading, after the act, would never clear a sound wait that reading could not tie to the state, which is the case A6 sends to a run. The round and the orchestrator read the result.
- `templates/setup/config.md` *What no key governs* now holds the statement's label. The frame does not name it, and contract rule 11 says that list is whole, while H3 keeps the label in every record language. The round reads it.
- `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* and `templates/records/sdd-gaps.md` `## Not done` now name the line, since *Scope* item 5 puts it there and both said what that section holds. The round reads it.

Choices from `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- Wording outside H1, H2 and H3: written so that each party is named, and pinned by the cases.
- Test module: `tests/text/test_a_record_states_what_each_case_waits_for.py`, named on the `check:` lines of the new section, the orchestrator's new paragraph and the three policy documents.
- Further statements of R1 to R3 that the frame's searches do not print: the three gaps above.

A judgment on the set of the phase's run: `frame/plan.md`'s cell names "each other test file that reads a path the phase changes". For the plan's last phase `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* gives such a class to the broad run, so this phase ran the files the cell names and, of the other readers, `tests/lib/test_fields.py`, `test_config.py`, `test_gaps.py`, `tests/skills/test_passages.py`, `test_open_row.py`, `test_rules.py`, `tests/behaviour/test_docs_line_wrap.py`, `test_a_cited_section_stands_in_its_file.py` and `test_every_shipped_agent_and_document_is_measured.py`. The rest are the row of `gaps.md` for the broad run. That set first failed on a sentence of `docs/layout/the-record-layout.md` that copied the orchestrator's paragraph and on one long line of `skills/code-review/SKILL.md`; both are fixed, and the set then ended 2057 passed. `bin/agentic rules --check` exited 0.

The new cases seen red against the texts at `391418c09`, all eleven failing:

```
agentic red --from 391418c09 --tests "bin/test tests/text/test_a_record_states_what_each_case_waits_for.py -q -p no:xdist" agents/proofer.md docs/forms/the-round-record.md docs/layout/the-record-layout.md docs/running/the-agent-set.md skills/code-review/SKILL.md skills/code-review/orchestration.md skills/code-review/when-a-case-acts.md skills/implement/SKILL.md skills/implement/fix-pass.md templates/records/sdd-phase.md templates/records/sdd-round.md
agentic red: red (exit 1 with the paths as 391418c09 holds them, exit 0 at HEAD aa8008cf2; 0 of 11 paths did not stand at 391418c09, and 0 files of HEAD's were taken out; 0.9s)
```

The phase changes text and a test module of text cases. It adds no unit of code and touches no seam, so no `agentic mutate` run is owed.

The account of the search. The facts: what the phase record holds, what `## Confirmations` holds and when it stands, and what a party does with a case of the class.

```
git grep -n -F -e 'phase-N.md` holds' -e 'phase-N.md` |' -e 'phase-N.md` is read by' -e 'What this phase found' -- agents skills docs templates
git grep -n -F -e 'phase record' -- agents skills docs templates README.md CONTRIBUTING.md ':!docs/experiments'
git grep -n -F -e '## Confirmations' -e 'nothing to confirm' -e 'confirmation block' -e 'prose alone' -- agents skills docs templates evals
git grep -n -F -e 'drives a window' -e 'when-a-case-acts' -e 'racing' -- agents skills docs templates
```

Left standing, beside the places the frame's tables name as `stands`:

- `agents/crafter.md`, `agents/framer.md`, `agents/proofer.md`: each says who writes or reads a phase record, or where one choice goes, and lists nothing it holds.
- `agents/inspector.md` on the phase record and on a case of the class: *Scope* leaves the inspector's reading as it is.
- `docs/layout/the-record-layout.md` on a cited commit and on the list of files a fragment's table is owed for: neither states what a record holds.
- `docs/running/measuring-a-run.md`, `docs/running/the-agent-set.md` outside the racing-case paragraph: each sends one named thing to the phase record.
- `skills/code-review/SKILL.md` on the build's label, the records a later step acts on and a seam's claim: each names one use.
- `skills/code-review/after-the-inspection.md`, `orchestration.md` on handing records to a fresh crafter, `preflight.md`, `the-rounds.md`: the record as a whole, not its parts.
- `skills/code-review/scripts/pr_body.py`, `run_path.py`, `chain_check.py`: they read the record's path or its blocks, and no script reads the line (`frame/plan.md` D2).
- `skills/code-review/file-length.md`, `skills/code-review/SKILL.md` on `What matched:`, on a confirmation block and on the place of `## Nits`: each is about another line of `## Confirmations` or the order of sections.
- `docs/forms/the-round-record.md` on what a round confirmed: it is about a confirmation.
- `skills/implement/SKILL.md` outside *2.*, *3.* and *4.*'s changed paragraphs, `decisions-after-the-frame.md`, `fix-pass.md` on appending close blocks, `orchestration.md`, `skills/verify/SKILL.md`: each names one thing the record takes.
- `templates/records/sdd-plan.md`, `templates/setup/config.md` on the prose after a confirmation block: one use each.
- `evals/behaviour/inspector/*/scaffold.sh`, `evals/scripts/rule_cases.py`: sample round records, which `chain_check.py` still accepts.
- `skills/verify/scripts/stamp.py`: another race.

Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its cases read tracked texts in the test's own process
