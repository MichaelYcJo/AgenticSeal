# Review round 2: 1796016328-stops-only-for-what-leaves-the-machine

```iadd
target: ac2af32ed, fixes d9cbd8f14..ac2af32ed
```

This verifying round reviewed the fix diff `d9cbd8f14..ac2af32ed`, which holds no merge of the base. It worked in a `git clone --no-local` of the branch at `ac2af32ed`, with `origin/release/next` at `fdab25567` fetched beside it. The range holds `a7719727d` (the orchestrator's `pr.md` repair), `47d4684cb` (the framer's fold of design D8), `5d572ceb9` and `f0497bdbc` (the fix pass), and `ac2af32ed` (round 1 and its close blocks). The round read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-2.txt`, `gaps.md`, `changelog.md`, `pr.md`, both phase records and `trail/rounds/round-1.md`. No `pr.<lang>.md` stands, and none is owed, because `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared.

Carried from round 1, not re-established: the coordinates of the writes its finding 1 listed (`docs/running/the-run.md:29-30`, `skills/implement/orchestration.md:200`, `skills/verify/orchestration.md:123-128`, `skills/code-review/orchestration.md:422-425`), and its two listing commands, which this round ran again at the target. Every verdict below was reached again at the target.

## Findings

### 1. The run's own writes are still given as a closed list, and it leaves out the pull request body update and the issue-body fold that the plugin's documents order of a run

```iadd
severity: must
location: `docs/running/the-run.md:61-78`, `skills/implement/orchestration.md:514-518`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/changelog.md:3`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/design.md:39`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/design.md:49`, `skills/code-review/gate-to-pull-request.md:20-21`, `skills/code-review/gate-to-pull-request.md:53-64`, `skills/implement/orchestration.md:177-185`, `skills/implement/orchestration.md:258-260`
evidence: executed `git grep -n -I -E 'gh (issue (comment|create|edit|close)|workflow run|pr (comment|edit|merge|ready)|api -X|release create|label)|a comment on (that|the|its) issue|flow log.s comment|posts? (a|the|one) comment' -- skills/implement skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md skills/verify/orchestration.md docs/running agents`, `git grep -n -I -i -E "(issue'?s? body|into (the|its|each) issue|edits? (the|an) issue|comment on (the|an|that|its|this|one)|opens? (a|an) (new )?issue|new issue|closes? (the|an) issue)" -- skills/implement skills/code-review skills/verify skills/settle docs/running agents templates CONTRIBUTING.md` and `git grep -n -E 'issue tracker and CI|flow-log comment|이슈 트래커와 CI' -- . ':!agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/trail'` at `ac2af32ed`; read `docs/running/the-run.md:61-92`, `skills/code-review/gate-to-pull-request.md:10-67`, `skills/implement/orchestration.md:177-200`, `skills/implement/orchestration.md:254-260`, `skills/implement/orchestration.md:509-518`
reopens: round-1#1
```

Why it matters: round 1's finding 1 found that the rule on acts that leave the machine contradicted the writes the policy orders the orchestrator to make during a run. Its close does not hold for every member of that class. Commit `5d572ceb9` added a category to the bold sentence of `docs/running/the-run.md:61-65`: "the writes to the repository's own issue tracker and CI that those documents order of a run". It then closed the category with a list: "Those writes are" four kinds of write (lines 65-73). Lines 75-78 then say that "any other write to an outside service" waits. Two writes that the plugin's documents order of a run are in no part of that list:

- `skills/code-review/gate-to-pull-request.md:20-21` and `:53-64` have the orchestrator send the body `agentic pr-body` composes to the open pull request with `gh api -X PATCH`. This happens after a body refusal, after a repair, and after each `cleared` verdict committed while the pull request is open. The bold sentence's exception for the pull request is "opening its pull request". A PATCH of the body of a pull request that is already open is not the opening, and the four listed writes do not include it. An orchestrator that reads the list as written leaves the PATCH as a `frame/questions.md` row. The ready pull request then fails the body arm of `skills/code-review/scripts/chain_check.py#body`, and the inspection mark never reaches the body. Round 1 judged that this PATCH fell under the exception "as written". That was a verdict, and this round does not carry it. The fix pass's answer relied on it ("which the finding already left under the exception").
- `skills/implement/orchestration.md:177-185` has the orchestrator fold a decision made before the frame is committed into the issue body. `:258-260` has it fold each batch answer into its issue's body. Each fold is an edit of an issue in the repository's own tracker that the documents order of a run, so it is in the bold sentence's category. It is not in the list that follows. This work item's own `routing.md:24` and `frame/plan.md:46` record such folds made on 2026-11-30.

