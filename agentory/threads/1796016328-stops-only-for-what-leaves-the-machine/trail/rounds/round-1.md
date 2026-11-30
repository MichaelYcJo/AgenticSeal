# Review round 1: 1796016328-stops-only-for-what-leaves-the-machine

```iadd
target: d9cbd8f14 against origin/release/next
```

The round reviewed the branch against `origin/release/next` at `fdab25567`, its merge base. It worked in a `git clone --no-local` of the branch at `d9cbd8f14`. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-2.txt`, `gaps.md`, `changelog.md`, `pr.md`, and both phase records. No `pr.<lang>.md` stands, and none is owed, because `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared.

## Findings

### 1. The rule that an act leaving the machine waits contradicts the writes to GitHub that the policy orders the orchestrator to make during a run

```iadd
severity: must
location: `docs/running/the-run.md:61-65`, `docs/running/the-run.md:29-30`, `skills/implement/orchestration.md:200`, `skills/verify/orchestration.md:123-128`, `skills/code-review/orchestration.md:422-425`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/design.md:47`
evidence: executed `git grep -n -I -E 'gh (issue (comment|create|edit|close)|workflow run|pr (comment|edit|merge|ready)|api -X|release create|label)|a comment on (that|the|its) issue|flow log.s comment|posts? (a|the|one) comment' -- skills/implement skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md skills/verify/orchestration.md docs/running agents` and `git grep -n -I -E "outside service|leaves? (the|your) machine|떠나는" -- .` at `d9cbd8f14`; read `docs/running/the-run.md:26-31`, `docs/running/the-run.md:61-79`
```

Why it matters: the new paragraph of `docs/running/the-run.md` *The run* (lines 61 to 65) says that an act that leaves the machine waits for the person. Its only exceptions are pushing the work item's own branch and opening its pull request. It names "a write to an outside service" and "a message sent" among the acts that wait. The orchestrator reads this as a rule to keep. The same policy orders the orchestrator to write to GitHub during a run, and none of these writes is the branch's push or the opening of its pull request:

- the leftover table of the same section, rung 2 at line 29: "a comment on that issue", and rung 3 at line 30: "a new issue labelled `from-review`";
- `skills/implement/orchestration.md:200`: the orchestrator "records the home in a comment on the issue of the work item in progress";
- `skills/verify/orchestration.md:123-128`: when a run ends, the orchestrator "posts the numbers, and what they say, as one comment on one of this repository's two measurement logs";
- `skills/code-review/orchestration.md:422-425`: where the risk is platform-specific, the orchestrator runs `gh workflow run tests --ref <branch>`.

An orchestrator that keeps the new rule leaves each of these as a `frame/questions.md` row and does not post it, so a deferred finding never reaches the issue that owns it and the flow log stays empty. An orchestrator that keeps the older text breaks the new rule. The two readings give different runs, and nothing in the tree says which one wins. The `gh api -X PATCH` of the body in `skills/code-review/gate-to-pull-request.md:56` updates the work item's own pull request, so it falls under the exception as written, and this finding does not count it.

The list above is a sample (contract rule 12). It was built by searching for the `gh` subcommands that write and for wording that names a comment or a post, so a write described in other words escapes it. #1681's text sets the exception as "the work item's own branch and pull request" and does not name the plugin's own issue traffic. So the choice is the framer's under a fold, or the owner's where the framer judges that #1681 meant these writes to wait. Design *Scope* item 1 states the exception as #1681 gives it, and its *Out* bullet leaves any further exception to #1682. #1682 owns the merge into the release branch, not these writes. The snippet below takes the reading the orchestration documents already rely on. Where the framer takes the other reading, each place in this finding's `location:` changes instead.

The exception is also stated, in the same words, at `README.md:158-160`, `README.ko.md:161-163`, `skills/implement/orchestration.md:511-512`, `changelog.md:3` and `:10`, `frame/design.md:47` and `frame/plan.md:57`, which the search above printed. The fix pass owes each of them the same change.

```markdown
**An act that leaves the machine waits for the person, except the acts
this policy orders of the run itself: pushing the work item's own branch
and opening its pull request, which are the run's destination, and the
writes to the repository's issue tracker and CI that the orchestration
documents order of a run.** Those writes are a comment on an issue that
owns a deferred finding or a prevention home, an issue a leftover finding
opens, the run's measurement comment on the flow log, and a workflow run on
the work item's branch. A deployment, a publication, any other write to an
outside service, any other message sent and a push to any branch other than
the work item's own are acts that wait.
```

```iadd
verdict: fixed 5d572ceb9
location: `docs/running/the-run.md:61-78`, `skills/implement/orchestration.md:509-518`, `README.md:161-164`, `README.ko.md:163-166`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/changelog.md:3`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/changelog.md:10`
answer: Built design D8, which the framer folded at 47d4684cb, at each place D8 lists. The fix is written in the pass's own words, not pasted: the paste-ready text was read against D8 and then extended. *The run*'s second paragraph now names both parts of the exception in its bold sentence. It lists the tracker and CI writes, each with the section that orders it, gives D8's reason, and says the acts that wait are any other write to an outside service and any other message sent. Both READMEs, the *Under agentic* bullet of `skills/implement/orchestration.md` and the changelog fragment's first bullet and first process row state both parts in their own words. A first wording shared a 16-word run between `README.md` and the orchestration document, and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused it. `frame/design.md:47` and `frame/plan.md:57` are the framer's, rewritten at 47d4684cb. The two listing commands of `evidence:` were run again at f0497bdbc. The first prints `docs/running/the-run.md:29`, `skills/implement/orchestration.md:200` and `skills/code-review/orchestration.md:424`, which are writes the rule now names as the run's own. It also prints `skills/code-review/gate-to-pull-request.md:21`, `:56`, `:57` and `:121`, the body update of the work item's own pull request, which the finding already left under the exception. The second prints the rule and each place this pass rewrote: `docs/running/the-run.md:61`, `:76` and `:91`, `skills/implement/orchestration.md:514`, `README.md:158`, `README.ko.md:162`, and `changelog.md:3` and `:10`, each followed by the exception within its own sentence or the next. It prints the framer's lines `frame/design.md:39`, `:49` and `:101`, and `frame/plan.md:57` and `:75`: D8, *Scope* item 1, the dated *Removes* row and two rows that already state both parts. It prints `gaps.md:9`, which names the paragraph for a reader. It prints `skills/implement/orchestration.md:247`, a *Done when* need, which finding 3 covers, and `tests/skills/test_session_cost.py:4126` and `:4948`, which speak of a transcript or a table that leaves the machine, another fact. Ran `bin/test tests/hooks/test_ask_under_automation.py tests/text tests/behaviour -q`: 907 passed, 10 skipped. *Command P2* printed nothing.
```

### 2. The pull request body does not carry the prompt budget, the failure direction with its reason, what the gate change removes or what it reads

```iadd
severity: must
location: `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/pr.md:4-8`
evidence: executed `bin/agentic pr-body agentory/threads/1796016328-stops-only-for-what-leaves-the-machine --body <scratch>/body.md` (exit 0) and `grep -n -i -E 'prompt budget|failure direction|refuses more|refusing more|## Removes|What it reads' <scratch>/body.md` (no line printed); read `CONTRIBUTING.md:369-428`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/trail/phases/phase-1.md:25-31`
```

