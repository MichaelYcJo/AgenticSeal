# Review round 6: 1797839226-a-later-round-resumes-its-agent

```aicd
target: d43940a62, fixes 86e142bf3..d43940a62
```

This is a verifying round. Its range holds these commits:

- `814482bc8` and `ac217abca`: round 5's record and its close.
- `156499e87`: round 5's finding, fixed in the records.
- `8dbb30dc4`: a merge of `origin/release/next`, which brought #2073 (`8a3071b24`) and #2069 (`49dd3153a`).
- `b8f026909`: `## Rule changes` rewritten into #2069's row form.
- `32d82a71b`: the inspection that withheld.
- `93d9a9273` and `87be71e9d`: the orchestrator's rewrite of both READMEs' *The review chain*, with its case.
- `d43940a62`: three frame statements rewritten.

The range holds a merge, so the round reviews the branch's own commits and the merge's resolution, and holds the work item against the tree as merged (`skills/code-review/merge-round.md`). `git show --cc 8dbb30dc4` shows two hunks, in `README.md` and `README.ko.md`. Each keeps this work's line of `agentic cost --segments` beside #2069's line of `agentic settle`, so git merged two neighbouring changes and nothing was resolved by hand. The proofer of rounds 1 to 5 ran this round, resumed. What its context held served only as coordinates, and each verdict below was reached at `d43940a62`. In this record `<clone>` is this round's clone at the target.

## Findings

### 1. The proofer's definition still says a verifying round reads each record whole in the order of *Order of work*, beside the paragraph that has a resumed one read what the range changed

```aicd
severity: should
kind: unforeseen defect
location: `agents/proofer.md:55-59`, `agents/proofer.md:164-165`, `agents/proofer.md:190-192`, `agents/proofer.md:209-227`
evidence: executed `git -C <clone> grep -n -i -E "starts? cold|cold start|from scratch|knows nothing|no memory|clean context|new context|to its end|each whole|records? whole|reads? (it |them |each )?whole|every round reads|each round reads|a round reads|at its start" -- agents skills docs templates README.md CONTRIBUTING.md CLAUDE.md ':!docs/experiments' ':!*.ko.md'`; read `agents/proofer.md:35-60`, `agents/proofer.md:136-170`, `agents/proofer.md:190-227`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/inspection.md:55`
```

Why it matters: the inspection at `b8f026909` withheld because the READMEs said every proofer starts cold and reads the records whole. Against them it set `agents/proofer.md:209-227`, the paragraph opening **A proofer resumed for a verifying round reads what the range changed**. That paragraph has a resumed proofer read "the record of the round before, then the issue, then the fix diff with the code it calls, then each record a later step acts on that the range since your last target changed". The same definition holds three other sentences on what a verifying round reads, and the change left them as they stood:

- `agents/proofer.md:55-59`, step 6 of *Order of work*: "Then read the work item's records, each whole at the target".
- `agents/proofer.md:164-165`, in the rule opening **A round reads the records a later step acts on**: "A finding round and a verifying round alike read these records at the commit the target names, each to its end, at step 6 of *Order of work*".
- `agents/proofer.md:190-192`, the rule opening **A verifying round answers the closed findings**: "It opens the record of the round before first, ... and then reads in the order *Order of work* gives". That order puts the issue at step 3 and each record whole at step 6.

A resumed proofer reads one definition that gives two readings at its start. It could read each record whole again, which pays the reading the resume saves and which `frame/plan.md` A10 rejected. Or it could read the changed records alone, which the three sentences forbid by their words. `frame/design.md` *Grounding* already states the reconciliation, in the row on the records rule: "A resumed proofer reaches the same reading from its context and the records' diff since its last target (A9)". The definition does not say it.

The issue's ask 3 is to say what a resumed proofer reads again, and the owner's correction has the change end with no two sentences that disagree. The command found no further such sentence outside the definition, beyond the READMEs, which the inspection's repair answered. The search is a sample under contract rule 12. A case in `tests/text/test_a_later_round_resumes_its_agent.py` holds the three clauses.

```markdown
<!-- agents/proofer.md:55, step 6 -->
6. Then read the work item's records, each whole at the target, or, in a
   verifying round you were resumed for, as the paragraph opening **A
   proofer resumed for a verifying round** gives:

<!-- agents/proofer.md:164-165 -->
made after the frame is committed*'s. A finding round and a
verifying round alike read these records at the commit the target names,
each to its end, at step 6 of *Order of work*; a resumed proofer holds each
to its end from its context and the records' diff since its last target. A sentence of them that the

