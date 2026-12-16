# Review round 2: 1797320444-a-shared-pane-asks-the-route-twice

```iadd
target: 576212e1, fixes 8b8d391b..08631924
```

This round verifies round 1's fix pass. The fix diff is the one commit `08631924`, which changes three lines of prose in `README.md`, `README.ko.md` and `SECURITY.md` and no code, test or record of the work item. The round carried from round 1 these coordinates and did not open them again: Owlery's `docs/architecture.md` *What each session loads*, the frame's G3, G7, G9, G10 and G13, and the two seams round 1 broke in `lib/core.py#output` and `hooks/core-start.py#main`, which the fix diff does not touch. It re-established on its own that `hooks/core-start.py:47` still reads `CLAUDE_PLUGIN_ROOT` from the environment at the target, which is the fact round 1's finding stood on.

## Findings

## Confirmations

```iadd
confirms: round-1#1
```
What holds: none of the three files now says that `OWLERY_CHAIN` is the only variable the session-start hook reads. `README.md:411-414` ends the `SessionStart` bullet at "(#1691).", `README.ko.md:408-409` ends it at "두는 것입니다(#1691).", and `SECURITY.md:28-30` now calls `OWLERY_CHAIN` "a variable of the environment it reads for that" (read). Each sentence is true against `hooks/core-start.py:47-48`, which reads `CLAUDE_PLUGIN_ROOT` and hands `os.environ` to `lib/core.py#output` (read). `SECURITY.md` still names the variable among what the hook reads, which is what `frame/design.md` *Scope* item 4 asks. Round 1's three `git grep` commands, re-run at the target with this work item's round records left out, print nothing (executed). The round also ran a wider sample, `git grep -n -i -e 'only variable' -e 'one variable' -e 'sole variable' -e '하나만 읽' -e 'variable of the environment' -e 'of the environment it reads'` over the whole tree with the round records left out (executed). It printed `SECURITY.md:30`, which is the fixed sentence, and three lines about other code: `skills/verify/scripts/broad_gate.py:591`, `tests/docs/test_run_claude.py:6` and a phase record of another work item. None of them speaks of the session-start hook. The round also read each of the 53 lines `git grep -n OWLERY_CHAIN` prints outside the round records (executed). None says that the hook reads no variable beside it. The sentence of that shape the round met in the module the lines name, `lib/owl_chain.py:11`, says the module reads nothing but the environment it is handed, which is true of the module (read). Both searches are samples under contract rules 12 and 19, and a sentence that states the claim in words neither search uses would escape them. The close's `answer:` names the class as the three sentences that state the claim and gives its own sample. The fix replaces no mechanism, fixes no race and holds no `recurs:` line, so none of the other lists that `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* has a fix owe applies.

What matched: the fix does what round 1's finding asked. Each of the three replacements is the finding's paste-ready text, word for word (read: `git diff 8b8d391b 08631924`).

What matched: what worked before still works. The three changed lines are 77, 10 and 70 display columns wide, with a wide character counted as two, so each stays inside the 88 columns `tests/behaviour/test_docs_line_wrap.py` holds the files to (executed: a `python3` count of `unicodedata.east_asian_width` over `README.ko.md:409`, `README.md:414` and `SECURITY.md:30`). The rest of each paragraph is unchanged.

What matched: the fix diff touches no seam. It changes prose a person reads and no code, so the round broke nothing and owes no case.

The fix diff changes no record of the work item. The round read the correction row of `frame/plan.md` *Judgments of the run* first, then `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each to its end at the target. No sentence of them is contradicted by the fix. `changelog.md` still says `README.md` and `SECURITY.md` name the exception, and they do.

This round leaves nothing open. What comes due is the orchestrator's runs 1 and 2 on the real path in `frame/plan.md` *The real-pane check*, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's first *Done when* line on the real path: a chain pane with the plugin enabled asks the route once before the first edit, and the route it records is the one the daemon stores. The fix diff does not touch it. | `frame/plan.md` *The real-pane check*, runs 1 and 2; `gaps.md` `## Not verified`, its first three rows | the orchestrator, by runs 1 and 2; the repository owner, at the later act |
| Whether `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself* answers the issue's second *Done when* line, which names a `docs/architecture.md` this repository does not hold. `frame/questions.md` Q1 is still `open` at the target. | `frame/questions.md` Q1 | the orchestrator, who puts Q1 to the person |
| The full suite, the repository-wide lint and the typecheck. `gaps.md` labels them `unverified` and names the orchestrator, and that label is honest: the fix pass's `answer:` names a run of one test file and of the `Fast checks` command, and no broad run. | `gaps.md` `## Not verified`, its fourth row | the orchestrator, in the broad run |
| The hook's cases on Linux and Windows. | `gaps.md` `## Not verified`, its fifth row | the pull request's checks |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F "one variable" -- README.md README.ko.md SECURITY.md docs lib hooks`, `git grep -n -F "nothing else of the environment"` and `git grep -n "변수 하나만"`, each in `<root>` at `576212e1` with this work item's round records left out | Each exited 1 and printed nothing. |
| `git grep -n -i -e 'only variable' -e 'one variable' -e 'sole variable' -e '하나만 읽' -e 'variable of the environment' -e 'of the environment it reads'`, in `<root>` with the round records left out | 4 lines: `SECURITY.md:30`, `skills/verify/scripts/broad_gate.py:591`, `tests/docs/test_run_claude.py:6`, and `agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf/trail/phases/phase-1.md:11`. Only the first names the session-start hook. |
| `git grep -n OWLERY_CHAIN`, in `<root>` with the round records left out | 53 lines, each read. None says the hook reads no other variable. |
