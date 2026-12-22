# Review round 2: 1797893126-sentences-are-read-against-the-code

```aicd
target: 32c1f5de0, fixes 057aade0c..043a3c96d
```

This verifying round was run by the proofer of round 1, resumed. It read round 1's
closes, the fix diff `057aade0c..043a3c96d` with the code it calls, and the records
the range changed: `frame/design.md` *Scope* item 2 and the new row of `frame/plan.md`
*Judgments of the run* at `4a0340030`, and `changelog.md` at `043a3c96d`. Round 1's
reading of the tree was carried only as coordinates. Each verdict below was reached
again at the target. The fix pass's `agentic mutate` claims in its `answer:` lines
were read as claims. Round 1 finding 1's `evidence: executed` line was run again:
`git show --stat 1647c4add 2ea29b14b` still shows `changelog.md` first in
`2ea29b14b`, a historical fact the fix does not change. Finding 3's line was run
again, and its result is under `## Confirmations`.

## Findings

### 1. The orchestrator's late reads where the last rows are deferred have no home for their account

```aicd
severity: should
kind: frame gap
location: `skills/implement/sentences-against-the-code.md:30-33`, `skills/implement/sentences-against-the-code.md:96-106`, `agentory/threads/1797893126-sentences-are-read-against-the-code/frame/design.md:149`
evidence: read `skills/implement/sentences-against-the-code.md:30-33`, `skills/implement/sentences-against-the-code.md:96-106`, `agentory/threads/1797893126-sentences-are-read-against-the-code/frame/design.md:55-60`, `agentory/threads/1797893126-sentences-are-read-against-the-code/frame/design.md:149`
regression: round-1#2
```

Why it matters: the unit is the paragraph `043a3c96d` added at
`skills/implement/sentences-against-the-code.md:30-33`. Where the last rows are
deferred after the phase before them closed with neither read, the orchestrator
makes the two reads as the builder, before the round or, where no round runs, before
the preflight. The frame's *Scope* item 2, as `4a0340030` rewrote it, says the
orchestrator makes the reads before the round that reads them. The fix made the
reads, and the defect comes from the frame's decision, which names the party and the
moment but not where the reads' account stands.

The paragraph *The account of the search stands where the next party reads it*
(lines 96-106) gives the account two homes. The last phase writes it in
`trail/phases/phase-N.md`, and a fix pass writes it in the account of its read of the
range. The orchestrator's late reads are neither. They are not made in a phase, the
phase before has already closed with its record committed, and no close block or
hand-back carries them. H1 (`frame/design.md:149`) names the round, which reads the
account as a claim, and the inspector, which samples a search claim in it at step 3
of `agents/inspector.md`. In this case both readers find no account to read or to run
again, so the search's sample and the places it leaves standing reach the inspection
with no record. The frame neither decides nor leaves this choice.

The choice the frame leaves open is where the orchestrator writes that account so
that the round and the inspector read it. One option is an addition to the record of
the last phase that closed, under `## What this phase found`. Another is `gaps.md`
`## Not done`, where a fix pass with no close block writes its account. A third is a
row of *Judgments of the run* that cites a commit holding it. Which one the frame
takes is the orchestrator's rewrite, or a framer's where it opens a design choice.

```text
The frame leaves open where the orchestrator's account of the two reads
stands where the last rows of *Phases* are deferred after the phase before
them closed with neither read. H1 names only the last phase's record, and
the new file's paragraph on the account names only that record and a fix
pass's account. The round and the inspector read the account there.
```

```aicd
verdict: fixed a065a9300
answer: the orchestrator's late reads write their account into the `trail/phases/phase-N.md` of the last phase that closed, under the same heading, and write `changelog.md` first where no phase wrote it, which also answers the round's question on who writes the fragment; H1 states it and a case holds both
location: `skills/implement/sentences-against-the-code.md`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: step 6 of `agents/crafter.md:112-121` has the last phase's crafter write `changelog.md` before the two reads and read it as the working tree holds it, and it leaves the fragment's corrections to step 8's commit. `skills/implement/sentences-against-the-code.md:19-23` states the same for every builder, the orchestrator that builds among them. Round 1's search, `git grep -n -e 'before step 7' -e "before the phase's runs" -e 'before its runs' -- agents skills docs templates`, prints the same three places at the target. The statement in `skills/implement/SKILL.md` that the reads come "before its runs" is still true, and the fragment is still committed with the phase's records after the runs, as `skills/implement/SKILL.md` *A phase's records reach the branch in one commit, after the phase's runs* states. The class is covered.

```aicd
confirms: round-1#2
```
What holds: `skills/implement/sentences-against-the-code.md:15-18` takes a row whose Status cell reads `deferred #N` out of "a later row", and step 6 of `agents/crafter.md`, `skills/implement/SKILL.md:447-452`, `docs/running/the-agent-set.md:203-206` and `changelog.md` say the same. Lines 30-33 give the orchestrator the reads where the deferral comes after the phase before closed. So a phase or the orchestrator makes the reads in each case round 1 named. The account of those late reads is finding 1 above.

```aicd
confirms: round-1#3
```
What holds: `skills/implement/fix-pass.md:39-44` now states the repair's rule in the home's words, "changes the words the reason names" and "adds no clause the reason did not name". Finding 3's evidence command, run again at the target, prints the home in `skills/code-review/gate-to-pull-request.md:357`, the policy statement in `docs/running/the-agent-set.md:214`, the citation in `skills/implement/fix-pass.md:40`, and the case's docstring and two pins. No other wording of the rule is printed. The search is a sample.

```aicd
confirms: round-1#4
```
What holds: step 9 of `agents/crafter.md:176-180` takes "what step 6 says of the plan's last phase" out of a fix pass and sends it to the reads over its range in `skills/implement/fix-pass.md` *The narrow set, then the read of the range*. That matches `skills/implement/sentences-against-the-code.md:35-37`, the paragraph on a work item whose last phase closed under an earlier release. Step 9 is the one text that brings step 6 into a fix, so the class is that sentence.

What matched: the seams the fix diff touches. The fix pass rewrote the assertions in `tests/text/test_a_change_reads_its_sentences_against_the_code.py` that held the sentences it changed, and added one for step 9. It claims an `agentic mutate` run on each that came back red. Reading the assertions against the rewritten sentences settles that each pins its sentence's words, so the round ran no break of its own.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Who writes `changelog.md` where the last rows are deferred after the phase before them closed, when that phase did not write it as a last phase. The fix pass names this as outside the change, and the round found that no sentence of the tree answers it, before or after this change | `skills/implement/sentences-against-the-code.md:30-33` | the orchestrator |
| Whether a spawned crafter of a last phase rewrites the stale docstring before its runs and records the account, the rows *Last phase* and *Account* as a crafter acts on them | `agentory/threads/1797893126-sentences-are-read-against-the-code/gaps.md` *Not verified* | the orchestrator, before the preflight |
| Whether this work item's orchestrator takes its step 2 read of `changelog.md` from the branch's text, the row *Fragment* as the orchestrator acts on it | `agentory/threads/1797893126-sentences-are-read-against-the-code/gaps.md` *Not verified* | the orchestrator, before the preflight |

## Probes

| Command | Result |
|---|---|
