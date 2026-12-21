# Review round 1: 1797893126-sentences-are-read-against-the-code

```aicd
target: 057aade0c against origin/release/next
```

This is the first round, so no earlier round's coordinate was carried. The six
mutation claims and the `seen red` claim of `trail/phases/phase-1.md` were read as
claims and not run again; the round ran its own breaks, listed under `## Probes`.
`<clone>` below is a `git clone --no-local` of the branch at the target, made in the
round's scratch directory. Two gaps that change no behaviour are noted here and are no
finding. The docstring of
`tests/text/test_a_moved_rule_leaves_its_definition.py#test_a_phase_closes_without_the_read_of_its_range`
(lines 374-376) says the last phase's two reads stand "in its place", that is in place
of a range read, while the range read stays the fix pass's. Two of the strings
`tests/text/test_a_change_reads_its_sentences_against_the_code.py#test_the_last_phase_reads_both_before_its_runs_and_a_resume_does_too`
asserts on `skills/implement/SKILL.md` are asserted by that case too, though the new
case also covers `agents/crafter.md` and the new file.

## Findings

### 1. The last phase's read of `changelog.md` runs before the fragment is written

```aicd
severity: must
kind: promise not shown
location: `agents/crafter.md:112-117`, `agents/crafter.md:168-169`, `skills/implement/sentences-against-the-code.md:13-21`, `skills/implement/sentences-against-the-code.md:33`, `agentory/threads/1797893126-sentences-are-read-against-the-code/frame/design.md:126`
evidence: executed `git show --stat 1647c4add 2ea29b14b`; read `agents/crafter.md:112-117`, `agents/crafter.md:168-169`, `skills/implement/SKILL.md:582-585`, `skills/implement/sentences-against-the-code.md:13-21`
```

Why it matters: the issue's first change has the crafter read the fragment at its
hand-back after the last phase ("the fragment, docstrings, comments, documents"). The
new file's first section names "each sentence of the work item's `changelog.md`", and
the design's row *Last phase* (`frame/design.md:126`) promises that read before the
phase's runs. Under the order the change ships, nothing reads it then. Step 6 of
`agents/crafter.md` makes the two reads "over the work item's commits before step 7",
and the new file's opening runs them over
`git log --first-parent --no-merges -p <start>..HEAD`. The fragment reaches a commit
only at step 8 (`agents/crafter.md:168-169`), in the one records commit "after the
phase's runs" (`skills/implement/SKILL.md:582-585`), and no step before step 6 has the
crafter write it. This build shows the same thing: the reads' corrections are
`1647c4add`, and `changelog.md` first appears in `2ea29b14b`, after them. So the
crafter's read of the fragment never takes place, in this work item or in any later
one. The orchestrator's read before the inspector's spawn (*Scope* item 4) still reads
the fragment, but the issue asks for both reads, and the frame's grounding drops the
option of the orchestrator's read alone on the grounds that the builder's read covers
`changelog.md` (`frame/grounding.md` *Alternatives dropped*). The frame placed the read
before the runs (`frame/plan.md` A2), and the build followed it.

A search for each statement of when the reads run,
`git grep -n -e 'before step 7' -e "before the phase's runs" -e 'before its runs' -- agents skills docs templates`,
prints `agents/crafter.md:115`, `skills/implement/SKILL.md:449` and
`skills/implement/sentences-against-the-code.md:16`. The search is a sample. The fix
below covers the crafter's step and the new file's opening. `skills/implement/SKILL.md`
is left as it stands, since the orchestrator that builds reads the new file's opening
too.

```markdown
<!-- agents/crafter.md, step 6, from "state. Where the phase" -->
   state. Where the phase you were named for is the plan's last, which is
   the phase of the last row of `frame/plan.md` *Phases*, then write
   `changelog.md` as step 8 commits it, open
   `skills/implement/sentences-against-the-code.md`, and make its two reads
   over the work item's commits and over `changelog.md` as the working tree
   holds it, before step 7. Commit each correction outside the work item's
   directory, and leave the fragment's to the commit of step 8. A spawn
   that resumes that phase before its close makes them too, and a phase
   that a later row follows makes neither.

<!-- skills/implement/sentences-against-the-code.md, the second paragraph,
     after "against the code at HEAD." -->
The builder writes the work item's `changelog.md` before the two reads, and
the first read takes it as the working tree holds it, since the fragment
reaches the branch in the phase's records commit after the runs
(`skills/implement/SKILL.md` *A phase's records reach the branch in one
commit, after the phase's runs*).
```

