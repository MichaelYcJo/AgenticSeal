# Review round 2: 1797823018-the-inspector-judges-the-change

```aicd
target: 3d52dfcdb, fixes c17c5f702..3d52dfcdb
```

This is the verifying round of round 1. It read `trail/rounds/round-1.md` first, then issue #2066 through `gh issue view 2066 --json title,body,comments` and `routing.md`. It then reviewed the range `c17c5f702..3d52dfcdb`. The fix commit `5c05d4bc0` changes ten paths. The records commit `3d52dfcdb` adds round 1's record with its closes, six operations of `## Rule changes`, the widened *Scope* item 10 and three rows of *Judgments of the run*. Stage 1 was answered before the work item's records were opened. The phase records are unchanged in the range (`git diff --stat c17c5f702 3d52dfcdb -- agentory/threads/1797823018-the-inspector-judges-the-change/trail/phases` printed nothing).

Carried from round 1, not re-established: where the inspector's grounds live (`agents/inspector.md` *Rules*, the rule opening **A withhold names the change**), and the method of round 1's search for texts that name the inspector. Re-derived here: every verdict on each close, and the reads of `agents/inspector.md` steps 2 to 4 that the closes stand on.

The chain check's `--worktree` run exited 0. Beside its lines on what it reads, it refused this record's two findings as open, a refusal that stands until the fix pass closes them. Two lines name the `trail/gate.md` and `inspection.md` that the orchestrator's broad run and the inspector write later. Seven name the test pins round 1 weighed at `frame/design.md` lines 300, 317 and 344. The pins of line 317 and 344 hold the words of other files and assert that they are present, and this round takes none of them as a finding. The pin of line 300, at `tests/behaviour/test_the_inspector_inspects.py:126`, asserts an absence, and finding 2 names it in its class. Six notices are new, at `frame/design.md` lines 370, 376, 381, 387, 393 and 401, and each names a constant of `STALE_READS` in the fix's new case. Finding 2 takes them.

## Findings

### 1. The record layout now says the inspector reads no file of the frame, while its definition opens `## Removes` of `frame/design.md`

```aicd
severity: should
kind: handover mismatch
location: `docs/layout/the-record-layout.md:202-205`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md:384-389`, `tests/behaviour/test_the_inspector_inspects.py:1645-1648`
evidence: read `docs/layout/the-record-layout.md:202-205`, `agents/inspector.md:72-76`, `agents/inspector.md:114-119`, `agents/inspector.md:310-313`, `agents/framer.md:113-116`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md:241`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md:384-389`, `agentory/threads/1797823018-the-inspector-judges-the-change/trail/phases/phase-2.md:83-86`; executed `git grep -n -i -F inspector -- docs/layout/the-record-layout.md` at `3d52dfcdb`, which printed no line that gives the inspector a read of `## Removes` or of any file of the frame; executed the probe of `## Probes` rows 1 and 2, the paste-ready fix applied through the `Edit` tool and restored
regression: round-1#1
```

Why it matters: the unit is the paragraph of `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* that opens **Each file is read in a context other than its writer's**. Its sentence on the frame now reads "The frame's files and the keep files are read by the builder, the round, `agentic pr-body`, `agentic path` and the settle". The inspector is no longer named as a reader of any file of the frame. The definition at HEAD still opens one part of the frame:

- Step 2 opens "another record, `## Removes` of `frame/design.md`, ... only for ... the removals it confirms" (`agents/inspector.md:72-76`).
- Step 3 reads "every `## Removes` row of `frame/design.md`" and withholds where a removed unit or sentence still stands (`agents/inspector.md:114-119`).
- That read is a ground (b) of the rule *A withhold names the change* (`agents/inspector.md:310-313`).
- `agents/framer.md:113-116` has the framer write a unit's coordinate as `path#unit` in a `## Removes` row "because the inspector confirms there that the unit is gone".

