# Design: 1796702506-a-later-acts-row-goes-to-its-party

## Grounding

The tree as read at `23ece0501`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/code-review/SKILL.md` *A promise is read four ways* | Where the *Verified by* cell gives the run to a later act, the row names the act and its party as the cell does, and a row whose act or party differs from the cell's is a finding. Step 2 has to agree with that. |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | The cell names three things for such a promise: the reading that holds the rule before the merge, the later act, and the party that takes that act. The settle is one later act, not the only one. |
| `skills/implement/orchestration.md` *A small change* | The change stays within one file outside its tests and alters no format another program reads, which *Scope* holds it to. |

- **read**: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 says of such a promise: "the orchestrator closes none of its row, which stays open for the settling session". It is the one sentence that names an answerer for the row other than the cell's party. `git grep -n "settling session" -- skills agents docs` prints, beside it, the sentence of `agents/inspector.md` step 4 read below, and sentences on the settle's own work in `docs/`, `skills/settle/` and `chain_check.py`, none of which names an answerer of the row (executed).
- **read**: `agents/crafter.md` *Order of work* step 7 and `skills/implement/fix-pass.md` already have the builder name "that act and its party" in the row. `agents/inspector.md` step 4 clears the row where the cell and the row name the same act and party. Its words "the settling session decides it after the release" say who decides every open row after the release, which `skills/settle/SKILL.md` gives the settle, and name no answerer of the row.
- **read**: `tests/text/test_the_rules_have_one_owner.py#test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so` asserts that step 2 holds the words "cell gives its run to a later act", and nothing about the party.
- **read**: the run of milestone 156. The spawn prompts for #1867 and #1868 were drawn from the step 2 sentence. Round 1 of each work item found a later-act row that named the settling session where the cell named another party (`round-1#5` of #1867's work item, `round-1#3` of #1868's), as #1879 states.

## Scope

In:
1. Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* says that a later act's row stays open naming the act and the party the *Verified by* cell names, as `skills/code-review/SKILL.md` *A promise is read four ways* states. It no longer names the settling session as the party the row waits for.
2. A case of `tests/text/test_the_rules_have_one_owner.py`, in the group of the later act's row, pins that step 2 names the cell's act and party. It fails with *Scope* item 1 taken out.

Out:
- `agents/inspector.md` step 4's words on the settling session: they say who decides every open row after the release, which is true of every row, and the issue names step 2 alone.
- Any other sentence of the tree on the later act's row: the crafter's, the fix pass's and the round's texts already name the act and its party (*Grounding*).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the step names the cell's party | Given a phase whose *Verified by* cell gives a promise's run to a later act and names a party other than the settling session, when the orchestrator reads step 2 to write a spawn prompt, then step 2 tells it that the row stays open naming the act and the party the cell names | the case of *Scope* item 2, shown red against step 2 as it stands at `23ece0501` |
| S2 the step and the round agree | Given step 2 and `skills/code-review/SKILL.md` *A promise is read four ways*, when a reader compares what each says the row names, then both name the act and the party of the cell | the case of *Scope* item 2; a reader of the diff |

## Data & interfaces

The work has no handover: no other program reads the sentence.

## Rule changes

- nothing
  why: the work item's subject is a skill text, `skills/implement/orchestration.md`, which is not under the policy root `docs/`; no document under `docs/` states who the later act's row stays open for (`git grep -n "later act" -- docs` prints one sentence, `docs/running/the-agent-set.md`, on a state a later act makes false, which is another fact)

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The words that the later act's row stays open for the settling session | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 | replaced by *Scope* item 1; the settle still decides every open row after the release, by `skills/settle/SKILL.md` |

Framed 2026-12-08 by the orchestrator, before the build.
