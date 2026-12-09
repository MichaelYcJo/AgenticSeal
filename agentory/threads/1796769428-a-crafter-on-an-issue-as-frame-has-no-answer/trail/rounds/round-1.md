# Review round 1: 1796769428-a-crafter-on-an-issue-as-frame-has-no-answer

```iadd
target: 55b2ab90d against origin/release/next
```

The round reviewed the whole branch against `origin/release/next` (`6b7947e95`), the commits `6157e1c45` to `55b2ab90d`, in the worktree the spawn named. Stage 1 held the build to `frame/design.md` *Scope* items 1 to 8, S1 to S6, H1 and `## Removes`, to the `chosen` rows of `frame/plan.md` *Alternatives considered*, and to the issue's one *Done when* item as `gh issue view 1864` printed it. Stage 2 read the changed rule texts for what an orchestrator, a crafter or an inspector would misread, and read the records a later step acts on against the target. No `agentory/parity.json` is declared, and `agentory/config.json` has no `File length` key.

Carried, not re-established: the *Grounding* count of 70 crafter items over 137 tags with none lacking a plan, the reads of #1886's and #1902's records, and the Owlery account, which *Grounding* already labels `unverified`. Re-derived at the target: the order in which `Implementation` and `Planning` entered the declaration (`git log --all -S`, `| Implementation |` on 2026-08-31 and `| Planning |` on 2026-09-11), which the new example of `lib/routing.py#parse` stands on, and the eval scaffolds that declare a crafter. This is the work item's first round, so no earlier verdict carries.

The implementer's account was read as claims. The phase record claims seven cases shown red against the tree before the change. Reading each assertion against the text at `origin/release/next` settles it: every case asserts a phrase the old text lacks, or the absence of a phrase the old text holds, and the inspector case fails on `step_4.index(opening)` where the old step 4 holds no such paragraph. The phase record claims the build filled a frame gap in `skills/implement/SKILL.md` *4*; the fold at `55b2ab90d` names it in *Scope* item 4, and the narrowed sentence stands at `skills/implement/SKILL.md:574-576`.

Two records state facts the target contradicts, and neither is a finding. `gaps.md` *Not done*, its first bullet at `gaps.md:11`, says `tests/text/test_a_cited_commit_outlives_the_squash.py` fails on the `043efef44` line; the fold removed that line, and the case passed in this round's narrow run. `## Not done` is not among the records `agents/proofer.md` names as acted on, so the round opens no finding for it. `agentic pr-body` copies the section into the body (`skills/code-review/scripts/pr_body.py:35`), so the orchestrator may want the bullet closed before the body is composed. The last executed row of `frame/design.md` *Grounding* (`design.md:26`) says each scaffold under `evals/behaviour/` that declares `| Implementation | crafter |` writes `frame/design.md` and `frame/plan.md`; the six `evals/behaviour/framer/` scaffolds declare it and write neither, since the framer writes them during the eval. The row's conclusion, that *Scope* item 6 changes no expected verdict, still holds, because no framer eval runs a crafter or an inspector, so no reader acts on the difference.

## Findings

### 1. *What the answer writes* gives a complete or manual crafter item on the first rung two Planning answers, and drops the case of a frame the agentic bullet chose

```iadd
severity: must
kind: promise not shown
location: `skills/implement/orchestration.md:586-594`, `tests/behaviour/test_waiver_decided_at_start.py:854-869`
evidence: executed `git grep -n -F "under every answer" -- skills agents docs` and `git grep -n -F "no frame is called for" -- skills agents docs tests`; read `skills/implement/orchestration.md:586-594`, `skills/implement/orchestration.md:745-752`, `skills/implement/routing-question.md:64`, `agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer/frame/design.md:35`
```