H1 of `frame/design.md` *Data & interfaces* keeps the removal read as ground (b), and *Scope* item 10 asks for each text that states a ground H1 drops to be re-pointed or rid of the ground. The fix removed a read that H1 keeps. Phase 2 had kept the inspector among the frame's readers for this reason: "keeps the inspector among the readers of the frame's files, since step 3 opens `## Removes`" (`trail/phases/phase-2.md:83-86`). The fix pass's class search read the old sentence as stating a ground H1 drops, and the orchestrator wrote the same `to` into the fourth operation of `## Rule changes` (`frame/design.md:384-389`).

Two texts now disagree. One is the layout, which says what each record is read for. The other is the framer's definition, which keeps the unit coordinate in `## Removes` because the inspector reads it. A later change that trims a frame section by its readers in the layout finds no reader of `## Removes` outside the round, `agentic pr-body`, `agentic path` and the settle. It can then drop the `path#unit` coordinate, and step 3's confirmation loses what it reads.

The fix restores the inspector's one read in the same sentence. The search above lists the sentences of the layout that name the inspector, and none other states the frame's readers. The search is a sample under contract rules 12 and 19, because a sentence that states the frame's readers without the word "inspector" escapes it. The case `TestNoTextGivesTheInspectorARecordOfTheRun` still passes with the fix, since its absent phrase "the round, the inspector, `agentic pr-body`, `agentic path`" stays absent (`## Probes`, row 1). Its docstring says a text that gives the inspector a read "of the frame" contradicts the rule, which the fix makes false, so the snippet narrows it. The operation is the orchestrator's to rewrite in place.

```markdown
<!-- docs/layout/the-record-layout.md, the paragraph opening **Each file is read in a context other than its writer's**, its sentence on the frame -->
The frame's files and the keep files are read by the builder, the round,
`agentic pr-body`, `agentic path` and the settle, for the sections
that `agents/proofer.md` lists in the rule opening **A round reads the records a
later step acts on**, and the inspector opens `## Removes` of `frame/design.md`
only for the removals it confirms; the framer that answers a later decision
reads the rest.

<!-- frame/design.md, ## Rule changes: one operation added after the first operation on docs/layout/the-record-layout.md, which stays as it reads -->
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: later step acts on**; the framer that answers a later decision reads the rest.
  to: later step acts on**, and the inspector opens `## Removes` of
    `frame/design.md` only for the removals it confirms; the framer that
    answers a later decision reads the rest.

<!-- tests/behaviour/test_the_inspector_inspects.py, the docstring of TestNoTextGivesTheInspectorARecordOfTheRun -->
    """#2066, round 1 finding 1: a shipped text that gives the inspector a read
    of the memo, of the frame beyond `## Removes`, of the body's copy or of the
    drawing's absence contradicts the rule of `agents/inspector.md` *Rules*."""
```

Finding 2's snippet replaces that class whole, docstring included. A fix pass that applies both takes finding 2's docstring.

```aicd
verdict: fixed 624b903b1
answer: The orchestrator made this fix after the last round, by the row *No fix that no round reads*: the tail after round 2's target counts one path outside the tests and the records, `docs/layout/the-record-layout.md`, and the inspector reads it. The layout's sentence on the frame's readers now names the inspector's one read, `## Removes` of `frame/design.md` for the removals it confirms, as the record's paste-ready text gave it, and `frame/design.md` `## Rule changes` holds its operation, written in place in the commit after the fix. The case `TestNoTextGivesTheInspectorARecordOfTheRun::test_the_replacements_say_who_does_judge` pins it; shown red with `agentic red --from 3d52dfcdb --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -k replacements_say_who" docs/layout/the-record-layout.md`, 1 failed at 3d52dfcdb's layout and exit 0 at HEAD.
location: `docs/layout/the-record-layout.md`, `tests/behaviour/test_the_inspector_inspects.py`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md`
```

### 2. The fix's new cases pin the absence of removed wording that no rule of its text forbids

