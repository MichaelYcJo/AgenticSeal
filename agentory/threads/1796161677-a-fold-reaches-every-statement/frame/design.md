# Design: a fold reaches every statement of the fact it changes (#1731)

## Grounding

The tree as read at `806484e08`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question, and a script answers the rest** | Which words a fact carries is meaning, and which places hold a word is a search. So the orchestrator chooses the words and a command lists the places (D1), and no hook or script chooses the words (the `rejected` rows on a hook and a subcommand) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source. The two clauses of the first proposal that other sentences of the same file state are not written again (D4), and the second proposal is not written beside the condition that holds it (D5). `## Removes` says what goes in return for the sentence the work adds |
| `skills/agent-contract/SKILL.md` rule 19, its first paragraph | The rule already asks whoever changes a text to find, with `git grep` on the old fact's words, every other sentence stating it, and to correct them in the same commit. So the search comes before the orchestrator's commit and not after it (D1), and the rewritten sentence cites the rule for the reason |
| `skills/agent-contract/SKILL.md` rule 12 | A search on words is a sample, and reading the artefact whole is a method that makes the list whole. So the read after the commit stays beside the search (D1) |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 1 | It holds the orchestrator's record edits and folds to contract rules 4, 5 and 19: a fact its text states is one a command printed or a file showed. That is the first proposal's clause on a claim nobody measured (D4) |
| `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **`direct` takes a change that touches no source and no text an agent or a check reads** | The paragraph the second proposal is weighed against. It sends every change to text an agent reads to a work item, so a rule agents run on takes one already (D5) |

- G1, read: the paragraph opening **One fold reaches every statement of the fact it changes** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* ends with the sentence that has the orchestrator, after a fold commit of its own, read that commit and each file of the work item's directory that states the present whole against HEAD. No sentence of the paragraph names a search.
- G2, read: the paragraph opening **The framer writes a decision's fold** of the same section says a fold whose source is what a fix or a build changed removes or narrows a frame sentence and writes no new account of what was built. Executed: `git log -S` on the words of that sentence and of step 1's sentences printed `a9cc9cf93` of 2026-11-25, `8d99b99e2` of 2026-11-25 and `cf9212d51` of 2026-11-27 as the commits that wrote them.
- G3, read: the docstring of `hooks/edit-leaves-copies.py`. After each `Edit` of a work item's record the hook names the places in the item's records that still hold the words the edit replaced. It reads words, so it finds no statement of the fact written in other words, and it leaves out `trail/` and `inspection.md` as records of what a party read.
- G4, executed in the local clone of `MichaelYcJo/owlery`, a case the issue's comment names: commit `08ca0ab8` corrected one statement that the work renamed two cases, and commit `a0088b87` corrected a second statement of it after the inspector withheld again. `git grep -n -i -e 'renam' 08ca0ab8 -- agentory/threads/1796100368-nothing-stops-a-file-from-growing-past-1000-lines/` printed 8 lines in three files. One is the sentence of `frame/plan.md` that `a0088b87` then changed, one is the row `08ca0ab8` had corrected, one states another fact, and the other five stand in `inspection.md` and under `trail/`. So a search on one word of the fact, run before `08ca0ab8` was committed, prints the statement that commit missed. The hook of G3 names that statement only where it holds the words the edit replaced. Whether it did at that edit was not opened here, and no decision of this frame stands on it.
- G5, read: `agents/proofer.md` *Rules*, the paragraph opening **The implementer's account is a claim**, has a round read the commit messages and check each claim. So a commit's body has a reader in the round whose range holds the commit.
- G6, read: the opening paragraph of `skills/core/SKILL.md` and `templates/setup/config.md` say local mode keeps the records root under the common git directory, never committed. Git tracks no file there, so `git grep` with a pathspec lists nothing of a local root, and `grep -rn` reads the directory in both modes (H2).
- G7, executed: `git log -S'weighed on six signals' -- skills/implement/orchestration.md` printed `eb875c8e7` as the commit that took the paragraph out, committed 2026-12-01T18:38:33+09:00, and `git tag --contains eb875c8e7` printed `v0.45.0` as the first tag. The issue was filed at 2026-12-01T04:15:16Z, which `gh issue view 1731 --json createdAt` printed, so its second proposal names the paragraph as it read before that commit.
- G8, executed in the same clone: `git log v0.2.2..v0.3.1 -- CLAUDE.md` printed `18282b4fd` (#416) and `84985880b` (#450), both of 2026-11-29, whose subjects are the two rules the issue names, which work starts beside which and which check a merge skips. Both precede `eb875c8e7`. That the two were routed `direct` is the issue's claim and nobody's finding here: `git show -s` on the two printed no `IADD-Routing` line. The settling session of Owlery's release 0.3.0 answers it.
- G9, executed: `gh issue view 554 -R MichaelYcJo/owlery` on 2026-12-02. It proposes two sentences for Owlery's `CLAUDE.md`, on reading a frame again after a merge and on *Scope* items beyond the issue. Neither concerns `direct`, and no decision of this frame stands on it.
- G10, executed at `806484e08` from the top level: `git grep -n -e 'states the present whole' -e 'fold commit' -e 'narrowing' 806484e08 -- . ':(exclude)agentory/threads'`. Outside `skills/implement/orchestration.md` it printed no second statement of the sentence of G1: `docs/running/the-agent-set.md` cites the section for the narrowing, a comment of `tests/text/test_the_rules_have_one_owner.py` names the read after a fold commit, and the other lines hold the words for other facts. The list is a sample, as contract rule 12 calls one.
- G11, read: `skills/code-review/gate-to-pull-request.md`, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request**, has the orchestrator make a repair the inspector's `withheld` verdict asks for and commit what it changed in the records. It names no search. The two withholdings of G4 were such repairs.
- G12, read: `tests/text/test_the_rules_have_one_owner.py` holds the cases that read *Orchestrator: the order inside a ticket*: one pins that the section names contract rule 12, and one cuts the fold's text at the words "One fold reaches every statement". `tests/behaviour/test_waiver_decided_at_start.py` pins the condition of the `direct` paragraph in `skills/implement/orchestration.md` and in `skills/implement/routing-question.md`.
- G13, read: the Planning bullet of *Under agentic* gives the frame to `framer` where the issue leaves a design choice open and to `the session` where the issue fixes the change at its coordinate. The Review bullet sends a change `straight to the PR` only where it is small by *A small change*, whose first judged clause asks for a test that holds the changed behaviour.

## Scope

In:

1. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **One fold reaches every statement of the fact it changes**: its last sentence is rewritten in place to state A1 to A4. This is the issue's first proposed sentence, taken with the changes D1 to D4 give.
2. `skills/code-review/gate-to-pull-request.md`, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request**: where it has the orchestrator make a repair in the records, it cites the paragraph of item 1 and states none of its rule (A5, D2).
3. One case under `tests/text` that reads `skills/implement/orchestration.md` in the tree and holds A1 to A3.

The work adds no subject, so it names no new module.

Out:

- The issue's second proposed sentence. It is declined, and *Under agentic* is not changed (D5, A6). `frame/questions.md` Q1 holds for a person what the decline leaves open.
- The first proposal's clauses "adds no claim it has not measured" and "a narrowing narrows or removes a sentence and states nothing new". The section states both already (D4).
- `hooks/edit-leaves-copies.py`. The hook keeps reading the replaced words, and the `rejected` row on widening it says why.
- The framer's fold. `skills/implement/fold-and-reframe.md` has the framer read the three frame files whole, and the issue's cases are the orchestrator's own commits.
- A change a person routes `direct` by answering question 1 of `skills/implement/routing-question.md` with it. That answer is the person's, and *Under agentic* does not govern it.
- The Owlery daemon's orchestrator agent, which is another repository's text.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The search comes before the commit | Given the paragraph of *Scope* item 1. Then it says that the orchestrator, before it commits a change of its own to a statement the work item's records hold, searches the work item's directory for every statement of the fact it changes, by the names and words the fact carries, with the command of H2. It binds each such commit whatever names the statement, and says so: a fold of a statement a crafter's hand-back names, a narrowing among them, and a repair that a framer's hand-back, a round's finding or the inspector's verdict names are its examples and no closed list. A commit that only adds a row or a record changes no statement and takes no search (D2) | The case of *Scope* item 3, seen red with the sentence taken out |
| A2. Each place printed is answered | Then the paragraph says that the orchestrator corrects in the same commit each place the search prints that states the fact and that it may change itself (D7): a place in a record the orchestrator keeps, and a place that the text giving it the commit lets it change, which is the paragraph opening **The framer writes a decision's fold** for a fold and the file that gives it a repair or another commit of its own. Each other such place goes to the party that keeps its record. For who keeps each record the paragraph cites `skills/code-review/orchestration.md` *A round's findings go where their `kind:` line sends them, before the fix pass*, the bullet opening "An `acted-on record` finding". It names no list of the records and states no route of its own | The same case; whether the paragraph says anything the cited bullet says otherwise is the proofer's reading |
| A3. The commit's body is the account | Then the paragraph says the commit's body holds what H1 states. Where the search prints no place the commit leaves, the body still holds the command | The same case |
| A4. The read after the commit stays | Then the paragraph still says that after the commit the orchestrator reads that commit and each file of the work item's directory that states the present whole against HEAD, the second method of contract rule 12, and that a decision's fold is read by the framer that writes it | The case of `tests/text/test_the_rules_have_one_owner.py` that pins "contract rule 12" in the section, which stays green |
| A5. The repair after a withheld verdict reaches the rule | Given the paragraph of *Scope* item 2. Then it cites the paragraph of *Scope* item 1 by its file and its bold opening for the repair the orchestrator makes in the records | `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, which holds that a cited opening stands in its file; that the citation says no rule again is the proofer's reading |
| A6. `direct` keeps its condition | Given *Under agentic*. Then the paragraph on `direct` reads as it does at `806484e08` | The cases of `tests/behaviour/test_waiver_decided_at_start.py` that pin the condition, which stay green, and `git diff 806484e08 -- skills/implement/orchestration.md` showing no line of *Under agentic* |
| A7. A root outside the tree | Given a repository in local mode, whose records root stands under the common git directory. Then the command of H2 lists the places as it does for a root in the tree | Read: H2 names a command that reads a directory and asks nothing of git's index (G6) |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The body of each commit A1 names holds the search command as the orchestrator ran it, with its words, and names each place the command printed outside `trail/` and `inspection.md` that the commit leaves unchanged, each with its reason: it states another fact, or it goes to the party that keeps its record, which the body names (A2). It names no place the commit changed, since `git show <commit>` shows those, and a statement in a phase record that a repair corrects (D7) is such a place. A place under `trail/` or in `inspection.md` that the commit leaves records what a party read or did and is not named | The proofer of the round whose range holds the commit, which reads commit messages as claims (G5); the settling session |
| H2 | The search command the paragraph spells: `grep -rn -i -e <word> agentory/threads/<work-item-id>/`, with one `-e` for each name or word the fact carries, and `agentory/` the records root | The orchestrator, which types it before the commit |

## Rule changes

- nothing
  why: the rule this work changes stands in `skills/implement/orchestration.md`, which this pull request edits, and `skills/code-review/gate-to-pull-request.md` gains a citation of it. The search of G10 printed no sentence of the policy root that states the read after a fold commit: `docs/running/the-agent-set.md` cites the section and states none of it.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the last sentence of the paragraph as it reads, which names the read after a fold commit and no search | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **One fold reaches every statement of the fact it changes** | rewritten in place by *Scope* item 1. The read it states stays (A4) |
| nothing in return for the search and the account the work adds | the same paragraph | Nothing can go. The read after the commit is the one method of contract rule 12 that makes the list whole, and a search on words is a sample. Contract rule 19 binds every agent and not the orchestrator alone. The hook of G3 finds a copy in the same words, which the search does not replace at an edit. No record at hand counts what the read after the commit caught, and the row of `agentory/follow-up.md` that #1614 sent there has the next release's classification read the narrowing |

Framed 2026-12-02 by framer, before the build.