So the paragraph gives two readings. Under the category, each of these writes is the run's own. Under the closed list, each is "any other write to an outside service" and waits. `skills/implement/orchestration.md:514-518` repeats the closed list ("the issue comments, issues, flow-log comment and branch workflow runs"). `changelog.md:3` gives it after a colon, and design D8 (`frame/design.md:39`, "They are") and *Scope* item 1 (`frame/design.md:49`, "which are") state it closed too. The defect is in the unit the fix commit changed, but the fix did not introduce the omission: round 1's list was a sample that named neither write. So this is a `reopens:` and not a `regression:`.

The third listing command of `evidence:` printed the statements of the run's own writes. They are `docs/running/the-run.md:64`, `skills/implement/orchestration.md:517`, `README.ko.md:165`, `changelog.md:3` and `:10`, `frame/design.md:39` and `:49`, and `frame/plan.md:51`, `:57` and `:75`. `README.md:161-164` and `README.ko.md:163-166` give the writes as examples ("such as", and an example sentence in Korean), so they stay true and need no change. `changelog.md:10`, `frame/plan.md:51` and `:57` name the category alone and stay. `frame/plan.md:75` is a dated judgment whose list opens with "such as", so it stays. The first two commands are a sample (contract rules 12 and 19). They search for the `gh` subcommands that write and for wording that names an issue, a comment or a body, so a write described in other words escapes them. `docs/running/measuring-a-run.md:91-92` says the orchestrator files an issue after a reading judged `worse`. Its context is a release pull request's body, so this round did not count it as a write of a work item's run, and the fix pass weighs it the same way.

The fix below makes the category the rule and its list examples ("Among those writes are"). Under rule 19 a closed list of what the documents order goes false with the next order a document adds, with no edit to this sentence. It names the pull request body update beside the opening, as the run's destination. `frame/design.md:39` and `:49` are the framer's: the fix pass owes them the same change through a fold, since the snippet does not cover them. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused a 16-word run at the first fix pass, so the fix pass runs it again over the three files.

`docs/running/the-run.md:61-78`:

```markdown
**An act that leaves the machine waits for the person, except the acts
the plugin's documents order of the run itself: pushing the work item's
own branch, opening its pull request and sending that pull request the
body `agentic pr-body` composes, which are the run's destination, and the
writes to the repository's own issue tracker and CI that those documents
order of a run.** Among those writes are a comment on an issue that owns a
deferred finding and an issue a leftover finding opens, as the table above
gives them; a decision folded into an issue's body and a comment on an
issue that owns a prevention home (`skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket*); the run's measurement comment
on the flow log (`skills/verify/orchestration.md` *Measure the run, and
feed the flow log*); and a workflow run on the work item's branch
(`skills/code-review/orchestration.md` *Orchestrator: the pull request
opens once the work item is cleared*). A comment, an issue or an issue's
body in the repository's own tracker can be edited or closed, and a
workflow run on the branch writes nothing the branch does not own. A
deployment, a publication, any other write to an outside service, any
other message sent and a push to any branch other than the work item's own
are acts that wait.
```

`skills/implement/orchestration.md:514-518`:

```markdown
  goes on its default. An act that leaves the machine is left for the
  person, except the acts `docs/running/the-run.md` *The run* names as the
  run's own: pushing the work item's branch, opening its pull request and
  sending it its body, and the writes to the repository's own issue
  tracker and CI that this plugin's procedures have a run make.
