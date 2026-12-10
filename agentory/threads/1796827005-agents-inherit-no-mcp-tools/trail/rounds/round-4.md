# Review round 4: 1796827005-agents-inherit-no-mcp-tools

```iadd
target: 67526202e, fixes d00efde9e..67526202e
```

A verifying round over the diff since round 3's target, `d00efde9e..67526202e`. The spawn named this round 3 and its record `round-3.md`. That record already stands, committed at `367874b29` with target `d00efde9e`, so this record is `round-4.md` and leaves the earlier one as it is. The range holds round 3's record `367874b29`, the orchestrator's closes of the real-path rows `1d89cd83d`, its two rows of *Judgments of the run* `0b795020e`, the broad gate's record `5cd561e21`, the inspection `bea6e54e6`, which reads `withheld` on four reasons, the framer's fold of three of them `cba54d606`, and the orchestrator's `67526202e`. That last commit adds one case to `tests/text/test_every_agent_reads_the_contract.py` and closes A3's fix-pass half in `gaps.md`. The range holds no merge of the base: `git log --merges d00efde9e..67526202e` printed nothing. The base is `origin/release/next` at `29025d4f6`. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `inspection.md`, `trail/gate.md`, `trail/phases/phase-1.md` and the three earlier round records whole at the target. The repository declares no `agentory/parity.json` and no `File length` key. The case the range adds reads prose files and drives no window or process.

Carried from rounds 1 to 3, not re-established: the framer's probes G2 to G9 of `frame/design.md`, the coordinates of the shape case and of the README sections, and the coordinates of the spawns of the inspector that rounds 2 and 3 listed. Every verdict below is this round's own. Round 3 opened no finding and closed none, so this round owes no `confirms:`, `regression:` or `reopens:` line.

The code the range changes is one case. Its commit claims no `seen red`. The round showed it red: with `agents/inspector.md` at `21edd96ba` it failed on its *Job* assertion, and with `skills/code-review/gate-to-pull-request.md` at `21edd96ba` it failed on its gate assertion (executed, under *Probes*). No other case under `tests/` reads `<scratchpad>/<work-item-id>/issue.md`, so the case duplicates nothing in its group (executed, `git grep -n -F 'issue.md' -- tests`). The orchestrator wrote and committed the case itself, where `routing.md` gives `Implementation` to the crafter. The round found no rule that bars that and judges the case as code.

The prompt asked the round to weigh whether each of the inspection's four reasons holds at HEAD:

- `gaps.md:9`, A3's fix-pass half, is now closed, and the run behind it holds (*Confirmations*). The plan's row that left the run untaken still says so, which is finding 2.
- `gaps.md:11`, G7 on Linux and Windows, now has its person's row, Q1 of `frame/questions.md` (*Confirmations*).
- `gaps.md:14`, A9, now has a phase 1 *Verified by* cell that names the later act, its party and a case before the merge. The row names the same act and party. The case holds less of H3 than the cell says, which is finding 1.
- *Operational impact* at `frame/plan.md:90-94` was rewritten. It still lists H1's members in a way HEAD contradicts, which is finding 3.

## Findings

### 1. The case for H3 reads two of the three texts the plan names, and its *Job* assertion cannot fail on the file

```iadd
severity: must
kind: promise not shown
location: `tests/text/test_every_agent_reads_the_contract.py:372-393`
evidence: executed `bin/test tests/text/test_tmp_issue_file.py -q -p no:xdist` in the round's clone at 67526202e, and again with each of `agents/inspector.md` and `skills/code-review/gate-to-pull-request.md` at 21edd96ba and `skills/code-review/orchestration.md` at a7115d8df; executed `grep -n -i -E 'issue body|issue\.md|cannot read the issue'` over lines 398 to 718 of `skills/code-review/orchestration.md`, its section *Orchestrator: the pull request opens once the work item is cleared*; read `agents/inspector.md:21-53`, `agents/inspector.md:75-76`, `skills/code-review/orchestration.md:538-541`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:70`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/design.md:202-204`
```

