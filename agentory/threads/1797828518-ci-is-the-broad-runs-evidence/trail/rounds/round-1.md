# Review round 1: 1797828518-ci-is-the-broad-runs-evidence

```aicd
target: 09f5eacc3 against 952dcb9ba
```

This is the first round of the work item. No earlier record exists, so the round carried no fact. It reviewed `952dcb9ba..09f5eacc3` against issue #2067, read through `gh issue view 2067 --json title,body,comments`, and answered stage 1 before it opened the work item's records. It graded by the rules at the release branch's HEAD. The chain check's `--worktree` run prints one notice at `frame/design.md:175`. The notice names `tests/text/test_the_person_is_told_where_each_issue_stands.py:49`, which holds "the pull request's checks" as one step word of the table of `docs/running/the-run.md`. That entry reads no sentence of `docs/releasing/branch-and-release.md` and no fact the operation moves, so the round takes no finding from it.

## Findings

### 1. Eight `to` lines of `## Rule changes` differ from the documents the build wrote, and the preflight refuses each

```aicd
severity: must
kind: acted-on record
location: `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:97`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:102`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:107`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:122`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:127`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:132`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:137`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/design.md:142`
evidence: executed `bin/agentic gate --preflight --base 952dcb9ba --root <clone> --keep-output <scratch>/pre`, where `<clone>` is a `git clone --no-local` at `09f5eacc3` and `<scratch>` the round's scratch directory: exit 1, and its records arm names each of these eight lines with "its `to` is not in `<document>` section `<section>`; `agentic settle`'s dry run would still write it"; read `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/trail/phases/phase-1.md` and `phase-2.md` *What this phase found*
```

Why it matters: the build wrote the documents in its own words. It wrote "names no check in `Test runner`" and "at `local` or holds no such key" where the `to` says "holds `Test runner` at `local`". It added one sentence to each added paragraph. In `docs/running/the-broad-gate.md` it wrote "whose key reads `local`, which an absent key reads as" where the `to` says "declares no key". The phase records name each departure and leave the frame as it stood. The records arm of `agentic gate --preflight` refuses each operation, so the preflight cannot pass. The settle, which acts on `## Rule changes`, would also write each `to` a second time. The documents' text is the right one, since an absent key reads as `local` (H2) and the `to` leaves that case out. So the frame changes and the documents stay.

```text
In frame/design.md ## Rule changes, set each `to` to the text its document holds at 09f5eacc3, copied whole:
- :97  docs/checks/the-pull-request-check.md, the lead "**Where `agentory/config.json` names no check in `Test runner`, the broad run has one home, `trail/gate.md`, on either routing answer.**"
- :102 the same file, the whole paragraph opening "**Where `agentory/config.json` names a check in `Test runner`, the broad gate arm reads no `trail/gate.md`.**", with its sentence "The value `local` is the key written out and reads as an absent key does."
- :107 docs/running/what-a-script-gates.md, "the `aicd` blocks of the round records, of `inspection.md` and, where `agentory/config.json` names no check in `Test runner` (`lib/broad_gate_check.py`), of `trail/gate.md`, through `lib/fields.py`"
- :122 docs/running/the-broad-gate.md, the whole paragraph opening "**Where `agentory/config.json` names a check in `Test runner`, a CI check takes the broad gate, and the orchestrator takes no broad run.**", with "A repository whose key reads `local`, which an absent key reads as, keeps the recorded run the rest of this document states."
- :127 docs/forms/the-inspection.md, the passage from "It is spawned once the changelog fragment is written" to "runs on the pull request's head after the verdict.", with "holds `Test runner` at `local`, or holds no such key,"
- :132, :137 docs/running/the-review-and-parity-arms.md, the two table cells with "holds `Test runner` at `local` or no such key"
- :142 the same file, "**`straight to the PR` owes the inspector's `inspection.md`, and the broad run's `trail/gate.md` where `Test runner` reads `local` or is absent, and turns off the reviewer alone, and `Review` has two answers, not three.**"
The repair holds once the records arm of `agentic gate --preflight --base 952dcb9ba` names no line of frame/design.md.
```

