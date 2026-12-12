# Phase 2: 1797112442-a-record-written-after-the-gate-can-carry-a-machine-path

## What this phase found

**The frame held.** `skills/agent-contract/SKILL.md` rule 6 stood as `frame/design.md` G2 reads it, with the sentence on `git -C` that *Scope* item 5 has the new rule follow. No `chosen` row or handover needed changing, and the correction row on *Scope* item 2 does not touch item 5.

**The rule is written after the `git -C` sentence, in rule 6.** It says a record names no absolute path of this machine, a command quoted as typed or as it ran among them, writes the repository's path as `<root>`, and any other such path, a scratch directory's among them, as a placeholder the record explains or as a path from the repository's root. It says that `agentic pr-body` refuses the home directory and a worktree's path and reads no other, so the rule covers what the refusal does not. The sentence on `git -C` stays: it says how a commit is typed, and the new sentence says how a record quotes it. The wording was left to the build (`frame/plan.md` *Alternatives considered*), judged against `frame/design.md` *Scope* item 5. The rule carries no `check:` line, as item 5 states.

**No case, no mutation run.** The phase adds one rule of text and no behaviour, so no unit exists to break and no case to see red. The proofer reads the rule in the round, as the row *The rule at the producer* of `frame/design.md` *User scenarios & acceptance* has it.

**Places that state the old reading.** None rewritten: the handoff sentence of `docs/running/the-run.md` *The handoff* is removed by the settle through `frame/design.md` `## Rule changes`, and no other sentence of the tree says a record may quote an absolute path.

**The phase boundary set.** The commands of the plan row's *Verified by* cell, run at `7cd460d97`:

```
bin/test tests/text tests/behaviour/test_a_commit_names_its_repository.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/hooks/test_edit_leaves_copies.py -q
626 passed, 1 warning in 13.21s
```

The warning is a near-miss citation at `skills/code-review/SKILL.md:499`, a file the phase does not change. `uvx ruff check .` and `uvx ruff format --check .` each exited 0.
