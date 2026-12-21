# Review round 1: 1797839226-a-later-round-resumes-its-agent

```aicd
target: 791010f29 against a35a89a90
```

This round reviewed the range `a35a89a90..791010f29`: the routing and frame commit `a0c3e4775`, the reading row `aeb3a5ccc`, the build `247d84c4d` and `02cbe67e7`, and the phase close `791010f29`. It is the work item's first round, so it carried no fact from an earlier round. The threshold's source, commit `5daa931ff` (`frame/design.md` G2), was carried as a coordinate from the frame and not re-derived. In this record `<scratch>` is this round's scratch directory, and `<root>` is the branch worktree.

## Findings

### 1. A fix pass after the work item's cost reading is posted resumes by one paragraph and spawns fresh by the next

```aicd
severity: should
kind: decision changed
location: `skills/code-review/orchestration.md:65`, `skills/code-review/orchestration.md:90`, `tests/text/test_a_later_round_resumes_its_agent.py:51`
evidence: executed `git -C <root> grep -n -F "An act of any of the three" -- skills tests`, `git -C <root> grep -n -F "A fix pass also takes a fresh spawn" -- skills`; read `skills/code-review/orchestration.md:47-99`, `frame/plan.md` A13
```

Why it matters: `frame/plan.md` A13 is `chosen`: an act after the work item's cost reading has been posted takes a fresh spawn, because the release posts a segment by its file and a slice run in a file the comment already names is posted by nobody (G5). `frame/design.md` S1 and S2 apply this to all three acts, the fix pass among them. The build wrote the case once, as the bullet "An act of any of the three after the work item's cost reading has been posted" at `skills/code-review/orchestration.md:90`. That bullet stands in the paragraph whose lead names only two acts, a verifying round and an inspection after the first, so "the three" has no antecedent of three inside its paragraph. The paragraph that governs the fix pass, at `skills/code-review/orchestration.md:47`, says the pass resumes the implementer while its largest context is below the threshold and "is a fresh `crafter` spawn otherwise". Its next paragraph, at `:65`, adds one more fresh case, a session that no longer exists, and does not name the posting.

An orchestrator that obtains a fix pass after the pull request opens, with the crafter's context below the threshold, so reads two answers. By the fix pass's paragraph it resumes the crafter. By the new bullet it spawns fresh. Where it resumes, the crafter's later slice runs in a file the posted comment already names, and the release posts nothing for it. That is the loss A13 was chosen to prevent. A repair after the pull request opens is the case A13's own failure scenario names, so the window is not rare.

The fix names the fix pass in the bullet and adds the case to the fix pass's own list of fresh spawns. The case at `tests/text/test_a_later_round_resumes_its_agent.py:51` pins the bullet's words and moves with them. `frame/design.md` S2 says "any of the three" after S1 has named the three, so it reads one way and needs no change.

```markdown
<!-- skills/code-review/orchestration.md, the paragraph at :65 -->
A fix pass also takes a fresh spawn where the implementer's session no
longer exists, on a new day or another machine, and where the work item's
cost reading has been posted, by the last case of the paragraph below. The
orchestrator hands it the same records. An orchestrator in a new session
reads the routing from the work item's `routing.md` and asks nothing again
before the spawn.

<!-- the same file, the bullet at :90 -->
- A fix pass, a verifying round or an inspection after the work item's cost
  reading has been posted. The posting names each transcript by its file and the release
```

```python
# tests/text/test_a_later_round_resumes_its_agent.py, in test_the_rule_names_each_fresh_spawn
        "A fix pass, a verifying round or an inspection after the work item's cost reading has been posted",
# and a second assertion on the fix pass's own paragraph:
    fix_pass = flattened(section(read(ORCH), "## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer"))
    assert "and where the work item's cost reading has been posted" in fix_pass
```

```aicd
verdict: fixed 2845a8e9b
answer: By the paragraph of `skills/code-review/orchestration.md` opening **A `should` is deferred unless its fix is small**: the round left no `must`, and the paste-ready fix touches `skills/code-review/orchestration.md` alone outside the tests, a few lines, so it is small by count and the orchestrator fixed it. The fix pass's paragraph and the rule's bullet now give one answer for a fix pass after the cost reading is posted, and the case holds both.
location: `skills/code-review/orchestration.md`, `tests/text/test_a_later_round_resumes_its_agent.py`
```

### 2. Five sentences that start a verifying round still say "spawn" and cite no rule