```aicd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_the_inspector_inspects.py:1629-1654`, `tests/behaviour/test_the_inspector_inspects.py:253`, `tests/behaviour/test_the_inspector_inspects.py:1613`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` at `3d52dfcdb` with this record in the working tree, `<root>` being the repository's top, which printed the six notices quoted below; executed `git diff 671b0812e 3d52dfcdb -- tests`, its added lines filtered for `not in ` and `assert not `, which printed seventeen added lines that assert an absence, in five test files; read `docs/running/what-a-script-gates.md:108`, `tests/behaviour/test_the_inspector_inspects.py:244-253`, `tests/behaviour/test_the_inspector_inspects.py:1594-1674`
regression: round-1#1
```

Why it matters: the unit is the case `test_no_text_states_one_of_the_reads_the_inspector_dropped` with its constant `STALE_READS`, which the fix of round 1's finding 1 added. The fix pass's own commit added two more lines of the same kind. Line 253 belongs to the fix of finding 3 and asserts `"step 4 read" not in template`. Line 1613 belongs to the fix of finding 2 and asserts `"which the orchestrator reads" not in route[0]`. Round 1's paste-ready fixes held no case. The fix pass added a case that pins "the absence of each stale one", as its `answer:` on finding 1 says. *Scope* item 12 asks each case that pins a sentence this work rewrites to pin the new sentence, which is a presence and no absence. The absences came from the fix pass.

The repository's rule for prose cases is the row of `docs/running/what-a-script-gates.md:108` *The checks*: "a case pins a fact a reader acts on, and the absence of a command, a path or a spelling is such a fact where a rule of that text itself forbids it there ... one that pins wording goes, and so does one that pins the absence of text or a design that a shipped release removed and that no rule of that text forbids. A rule that binds every text alike, such as one source for a fact, keeps no absence." No rule of `docs/running/what-a-script-gates.md`, `skills/implement/SKILL.md`, `docs/forms/the-inspection.md`, `skills/code-review/scripts/pr_body.py`, `docs/layout/the-record-layout.md`, `templates/records/sdd-inspection.md` or `skills/implement/agentic-route.md` forbids the phrases. The rule they would contradict is `agents/inspector.md` *Rules*, a rule of another text, and the one-source rule binds every text alike. Once the release ships, these cases pin wording a shipped release removed. They fail only on a sentence that brings the old words back verbatim, and they let the same fact back in other words.

The chain check names each of them at every run against the operations whose `from` they hold:

- "a test pins text this operation takes out of `docs/running/what-a-script-gates.md`: `tests/behaviour/test_the_inspector_inspects.py:1631` holds "whether the row's kind is the item's: the inspector", and the `to` does not"
- "a test pins text this operation takes out of `docs/running/what-a-script-gates.md`: `tests/behaviour/test_the_inspector_inspects.py:1632` holds "whether the parties agree: the inspector", and the `to` does not"
- "a test pins text this operation takes out of `docs/forms/the-inspection.md`: `tests/behaviour/test_the_inspector_inspects.py:1635` holds "the records the copy holds are what it audits", and the `to` does not"
- "a test pins text this operation takes out of `docs/layout/the-record-layout.md`: `tests/behaviour/test_the_inspector_inspects.py:1638` holds "the round, the inspector, `agentic pr-body`, `agentic path`", and the `to` does not"
- "a test pins text this operation takes out of `docs/layout/the-record-layout.md`: `tests/behaviour/test_the_inspector_inspects.py:1639` holds "the round and the inspector, for each departure from the frame", and the `to` does not"
- "a test pins text this operation takes out of `docs/layout/the-record-layout.md`: `tests/behaviour/test_the_inspector_inspects.py:1640` holds "`agentic pr-body` and the inspector, for its `aicd` blocks", and the `to` does not"

The fix keeps every fact the replaced sentences carry, as presences. The presences beside lines 253 and 1613 already hold those two facts. The two deletions, of the chain-check cell's clause and of the clause of `docs/forms/the-inspection.md`, carry no fact of their own: the rule of `agents/inspector.md` *Rules* holds what the inspector reads, and its cases pin it. The class is wider than the fix diff. The `git diff` above lists fourteen further added lines of absence, which phases 1 and 2 wrote in the five files it names, among them `tests/behaviour/test_the_inspector_inspects.py:126`, which round 1 weighed and kept. This round did not judge each of them against the rules of its text. The fix pass owes that judgment for each, by contract rule 12, and the list is the command's.

