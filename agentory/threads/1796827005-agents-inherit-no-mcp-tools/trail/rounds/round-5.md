# Review round 5: 1796827005-agents-inherit-no-mcp-tools

```iadd
target: 1549dc9cb, fixes 67526202e..1549dc9cb
```

A verifying round over the diff since round 4's target, `67526202e..1549dc9cb`. The range holds these commits:

- `e7741fd3f`, the round 4 record.
- `2bc2b300e`, the orchestrator's rows of *Judgments of the run* (finding 2).
- `93d545200` and `36540ab14`, the framer's fold (finding 3).
- `85eb44538`, `10e5fdef8` and `9146e8499`, the fix pass by a fresh crafter: the case, `changelog.md` and the case's docstring (finding 1).
- `1549dc9cb`, round 4's record with its three close blocks.

The range holds no merge of the base: `git log --merges --oneline 67526202e..1549dc9cb` printed nothing. The base is `origin/release/next` at `29025d4f6`. The range changes four files: `tests/text/test_every_agent_reads_the_contract.py`, `frame/plan.md`, `changelog.md` and `trail/rounds/round-4.md` (executed, `git diff --stat`). The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `inspection.md`, `trail/gate.md`, `trail/phases/phase-1.md` and the four earlier round records whole at the target. The repository declares no `agentory/parity.json`, no `File length` key and no `Pact` key. The case the range changes reads prose files and drives no window or process.

Carried from rounds 1 to 4, not re-established: the framer's probes G2 to G9 of `frame/design.md`, the coordinates of the shape case and of the README sections, and the coordinates of the spawns of the inspector that rounds 2 and 3 listed. Every verdict below is this round's own. No earlier finding stands `deferred`.

The code this round reviews is the one case `85eb44538` rewrote, `test_an_issue_gh_cannot_read_reaches_the_inspector_as_a_file`, with its new helper `sentences_of` and its constants. Its group is the other cases of `tests/text/test_every_agent_reads_the_contract.py`. No other case under `tests/` reads the issue file, as round 4's search found, and this range adds no case, so the case duplicates nothing.

## Findings

None.

## Confirmations

```iadd
confirms: round-4#1
```
What holds: the case now reads every place and every fact phase 1's *Verified by* cell at `frame/plan.md:70` names. Claimed in the close: the case reads each fact in the sentence that carries it. The places are the gate section, the spawn sentence after a merge, *Job* and step 2, and the facts are the file, the condition and the citation. Found at `tests/text/test_every_agent_reads_the_contract.py:372-419` (the constants from line 372, the case from line 388), the case asserts five things:

