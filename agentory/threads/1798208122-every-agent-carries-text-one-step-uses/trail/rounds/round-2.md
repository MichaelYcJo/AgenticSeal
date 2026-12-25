# Review round 2: 1798208122-every-agent-carries-text-one-step-uses

```aicd
target: 4300d1ffae26abba1bfa9a577063da5700e93556, fixes 7e19ff483e6962eeee1112dd9acc10547837fe9f..4300d1ffae26abba1bfa9a577063da5700e93556
```

The range holds a merge of the base at `21848ff7c`, #2156's squash. The round read the branch's own commits, the merge's resolution and the texts of #2156 that stand beside the moved ones.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: rule 22's first paragraph ends by saying that a run of `agentic red` in the agent's own worktree uses none of the file's forms and does not call for opening it (`skills/agent-contract/SKILL.md:295`). A run of the command in a clone still opens the file, by the sentence before it. The finding's command, run again, printed no other sentence that sends such a run to the file. `changelog.md` and H2 say the same, and a case fails with the exception widened.

```aicd
confirms: round-1#2
```
What holds: the cell reads "where `Test runner` names a check" (`docs/running/what-a-script-gates.md:99`), and the case fails with the old words put back. The finding's command prints records of this work item alone, which quote the cell as it stood.

What matched: whether the two further words the fix pass changed keep their meaning. "Every round record" is what the core's cell on *No review without a build* speaks of, and "go on to the writing of `inspection.md` at step 5" is where the first bullet led before the move. The sentence after it, on an `on-base:` line, still precedes the write. Each is held by a case that fails with the old words back. H1 and H4 give both.

What matched: whether what worked before still works after the merge. The merge changed nothing by its resolution. Of the four files the prompt names and `skills/code-review/open-pull-request.md`, `skills/implement/orchestration.md` and `docs/running/the-run.md`, no sentence #2156 added cites a text at the place this work moved it from. Its rule that a repair after `cleared` starts the inspector again, and that a row committed after the verdict owes one, agree with `skills/code-review/later-inspection.md`. Its rule that no spawn waits on the dispatched run leaves the wait on the gate's PID in `skills/code-review/gate-record.md` as it was. The paragraph of `skills/code-review/dispatch-and-opening.md` that names `gate-record.md` stands whole beside the new ones.

What matched: whether the change still does what the issue asks. The core's output stands 1,038 characters under the cap at the target, and each citation the searches of R1 to R4 print reaches its text.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a spawned proofer and a spawned and a resumed inspector open the files at their steps | `agentory/threads/1798208122-every-agent-carries-text-one-step-uses/gaps.md` rows 2 to 4 | the orchestrator, before the preflight |
| The repository-wide suite, lint and typecheck, `unverified` | `agentory/threads/1798208122-every-agent-carries-text-one-step-uses/gaps.md` row 1 | the orchestrator, by the dispatched run and the pull request's check |

## Probes

| Command | Result |
|---|---|
| `git show --ignore-submodules=none --remerge-diff 4300d1ffa` | no path: git makes the same merge |
| the evidence commands of round 1's two findings | as the two confirmations say |
| `core.whole` of the target's core as the plugin's own, at a root of 200 characters | 1,038 under the cap |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` | 44 passed over the merged tree |
| `agentic rules --check` | every check line holds |
| `agentic mutate skills/agent-contract/SKILL.md`, "A run of `agentic red` in your own worktree" made "Any run", with `tests/text/test_a_moved_rule_leaves_its_definition.py` | red |
| `agentic mutate skills/code-review/gate-record.md`, "go on to the writing of `inspection.md` at step 5." made "go on.", with `tests/behaviour/test_the_inspector_inspects.py` | red |
| `agentic mutate docs/running/what-a-script-gates.md`, "every round record" and "`Test runner`" each put back to the old words, with `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/text/test_a_declaring_repository_takes_no_broad_run.py` | 2 red |