```aicd
verdict: fixed 6ea886f12
answer: Each of the eight `to` lines of `## Rule changes` is now the text its document holds, copied whole and re-wrapped to one line, as the record gives it: the two `to` of `docs/checks/the-pull-request-check.md`, the one of `docs/running/what-a-script-gates.md` the preflight named, `docs/running/the-broad-gate.md`, `docs/forms/the-inspection.md`, the two table cells and the lead of `docs/running/the-review-and-parity-arms.md`. The class is every `to` of the section, and the preflight at the pull request's base now names no line of `frame/design.md`.
```

### 2. Two memo rows open `before the preflight` for runs the order takes only after it, so the preflight refuses them

```aicd
severity: must
kind: acted-on record
location: `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/gaps.md:9`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/gaps.md:13`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/plan.md:45`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/plan.md:46`
evidence: executed the preflight of finding 1, whose records arm names `gaps.md:8`, `gaps.md:9` and `gaps.md:13` with "the row is spelt `before the preflight`, so it closes before the preflight"; read `skills/implement/before-the-preflight.md:33-52`, `skills/code-review/gate-to-pull-request.md:119-123`, `skills/code-review/gate-to-pull-request.md:218-222`
```

Why it matters: row 9 is `agentic pr-wait` on this work item's own pull request, and row 13 is this work item's own inspection. The pull request opens only after the inspector clears, and every spawn of the inspector follows the preflight. `skills/implement/before-the-preflight.md` has the preflight refuse such a row while it stands open. It closes one `recorded in frame/plan.md` only where the phase's cell gives the run to a later act, an act after the merge, and neither run is one. So the orchestrator cannot take either run before the preflight, and the preflight refuses until it does. Row 8, the dispatched workflow run, can be taken first and is no part of this finding. Both runs are steps the order takes anyway. Phase 2's row `the broad run` already names `agentic pr-wait` reading `broad gate` on this pull request, and the orchestrator reads the inspection's verdict after the preflight.

```text
frame/plan.md :45, phase 1's Verified by cell: replace "and takes `agentic pr-wait` on this work item's own pull request once it opens, which no other open pull request can stand in for (G10)" with "and `agentic pr-wait` reads `broad gate` on this work item's own pull request once it opens, which no other open pull request can stand in for (G10), as phase 2's row `the broad run` of gaps.md names".
frame/plan.md :46, phase 2's cell: replace "so the orchestrator takes it: the run is this work item's own inspection" with "and the run is the inspection the order spawns after the preflight, this work item's own".
gaps.md :9 and :13: the orchestrator closes each on the rewritten cell, in the form skills/implement/decisions-after-the-frame.md gives a decision made after the frame; `agentic close-row <item> --row <text> --record frame/plan.md` is the form the preflight's own message gives for a run the plan places elsewhere.
```

```aicd
verdict: fixed 6ea886f12
answer: Phase 1's cell now says `agentic pr-wait` reads `broad gate` on the pull request, as phase 2's row `the broad run` names, and phase 2's cell says the run is the inspection the order spawns after the preflight. The pr-wait row of `gaps.md` is now of the kind `the broad run`, which `agentic pr-wait` answers once the pull request opens, and the inspection row is of the kind `a later act, phase 2`, which the orchestrator closes from `inspection.md` after the preflight. The preflight no longer refuses either. Its one remaining refusal of `gaps.md` is the row of the workflow's dispatched run, which the orchestrator takes before the preflight and which this finding leaves as it stands.
location: `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/plan.md:45`, `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/plan.md:46`
```

### 3. The declared-check paragraph has the orchestrator close the broad run's row after the verdict, a commit that lapses the inspection

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/gate-to-pull-request.md:228`
evidence: read `skills/code-review/gate-to-pull-request.md:142-152`, `skills/code-review/scripts/chain_check.py:411`, `skills/core/SKILL.md:112`, the row *No pull request without a cleared inspection*; executed `git grep -n "closes the row" -- skills agents docs` at `09f5eacc3`, which prints this line as the one sentence that closes a row after the pull request opens
```

