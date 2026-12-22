# Review round 1: 1797915869-independent-reads-take-one-call

```aicd
target: 4ec8d7129 against release/next
```

This is the work item's first round, so no fact is carried from an earlier record. Every verdict below was reached at `4ec8d7129`. In the commands quoted here, `<transcripts>` is the directory Claude Code keeps this repository's sessions in, `<items>` the six work-item names the experiment document lists under *Method*, `<clone>` the round's clone at the target, and `<scratch>` the round's scratch directory.

## Findings

### 1. The experiment document calls 2.5 % the most a command could save, but its runs count only consecutive calls, and its reason for setting the looser count aside covers 52 of that count's 159 calls

```aicd
severity: should
kind: unforeseen defect
location: `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md:33-38`, `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md:49-53`, `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md:141-145`, `docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py:735-744`
evidence: executed `python3 -I <scratch>/probe/test_tmp_split.py <transcripts> <items> --repo <clone>` (a copy of `probe.py` that sorts each call of the looser count by whether its step-named paths had been read earlier in the same stretch of work); executed `git grep -n -F '2.5 %' 4ec8d7129 -- .`; read `docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py:613-660`, `docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py:735-744`
```

Why it matters: `docs/experiments/README.md` says each numbered item of *What it established* is "a fact the reader can act on". The frame's plan keeps the document "so a later issue can weigh the command again without taking the measure twice", so the next reader who weighs the command reads item 4 as an established upper bound. The run-based figure is not an upper bound on what a command printing a step's files would save.

The grounds:

- A run is a sequence of read-only model calls in a row (`probe.py:635-660`). Any call that is not a read ends the run. So a step's file that the agent read for the first time later in the same stretch of work is outside every run. A command called at the step would have printed that file too.
- The looser count is `flush` (`probe.py:735-744`). It takes every call that holds only one step's reads, beyond the first in each stretch. The document sets it aside at `:143-145` because "It counts a later look-up in a file already read". The split probe puts its 159 calls in two groups. 52 calls (7.9 M tokens) re-read a step-named file the stretch had already read. 107 calls (16.2 M tokens) read a step-named file for the first time in that stretch.
- In the three steps of item 4, the first reads alone are 67 calls and 10.55 M tokens, 3.6 % of the 290.1 M summed. Framer step 1 has 27 calls and 3.01 M, proofer step 5 has 30 and 5.54 M, and proofer step 6 has 10 and 2.0 M. Over every step they are 5.6 %. The document gives 2.5 % and 3.6 %.
- How much of this a command saves depends on where the step's text would call it. A file printed earlier is also carried by every call in between. Neither figure is therefore a bound in either direction. The document states one as the bound.

The search `git grep -n -F '2.5 %'` printed the bound at the document's `:34` and `:51`, `changelog.md:3`, `frame/design.md:7`, `frame/plan.md:7` and `:29`, `frame/questions.md:13`, `frame/grounding.md:58` and `:113`, and `trail/phases/phase-1.md:5`. The search is a sample: a statement of the bound in other words escapes it. This finding's fix covers the document and the probe. Finding 2 covers `changelog.md` and the frame's sentences. `frame/questions.md:13` is the question as put to the owner and since answered. `frame/plan.md:29` is a dated judgment. `frame/grounding.md` holds the framer's grounds and `phase-1.md` the build's account. No later step acts on those four, so the fix does not owe them. The measure posted on #2113 states the same bound, and correcting it is outside the tree.

The fix replaces sentences and adds a print. Both reprint the figures above. The `probe.py` part adds a split to the probe and keeps every figure the probe prints now.

```markdown
4. **The runs of reads a step names hold 2.5 % of the context summed in the
   three steps where they gather, and 3.6 % over every step.** The steps that
   made two such calls or more for each agent are proofer step 5, proofer step 6
   and the framer's reads of the implement skill, the templates and the
   writing-style section. Their runs hold 40 calls beyond a run's first and
   7.35 M tokens. All 70 such calls of the reads a step names, the steps with
   fewer among them, hold 10.5 M tokens, 3.6 %. A run counts only calls in a
   row, so these figures do not bound what a command printing a step's files
   would save. Calls beyond a stretch of work's first that read a step-named
   file the stretch had not read before, in a run or not, hold 67 calls and
   10.55 M tokens in those three steps, 3.6 %, and 107 calls and 16.2 M tokens
   over every step, 5.6 %. Whether a command saves such a call depends on where the step's text
   calls it, and a file printed earlier is carried by every call in between.
```

```markdown
The issue's second ask, a command that prints what a step names, is answered as
measured and not built. The owner answered on 2026-12-22 that the work ends at
this measure. The figure put to the owner was 2.5 % of the context summed, held
by the runs of the three steps of item 4, and the owner judged that it does not
outweigh a new command, its cases and four longer step texts. The issue's
*Done when* 2 reads the effect of that command after its release, so with no
command built there is no release to read it after.
```