Why it matters: the work changes a gate, `hooks/ask-under-automation.py`. `CONTRIBUTING.md` *What a change to a gate must carry* says that "the pull request says" the failure direction "and why that direction is the cheaper mistake here". It also asks the pull request to state the prompt budget, what the change removes and what the gate reads. Of the prompt budget and the removal it says: "Both are answered in the pull request body or they are not answered." `agentic pr-body` composes the body from `pr.md`, the changelog fragment, the plan's `## Phases`, the phase records' paths, the round and gate blocks, `gaps.md` and `frame/questions.md` (`skills/code-review/scripts/pr_body.py` docstring). The composed body at the target holds the platforms not tested, through `gaps.md`'s second row. It does not hold the other four. The build wrote them in `trail/phases/phase-1.md:25-31` *What the gate change carries*, and the body names that file by its path alone. The changelog fragment says that the hook "now refuses unless the row reads `no`", so the direction can be inferred. It gives no reason that refusing more is the cheaper mistake.

The precedent in the tree is `agentory/threads/1795946399-hook-reads-its-own-worktree/pr.md`, which quotes its failure direction and its prompt budget from its `frame/plan.md` *Operational impact*.

Each line below was checked with `grep -rlF` against the work item's directory at the target, and each stands in the file its coordinate names. The two *Alternatives considered* rows give the reason for each direction as an `Approach` cell followed by its `Verdict` cell. The first row is a wrong allow and why it was rejected. The second row is why the hook is kept and nothing is removed in its place.