Why it matters: *Scope* item 3 at `frame/design.md:35` places the new sentence under a condition: "Under `complete` and `manual`, where no rung calls for a frame and `Implementation` reads `crafter`, the row is written as the **Planning** bullet of *Under agentic* gives it". The build at `skills/implement/orchestration.md:591-593` drops the rung condition and widens the answer to every mode: "Where `Implementation` reads `crafter`, the row is written as that bullet gives it under every answer". The sentence before it still says that under `complete` and `manual` the row is `framer` where the first rung calls for a frame. Take a `complete` item on the first rung whose issue fixes the change at its coordinate, built by a crafter. The first sentence answers `framer`. The new sentence answers what the bullet at `:745-748` gives, which is `the session`. `skills/implement/routing-question.md:64` tells the person who picks `complete` that "the framer frames it". An orchestrator under `complete` that follows the new sentence writes `the session` and draws the frame itself, which is behaviour nobody asked for and which contradicts what the person was told.

The last sentence has a second defect. It used to read "No row is written where no frame is called for or chosen". The build wrote "No row is written where no frame is called for and the session builds the item", dropping "or chosen". Under `agentic` the **Planning** bullet chooses `framer` where the issue leaves a design choice open, whatever the rung. For a second-rung item with a design choice open that the session builds, the bullet answers `framer` and the new last sentence answers no row. `## Removes` does not list that clause. The case `test_what_the_answer_writes_gives_a_crafter_item_a_planning_row_under_every_answer` asserts only that the row's name stands in the paragraph and that the old sentence is gone, so it passes with both defects. Its docstring states *Scope* item 3's condition, but no assertion pins it.

The `git grep` for `under every answer` prints `:592` and, in rule text, only `skills/implement/routing-question.md:157`, which states the `Merge` row and is another fact. The changelog's use of the phrase says the rule holds under every answer, which stays true after the fix. The `git grep` for `no frame is called for` prints `:594`, the test's line `:869` and the `gaps.md` row of the build's search. These searches are a sample under contract rules 12 and 19, and a statement of the same fact in other words escapes them.

```markdown
It is a record, not a box. The question grows only where a decision is a
person's, and this one is not. The row names who draws the frame, and the
orchestrator writes it with the other rows, before the first edit: under
`agentic` as the **Planning** bullet of *Under agentic* gives it, and under
`complete` and `manual` as `framer` where the first rung of *Orchestrator:
when a work item is required* calls for a frame. Under `complete` and
`manual`, where no rung calls for a frame and `Implementation` reads
`crafter`, the row is written as that bullet gives it, by the row
*`crafter` building with no frame* of *Under agentic*. No row is written
where no frame is called for or chosen and the session builds the item.
```

To pin the condition, the fix pass can add these assertions to the case, after the assertion on `CRAFTER_ROW`:

```python
    assert (
        "Under `complete` and `manual`, where no rung calls for a frame and "
        "`Implementation` reads `crafter`"
    ) in paragraph[0], paragraph[0]
    assert "no frame is called for or chosen and the session builds" in paragraph[0]
```

```iadd
verdict: fixed 03f1e15db
answer: Took the paste-ready paragraph as written, after reading it against `frame/design.md` *Scope* item 3 and the first-rung `complete` case the finding names: the condition `Under complete and manual, where no rung calls for a frame and Implementation reads crafter` is back, so a first-rung item still gets `framer` from the sentence before it, and `or chosen` is back in the last sentence, so a session-built item the agentic bullet routes to a framer is no longer told to write no row. Pinned in `test_what_the_answer_writes_gives_a_crafter_item_a_planning_row_under_every_answer` by the two assertions the finding gave. Shown red before the edit with the narrow run `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist -k crafter` against the tree at `d2009806a`'s text: the case failed on the assertion of the condition's phrase. Other statements of the fact: `git grep -n -F "under every answer" -- skills agents docs` still prints `skills/implement/routing-question.md:157`, which states the `Merge` row, and the changelog's `under every answer` says the rule holds in every mode, which stays true. The read of the range is below.
```

### 2. The row the orchestrator reads H1 through leaves out the phase row H1 requires

```iadd
severity: should
kind: handover mismatch
location: `skills/implement/orchestration.md:815`, `tests/behaviour/test_waiver_decided_at_start.py:793-808`
evidence: read `agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer/frame/design.md:64`, `skills/implement/orchestration.md:815`, `agents/crafter.md:50-56`, `agents/inspector.md:141-146`, `skills/implement/SKILL.md:512`
```