```markdown
The probe also prints a looser count, which takes every model call that holds
only one step's reads, beyond the first in each stretch of work: 159 calls and
24 M tokens over the reads a step names. Of those, 52 calls and 7.9 M tokens
re-read a step-named file that the stretch had already read. The other 107 calls
and 16.2 M tokens read a step-named file for the first time in the stretch, and
item 4 gives what they hold in its three steps.
```

```python
# probe.py: in main(), beside `stepcalls = collections.defaultdict(list)` (both places it is reset per stretch)
seen = collections.defaultdict(set)     # step -> step-named paths read so far in the stretch
firsts = collections.defaultdict(list)  # step -> (context, read a new path) for each whole call

# in the loop, after `stepcalls[s].append((c["ctx"], isread and len(steps_here) == 1))`
if isread and len(steps_here) == 1:
    named = {
        norm(p)
        for n2, i2, _ in c["tools"]
        for k2, p in targets(n2, i2)
        if k2 == "path" and step_of(party, "x", {"command": p}) == s
    }
    firsts[s].append((c["ctx"], bool(named - seen[s])))  # a call with no such path counts as a re-read
    seen[s] |= named
# at each flush of a stretch: skip the stretch's first such call, then add the rest
# to (party, step) "first reads" or "re-reads" with their context, and print both
# beside the M2 table; reset `seen` and `firsts`.
```

```aicd
verdict: fixed 85ea764cc
answer: Items 2 and 4, the answer paragraph, the looser-count paragraph and the heuristic bullet of the document, and the probe's docstring, state the counted figures as no bound; `probe.py` keeps the figures it printed and adds four columns to the M2 table (first reads and the rest, with their context), pinned by a new case in the test file named on `location:`, whose four mutants (read paths of a non-read command counted, every path new, only step-only calls counted as seen, the stretch's first call not skipped) each turned it red. The paste-ready text and code are changed in one respect: they counted a path as read before only where an earlier call was a step-only one, so a file read in a mixed call was counted "not read before"; the probe counts the reads of every call, which gives 105 calls and 15.8 M tokens (5.4 %) over every step where the finding's split gave 107, 16.2 M and 5.6 %, and leaves the three steps at 67 calls, 10.55 M, 3.6 %. `git grep -n -F '2.5 %'` still prints `changelog.md` and the document's lines 35 and 62, each naming it as what the runs of the three steps hold; `frame/design.md` and `frame/plan.md` line 7 are the orchestrator's (finding 2), `frame/grounding.md`, `frame/plan.md` line 29, `frame/questions.md` Q1 and `trail/phases/phase-1.md` stand as the finding says no later step acts on them; the phase record's sentence that the document and `changelog.md` state the bound with its steps describes the commit the phase closed at, and HEAD states no bound.
location: `tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py`
```

### 2. `changelog.md` and the frame state the 2.5 % bound as what a command could save, so the release note and a later weighing read it as established

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797915869-independent-reads-take-one-call/changelog.md:3`, `agentory/threads/1797915869-independent-reads-take-one-call/frame/design.md:7`, `agentory/threads/1797915869-independent-reads-take-one-call/frame/plan.md:7`
evidence: executed `git grep -n -F '2.5 %' 4ec8d7129 -- .`; executed `python3 -I <scratch>/probe/test_tmp_split.py <transcripts> <items> --repo <clone>`
```

Why it matters: `changelog.md` goes into the release note. Its sentence "could save at most 2.5 % of the context summed, so none was built" tells a person reading that note a bound the measure does not establish (finding 1). `frame/design.md` *Scope* opens with "could save at most 2.5 % ... and 3.6 % over every read a step names". The `chosen` row of `frame/plan.md` *Alternatives considered* says "the saving is at most 2.5 % ... and 3.6 %". Each states what the work concludes. The plan's row names the later issue that "can weigh the command again" as the reader. That reader would weigh the command against a bound that the first reads of finding 1 exceed. The search and what it printed are finding 1's.

```markdown
changelog.md, the sentence after the document's name:
`docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` gives the figures by party and by step, and its probe reprints them from a project's subagent transcripts while those transcripts exist. The runs of reads a step names hold 2.5 % of the context summed in the steps where they gather. Counted in a run or not, the calls that read those steps' files for the first time in a stretch of work hold 3.6 %. The owner judged a command not worth building on the first figure.

frame/design.md *Scope*, the opening paragraph's colon clause:
the runs of reads a step names hold 2.5 % of the context summed in the three steps that the four step texts would have named, and 3.6 % over every read a step names (`frame/grounding.md` *Facts* M3); counted in a run or not, the calls that read those steps' files for the first time in a stretch of work hold 3.6 % in the three steps and 5.6 % over every step (`docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` item 4). The owner judged the first figure not worth a new command, its cases and four longer step texts.

frame/plan.md *Alternatives considered*, the first `chosen` cell, from "since":
since the runs of reads a step names hold 2.5 % of the context summed in the three steps that the four step texts would have named, and 3.6 % over every read a step names (`frame/grounding.md` *Facts* M3), and the document keeps the figures, the first reads of each step's files and the method, so a later issue can weigh the command again without taking the measure twice
```