```python
# tests/behaviour/test_the_inspector_inspects.py
# TestDefinition::test_a_record_of_the_run_is_a_note_and_the_inspector_opens_none_for_one:
# remove the line
#         assert "step 4 read" not in template
# TestANote::test_a_note_that_the_diff_outgrew_the_route_is_raised_before_the_pull_request:
# remove the line
#         assert "which the orchestrator reads" not in route[0]
# Remove STALE_READS whole, and replace the class with:


class TestNoTextGivesTheInspectorARecordOfTheRun:
    """#2066, round 1 finding 1: each text that gave the inspector a read of the
    memo, of the frame beyond `## Removes`, of the body's copy or of the
    drawing's absence says who reads it now."""

    def test_the_replacements_say_who_does_judge(self):
        def flat(path):
            return " ".join((ROOT / path).read_text(encoding="utf-8").split())

        for path, phrase in (
            (
                "skills/code-review/scripts/pr_body.py",
                "the orchestrator does, at its step that obtains it",
            ),
            (
                "docs/running/what-a-script-gates.md",
                "whether the row's kind is the item's: none, since the memo only "
                "describes the run and no verdict is withheld on it",
            ),
            (
                "skills/implement/SKILL.md",
                "of the frame, and a round finds it in the file that holds it.",
            ),
            (
                "docs/layout/the-record-layout.md",
                "and the inspector opens `## Removes` of `frame/design.md` only "
                "for the removals it confirms",
            ),
            (
                "docs/layout/the-record-layout.md",
                "the inspector opens it only for the claims it samples",
            ),
            (
                "docs/layout/the-record-layout.md",
                "the inspector opens it only for the closes it confirms",
            ),
        ):
            assert phrase in flat(path), f"{path} no longer says {phrase!r}"
