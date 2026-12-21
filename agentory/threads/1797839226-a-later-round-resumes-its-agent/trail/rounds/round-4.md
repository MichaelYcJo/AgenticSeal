# Review round 4: 1797839226-a-later-round-resumes-its-agent

```aicd
target: 010828bff against f933846e9
```

This is the first finding round that reviews phase 2, the design change the owner approved after round 3's chain stop. Its range is `f933846e9..010828bff` and holds four commits:

- `66e83ac4a` and `b0ef2d6d0`: round 3's record and its closes, `deferred #2082` into phase 2. Those findings stand deferred there and are not written up again.
- `e0511b6b2`: the frame's phase 2, which adds *Scope* item 8, row 2 of *Phases*, the operation on `docs/running/the-run.md`, the rewrites of G10 and *Scope* item 1, and the stop and restart rows of *Judgments of the run*.
- `6d3c78a98` and `010828bff`: the build of phase 2 and its record.

The range holds no merge.

The proofer of rounds 1 to 3 ran this round, resumed. The rule this work writes has a fresh proofer run the first round that reviews a new design (`skills/code-review/orchestration.md:86`). This round therefore ran otherwise than the rule it reviews. What its context held served only as coordinates, and each verdict below was reached at `010828bff`. The paste-ready fix of round 3's finding 1, which this proofer wrote, is the text finding 1 below reads. The round holds that text to the same standard as any other. In this record `<scratch>` is this round's scratch directory and `<clone>` is its clone at the target.

## Findings

### 1. The policy root's definition of "spawned" also reaches the sentences that set a spawn against a resume

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:110-113`, `docs/running/the-run.md:8`, `agents/crafter.md:53-54`, `tests/text/test_a_later_round_resumes_its_agent.py:173`
evidence: executed `git -C <clone> grep -n -i -E "spawned (for|fresh)|spawned rather|rather than resumed|resumes or spawns|resumed or spawned|spawned or resumed|fresh spawn|spawns? (it )?fresh|spawned again" -- agents skills docs templates README.md CONTRIBUTING.md ':!docs/experiments' ':!*.ko.md'`; read `docs/running/the-run.md:8`, `agents/crafter.md:50-56`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:45`
```

Why it matters: the operation's `to`, which the build wrote into `docs/running/the-run.md:8`, says that "here and in every other text of the plugin" a verifying round, a fix pass or an inspection after the first "that a sentence calls spawned is started by resume or by a fresh spawn". Its reach is every sentence that calls one of those acts spawned. That includes the sentences that use "spawned" for exactly the case a resume is not.

`agents/crafter.md:53-54` opens the crafter's order of work with "In a phase spawn, and in a fix pass you were spawned for rather than resumed into, open these parts of `skills/implement/SKILL.md`". Read under the definition, "a fix pass you were spawned for" is a fix pass started by resume or by a fresh spawn, and "rather than resumed into" contradicts it. Each reading gives a different act. By the sentence's own words, a resumed crafter opens nothing, as G12 of `frame/design.md` says it should. By the policy root's definition, which outranks the definition the crafter reads, a resumed crafter is also "spawned for" its fix pass and opens the parts again. That is the reading the resume was meant to save.

Other sentences say "fresh" with it: `skills/code-review/orchestration.md:62`, `:65`, `:84`, `:96` and `:232-233`, `skills/code-review/gate-to-pull-request.md:510`, and `agents/inspector.md:438` and `:442`. The definition reaches them too and makes "a fresh spawn" mean "a resume or a fresh spawn, whichever the rule gives". A reader can still recover their meaning from the word "fresh". `agents/crafter.md:53` holds no such word.

The owner's correction in row 4 of *Judgments of the run* has the change end with no two sentences that disagree. G10 sends the definition to the policy root, and `frame/design.md` `## Rule changes` holds its `to`. That `to` is a record the build acted on, and the build wrote it as given. The command printed the sentences above and no other sentence that sets a spawn of a later act against a resume. The search is a sample under contract rule 12: such a sentence in other words escapes it.

The fix narrows the definition to the sentences that neither call the start fresh nor set it against a resume. It also splits the sentence it stands in, which now runs three clauses on "and". The `from` grows to the clause that follows, so that the operation still reads against the base. The case at `:173` moves with the text.

```markdown
<!-- frame/design.md ## Rule changes, the operation on docs/running/the-run.md, rewritten in place; the build writes its `to` -->
- change
  file: docs/running/the-run.md
  section: The run
  from: It is spawned after the last fixes are committed, and a fix pass is followed by none
  to: It is spawned after the last fixes are committed. Here and in every other text of the plugin, a sentence that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start that `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gives it, a resume or a fresh spawn. A fix pass is followed by none
