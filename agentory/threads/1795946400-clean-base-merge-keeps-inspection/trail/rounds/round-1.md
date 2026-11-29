# Review round 1: 1795946400-clean-base-merge-keeps-inspection

```iadd
target: fd1de53d against release/v0.42.1
```

A finding round over the branch's own commits, `git log --no-merges 03c98e14..fd1de53d ^origin/release/v0.42.1`: `95488e92`, `624fdaa2`, `c4ed8bdd`, `635b783b` and `98412482`. The merge `fd1de53d` brought `7bf30352` (#1688) from the base. Its resolution changed nothing, as the spawn states for `git show --remerge-diff`. The round reviewed none of that text, and held this item's diff and records against the merged tree. #1688 changes `skills/implement/orchestration.md` and its own records alone, and its frame names no rule change, so no file or rule this item cites moved under the merge. No earlier round exists, so no coordinate or verdict was carried from one. The facts carried from the frame without running them again are the framer's: the `gh` read of the issue (G2), the release note of git 2.36 (G17), the probe listings of G8 and the tag count of G9. Every other fact named below was opened or run at the target.

The issue's three *Done when* lines were read against the tree. Line 1 holds. `skills/code-review/scripts/chain_check.py#follows` (lines 1007 to 1033) reads `--no-merges` against the base, and `test_reads_the_branchs_own_commits_across_a_merge_of_the_base` passed (`executed`). The new case of `tests/skills/test_pr_body.py` holds the same line for the body. Line 2 is held by guidance and by no mechanism (finding 7). The frame's choice to hold it there stands on the cost of `lib/gitcmd.py#OLDEST` (G17, A2). This round weighs that cost as real for a patch release, and finds no reading of a merge's resolution inside git 2.30 that is exact. The weakness is elsewhere: the guidance it chose cannot be followed on the path #1689 is about, an open pull request whose base moved (finding 1).

## Findings

### 1. The row the guidance owes for a clean merge after the verdict lapses the inspection it says the merge keeps

```iadd
severity: must
location: `skills/code-review/orchestration.md:371-392`, `skills/code-review/orchestration.md:394-399`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:36`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:53`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:63-70`
evidence: read `skills/code-review/orchestration.md:337-352`, `skills/code-review/orchestration.md:371-399`, `skills/code-review/scripts/chain_check.py:311`, `skills/code-review/scripts/chain_check.py:1007-1033`, `skills/code-review/scripts/chain_check.py:1744-1756`, `skills/code-review/scripts/pr_body.py:674-682`; executed `git grep -n -F 'Judgments of the run' fd1de53d -- skills/code-review/orchestration.md agentory/threads/1795946400-clean-base-merge-keeps-inspection`
```

Why it matters: the rewritten paragraph says a merge whose command names nothing "brings the base's commits, each inspected in its own pull request, ... and the inspection arm reads the work item as cleared after it" (`skills/code-review/orchestration.md:379-383`). The same paragraph then has the orchestrator write "one row of `frame/plan.md` *Judgments of the run* for each merge after the newest broad run" before it runs `agentic pr-body` (lines 387 to 389). The row is a commit of the branch's own that touches `frame/plan.md`. `chain_check.py#CLOSING_RECORDS` (line 311) is `trail/gate.md` and `inspection.md` alone. `follows` reads that commit, because it is no merge, and returns `("after", <commit>, ".../frame/plan.md")`. The inspection arm then refuses `LAPSED` at a ready pull request (lines 1746 to 1756). `pr_body.py#_cleared_at_head` asks the same through `follows` (lines 676 to 682), so the body carries no mark either. The next paragraph says this outright: such a commit "after the inspector has written its verdict ... owes `agentic pr-body` on the body file again and the inspector again" (lines 396 to 398).

The row is owed wherever the pull request's checks stand in for the broad run. A broad run taken again after the merge makes the merge older than the newest broad run, so no row is owed there. The stand-in needs an open pull request (line 339), and #1689's case is exactly that: an open pull request whose base moved after its verdict. On that path S1 ("no round and no inspector are owed", `frame/design.md:53`) does not hold. The orchestrator either writes the row and owes the inspector, which is the cost #1689 names, or skips the row that `agentory/follow-up.md`'s counting row reads. The frame carries the same conflict. *Scope* item 3 keeps the row ("The *Judgments of the run* row for each merge after the newest broad run stays", `frame/design.md:36`), and D2's first two rows give "Inspector: no" (`frame/design.md:67-68`).

