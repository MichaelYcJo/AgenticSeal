# Design: the core keeps room under the hook cap

The tree as read at `ea3793464`.

## Scope

In:

1. `skills/core/SKILL.md`, the paragraph opening **A judgment stands on a source document, and is written down with both.** Its last sentence, which opens "The guidance improves from that record", ends after "not from memory". What follows the colon there, how the settle improves the guidance, leaves the core. The rest of the paragraph and every other paragraph of the core stay as they are.
2. `skills/settle/SKILL.md` *The settling session's procedure*, step 5. It states each part of what item 1 takes out, in the place where it already says to rewrite the section a recurring kind of judgment stands on:
   - the settling session reads each kind of judgment against what the kind cost and what it caught;
   - it rewrites the section where a kind keeps costing more than it returns, beside the two conditions the step already gives, a kind that recurs and a kind that kept costing rounds;
   - where the judgments of a kind had no source document to stand on, it writes one, into the section of the policy root that answers their question, or, where no section does, into a new section or a new document that the index names, and step 12 has the settle's pull request name it with its place and the judgments it was written from;
   - a command run by the owner of the repository whose release made the judgments may do the same reading outside a settle.
3. A case that reads both files in the tree and holds S2 and S3.

Out:

- Every other paragraph of the core. `frame/grounding.md` F4 names, for each, the parties that act on it and why it stays. The table of invariants is among them, and no cell of it changes.
- `lib/core.py`, `hooks/core-start.py` and `hooks/hooks.json`. The cap the code holds is the one the harness documents (`frame/grounding.md` F1), and the hook prints the whole core as before.
- The larger choices, which `frame/questions.md` Q1 puts to the owner.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The core has room | Given a plugin root of `lib/core.py#ROOT_ROOM` characters, when the hook's whole output is made from the tree's core, then it stands at least 250 characters under `lib/core.py#CAP` | the output's length, read once from `core.whole` at that root by the builder, and `tests/lib/test_core.py`, whose case on the tree's core keeps holding it under the cap |
| S2 Every party still reads the principle | Given the core as an agent or a session receives it, when it reads the paragraph on judgments, then it reads that a judgment is written into the work item's records with its grounds and its document, and that the guidance improves from that record and not from memory; and it reads nothing of how a settle does it | the new case, on `skills/core/SKILL.md` in the tree |
| S3 The settling session reads the method at its step | Given a session at step 5 of the settle's procedure, when it reads the judgments, then the step tells it each of the four parts *Scope* item 2 lists, and step 12 has the pull request name a source it wrote | the new case, on `skills/settle/SKILL.md` in the tree |
| S4 A session in a clone of the plugin receives the core | Given a session whose repository is this worktree and whose plugin is installed at a root of 146 characters, when it starts, then the hook prints the core and not the line `lib/core.py#TOO_LONG` (at `ea3793464` it prints that line, `frame/grounding.md` F3) | the hook's command run by hand with that payload |
| S5 The cap is still refused | Given a core grown until the whole output reaches the cap, when the hook runs, then it prints the line naming the file to open, as before | the cases of `tests/lib/test_core.py` that hold it, unchanged |

## User flow

The work changes no flow a user follows.

## Data & interfaces

The work has no handover.

## Rule changes

The work changes no document of the policy root: the two texts it changes stand in the plugin's skill files.

## Statements of a rewritten fact

### R1 How the guidance improves from the record of judgments

*Scope* items 1 and 2.

```
git grep -n -i -E 'guidance improves|improves from the|kind of judgment|cost and caught|judgment had|command run by the owner' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "The guidance improves from that record" | rewritten |
| `skills/settle/SKILL.md` *The settling session's procedure*, "where one kind of judgment recurs across work items or across" | rewritten |
| `skills/settle/SKILL.md` *The settling session's procedure*, "from a recurring kind of judgment. For each such fact" | stands: it names the sections step 5 rewrites as facts to search for, and says nothing of when step 5 rewrites one |
| `skills/settle/SKILL.md` *The settling session's procedure*, "the checks that read the corpus, each kind of judgment that recurred" | rewritten: the list also names each source step 5 wrote for a kind of judgment that had none |
| `docs/releasing/release-checklist.md` *Settle what earlier releases left behind*, "rewrites a section where the same kind of judgment came back" | stands: it gives conditions step 5 keeps |
| `docs/releasing/release-checklist.md` *Settle what earlier releases left behind*, "document, and is written down with both* says the guidance improves from" | stands: the core keeps the sentence it cites |
| `docs/running/the-run.md` *The run*, "The settling session rewrites the section where one kind of judgment keeps costing rounds" | stands: it gives a condition step 5 keeps |
| `skills/settle/scripts/settle.py`, "removes them, and rewrites a section\nwhere one kind of judgment recurs or " | stands: it gives the two conditions step 5 keeps |
| `tests/skills/test_settle.py`, "rewrites a section where one kind of judgment recurs or kept " | stands: it pins that message |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the core's account of how the settle improves the guidance, from "the settle, or a command run by the owner of the" to "and writes a source where a judgment had none" | `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | `skills/settle/SKILL.md` *The settling session's procedure*, step 5 |

Framed 2026-12-22 by framer, before the build.