```

```python
# tests/text/test_a_later_round_resumes_its_agent.py:173, in test_the_word_spawn_of_another_text_means_the_rule
        "and neither calls it fresh nor sets it against a resume, means the start that `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gives it"
```

```aicd
verdict: fixed bc670039e
answer: The operation's `to` in `frame/design.md` `## Rule changes` and `docs/running/the-run.md:8` now say that a sentence which calls a later act spawned, and neither calls it fresh nor sets it against a resume, means the start `skills/code-review/orchestration.md` gives. The sentence is split in two and the `from` grows to "and a fix pass is followed by none". `tests/text/test_a_later_round_resumes_its_agent.py` reads the new clause; `agentic red --from 938ee85ba` showed it red against the old text. Search for other sentences defining what spawned means for a later act: `git grep -n -i -E "calls? (a|the) .{0,60}spawned|means the start|spawned (for|rather)|rather than resumed" -- docs skills agents templates` printed `agents/crafter.md:53` (a spawn set against a resume, now outside the definition), `agents/framer.md:243` and `skills/implement/fold-and-reframe.md:56` (a framer's fold, not a later act), `docs/method/aicd.md:22`, `docs/running/measuring-a-run.md:3`, `skills/code-review/orchestration.md:270` and the definition itself; none says something other than the definition. It is a sample over an unbounded domain of wordings.
```

### 2. The Segments row says a slice is one per completion notice, and the meter cuts a slice at each coordinator message

```aicd
severity: should
kind: unforeseen defect
location: `skills/verify/orchestration.md:352`
evidence: read `skills/verify/scripts/session_cost.py:1556-1600`, `skills/verify/scripts/session_cost.py:1665-1700`, `skills/verify/orchestration.md:333-352`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md` *Scope* item 8
```

Why it matters: phase 2's row reads "the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript, which is one per completion notice". *Scope* item 8 states the first half and not the clause "which is one per completion notice". That clause is the build's, and it is judged here as code.

`resume_cuts` (`skills/verify/scripts/session_cost.py:1559`) cuts a transcript at each user row that opens with `COORDINATOR_MESSAGE`, "The coordinator sent a message while you were working:" (`:1556`). `segment_slices` (`:1665`) makes one row per window that holds a call. A completion notice comes when the agent hands back. A coordinator message that reaches an agent while it still works makes a second slice and no second notice. The harness's own words for the message, "while you were working", describe that case.

A reader who checks the count against the notices, as the clause invites, finds one row too many, and the table compares this run with the last one by that count (`skills/verify/orchestration.md:333-335`). The count the row takes from the rows is right. The clause that explains it states a false equality. No case pins the clause.

