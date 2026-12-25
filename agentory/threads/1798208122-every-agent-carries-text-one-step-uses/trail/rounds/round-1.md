# Review round 1: 1798208122-every-agent-carries-text-one-step-uses

```aicd
target: 7e19ff483e6962eeee1112dd9acc10547837fe9f against fbbe725fc69be986b9405e32aa3031bff1d22781
```

## Findings

### 1. Rule 22 sends every crafter that runs `agentic red` to the file of the forms, which holds nothing for that run

```aicd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:290`, `tests/text/test_a_moved_rule_leaves_its_definition.py`
evidence: executed `git grep -n -F -e "another-commits-code.md" -e "agentic red" -- skills/agent-contract skills/implement/SKILL.md docs/running/the-agent-set.md agents/crafter.md`; read `skills/agent-contract/SKILL.md:286`, `skills/implement/SKILL.md:286`, `skills/verify/scripts/revert_check.py:46`
```

Why it matters: rule 22 now says that a case "runs through `agentic red` (rule 15), which keeps it too", and the next sentence says "Open `skills/agent-contract/another-commits-code.md` before the first run of another commit's code". `agentic red` writes the paths as an earlier commit holds them and runs the cases (`skills/verify/scripts/revert_check.py:46`), so it is a run of another commit's code by the rule's own first sentence. A crafter that follows the rule by its words opens the file before its first `agentic red`, and `skills/implement/SKILL.md:286` has it run that command for each new case that holds code from before the change. The file gives the scratch index and the clone, and the command uses neither. The issue names this load as the harm: it counts no crafter among the three it read that used the forms. The crafter would carry them again from that call on. At the base the paragraph had no such sentence, so the reading is new.

The command above printed the two sentences in `skills/agent-contract/SKILL.md`, the pointer in `agents/crafter.md` for a `new?` file, which is right, and the paragraph of `docs/running/the-agent-set.md`, which says "before such a run" of a run by the forms and can stay. The search is a sample. The opening of `skills/agent-contract/another-commits-code.md` states the same condition, and only a reader who has already opened the file meets it, so the fix leaves it. `frame/design.md` *H2, the forms for another commit's code* asks for both sentences and does not say how they stand to each other, so the orchestrator adds the exception there.

The fix adds one sentence at the end of the paragraph and keeps the words that `RULE_22_KEEPS` pins. Add the new sentence to that tuple.

```markdown
(rule 15), which keeps it too. Open
`skills/agent-contract/another-commits-code.md` before the first run of another
commit's code, and before the first run of the repository's code in a clone,
whoever made the clone. A run of `agentic red` in your own worktree uses none
of that file's forms and does not call for opening it.
```

```aicd
verdict: fixed af9af596e
answer: Rule 22's first paragraph gained the finding's sentence at its end, and `RULE_22_KEEPS` holds it; `test_rule_22_keeps_each_prohibition_and_names_the_file_of_the_forms` was seen red with `agentic red --from a6bd8bfea`. df50afb6a rewrote the sentence of `changelog.md` that said an agent opens the forms before any such run. The evidence command still prints `agents/crafter.md:245` (the pointer for a `new?` file, a run by the forms), `docs/running/the-agent-set.md:126` ("before such a run" of a run by the forms, as the finding says), `skills/agent-contract/SKILL.md:181` (rule 15, on how a case is shown red), `skills/agent-contract/SKILL.md:291`, `:293` and `:295` (the paragraph with its exception), and `skills/implement/SKILL.md:287` and `:290` (the `agentic red` command, which names no file of forms).
```

### 2. The moved `Held by` cell says "the key" where nothing near it names `Test runner`, and its row reads as the `Broad gate` key

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/what-a-script-gates.md:99`, `tests/text/test_a_declaring_repository_takes_no_broad_run.py:57`
evidence: executed `git grep -n -F 'the ruleset where the key names a check'`; read `docs/running/what-a-script-gates.md:87`, `docs/running/what-a-script-gates.md:113`, `skills/core/SKILL.md:108`
```

Why it matters: the row *No merge without the broad gate* reads "`agentic pr-wait`, `agentic pr-merge` and the ruleset where the key names a check; else `agents/inspector.md` step 5". In the core, the cell to its left named the key: "the check `Test runner` names passed on the pull request's head". That cell stayed in the core, and the new section names no key at all. The row's own name points a reader at the `Broad gate` key, which the same document names a few rows below (`docs/running/what-a-script-gates.md:113`), and that key holds a command and no check. The reader H1 gives the section is a person who changes a mechanism. By that reading, a repository that sets `Broad gate` is held by `agentic pr-wait` and the ruleset, while with `Test runner` absent it is held by the inspector's step 5 and the check's broad gate arm.

The command printed this one place, and it misses a string that wraps. `tests/text/test_a_declaring_repository_takes_no_broad_run.py:57` pins the cell's words over two lines, so its string changes with the cell. `frame/design.md` *H1, what holds each invariant* has the cell keep its words with one change, so the orchestrator adds this second change there.

```markdown
| No merge without the broad gate | `agentic pr-wait`, `agentic pr-merge` and the ruleset where `Test runner` names a check; else `agents/inspector.md` step 5, which reads by `skills/code-review/gate-record.md`, the same check's broad gate arm and, after a merge of the base, the broad run or `agentic pr-wait` |
```

```aicd
verdict: fixed af9af596e
answer: The `Held by` cell of *No merge without the broad gate* reads "where `Test runner` names a check", and the case in `tests/text/test_a_declaring_repository_takes_no_broad_run.py` pins it. A read of the four moved cells and the three moved files for other words that leaned on a neighbour they left found two. The cell of *No review without a build* said "every record", which the core's cell beside it had named as a round's record, and now says "every round record". The first bullet of `skills/code-review/gate-record.md` said "go on", which led to the write that stayed in `agents/inspector.md`, and now says "go on to the writing of `inspection.md` at step 5"; df50afb6a rewrapped that bullet. Those two are gaps of the frame, filled, for the verifying round to read: H1 gives the cells two changes and no third, and H4 moves the text word for word. Each changed case was seen red with `agentic red --from a6bd8bfea`. No mutation run was made by this pass. The evidence command now prints only records of this work item: `trail/rounds/round-1.md`, and `trail/phases/phase-1.md`, whose comparison and whose `agentic mutate` command quote the cell as it stood at phase 1's commit. That record's sentence that each `Held by` cell is in the section word for word, and `trail/phases/phase-3.md`'s comparison, no longer describe HEAD for these words.
```

## Confirmations

What matched: whether the change does what the issue asks. The core's output for the plugin's own core at `lib/core.py#ROOT_ROOM` is 8,962 characters, 1,038 under the cap. The three texts of the inspector and rule 22 hold the same words in their new files as at the base, apart from "contract" added before "rule 2" and "rule 17" and the item on a link, which stands as a prohibition in rule 22. The cases read are: a crafter with a `new?` file, a proofer in a clone it made and in one it was given, a framer's probe, an inspector's `seen red` and mutation re-runs, an inspector on a file that fails at the base, and the orchestrator's run at the base by hand; an inspector on a first run and on a later one, spawned fresh and resumed, with `Test runner` naming a check, reading `local` and absent, with a PID and with none, and a verdict block of an earlier release. In each, the text of the step names the file before the act. Finding 1 is the case in which a party is sent there with no need.