```markdown
- "Failure direction: the hook refuses more. An absent or unreadable row now refuses, where it let the call through at `ce27e958e`." (`trail/phases/phase-1.md` *What the gate change carries*)
- "Keep the hook letting a call through for an absent or unreadable row, refusing a `yes` alone" (`frame/plan.md` *Alternatives considered*)
- "rejected: under the new rule a run stops only where a person chose it, and `no` is the one value that choice writes (design D3)" (`frame/plan.md` *Alternatives considered*)
- "A routing written by hand with no `Automation` row refuses every question on its branch, and the session passes each through the marker." (`frame/plan.md` *Technical context*)
- "Prompt budget: the change adds no question." (`trail/phases/phase-1.md` *What the gate change carries*)
- "What it reads: the same form, `hooks/ask-under-automation.py#MARKER` followed on its line by a reason, and the same `Automation` row; the comparison changes from `yes` to not `no`." (`trail/phases/phase-1.md` *What the gate change carries*)
- "Remove the hook, since no question is owed after the batch on a run that does not read `no`" (`frame/plan.md` *Alternatives considered*)
- "rejected: the premise that keeps the hook is that a rule read half an hour earlier was broken once on record (design F5), and nothing since shows the orchestrator keeps it unprompted" (`frame/plan.md` *Alternatives considered*)
```

```iadd
verdict: fixed a7719727d
answer: The orchestrator added the eight quotes of the paste-ready fix to `pr.md` at a7719727d; this pass made no change for it. The `evidence:` commands were run again at f0497bdbc. `bin/agentic pr-body agentory/threads/1796016328-stops-only-for-what-leaves-the-machine --body <scratch>/body.md` exited 0. The body now prints the failure direction at line 9, the prompt budget at line 13 and what the hook reads at line 14. The two *Alternatives considered* pairs carry the reason for the direction and for keeping the hook. The `grep` also prints the round record's own copy of this finding, at body lines 76 and 81.
```

### 3. The batch section still says a need the batch missed stops the run, which the new rule says no longer happens

```iadd
severity: should
location: `skills/implement/orchestration.md:245-249`
evidence: executed `git grep -n -I -i -E 'minute thirty|mid-run|during the run|in the middle of the run|outside service|leaves the machine|irreversib|cannot be taken back' -- docs skills agents templates README.md README.ko.md CONTRIBUTING.md` at `d9cbd8f14`; read `skills/implement/orchestration.md:240-249`, `docs/running/the-run.md:33-79`
```

Why it matters: `skills/implement/orchestration.md:245-249` has the orchestrator put each *Done when* line that "needs a real session, a credential, an outside service or a permission" in the batch. It gives the reason: "a need it carries that the batch missed stops the run when the work reaches that line." At the target, `docs/running/the-run.md` *The run* says that no decision about the branch's content stops a run whose row does not read `no`. It also says that an act that leaves the machine is prepared, left as a `frame/questions.md` row, and that the run goes on to its destination. So the stated reason now describes a stop that the rule forbids. An orchestrator weighing the batch reads it, and the same orchestrator at minute thirty may read it as leave to stop. The instruction to put such a line in the batch still holds, because a missed need now reaches the person undelivered at the pull request, a round trip later. Only the reason changes.

The search above is a sample (contract rule 19) and printed no other statement of a stop for a missed need. *Command P2* in `frame/plan.md` does not hold this wording, and the phase 2 record does not name the passage, so the build's read of the old rule's statements missed it.

```markdown
real session, a credential, an outside service or a permission. A *Done
when* line is what the run must deliver, so a need it carries that the
batch missed costs a round trip. On a run whose `Automation` row does not
read `no`, the run leaves that act for the person as
`docs/running/the-run.md` *The run* states, and the line reaches the person
undelivered at the end of the run.
```

```iadd
verdict: fixed 5d572ceb9
answer: The finding holds, and the pass wrote the fix in its own words. The paste-ready text says the run "leaves that act for the person", but the need the sentence names may be a credential or a permission rather than an act. So `skills/implement/orchestration.md:247-252` now says that a need the batch missed costs a round trip, and that on a run whose row does not read `no` the run does not stop at that line. It leaves what the need holds back for the person, as *The run* states, and the line reaches the person undelivered at the end of the run. The `evidence:` command was run again at f0497bdbc. The finding's other lines still print and stand. `CONTRIBUTING.md:394`, `skills/implement/orchestration.md:266`, `skills/implement/routing-question.md:17` and `skills/implement/multi-repository.md:12` give the cost of a late question as the reason to ask in the batch, which the rule keeps. `docs/running/the-run.md:38`, `:49` and `:57`, `README.md:165`, `skills/implement/orchestration.md:366` and `:493` and `skills/implement/routing-question.md:100` state the rule or the person's own choice. `docs/running/the-agent-set.md:252` and `docs/running/what-a-script-gates.md:75` use "mid-run" of another fact. The places that name an act leaving the machine are finding 1's.
```

### 4. The definition of a row that a person answers says the pull request body quotes it, also where no pull request opens

```iadd
severity: should
location: `skills/implement/SKILL.md:331-335`
evidence: executed `git grep -n -F 'request body quotes the row' -- .` at `d9cbd8f14`, which printed `skills/implement/SKILL.md:333` alone; read `skills/implement/SKILL.md:329-336`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/plan.md:73`
```