The search printed the paragraph's row at line 388, and *Scope* item 3 and the plan's failure scenario (`frame/plan.md:16`) in the records. The failure scenario relies on the row ("the `Judgments of the run` row for the merge names the paths the command printed"). The search is a sample under contract rules 12 and 19. The repair is a design choice the frame has to make, so it is given in sentences:

```markdown
The frame (framer, or the session with a fold of *Scope* item 3, D2 and S1) chooses where
the record of a merge that owes no inspector stands, so that writing it does not lapse the
inspection, and the paragraph at `skills/code-review/orchestration.md:371-392` is rewritten
to that choice. Two choices stand on the tree:

(a) A closing record holds it. `chain_check.py#CLOSING_RECORDS` gains one file of the work
    item, for example `trail/merges.md`, holding one line per merge after the verdict (the
    merge commit, the paths the command printed, what the merge owed, the workflow and job
    that stood in). `pr_body.py#_cleared_at_head` reads the same constant. The paragraph at
    line 394, `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what
    came after*, `docs/forms/the-inspection.md` *The three states* (R1) and every other text
    that lists the closing records as two files name it. This changes the inspection arm,
    which *Scope* "Out" now excludes, and a case in `tests/skills/test_chain_check.py` pins it.

(b) The row stays in `frame/plan.md`, and the paragraph says that where the stand-in is
    taken the row's commit owes the inspector, as line 397 already says. The inspector is
    then dropped only where the broad run is taken again after the merge, and S1, D2, the
    changelog fragment's "and the inspector again only where" and `pr.md` say so.
```

```iadd
verdict: fixed e363ac53
answer: The framer took choice (c), proposed by the orchestrator, folded at `ba2ca98e` (design *Scope* item 3, D2, S1, G21, plan A9 and A10 for (a) and (b)): a merge after the verdict that owes no inspector writes no *Judgments of the run* row, since its commit would lapse the inspection. `skills/code-review/orchestration.md`'s paragraph now writes the row only before an inspector spawned after such a merge, and names the record of a merge that owes none: the merge commit, the command run again on it, and no `trail/gate.md` run block after it for a stand-in. `agentory/follow-up.md`'s counting row reads such merges from `git log --merges refs/pull/<N>/head ^<base>`. Re-run at HEAD (executed), `git grep -n -F 'Judgments of the run' -- skills/code-review/orchestration.md` prints line 391, the row now owed only before an inspector's spawn, and three lines of other sections.
```

### 2. A bare base branch name resolves to the local branch in `agentic pr-body` and to its remote in `agentic gate`, and the mark then falls silently

```iadd
severity: should
location: `skills/code-review/gate-to-pull-request.md:100-104`, `skills/code-review/orchestration.md:372-374`, `agents/inspector.md:74-76`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/trail/phases/phase-1.md:7`
evidence: read `skills/verify/scripts/broad_gate.py:534-582`, `skills/code-review/scripts/pr_body.py:668-673`, `skills/code-review/gate-to-pull-request.md:84-104`, `skills/verify/orchestration.md:46-56`, `bin/agentic:17`; executed `bin/test tests/skills/test_tmp_proofer_probe.py -q -s -p no:xdist` (`test_p2_stale_local_base`), `git grep -n -F 'the base you gave' fd1de53d -- skills agents`
```

Why it matters: phase 1 departed from G13 and passes `--base` to `git rev-parse --verify` as given. Its account says this is safe: "The orchestrator gives `agentic gate --base` the remote-tracking spelling, `origin/<branch>`, which both commands resolve to one commit; `skills/code-review/gate-to-pull-request.md` names that spelling" (`trail/phases/phase-1.md:7`). No guidance has the orchestrator give the gate `origin/<branch>`. `gate-to-pull-request.md:84-85` spells `agentic gate --base <base>`. `broad_gate.py#resolve_base` exists so that a bare branch name reaches the ref CI reads: it tries `<given>@{upstream}`, then `refs/remotes/origin/<given>`, and only then the name as given (lines 562 to 582). The new sentence at `gate-to-pull-request.md:101-104` names `<base>` as "the base you gave `agentic gate --base`, spelt as a revision git resolves here, such as `origin/<branch>`". A bare `release/v0.42.1` is both of those, and `agentic pr-body` resolves it to the local branch. `orchestration.md:373-374` ("the base given `agentic gate --base`") and `agents/inspector.md:76` ("the base it names") carry the same reading.