```aicd
severity: should
kind: decision changed
location: `skills/code-review/gate-to-pull-request.md:379`, `skills/code-review/gate-to-pull-request.md:442`, `skills/code-review/merge-of-the-base.md:50`, `skills/code-review/orchestration.md:301`, `skills/code-review/orchestration.md:653`
evidence: executed `python3 <scratch>/flat_spawns.py` from `<root>`; read `frame/plan.md` A1 and A16, `frame/design.md` G6, `trail/phases/phase-1.md` *What this phase found*
```

Why it matters: `frame/plan.md` A1 is `chosen`, and its verdict cell says "The steps that start a verifying round and an inspector's later run cite it". `frame/design.md` G6 names one place a verifying round starts, and the build cited the rule there, at `skills/code-review/orchestration.md:288`. A16 left the search for other places to the build. The build's search was a list of wordings, and the phase record calls it a sample. It did not reach the wording "spawn a verifying round" or "spawns the verifying round". The scratch script folds each paragraph of the tracked Markdown under `agents`, `skills`, `docs` and `templates` onto one line, so it reads across line breaks, and searches it for "spawn" before a round. It printed these sentences that start a later round and cite no rule:

- `skills/code-review/gate-to-pull-request.md:379`: after a repair that the core's row gives to a round, "spawn a verifying round on its diff". The paragraph cites nothing that reaches the rule.
- `skills/code-review/gate-to-pull-request.md:442`: "spawn the verifying round it owes, as `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* states". It reaches the rule through that section, but its own verb is still "spawn".
- `skills/code-review/merge-of-the-base.md:50`: after a merge of the base, "It spawns a verifying round on the resolution". The rule's paragraph names `merge-of-the-base.md` for the inspector and not for this round.
- `skills/code-review/orchestration.md:301`: in the same paragraph whose first sentence the build changed from "spawns it" to "starts it, as the paragraph ... gives", a later clause still says "where either fails, it spawns the verifying round".
- `skills/code-review/orchestration.md:653`: where HEAD moved during a review, "it spawns the round again on the new HEAD".

The tree uses "spawn" as the opposite of "resume", as the gate's new sentence at `skills/code-review/gate-to-pull-request.md:508` does ("is a resume or a fresh spawn"). An orchestrator at one of these steps, in a file it opens at that step, reads an order to spawn and pays a fresh proofer where the rule has it resume one. That costs tokens and never a wrong tree, which is A1's failure scenario. For the inspector A1 accepted that scenario because every later run of the inspector passes one paragraph that now cites the rule. No such paragraph stands on the path of these rounds. The script also printed three sentences that time a commit "before it spawns" a round: `skills/code-review/orchestration.md:214`, `skills/implement/before-the-preflight.md:110` and `skills/implement/decisions-after-the-frame.md:101`. The fix does not owe these, because `skills/implement/orchestration.md:144` already makes "a resume of one" a commit point. The script's search is a sample under contract rule 12: it finds "spawn" next to a round or a proofer, and a sentence that starts a round in other words escapes it.

```markdown
<!-- skills/code-review/gate-to-pull-request.md:379 -->
Where the core's row gives it to a round it is a fix nobody reviewed: start
a verifying round on its diff, as the paragraph opening **A verifying round
and an inspection** of `skills/code-review/orchestration.md` gives, and once
that round leaves no finding open take

<!-- skills/code-review/gate-to-pull-request.md:442 -->
of a record answers it: start the verifying round it owes, as

<!-- skills/code-review/merge-of-the-base.md:50 -->
of its own for it. It starts a verifying round on the resolution, as the
paragraph opening **A verifying round and an inspection** of
`skills/code-review/orchestration.md` gives, before the broad run or its
stand-in below. The

<!-- skills/code-review/orchestration.md:301 -->
small change* against the pass's diff: where either fails, it starts the
verifying round as above, since a pass the inspector withholds over a clause costs

<!-- skills/code-review/orchestration.md:653 -->
source changed, it starts the round again on the new HEAD, as the paragraph
opening **A verifying round and an inspection after the work item's first
each resume one agent** gives for a round of its kind, whose `target:`
line names that commit.
```

A case in `tests/text/test_a_later_round_resumes_its_agent.py` holds each sentence's citation, as `test_the_steps_that_start_the_acts_cite_the_rule` holds the two the build wrote.