Why it matters: H1 at `frame/design.md:64` says a work item holds a frame for a crafter where `frame/design.md` stands "and its `frame/plan.md` stands with a `## Phases` table holding at least one phase row". It names three readers. The crafter's step 4 at `agents/crafter.md:50-56` and the inspector's step 4 at `agents/inspector.md:141-146` both carry the phase-row condition word for word. The third reader is "the orchestrator through the row of *Scope* item 1", and that row at `skills/implement/orchestration.md:815` says only that the orchestrator "draws the frame of `frame/design.md` and `frame/plan.md` itself before the spawn", and that the inspector withholds on an item "that holds no such frame". A frame without a phase row is a frame by the row and no frame by H1. An orchestrator on a second-rung item already begins `frame/plan.md` with its title and *Judgments of the run* alone (`skills/implement/SKILL.md:512`). If it adds `frame/design.md` and reads the row as satisfied, it spawns a crafter that stops at step 4, and the spawn is spent. The ladder's sentence at `:873-874` says the second rung's plan "has no phase for a crafter to build", but H1 names the row as the orchestrator's reading, so the row has to carry the condition. The *When* cell at `skills/implement/SKILL.md:512` says "holds both frame files" and also omits the phase row; H1 does not name that cell as a reader, and the fix below covers the row alone.

```markdown
| `crafter` building with no frame | the crafter builds a phase of `frame/plan.md` and fills its Status cell (`agents/crafter.md` *Order of work*), so an issue that fixes the change stands as no frame: the orchestrator draws the frame of `frame/design.md` and `frame/plan.md` itself before the spawn and writes `Planning` `the session`, unless the **Planning** bullet calls for a framer. The plan it draws holds a `## Phases` table with at least one phase row, as `agents/crafter.md` *Order of work* step 4 reads a frame, and the inspector withholds on a crafter's work item that holds no such frame (`agents/inspector.md` step 4) |
```

The phrases the S1 and S2 cases assert stay in the row. To pin the new clause, the fix pass can add this phrase to the loop of `test_a_crafter_never_builds_without_a_frame_and_the_session_draws_one`:

```python
        "holds a `## Phases` table with at least one phase row",
```

```iadd
verdict: fixed 03f1e15db
answer: Took the paste-ready row as written: it adds that the plan the orchestrator draws holds a `## Phases` table with at least one phase row, citing step 4 of `agents/crafter.md`, and keeps every phrase the S1 and S2 cases assert. Pinned by the finding's phrase in the loop of `test_a_crafter_never_builds_without_a_frame_and_the_session_draws_one`, shown red before the edit by the same narrow run (it failed on that phrase). The *When* cell of `skills/implement/SKILL.md` row `frame/plan.md` still says `holds both frame files`; the finding names it and H1 does not name it as a reader, so it stands. Read of the range and records: `bin/agentic range agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer --from 55b2ab90d --out <scratch>/fix-1/range.txt --fix-pass` at `03f1e15db` printed `155 lines`, `bound: 40 lines, printed hunks cut at it: 0`, and I read lines 1 to 155, the hunks and `gaps.md` and `changelog.md` whole. The hunks of `frame/design.md` and `frame/plan.md` are the framer's folds at `55b2ab90d` and `aa36ef8fe`, which I read and left; no statement of them contradicts HEAD. `gaps.md` first bullet corrected in `03f1e15db`: it said `test_a_cited_commit_outlives_the_squash.py` fails on the `043efef44` line, and since `55b2ab90d` the case passes (`bin/test tests/text tests/behaviour tests/lib/test_routing.py -q`: 1224 passed, 22 skipped, at `03f1e15db`); the new bullet cites no commit of another item's branch. The changelog fragment holds as written. Sample: `git grep -n -F` over `no frame is called for` and `building with no frame` outside `agentory/threads` prints only the lines of this work; a sentence stating the fact in other words is not reached.
```

### 3. `frame/plan.md` *Operational impact* answers none of what the contribution guide asks of a change to a gate

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer/frame/plan.md:45`
evidence: executed `git grep -n -i -E "failure direction|prompt budget|block more|blocks more|withholds more" -- agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer`, which printed nothing; read `CONTRIBUTING.md` *What a change to a gate must carry*, `.github/PULL_REQUEST_TEMPLATE.md`, `templates/records/sdd-plan.md` *Operational impact*, `skills/code-review/scripts/pr_body.py:28-35`
```

Why it matters: the inspector's verdict gates the pull request (`skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No pull request without a cleared inspection*). This work adds a `withheld` reason to the inspector's step 4 and a stop to the crafter's step 4, so it changes a gate and adds a rule. `CONTRIBUTING.md` *What a change to a gate must carry* asks such a pull request for a stated failure direction, a prompt budget, and, for what it removes, what the removed mechanism caught against what it costs. `templates/records/sdd-plan.md` *Operational impact* puts in that section whatever the guide asks "where no other record `agentic pr-body` copies holds it", and `pr_body.py` copies the section whole into the body. Here the section reads "None: no migration, no variable and no dependency", and the search over the work item's records prints no line for a failure direction or a prompt budget. `## Removes` names the replaced crafter stop and where it lands, but not what it caught. The body `agentic pr-body` composes from these records therefore omits what the guide asks, and the person reading the body before the merge has to work out the gate's direction for themselves.