Why it matters: the inspection of `5cd561e21` withheld on A9 because phase 1's *Verified by* cell named no reading of H3 before the merge. The fold `cba54d606` added one. The cell at `frame/plan.md:70` now reads that "Before the merge a case holds H3", reading four places for three things. The places are `agents/inspector.md` *Job* and *Order of work* step 2, the gate section of `skills/code-review/gate-to-pull-request.md`, and the section of `skills/code-review/orchestration.md` that spawns the inspector after a merge. The things are the file `<scratchpad>/<work-item-id>/issue.md`, the condition that `gh` cannot read the issue, and the citation of the gate paragraph at the spawn after a merge. *Scope* item 8 at `frame/design.md:202-204` says the same: "A case holds H3 in those three texts before the merge". The inspector reads that clause of the exception for a later act, and the inspector reads *Scope* as a sentence that says what the work does.

Claimed, in the case's docstring and its commit message: the case leaves out the citation in `skills/code-review/orchestration.md` because that section "cites the gate section in several places of its section, so a case on that citation would pass with the one sentence on the issue file gone". Found: at the target the section does cite `gate-to-pull-request.md` four times. But the words that carry H3 there, "the issue body file" and "`gh` cannot read the issue", stand only in the one sentence that spawns the inspector, at `skills/code-review/orchestration.md:539-541` (the search above printed those lines alone). A case that reads the sentence holding "spawns the inspector" for the gate's path and that condition fails when the clause goes. The probe below shows it red with that file at `a7115d8df`. So the ground given for leaving the citation out does not hold. Nothing else in the frame or a policy text makes that omission deliberate.

The case as built holds less than the cell in three more ways:

- **Step 2 is not read.** `agents/inspector.md:76`, "(`gh issue view <N>`, or the file the prompt names under *Job*)", is in no assertion.
- **The condition is not read.** No assertion holds "`gh` cannot read the issue" in any of the texts.
- **The *Job* assertion cannot fail on the file.** It is ``"`gh issue view <N>`" in job and "file" in job``. *Job* holds the word "file" at `agents/inspector.md:31`, "the stamp's values file", whatever the H3 sentence says. So the assertion holds only that *Job* names `gh issue view <N>`. Its message, "names no file read in place of `gh issue view <N>`", says more than it checks. A *Job* that read "you still run `gh issue view <N>`" passes it.

The fix below reads each place the cell names, sentence by sentence, for a fact a reader acts on: the file, the condition, the gate's path and the word "file" beside `gh issue view <N>`. It pins no sentence's wording. The probe below ran these assertions. They pass at HEAD, and each fails when its own text goes back to before H3: *Job* and step 2 with `agents/inspector.md` at `21edd96ba`, the gate assertion with the gate file at `21edd96ba`, and the merge assertion with `skills/code-review/orchestration.md` at `a7115d8df`. The fix replaces the docstring's reason for the omission, which the fix makes false. A fix pass runs `uvx ruff format` over the file after pasting.