What matched: whether what worked before still works. Each instruction the three moves touch was read in the definition and in the new file. The steps, *Job*, `<root>`, `<base>` and `<item>` keep their meaning by the openings of the two files, the hand-back with nothing written is still excepted from the write of `inspection.md`, and each other citation of a row of the core names an invariant or what it protects, which stayed. Finding 2 is the one word that lost its meaning.

What matched: whether the tests protect the change. The names of the files at steps 2, 3 and 5 of the inspector, at each party's step of H2, and the four rows of the new section are held by cases whose breaks the phase records name. The round broke the citations no record claims, in `## Probes`. The ones that survived are wording of who opens a file or where a text is read, or an entry of the list in `docs/layout/the-record-layout.md`. An entry that stood in that list before the change survives the same break, and no case at the base held any of them, so none is a finding.

## Nits

| What differs | Location |
|---|---|
| The row says that at the longest paths known, 141 and 146 characters, a clone's output "has the room too". It stands 939 characters under the cap there, less than the 1,000 the row speaks of | `agentory/threads/1798208122-every-agent-carries-text-one-step-uses/frame/design.md` *Cases left out* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a spawned proofer and a spawned and a resumed inspector open the files at their steps. The texts send them there, and no agent was run | `agentory/threads/1798208122-every-agent-carries-text-one-step-uses/gaps.md` rows 2 to 4 | the orchestrator, before the preflight |
| Whether a sentence that #2156 writes cites a text at the place this work moved it from | `skills/code-review/dispatch-and-opening.md`, `skills/code-review/preflight.md` | the orchestrator, at its merge of the base, and the round after it |
| The repository-wide suite, lint and typecheck, `unverified` | `agentory/threads/1798208122-every-agent-carries-text-one-step-uses/gaps.md` row 1 | the orchestrator |

## Probes

`<scratch>` is the round's scratch directory, and `<suites>` is `bin/test tests/text tests/behaviour -x -q`.

| Command | Result |
|---|---|
| a program over `core.whole` of the target's core, with the plugin's root and a clone's path at given lengths | as the plugin's own at 200 characters: 8,962 characters, 1,038 under the cap. For a clone, the case the frame leaves out: 826 under at 200 and 200, 939 at 141 and 146, 1,025 at 141 and 60. The core is printed whole in each. The issue's own figure for today, about 9,850, is the plugin's own core at 200 characters, so its *Done when* item is read there and is met |
| a program that compares, word by word, the moved text of `agents/inspector.md` and of rule 22 at `fbbe725fc` with the three new files | the rule for a later inspection: no difference. The gate's record: "rule 2" became "contract rule 2". The forms: "rule 17" became "contract rule 17", and the item on a link is out |
| `agentic rules --check` | exit 0, every check line holds |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` | 44 passed |
| `agentic mutate docs/forms/the-inspection.md`, the later inspection's citation put back to `agents/inspector.md`, `--tests "<suites>"` | red: `test_every_cited_section_stands_in_its_file` |
| `agentic mutate skills/code-review/broad-run.md`, each of the two citations of `gate-record.md` put back to step 5 of `agents/inspector.md`, `--tests "<suites>"` | 2 survived |
| `agentic mutate skills/code-review/dispatch-and-opening.md`, the name of `gate-record.md` taken out, `--tests "<suites>"` | survived |
| `agentic mutate skills/verify/failing-on-base.md`, each of the two names of `gate-record.md` taken out, `--tests "<suites>"` | 2 survived |
| `agentic mutate docs/layout/the-record-layout.md`, the entries of `gate-record.md`, `later-inspection.md` and, from before the change, `merge-round.md` taken out one at a time, `--tests "<suites>"` | 3 survived |