```markdown
None: no migration, no variable and no dependency. The version moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`), so this work item leaves the version alone.

- Failure direction: the gate blocks more. The inspector withholds on a work item whose `Implementation` row reads `crafter` and that holds no frame, where it cleared such an item before, and a crafter spawned on such an item stops before building. A wrong deny holds the pull request until the orchestrator draws the frame. A wrong allow ships a build that has no *Verified by* cell, no Status cell and no phase record for the inspector to check. The deny is the cheaper mistake: no released crafter item lacked a plan (`frame/design.md` *Grounding*), so it fires only on the route the rule now forbids.
- Prompt budget: none. The change asks no person anything.
- What it removes: the crafter's stop where `routing.md` declares a framer and no `frame/design.md` stands (`frame/design.md` `## Removes`). The new stop holds in every case the old one caught, since a work item with no `frame/design.md` holds no frame, so nothing the old stop caught is lost, and the crafter reads no file beyond the two its step 2 already reads.
- What it reads: the inspector and the crafter read `routing.md`'s `Implementation` row and the two frame files. No script reads the combination, and whether a file holds a phase row is the reading agent's judgment.
```

```iadd
verdict: fixed aa36ef8fe
answer: Closed by the framer's fold at `aa36ef8fe`, which wrote the failure direction, the prompt budget, the platforms and what the gate reads into `frame/plan.md` *Operational impact*, and what the replaced stop caught and cost into `frame/design.md` `## Removes`. The fix pass wrote nothing for it; the fold's hunks are in the range read named in the close of finding 2.
```

## Confirmations

What matched: *Scope* item 1 and S1. The row at `skills/implement/orchestration.md:815` says that an issue that fixes the change stands as no frame, that the orchestrator draws the frame itself before the spawn and writes `Planning` `the session` unless the **Planning** bullet calls for a framer, and cites `agents/inspector.md` step 4. It gives the reason from the first `chosen` row, that the crafter fills a phase's Status cell. The phase-row omission is finding 2. Read.

What matched: *Scope* item 2 and S3. The **Planning** bullet at `skills/implement/orchestration.md:745-752` writes no row only where the session builds an item that needs no frame, and says an item a crafter builds takes `framer` or `the session` by the bullet's own criterion, citing the row. The phrase about a document kept in two languages, which *Grounding* says a case pins, stands. Read.

What matched: *Scope* item 4 and S4. The ladder's paragraph at `skills/implement/orchestration.md:870-874`, the *When* cell at `skills/implement/SKILL.md:512` and the narrowed opening of `skills/implement/SKILL.md:574-576` each state the rule and cite the row. The paragraph's place below the bullets was left to the build, and no reader breaks on it. `templates/records/sdd-gaps.md:5` stands as the `chosen` row on the placeholder keeps it. Read.

What matched: *Scope* items 5 and 6, S2 and S5, and H1 at the crafter and the inspector. `agents/crafter.md:50-56` stops whatever the `Planning` row reads, states H1's two files, the phase row and the phase spawn's own row, and says an issue, a spawn prompt or a phase record stands in for neither file. `agents/inspector.md:141-146` gives the `withheld` reason naming the `Implementation` row and the missing file, states H1's two files and the phase row, and cites *Under agentic*. Read.

What matched: S6. The five crafter scaffolds and the five inspector and proofer scaffolds under `evals/behaviour/` that declare a crafter each write `frame/design.md` and a `## Phases` table, so neither step 4 stops or withholds on them. Executed, by a loop of `grep -c` over the files `git grep -l -F '| Implementation | crafter |' -- evals` listed.