Why it matters: closing the row edits `gaps.md`. The inspection arm passes only where `inspection.md`'s target is HEAD, or where every commit after it touches only `trail/gate.md`, `inspection.md`, `pr.md` and each `pr.<lang>.md` (`CLOSING_RECORDS`). `gaps.md` is not among them, and `agentic pr-body` copies `## Not verified` into the body. So the commit that closes the row fails the ready pull request's check, and it owes a new inspection and a new body. That is one more inspector run on every work item, the cost this issue sets out to remove. *Scope* item 10 has the row stay open into the pull request and says no more. The recorded run's row and the pull request's checks row stay open the same way (`:142-152`).

```markdown
`the broad run`, stays open into the pull request, where `agentic pr-wait <N>`
reads the check's result, as the pull request's checks row stays open. The
```

```aicd
verdict: fixed fde8d59a0
answer: The sentence now ends "as the pull request's checks row stays open" and has the orchestrator close nothing after the verdict, and a case pins it. The evidence's command, `git grep -n "closes the row" -- skills agents docs`, still prints eight lines, none of which has the orchestrator close a row of the declared check after the pull request opens; they state who closes a row on the run it takes, before the preflight.
location: `tests/text/test_a_declaring_repository_takes_no_broad_run.py`
```

### 4. Step 5 says the preflight refuses a `Test runner` that will not read, and the preflight prints it and passes

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:230`
evidence: executed in `<clone>` with the key set to `" broad gate"`: `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <clone> --worktree --inspecting`, which prints the key's refusal after "--inspecting: ... so their arms print and do not fail"; read `skills/verify/scripts/broad_gate.py:80-90`, `skills/code-review/scripts/chain_check.py:2839-2844`, `tests/skills/test_pr_body.py:2309-2328`
```

Why it matters: the preflight runs the chain arm under `--inspecting`, and that flag turns every problem of the broad gate arm into a notice, the key's refusal among them. What refuses such a key before the spawn is `agentic pr-body <item> --records`. The orchestrator runs it before the preflight's commit, and it exits 1 at `agentory/config.json`. The sentence names the wrong holder. A later change that trusts it could drop the one refusal that stands, by moving `--records` or by relying on the preflight.

```markdown
   step does, and a key that will not read is refused by `agentic pr-body
   <item> --records`, which the orchestrator runs before the preflight's
   commit. Where your prompt names the gate's PID,
```

```aicd
verdict: fixed 3fab82a61
answer: The paste-ready fix names `agentic pr-body`, which the inspector's definition holds nowhere because the inspector reads no body (`tests/behaviour/test_the_inspector_inspects.py`, the case on the body), so the fix is written in other words: a key that will not read is refused before the preflight's commit, by the orchestrator's run over the records, and not by the preflight. A case pins the sentence.
location: `tests/text/test_a_declaring_repository_takes_no_broad_run.py`
```

### 5. Two cases of the new text file pin wording in place of a fact: a removed sentence's absence, and a count of mentions

```aicd
severity: should
kind: unforeseen defect
location: `tests/text/test_a_declaring_repository_takes_no_broad_run.py:159`, `tests/text/test_a_declaring_repository_takes_no_broad_run.py:251`
evidence: read `tests/text/test_a_declaring_repository_takes_no_broad_run.py:147-161`, `tests/text/test_a_declaring_repository_takes_no_broad_run.py:244-257`, `docs/running/what-a-script-gates.md:108`, `README.ko.md:211-215`
```

Why it matters: `docs/running/what-a-script-gates.md:108` says a prose case pins a fact a reader acts on. A case that pins wording goes, and so does one that pins the absence of text that no rule of that text forbids. The second fact at `:159` joins "with the grounds of that judgment." to the next sentence, and its docstring says why: it holds that "The inspector reads the row." is gone. No rule of `skills/code-review/merge-of-the-base.md` forbids that sentence. The case would refuse a correct later sentence written between the two. The counts at `:251-252` pin how often "`Test runner`" stands in each README. A correct edit that joins two mentions fails them, and the Korean edition has no pinned sentence of its own.