The probe built a local base branch left at the fork and its `refs/remotes/origin/` counterpart moved by one commit outside the records, then merged the remote one cleanly. `--base the-base` wrote no mark and printed no note. `--base origin/the-base` wrote the mark. The gate resolves `the-base` to the remote ref at step 2. So an orchestrator that types the same `<base>` to both commands reproduces #1689's symptom with nothing said. The pull request check, reading `origin/<base>`, then refuses the body on the mark's line. The search printed `gate-to-pull-request.md:102` alone for that wording. It is a sample under contract rule 12, and the snippet also covers the two sentences named above in other words.

```markdown
<!-- skills/code-review/gate-to-pull-request.md:101-104 -->
where `<item>` is the work item's directory and `<base>` is the ref the `base`
row of `agentic gate`'s report names, such as `origin/<branch>`. A bare
branch name is not enough here: the gate resolves it to the branch it tracks,
and `agentic pr-body` reads the local branch, which can stand behind it.

<!-- skills/code-review/orchestration.md:373-375 -->
on the body file, ... `<base>` is the ref `agentic gate` resolved `--base`
to, as its report's `base` row names it, so the inspection mark is read
against the base the pull request's check reads.

<!-- agents/inspector.md:76 -->
and `<base>` the base it names, which the orchestrator gives as the
remote-tracking ref, such as `origin/<branch>`. On any exit

<!-- trail/phases/phase-1.md:7, the sentence opening "The orchestrator gives" -->
The orchestrator gives `agentic pr-body --base` the ref `agentic gate`
resolved its `--base` to, which `skills/code-review/gate-to-pull-request.md`
names; a bare branch name resolves to the local branch here.
```

The snippet assumes the orchestrator fetched before the gate ran, since neither command fetches (`skills/verify/orchestration.md:52-56`).

```iadd
verdict: fixed e363ac53
answer: `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md` and `agents/inspector.md` step 2 name `<base>` as the ref the gate's report names on its `base` row, such as `origin/<branch>`, and say a bare branch name resolves to the local branch in `agentic pr-body`; design D1 and *Scope* item 1 were folded at `ba2ca98e`, and `trail/phases/phase-1.md`'s sentence was corrected at `805e52b8`. Re-run at HEAD (executed), `git grep -n -F 'the base you gave' -- skills agents` prints nothing.
```

### 3. A `--base` git cannot resolve is reported as a base the inspection names

```iadd
severity: should
location: `skills/code-review/scripts/pr_body.py:382-385`, `skills/code-review/scripts/pr_body.py:668-673`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:34`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:62`, `tests/skills/test_pr_body.py`
evidence: read `skills/code-review/scripts/pr_body.py:382-385`, `skills/code-review/scripts/pr_body.py:668-673`, `tests/skills/test_pr_body.py:962-975`; executed `bin/test tests/skills/test_tmp_proofer_probe.py -q -s -p no:xdist` (`test_p1_unresolvable_base_message`), `git grep -n -F 'BASE_UNSEEN' fd1de53d -- skills agentory/threads/1795946400-clean-base-merge-keeps-inspection`
```

Why it matters: `_cleared_at_head` sets `base = base or target["base"]` and, where it does not resolve, returns `BASE_UNSEEN.format(base=base)` (lines 668 to 673). The sentence reads "the inspection names the base `{base}`, which this repository cannot resolve" (line 383). With `--base no-such-ref`, the probe printed the note "the inspection names the base `no-such-ref`, which this repository cannot resolve". The inspection names no such base: the caller typed it. A person who reads the note opens `inspection.md` to repair a `target:` line that is correct, while the mistyped option goes unseen. Before this work only the pull request check passed a base, and only from its own workflow. Now an orchestrator types it by hand, so a typo is the likely case. The frame told the build to reuse the sentence ("named, by the sentence `pr_body.py#BASE_UNSEEN` already gives", `frame/design.md:34` and D1 at line 62), so the frame carries the defect too. Contract rule 14 asks for a case that pins the new text. The search printed the constant, its one use and the two frame sentences.

