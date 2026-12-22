# Review round 1: 1797936419-the-core-keeps-room-under-the-hook-cap

```aicd
target: e12a0845a against ea3793464
```

## Findings

### 1. A settle that writes a source for a kind of judgment that had none has no place for it where no section fits, and its pull request never says it wrote one

```aicd
severity: should
kind: unforeseen defect
location: `skills/settle/SKILL.md:256`, `skills/settle/SKILL.md:393`
evidence: executed `git grep -n -E "had no source|into the section of the policy root|rule a design stated|kind of judgment that recurred|with how it was|step 5 writes by hand" -- . ':!agentory/threads' ':!tests'`; read `skills/settle/SKILL.md:246`, `skills/settle/rule-changes.md:27`, `skills/settle/named-directories.md:35`
```

Why it matters: the core said the settle "writes a source where a judgment had none" and named no place. Step 5 now makes that an act of the procedure, and two parts of the act are missing.

- **The place.** `skills/settle/SKILL.md:256` sends the source "into the section of the policy root that answers their question". A kind of judgment has no source document most often because no section answers its question, and the sentence gives the settling session nothing to do then. It writes the rule into a section on another question, or writes none. The settle's other places allow for the case: `skills/settle/rule-changes.md:27` has a new document, and `skills/settle/named-directories.md:35` has "a new section or a new document".
- **The report.** Step 12 lists what the pull request body holds (`skills/settle/SKILL.md:391` to `:401`). It names each rule a *design* stated that the policy root did not hold, and each kind of judgment that recurred across releases. A source written from judgments comes from no design, and its kind need not have recurred across releases. So a new policy rule enters the policy root and the body the owner reads before merging does not name it.

The search printed the statements at lines 256, 257, 340, 394 and 397 of `skills/settle/SKILL.md`, and it is a sample by its words. Line 340, in step 8, needs no change: "each rule step 5 writes by hand" covers a source step 5 writes. `frame/design.md` *Scope* item 2 states the place as step 5 does, and its R1 row on step 12 says that list stands; the fix makes both incomplete, so the frame owes the same two additions. The snippet keeps the sentence the new case pins, and the case owes an assertion for each addition.

```text
skills/settle/SKILL.md, step 5, in place of "Where the judgments of a kind had
no source document to stand on, write one, into the section of the policy root
that answers their question.":

   Where the judgments of a kind had no source document to stand on, write
   one, into the section of the policy root that answers their question, or,
   where no section does, into a new section or a new document that the index
   names (`skills/settle/rule-changes.md` *The index*).

skills/settle/SKILL.md, step 12, after "each kind of judgment that recurred
across releases with the releases it recurred in,":

    each source step 5 wrote for a kind of judgment that had none, with its
    place and the judgments it was written from,
```

```aicd
verdict: fixed e42423547
answer: Step 5 sends the source to a new section or a new document the index names where no section answers the question, and step 12 has the pull request name each source with its place and its judgments. The case holds both, and `agentic red --from e12a0845a` over `skills/settle/SKILL.md` read red. The finding's `git grep` run again at e42423547 prints `skills/settle/SKILL.md` lines 256 and 257, the rewritten sentence; 342, which covers a source step 5 writes; 396, on a rule a design stated; and 399, the item the new one follows. The read of the range ran at e42423547: `bin/agentic range agentory/threads/1797936419-the-core-keeps-room-under-the-hook-cap --from e12a0845a --out <scratch>/range.txt` printed `wrote: <scratch>/range.txt, 262 lines`, and the read reached line 262, `<scratch>` being the orchestrator's scratch directory. It left no statement HEAD contradicts. The search is a sample by its words, and the part it did not reach stands in the tree outside `skills/settle/`.
```

## Confirmations

What matched: the change does what the issue asks, as far as a round can read it. The measure stands as a comment on the issue, and the hook's output from the tree's core is 9,722 characters at a 200-character plugin root, 278 under the cap, where the base gives 9,992 (both run, `## Probes`). Whether that is the room the owner sets is a row of `## Not judged`.

What matched: what worked before still works. The core loses one clause and no other text (`skills/core/SKILL.md:81` to `:88`), and each document that cites the paragraph cites a sentence it still holds: `docs/releasing/release-checklist.md:130`, `docs/method/aicd.md:66`, `docs/running/the-run.md:210` and `skills/implement/orchestration.md:691`. The hook prints the core to a session in a clone, from the tree's plugin and from the installed 0.69.0 (run, `## Probes`).

What matched: the tests protect the change. `tests/text/test_settle_reads_before_it_removes.py:341` pins the end of the core's paragraph and each of the four parts step 5 gained, and `tests/lib/test_core.py` holds the whole output under the cap.

What matched: the diff touches no seam, so the round owed no break. It changes two texts and one case that reads them, and no code calls into another module anew.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether 277 characters is the room the core should have, which the issue's second *Done when* item leaves to the owner; the build stands on Q1's default | `frame/questions.md` Q1 | the owner |
| The whole suite, the repository-wide lint and the typecheck, which the memo labels unverified | `gaps.md` *Not verified*, row 1 | the broad run |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_room.py <installed>` in the round's clone, `<installed>` being the installed 0.69.0 plugin's root: `core.whole` on the tree's core at a root of `ROOT_ROOM` characters, then `hooks/core-start.py` with a payload whose `cwd` is the clone, once from the clone's plugin and once from `<installed>` | 9,722 characters, 278 under the cap. The hook exited 0 both times and printed the core, 9,636 characters from the clone's root of 113 characters and 9,794 from the installed root of 146, and the paragraph on judgments ended at "not from memory." |
| `core.whole` at the same root on the core of each of the 26 newest commits that changed it | 9,992 at the base and 9,722 at c832b06f1. The two largest growths before it are 398 and 376 characters, as Q1 tells the owner |