<!-- agents/proofer.md:190-192 -->
the last fixes, `<sha>, fixes <a>..<b>`. It opens the record of the round
before first, since its job is the answers, and then reads in the order
*Order of work* gives, or a resumed proofer in the order of the paragraph
below. Answer each finding the round
```

```aicd
verdict: fixed 1e5b84f11
answer: Step 6, the rule opening **A round reads the records a later step acts on** and the rule opening **A verifying round answers the closed findings** of `agents/proofer.md` now say each record is read whole of a finding round and a verifying round run by a fresh proofer, and the resumed proofer's paragraph gives what a resumed one reads. `test_the_proofers_every_round_sentences_name_the_resumed_one_apart` pins the three clauses; `agentic red --from c76284747` printed `agentic red: red` with that case failing. Search: `git grep -n -i -E "starts? cold|each (record )?whole|records? whole|read(s)? (it |them |each )?whole|every round reads|each round reads|alike read|Two stages|(every|each) round (reaches|reads|starts)" -- agents skills docs README.md CONTRIBUTING.md` printed `skills/implement/agentic-route.md:119` ("Every round reads its work item's frame and the records a later step acts on", true of a resumed proofer from its context, so it stands), `docs/running/the-agent-set.md:343` (finding 2's class, fixed), the README sentence round 5 repaired, and unrelated parsers. It is a sample over an unbounded domain of wordings.
```

### 2. A resumed proofer cannot reach its view of the code before it reads the framer's account, which the two stages require of every round

```aicd
severity: should
kind: frame gap
location: `skills/code-review/SKILL.md:33-36`, `agents/proofer.md:209-227`
evidence: read `skills/code-review/SKILL.md:31-48`, `docs/running/the-agent-set.md:343-350`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/plan.md` A7 and A9, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md` *Grounding*, its first row
```

Why it matters: `skills/code-review/SKILL.md:33-36` opens *Two stages, in order* with "A round reaches its view of the code before it reads the framer's account of it, as `skills/core/SKILL.md` *Each agent judges its own target, independently of the others* asks. So it reads the work item's records after the issue and the code". `docs/running/the-agent-set.md:343-350` gives the ground: a round that held a build to its frame cleared a build that had removed the cases of a module's wiring, and a reviewer given the issue and the code alone found the gap (#1924).

A proofer resumed for a verifying round has held the frame, the plan and the phase records in its context since its first round, at step 6. Its order at `agents/proofer.md:216-219` reads the fix diff before the records the range changed. It still reads that diff with the framer's account already in view, so it answers stage 1 of the fix with that account present.

The frame weighed the resume against the core's independence in A7 and A9, and in the first row of *Grounding*: "What it must not carry across a resume is a verdict of its own". It weighed the proofer's own verdicts, and it does not name the stage order, which a resume changes for every verifying round. Two parties read the gap and can break on it. A resumed proofer reads one rule that every round reaches stage 1 before the frame, and one rule that has it resumed with the frame held. An inspector that judges whether a round read the code before the frame has no sentence to judge a resumed round by.

The orchestrator answers the gap by a rewrite in place, or by a framer where it leaves a design choice open.

```text
The choice the frame leaves open: whether a verifying round run by a resumed
proofer keeps the two stages' order, and how. The ways this round sees are:
(a) the stage order binds a finding round only, and a verifying round, which
reviews the fix diff, answers stage 1 on that diff with the frame in context,
said where the two stages are stated; (b) a resumed proofer treats the frame it
holds as a coordinate and reaches stage 1 on the fix diff from the issue and
the code, the frame's sentences read only at the step that reads the records,
said in the resumed proofer's paragraph; (c) a verifying round whose fix diff
adds a unit or a seam is a fresh proofer, the resume kept for fixes that change
no unit. Each changes what `skills/code-review/SKILL.md` *Two stages, in order*
or `agents/proofer.md` says, and none is this round's to pick.
```

```aicd
verdict: fixed 1e5b84f11
answer: Option (a), as the orchestrator decided it in `frame/design.md` *Scope* item 3. `skills/code-review/SKILL.md` *Two stages, in order* opens "A finding round reaches its view of the code before it reads the framer's account" and, where it gives the steps, says the order binds a finding round and that a verifying round run by a resumed proofer reads the fix diff with the frame in context. The same class stood in the policy root, `docs/running/the-agent-set.md` at the paragraph opening "A round reads the change against the issue and the code before it opens the work item's frame", which said every round; it now says "A finding round", and I added a row to the table of `## Rule changes` in `frame/design.md` for it, a frame line the builder does not write, named here for the orchestrator to read. The case above pins the new sentence in `skills/code-review/SKILL.md`. Search for any other sentence that says the order binds every round: the `git grep` of finding 1's close, plus `git grep -n -F -e "A round reaches its view" -e "A round reads the change against"`, printed only those two.
```

### 3. The READMEs give a verifying round's resume one condition where the rule gives four

```aicd
severity: should
kind: unforeseen defect
location: `README.md:347-350`, `README.ko.md:345-348`, `tests/text/test_a_later_round_resumes_its_agent.py:204-215`
evidence: read `README.md:342-359`, `README.ko.md:341-350`, `skills/code-review/orchestration.md:72-101`
```

Why it matters: the rewrite reads "A verifying round resumes the proofer whose round it answers while that agent's context is small". The Korean edition says the same: "그 에이전트의 맥락이 작은 동안". The rule at `skills/code-review/orchestration.md:84-96` owes a fresh spawn in three cases beyond a large context: an agent the harness can no longer resume, on a new day or another machine, and an act after the work item's cost reading has been posted. The README names one condition, so it says a verifying round resumes on a new day or after the posting, where the rule spawns fresh. Round 2's finding 1 was the same class, in `skills/code-review/orchestration.md:230` ("spawns it fresh by the threshold above"), and was fixed by citing the paragraphs that give the grounds and naming none. The README cites `skills/code-review/orchestration.md` already, so the same repair applies. The case at `:204-215` pins the opening of the sentence, which the fix keeps.

```markdown
<!-- README.md:347-350 -->
and the earlier round records. A verifying round resumes the proofer whose
round it answers, in the cases `skills/code-review/orchestration.md` gives,
and the resumed proofer reaches each verdict again at the new target. Each round writes

