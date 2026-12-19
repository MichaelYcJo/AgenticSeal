# Review round 2: 1797678595-orchestration-md-cut-by-step

```aicd
target: e074f9cfb, fixes 8e0273246..e074f9cfb
```

This is a verifying round. It reviewed the diff of the last fixes, `8e0273246..e074f9cfb`: the fix commits `75747b1f2`, `9bf458c3a` and `4cd8f8727`, and the record commits `d1b4f914a`, `95badd11a`, `e333dbe1e` and `e074f9cfb`. The range holds no merge commit (executed: `git log --merges 8e0273246..e074f9cfb`, empty), since the merge of the base, `1bcc1c7f5`, precedes round 1's target. So `skills/code-review/merge-round.md` was not opened. Code outside the fix diff was not reviewed again, and no verdict of round 1 was carried. Round 1's coordinates were carried: the two `evidence:` searches of its findings, run again here, and its probe `cites.py`, run again from round 1's scratch directory. In this record `<scratch>` is this round's scratch directory, and `<clone>` is a `git clone --no-local` of the branch checked out at `e074f9cfb` in that directory.

The chain check's run over this record prints the notices round 1 weighed, at the operations of `frame/design.md` `## Rule changes`, lines 234 to 314, each saying that "a test pins text this operation takes out". The fix diff changes no operation of that section. Of the files holding the named pins, it changes only `tests/text/test_the_rules_have_one_owner.py`, and only the docstring and the assertion of `test_the_order_places_the_runs_on_the_real_path_where_no_round_runs`, which no notice names. So the pins that file holds stand three lines lower, at `:1233`, `:1306`, `:1326`, `:2417` and `:2593`, in the same cases, and `:127` is unchanged (executed: `git diff --stat 8e0273246 e074f9cfb` over the other five files of the notices, empty). Each named case still reads a file other than the document its operation changes. No finding is taken from the notices.

## Findings

This round found no defect.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the condition that opens `skills/code-review/merge-of-the-base.md` once an item that the plan's *Overlap with the release* orders first has landed now stands in the two texts that state when the file is opened. One is the paragraph that names the file in `skills/code-review/orchestration.md:504-513`, which the orchestrator holds through the rounds. The other is the file's own opening, `skills/code-review/merge-of-the-base.md:3-11` (read). The build follows the correction row on `frame/design.md` H1 row 6 (`frame/plan.md:119`) word for word in the paragraph, and in other words in the opening. Finding 1's `evidence:` search, run again in `<clone>`, prints the timing at both places and at the paragraph that owns the rule (`skills/code-review/merge-of-the-base.md:15-25`). Its other lines are refusals, rows that cite the merge file, and texts about another landing (executed). Every other text that cites the merge file was listed with `git grep -n -F 'merge-of-the-base.md' -- ':!agentory'`, and none of them states when the file is opened (executed). The fix replaces no mechanism and is no race, and the finding holds no `recurs:` line. The one survivor of the fix's mutation run is answered by `4cd8f8727`, whose condition in `opened` now holds the words between the condition's subject and the plan (read, `tests/text/test_a_moved_rule_leaves_its_definition.py:1515-1518`). With the second condition taken out of the paragraph, `test_the_text_of_the_step_names_each_file_cut_from_an_orchestration_file` failed (executed, `## Probes`).

```aicd
confirms: round-1#2
```
What holds: `skills/implement/before-the-preflight.md:28-33` cites the paragraph of `skills/implement/agentic-route.md` *Under agentic* opening **A route is raised when the work outgrows it** (`:166`), which states when each route is raised, and no subheading stands between the heading (`:10`) and the paragraph (read). Finding 2's `evidence:` search, run again in `<clone>`, prints no line of `skills/implement/before-the-preflight.md`. It prints the six citations round 1 sampled, the section's heading and `docs/method/aicd.md:17` (executed). A second search, on the raise's own words (`git grep -n -i -e 'route is raised' -e 'raises the route' -e 'raised route' -e 'is raised as' -- skills agents docs templates`), prints the citations at `agents/inspector.md:250` and `skills/implement/frame-reading.md:37`, and each names the new file (executed). That search is a sample under contract rules 12 and 19, since a citation in other words escapes it. With the old citation written back, `test_the_order_places_the_runs_on_the_real_path_where_no_round_runs` failed (executed, `## Probes`).