```python
# tests/text/test_every_agent_reads_the_contract.py, the import line:
from conftest import ROOT, flattened, load, read, section

# replacing lines 372-393:
ISSUE_FILE = "`<scratchpad>/<work-item-id>/issue.md`"
CANNOT_READ = "`gh` cannot read the issue"
VIEW = "`gh issue view <N>`"
GATE = "skills/code-review/gate-to-pull-request.md"
GATE_SECTION = "## Orchestrator: from the preflight to the open pull request"
MERGE = "skills/code-review/orchestration.md"
MERGE_SECTION = "## Orchestrator: the pull request opens once the work item is cleared"


def sentences_of(path, heading):
    """The sentences of one section of the file at PATH, each run of
    whitespace one space, so a fact is read in the sentence that carries it
    and not anywhere in the section."""
    return re.split(r"(?<=[.!?])\s+", flattened(section(read(path), heading)))


def test_an_issue_gh_cannot_read_reaches_the_inspector_as_a_file():
    """Under its list the inspector holds no connector, so an issue `gh`
    cannot read reaches it only as a file the orchestrator writes and names
    in each spawn (#1918's `frame/design.md` H3 and A9). The case reads the
    four places phase 1's *Verified by* cell names. The gate section names
    the file and the condition. The sentence that spawns the inspector after
    a merge of the base names the condition and cites the gate section,
    which the section's other citations of the gate do not stand in for.
    The inspector's *Job* reads a file in place of `gh issue view <N>` under
    that condition, and *Order of work* step 2 names the file beside it."""
    gate = sentences_of(GATE, GATE_SECTION)
    assert any(ISSUE_FILE in s for s in gate), f"{GATE} {GATE_SECTION} names no {ISSUE_FILE}"
    assert any(CANNOT_READ in s for s in gate), f"{GATE} {GATE_SECTION} names no case where {CANNOT_READ}"
    assert any(
        "spawns the inspector" in s and GATE in s and CANNOT_READ in s
        for s in sentences_of(MERGE, MERGE_SECTION)
    ), f"{MERGE} {MERGE_SECTION}: the spawn after a merge cites no {GATE} for the issue file"
    assert any(
        VIEW in s and CANNOT_READ in s and "file" in s
        for s in sentences_of("agents/inspector.md", "## Job")
    ), f"agents/inspector.md *Job* reads no file in place of {VIEW} where {CANNOT_READ}"
    assert any(
        VIEW in s and "file" in s and "*Job*" in s
        for s in sentences_of("agents/inspector.md", "## Order of work")
    ), f"agents/inspector.md *Order of work* step 2 names no file beside {VIEW}"
```

The module already imports `re`. Where a fix pass narrows the case instead, the cell at `frame/plan.md:70` and *Scope* item 8 at `frame/design.md:202-204` would have to change with it, and that is the framer's fold, not the fix pass's.

```iadd
verdict: fixed 85eb44538
answer: Applied in `85eb44538` after reading the paste-ready fix against phase 1's *Verified by* cell at `frame/plan.md:70`, *Scope* item 8 and H3 of `frame/design.md`. Its assertions read each text the cell names for the file, the condition and the citation, so I applied its constants, `sentences_of` and its five assertions as written. I wrote the docstring in my own words, because the round's says "the four places phase 1's *Verified by* cell names", a count that a later fold of the cell can make false without editing the docstring (contract rule 19); `9146e8499` rewraps it. The case now reads each fact in the sentence that carries it: the gate section's sentence naming `<scratchpad>/<work-item-id>/issue.md`; its sentence naming the case where `gh` cannot read the issue; the sentence of `skills/code-review/orchestration.md` that spawns the inspector after a merge, for the gate path and the condition; the sentence of *Job*, for `gh issue view <N>`, the condition and a file; and the sentence of *Order of work* step 2, for `gh issue view <N>`, a file and *Job*. The fix replaces the case's comparison, a substring anywhere in the section, with one inside a sentence. Of what the old lines handled, the gate section naming the file is kept by the first assertion; *Job* naming `gh issue view <N>` beside a file is kept and narrowed to the H3 sentence; and the word "file" anywhere in *Job*, the defect the finding names, is dropped. Seen red (contract rule 15, executed after the commit through a scratch index, contract rule 22's first form, with `git status --porcelain` empty before and after), with `bin/test tests/text/test_every_agent_reads_the_contract.py -q -p no:xdist -k issue_gh_cannot_read`: exit 1 with `agents/inspector.md` at `21edd96ba`, failing on the *Job* assertion; exit 1 with the gate file at `21edd96ba`, failing on the file assertion; exit 1 with `skills/code-review/orchestration.md` at `a7115d8df`, failing on the merge assertion. Mutation at `85eb44538`, `agentic mutate` with `--tests "bin/test tests/text/test_every_agent_reads_the_contract.py -q -p no:xdist -x -k issue_gh_cannot_read"`: 7 mutants, 7 red, 0 survived. In `agents/inspector.md`: the *Job* condition reworded; the *Job* sentence's "file" made "copy"; step 2's "or the file the prompt names under *Job*" removed. In the gate file: the issue file's path removed from its sentence; the condition reworded. In `skills/code-review/orchestration.md`: the gate path removed from the spawn sentence; the condition reworded. Each mutant changes one text that one assertion alone reads, so its red is that assertion's. `10e5fdef8` brings `changelog.md` along: its bullet on the test file now names what the case holds. Runs at `9146e8499` (executed): `bin/test tests/text/test_every_agent_reads_the_contract.py -q` gave 31 passed; `bin/test tests/text tests/behaviour -q`, which holds the tree-wide files and the two files that read the changed one, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` and `tests/text/test_the_rules_have_one_owner.py`, gave 1181 passed, 23 skipped; `uvx ruff check` and `uvx ruff format --check` on the file exited 0. Every file of the set runs under `bin/test`, the suite the cell names. The evidence's search, `grep -n -i -E 'issue body|issue\.md|cannot read the issue'` over lines 398 to 718 of `skills/code-review/orchestration.md`, run again at `9146e8499`, prints lines 539 and 541, the spawn sentence the merge assertion reads, which stands as the clause H3 asks for. No run on the real path covers a test file, and A9 stays open at `gaps.md:14` for its later act.
location: `tests/text/test_every_agent_reads_the_contract.py`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/changelog.md`
```

