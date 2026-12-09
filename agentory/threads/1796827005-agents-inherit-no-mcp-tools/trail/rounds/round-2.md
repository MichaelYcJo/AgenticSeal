# Review round 2: 1796827005-agents-inherit-no-mcp-tools

```iadd
target: a7115d8df, fixes 21edd96ba..a7115d8df
```

A verifying round over the diff since round 1's target, `21edd96ba..a7115d8df`. The range holds the framer's fold `96423cc76`, the orchestrator's routing row `bd95741c5`, the fix pass `035d12287`, `da51974fa`, `d6ca09d9a`, `ca022ab27` and `c4f18bde5`, and the commit of round 1's record with its close, `a7115d8df`. The range holds no merge of the base. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md` whole at the target. The repository declares no `agentory/parity.json` and no `File length` key, and the fix diff adds no case that drives a window or a process.

Carried from round 1, not re-established: the framer's probes G2 to G9 of `frame/design.md`, the coordinates of the shape case and the README sections, and the readers of a definition's frontmatter. Carried from the frame, not probed: that a scratchpad belongs to one session, which the `chosen` row at `frame/plan.md:49` states as its failure scenario. Every verdict below is this round's own.

The fix pass's close left three statements standing, with reasons. The round weighed each as a claim.

- `skills/implement/orchestration.md:84` still reads "Then the inspector runs, with no body file in its spawn". Claimed: it means the pull request's body, the pass changed it and put it back because `tests/text/test_the_rules_have_one_owner.py:2363` pins the sentence, and the fold names no unit there. Found: the sentence ends a passage on `agentic pr-body <item> --records`, which "composes the part of the pull request body", and the next sentence is on `pr.md`. Its reader, the orchestrator at step 2 of the order, takes the spawn from `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, which names the issue body file. That reader would do nothing wrong, so it is no finding.
- `trail/phases/phase-1.md:5` and its mutation lines state H1 without `NotebookEdit`. They are true of the phase's commit `8102775c2`, and a phase record's account of the build is a record no later step acts on. No finding.
- `README.md:305-307` and `README.ko.md:306-308` stand unchanged. They say the session hands the agent what it needs "in the spawn prompt or in a file the prompt names". They hold for the inspector's first spawn under H3. For the spawns finding 1 names, they hold once finding 1's fix lands, and need no edit.

## Findings

### 1. An inspector spawned after a merge of the base, or by a later session, is named no issue body file it can read

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/gate-to-pull-request.md:131-137`, `skills/code-review/orchestration.md:538-541`
evidence: executed `git grep -n -i -E 'spawn(s|ed|ing)? (the )?.?inspector|inspector again|inspector.{0,20}spawn|spawn of the inspector' -- skills agents docs hooks bin lib README.md CONTRIBUTING.md` at a7115d8df; read `skills/code-review/gate-to-pull-request.md:10-90`, `skills/code-review/gate-to-pull-request.md:128-141`, `skills/code-review/gate-to-pull-request.md:230-266`, `skills/code-review/orchestration.md:398`, `skills/code-review/orchestration.md:513-555`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/design.md:224`, `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:49`
reopens: round-1#1
```

Why it matters: round 1 found that the inspector had no way to its reference when `gh` cannot read the ticket. The close holds for the first spawn and for the spawns again that the gate section itself makes. It does not hold for two other spawns, where the defect still stands.

H3 at `frame/design.md:224` asks the orchestrator to name the file "in each spawn of the inspector, a spawn again after a repair or a merge among them". The paragraph the fix wrote, `skills/code-review/gate-to-pull-request.md:131-137`, names it "in it and in every later spawn of the inspector this section makes, a spawn again after a repair or a merge among them". The search above lists where the tree gives a spawn of the inspector. The spawns again after a repair, an answered question, a base that resolves to no commit and a stale verdict block stand in that section, at `gate-to-pull-request.md:237`, `:250`, `:256`, `:259` and `:263`. The spawn after a merge of the base does not. `skills/code-review/orchestration.md:538-541`, under *Orchestrator: the pull request opens once the work item is cleared* (heading at `orchestration.md:398`), reads "The orchestrator spawns the inspector where one is owed". Nothing there names the file. The gate section's own lines on a merge (`gate-to-pull-request.md:52`, `:86-89`) send the reader to that other file and spawn nothing. So the paragraph lists a merge among the spawns "this section makes", while this section makes none. A reader can take it two ways. Under the narrow reading, the orchestrator at `orchestration.md:539` spawns the inspector with no file. That inspector then runs `gh issue view <N>` against a tracker `gh` cannot read, and its reference is out of reach, as in round 1.

The paragraph also writes the file once, "before the spawn", and names it in every later spawn. The `chosen` row at `frame/plan.md:49` names the failure "A spawn of the inspector in a later session names a file that session's scratchpad does not hold". Its answer is that the session that spawns the inspector "writes the file again in its own scratchpad". The paragraph has no such step. A session that resumes the run after a `withheld` verdict, or after a merge, names a path in its own scratchpad that holds no file.

The fix below keeps H3's words: each spawn, the merge among them, and a write wherever the spawning session's scratchpad lacks the file. It stays in the paragraph *Scope* item 8 names, and it cites the merge spawn rather than restating it. The clause at `orchestration.md:539` puts the citation where the orchestrator stands at that spawn. That file is a unit *Scope* item 8 does not name, so if the orchestrator takes this clause, it routes it as it routed round 1's finding. `changelog.md:6` already states "every spawn of the inspector, a spawn again after a repair or a merge among them", and the fix makes that true. The search is a sample under contract rules 12 and 19: a spawn of the inspector worded otherwise escapes it.

```markdown
<!-- skills/code-review/gate-to-pull-request.md:131-137, from "Where" to "name none." -->
Where `gh` cannot read the issue, in the cases `agents/inspector.md` *Job*
names, name `<scratchpad>/<work-item-id>/issue.md` in every spawn of the
inspector the run makes: this one, each one again that this section gives,
and the one after a merge from the base that
`skills/code-review/orchestration.md` *Orchestrator: the pull request opens
once the work item is cleared* gives. Before each such spawn, write the issue
body there, as the session read it, where the scratchpad of the session that
spawns does not hold the file. Where `gh` reads the issue, write no file and
name none.

