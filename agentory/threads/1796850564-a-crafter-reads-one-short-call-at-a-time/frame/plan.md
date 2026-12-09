# Implementation Plan: 1796850564-a-crafter-reads-one-short-call-at-a-time

## Technical context

The tree as read at `d30a048f94f8a883804aee78ce24e4d684488539`.

- `hooks/hooks.json`, which registers the plugin's hooks in the form H4
  takes. That a plugin's hook fires inside a sub-agent and carries
  `agent_type` is `frame/design.md` G8 and G10; that a `PostToolUse` hook's
  `updatedToolOutput` becomes the `Bash` result the sub-agent receives is
  G8; that a `PostToolBatch` hook sees one batch as one event is G9.
- `hooks/edit-leaves-copies.py`, a `PostToolUse` hook that prints its JSON
  object to the session, and `hooks/spawn-marks-orchestrator.py` with
  `lib/session_mark.py`, which read the payload's `agent_id` and write under
  the clone's common git directory, the place H2 takes.
- `agents/crafter.md` *Order of work*, whose step 2 lists what the crafter
  reads first, and whose `tools:` line #1919 set (read): it holds `Bash`,
  `Read`, `Grep`, `Glob` and `PowerShell` among others, and no `Agent`.
- `tests/behaviour/test_chain_hooks_hardening.py`, which lists the entries
  and files of `hooks/`, and the places G13 names.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Hold a crafter's long `Bash` output in a file by a `PostToolUse` hook that replaces the result (H1, H2) | The crafter needs a held line and reads the file again, one call at full context | chosen: it lowers the context of every later call with no fresh spawn and nothing for the crafter to remember, and its bound is the largest of the corrected readings (`frame/design.md` G2, G5); G5 puts the share of held files read again that would cancel it above 100% |