```

`changelog.md:3`, the sentence opening "The run does not wait":

```markdown
The run does not wait to push its own branch, to open its pull request and send it its body, or to make the writes to the repository's own issue tracker and CI that the plugin's documents order of a run, such as a comment on an issue that owns a deferred finding or a prevention home, a decision folded into an issue's body, an issue a leftover finding opens, the measurement comment on the flow log, and a workflow run on the work item's branch.
```

```iadd
verdict: fixed 2c740d03d
location: `README.md:161-164`, `README.ko.md:163-167`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/changelog.md:10`
answer: The finding holds. The pass built design D8 and *Scope* item 1 as the framer folded them at 2fe057bf1, and wrote the fix in its own words after reading the paste-ready text against that fold. The paste-ready text keeps "the writes to the repository's own issue tracker and CI" as the category and moves the body update into the destination. The fold states the rule over the repository's own pull requests, issues and CI, so the pass wrote that rule. The bold sentence of `docs/running/the-run.md:61-65` now ends "every write to the repository's own pull requests, issues and CI that those documents order of a run". The next sentence says the writes it names are examples of that rule, and that a write a document orders later is the run's own by the same rule. The examples include the update of the work item's own pull request body with what `agentic pr-body` composes, citing `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*. They also include a decision folded into an issue's body, citing `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*. `skills/implement/orchestration.md:514-520`, `changelog.md:3` and `:10`, `README.md:161-164` and `README.ko.md:163-167` each state the same rule and give their writes after "such as" or as examples. No sentence counts the writes or closes the list. The round's prose notes that `README.md:162-163` said the plugin asks these writes "of every run". The pass judged that false. A workflow run on the branch is ordered only where the work's risk is platform-specific (`skills/code-review/orchestration.md`, the paragraph opening **Where the work's risk is platform-specific**). A comment on an issue is ordered only where a finding is deferred to it. The README now says "what the plugin's procedures have it write". The three `evidence:` commands were run again at 447a58f89. Command 1 printed `docs/running/the-run.md:29`, `skills/code-review/gate-to-pull-request.md:21`, `:56`, `:57` and `:121`, `skills/code-review/orchestration.md:424` and `skills/implement/orchestration.md:200`. Each of those is a write to the repository's own pull request, issue or CI that a document orders of a run, and the rule now covers each one, so each line stands. Command 2 also printed lines that make no write, and those stand: the issue body the inspector reads (`agents/inspector.md:24`, `:40`, `:82`, `:103`; `docs/running/the-agent-set.md:145`) and a contributor's proposal (`CONTRIBUTING.md:519`). It printed the settle (`skills/settle/SKILL.md:261`) and the measuring script's text (`skills/verify/scripts/session_cost.py`), which are not a work item's run and stand. The rest of its lines are writes the rule covers: `skills/implement/orchestration.md:178`, `:227`, `:259` and `:625`, `skills/verify/orchestration.md:127` and `:174`, `skills/code-review/orchestration.md:200`, and `docs/running/the-run.md:71-75`. Command 3 printed `frame/plan.md:75` alone. That line is the orchestrator's dated judgment row of round 1, a record of what was decided then, and it stands. This pass weighed `docs/running/measuring-a-run.md:89-93` as the round did. The weighing in a release pull request's body, and the issue that follows a reading judged `worse`, belong to a release and not to a work item's run. Both are writes to the repository's own pull requests and issues, so the rule would cover them if a run made them, and no change is owed. `frame/design.md:39` and `:49` are the framer's, and the fold at 2fe057bf1 changed them. HEAD's text agrees with both. Commit 447a58f89 rewraps `docs/running/the-run.md:87-98`, because 2c740d03d left an 89-column line there. `git diff 2c740d03d HEAD --ignore-all-space --word-diff=porcelain -- docs/running/the-run.md` printed no changed word. `bin/test tests/hooks/test_ask_under_automation.py tests/text tests/behaviour -q` gave 907 passed, 10 skipped and 1 warning, and the warning is at `skills/code-review/SKILL.md:262`, a file this pass does not change. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` ran inside that suite. *Command P2* printed nothing and exited 0.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: `bin/agentic pr-body agentory/threads/1796016328-stops-only-for-what-leaves-the-machine --body <scratch>/body.md` exited 0 at `ac2af32ed`, so every quote in `pr.md` stands in the file it cites. The `grep` of round 1's `evidence:` line printed the failure direction at body line 9, the prompt budget at line 13 and what the hook reads at line 14. `pr.md:10-11` and `:15-16` carry the two *Alternatives considered* pairs that give the reason for the direction and for keeping the hook. The other lines the `grep` printed are the round record's own copy of finding 2 (executed; `pr.md:4-16` read).

```iadd
confirms: round-1#3
```
What holds: `skills/implement/orchestration.md:247-252` now says that a need the batch missed costs a round trip, and that on a run whose row does not read `no` the run does not stop at that line. The run leaves what the need holds back for the person, and the line reaches the person undelivered at the end of the run. The sentence no longer describes a stop that `docs/running/the-run.md:33-58` forbids. The instruction to put such a line in the batch stands (read). The fix pass wrote "what the need holds back" in place of the snippet's "that act", because a credential or a permission is not an act. That reading holds.

```iadd
confirms: round-1#4
```
What holds: `skills/implement/SKILL.md:331-335` says that the work item's `pr.md` quotes the row "at the top of the pull request body where one opens and on the branch handed back where none does". This matches design D4 and D5 and the judgment row at `frame/plan.md:73`. `git grep -n -F 'request body quotes the row' -- .` printed only round 1's own lines that quote the old wording (executed). `f0497bdbc` changes only the wrap of the same paragraph (read).

What matched: round 1's finding 1, for the four writes it listed. The rung 2 and rung 3 writes, the prevention-home comment, the flow-log comment and the branch workflow run are now each named as the run's own at `docs/running/the-run.md:65-73`, with the section that orders each. Each cited section stands at the target: `skills/implement/orchestration.md:21` and `:193-200`, `skills/verify/orchestration.md:123-128`, and `skills/code-review/orchestration.md:292` and `:420-425` (read). Finding 1 above concerns only the writes the list leaves out.

What matched: design D8's reasons and *Scope* item 1 against `docs/running/the-run.md:61-92` at the target, apart from the closed list of finding 1. The paragraph keeps the acts that wait, the D4 row, the run going on to its destination, the `.env` and scratch files, the reversible handling of a destructive act, and the secret rule (read). `README.md:158-165` and `README.ko.md:161-168` state both parts of the exception, the second through examples. `README.md:162-163` says the plugin asks these writes "of every run". The Korean sentence reads "of a run", and no run makes a workflow run unless the risk is platform-specific. A person reads this sentence and no step acts on it, so the round opens no finding for it.

What matched: the fix diff adds no test and changes no Python file, so no new case is owed a reading against its group. The first paragraph of *The run*, which `hooks/ask-under-automation.py#LEAD` prints, is unchanged by the fix diff. `bin/test tests/hooks/test_ask_under_automation.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` printed 44 passed (executed). *Command P2* of `frame/plan.md` printed nothing, and `diff` against `frame/keep-2.txt` exited 0 (executed).

