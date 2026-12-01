# Review round 2: 1796161679-a-re-cleared-work-item-says-so

```iadd
target: 731e2e621, fixes b576bf9a3..731e2e621
```

This is the verifying round after round 1's fix pass. The range `b576bf9a3..731e2e621` holds the round 1 record (`e86f80885`), the framer's fold of the branch condition with the orchestrator's routing row (`ae8e07532`, `6da27bf10`), the fix pass (`6e4b9c855`, `f391e1fbf`) and the close block (`731e2e621`). The range holds no merge of the base: `git log --merges b576bf9a3..731e2e621` printed nothing. The code the round reviewed is the range's diff of `skills/verify/scripts/stamp.py` and `tests/skills/test_stamp.py`. The records it read are the range's diff of `frame/design.md`, `frame/plan.md`, `changelog.md` and `trail/phases/phase-2.md`, and the records a later step acts on, read whole at the target. The round worked in a `git clone --no-local` of the branch worktree under its scratch directory.

Carried from round 1 and not re-established: where `queue_for_written_inspection`, `stamped_head`, `_queue_note` and the `Stop` drawing stand, and H2, the two module-placement `chosen` rows and *Scope* item 6 as round 1 read them. The fix range does not touch the drawing units or `skills/code-review/gate-to-pull-request.md`. Re-established at the target: every verdict below, the narrow cases, and that `agentory/config.json` has no `File length` key and the tree holds no `agentory/parity.json`.

## Findings

### 1. The fold of round 1's branch condition leaves three frame rows and one policy sentence saying a re-clear off the branch queues a note or records a refusal

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/plan.md:16`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md:42`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md:49`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md:60-71`
evidence: executed `git grep -n -i "note" 731e2e621 -- agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/plan.md`, `git grep -n -i -e "a note without a disc at the next" -e "with B not equal to the stamped head" -e "it queues a note for C" -e "One writer leaves it" 731e2e621 -- docs skills agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame agentory/threads/1796161679-a-re-cleared-work-item-says-so/changelog.md`; read `docs/checks/the-stamp.md:63-73`, `skills/verify/scripts/stamp.py:1350-1363`, `skills/verify/scripts/stamp.py:1534-1549`, `tests/skills/test_stamp.py:1935-1953`
regression: round-1#1
```

Why it matters: round 1's finding named *Scope* item 3 and the first `## Rule changes` `to:` as the frame sentences that never weighed the branch. The framer's fold rewrote those two, H1, and added S13. The fix then built the condition: where the clone holds the named branch and the branch does not hold the newest audited commit, `queue_for_written_inspection` queues no note and records no refusal (`skills/verify/scripts/stamp.py:1534-1549`, `_off_branch` at `:1350-1363`). The case at `tests/skills/test_stamp.py:1935-1953` pins both. The fold reached only the sentences round 1 listed. Other statements of the old fact stand in the frame, and one policy sentence that the settle leaves in place now disagrees with the decision. The `git grep` above printed each one:

- The first `chosen` row of `frame/plan.md` *Alternatives considered* (`:16`) decides "a note without a disc at the next `Stop` where the newest head is another commit". A fixed decision is held word for word. The build now queues no note where that commit is off the branch, so the inspector, holding the build to this row, reads a departure that *Scope* item 3 says is decided.
- S4 (`frame/design.md:42`) promises a note block "Given S1 to S3 with B not equal to the stamped head". S12 (`:49`) promises "it queues a note for C" with no word on the branch. A round or the inspector reads each acceptance row as a promise the code keeps. For an off-branch B or C the code queues none, as S13 says, so the rows contradict each other.
- `docs/checks/the-stamp.md:70-72`, in the paragraph *A `cleared` refused because its audited commit is not on the branch leaves a refusal record*, names the one writer of a refusal record: "`agentic stamp --inspection`, in either mode, where the `Branch` row's branch stands and does not hold the audited commit". *Scope* item 3 decides that a stamped work item re-cleared off the branch writes no refusal record, and the S13 case asserts it. Neither `## Rule changes` item reaches this sentence (`frame/design.md:60-71`). After the settle, the policy, which outranks the code, still says this path records a refusal. A later change held to the policy would add a refusal record here and break S13's case. Writing none is harmless: `stamped_head` reads the values file, then the earliest earlier block, so an off-branch block after the stamp is never the one counted. That makes the policy sentence, not the code, the one to amend.

The first `to:` (`frame/design.md:66`) also reads two ways after the fold. Its clause "which the `Stop` hook draws with no disc" now follows "the line says so", so a reader can take the hook to draw the line. The rewrite below splits it.