```python
# skills/code-review/scripts/pr_body.py, beside BASE_UNSEEN
BASE_GIVEN_UNSEEN = (
    "`--base {base}` names a base this repository cannot resolve, so whether "
    f"the inspection has lapsed is not read and {NO_MARK}"
)

# _cleared_at_head, in place of lines 668-673
given = base
base = base or target["base"]
if (
    CHAIN.git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
    is None
):
    unseen = BASE_GIVEN_UNSEEN if given else BASE_UNSEEN
    return False, unseen.format(base=base)
```

`chain_check.py#body` passes `args.baseline` as BASE (G4), so the check's note names the baseline it was given, which is also true. The fix pass rewrites D1 and *Scope* item 1 to name the new sentence. It adds a `Test_main` case: `PR.main([item, "--body", body, "--base", "no-such-ref"])` prints the new sentence and writes no mark. The case is shown red against the reused sentence. The precondition is that `args.base` reaches `_cleared_at_head` unchanged, which `main` does at lines 1320, 1323 and 1339.

```iadd
verdict: fixed e363ac53
answer: `pr_body.py#BASE_GIVEN_UNSEEN` names a given `--base` git cannot resolve as given, and `_cleared_at_head` keeps `BASE_UNSEEN` for the inspection's own base. The case `Test_inspection_mark.test_names_a_given_base_that_does_not_resolve_as_given` failed against the reused sentence before the fix and passes after (executed). Design D1, *Scope* item 1 and S7 were folded at `ba2ca98e`.
```

### 4. The policy's statement of which base the mark reads goes unchanged, and no rule change carries `--base` to it

```iadd
severity: should
location: `docs/forms/the-inspection.md:46-51`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:72-104`
evidence: read `docs/forms/the-inspection.md:36-61`, `skills/code-review/scripts/pr_body.py:9-15`; executed `git grep -n -i -E 'verdict block names|inspection.s own base' fd1de53d -- docs skills agents templates`
```

Why it matters: `docs/forms/the-inspection.md` *The inspection* states the mark's rule: "A base the verdict block names that git cannot resolve there, and a cleared commit that checkout's HEAD does not hold, put no mark either, and are named" (lines 48 to 51). After this work, the base read is the `--base` value wherever one is given (`pr_body.py:9-15`), and every command line the guidance spells now gives one. A verdict block's base that does not resolve then writes the mark. The section names no `--base` at all. The frame's `## Rule changes` change *The three states*, *The principles* and *Work accumulates on a release branch*, and nothing else. The settle writes only those (`skills/settle/rule-changes.md` *Rule changes*), so the policy goes on stating the reading this work replaced. The search printed this sentence, the module docstring that replaces it, `_cleared_at_head`'s docstring and `stamp.py:1210`. The stamp's `base` is the value it records, not a reading of the mark, and stands. The search is a sample under contract rule 12.

```markdown
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: A base the verdict block names that git cannot resolve there, and a cleared commit that checkout's HEAD does not hold, put no mark either, and are named, since whether the inspection has lapsed cannot then be read.
  to: It reads the inspection against the base `--base` names, the base the
    pull request merges into, and against the base the verdict block names
    where none is given. A base that git cannot resolve there, and a cleared
    commit that checkout's HEAD does not hold, put no mark either, and are
    named, since whether the inspection has lapsed cannot then be read.
```

The fix pass checks the `from` with `skills/settle/scripts/rule_changes.py#parse`, as G20 did for R1 to R3.

```iadd
verdict: fixed ba2ca98e
answer: The framer added R4 to design `## Rule changes`, a `change` of `docs/forms/the-inspection.md` *The inspection* from the sentence the finding quotes, and `rule_changes.py#parse` read four changes, no error and no unread line (the framer's report, executed).
```

### 5. Three sentences of the frame still say `--base` resolves through `resolve_base`, after the fold that removed that reading

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:21`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:11`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:22`
evidence: read `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:21`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:7-12`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:22`; executed `git diff 624fdaa2 98412482 -- agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame`, `git grep -n -E 'resolve_base|resolved as .agentic gate|same spelling' fd1de53d -- agentory/threads/1795946400-clean-base-merge-keeps-inspection/`
```

Why it matters: phase 1's departure (`trail/phases/phase-1.md:7`) says `--base` "does not load `skills/verify/scripts/broad_gate.py#resolve_base`". The fold at `98412482` rewrote *Scope* item 1, D1 and the questions line. It left three sentences that say what the work does. G13's right cell concludes: "`agentic pr-body --base` can resolve a spelling the way `agentic gate --base` does, through the function the gate uses, so the same spelling names the same commit for both commands" (`frame/design.md:21`). The left cell states the tree at `95488e92` and stands. `frame/plan.md:11` lists `resolve_base` among the readers the work "builds on". `frame/plan.md:22`, the chosen A1, reads "`agentic pr-body` gains `--base`, resolved as `agentic gate --base` is, so the mark reads the base the check reads". The inspector reads the frame against the code, and the code contradicts all three (finding 2 shows the cost). The fold's commit message, "the fold of what phase 1 built", hands the fold back as complete. It was a sample: a `git grep` on `resolve_base` over the work item prints two of the three.