What matched: *Scope* item 7. The docstring of `lib/routing.py#parse` at `:210-226` names the inspector's new reading, and its new example, a declaration written before the `Planning` row existed, holds: `Implementation` entered the declaration eleven days before `Planning`. Executed, `git log --all --reverse -S'| Implementation |'` and `-S'| Planning |'`.

What matched: *Scope* item 8. Each new case pins its *Scope* item and could fail against the old text, as the third prose paragraph above reads. No new case duplicates one of its group in `tests/behaviour/test_waiver_decided_at_start.py` or `tests/behaviour/test_the_inspector_inspects.py`. The test files declare no `TARGET`. Read.

What matched: `## Removes`. The old crafter stop and its sentence on the rung are gone from `agents/crafter.md`, the example of a session that framed the work itself is gone from `lib/routing.py`, and the **Planning** bullet's clause is narrowed. The clause `or chosen` that the diff also took out is part of finding 1. Read.

What matched: `## Rule changes` reads `nothing`, and `git diff --stat origin/release/next...HEAD -- docs` lists no file. `docs/method/iadd.md:21` and `docs/running/the-agent-set.md:272` hold as they stand. Executed and read.

What matched: the fold at `55b2ab90d`. `frame/design.md` *Grounding* and `frame/plan.md` *Overlap with the release* cite no commit of another work item's branch, and `tests/text/test_a_cited_commit_outlives_the_squash.py` passed in the narrow run. *Scope* item 4 names the paragraph of `skills/implement/SKILL.md` *4* that the build narrowed. Executed and read.

What matched: `routing.md`, `frame/questions.md`, the `gaps.md` `## Not verified` row naming the orchestrator for the broad run, and both `changelog.md` bullets and its *Process changes* row agree with the target. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite and the broad gate over the tree at `55b2ab90d`; this round ran only the narrow files below, so the label stays `unverified` | `gaps.md` `## Not verified` | the orchestrator, by its broad run |
| Owlery's routing of #963, #964 and #969 and its inspectors' notes, which *Grounding* carries as the issue's account | `frame/design.md:22` | the repository owner, from Owlery's tree |
| Whether a spawned `agentic:crafter` or `agentic:inspector` follows the new step 4; a spawn reads the last release's definitions, so no run before the release reads the tree's text | `frame/plan.md:32` | the orchestrator, after the release that carries the work |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/lib/test_routing.py tests/text/test_a_cited_commit_outlives_the_squash.py tests/text/test_the_rules_have_one_owner.py -q` | exit 0, 252 passed |
| `git grep -n -F "under every answer" -- skills agents docs` | `skills/implement/orchestration.md:592` and `skills/implement/routing-question.md:157` |
| `git grep -n -i -E "failure direction\|prompt budget\|block more\|blocks more\|withholds more" -- agentory/threads/1796769428-a-crafter-on-an-issue-as-frame-has-no-answer` | no line, exit 1 |
| `grep -c 'frame/design.md'` and `grep -c '## Phases'` over each file `git grep -l -F '\| Implementation \| crafter \|' -- evals` listed | the ten crafter, inspector and proofer scaffolds hold both; the six framer scaffolds hold neither |