The defect came from the fold. Round 1's own list of the statements its fix reached named only *Scope* item 3 and the first `to:`. The searches above are a sample under contract rules 12 and 19: a statement of the note's condition in other words escapes them. The fix pass owes no code. These lines are the framer's, and its fold writes them in its own words first; the text below is what the round would accept.

```markdown
<!-- frame/plan.md, the first row of *Alternatives considered*, the Approach cell -->
A line from `--inspection` on the three stamped paths, and a note without a disc at the next `Stop` where the newest head is another commit that the work item's branch holds, or where no branch can be asked (Scope items 1 to 3)

<!-- frame/design.md, S4, the Given clause -->
Given S1 to S3 with B not equal to the stamped head, and B a commit the named branch holds or no branch the clone can ask, when the next `Stop` ...

<!-- frame/design.md, S12, the Given and Then clauses -->
Given a stamp at A and a note at B in the values directory, when a third `cleared` at C, a commit the branch holds, is run through the command, then its line names A, not B, and it queues a note for C

<!-- frame/design.md, ## Rule changes: the first item's to:, rewritten -->
  to: `withheld` and `undecided` queue nothing. Where the newest block reads `cleared` and a stamp for the work item is counted already, by a values file, an earlier block or the history, `--inspection` prints one line saying the work item is stamped and at which head, the head of the stamp a person saw. Where the newest block's audited commit is another commit that the work item's branch holds, or the clone holds no such branch to ask, it queues one note, once for that commit, which the `Stop` hook draws with no disc at the next turn's end, naming the work item, the stamped head and that commit. Where the branch stands and does not hold that commit, it queues no note and records no refusal, and the line says so. The stamp stays the work item's one disc.

<!-- frame/design.md, ## Rule changes: a third item -->
- change
  file: docs/checks/the-stamp.md
  section: The stamp
  from: `agentic stamp --inspection`, in either mode, where the `Branch` row's branch stands and does not hold the audited commit.
  to: `agentic stamp --inspection`, in either mode, where no stamp for the work item is counted already and the `Branch` row's branch stands and does not hold the audited commit. A work item whose stamp is counted already records none: its line says the branch does not hold that commit, and no note is queued.
```

```iadd
verdict: fixed 875f911e1
answer: Read the fold `875f911e1` against the finding's four statements and its rewrite. The first `chosen` row of `frame/plan.md` *Alternatives considered* now says the note waits where the newest head is a commit the work item's branch holds, or that no branch can be asked about. S4 and S12 carry the same condition in their Given clauses. The first `## Rule changes` `to:` splits the sentence so the `Stop` hook no longer reads as drawing the line, and says that where the branch stands and does not hold the commit no note is queued and no refusal is recorded. A third item amends `docs/checks/the-stamp.md` *The stamp* so the refusal-record writer is the path where no stamp is counted already, and a stamped work item records none. The fold also adds a row to *Judgments of the run* for the routing. No code is owed, as the finding says; the code at the target already keeps this condition (`_off_branch`, S13). Read, not executed.
```

### 2. The line for a re-clear off the branch tells the reader a new inspection at the branch's head leaves a note, which it does not where that head is the stamped head or holds a note already

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/stamp.py:1018-1021`, `tests/skills/test_stamp.py:1465-1472`
evidence: executed `python3 test_tmp_realpath.py` (the probe below), `git grep -n -F "leaves one" 731e2e621 -- skills tests docs agents agentory/threads/1796161679-a-re-cleared-work-item-says-so`; read `skills/verify/scripts/stamp.py:1017-1025`, `skills/verify/scripts/stamp.py:1345-1346`, `skills/verify/scripts/stamp.py:1384-1385`, `skills/verify/scripts/stamp.py:1534-1549`
regression: round-1#1
```

Why it matters: the unit is `NOTE_OFF_BRANCH`, which fix commit `6e4b9c855` added. It ends "a new inspection at the head of {branch} leaves one". H1 asks the tail to say only that no note was queued because the branch does not hold the commit, and leaves the rest of the text to the build. The build added a promise that the code does not keep in two cases:

- The branch's head is a commit a note is queued for already. `_queue_note` then returns `NOTE_BEFORE` and writes nothing (`:1384-1385`).
- The branch's head is the stamped head. `said_stamped` then returns `STAMPED_SAME` (`:1345-1346`), and `queue_for_written_inspection` asks for no note (`:1536`).

The probe showed the first case on the real path. After a stamp at `731e2e62` and a note at the branch's head `b3ad25d1`, a `cleared` at a commit the branch does not hold printed "no note was queued, since fix/1692-a-re-cleared-work-item-shows-no-stamp does not hold that commit; a new inspection at the head of fix/1692-a-re-cleared-work-item-shows-no-stamp leaves one". An inspection at `b3ad25d1` prints "the note for that commit is queued already". The inspector carries the line as printed, and the orchestrator quotes it to the person as it stands (`skills/code-review/gate-to-pull-request.md`). A person who acts on it asks for another inspection, the costliest step after a question to a person, and gets no note.

The wording came from round 1's paste-ready snippet, which offered it as an example, and the build took it as given. The `git grep` above printed `skills/verify/scripts/stamp.py:1020` and `tests/skills/test_stamp.py:1471`. It also printed round 1's snippet and its close block's quote, which stay, and lines in other files where "leaves one" means something else. The search is a sample under contract rules 12 and 19. Neither `changelog.md` nor S13 states the promise, so neither changes.

```python
# skills/verify/scripts/stamp.py, in place of NOTE_OFF_BRANCH at :1018-1021
NOTE_OFF_BRANCH = "; no note was queued, since {branch} does not hold that commit"