```markdown
<!-- frame/design.md:21, G13's right cell -->
At `95488e92` the gate's function could be loaded from `pr_body.py`. Phase 1 did not load it,
because the floor lint refused the modules it reaches (`trail/phases/phase-1.md`), so
`agentic pr-body --base` reads the revision as given, and the guidance names the ref the gate
resolved `--base` to

<!-- frame/plan.md:11 -->
- `skills/verify/scripts/broad_gate.py#resolve_base` (lines 534 to 582) is the one reading of a `--base` spelling as CI reads it (G13). `agentic pr-body --base` does not call it, and the guidance gives it the ref the gate's report names (`trail/phases/phase-1.md`).

<!-- frame/plan.md:22, A1, the clause after the first semicolon -->
`agentic pr-body` gains `--base`, a revision git resolves, given the ref `agentic gate` resolved its `--base` to, so the mark reads the base the check reads;
```

```iadd
verdict: fixed ba2ca98e
answer: The framer rewrote G13's right cell, the `resolve_base` item of plan *Technical context* and A1. Re-run at HEAD (executed), `git grep -n resolve_base` over the frame prints G13's left cell and `frame/plan.md:11`, both statements of the tree dated to the commit the frame read, which a fold does not rewrite (`skills/implement/orchestration.md`, the paragraph opening **One fold reaches every statement of the fact it changes**).
```

### 6. The plan's phase rows put the status in a fifth cell, so the `Status` column renders empty

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:35-36`
evidence: read `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:33-36`, `agentory/threads/1795841830-find-leftovers-before-a-round/frame/plan.md:46-49`, `skills/code-review/scripts/pr_body.py:19-22`; executed `git grep -n -F '|| ' fd1de53d -- agentory/threads/1795946400-clean-base-merge-keeps-inspection`
```

Why it matters: the header has four cells, `| Phase | Delivers | Verified by | Status |`. The rows `98412482` wrote end `... || c4ed8bdd |` and `... || 635b783b |`, which makes five cells: an empty `Status` and an extra one holding the commit. A GitHub-flavoured Markdown table drops the cells past the header's count. `agentic pr-body` copies `## Phases` into the pull request body (`pr_body.py:19-22`), so the body shows both phases with no status. Other plans write `| <verified by> | 787a5158 |`. The search printed the two rows and nothing else.

```markdown
| 1 | `frame/design.md` *Scope* items 1 and 2, and the command spellings of items 4 and 5 with their pins | `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/lib/test_closing.py tests/evals/test_rule_cases.py tests/text tests/behaviour -q` passes; *Scope* item 2's case shown red as that item states, with how it was shown in the phase record; `uvx ruff check` and `uvx ruff format --check` over `pr_body.py` and `tests/skills/test_pr_body.py` | c4ed8bdd |
| 2 | `frame/design.md` *Scope* items 3 and 6, the paragraph of item 4, and the re-run sentence of item 5 | `bin/test tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/test_censuses.py tests/github/test_release_mark.py tests/text tests/behaviour -q` passes; the proofer reads the rewritten paragraphs against D2 (`read` at review) | 635b783b |
```