```

The fourth tuple stands on finding 1's sentence and fails until that fix lands. Each tuple is shown red by `agentic red --from c17c5f702` over its path, except the fourth, which is shown red at `3d52dfcdb`.

```aicd
verdict: fixed 624b903b1
answer: The orchestrator applied the record's paste-ready text: the two absence lines at the fix pass's cases are gone, and `STALE_READS` with its case is replaced by the class that pins each replacement's presence, six phrases. `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text -q` gave 794 passed, the pasted-passage case among them. The class is wider, as the finding says: fourteen assertions phase 2 added before round 1 pin the absence of removed wording, which round 1 read and this fix does not reach; they go to #2071, a `test:` issue in the backlog of the review chain, since judging each is a change of its own and no `must` stands on them.
location: `tests/behaviour/test_the_inspector_inspects.py`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the five places round 1 named are rewritten as its snippet gave them, in `docs/running/what-a-script-gates.md:97` and `:123`, `skills/implement/SKILL.md:122-123`, `docs/forms/the-inspection.md:52` and the docstring at `skills/code-review/scripts/pr_body.py:166-169`. Round 1's evidence command, run again at `3d52dfcdb`, printed the open-row line, which now holds the replacement text, and the lines of `tests/behaviour/test_the_inspector_inspects.py` that pin the stale phrases as absent. It printed no other place outside `agentory/` (executed). The docstring's new citation resolves: `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* holds the paragraph in which the orchestrator obtains the drawing (`skills/code-review/orchestration.md:279-301`, read). The `answer:` names its method and calls it a sample. Of the lines it left standing, this round read `agents/framer.md:113-116`, `docs/running/the-agent-set.md:213-218` and `:238-244`, `skills/implement/frame-reading.md:84-96` and `skills/verify/orchestration.md:338`, and each still holds under H1. The one unit the fix added beyond round 1's snippet, the layout's frame sentence, is finding 1 above. The new cases hold sentences that stood at `c17c5f702`, as round 1's search shows, so the build's `seen red` claim holds by reading.

```aicd
confirms: round-1#2
```
What holds: `skills/implement/agentic-route.md:170-174` now says the orchestrator that reads a route note raises the route before the pull request opens, and that the review chain runs and the inspector runs again. `skills/code-review/gate-to-pull-request.md:404-407` says a route note is no records repair and sends the orchestrator to that paragraph. The third *Process changes* row of `changelog.md` says a noted route is raised before the pull request opens. The class was read with `git grep -n -i -E "outgr[eo]w|route no longer fits|route the inspector"` over `skills agents docs templates hooks lib README.md README.ko.md CONTRIBUTING.md` at `3d52dfcdb`. It printed `agents/inspector.md:154-156`, the two fixed texts, and three citations of the paragraph in `skills/implement/agentic-route.md:214`, `skills/implement/before-the-preflight.md:53` and `skills/implement/frame-reading.md:37`, none of which leaves the pull request open on a route note (executed). The case `test_a_note_that_the_diff_outgrew_the_route_is_raised_before_the_pull_request` pins both sentences and the absence of "which the orchestrator reads" (read).

```aicd
confirms: round-1#3
```
What holds: the placeholder at `templates/records/sdd-inspection.md:19` now reads "a record of the work item the audit opened", which is what step 2 and the rule *A withhold names the change* admit (`agents/inspector.md:72-76`, `agents/inspector.md:322-326`, read). `git grep -n -F "step 4 read"` at `3d52dfcdb` printed no line of a template or of `docs/forms/` (executed). No other text copies the row's placeholder: `git grep -n -F "## Notes" -- docs agents skills templates evals/scripts` printed only texts that name the section (executed).

What matched: whether the change does what the issue asks, for the fix diff. Asked item 1 of #2066 makes a record that only describes the run no ground for a withhold. The fix stops five shipped texts from giving the inspector the memo, the frame's agreement, the body's copy and the drawing's absence. Apart from finding 1, it gives no read back to the inspector (read, the diff of `5c05d4bc0`).

What matched: whether what worked before still works. The fix diff changes prose, one docstring and one template placeholder, and no code path. `pr_body.py` changes only in its module docstring, and the template's verdict block, which `lib/fields.py` reads, is unchanged (read, `git diff c17c5f702 5c05d4bc0`).

What matched: whether the tests protect the change. The fix diff touches no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: it wires no call and removes, moves or narrows no case, so no break is owed. Its test diff only adds assertions and cases (read, `git diff c17c5f702 5c05d4bc0 -- tests`). Read against their group, the presences that `test_the_replacements_say_who_does_judge` and the route case of `TestANote` assert hold sentences no earlier case held, and `test_a_note_opens_no_repair_before_the_pull_request` reads the paragraph's other phrases. The absences the fix added are finding 2. The file declares no `TARGET`, so no pair list applies (read). The suite keeps its label `unverified`, and `gaps.md` `## Not verified` gives it to the orchestrator's broad run.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_the_inspector_inspects.py -q -p no:randomly`, with finding 1's sentence for `docs/layout/the-record-layout.md` applied through the `Edit` tool | 56 passed, exit 0; the fix shares no pasted run with another file and keeps the stale-phrase case green |
| `bin/test` over the eight test files `git grep -l "the-record-layout" -- tests` lists, with the same edit in place, then `git restore docs/layout/the-record-layout.md` | 277 passed, exit 0; `git status --porcelain` empty after the restore |
| round 1's `git grep -n -F -e "a round or the inspector finds it" -e "whether the parties agree" -e "the records the copy holds are what it audits" -e "whether the row's kind is the item's" -e "owes the drawing: the inspector does" -- . ':!agentory'` at `3d52dfcdb` | the open-row line of `docs/running/what-a-script-gates.md:123`, which holds the replacement text, and the stale-phrase constants of `tests/behaviour/test_the_inspector_inspects.py`; no other line |
| `git grep -n -i -F inspector -- docs/layout/the-record-layout.md` at `3d52dfcdb` | lines 134, 176, 209, 212, 216, 217, 220 and 222; none gives the inspector a read of the frame |
