# Phase 1: 1797916029-a-settle-turns-second-statements-into-citations

## What this phase found

The frame held as HEAD held it at `fde7b0622`. The row of `frame/design.md` `## Rule changes` is written in `docs/releasing/release-checklist.md`, which has no `.ko.md` edition.

**Gaps of the frame, filled.**

- Row A8 has a resumed settle read the citations made from the settle branch's commits. Step 8 also has it read the uncommitted changes, since a session that stopped may not have committed them and the list of row A6 would lack them. Read by the settling session and, through step 12's list, the owner. Judged against `frame/design.md` A6 and A8.
- `docs/checks/the-fold.md` said a settle leaves the rest of the document as it was, and no row of `## Rule changes` names that document. It now says so of the section's write alone and cites the procedure for a later step that writes other rule files. Step 4 of `skills/settle/SKILL.md` is narrowed the same way. Read by the owner and the settling session. Judged against `skills/implement/sentences-against-the-code.md` *Each fact the change removed or changed*.

**Choices taken from the `left to the build` row.**

- Step 8 ends with a `check:` line naming `tests/text/test_settle_reads_before_it_removes.py`, which holds its cases, because that module already reads the procedure.
- The release checklist's sentence naming `skills/settle/SKILL.md` as the procedure is removed, because the citation above it names the file and the heading.

**Seen red.**

`agentic red --from fde7b0622 --tests "bin/test tests/text/test_settle_reads_before_it_removes.py tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py -q -p no:xdist" skills/settle/SKILL.md`, run at `7b0d1b092`, last line: `agentic red: red (exit 1 with the paths as fde7b0622 holds them, exit 0 at HEAD 7b0d1b092; 0 of 1 paths did not stand at fde7b0622, and 0 files of HEAD's were taken out; 1.9s)`.

**Mutation claims.** The breaks are of the sentences the new cases pin. The change wires no call and removes no case, so no seam was broken.

```
agentic mutate skills/settle/SKILL.md --replace "keep each such fact in one file, its home" "keep it" --tests "bin/test tests/text/test_settle_reads_before_it_removes.py -x -q -p no:xdist"
```

Run at `7b0d1b092`, first line: `red: the cases failed against the mutation (exit 1) (0.9s)`. Before it, at `bb3a34684`, one call broke ten pinned facts of steps 8 and 12 under the same module and ended `agentic mutate: 10 mutants, 10 red, 0 SURVIVED, 0 with no verdict (3.3s)`.

**Runs.** `bin/test` over the test modules that read the settle's skill, the release checklist, the rule files or the tree's documents, on the content of `7b0d1b092`: 1848 passed, 28 skipped, exit 0. The `Fast checks` command on the same content: exit 0. Its `agentic rules: not read` line names `skills/agent-contract/SKILL.md`, which this work item does not change.

**Search for each fact the change removed or changed.** The facts: the later steps' numbers moved by one; the procedure holds a step that writes rule files beyond a group's section; the release checklist no longer restates the session's acts; the pull request's step lists one more thing.

```
git grep -n -w -E 'steps? \(?(8|9|10|11)' -- . ':!agentory/threads'
git grep -n -i 'settling session' -- . ':!agentory/threads'
git grep -n -E "settle's pull request|settle pull request" -- . ':!agentory'
git grep -n -E 'release.checklist|[Rr]elease checklist' -- . ':!agentory'
git grep -n -E 'The settling session.s procedure' -- . ':!agentory'
git grep -n -i -E 'rest of the document|no marker is|stays as it was, and no' -- . ':!agentory/threads'
git grep -n -E 'writes? (it |the section )?only where|writes each section' -- . ':!agentory/threads'
```

Places the searches printed that the build leaves standing, among those that bear on a fact above:

- `agents/crafter.md`, `skills/implement/fix-pass.md`, `tests/text/test_a_change_reads_its_sentences_against_the_code.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_rules_have_one_owner.py`: their step numbers are the crafter's order of work, not the settle's procedure.
- `docs/method/aicd.md`, the settle's row: it says the settle writes each section that does not state the latest decision, which still holds and claims nothing of other writes.
- `docs/checks/the-fold.md`, the sentence that the settle writes a section only where it does not state the latest decision: it is about the section's write.
- `skills/settle/scripts/settle.py`, its docstring and printed headings: they say what the session reads and decides for the dry run's parts, none of which step 8 changes.
- `README.md` and `README.ko.md`, the `agentic settle` row: it cites the procedure and names no step.
- `docs/releasing/issues-and-milestones.md`, `docs/layout/the-record-layout.md`, `tests/conftest.py`, `.github/scripts/finding_counts.py`: each cites the checklist section for the finding counts or for what `--apply` removes, which stand there unchanged.
