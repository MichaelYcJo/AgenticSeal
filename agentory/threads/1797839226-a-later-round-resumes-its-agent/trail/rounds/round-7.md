# Review round 7: 1797839226-a-later-round-resumes-its-agent

```aicd
target: 5036a93b3, fixes d43940a62..5036a93b3
```

This is a verifying round, the run's seventh. Its range holds these commits:

- `c311b613f`: round 6's record.
- `c76284747`: the orchestrator took round 6's finding 2 option (a), written into *Scope* item 3 and a row of *Judgments of the run*.
- `1e5b84f11` and `c05060e81`: the fix pass and its formatting.
- `5036a93b3`: the closes.

The range holds no merge. The proofer of rounds 1 to 6 ran this round, resumed. What its context held served only as coordinates, and each verdict below was reached at `5036a93b3`. In this record `<clone>` is this round's clone at the target.

## Findings

### 1. The policy root's lead now gives the seam breakage to a finding round alone, which the narrowing of the reading order did not ask

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-agent-set.md:343-345`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:99`
evidence: executed `git -C <clone> diff d43940a62 5036a93b3 -- docs/running/the-agent-set.md`, `git -C <clone> grep -n -F -e "aims its breakage" -e "reads the change against the issue and the code before it" -- tests agents skills docs`; read `skills/code-review/SKILL.md:279`, `agents/proofer.md:203-206`
regression: round-6#2
```

Why it matters: the unit is the bold lead of the paragraph of `docs/running/the-agent-set.md` *What each party writes, and when* at `:343-345`. *Scope* item 3 and row 4 of `## Rule changes` (`frame/design.md:99`) narrow one rule: the reading order, the code before the frame, binds a finding round. The fix replaced the lead's subject, "A round", with "A finding round". That subject governs both clauses of the lead: "reads the change against the issue and the code before it opens the work item's frame, and it aims its breakage at the seams the diff touches". So the defect came from a fix that narrowed one rule through a subject the paragraph shares with another.

The second clause is not the reading order. A verifying round breaks seams too: `skills/code-review/SKILL.md:279` reads "A verifying round lists the seams from the fix diff", and `agents/proofer.md:203-206` reads "Aim the breakage ... at the seams the fix diff touches". The policy root, which outranks both, now gives the breakage to a finding round, and its row in `## Rule changes` says nothing of it. The settle reads the section against that row and the code. A reader of the policy alone would take seam breakage to be a finding round's, which is what a verifying round's review of a fix relies on not being true. No case pins the lead's words (executed, the `git grep` printed only the paragraph itself).

This is not a new instance of the class the orchestrator's prompt names, sentences that say what a proofer reads at its start. It is a defect a fix of that class introduced in the unit it changed, which `skills/code-review/orchestration.md` lists among the signals that a run is not converging: "a finding carries a `regression:` line".

```markdown
<!-- docs/running/the-agent-set.md:343-345 -->
**A finding round reads the change against the issue and the code before it
opens the work item's frame, and every round aims its breakage at the seams
its diff touches.** In the measurement of 2026-12-10
```

```aicd
verdict: fixed bf920ba25
answer: The lead of `docs/running/the-agent-set.md` now reads as the round gave it: the reading order binds a finding round, and every round aims its breakage at the seams its diff touches; row 4 of `## Rule changes` says the same. A new case pins the lead, seen red against the narrowed lead (1 failed, 11 passed) and green at HEAD (executed). A small change by count: one counted file outside tests and records, one clause, a case holds it, no format another program reads.
location: `docs/running/the-agent-set.md:343-345`
```

## Confirmations

```aicd
confirms: round-6#1
```
What holds: the three sentences of `agents/proofer.md` now name the resumed proofer apart:
- step 6 (`:55-58`): "in a finding round and in a verifying round run by a fresh proofer, and in a verifying round you were resumed for as the paragraph opening **A proofer resumed for a verifying round** gives";
- the records rule (`:167-170`): "a resumed proofer holds each to its end from its context and the records' diff since its last target";
- the verifying round's rule (`:197-199`): "or a resumed proofer in the order of the paragraph below".

They agree with the paragraph at `:215-233`, and `test_the_proofers_every_round_sentences_name_the_resumed_one_apart` pins the three (read).

```aicd
confirms: round-6#2
```
What holds: `skills/code-review/SKILL.md:33-46` opens "A finding round reaches its view of the code before it reads the framer's account". Where it gives the steps, it says the order binds a finding round and that a verifying round run by a resumed proofer reads the fix diff with the frame in context. That is option (a) as *Scope* item 3 writes it and as the new row of *Judgments of the run* grounds it, and the case pins it (read). The policy root's statement of the same order now says "A finding round" too, with its row in `## Rule changes`. Finding 1 above is the defect that rewrite added beside it.

```aicd
confirms: round-6#3
```
What holds: `README.md:347-349` reads "A verifying round resumes the proofer whose round it answers, in the cases `skills/code-review/orchestration.md` gives". `README.ko.md:346-348` cites the same file for the cases. Neither names a condition of its own, and the case asserts both editions and the old clause's absence (read).

What matched: no other sentence of the tree says what a proofer or an inspector reads at its start, or that the two stages' order binds every round, against the rule. `git grep` over `agents`, `skills`, `docs`, `templates`, `README.md` and `CONTRIBUTING.md` printed 35 lines for the order's and the independence's wordings (executed, *Probes*). These keep the judging order, stage 1 before stage 2, which binds every round, a resumed one included:
- `README.md:309`, the proofer's row: "against the issue and the code first and against the frame second";
- `agents/proofer.md:5`, the description;
- `skills/code-review/SKILL.md:15`, the title;
- `agents/proofer.md:45`, step 4: "reach each answer of stage 1 before you open the records of step 6";
- `skills/code-review/SKILL.md:70` and `:291`.

The reading order that option (a) narrows is a different rule. Step 3's "no other record of the work item yet" holds for a resumed proofer, which reads the changed records after the fix diff. The inspector's lines say it judges independently of the other parties, and a resume keeps that. The search is a sample under contract rule 12. Each line the round read is a sentence of the order or of independence, in other words than "spawn" and "fresh".

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs, carried from round 2 | `hooks/wait-for-spawned-agents.py:120` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1 | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `5036a93b3`: `unverified` | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git -C <clone> grep -n -i -E "before (it|you) (opens?|reads?) the (work item's )?(frame|records)|after the issue and the code|before you open the records|no other record of the work item yet|framer's account|code before the frame|issue and the code (first|before)|the code first|stage 1 before|after stage 1|independen" -- agents skills docs templates README.md CONTRIBUTING.md ':!docs/experiments' ':!*.ko.md' ':!*.py'` | 35 lines. The reading order now names a finding round at `skills/code-review/SKILL.md:33` and `docs/running/the-agent-set.md:343`. The judging order and the independence lines hold for every round |
| `git -C <clone> grep -n -F -e "aims its breakage" -e "reads the change against the issue and the code before it" -- tests agents skills docs` | only `docs/running/the-agent-set.md:343-344`: no case pins the lead |