```iadd
verdict: fixed 805e52b8
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:35-36`
answer: Both rows applied as written, each with four cells and its commit in `Status`. Re-run at HEAD (executed), `git grep -n -F '|| '` over the frame prints nothing.
```

### 7. The `Closes #1689` judgment's grounds say the issue's second and third lines are held, where the work departs from both

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:55`
evidence: read `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:23`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md:55`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:74-86`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/questions.md:14`, `skills/code-review/scripts/chain_check.py:1744-1756`; executed `bin/test tests/skills/test_tmp_proofer_probe.py -q -s -p no:xdist` (`test_p3_resolved_merge_keeps_mark`)
```

Why it matters: the issue's second line asks that a merge's own resolution "still lapses" a cleared inspection. Its third asks that "cases hold both". The row's grounds say "its second line is held by the rewritten paragraph of `skills/code-review/orchestration.md`" and "its third line names another repository's script and copies, and this repository's check carries no copy". After this work, a resolution does not lapse the inspection anywhere. The inspection arm and the mark read the branch's own commits only. R1 writes that reading into the policy: a merge of the base "is not a commit of the branch's own" and "owes the inspector again" (`frame/design.md:78-86`). The probe resolved a conflict in a shipped file by hand. `git show --remerge-diff` named `shipped.txt`, and `agentic pr-body --base` still wrote the mark. Before this work, a resolution of a moved base dropped the mark by accident, and the body arm's refusal forced the inspector again. Now only the paragraph owes it, and finding 1 shows that paragraph cannot be followed on the stand-in path. The third line's "cases hold both" is unmet for the second line, as `frame/questions.md:14` says ("line 2 is held by the guidance rather than by a case"). The row reads the line as void because of its path. The departure may well be the right call on A2's grounds. The grounds have to state it, since the inspector audits the row against the issue.

```markdown
| 2026-11-29 | Whether the pull request closes #1689: yes, `Closes #1689`. | The issue's first *Done when* line holds in the inspection arm (`frame/design.md` G3) and, for the body, in the new case of `tests/skills/test_pr_body.py`. The work departs from the second line: a merge's own resolution does not lapse the inspection here, since the inspection arm and the mark read the branch's own commits and R1 keeps that reading; the rewritten paragraph of `skills/code-review/orchestration.md` owes the inspector again in its place, as #1684 owed a round, on the grounds of `frame/plan.md` *Alternatives considered* A2. So no case holds the second line, and the third line's case for it has no counterpart here; its pinned copies are another repository's. | `skills/core/SKILL.md` *The rule a mechanism is kept against*, the sentence on a script holding a gate only on a fact it reads exactly |
```

`pr.md:4` quotes the first cell alone and stays as it is.

```iadd
verdict: fixed 805e52b8
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/plan.md`
answer: The row applied as written: it states that the work departs from the issue's second line and why, and that no case holds it.
```

### 8. `routing.md` says #1690 merges first, which the merged tree contradicts

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/routing.md:20`
evidence: read `agentory/threads/1795946400-clean-base-merge-keeps-inspection/routing.md:20`; executed `git log --oneline 03c98e14..fd1de53d^2`, `git show fd1de53d:.claude-plugin/plugin.json`, `git grep -n -F 'merges first' fd1de53d -- agentory/threads/1795946400-clean-base-merge-keeps-inspection`
```

Why it matters: the sentence reads "The release holds two other work items of this request, #1690, which carries the version move and merges first, and #1688". The base this branch merged holds `7bf30352`, #1688's pull request, and no commit of #1690. The version file still reads `0.42.0`. So #1688 merged first. Whichever order the release takes, the sentence predicts a state outside this branch, which contract rule 19 holds to naming by role, and the merged tree has made it false. `frame/plan.md:40` names the same rule by role ("The item that carries the version move merges first") and stands.

```markdown
The base is the release branch of the patch milestone `release: 0.42.1`, cut from `main` on 2026-11-29 for this request. The release holds two other work items of this request, #1690 and #1688. The item that carries the version move merges first, and the order of the rest is `skills/implement/merge-order.md`'s.
```

```iadd
verdict: fixed 805e52b8
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/routing.md:20`
answer: The sentence applied as written. Re-run at HEAD (executed), `git grep -n -F 'merges first'` over the work item prints `routing.md:20`, which states the rule by role, and this record. The narrow set after the fix commits (executed): `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/lib/test_closing.py tests/evals/test_rule_cases.py tests/test_censuses.py tests/github/test_release_mark.py tests/text tests/behaviour -q` passed, 1961 passed and 10 skipped, and `uvx ruff check` and `format --check` over `pr_body.py` and `tests/skills/test_pr_body.py` exited 0. The read of the range after `fd1de53d`: `git diff --stat fd1de53d HEAD` names `agents/inspector.md`, `agentory/follow-up.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `skills/code-review/scripts/pr_body.py`, `tests/skills/test_pr_body.py` and the work item's records, each read whole against HEAD.
```