```aicd
verdict: fixed 85ea764cc
answer: `changelog.md` says what the runs of the three steps hold and what the first reads there hold (3.6 %), and that the owner judged on the first figure; unlike the paste-ready sentence it says those first reads are the calls after a step's first in a stretch, since the stretch's first call is not saved. `frame/design.md` and `frame/plan.md` line 7 were rewritten by the orchestrator in 4ec8d7129 and 5e6e13d9e; their "5.6 % over every step" is 5.4 % at HEAD (see finding 1's answer), which the hand-back names for the orchestrator. `git grep -n -F '2.5 %'` prints the places finding 1's answer lists.
```

## Confirmations

What matched: the issue's *Done when* 1 holds. The measure of Asked 1 stands in a comment on #2113, with a later comment that corrects its headline (`gh issue view 2113 --comments`, executed). The probe in the tree reprints every figure of the document's tables: `python3 -I docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py <transcripts> <items>`, executed in `<clone>`, exit 0. It matched 25 agents and printed 1797 model calls, 2259 tool calls, 290.1 M tokens, a first-call median of 30799, 247 calls beyond a run's first, each by-step row, the looser count of 159 calls and 24.1 M tokens, and the source counts of *Where the name of a read came from*. Asked 2 and *Done when* 2 are not built. The issue thread alone does not settle that, and the owner's answer to Q1 of `frame/questions.md` ends the work there.

What matched: what worked before still works. The diff adds 11 files and changes none (`git diff --stat 23f3c6bc7..4ec8d7129`, executed), and the probe is reached only from its own command line and its test.

What matched: the tests protect the change. Read at `tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py`, the fixture's three calls from four lines pin the count by `message.id`. The third read, whose path stood nowhere, pins that a run takes only names already in the context. The two refusals, the exit on no match, the regex over the source and the section order of `docs/experiments/README.md` each have their own case. The build's six mutants and its renamed-heading mutant (`trail/phases/phase-1.md`) each break a guard one of these cases names.

What matched: the diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It adds files and wires no unit out of a module, and it removes or narrows no case, so the round ran no break.

Two gaps of the cases hold no fact the frame states, and neither is a finding. `norm` at `probe.py:190-202` cuts a checkout's path only under a directory named `AgenticSeal` or `AgenticSeal-worktrees`. Transcripts recorded elsewhere keep absolute paths, and that changes which reads count as known. S13 promises no absolute path and does not reach this. The document's table *Where the name of a read came from* leaves out 4 of the proofer's tool calls in tree runs that the probe sorts as `no path or word`.

## Nits

| What differs | Location |
|---|---|
| The bullets above the table point to `frame/plan.md` rows on the four step texts, on a generic command and on a module of its own, and to a `## Removes` premise, none of which the frame holds since `b24a1b1c3` | `agentory/threads/1797915869-independent-reads-take-one-call/frame/questions.md:6-8` |
| Q1's options name *Scope* items 1 to 5 and phases of the first frame, where the frame now holds one *Scope* item and one phase | `agentory/threads/1797915869-independent-reads-take-one-call/frame/questions.md:13` |
| The judgment of the frame reading names *Scope* item 3 and phase 2, which the frame no longer holds | `agentory/threads/1797915869-independent-reads-take-one-call/frame/plan.md:29` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The facts that item 6 of the document took without the probe: the records' sizes of 14 KB to 69 KB, the 45.5 KB output the harness saved, and the proofers' two to four `cat` calls. The same holds for the sentence that the crafters ran on another model. The six items' records are gone from the base tree, and the round did not take these again | `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md:42-47`, `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md:104` | the orchestrator |
| Whether the owner's answer to Q1 stands on the figures of finding 1: Q1 put 2.5 % to the owner, and first reads outside the runs hold 3.6 % in the same three steps | `agentory/threads/1797915869-independent-reads-take-one-call/frame/questions.md:13` | the orchestrator, with the owner |
| The owner's answer that the work ends at the measure stands in `frame/questions.md` and the document, and on no comment of #2113, whose last word on Q1 is that the run builds the command unless the owner answers otherwise | #2113 | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at HEAD, labelled `unverified` in `gaps.md` row 1, and the new test file on Windows, in row 2. Both labels are honest | `agentory/threads/1797915869-independent-reads-take-one-call/gaps.md` | the broad run; the pull request checks |

## Probes

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py <transcripts> <items>` in `<clone>` | exit 0; 25 agents matched; every figure of the document's tables printed as the document states them |
| `python3 -I <scratch>/probe/test_tmp_split.py <transcripts> <items> --repo <clone>`, a copy of `probe.py` that sorts each call of the looser count by whether its step-named paths were read earlier in the stretch, a call with none counted as a re-read | exit 0; of 159 calls, 107 first reads (16.17 M tokens) and 52 re-reads; first reads in framer step 1: 27 (3.01 M), proofer step 5: 30 (5.54 M), proofer step 6: 10 (2.0 M) |