```python
def test_a_merge_of_the_base_owes_a_declaring_repository_no_broad_run():
    """Scenario 10 of #2067. A merge owes no broad run and no stand-in where a
    check is named, since the check runs again at the merge's push. Seen red
    with the paragraph taken out."""
    text = flat("skills", "code-review", "merge-of-the-base.md")
    _has(
        text,
        "**Where `agentory/config.json` names a check in `Test runner`, a merge "
        "owes no broad run and no stand-in.** The check runs again at the "
        "merge's push, and `agentic pr-wait <N>` reads it at HEAD",
    )


def test_both_readmes_say_where_the_broad_gate_runs_in_a_declaring_repository():
    """*Scope* item 12 of #2067. The README and its Korean edition each say
    the `Test runner` key moves the broad gate to a CI check. Seen red with
    each sentence taken out."""
    _has(
        flat("README.md"),
        "no session runs the broad gate: that check passing on the pull "
        "request's head is the evidence, the inspector reads no gate record",
    )
    _has(
        flat("README.ko.md"),
        "그 검사가 pull request 의 head 에서 통과한 것이 증거이고, 검수자는 gate "
        "기록을 읽지 않으며",
    )
```

```aicd
verdict: fixed fde8d59a0
answer: The merge case pins the paragraph's sentence alone and the README case pins one sentence of each edition, as the record gives them. The class is the cases of the file that pin a count or an absence, and the others pin a presence.
```

### 6. The inspection arm tells a declaring repository the inspector is spawned beside the broad run, which it no longer takes

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:2201-2203`, `tests/skills/test_chain_check.py:3568`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <root> --worktree` at `09f5eacc3`, whose `agentory/config.json` names `broad gate`: it prints "the work item is not cleared: git carries no inspection file; the inspector writes it from `templates/records/sdd-inspection.md`, spawned beside the orchestrator's broad run" beside the arm's notice that no broad run is read
```

Why it matters: the message is what the pull request's check tells the person or the orchestrator who meets an uninspected work item. Where the key names a check, no broad run is taken, and the inspector is spawned after the preflight with no PID (`skills/code-review/gate-to-pull-request.md:218-222`). A reader who acts on the message looks for a broad run to start. The words "after the preflight" hold for both kinds of repository. The case at `tests/skills/test_chain_check.py:3568` pins the message, so it changes in the same commit (contract rule 14).

```python
                f"{NOT_CLEARED}: git carries no inspection file; the inspector "
                "writes it from `templates/records/sdd-inspection.md`, spawned "
                "after the preflight",
```

```aicd
verdict: fixed fde8d59a0
answer: The message reads "spawned after the preflight" in `skills/code-review/scripts/chain_check.py`, and the case of `tests/skills/test_chain_check.py` pins it. Seen red with the old words put back, where `agentic mutate` over the message ended `1 failed, 385 deselected`.
```

## Confirmations

What matched: the change does what *Asked* 2 to 4 ask, and the workflow half of *Asked* 1. The job `broad gate` runs under `always()`, needs `lint`, `version-only`, `pytest` and `pytest-wide`, and passes exactly on H3's conditions. The key is read in one module and refused where it will not read. `agentic pr-wait` and `agentic pr-merge` require the named check listed and passed. The broad gate arm, `agentic pr-body` and `agentic path` ask no gate record where the key names a check. Read at `.github/workflows/test.yml:310-340`, `.github/scripts/broad_gate_job.py:51-66`, `lib/broad_gate_check.py:56-76`, `skills/code-review/scripts/pr_wait.py:355-395` and `skills/code-review/scripts/chain_check.py:2079-2110`. The ruleset is the owner's, `frame/questions.md` Q1.

What matched: a repository that holds `local`, or holds no key, reads as before. `declared` answers `(None, None)`, `decide` with `required=None` takes its old path, `_unfolded` with `check=None` builds every section as before, and `_gates` keeps `owed=True`. Read at those functions and in `tests/skills/test_chain_check.py` `test_asks_the_record_where_the_root_holds_no_key` and `tests/skills/test_run_path.py` `test_draws_the_gate_to_come_where_the_key_is_local`.

What matched: for a repository that names a check, the CI job holds every event. On a version move into a release branch, `pytest` is skipped with `skip` `true` and `pytest-wide` by its base, so the job passes. On a pull request into `main`, on a push and on a dispatch, both suites must succeed. A newer push cancels the older run, which fails the job on the older head, and the wait reads HEAD alone. Read at `.github/workflows/test.yml:42-75`, `:246-247` and `:324-340`.

What matched: each of the core's four cuts leaves its meaning whole. "Neither does it alone." is held by "two things make it" and the two sentences after it, which say what each alone fails at. "of the person's request" moved into "the request names", which still bounds the first edit to that request. "with its reasoning" and "as the table gives them" pointed at text that still stands where they pointed. The row also drops "which the inspector reads at HEAD itself", and `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* still states it. Read at `skills/core/SKILL.md:32-37`, `:94-104` and `:111` against `952dcb9ba`.