| Also hold a crafter's long output of a failed `Bash` call, by a hook on `PostToolUseFailure` | Its share is under the A/B's resolution: of 5,873 crafter `Bash` results past 6,000 bytes in the Owlery transcripts, 34 failed, 0.6% of the results and 0.4% of their bytes (`trail/rounds/round-1.md` finding 3); and whether `PostToolUseFailure` takes `updatedToolOutput` is unread, its input carrying `error` and no `tool_response` by the harness's hook table in 2.1.335 (the same finding), so the hook may not be able to replace the result at all | rejected: the hook stays on `PostToolUse` alone, and row *Long output held* of `frame/design.md` states what a failed call's output does |
| Rewrite the command in a `PreToolUse` hook (`updatedInput`) so its output goes to a file | A heredoc, a `cd` or a quoting form the wrapper does not foresee changes what the command does, and the docs say auto mode can deny a call a hook changed | rejected |
| Lower the harness's own limit on a result (G6) | The limit is a setting of the person's environment and not the plugin's, and it would reach every session and every agent, measured nowhere | rejected |
| Hold `Read` results too | A `Read` result is the text an `Edit` is built from, so a held one is read again at full context, the cost that rejected the budget cut | rejected |
| Exempt from the hold the commands that print a file's lines (`sed -n`, `cat`, `head`, `tail`) | G5: the bound falls from 15.6% to 2.8% | rejected |
| H1's threshold of 6,000 bytes with 2,000 bytes kept | A lower threshold holds results the crafter reads whole and adds calls; a higher one leaves the saving | chosen: G5 computed the bound at these values, and the saving survives even a read of every held file; the harness's own limit of about 30 KB (G6) bounds the threshold from above |
| H2's file under the clone's common git directory, removed after H2's age | A held file is removed while its crafter still needs it | chosen: `CONTRIBUTING.md` *House rules* keeps its word, as the `Agent` hook's marks and the stamp's files keep it; a held output is read within its spawn, and the age bounds what the clone keeps without a step anybody must remember |
| H2's file beside the transcript, under the harness's `<session>/tool-results/` (G6) | The path is the harness's own layout, derived from `transcript_path`, and any release may move it; the file stands outside the repository, against `CONTRIBUTING.md` *House rules* | rejected |
| H2's file under the system's temporary directory | It stands outside the repository, against the same house rule, and each system cleans it on its own schedule | rejected |
| The reads line H3 from a `PostToolBatch` hook | The crafter reads the line and still issues its reads one at a time, and the hook then costs the line's tokens and one process per batch | chosen: G9 shows the event sees each batch whole, so the line can name what a batch held; it reaches the crafter at the moment of the habit, which a rule read at the spawn's start did not reach (G7); its effect is H3's count and the tools per call in the A/B |
| H3 from a `PostToolUse` hook | The event fires once per tool, concurrently for a batch, so it cannot tell three reads in one message from three messages of one read (G9's docs) | rejected |
| Another sentence in `agents/crafter.md` or in the contract asking for batched reads | G7: contract rule 10 and the harness's own prompt have asked it since 2026-09-03, and 5,436 of 5,916 tool calls of the top 15 went alone | rejected |
| Keep contract rule 10 beside H3 | Two texts ask one thing of the crafter | chosen: the premise that keeps it is that rule 10 binds every agent and every run of independent commands, while H3 reaches only the crafter's reads (read: `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs*); H3 cites the rule and restates none of it |
| Replace contract rule 10 by H3 | The proofer, the framer, the inspector and every run of independent commands lose the rule, and no hook stands in for them | rejected |
| One module for both hooks | One file answers for two subjects, what a result holds and when reads go one at a time | rejected |
| The crafter opens the files the frame's *Scope* items name in one call, the one after its records' call, before any search for them (*Scope* item 4) | The files are carried from the second call, which G4 counts at 2.1% of the weight; they cannot go out in the records' call, since the crafter learns them from `frame/design.md` | chosen: G4 nets 7.7% from folding the searches for those files into one call, which the second call keeps less that one call, and the step runs once, at the spawn's start, where the order of work is followed |
| The frame hands the crafter a table of coordinates by file and function | `agents/framer.md` *A frame states the plan and leaves the code to the build* leaves units of code to the build; G4 shows that 65% of the coordinate searches looked for what no frame named; and the approved A/B fixes the item's frame, so it cannot measure a change to framing | rejected |
| Searches handed to a short-lived agent that returns coordinates | Contract rule 6 withholds spawning from every agent, the crafter lists no `Agent` tool, and `ctx.py` computed -6.4% of the crafter's weight at the measured floor of such an agent, 44k (`frame/design.md` G3's run, executed) | rejected |
| A phase cut at a context budget and continued by a fresh crafter from a handover | The issue's second comment: the phase's crafter weight rose 30%, the calls 70%, the cache-write weight 2.4 times and the output 1.5 times | rejected |
| A lower threshold for the harness's compaction | It is a setting of the person's environment, and a compaction writes the cache again from a summary, as the fresh crafter of the row above did | rejected |
| Waits by the harness's completion notice in place of polls | G2 puts the saving at 0.7% to 1.0%, and G11 shows a sub-agent still spends one call on each wait | rejected |
| The records and the plugin's texts a crafter reads, trimmed | Most of their 11.8% (G2) is the frame and the records the build stands on, and the largest single text is a skill every party opens (`frame/design.md` *Scope*, out of scope) | rejected |
| The A/B on Owlery item `1796730553` again (G12) | The item may favour one side by what it asks of the crafter | chosen: the item sits in the band the issue names, and the earlier machine's runs of it stand as context beside this machine's, not as the baseline |
| The A/B on another item of 500 to 1,999 lines | No earlier run of the item gives context to this machine's | rejected |
| Side A at this branch's base `8ef23ec1d` | Side A's crafter is not the "crafter of 0.54.0" the issue's *Done when* names | chosen: at the base the crafter holds #1919's tool list (G12), so side A and side B differ by #1917's change alone; the issue was filed before #1918 landed, and the record says how it reads the issue's words |
| Side A at the tag `v0.54.0` | Its crafter carries no `tools:` line and inherits every MCP tool of the session (G12), so side B's lower floor counts #1918's saving as #1917's | rejected |
| Each run from a fresh clone of Owlery at `2ad9bcba`, the item's frame commit (G12) | The item's frame as first committed may differ from the frame its build later folded | chosen: it is the same base as `174d592f78fc` and holds the frame before any phase was built, and both sides start from the same clone, so the comparison within this machine stands |
| Owlery at `174d592f78fc` with the item's frame copied from `545e37ce8f63` | At `545e37ce8f63` the item's plan records phase 1 as built and holds the run's later judgments (G12), which a crafter reads as the phase done | rejected |
| The targets of row *A/B run* | With two runs a side, a move of 10% can fall inside the spread of side A's own runs, 16% in G12 | chosen: weight per spawn at 90% asks less than G5's bound for the hold alone, which reads of held files lower, and counts nothing for H3 or *Scope* item 4; the context per call at 90% follows from the held bytes leaving every later call; the calls at 110% catch reads of held files that would repeat the budget cut's rise in calls. A record that reads no result or misses a target goes to the framer as a fold with each hook's own reading, and the fold's default keeps a hook whose reading shows its effect and drops one whose reading shows none |
| How `hooks/crafter-reads-in-a-row.py` tells a `Bash` command that only reads | | left to the build: no other person, program or later phase reads the guess, which decides only whether H3 reaches the crafter, and the A/B counts H3 whichever way it is taken. Where the count is kept, and what the hook reads, writes and removes for it, are stated in the second `add` of `frame/design.md` `## Rule changes`, which the settle carries into `docs/running/what-a-script-gates.md` *The checks* |
| Each place outside the policy root that states the plugin's hook set beyond those G13 names | | left to the build: the proofer reads each further place the build finds, and what it did there, in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A crafter's long output of a command that succeeds waits in a file under the clone's git directory, and the crafter sees its first and last lines with the file's path. *Scope* items 1 and 5, and items 3 and 6 for this hook; H1, H2, and H4's `PostToolUse` entry | `bin/test tests/hooks/<the module's case file> -q` and `bin/test tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py tests/behaviour/test_both_editions_carry_the_same_folds.py -q`. Rows *Long output held* to *Older harness* of `frame/design.md` *User scenarios & acceptance* on the real path, by the orchestrator, since the run spawns an agent: G8's probe rerun with a `git clone --no-local` of the branch at the phase's commit as `--plugin-dir` and the installed plugin disabled, spawning `agentic:crafter` to run one command whose output passes H1's threshold and one that prints the held file, read from the sub-agent's transcript for H1's first line, the file at H2's path and the second result whole | d01f421c3 |
| 2 | H4 | A crafter is told when its reads go out one call at a time, and, in the call after the work item's records, opens the files its frame names together, before any search for them. *Scope* items 2 and 4, and items 3, 5 and 6 for this hook; H3 and H4's `PostToolBatch` entry | `bin/test tests/hooks/<the module's case file> -q`, the three behaviour files of phase 1, and `bin/test <the case file that reads agents/crafter.md> -q`. Rows *Reads line* and *Reads line, other parties* on the real path, by the orchestrator, since the run spawns an agent: G9's probe rerun with a clone of the branch at the phase's commit, three batches of one read and then one batch of two, read from the sub-agent's transcript for one H3 attachment. Row *Opening read* by the case reading `agents/crafter.md` in the tree. *Done when* items 1 and 2: `frame/design.md` G1 to G7 and row *A/B run*, read by the proofer and the inspector beside the scripts the orchestrator posts on #1917. *Done when* item 3, by the orchestrator, since the run spawns agents: each run starts from a fresh `git clone --no-local` of Owlery checked out at `2ad9bcba` on a branch named as the item's `routing.md` names it (G12), with `pnpm install --frozen-lockfile --prefer-offline`, and item `1796730553`'s phase 1 is built four times on this machine in the order A, B, A, B, each by `claude -p <one prompt, the same for the four runs, that has the session spawn the crafter for that phase> --plugin-dir <side> --model claude-opus-5-5 --settings '{"enabledPlugins":{"agentic@agenticseal":false}}'` with no permission bypass, side A a clone of this branch's base `8ef23ec1d` and side B a clone of this branch at this phase's commit; the record says that the issue's "crafter of 0.54.0" is read as the crafter at the base, so that the A/B measures #1917's change alone, and it reads the crafter sub-agent transcripts for row *A/B run*'s four measures, and for side B's count of H1 results, the share of held files a later call read, the share of calls holding two or more tools against side A's, the count of H3 lines and the reads of held files a permission refused (`frame/questions.md` Q1); it is posted on #1917 and closes the phase's `gaps.md` row. *Done when* item 4 is a later act: the A/B above holds the rule before the merge; the act that first applies it is the rerun of MichaelYcJo/owlery#1168's `attrib.py` and `deep.py` over the first Owlery milestone run under the release that carries this work, posted on owlery#1168 and on #1917; its party is the orchestrator of that Owlery run, at the run's end | 0bbc93a7b |

