# Review round 5: 1797839226-a-later-round-resumes-its-agent

```aicd
target: 86e142bf3, fixes 010828bff..86e142bf3
```

This is a verifying round. Its range holds four commits:

- `3c378966f`: round 4's record.
- `938ee85ba`: the orchestrator's rewrite of the *Verified by* cell of row 1 of `frame/plan.md` *Phases*.
- `bc670039e`: the fix pass. It narrows and splits the definition in `docs/running/the-run.md` with its operation and case. It also rewrites the Segments row of `skills/verify/orchestration.md`, a sentence of `changelog.md` and the first cell of `gaps.md` row 1.
- `86e142bf3`: round 4's closes.

The range holds no merge. The proofer of rounds 1 to 4 ran this round, resumed. What its context held served only as coordinates, and each verdict below was reached at `86e142bf3`. In this record `<clone>` is this round's clone at the target.

## Findings

### 1. *Scope* item 8 and the changelog still state the definition of "spawned" before the narrowing

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:62`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/changelog.md:3`
evidence: executed `git -C <clone> show --stat bc670039e`, `grep -o "8\. \*\*Phase 2.*gives;" <clone>/agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md`; read `docs/running/the-run.md:8`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:108-113`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/changelog.md:3`
regression: round-4#1
```

Why it matters: the unit is the statement of the definition in the work item's frame and changelog. The fix of round 4's finding 1 narrowed it in two places. The first is the operation's `to` at `frame/design.md:113`. The second is `docs/running/the-run.md:8`, which now reads "a sentence that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start ...". The same commit, `bc670039e`, changed `frame/design.md` and `changelog.md` and left two statements of the same fact unnarrowed:

- `frame/design.md:62`, *Scope* item 8: the sentence "states that a verifying round, a fix pass or an inspection after the work item's first that a sentence of the plugin calls spawned is started by resume or by a fresh spawn". It reaches every such sentence, `agents/crafter.md:53`'s among them.
- `changelog.md:3`: "`docs/running/the-run.md` says once what "spawned" means in every text of the plugin for a later round, fix pass or inspection: a resume or a fresh spawn, as the rule gives it". The release note copies this sentence for its reader.

The frame's *Scope* item 8 says the definition reaches every sentence. The fix narrowed the operation and the policy root and left that item. So the defect came from a fix that rewrote one of two frame statements of one fact. Two frame statements of one fact that disagree are a finding located in the one the target contradicts, which is *Scope* item 8.

The inspector reads *Scope* against the tree. A reader of *Scope* item 8 would hold `docs/running/the-run.md:8` to the wider definition and read the narrowing as a departure. A reader of the release note would take `agents/crafter.md:53`'s "spawned for rather than resumed into" as covered, which is what round 4's finding 1 removed. *Scope* item 8 is the orchestrator's rewrite in place. The changelog sentence is the builder's.

```markdown
<!-- frame/design.md:62, Scope item 8, its second sentence -->
`docs/running/the-run.md` *The run*, at the sentence of G10, states that a sentence of the plugin that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start the paragraph of *Scope* item 1 gives, a resume or a fresh spawn;

<!-- changelog.md:3, the sentence on the definition -->
`docs/running/the-run.md` says once what "spawned" means for a later round, fix pass or inspection where a sentence neither calls it fresh nor sets it against a resume: a resume or a fresh spawn, as the rule gives it.
```

```aicd
verdict: fixed 156499e87
answer: *Scope* item 8 and `changelog.md` now state the definition as `docs/running/the-run.md` holds it after bc670039e, for a sentence that neither calls the start fresh nor sets it against a resume, in the round's text; both are records, which the inspector reads.
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:62`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/changelog.md:3`
```

## Confirmations

```aicd
confirms: round-4#1
```
What holds: `docs/running/the-run.md:8` is split into its own sentences. It leaves out a sentence that calls the start fresh or sets it against a resume. The operation at `frame/design.md:110-113` holds the same `to`, and its `from` matches the base text through "and a fix pass is followed by none" (read). Round 4's command, run again, printed the same 19 lines (executed, *Probes*). `agents/crafter.md:53` and `:38` now stand outside the definition and mean a fresh spawn, as the rule gives one where the crafter is not resumed. Each other line holds "fresh", names a framer or a phase, or is the definition itself, and none of them says something other than the rule. `tests/text/test_a_later_round_resumes_its_agent.py:173` pins the new clause (read). Finding 1 above is the one place the fix did not reach.

```aicd
confirms: round-4#2
```
What holds: `skills/verify/orchestration.md:352` now takes the count from the rows that `skills/verify/scripts/session_cost.py#resume_cuts` cuts at each coordinator message. It names neither the transcripts nor the completion notices as a source. The cut it names is the one `COORDINATOR_MESSAGE` at `skills/verify/scripts/session_cost.py:1556` marks (read). `tests/text/test_a_later_round_resumes_its_agent.py:188-201` asserts the new clause and the old clause's absence (read). The changelog's sentence on the count now says the meter cuts the transcript into one row per slice (read).

```aicd
confirms: round-4#3
```
What holds: `gaps.md:7` and the *Verified by* cell at `frame/plan.md:35` both read Done when 2 as each slice's minutes and largest context and the transcript's tokens, which its first slice carries, against G3's per-agent figures. That is what `segment_slices` gives (read). The second cell of `gaps.md` row 1 still opens `a later act, phase 1:` and names the next milestone's orchestrator, as the cell does (read).

What matched: the fix diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. Its changes to `tests/text/test_a_later_round_resumes_its_agent.py` re-point two cases to the new words and add one assertion of absence. The fix pass's close names an `agentic red` run for each (read).

What matched: no sentence of the tree that the narrowed definition leaves out now says something other than the rule. The sentences it leaves out are the 19 lines of *Probes* and the 4 that the second command printed. Each such sentence that names a later act's start says "fresh" in one of the rule's own cases, or names a finding round, a framer or a phase, which the rule gives to a fresh spawn (executed, *Probes*). The search is a sample under contract rule 12: such a sentence in other words escapes it.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs, carried from round 2 | `hooks/wait-for-spawned-agents.py:120` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1 | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `86e142bf3`: `unverified` | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git -C <clone> grep -n -i -E "spawned (for|fresh)|spawned rather|rather than resumed|resumes or spawns|resumed or spawned|spawned or resumed|fresh spawn|spawns? (it )?fresh|spawned again" -- agents skills docs templates README.md CONTRIBUTING.md ':!docs/experiments' ':!*.ko.md'` (round 4's finding 1, run again) | 19 lines, as at round 4. Each holds "fresh", sets a spawn against a resume, names a framer, a phase or a history, or is the definition |
| `git -C <clone> grep -n -i -E "calls? (a|the) .{0,60}spawned|means the start|new (proofer|inspector|crafter) (for|per)|(proofer|inspector) is spawned" -- docs skills agents templates` | the definition, and 4 sentences that say the inspector is spawned with no PID or before the record arms. None of them calls the start fresh or sets it against a resume, so the definition reads each as a resume or a fresh spawn, which the rule gives |