### 2. A plan whose last row is deferred has no phase that makes the two reads

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/sentences-against-the-code.md:13-21`, `agents/crafter.md:112-117`, `skills/implement/SKILL.md:447-450`, `agentory/threads/1797893126-sentences-are-read-against-the-code/frame/design.md:50-51`
evidence: read `skills/implement/SKILL.md:575-578`, `skills/implement/sentences-against-the-code.md:13-21`, `agents/crafter.md:112-117`
```

Why it matters: the change defines the plan's last phase as "the phase of the last row
of `frame/plan.md` *Phases*", and "a phase that a later row follows makes neither
read". A row of *Phases* stays in the table when the work item hands its phase to an
issue: its Status cell then reads `deferred #N` (`skills/implement/SKILL.md:575-578`).
Where the last row is deferred, the phase that is last built has a later row after it,
so it makes neither read. The new file also says that "a phase that closed with no
such reads owes none afterwards". So no builder makes the reads of the work item's
commits, and only each fix pass's range is read. That is the outcome this issue
exists to stop: a sentence a phase wrote reaches the inspection unread against the
code. Under the owner's rule, no party may read less where its work depends on the
read. The frame's *Scope* item 2 (`frame/design.md:50-51`) gives the same definition,
and the build followed it.

The first sentence of the fix covers a deferral made before the builder's spawn. The
second covers one made after the phase before it closed. Which party makes the reads
in that case is a choice; the orchestrator may send it to a framer.

```markdown
<!-- skills/implement/sentences-against-the-code.md, the second paragraph's
     first sentence, and the same words in `agents/crafter.md` step 6 -->
The plan's last phase is the phase of the last row of `frame/plan.md`
*Phases* whose Status cell does not read `deferred #N`, as the rows stand
when the builder is spawned for it. Where a later row is deferred after
that phase closed, the orchestrator resumes the phase's builder for the two
reads before the first round, or makes them itself where it built the
phase.
```

### 3. The fix pass restates the repair's rule in narrower words than its home

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/fix-pass.md:39-43`, `tests/text/test_a_change_reads_its_sentences_against_the_code.py:189-196`
evidence: executed `git grep -n -e 'adds no clause' -e 'no further clause' -e 'clause the reason' -- agents skills docs templates tests ':!agentory'`
```

Why it matters: the issue asks that a repair "change the words the reason names and
add no clause the reason did not name". The rule's home,
`skills/code-review/gate-to-pull-request.md:356-358`, says that, and so does
`docs/running/the-agent-set.md:210-211`. The sentence the build added to
`skills/implement/fix-pass.md` (a gap it filled, `trail/phases/phase-1.md` *Gaps
filled*) says it in other words: "the edit touches the reason's own words, with no
further clause beside them". The two readings differ. "No further clause" forbids a
clause that the reason itself names, which the home allows. "The reason's own words"
can be read as the words of the reason in `inspection.md`, which no repair edits,
rather than the words of the tree the reason names. The crafter's fix pass reads this
sentence and not the home's, so its repair follows the narrower reading. The same
issue's change thus ends with two sentences of the tree that say different things.
The case pins the variant wording, so it must change with it.

The search above printed the two homes, the variant in `skills/implement/fix-pass.md`,
and the strings in the new test. The fix covers the variant and the test's string.
The search is a sample.

```markdown
<!-- skills/implement/fix-pass.md, *Read the round records first*, its last paragraph -->
Where the pass makes the repair an inspector's `withheld` verdict asks for,
the repair changes the words the reason names and adds no clause the reason
did not name, and every other statement of that fact is corrected as
contract rule 19 states. `skills/code-review/gate-to-pull-request.md`
*Orchestrator: from the preflight to the open pull request* states that of
the repair.
```

```python
    holds(
        said(FIX_PASS),
        (
            "the repair changes the words the reason names and adds no clause the "
            "reason did not name",
        ),
        "`skills/implement/fix-pass.md`",
    )
