# Review round 2: 1798189009-an-unattended-wait-repays-the-context-each-minute

```aicd
target: ccd8e9319, fixes 274cf0f24..ccd8e9319
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `HANDED_BACK` in `hooks/wait-for-spawned-agents.py` now takes the colon and the escaped quotation mark that stand before the phrase in the transcript, and the hook's count and the printed `grep -cF` read the same constant. An agent whose last `user` record holds the hook's text or its case module's no longer ends the wait, and a real hand-back line still does, at the first look (`## Probes`, row 1). Round 1's own snippet was wrong: its precondition fails on 26 of the 39 lines `frame/grounding.md` F16 counts, a count this round takes from the frame. The close's `answer:` lists what the replaced count and `grep` handled. Each kept item has a case, and the mutant it names as surviving is red at the target (`## Probes`, row 2).

The limit H2 of `frame/design.md` accepts is stated as it stands. Of the work item's texts this round fed to the hook, `frame/grounding.md` and `trail/rounds/round-1.md` alone end the wait at once, and a search of the tree for the form printed no other file. An agent meets it only by reading one of those two records in the background of an unattended session, and only until its next `user` record. The plugin's shipped files and its cases hold no such text, so the limit costs a user's run nothing, and this round accepts it.

What matched: what worked before still works. The words of `README.md` and `README.ko.md` are unchanged by the wrap, compared with the whitespace folded.

What matched: the merged tree holds this work. The merge's resolution changed nothing. The text #2147 brought into `skills/code-review/gate-to-pull-request.md` gives a repair its reader after a verdict, and neither it nor the two paragraphs H4 names contradicts the other. Read.

What matched: the tests protect the fix. The seam the fix touches is the pattern shared by the hook's count and the shell's `grep`, and a break of either side fails a case.

The cases that run the printed command drive a subprocess, so they were read against `skills/code-review/when-a-case-acts.md`. `waited` in `tests/hooks/test_wait_for_spawned_agents.py` adds the hand-back after a span of one second. On a machine where the shell starts later than that, the S12 case would pass without showing anything, and it would not fail. The case is red against each break on this machine, so this is named here and is no finding.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an unattended session keeps one Bash call in the foreground for the whole 540 seconds. In this round's own session, which is attended, Claude Code moved two foreground calls with a timeout of 600000 to the background after 180 seconds. If a `claude -p` session does the same, each wait returns after 180 seconds with the command still running, and the polling is about three times what S10 allows. A wait of about three minutes does not show it. A wait of about five minutes does | `hooks/wait-for-spawned-agents.py`, `BOUND` | the orchestrator, in the headless run it takes again at this target |
| Whether S1 to S4 hold at this target | `gaps.md` row 1 | the orchestrator, in the same run |
| Whether the printed command is permitted under a permission mode stricter than `auto` | `hooks/wait-for-spawned-agents.py`, `wait` | the orchestrator, which reported that no such run was taken |
| The suite, the repository-wide lint and the typecheck: unverified | `gaps.md` row 3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `test_tmp_wait.py`: the hook, then its printed command with the bound cut to 5 seconds, under sh and zsh, over transcripts that end in a real hand-back, in one followed by a resume, in the bare phrase quoted, and in a read of each of seven files | the real hand-back ended at once; the resumed one, the bare phrase, the hook, its case module, `frame/design.md`, `frame/plan.md` and `trail/phases/phase-1.md` ran to the bound; `frame/grounding.md` and `trail/rounds/round-1.md` ended at once |
| `agentic mutate hooks/wait-for-spawned-agents.py`, with the hook's count reading the bare phrase, the constant without its colon and quotation mark, and `grep -c` in place of `grep -cF`, over `bin/test tests/hooks/test_wait_for_spawned_agents.py -q -p no:xdist` | 3 mutants, 3 red. The first failed S12's two variants with a later `user` record, the second its two variants without one, and the third the cases of S3, S4, S5, S11 and S12 |