What matched: the work item's records that state the present, read whole at the target. `frame/questions.md:9` points to D8, which stands under *Grounding* at `frame/design.md:39`. `frame/plan.md:51`, `:57` and `:75` state the category and stand, apart from what finding 1 says of D8 and *Scope* item 1. `gaps.md` labels the broad gate `unverified` with the orchestrator as its answerer. Every run in the phase records and in the fix pass's answers is narrow, so the label is honest (read). The round ran no broad gate. The other work items' frames that cite `docs/running/the-run.md` *The run* or `skills/code-review/gate-to-pull-request.md` are of released items whose text is already in the base, and none of them is an unsettled `## Rule changes` that this diff contradicts (executed: `grep -n -F` over `agentory/threads/*/frame/design.md` outside this item's directory).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check | `agentory/config.json` `Broad gate` | the orchestrator's broad run |
| The hook on Linux and Windows, and the `py -3` half of its command | `gaps.md` *Not verified*, row 2 | the `tests` workflow's Linux and Windows legs at the pull request, read by the orchestrator; the `py -3` half, the repository owner on Windows hardware |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_ask_under_automation.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` in the clone | 44 passed |
| `bin/agentic pr-body agentory/threads/1796016328-stops-only-for-what-leaves-the-machine --body <scratch>/body.md` in the clone, then round 1's `grep` for the gate-change items | exit 0; body lines 9, 13 and 14 hold the failure direction, the prompt budget and what the hook reads |
| *Command P2* of `frame/plan.md` in the clone | `diff` against `frame/keep-2.txt` printed nothing and exited 0 |
| `git grep -n -F 'request body quotes the row' -- .` in the clone | only `trail/rounds/round-1.md` lines 112, 115 and 128 |