What matched: the fix diff does what the issue asks of it. The issue's first *Done when* line asks that each part be named by the step that opens it, and the merge file is now named at the moment a release's order owes the merge (read, `skills/code-review/orchestration.md:504-513`). The second *Done when* line asks for each file's words and bytes. `changelog.md` gives them at `9bf458c3a`, the last commit that changed a counted file (executed: `git log --format=%h -1 -- <the nine files>`). Each pair and each sum matched `wc -w -c` run on `git show 9bf458c3a:<file>` and `git show 111cd3fa6:<file>`: 150,527 bytes over the nine files, and 7,517 more than the 143,010 at `111cd3fa6` (executed). No file under `skills/` changed after `9bf458c3a` (executed: `git diff --stat 9bf458c3a e074f9cfb -- skills`, empty).

What matched: what worked before the fixes still works. The fix diff adds conditions and changes one citation, and it takes out no sentence other than the citation it replaces (read, `git diff 8e0273246 e074f9cfb -- skills tests`). Round 1's probe `cites.py`, run again over `<clone>`, prints no citation in a Markdown file of the fix diff whose cited heading or lead is missing. The lines it prints are of other files, where the probe reads Python string literals split across lines as one citation (executed, `## Probes`).

What matched: the tests protect the seams the fix diff touches. The seams are the naming of the merge file under its new condition, and the citation of the raise. A break of each was run in `<clone>`, one at a time, and each failed a case (executed, `## Probes`). The third seam, the merge file's opening, is held by a substring assertion of `test_each_file_cut_from_an_orchestration_file_names_its_reader_and_when` on the whole condition (read, `tests/text/test_a_moved_rule_leaves_its_definition.py:1640-1652`). The fix diff adds no test function. It adds a condition and a `named by` row that existing functions read, so no new case duplicates its group.

## Nits

| What differs | Location |
|---|---|
| The grounds of the correction row on H4 say that two of the counted files grew in the fix pass. Three grew: `skills/code-review/orchestration.md`, `skills/code-review/merge-of-the-base.md` and `skills/implement/before-the-preflight.md` (executed: `git diff --stat bc7e4fd5e 9bf458c3a -- skills`). The row's statement, the figures at `9bf458c3a`, holds. | `agentory/threads/1797678595-orchestration-md-cut-by-step/frame/plan.md:120` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite over the whole tree, the repository-wide lint and the typecheck at the target, labelled `unverified`. This round ran two text test files against its breaks and no suite. | `agentory/threads/1797678595-orchestration-md-cut-by-step/gaps.md` *Not verified* | the orchestrator's broad run |
| S9, the figures of H4 in the body `agentic pr-body` writes once `pr.md` is committed | `agentory/threads/1797678595-orchestration-md-cut-by-step/gaps.md` *Not verified* | the orchestrator |
| The cases on Linux and Windows | `.github/workflows/test.yml` | the pull request's checks |

## Probes

| Command | Result |
|---|---|
| `python3 <scratch-1>/cites.py <clone>`, where `<scratch-1>` is round 1's scratch directory | 89 lines, none at a Markdown file of the fix diff; the lines at `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/text/test_the_rules_have_one_owner.py` are string literals split across lines |
| In `<clone>`, the second condition taken out of the paragraph at `skills/code-review/orchestration.md:504`, then `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_rules_have_one_owner.py -q -n 6`, restored after | 1 failed, `test_the_text_of_the_step_names_each_file_cut_from_an_orchestration_file`; 132 passed |
| In `<clone>`, the citation at `skills/implement/before-the-preflight.md:31-32` written back to `skills/implement/orchestration.md` *Orchestrator: how the work is routed*, then the same command, restored after | 1 failed, `test_the_order_places_the_runs_on_the_real_path_where_no_round_runs`; 132 passed |