What matched: the tests protect the seam from `agentic pr-merge` to the wait. With the declared check left out of `_checks`, `test_refuses_where_the_declared_broad_gate_check_is_not_listed` failed, as `## Probes` gives. The other seams the diff adds, the key into the arm, the wait's `main`, the body's three forms, `agentic path` and the job's environment, each hold a case the phase 1 record claims seen red. The round read each of those cases and found it reaching the seam.

What matched: the setup's text in `skills/implement/bootstrap.md:132-138` and `:175-181` keeps one call. The check question is a paragraph of the `Broad gate` question, the orchestrator proposes no name, and the file gains `"Test runner": "local"` unless the person typed a name.

The suite stands `unverified` in both phase records, given to the broad run, which phase 2's row gives to `broad gate` on this pull request through `agentic pr-wait`. That label is honest, and the orchestrator answers it.

## Nits

| What differs | Location |
|---|---|
| The entry says "The inspector reads the row." is gone from a merge's row of *Judgments of the run*; it is gone from `skills/code-review/merge-of-the-base.md`, which named that row | `agentory/threads/1797828518-ci-is-the-broad-runs-evidence/changelog.md` *Changed* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub lists `broad gate` as pending while its needed jobs run. If it lists the check only once the job starts, a deciding read can fall between the last leg's end and that start, and `agentic pr-wait` then exits 1 with "the read lists none" | `skills/code-review/scripts/pr_wait.py:355-367` | the orchestrator, at its `agentic pr-wait` on this work item's pull request |
| Whether a person who picks a listed `Broad gate` candidate can also type a check's name in the same answer of the question tool | `skills/implement/bootstrap.md:132-138` | the orchestrator, at the next first setup |

## Probes

| Command | Result |
|---|---|
| `python3 skills/code-review/scripts/chain_check.py --baseline 952dcb9ba --root <clone> --worktree --inspecting`, `"Test runner": " broad gate"` | exit 1 from the records arm; the key's refusal printed as an `--inspecting` notice that does not fail |
| the same command without `--inspecting` | the key's refusal printed as a problem at `agentory/config.json:0` |
| `bin/agentic gate --preflight --base 952dcb9ba --root <clone> --keep-output <scratch>/pre` at `09f5eacc3` | exit 1; records arm names `gaps.md:8`, `:9`, `:13` and `frame/design.md:97`, `:102`, `:107`, `:122`, `:127`, `:132`, `:137`, `:142` |
| break: `_checks(number, sha, rerun, required)` replaced by `_checks(number, sha, rerun, None)` in `skills/code-review/scripts/pr_merge.py`, then `bin/test tests/skills/test_pr_merge.py tests/skills/test_pr_wait.py -q`, restored after | 1 failed, 155 passed: `test_refuses_where_the_declared_broad_gate_check_is_not_listed` |