## Overlap with the release

The spawn and the issue name #1918 and #1916 of the milestone
`release: 0.55.0`; their pull requests #1919 and #1920 were merged into the
release branch before this work item's branch was cut (read on 2026-12-10
with `gh issue list` and `git log`), so this branch holds both and neither
meets an open change of this work.

## Operational impact

- **Failure direction**: the hold lets less of an output into the
  crafter's context. A wrong hold costs the crafter one read of the held
  file; a wrong pass-through costs only context. Neither hook refuses a
  call or stops a turn: H4's commands end in ` || exit 0`, and the reads
  hook never prints `decision`, `continue` or `stopReason` (row *Reads
  line*).
- **Prompt budget**: the change asks a person nothing. Whether a crafter's
  read of a held file under the clone's git directory meets a permission
  prompt under a person's settings is `frame/questions.md` Q1, which the A/B
  reads.
- **Platforms not tested**: Linux and Windows. On Windows the hook runs
  through the commands' `py -3` half, and a `PowerShell` result is not held
  (`frame/design.md` *Scope*, out of scope).
- **What it reads**: the rows `## Rule changes` of `frame/design.md` adds
  to `docs/running/what-a-script-gates.md` *The checks*.
- **Compatibility**: every `Bash` call and every batch of tool calls, in
  every session where the plugin is enabled, starts one Python process,
  which exits once it reads an `agent_type` other than `agentic:crafter`.
  For a crafter's batch the reads hook also starts git for the common git
  directory and writes or removes the crafter's count file under
  `agentic-reads/` there, as the second `add` of `frame/design.md`
  `## Rule changes` states. Held outputs take room in the clone's git
  directory until H2's age removes them, and a count file of a crafter
  stopped within a run until that row's 7 days remove it.
- **The A/B run** costs about USD 50 on the owner's account, approved in
  the batch of 2026-12-10.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