Why it matters: the orchestrator's judgment of 2026-11-30 (`frame/plan.md` *Judgments of the run*, row 1) holds that on a run whose `Destination` reads `stop before the pull request`, a default reaches the person through the `pr.md` committed on the branch handed back. The design folded that judgment into D4 and D5. Commit `a410c2cc3` carried it into `docs/running/the-run.md`, both READMEs and `changelog.md`, but `skills/implement/SKILL.md:331-333`, written by this diff for D5, still says that "the pull request body quotes the row for the person to overturn". On that destination no pull request body exists. A builder or an orchestrator that reads the definition would look for a body that never opens. The search above lists the one statement of this wording. A statement in other words could escape it (contract rule 19), and the changelog fragment and the READMEs, which carry the fact in other words, already name the branch handed back.

```markdown
what the product should be, or a value somebody has to be accountable for.
Where the work item's `Automation` row does not read `no`, such a row does
not block the build: the run builds on the row's default, and the work
item's `pr.md` quotes the row for the person to overturn, at the top of the
pull request body where one opens. Where it reads `no`, the orchestrator
may put the row to the person (`docs/running/the-run.md` *The run*).
```

```iadd
verdict: fixed 5d572ceb9
answer: The finding holds, and the pass wrote the fix in its own words to match design D4 and D5 as folded. `skills/implement/SKILL.md:331-335` now says that the work item's `pr.md` quotes the row for the person to overturn, at the top of the pull request body where one opens, and on the branch handed back where none does. Commit f0497bdbc rewrapped the paragraph's short line. The `evidence:` command `git grep -n -F 'request body quotes the row' -- .` was run again at f0497bdbc and printed nothing.
```

## Confirmations

What matched: `hooks/ask-under-automation.py:187` keeps each pair whose `automation` is not `routing.AUTOMATION_NO`, as design D3 and *Scope* item 2 state. `lib/routing.py#parse` returns `None` for an absent or unreadable row, so both refuse. `LEAD` at `:78` opens the first paragraph at `docs/running/the-run.md:33`. `_reason` at `:129-173` names the row, the work items with their branches, and the two examples after the marker, as *Scope* item 2 states. `MARKER`, `STATED`, `NEAR` and `hooks/hooks.json` are unchanged. Read, and executed: `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` printed 117 passed.