# tests/skills/test_stamp.py, stamped_off_branch at :1465-1472
def stamped_off_branch(head, target):
    """The line where the branch the clone holds does not hold TARGET."""
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        f"already, at {head}, and this inspection cleared it again at {target}"
        "; no note was queued, since feat/x does not hold that commit"
    )
```

Precondition: none. The change is to text only, and the S13 case at `tests/skills/test_stamp.py:1935-1953` pins the new line through `stamped_off_branch`.

```iadd
verdict: fixed d1f9c7122
answer: `NOTE_OFF_BRANCH` in `skills/verify/scripts/stamp.py` now reads "; no note was queued, since {branch} does not hold that commit", the tail H1 asks for, and `stamped_off_branch` in `tests/skills/test_stamp.py` pins the same text. The tail promised a note that `NOTE_BEFORE` and `STAMPED_SAME` leave none of, so the clause is dropped, not reworded. Seen red: with the old tail put back in `NOTE_OFF_BRANCH` alone, `Test_queue_for_written_inspection::test_a_re_clear_off_the_branch_queues_no_note_and_records_no_refusal` failed and the other 233 cases of the file passed; the fix was then restored and the file ran 234 passed. The class of statements: `git grep -n -F "leaves one" -- skills tests docs` prints no line about a note or a branch at HEAD, and the other lines it prints use the phrase of other things; `git grep -n "new inspection" -- skills docs tests` prints `NOT_ON_BRANCH` (`skills/verify/scripts/stamp.py:999`) and its two cases (`tests/skills/test_stamp.py:2002`, `:2190`), which stand because that line is for a first `cleared`, where a new inspection at the branch's head does draw the stamp, and a comment of `tests/skills/test_chain_check.py:489` about another matter. `changelog.md` and `trail/phases/phase-2.md` state no such promise, as the finding says. This fix changes text only, replaces no mechanism and is no race, and `agentic mutate` was not run since it adds no behaviour. The two docstring lines the round names, `stamp.py:61` and `:1381`, are wrapped. Narrow run: `bin/test tests/skills/test_stamp.py -q`, 234 passed on macOS; `ruff` is not installed in this environment, so the lint and format checks are `unverified`, and the orchestrator's broad run answers them. The read of the range `875f911e1..d1f9c7122` is the diff of two files (`git diff 875f911e1 d1f9c7122 --stat`), read whole at HEAD; no merge of the base is in it.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: a stamped work item re-cleared at a commit that the branch it names, held by the clone, does not hold queues no note (`skills/verify/scripts/stamp.py:1534-1549`, `_off_branch` at `:1350-1363`). A work item that names no branch, or a branch the clone no longer holds, still queues its note (`_off_branch` returns False at `:1358-1362`). The close's claims were checked against the code. It adds a guard and replaces no mechanism, and the defect is no race; both are this round's own judgment, and the close therefore owes no list of replaced code and no window case. Each path into the guard has a case: off the branch at `tests/skills/test_stamp.py:1935`, gone at `:1957`, no branch at `:1969`. The cases that re-cleared at a made-up SHA now re-clear with `on_branch_commit` (`:1623`). Round 1's evidence `git grep` printed `:1523`, `:1898` and `:1974`, as the close says. Against round 1's `stamp.py`, the target's test file fails at the S13 case alone. A probe that made the off-branch path record a refusal turned the S13 case red on its `agentic-stamp-refused` assertion, so that assertion can fail. The close's mutation runs were read and not re-run. Executed, and read.