```markdown
<!-- skills/verify/orchestration.md:352 -->
| Segments: count, minutes and tokens per kind | the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript, which `skills/verify/scripts/session_cost.py#resume_cuts` cuts at each coordinator message; never a count of the subagent transcripts, which counts a resumed agent once, and never a count of the completion notices, which a message sent to a running agent does not add to |
```

```aicd
verdict: fixed bc670039e
answer: The row of `skills/verify/orchestration.md` now says a slice is cut by `session_cost.py#resume_cuts` at each coordinator message, and that a count of the completion notices is no source either. The case `test_the_segments_row_counts_the_rows_of_the_cost_command` asserts the new clause and the old clause's absence, red against the old text by `agentic red`. Search for any sentence equating slices with notices: `git grep -n -i -E "hands? back once|once per resume|per (completion )?notice|one per (resume|hand-?back)|a slice (is|per)|completion notice" -- docs skills agents templates README.md` and the work item's changelog, gaps and frame printed `docs/running/the-run.md:211` (a notice of an agent's end, no count), the row itself, and the changelog fragment, which said a resumed agent "hands back once per resume"; that sentence now says the meter cuts the transcript into one row per slice.
```

### 3. Done when 2's reading asks for each later round's cost, and the meter carries a resumed agent's tokens on its first slice

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/gaps.md:7`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/plan.md:35`
evidence: read `skills/verify/scripts/session_cost.py:1665-1690`, `tests/skills/test_session_cost.py:4086-4095`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md` G3
```

Why it matters: the open row of `gaps.md` `## Not verified` reads "Done when 2: the cost of each later round and inspection under the rule, read from each agent's transcript with agentic cost --segments against the figures of frame/design.md G3". The *Verified by* cell of row 1 of *Phases* (`frame/plan.md:35`) names the same act. The next milestone's orchestrator takes it.

Under this work's rule, a verifying round and a later inspection are later slices of a resumed agent's transcript. `segment_slices` keeps a file's tokens on its first slice and prints a dash on each later one. `tests/skills/test_session_cost.py:4086-4095` pins this: `rows[1]["tokens"] is None`. So `--segments` gives no token figure for any later round or inspection. It gives the whole file's tokens on the row of the agent's first slice, which for a proofer is the finding round. A reader who acts on the row as written reads the finding round's cost as the cost of every round that agent ran, and each verifying round's cost as nothing. The comparison with G3 would then credit resumed rounds with a saving the reading did not show. G3 itself states a resumed agent's figure "for rounds 2 to 4 together", which is what the meter can give.

```markdown
<!-- gaps.md:7, the first cell -->
| Done when 2: the cost of the later rounds and inspections under the rule, read with agentic cost --segments on each resumed agent's transcript: each slice's minutes and largest context, and the transcript's tokens, which its first slice carries for every slice, against the per-agent figures of frame/design.md G3 |

<!-- frame/plan.md:35, in the Verified by cell of row 1 -->
The act is the reading of the later rounds' and inspections' cost in the next milestone's runs, from each resumed agent's transcript with `agentic cost --segments`: each slice's minutes and largest context, and the transcript's tokens, which its first slice carries, against the per-agent figures of `frame/design.md` G3.
```

```aicd
verdict: fixed bc670039e
answer: The first cell of `gaps.md` row 1 is rewritten as the round gives it: the later rounds' and inspections' cost, read with `agentic cost --segments` on each resumed agent's transcript, each slice's minutes and largest context, and the transcript's tokens, which its first slice carries for every slice, against the per-agent figures of G3. The Verified by cell of `frame/plan.md` row 1 was rewritten the same way by the orchestrator at 938ee85ba. `git grep -n -E "cost of each later round" -- agentory/threads/1797839226-a-later-round-resumes-its-agent` after the fix prints only the round records.
```

## Confirmations

What matched: the change does what *Scope* item 8 and round 3's deferred findings ask, apart from findings 1 and 2. The definition now stands in the policy root at `docs/running/the-run.md:8`, by the operation at `frame/design.md:110-113`. The skill's sentence at `skills/code-review/orchestration.md:100-101` cites it and no longer states it, so the fact stands in one place. The policy-root sentences round 3 named, `docs/forms/the-round-record.md:125`, `docs/running/the-broad-gate.md:224` and `docs/running/what-a-script-gates.md:122`, are glossed by a document of their own rank. The Segments row no longer allows the count of transcripts (read).

What matched: the tests protect the sentences phase 2 changed. `test_the_word_spawn_of_another_text_means_the_rule` and `test_the_segments_row_counts_the_rows_of_the_cost_command` assert the new substrings and the old ones' absence. The phase record's `agentic mutate` runs put each sentence back and saw the cases fail (read). The diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. `git -C <clone> grep -n -F f933846e9` over `tests` and `evals`, for "the agent completion notices, or the subagent transcripts", "gives one row per agent a run spawned" and two phrases of the skill's old definition, printed only `tests/text/test_a_later_round_resumes_its_agent.py:168`, the case the phase rewrote (executed).

What matched: the README rows agree with the meter. `README.md:542` and `README.ko.md:531` now give `agentic cost --segments` one row per segment and one per slice of a resumed transcript, as the usage text of `skills/verify/scripts/session_cost.py:24-26` gives it (read). No other sentence the phase's searches or this round's printed counts segments from the transcripts (executed).

## Nits

| What differs | Location |
|---|---|
| Row 2 of *Phases* names no run on the real path in its *Verified by* cell. It names the narrow suites and the seen-red cases, which for a promise a file states are the run, as row 1's cell says of itself | `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/plan.md:36` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| This round ran in a resumed proofer, where the rule this work writes gives the first round that reviews a new design to a fresh one (`skills/code-review/orchestration.md:86`). The installed release holds no such rule, so the run broke no rule in force. Whether this round's reading counts as a fresh round's for the chain's restart row is the orchestrator's | `frame/plan.md` *Judgments of the run*, the row that starts the count again at `round-4` | the orchestrator |
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs, carried from round 2 | `hooks/wait-for-spawned-agents.py:120` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1 | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `010828bff`: `unverified` | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git -C <clone> grep -n -i -E "spawned (for|fresh)|spawned rather|rather than resumed|resumes or spawns|resumed or spawned|spawned or resumed|fresh spawn|spawns? (it )?fresh|spawned again" -- agents skills docs templates README.md CONTRIBUTING.md ':!docs/experiments' ':!*.ko.md'` | 19 lines. `agents/crafter.md:53` sets "spawned for" against "resumed into" with no word "fresh". The others hold "fresh", are a framer's or a phase's, or are the definition itself |
| `git -C <clone> grep -n -F` at `f933846e9` over `tests` and `evals` for the three old wordings phase 2 replaced | only `tests/text/test_a_later_round_resumes_its_agent.py`, which the phase rewrote |