<!-- skills/code-review/orchestration.md:538-539, only if the orchestrator routes the unit -->
orchestrator spawns the inspector where one is owed, naming the issue body
file `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives where `gh` cannot read the issue,
and then runs
```

```iadd
verdict: fixed 3a8f23e20
answer: Built to the fold `b4c17861f`, H3 and *Scope* item 8, in `3a8f23e20`; the changelog followed in `7a007be6`. I read both paste-ready blocks against H3 and applied them as written, except that the first block's closing words gained H3's two cases for the write: "as before the first spawn and in a later session that resumes the run". The paragraph of `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* that spawns the inspector now names `<scratchpad>/<work-item-id>/issue.md` in every spawn of the inspector the run makes: that spawn, each spawn again the section gives, and the spawn after a merge from the base, which it cites from `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*. Before each such spawn it has the orchestrator write the body where the spawning session's scratchpad lacks the file. Where `gh` reads the issue, it writes no file and names none. The sentence "The orchestrator spawns the inspector where one is owed" in `skills/code-review/orchestration.md` gains a clause that names the issue body file and cites the gate paragraph for it, so H3 is stated once. `changelog.md` line 6 and the second `### Process changes` row now state the spawn after a merge, the later session's write and the citation. No case pins these sentences: they are prose an orchestrator reads, and the rounds read them against H3, A9's *Verifiable how*. So no case was written and no mutant run, and A9 stays `unverified` in `gaps.md` row 7. Runs (executed): `bin/test tests/text tests/behaviour -q` at `3a8f23e20` and again at `7a007be6` gave `1180 passed, 23 skipped`, and `test_no_passage_is_pasted_into_a_second_file`, `test_the_rules_have_one_owner` and `test_docs_line_wrap` were among them. No file of the set belongs to a suite the *Verified by* cell of phase 1 leaves out. The finding's `evidence:` command, run again at `7a007be6`, printed 30 lines. The spawns it prints at `skills/code-review/gate-to-pull-request.md:240`, `:253`, `:259`, `:262` and `:266` are the section's own spawns again, which the paragraph at `:133` reaches. `skills/code-review/orchestration.md:539` is the clause this fix wrote. `:546` is the same paragraph's row before the merge spawn. `:563` cites the gate section. `:123` puts a doubt into a spawn the gate section makes. `:514` and `gate-to-pull-request.md:83`, `:155` and `:186` say an inspector is owed and make no spawn. `docs/running/the-run.md:145`, `docs/running/the-broad-gate.md:16`, `docs/forms/the-inspection.md:46`, `docs/running/what-a-script-gates.md:107`, `agents/proofer.md:204`, `agents/inspector.md:4`, `bin/test:24`, `skills/verify/orchestration.md:5`, `skills/code-review/scripts/pr_body.py:13` and `skills/verify/scripts/broad_gate.py:9`, `:72`, `:160`, `:210` and `:619` place the spawn in the order or describe it, and none makes a spawn without the gate paragraph. All of these stand. The read of the range: `bin/agentic range agentory/threads/1796827005-agents-inherit-no-mcp-tools --from a7115d8df --out /private/tmp/claude-501/s/620670465114/scratchpad/1796827005-agents-inherit-no-mcp-tools/fix-2/range.txt --fix-pass` printed `agentic range: a7115d8df0c5062c49e6240eebc373a2bb4e3132..7a007be6404d00bd6fcf727ebf43f976e2ebf3ed`, `wrote: ... 285 lines`, `bytes: 42695 in the file, 33128 in its hunks, 9357 in its records`, `bound: 40 lines, printed hunks cut at it: 0` and the four `not printed whole` lines for `routing.md` and the three frame files. I read the file from line 1 to line 285, its last line. It held no statement that HEAD contradicts in a file I write, and no correction followed it. The search is a sample: a spawn of the inspector worded otherwise is not found by it.
```

## Confirmations

What matched: H1 word for word, with `NotebookEdit`. The `tools:` lines at `agents/crafter.md:7`, `agents/framer.md:11`, `agents/inspector.md:10`, `agents/proofer.md:7` and `agents/tracer.md:8` name `NotebookEdit` after `Write`, in H1's order, with each definition's own entry last. `TOOLS` in `tests/text/test_every_agent_reads_the_contract.py:63-77` holds the same order (read). A search over the tree for a list that names `Write` and then `Grep` printed only the frame's dated G2 probe list and the changelog's measured list, which says it lacked `NotebookEdit` and `PowerShell`. G2 at `frame/design.md:42` bears that out (executed, under *Probes*).

What matched: the fix pass's `seen red` claim for *Scope* item 9. With `agents` restored to `21edd96ba` and the case file kept at HEAD, the shape case gave `5 failed, 25 passed`, the five shape cases being the ones that failed (executed, under *Probes*).

What matched: the inspector's half of H3. `agents/inspector.md:40-43` reads the file the prompt names "Where `gh` cannot read the issue, as where the session has no tracker or reads the ticket through a connector of its own", "in place of `gh issue view <N>`". Step 2 at `agents/inspector.md:75-76` reads "`gh issue view <N>`, or the file the prompt names under *Job*" (read). The gate paragraph's case where `gh` reads the issue, "write no file and name none", matches H3's last sentence (read).

What matched: the gate paragraph cites `agents/inspector.md` *Job* for the cases instead of restating them. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passes over it. Its "with no pull request body" leaves one reading where the issue body file now stands beside it (executed, under *Probes*; read).

What matched: the records a later step acts on, against the fix. `changelog.md:3` lists the members as H1 does, and its measured figures hold for G2's list, which is H1 less `NotebookEdit` and `PowerShell`. `changelog.md:6` and its `### Process changes` row state H3. `README.md:297-298` and `README.ko.md:299` name editing notebooks (read). `gaps.md:13` names A9's later act and its party. A9's *Verifiable how* is the rounds' reading of the two units against H3, and finding 1 is what this round's reading found (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The real-path runs of `frame/design.md` A1 to A5 and the trial of A7, now under the list with `NotebookEdit` | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:7-9` | the orchestrator, in its runs on the real path after the last round |
| A9 on the real path: the first inspector spawn of a run whose session reads its ticket through a connector or has no tracker | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:13` | the orchestrator of that run, at that spawn |
| The suite over the whole tree, the repository-wide lint and the typecheck: still `unverified`, which is the label the hand-back gives it | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:14` | the orchestrator, in the broad gate |