What matched: the H1 tail as folded. Where no note is queued because the branch does not hold the commit, the line is `STAMPED_AGAIN` followed by `NOTE_OFF_BRANCH`, which names the branch and says no note was queued (`skills/verify/scripts/stamp.py:1008-1021`, `:1538`). Finding 2 concerns the clause that follows. Read, and the probe executed it.

What matched: the real path of phase 2's *Verified by* cell at the target. In the round's clone, the first `--inspection` printed the `QUEUED` line and the second, at a commit the branch holds, printed the line naming the note and `agentic stamp --from`. A third, at a commit the clone holds and the branch does not, printed the `NOTE_OFF_BRANCH` tail, queued nothing and left no refusal directory. `--stop` drew the stamp with its disc and the `CLEARED AGAIN` note without one, and a second `--stop` printed nothing. Each exited 0. The fix pass took no new real-path run, and this probe stands in for one. Executed.

What matched: `changelog.md:3` states the branch condition as the code keeps it: a note where the branch holds the commit or none can be asked, and none, with no refusal recorded, where the clone holds a branch that does not hold it. `frame/plan.md` *Phases* row 2 names S13, and the routing row in *Judgments of the run* matches round 1's record. `pr.md` and `gaps.md` are unchanged in the range, and no quote in `pr.md` states the note's condition. Read.

What matched: `agentic layout --pairs` pairs neither new case. The gone-branch case covers the `rev-parse` return of `_off_branch`, and the no-branch case does not reach that return. The S13 case is the one case where the ancestry return reads a commit as off a branch the clone holds. Each covers what its group does not. Executed.

The close says the S13 case covers "a made-up commit" through `off_branch_commit`, but that helper makes a real commit the clone holds (`tests/skills/test_stamp.py:1631`). No case runs the stamped path with a commit the clone does not hold. `_off_branch` reads such a commit as off the branch, as its docstring says, because `lib/gitcmd.py:383` reads `merge-base`'s exit 128 as not an ancestor. That is a gap in a case for a fact only the docstring states, so it is named here and is no finding.

The fix left two docstring lines wider than the module's other prose: `skills/verify/scripts/stamp.py:61`, 134 columns, and `:1381`, 117 columns. `ruff` selects no line-length rule, so both pass. The fix pass for finding 2 edits the same file and can reflow them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the repository-wide `ruff check`, `ruff format --check` and the full suite, labelled `unverified` here | `agentory/config.json` `Broad gate` | the orchestrator, through its broad run |
| The CI legs of the stamp's files, Windows and `pytest-wide` | `gaps.md` `## Not verified` | the orchestrator, through its broad run |
| How the harness shows the note after the stamp on a screen | `gaps.md` `## Not verified` | the person |
| Whether a work item that names no branch, or a branch the clone no longer holds, should print a line | `frame/questions.md` Q1 | a person |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_stamp.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q` at `731e2e621` | exit 0, 241 passed |
| `skills/verify/scripts/stamp.py` replaced by its `b576bf9a3` version, then `bin/test tests/skills/test_stamp.py -q`, then the file restored | exit 1, 1 failed and 233 passed: `test_a_re_clear_off_the_branch_queues_no_note_and_records_no_refusal` |
| `record_refusal(common, ident, target)` added before the `NOTE_OFF_BRANCH` line, then `bin/test tests/skills/test_stamp.py -q -k "off_the_branch or no_longer_holds or names_no_branch"`, then the file restored | exit 1, 1 failed and 2 passed: the S13 case, at `assert not refused.exists()` |
| `python3 test_tmp_realpath.py`, run from the scratch directory against the clone on the branch at `731e2e621`: a work item whose `routing.md` is this one's, `--inspection` at the head, at a commit made on the branch, and at a commit the branch does not hold, then `--stop` twice | exit 0. The first run printed `QUEUED` and the second printed the note's line. The third printed the `NOTE_OFF_BRANCH` tail naming the branch and "a new inspection at the head of" it "leaves one". The values directory held the stamp and one note, and no refusal directory stood. The first `--stop` drew `CLEARED ... @ 731e2e62` with its disc and `CLEARED AGAIN ... @ b3ad25d1` without one, and the second printed nothing |
| `bin/agentic layout --pairs` | exit 0; neither new case is paired |
| `uvx ruff check` and `uvx ruff format --check` over `skills/verify/scripts/stamp.py` and `tests/skills/test_stamp.py` | exit 0 each |
| `python3 skills/code-review/scripts/chain_check.py --baseline 806484e08 --root <the branch worktree> --worktree`, before this record | exit 0; it printed that a verifying round is owed, and no notice at a line of `frame/design.md` and no `File length` line |