```aicd
verdict: fixed d9190a39d
answer: The five sentences now say start and, where no paragraph that cites the rule stands on their path, cite the paragraph opening A verifying round and an inspection of skills/code-review/orchestration.md (gate-to-pull-request.md at the repair of a record the core gives to a round and at the VERIFYING_ROUND refusal, merge-of-the-base.md at the resolution's round, orchestration.md at the small-change weighing and at HEAD moving during a review), and merge-round.md says start too, since it cites the merge section. The search, a sample under contract rule 12 over a class of wordings, was `python3 <scratch>/f.py` (it folds each paragraph of the tracked Markdown under agents, skills, docs and templates onto one line, leaves out the .ko.md files and docs/experiments, and prints each clause of 140 characters either side of "spawn" that also holds round, proofer, inspector or inspection and no crafter) plus `git grep -n -i -E` over those four directories for "spawn" beside round, proofer or inspector, which printed 84 clauses. Beyond the five it printed: skills/code-review/merge-round.md:5 "The orchestrator spawns such a round as the merge section states", which now says starts; docs/running/the-run.md "It is spawned after the last fixes are committed", which G10 of the frame holds as a statement of when and not of which agent, and stands; docs/forms/the-round-record.md and skills/implement/orchestration.md "before a verifying round's spawn", which time a commit and stand, as the round states of the commit points; the clauses on a first spawn of the inspector, which stand; and the later runs of the inspector, which stand as the spawn sentences they are: gate-to-pull-request.md lines 208, 213, 364, 386, 397, 401 and 405 and merge-of-the-base.md lines 140, 142 and 149 each stand in a paragraph that cites the paragraph opening Every spawn of the inspector follows the preflight, which now says each run after the first is a resume or a fresh spawn as the rule gives, and tests/behaviour/test_the_inspector_inspects.py::TestPreflightBeforeEachSpawn pins that each such paragraph cites it. I tried to say start in each of them and the run printed 9 failed cases, most of them pinning those sentences by their words, so I put them back, since the citation they carry is what reaches the rule. docs/forms/the-inspection.md lines 16 and 245 and the sentence of agents/inspector.md that says the orchestrator spawns an inspector again beside the next run stand; the first two are in the policy root, whose edit needs an operation in the design's Rule changes, and I wrote none. The part the sample did not reach is a sentence that starts a round in other words. The cases are test_each_sentence_that_starts_a_later_round_starts_it_by_the_rule in tests/text/test_a_later_round_resumes_its_agent.py and the pin of tests/behaviour/test_the_inspector_inspects.py::TestDefinition::test_the_orchestration_weighs_the_judged_clauses_before_the_inspection, which now reads starts the verifying round as above. Both were seen red with agentic red --from ee0b46ace over the four changed files, 3 failed and 54 passed, exit 1 there and exit 0 at HEAD.
location: `skills/code-review/gate-to-pull-request.md`, `skills/code-review/merge-of-the-base.md`, `skills/code-review/merge-round.md`, `skills/code-review/orchestration.md`, `tests/text/test_a_later_round_resumes_its_agent.py`, `tests/behaviour/test_the_inspector_inspects.py`
```


### 3. A resumed inspector is told to read again every claim it rests a verdict on, which a fresh one does not

```aicd
severity: should
kind: decision changed
location: `agents/inspector.md:436`
evidence: read `agents/inspector.md:373-439`, `frame/plan.md` A12, `frame/design.md` S5
```

Why it matters: `frame/plan.md` A12 is `chosen`. Its re-run "reads what `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* gives it, resumed or fresh", and its grounds say "a resume changes the cost and not the judgment". That rule has a fresh re-run read the newest block's reasons, the gate's record and the commits since the block. It re-runs "the claims whose coordinates those commits touched" and "opens no other record" (`agents/inspector.md:383-410`). A claim of the earlier audit that no commit touched stands as that block left it.

The build's sentence at `agents/inspector.md:436` opens with S5: the resumed inspector reads what the rule gives, as a fresh one does, and no row of its earlier audit is a result at HEAD. It then adds "each claim you rest a verdict on is read or run again at HEAD", which S5 does not state. A resumed inspector holds the whole earlier audit in its context. Its `cleared` rests on that audit as well as on what came after, so the added clause reads as an order to re-run each claim of the earlier audit, including those no commit touched. A fresh inspector does not re-run them. On that reading, a resumed inspection does more work than a fresh one. `frame/questions.md` Q1 compares a resumed later inspection with a fresh one, and the measurement Done when 2 takes would then compare two different audits. S5's own words keep one reading, so the fix limits the clause to the reads the rule gives.