```

### 4. Step 9 carries step 6's whole-item reads into every fix of the last phase's crafter

```aicd
severity: should
kind: unforeseen defect
location: `agents/crafter.md:112-117`, `agents/crafter.md:171-173`
evidence: read `agents/crafter.md:112-117`, `agents/crafter.md:171-173`, `skills/implement/sentences-against-the-code.md:19-21`, `skills/implement/fix-pass.md:234-237`
```

Why it matters: step 9 says "In every other respect steps 5 and 6 hold for each fix".
Step 6 now holds the clause "Where the phase you were named for is the plan's last
... make its two reads over the work item's commits before step 7". A fix pass resumes
the implementer (`skills/code-review/orchestration.md` *Orchestrator: a phase is a
fresh crafter, and a fix pass resumes the implementer*), and that is usually the last
phase's crafter, which was named for the last phase. Read together, the two steps have
that crafter read every commit of the work item for each fix. The new file says the
opposite: a closed phase "owes none afterwards: each later fix pass makes both reads
over its range" (`skills/implement/sentences-against-the-code.md:19-21`). So does
`skills/implement/fix-pass.md:234-237`. The two texts the crafter follows in a fix
pass give it two scopes. A crafter that takes step 6's spends a read of the whole
work item on each fix, which the first value of `skills/core/SKILL.md` weighs against.

```markdown
<!-- agents/crafter.md, step 9 -->
9. In a fix pass, open `skills/implement/fix-pass.md` and follow it in place
   of three things: the run step 7 names, the phase record that steps 5
   and 8 write, and step 6's two reads of the work item's commits, which a
   fix pass makes over its range as that file's *The narrow set, then the
   read of the range* states. In every other respect steps 5 and 6 hold
   for each fix.
```

## Confirmations

What matched: the issue's second change, the orchestrator's read of the fragment before the inspector's spawn. `skills/implement/orchestration.md:91-96` reads `changelog.md` whole before `agentic pr-body <item> --records`. Reading the fragment against the tree at the target, each of its sentences holds.

What matched: the issue's third change, a repair's words. `skills/code-review/gate-to-pull-request.md:356-361` states the rule for both kinds of repair, in the issue's own words.

What matched: the owner's widening, the search for each removed or changed fact. `skills/implement/sentences-against-the-code.md:44-78` makes it, and `skills/implement/fix-pass.md:271-277` cites it in place of the search that reached a rule alone. The round ran its own sample of searches for the old facts across `tests`, `evals`, `docs/experiments` and `*.py`, the parts the build's account calls unread. It found no sentence that still states an old fact: `tests/skills/test_agentic.py:3906` says a phase makes no read of its range, which still holds.

What matched: what worked before still works. `agentic range` stays a fix pass's, and neither `skills/implement/SKILL.md` nor `agents/crafter.md` names it. The cases that held the old sentence of `skills/implement/SKILL.md` now hold its rewrite, and break 2 under `## Probes` failed them.

What matched: the seams the diff touches. The narrowed assertion of `tests/text/test_a_moved_rule_leaves_its_definition.py` fails when its sentence breaks (break 2). The new sentence of `docs/layout/the-record-layout.md:219-222` is held by no case reading that file (break 1). Its fact is held at its home, where `test_the_account_of_the_search_has_one_form_and_a_home` reads the new file and `skills/implement/SKILL.md` *3. The SDD file set*. That matches how `docs/running/the-agent-set.md` cites the cases of a rule's home.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a spawned crafter of a last phase rewrites the stale docstring before its runs and records the account, the rows *Last phase* and *Account* as a crafter acts on them. Finding 1 predicts that such a run shows the fragment unread | `agentory/threads/1797893126-sentences-are-read-against-the-code/gaps.md` *Not verified* | the orchestrator, before the preflight |
| Whether this work item's orchestrator takes its step 2 read of `changelog.md` from the branch's text, the row *Fragment* as the orchestrator acts on it | `agentory/threads/1797893126-sentences-are-read-against-the-code/gaps.md` *Not verified* | the orchestrator, before the preflight |

## Probes

| Command | Result |
|---|---|
| break 1: the sentence `The record of the plan's last phase holds the account of its search ...` removed from `docs/layout/the-record-layout.md` in `<clone>` through `Edit`, then `bin/test tests/text/test_a_change_reads_its_sentences_against_the_code.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist`, then the sentence restored | exit 0, 99 passed: no case failed |
| break 2: `A phase reads no range file` changed to `A phase reads its range file` in `skills/implement/SKILL.md` in `<clone>` through `Edit`, then `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_change_reads_its_sentences_against_the_code.py -q -p no:xdist`, then the sentence restored | exit 1, 1 failed, 52 passed: `test_a_phase_closes_without_the_read_of_its_range` failed with "the rule lost 'A phase reads no range file'" |