<!-- README.ko.md:345-348 -->
전체(프레임, `gaps.md`, `changelog.md` 등)와 앞 회차의 기록만 읽습니다. 검증
회차는 그 회차가 답하는 기록을 쓴 proofer 를 `skills/code-review/orchestration.md`
가 정한 경우에 이어 받아 돌리고, 이어 받은 proofer 는 새 대상에서 판정을 모두
다시 내립니다. 회차마다
```

```aicd
verdict: fixed 1e5b84f11
answer: `README.md` now reads "in the cases `skills/code-review/orchestration.md` gives" and `README.ko.md` "`skills/code-review/orchestration.md` 가 정한 경우에", keeping the opening words the case `test_the_readme_says_a_verifying_round_resumes_its_proofer` pins, which still passes. The new case asserts the cite in both editions and the absence of "while that agent's context is small" in `README.md`; it failed against `c76284747`. `git grep -n -i "context is small\|맥락이 작은" -- README.md README.ko.md docs` printed nothing else after the fix.
```

## Confirmations

```aicd
confirms: round-5#1
```
What holds: `frame/design.md:62` (*Scope* item 8) now states the definition for a sentence that "neither calls it fresh nor sets it against a resume", as `docs/running/the-run.md:8` holds it. The changelog's sentence says the same: "where a sentence neither calls it fresh nor sets it against a resume" (executed, `grep -o` on both files). The third row of `## Rule changes` states the same narrowed rule (read).

What matched: the merge left this work's sentences standing in the tree as merged. Each of these strings is present at `d43940a62` (executed, a `python3` check of each flattened file):
- `skills/code-review/orchestration.md`: "A verifying round and an inspection after the work item's first each".
- `agents/inspector.md`: "An inspector resumed for a re-run".
- `docs/running/measuring-a-run.md`: "a proofer for a verifying round or an inspector".
- `docs/running/the-run.md`: "neither calls it fresh nor sets it against a resume".
- `skills/code-review/gate-to-pull-request.md`: "is a resume or a fresh spawn as".

#2069 rewrote `agents/proofer.md` step 6 to name `frame/grounding.md`. The resumed proofer's paragraph at `:209-227` still reads against it, since the grounding file is opened only before a finding that disputes a fact.

What matched: the READMEs no longer say every proofer starts cold. A finding round's proofer starts cold and reads the records whole, and a verifying round resumes its proofer, apart from finding 3. The Korean edition says the same, and `test_the_readme_says_a_verifying_round_resumes_its_proofer` pins both. The orchestrator showed it red against `156499e87`'s READMEs (read). The case holds no fact beyond the sentence it pins, and it covers what no other case covers (read).

What matched: rows 2 and 3 of `## Rule changes` state the rules that `docs/forms/the-inspection.md` *The inspection* and `docs/running/the-run.md` *The run* hold (read).

## Nits

| What differs | Location |
|---|---|
| Row 1 of `## Rule changes` reads "The orchestrator reads an agent's segments before it resumes ...". `docs/running/measuring-a-run.md:39-44` has it read the agent's largest turn, the `context` column. The section states the decision as the row's rule intends, so the settle leaves it | `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md` `## Rule changes` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs, carried from round 2 | `hooks/wait-for-spawned-agents.py:120` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1 | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `d43940a62`: `unverified`. The orchestrator's run at the merge, 8036 passed and 28 skipped over four directories, is a claim of the merge row, and this round did not run it | `gaps.md` `## Not verified`, row 2; `frame/plan.md` *Judgments of the run*, the row of `8dbb30dc4` | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git -C <clone> show --cc --format= 8dbb30dc4` | two hunks, one in each README, keeping this work's `agentic cost --segments` line beside #2069's `agentic settle` line. Nothing was resolved by hand |
| `git -C <clone> grep -n -i -E "starts? cold|...|at its start" -- agents skills docs templates README.md CONTRIBUTING.md CLAUDE.md ':!docs/experiments' ':!*.ko.md'` (the full pattern is on finding 1's `evidence:` line) | 185 lines. The ones that state what a proofer or an inspector reads at its start are `README.md:344-346`, which the repair answered, `agents/proofer.md:55` and `:164-165`, which finding 1 names, and `skills/code-review/SKILL.md` *Two stages*, which finding 2 names. The rest are other subjects: blank lines, read-whole parsers and the settle |