- some sentence of the gate section names `<scratchpad>/<work-item-id>/issue.md`;
- some sentence of the gate section names "`gh` cannot read the issue";
- one sentence of `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* holds "spawns the inspector", the gate's path and the condition;
- one sentence of *Job* holds `gh issue view <N>`, the condition and "file";
- one sentence of *Order of work* holds `gh issue view <N>`, "file" and "*Job*" (read).

The sentences each assertion matches at the target were printed by a scratch script that calls the case's own `flattened`, `section` and `read` (executed, under *Probes*). The gate's file and condition stand in one sentence at `skills/code-review/gate-to-pull-request.md:131-136`. The merge assertion matches only the spawn sentence at `skills/code-review/orchestration.md:539-541`. The section's other sentences that cite the gate do not name the condition. The *Job* assertion matches the H3 sentence at `agents/inspector.md:40-43`. The step 2 assertion matches `agents/inspector.md:75-76`.

Round 4's finding listed four gaps, and each is answered:

- the citation at the spawn after a merge is read;
- step 2 is read;
- the condition is read;
- the word "file" now has to stand in the H3 sentence itself, and not in "the stamp's values file" at `agents/inspector.md:31`.

A *Job* that loses the H3 sentence and says "you still run `gh issue view <N>`" now fails, since no remaining sentence holds the condition, a file and the command together.

The round showed each assertion able to fail (executed, under *Probes*). With `agents/inspector.md` at `21edd96ba`, the case failed on the *Job* assertion. With the gate file at `21edd96ba`, it failed on the file assertion. With `skills/code-review/orchestration.md` at `a7115d8df`, it failed on the merge assertion. The two assertions the old texts do not reach first were shown red by a mutant each. Step 2's "or the file the prompt names under *Job*", with "file" made "text", failed on the step 2 assertion. The gate sentence's condition, reworded to "the tracker is outside", failed on the condition assertion.

The fix replaced how the case decides, a substring anywhere in a section, with a substring inside one sentence, so the round read the close's list of what the old lines handled. The list is whole. The old lines decided whether the gate section names the file, which the first assertion keeps. They also decided whether *Job* names `gh issue view <N>` and "file", which the *Job* assertion keeps and narrows to one sentence. Splitting into sentences cannot hide the file's path, which holds no sentence end. The close reports the mutation run as 7 mutants, 7 red, 0 survived, which `fix-4/mutate-*.txt` under the run's scratch shows as 3, 2 and 2 red. That score says the case is tested, not that it is safe. The defect is no race, and round 4's finding carries no `recurs:` line, so no further list was owed.

`changelog.md:7`, which `10e5fdef8` rewrote, names what the case holds. It agrees with the five assertions (read). The test file passes `uvx ruff check` and `uvx ruff format --check`, and its module passes at the target (executed, under *Probes*).

```iadd
confirms: round-4#2
```
What holds: the row of *Judgments of the run* at `frame/plan.md:114` now says the orchestrator first left the fix-pass run untaken and took it after the inspection of `5cd561e21` withheld. This agrees with `gaps.md:9`, which closes A3's fix-pass half from that run. The row at `frame/plan.md:116` records where the inspection's four reasons went and where round 4's three findings went. The range shows that routing: the framer's fold `93d545200` and `36540ab14`, the orchestrator's rows `2bc2b300e`, and the fix pass `85eb44538` to `9146e8499` (read). Round 4's searches, run again at the target, print no line that says the run is untaken. `git grep -n -F 'not taken'` prints only `inspection.md:29` and `:33`, the verdict of `5cd561e21`, which stands as that verdict's record, and lines of round 4's record. `git grep -n -F 'fix-pass half'` outside `inspection.md` prints `frame/plan.md:114`, `gaps.md:9` and round 4's lines (executed). These searches are a sample under contract rules 12 and 19: a sentence that states the same judgment in other words escapes them.

```iadd
confirms: round-4#3
```
What holds: *Operational impact* *Failure direction* at `frame/plan.md:87-94` now lists H1's members as HEAD holds them. It takes `Agent`, `Skill`, `SendMessage` and `SubagentHandback` from G10's union. That leaves `Bash`, `Edit`, `Read`, `Write`, `Monitor`, `ToolSearch`, `TaskStop`, `WebFetch` and `WebSearch`. The bullet then adds the platform's shell and search tools `Grep`, `Glob` and `PowerShell`, plus `NotebookEdit` and the entry `mcp__agentic-<name>__*`. The result is each of the five `tools:` lines `git grep -n '^tools:' -- 'agents/*.md'` printed (executed), and H1 at `frame/design.md:230` (read). The `chosen` row at `frame/plan.md:34`, which `36540ab14` folded, now reads "less the tools the rows below drop, plus the tools and the entry the rows below name". The rows below drop `Agent`, `Skill`, `SendMessage` and `SubagentHandback`, and they name `ToolSearch`, `Grep`, `Glob`, `PowerShell`, the reserved server name and `NotebookEdit` (read, `frame/plan.md:38-59`). `git grep -n -F 'what the roles called'` prints `frame/plan.md:34` and `:90`, both agreeing with H1. It also prints `frame/questions.md:5`, which cites the rows and states no member, plus the verdict of `5cd561e21` and round 4's lines (executed). The search is a sample under contract rules 12 and 19.

What matched: the rest of the frame at the target. The range changes no line of `frame/design.md`, `frame/questions.md` or `gaps.md`. The *Compatibility* bullet at `frame/plan.md:102-105` and the prefix row at `frame/plan.md:115` still agree with the tree (read).

Two limits of the case are left as no finding, since the cell at `frame/plan.md:70` asks the case for the file, the condition and the citation, and not for these.

- The *Job* assertion holds three words in one sentence, not their relation. A sentence with the condition and a file that told the inspector to run `gh issue view <N>` anyway would pass. The assertion's message and the docstring say "in place of", at `tests/text/test_every_agent_reads_the_contract.py:397` and `:415`.
- The gate sentence that writes the body, "Before each such spawn, write the issue body there", at `skills/code-review/gate-to-pull-request.md:137-139`, is in no assertion (read).

The docstring's sentence that the section's other citations of the gate "stand in no sentence that names the condition", at `tests/text/test_every_agent_reads_the_contract.py:394-396`, is true at the target (executed, under *Probes*). It states a universal that a later edit of that section could make false. Even then the merge assertion would still need "spawns the inspector" in the same sentence, so the guard would hold.

## Not judged

| What | Location | Who answers |
|---|---|---|
| A9 on the real path: the first spawn of the inspector in a run whose session reads its ticket through a connector or has no tracker | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:14` | the orchestrator of that run, at that spawn |
| The suite over the whole tree, the repository-wide lint and the typecheck. `trail/gate.md` names a run at `0b795020e`, and `67526202e` and `85eb44538` change a file under `tests/` after it, so that run no longer stands at HEAD. The suite stays `unverified` | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:15`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/trail/gate.md` | the orchestrator, in the broad gate |

This round leaves nothing open. What comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the spawn of the inspector after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_every_agent_reads_the_contract.py -q`, in the round's clone at 1549dc9cb with a copy of the worktree's `.venv` | `31 passed`, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` over `tests/text/test_every_agent_reads_the_contract.py` in the clone | exit 0 each |
| `agents/inspector.md` and `skills/code-review/gate-to-pull-request.md` each at `21edd96ba`, then `skills/code-review/orchestration.md` at `a7115d8df`, one at a time through a scratch index, contract rule 22's first form, each followed by `bin/test tests/text/test_every_agent_reads_the_contract.py -q -p no:xdist -k issue_gh_cannot_read` and a restore to HEAD | exit 1 each: the *Job* assertion at line 412, the file assertion at line 400 and the merge assertion at line 406. `git status --porcelain` printed nothing before and after |
| In the clone, step 2's "or the file the prompt names under *Job*" made "or the text the prompt names under *Job*", the same command, then `git restore` | exit 1 on "*Order of work* step 2 names no file beside `gh issue view <N>`" |
| In the clone, the gate sentence's "`gh` cannot read the issue" made "the tracker is outside", the same command, then `git restore` | exit 1 on "names no case where `gh` cannot read the issue"; `git status --porcelain` printed nothing after |
| A scratch script calling the case's `flattened`, `section` and `read` from `tests/conftest.py`, splitting each of the four sections as `sentences_of` does and printing the sentences that hold `gh issue view <N>`, the condition, the gate's path, "*Job*" or "spawns the inspector" | *Job*: the H3 sentence alone. *Order of work*: step 2's sentence alone. The gate section: the condition and the file in one sentence. The merge section: four sentences that cite the gate, and only the spawn sentence names the condition |
| `git log --merges --oneline 67526202e..1549dc9cb` | nothing printed |