## Confirmations

What matched: `pr_body.py#main` takes `--base` in both modes and passes it to `compared` and `inspection_mark` (`skills/code-review/scripts/pr_body.py:1294-1300`, `1320`, `1323`, `1339`), as *Scope* item 1 states. The module docstring names the option (lines 9 to 15). The docstrings of `_cleared_at_head` and `inspection_mark` already named BASE before this work (lines 645 to 651 and 718 to 722), and they stand. The usage lines 6 and 7 were left as they were and the option has its own paragraph, which reads the same (`read`).

What matched: the new case `Test_main.test_keeps_the_mark_across_a_clean_merge_of_a_moved_base` (`tests/skills/test_pr_body.py:1100-1129`) builds the merge *Scope* item 2 names, and covers `main`'s `--base`, which no other case of its group reaches. Its last two assertions run the same tree without `--base` and find no mark. That is the condition phase 1 says the case was seen red under. Phase 1's `agentic mutate` runs were not re-run, and the reading agrees with them. `bin/test tests/skills/test_pr_body.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_inspector_inspects.py -q` printed 176 passed. `bin/test tests/skills/test_chain_check.py -q -k 'test_reads_the_branchs_own_commits_across_a_merge_of_the_base or inspection'` printed 37 passed (`executed`).

What matched: the merge paragraph's new clause on a merge of more than two parents (`skills/code-review/orchestration.md:321-324`) gives what D2's last row and S4 give. The inspector's re-run sentence (`agents/inspector.md:206-211`) gives *Scope* item 5's wording. The follow-up row (`agentory/follow-up.md:51`) gives *Scope* item 6's clause. The two pins (`tests/behaviour/test_the_inspector_inspects.py:227`, `tests/text/test_the_rules_have_one_owner.py:565`) follow the new spellings and pass (`read`, and `executed` above).

What matched: the class of readers that decide whether an inspection follows is `chain_check.py#follows` and its callers. `git grep -n 'follows('` over `skills`, `lib` and `.github/scripts` lists the inspection arm, the records arm, the broad gate arm and `pr_body.py#_cleared_at_head`. Only `_cleared_at_head` took its base from the inspection, and this work gives it the caller's. The list is whole for direct callers of the one function (`executed`).

A gap with no finding: no case runs `main` with a `--base` that does not resolve. The path is `_cleared_at_head`'s, which the diff did not change, and `test_refuses_an_inspection_whose_base_does_not_resolve` (`tests/skills/test_pr_body.py:962`) pins it for the inspection's own base. Finding 3's fix adds that case.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, labelled `unverified` in `gaps.md` | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:7` | the orchestrator |
| Whether an orchestrator follows the rewritten paragraph in a run. `gaps.md` names the proofer's rounds as its answerer, but a round reads the text, not an agent's run. This round read the paragraph against D2 and found finding 1. Whether a run follows it shows only in the *Judgments of the run* rows the follow-up row counts | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:8` | the repository owner, through `agentory/follow-up.md`'s counting row |
| The framer's `gh` reads and its count of verdicts after a merge (G2, G9, G17), carried and not re-run | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:10`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:17`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:25` | the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_proofer_probe.py -q -s -p no:xdist`, run once from the clone's `tests/skills/` and kept at `<scratchpad>/1795946400-clean-base-merge-keeps-inspection/proofer/test_tmp_proofer_probe.py` | 3 passed. `test_p1_unresolvable_base_message`: `--base no-such-ref` printed "the inspection names the base `no-such-ref`, which this repository cannot resolve" and wrote no mark. `test_p2_stale_local_base`: with a local `the-base` at the fork and `refs/remotes/origin/the-base` one commit ahead, merged cleanly, `--base the-base` wrote no mark and printed nothing, and `--base origin/the-base` wrote the mark. `test_p3_resolved_merge_keeps_mark`: a conflict in `shipped.txt` resolved by hand, which `git show --remerge-diff --format= --name-only` listed as `shipped.txt`, and `--base the-base` still wrote the mark |