```markdown
<!-- agents/inspector.md:436 -->
An inspector resumed for a re-run reads what this rule gives, as one spawned
fresh does. What your context holds of the earlier audit tells you where to
look, and no row of it is a result at HEAD: each read and each run this rule
gives is taken again at HEAD, and a claim of the earlier audit that this rule
does not reach stands as it stands for an inspector spawned fresh.
```

The case `test_the_resumed_inspector_takes_its_context_as_a_place_to_look` pins "no row of it is a result at HEAD", which the fix keeps. A further assertion on "stands as it stands for an inspector spawned fresh" holds the limit.

```aicd
verdict: fixed d05c67f9e
answer: The sentence now reads each read and each run this rule gives is taken again at HEAD, and a claim of the earlier audit that this rule does not reach stands as it stands for an inspector spawned fresh, as the finding's paste-ready fix gives it, so a resumed inspector does the audit a fresh one does. The case test_the_resumed_inspector_takes_its_context_as_a_place_to_look in tests/text/test_a_later_round_resumes_its_agent.py pins the new clause and the limit, and was seen red with agentic red --from ee0b46ace over agents/inspector.md and three other files, which failed that case with the old sentence at ee0b46ace.
location: `agents/inspector.md`, `tests/text/test_a_later_round_resumes_its_agent.py`
```


## Confirmations

What matched: what worked before still works, apart from finding 1. The fix pass's paragraph, its threshold of 806,241 tokens, its command and its clause on compaction are unchanged at `skills/code-review/orchestration.md:47-68`. The session route's sentence at `:102-104` now says "The implementer's resume threshold and fresh spawn above do not apply", which is what it meant when the fix pass's was the only resume. Each citation the diff adds resolves: the paragraph opening **A verifying round and an inspection** stands at `skills/code-review/orchestration.md:70`, and the new-design round its first bullet sends to *Orchestrator: the run ends with a verifying round* is named there at `:422` (read).

What matched: the tests protect the sentences the diff adds. Each case in `tests/text/test_a_later_round_resumes_its_agent.py` asserts a substring of the file it reads, so deleting the sentence fails it, and the phase record's `agentic mutate` runs agree (read). The new file covers paragraphs that no other case of the tree pins. `tests/text/test_the_rules_have_one_owner.py:688` holds the fix pass's paragraph and not the new one (read).

What matched: the diff touches no seam of the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. No case at `a35a89a90` held a sentence the diff rewrote (executed, *Probes* row 1), and the diff changes no code.

What matched: the issue's third ask is met for the proofer. `agents/proofer.md:217-235` has a resumed proofer work in the new round's clone, re-read the record of the round before, the issue, the fix diff and the records the range changed, re-run each closed finding's `evidence: executed` line, and reach every verdict again (read).

## Nits

| What differs | Location |
|---|---|
| G6 names one place where a verifying round starts. At `a35a89a90` the tree also started one at `skills/code-review/gate-to-pull-request.md:379` and `:442`, `skills/code-review/merge-of-the-base.md:50` and `skills/code-review/orchestration.md:301` (finding 2) | `frame/design.md` *Grounding* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Done when 2: the cost of each later round and inspection under the rule, against G3 | `gaps.md` `## Not verified`, row 1 | the next milestone's orchestrator, a later act after the release |
| Whether a later inspection costs less resumed than fresh, and whether the fix pass's threshold suits a proofer or an inspector | `frame/questions.md` Q1, `frame/plan.md` A4 | a measurement: the same reading as Done when 2 |
| The full suite beyond `tests/text` and `tests/behaviour`, the repository-wide lint and the typecheck: `unverified`. The memo's label is honest, since its row 2 names the broad run | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `git -C <root> grep -n -F <words> a35a89a90 -- tests evals`, once for each of "The resume threshold and the fresh spawn", "its cost is set by the frame", "bounded is not cheap", "inherited records and the probes", "before it resumes an implementer", "orchestrator spawns it, since", "cost runs close to", "fresh spawn above do not apply" | nothing printed for any of them: no case at the base held a sentence the diff rewrote |
| `python3 <scratch>/flat_spawns.py` from `<root>` | nine paragraphs, the five of finding 2, the three commit points it names, and `skills/code-review/orchestration.md` paragraph 1, the file's description of its reader |
| `bin/test tests/behaviour/test_chain_hooks_hardening.py -q -k overview` at the target | 1 passed: the one failure the phase record reports needed the committed `gaps.md`, which the target holds |