What matched: the phase 1 claim that S2's case is red against the old filter. `bin/agentic mutate hooks/ask-under-automation.py --replace '!= routing.AUTOMATION_NO' '== routing.AUTOMATION_YES' --tests "bin/test tests/hooks/test_ask_under_automation.py -q -p no:xdist -k absent_or_unreadable"` printed `red`. Both members failed on `assert out, "the hook let the call through"` (executed). The absent member's assertion that its `routing.md` holds no `Automation` row keeps it apart from the unreadable member, as `trail/phases/phase-1.md:17` claims (read).

What matched: #1675's *Done when*. `skills/implement/routing-question.md:127-130` and `skills/implement/orchestration.md:506-512` give `agentic` `Automation` `yes` for every item. `tests/behaviour/test_waiver_decided_at_start.py:525-576` holds both passages and that neither offers `no` (read; executed in the run above). The case covers a fact that no other case of its group holds. `test_the_section_gives_the_automation_row_its_two_answers` reads only the table's vocabulary. The S2 case is likewise the only case of its group that holds an absent or unreadable row.

What matched: #1681's *Done when*, read against `docs/running/the-run.md:33-79` for design S7 and S8, the third row of `gaps.md` *Not verified*. The rule says what stops a run, and a scratch file, a file outside the repository and a local `.env` are named among what the run makes and edits without asking (lines 72-74). An act that leaves the machine, other than the work item's own branch and pull request, is prepared, left as a `frame/questions.md` row, and the run goes on to its destination (lines 61-70). An act that destroys what the run did not make is taken reversibly or left (lines 74-78). A secret's value stays out of commits, records, `pr.md` and commit messages (lines 78-79). Each line of the *Done when* is met as written. Finding 1 is about what the exception leaves out, not about these lines.

What matched: `pr.md`'s five quotes stand in the files they cite, since `bin/agentic pr-body` composed the body and exited 0 (executed). The pairs follow `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*: the title prefix as `Judgment` then `Grounds`, and the framer's judgment left after the exchange as `Approach` then `Verdict`. `frame/questions.md` holds no row, so no default or act is owed a quote (read).

What matched: `gaps.md` labels the broad gate `unverified` with the orchestrator as its answerer, and the phase records list only narrow runs, so the label is honest (read). The round ran no broad gate.

What matched: the chain check, run before the record was written, printed no notice at a line of `frame/design.md` (executed).

The round checked two sentences that still put a condition on `Automation` `yes` and found that neither contradicts the new rule. `skills/code-review/orchestration.md:289` says a framer's spawn asks nobody where the row reads `yes`. The framer asks nobody on any route (`agents/framer.md`). `skills/implement/orchestration.md:298` says nobody is there to lift a rule under `yes`, which phase 2 weighed at `trail/phases/phase-2.md:7`. `frame/plan.md:73`'s grounds name `gaps.md` *Not done*, phase 2's row, which left the memo once commit `a410c2cc3` built the fold. The row is a dated judgment whose grounds state that moment, so it stays (contract rule 19). `skills/implement/orchestration.md:299-307` says the session "runs to the pull request", which was already untrue for a branch handed back before this diff, and this work did not change it.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check | `agentory/config.json` `Broad gate` | the orchestrator's broad run |
| The hook on Linux and Windows, and the `py -3` half of its command | `gaps.md` *Not verified*, row 2 | the `tests` workflow's Linux and Windows legs at the pull request, read by the orchestrator; the `py -3` half, the repository owner on Windows hardware |
| Whether #1681 meant the issue comments, the flow-log comment and the workflow runs that finding 1 lists to wait for the person, or to be the run's own | `docs/running/the-run.md:61-65` | the framer, through the fold of finding 1, and the owner where the framer judges #1681's text leaves it open |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` in the clone | 117 passed |
| `bin/agentic mutate hooks/ask-under-automation.py --replace '!= routing.AUTOMATION_NO' '== routing.AUTOMATION_YES' --tests "bin/test tests/hooks/test_ask_under_automation.py -q -p no:xdist -k absent_or_unreadable"` in the clone | `red`; both S2 members failed on the assertion that the hook let the call through; the clone's tree was clean afterwards |
| `bin/agentic pr-body agentory/threads/1796016328-stops-only-for-what-leaves-the-machine --body <scratch>/body.md` in the clone, then a `grep` of the body for the gate-change items | exit 0; the grep printed no line |