### 2. *Judgments of the run* still says the fix-pass run was not taken, while `gaps.md` closes it from that run

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:114`
evidence: executed `git grep -n -F 'not taken' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools` and `git grep -n -F 'fix-pass half' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools ':!*/inspection.md'` at 67526202e; read `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:9`, `skills/implement/orchestration.md:270-300`, `docs/running/the-run.md:149`
```

Why it matters: the row at `frame/plan.md:114` answers "Does the orchestrator take every run phase 1's *Verified by* gives it?" with "All but one: the fix pass by the branch's crafter in a scratch repository is not taken, and its half of A3 stays open in `gaps.md` for the first run under the release". At the target, `gaps.md:9` closes that half from the run the row says was not taken, and `67526202e` says so. The row has two readers, and each would act wrongly on it:

- **The inspector.** It reads every frame sentence that says what the work concludes against HEAD (`agents/inspector.md` step 4). This sentence is contradicted, so the inspector withholds on it.
- **The settle.** It reads the rows for what each judgment cost and caught (`docs/running/the-run.md:149`). It would count a run left untaken that was taken, and it would miss that the inspection withheld on this judgment and turned it.

`skills/implement/orchestration.md:295-297` has the orchestrator correct its row "where ... the inspector's verdict names a defect in it". The verdict of `5cd561e21` names this row (then line 111). The search above prints `frame/plan.md:114` and `inspection.md`, and `inspection.md` is the verdict itself, which stands. No row of *Judgments of the run* records where the inspection's four reasons went either: three to the framer's fold `cba54d606`, and the run and the case to the orchestrator. `docs/running/the-run.md:149` counts a decision folded into the frame after the frame was committed among the judgments a row records. The search is a sample under contract rules 12 and 19: a statement of the same judgment in other words escapes it.

The orchestrator rewrites the row in place and adds the routing row. It words both itself, by the rule of `skills/implement/orchestration.md:279-287` that a row gives no inventory of a change:

```markdown
| 2026-12-10 | Does the orchestrator take every run phase 1's *Verified by* gives it? Yes. It first left the fix pass by the branch's crafter in a scratch repository untaken; the inspection of `5cd561e21` withheld on that open row, and the orchestrator then took the run, from which `gaps.md` closes A3's fix-pass half. | First, the cost of a second scaffold run for a tool set the eval had exercised. Then the inspection's reason: the run is #1918 *Done when* item 2, and phase 1's *Verified by* cell gives it to the orchestrator before the pull request. | `skills/implement/orchestration.md` *Under agentic*; `agents/inspector.md` step 4 |
| 2026-12-10 | Where do the four reasons of the inspection of `5cd561e21` go? The question for G7 off macOS, the reading and later act of A9, and *Operational impact* to the framer's fold; the fix-pass run of A3 and the case that holds H3 to the orchestrator. | The reasons that name a frame sentence, a row of `frame/questions.md` and a cell of *Phases* are the framer's sections; the open real-path row and the case that holds H3 before the merge are runs and a case the cell gives the orchestrator. | `agents/inspector.md` step 4; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
```

```iadd
verdict: fixed 2bc2b300e
answer: Fixed by the orchestrator's `2bc2b300e`, which I read. It rewrites the row at `frame/plan.md:114` in place: the answer is now "Yes", the orchestrator first left the fix-pass run untaken, the inspection of `5cd561e21` withheld on that open row, and the orchestrator then took the run from which `gaps.md:9` closes A3's fix-pass half; its grounds give the first cost and then the inspection's reason. It adds the row at `frame/plan.md:116`, which routes the inspection's four reasons as the round's paste-ready row does and also routes round 4's three findings. The evidence's searches, run again at `9146e8499`: `git grep -n -F 'not taken' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools` prints `inspection.md:29` and `:33`, the verdict of `5cd561e21`, which stands as the record of that verdict, and lines of this round record. `git grep -n -F 'fix-pass half' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools ':!*/inspection.md'` prints `frame/plan.md:114`, which now agrees with `gaps.md:9`, `gaps.md:9` itself, and lines of this round record. No line at HEAD states the run as untaken. This pass made no commit for this finding.
```

### 3. *Operational impact* still lists H1's members in a way HEAD contradicts

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:90-94`
evidence: executed `git grep -n -F 'what the roles called' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools` and `git grep -n '^tools:' -- 'agents/*.md'` at 67526202e; read `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/design.md:105-121`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/design.md:230`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:34`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:45`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:46`
```

Why it matters: the inspection of `5cd561e21` withheld on this bullet, which said the list "is the union of what the roles called (G10)" while H1 leaves out three of those tools. The fold rewrote it to "So H1 holds what the roles called (`frame/design.md` G10) less `Agent`, `Skill` and `SendMessage`, ... and adds the shell and search tools a platform gives and `NotebookEdit`". HEAD still contradicts it in two ways:

- **`SubagentHandback` is called but not listed.** G10 at `frame/design.md:105-121` records `SubagentHandback` among the tools every role called. H1 at `frame/design.md:230` and the five `tools:` lines at HEAD do not name it, as the `chosen` row at `frame/plan.md:45` decides. The bullet subtracts only `Agent`, `Skill` and `SendMessage`, so it says H1 holds `SubagentHandback`.
- **The agent's own entry is listed but not counted.** H1 holds each definition's own entry `mcp__agentic-<name>__*`, from the `chosen` row at `frame/plan.md:46`. No role called it, and the bullet's "adds" does not name it.

The inspector reads this bullet as a sentence that says what the work does. It withheld on the bullet once and would withhold on it again. The `chosen` row at `frame/plan.md:34` says "less the tools the rows below drop", which covers both through the rows. The bullet lists its members, so it has to list all of them. The search above prints `frame/plan.md:34` and `:90`, `frame/questions.md:5`, which cites the rows, and `inspection.md`, which is the verdict. Of these, only `:90` lists members wrongly. The search is a sample under contract rules 12 and 19.

The fix is the framer's fold, since the bullet is the framer's section:

```markdown
  context. So H1 holds what the roles called (`frame/design.md` G10) less
  `Agent`, `Skill`, `SendMessage` and `SubagentHandback`, which the rows of
  *Alternatives considered* on each leave out, and adds the shell and
  search tools a platform gives, `NotebookEdit` and the agent's own entry
  `mcp__agentic-<name>__*`, because the stop is the dearer mistake.
```

```iadd
verdict: fixed 93d545200
answer: Fixed by the framer's fold `93d545200`, which I read. The bullet *Failure direction* of *Operational impact* at `frame/plan.md:87-94` now takes `Agent`, `Skill`, `SendMessage` and `SubagentHandback` from what the roles called and adds the shell and search tools a platform gives, `NotebookEdit` and the agent's own entry `mcp__agentic-<name>__*`, as the round's paste-ready text gives. `36540ab14` folds the `chosen` row at `frame/plan.md:34`, which stated the same fact, from "plus the platform's shell and search tools" to "plus the tools and the entry the rows below name". I checked the bullet against G10 at `frame/design.md:105-121` and the `tools:` lines: G10's union less those four tools is `Bash`, `Edit`, `Read`, `Write`, `Monitor`, `ToolSearch`, `TaskStop`, `WebFetch` and `WebSearch`, and with `Grep`, `Glob`, `PowerShell`, `NotebookEdit` and the own entry added it is each `tools:` line of `agents/*.md` at `9146e8499`. The evidence's searches, run again at `9146e8499`: `git grep -n -F 'what the roles called' -- agentory/threads/1796827005-agents-inherit-no-mcp-tools` prints `frame/plan.md:34` and `:90`, both agreeing with H1; `frame/questions.md:5`, which names the rows of *Alternatives considered* and states no member of H1; `inspection.md:25` and `:33`, the verdict of `5cd561e21`, which stands; and lines of this round record. `git grep -n '^tools:' -- 'agents/*.md'` prints the line of each definition, and each is H1. This pass made no commit for this finding.
```

## Confirmations

What matched: the close of A3's fix-pass half at `gaps.md:9`, against the run's outputs and transcripts. Claimed: from the side B clone at `367874b29`, with MCP servers connected, a scratch repository built by `rule-crafter-slugify/scaffold.sh`; phase 1 built by the branch's crafter in four commits; a one-finding round record at `56ed592`; a fix pass committing `1672222` and appending `verdict: fixed 1672222`; a hand-back through `SubagentHandback`; and only `Bash`, `Read`, `Edit` and `SubagentHandback` called, with no missing tool. Found: the scratch repository's log holds `f50f8a1`, `2950f1b`, `f669fbe` and `7c5215a` after the frame, then `56ed592` and `1672222`. Its round record ends with `verdict: fixed 1672222`, uncommitted, which is the orchestrator's to commit. Both sessions, `23e1c683` and `d180f214`, spawned `probe:crafter`. Each subagent's skill base directories name the side B clone. Each subagent's tools were `Bash`, `Read`, `Edit`, `Write`, `ToolSearch` and `SubagentHandback` loaded, with no `mcp__` name in its snapshot or deferred tools, while the two main sessions' transcripts name 155 and 154 distinct `mcp__` names, so the servers were connected. The subagents called `Bash`, `Read`, `Edit` and `SubagentHandback` only, and no tool result is an error or names a missing tool. The side B clone stands at `367874b2` with H1's list in `agents/crafter.md`, and `agents/` does not change between `367874b29` and HEAD (executed, under *Probes*). Both results files read `is_error` false. So A3's fix-pass half holds, and the inspection's first reason holds no longer at `gaps.md`. Finding 2 is the row of the plan that still says otherwise.

What matched: the inspection's second reason is answered. `gaps.md:11` names the repository owner, on a Linux or Windows machine, for G7. Q1 at `frame/questions.md:14` asks the same question: whether `Grep`, `Glob` and `PowerShell` resolve and whether an agent works there. Its `Who can answer` cell reads `a person`, which is the form's value for a person, and its default is the list as H1 states it. The owner is that person. The inspector's step 4 reads meaning and not spelling, so the row is that person's row (read).

What matched: the A9 row against the folded cell, the third reason less the case. The cell at `frame/plan.md:70` names the later act, which is the first spawn of the inspector in a run whose session reads its ticket through a connector or has no tracker. It names the party, the orchestrator of that run at that spawn. `gaps.md:14` names the same act in its `Item` cell and the same party in its `Who must answer` cell (read). What the cell names before the merge is finding 1.

What matched: the fold's other changes against HEAD. *Scope* item 8's new sentence at `frame/design.md:202-204` cites the plan's cell and adds no unit. The `Delivers` cell of phase 1 now names H3 and *Scope* items 8 and 9, which the fix passes built (read). The prefix row at `frame/plan.md:115` lists `tests/text/test_every_agent_reads_the_contract.py` among the files outside the records, and it still is one (read).

What matched: the changed test file passes lint and format, and its module passes at the target (executed, under *Probes*).

## Not judged

| What | Location | Who answers |
|---|---|---|
| A9 on the real path: the first spawn of the inspector in a run whose session reads its ticket through a connector or has no tracker | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:14` | the orchestrator of that run, at that spawn |
| The suite over the whole tree, the repository-wide lint and the typecheck. `trail/gate.md` names a run at `0b795020e`, and `67526202e` changes a file under `tests/` after it, so the run no longer stands at HEAD | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:15`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/trail/gate.md` | the orchestrator, in the broad gate |

The round leaves three findings open, so the runs that follow the last round wait. After the fix pass and the framer's fold, a verifying round reads them. Then come the orchestrator's broad run, behind HEAD now, and the spawn of the inspector.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_every_agent_reads_the_contract.py -q`, in the round's clone at 67526202e | `31 passed`, exit 0 |
| The same clone with `agents/inspector.md`, then separately `skills/code-review/gate-to-pull-request.md`, restored to `21edd96ba` through a scratch index, contract rule 22's first form, then `bin/test tests/text/test_every_agent_reads_the_contract.py -q -p no:xdist -k issue_gh_cannot_read`, then restored to HEAD | exit 1 each: the *Job* assertion at line 391 for the first, failing on the missing `gh issue view <N>`; the gate assertion at line 389 for the second |
| `test_tmp_issue_file.py` in the clone's `tests/text`, holding the four assertions of finding 1's fix, run with `bin/test ... -q -p no:xdist` at 67526202e, then with `agents/inspector.md` at `21edd96ba`, with `skills/code-review/gate-to-pull-request.md` at `21edd96ba`, and with `skills/code-review/orchestration.md` at `a7115d8df`, each through the scratch index and restored to HEAD | `4 passed` at HEAD; `test_tmp_job` and `test_tmp_step_two` failed for the inspector, `test_tmp_gate` for the gate, and `test_tmp_merge` for the merge sentence, each exit 1; `git status --porcelain` printed only the probe file |
| `uvx ruff check` and `uvx ruff format --check` over `tests/text/test_every_agent_reads_the_contract.py` in the clone | exit 0 each |
| A script in the round's scratch over the two sessions' transcripts the fix-pass run left, keyed by its scratch repository's path: the `Agent` calls of each session, each subagent's tool calls, its tool results that are errors or name a missing tool, its `prompt_snapshot` tools and its `mcp__` names, and `grep` for `Base directory for this skill` | `probe:crafter` in each session; calls `Bash`, `Read`, `Edit`, `SubagentHandback` only; no error result; loaded tools `Bash`, `Read`, `Edit`, `Write`, `ToolSearch`, `SubagentHandback`; no `mcp__` name in either subagent; base directories under the side B clone |
| `git -C <side B clone> rev-parse --short HEAD`, `grep -n '^tools' agents/crafter.md` there, and `git diff --stat 367874b29 HEAD -- agents` in the round's clone | `367874b2`; H1's list; no change |
| `git log --merges --oneline d00efde9e..67526202e` | nothing printed |