Finding 1 stays open, so the round leaves something open. The runs on the real path, the broad run and the inspector's spawn come after the round that confirms its close.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_both_editions_carry_the_same_folds.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py -q`, in the round's clone at a7115d8df | `184 passed`, exit 0 |
| The same clone with `agents` restored to `21edd96ba` through a scratch index, contract rule 22's first form, then `bin/test tests/text/test_every_agent_reads_the_contract.py -q -p no:xdist`, then restored to HEAD | `5 failed, 25 passed`, exit 1, the five shape cases; `git status --porcelain` empty before and after |
| `git grep -n -i -E 'spawn(s\|ed\|ing)? (the )?.?inspector\|inspector again\|inspector.{0,20}spawn\|spawn of the inspector' -- skills agents docs hooks bin lib README.md CONTRIBUTING.md` at a7115d8df | the spawns of the inspector in `skills/code-review/gate-to-pull-request.md` and one in `skills/code-review/orchestration.md:539`, with lines that only mention a spawn |
| `git grep -n -E 'Write.?, .?Grep\|Write, Grep\|PowerShell' -- .` at a7115d8df, the round records left out | the five `tools:` lines, `TOOLS`, `changelog.md:3`, the frame's G2, G7, `chosen` row and `questions.md` lines, `gaps.md:10` and `bin/agentic.cmd:2` |
