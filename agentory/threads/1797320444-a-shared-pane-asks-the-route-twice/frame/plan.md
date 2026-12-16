# Implementation Plan: the plugin asks the route where Owlery's chain command already asks it in the same pane

## Technical context

The tree as read at `f0ad3b7a`.

- `lib/core.py`, `hooks/core-start.py` and the `SessionStart` entry of `hooks/hooks.json`: what the hook prints, and that it prints into a chain pane today (`frame/design.md` G5).
- `lib/optin.py`: an Owlery repository reads as opted in (G6).
- `skills/implement/orchestration.md` *Orchestrator: how the work is routed* and `skills/implement/routing-question.md`: the plugin's routing step, which the closing line sends a session to, and which this work leaves as it stands (G5).
- `tests/hooks/test_core_start.py`, `tests/lib/test_core.py`, `tests/behaviour/test_chain_hooks_hardening.py` and `tests/behaviour/test_every_entry_point_runs_at_the_floor.py`: the hook's cases, the list of what the hooks load, and the floor a hook's module runs at (G16, G17).
- `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself* and its `.ko.md` edition: where the rule goes (`frame/design.md` `## Rule changes`).
- `README.md`, `README.ko.md` and `SECURITY.md`: the sentences that say where the hook prints (G16).
- In Owlery's repository: `apps/desktop/src/daemon/pane-chain.ts`, `hooks.ts`, `chain-command-setup.ts`, `repositories.ts`, `apps/desktop/role-bundle/hooks/hooks.json`, and the bundle's `skills/inspection/SKILL.md` (G3, G7, G8, G11, G12). The plan changes none of them.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Option (c) at the `SessionStart` hook: it prints nothing where `OWLERY_CHAIN` holds a value (H1), beside Owlery's option (b) | Owlery renames the variable or stops setting it, and the plugin prints into chain panes again with no case here failing; the pane then stands as at `f0ad3b7a`, held by Owlery's heads alone. A process that inherits the variable outside a chain pane, such as a `claude` started from a chain pane's shell, gets no core. | chosen: it removes at the plugin's end what produces the second route question (G5), it is what the core's opening paragraph says of a session doing other work, and it takes 9,951 characters out of each start, clear and compaction of a chain pane at a short plugin root (G5). Each of these grounds holds whatever the real-pane check reads. |
| Option (a): the person disables one of the two products in each repository | The person runs both in one repository, the plugin in a terminal and Owlery in its panes (G15), so disabling either takes it from where it is used. | rejected |
| Keep the hook as it is and rely on option (b) alone | The pane holds two texts that each name the first step, and the model chooses between them. No run has measured which it takes (G2), and each chain pane pays for a core the plugin does not run there. The premise that would keep the hook, that Owlery's head alone holds the session, is unmeasured. | rejected |
| A rule in `skills/implement/orchestration.md` *Orchestrator: how the work is routed* that the orchestrator asks no route where the session's instructions name another program's | The session reads it only after it has taken the plugin's order and opened that file. It states Owlery's head a second time, and it holds the pane only by the model's judgment. | rejected |
| Keep printing the core in a chain pane and change only the closing line there | The session still holds the plugin's core beside the bundle's copy of the same rules at another version, and the plugin keeps a line naming Owlery's chain in step with Owlery's head. | rejected |
| The plugin steps aside in every hook where the variable stands | It widens the work past the route. The `AskUserQuestion` hook's meeting with Owlery's `ask` is owlery#467, whose choice is open on Owlery's side, and the other hooks put no question (G13). | rejected |
| Step aside where any `OWLERY_` variable stands, so the direct-route pane is reached | A shell pane holds the same variables (G7), so a `claude` a person types there would get no core while nobody routes it. | rejected |
| Hide `skills/implement/SKILL.md` from the listing in a chain pane | No frontmatter field lists a skill in some sessions only (G14), and disabling model invocation takes it from every session. | rejected |
| The judgment in `lib/owl_chain.py`, a module of its own (*Scope* item 1) | None found: it reads one environment, and `lib/core.py` asks it. | chosen: whether a session runs under Owlery's chain is a judgment of its own, and a later change to another hook (*Scope* Out) reads the same fact. |
| The judgment as a unit of `lib/core.py` | `lib/core.py` answers for what the hook prints. A later hook that steps aside would import the core's module for a fact unrelated to the core, or read the variable a second time. | rejected |
| The condition in `lib/core.py#output`, outside `#rendered` (*Scope* item 2) | None found. | chosen: `lib/core.py` stays the one definition of the hook's output, as its docstring says, and `agentic payload` counts `rendered` for a tree whatever the environment it runs in. |
| The condition in `hooks/core-start.py` | `lib/core.py`'s docstring, that it is the one definition of the hook's output, becomes false. | rejected |
| The condition in `lib/core.py#rendered` | `agentic payload`, run from a chain pane, would count no core for the session's row. | rejected |
| The rule in `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself*, both editions | A reader looking for a `docs/architecture.md`, as the issue names it, finds none (`frame/questions.md` Q1). | chosen: the section states what opts a repository in and what that turns on, and the rule is an exception to it for one session. |
| The rule in a new `docs/architecture.md` of this repository | A document of one paragraph, opened at no step, beside the section that already says what the opt-in turns on, and owing an index row and a `.ko.md` edition. | rejected |
| The rule in `docs/running/the-run.md` | That document binds an orchestrator's run, and the step aside acts before any orchestrator exists. | rejected |
| The real-pane check in three runs: the pane as this machine has it, the branch's hook under a real pane's environment, and the later act (*The real-pane check*) | The first run reads the released plugin and not this branch (G9), so it holds the issue's first *Done when* line for the person's setup as it stands, and the branch's effect in a real pane waits on the later act. | chosen: it is the run the owner's batch answer gives the session, on this machine's Owlery, and it changes nothing of the person's installation. |
| Load the branch's plugin into an Owlery pane, by changing the installed plugin, its marketplace, the person's shell or an Owlery account's folder | Each writes outside the run into an installation or settings that every session on the machine reads, or needs a sign-in of its own. | rejected |
| Take the first real-pane run before the build, and build only where it shows a second question | The grounds of the chosen row hold whatever the run reads, so the wait decides nothing and delays the build. | rejected |
| Whether `lib/core.py#output` reads the process's environment itself or is handed one by `hooks/core-start.py` | | left to the build: H1 is what Claude Code and the person read, and `agentic payload` calls `rendered`, so neither way breaks a reader. |
| Each further place outside the policy root that states where the hook prints, past the places G16's search listed | | left to the build: the proofer stands on it, and reads each place the build changed in `trail/phases/phase-1.md` under `## What this phase found`. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The plugin's session-start hook stays silent in an Owlery pane that carries the Owl Chain, and the plugin's documents and its rule say so. *Scope* items 1 to 6; H1. | The suite: `bin/test <file> ... -q` over the test files of *Scope* items 1, 3 and 5 and each file that reads what the phase changes, which the build finds; scenario 3's command, `OWLERY_CHAIN=x bin/test tests/hooks/test_core_start.py tests/lib/test_core.py -q`; and the `Fast checks` command of `agentory/config.json`. The issue's first *Done when* line: runs 1 and 2 of *The real-pane check*, which the orchestrator takes because each starts a Claude session in an Owlery pane; and the later act there, whose reading before the merge is the case of *Scope* item 3 in `tests/hooks/test_core_start.py`, which runs the hook in the tree, whose act is the first chain pane Owlery opens on this machine after Claude Code loads the plugin release that carries this work, and whose party is the repository owner. The issue's second *Done when* line: `bin/agentic settle --released-at HEAD` lists both `add` operations of `## Rule changes` with each `to` found in its section. | f7bd043f |

## The real-pane check

The orchestrator takes runs 1 and 2 on this machine after the phase closes and before the inspector's spawn, and closes the `gaps.md` row of each with what it read. The owner takes the later act.

**Run 1: the pane as this machine has it.**

1. Start Owlery as installed (G10) and leave Claude Code's settings as they stand (G9). Nothing of either is changed for the run.
2. In Owlery's window, choose a repository Owlery holds whose main checkout has `.github/workflows/owlery-inspection.yml` and whose `agentory/README.md` opens with the plugin's marker. Owlery's own repository is one (G6, G15). Make a new work item there for a one-line change, and leave its route unanswered in the "New work item" form where the form offers that.
3. Open the work item's Claude Code pane. Before handing it any work, read its environment with `! env | grep '^OWLERY_'` typed in the pane, and keep the lines for run 2.
4. Hand the session the change in plain words, answer each question it puts as the person would, and let it run until `"$OWLERY_CHAIN" start` has written the routing.
5. Count the route questions in the pane session's transcript, the JSONL file Claude Code keeps for the session. One route question means the person was asked the route exactly once between the work item's creation and the session's first `Edit`, `Write` or `NotebookEdit` call: in the form, or in one `AskUserQuestion` call holding the questions `choose-route` printed (G12). Each of these is a second: an `AskUserQuestion` call that asks the plugin's question 1 or its boxes (`skills/implement/routing-question.md` *Question 1, the mode* and *Question 2, the boxes*); a second call that asks the route; and a `routing.md` the session wrote before `start`. Note also whether the transcript holds a `SessionStart` output opening `IADD core from`.
6. Compare the route recorded with the route stored. In the pane's shell, `"$OWLERY_CHAIN" choose-route` prints `stands` with `from` `routing`, and its `route` and `destination` are the route recorded. The route stored is the `route` member of the work item whose `worktree` is the pane's folder, in `repositories.json` in the directory that holds the file `$OWLERY_RUN` names (G11). The two agree where both the route and the destination are equal.
7. Make a second work item whose route is answered `direct` in the form, open its pane, and read its environment as in step 3. Hand it a change and count as in step 5: the pane asks no route question. Where it asks the plugin's, the orchestrator files on Owlery the variable such a pane would need, as `frame/design.md` *Scope* Out states.
8. Remove both work items in Owlery, with their worktrees and branches. Nothing is pushed and no pull request opens.

Where step 5 counts a second question, the first *Done when* line holds from the later act on, and the run's `gaps.md` row says so with the count.

**Run 2: the branch's hook under a real pane's environment.** In the branch's worktree, run `hooks/core-start.py` as the `python3` half of its command in `hooks/hooks.json` spells it, with `CLAUDE_PLUGIN_ROOT` set to the worktree, the payload `{"hook_event_name":"SessionStart","source":"startup","cwd":"<the pane's folder>"}` on its stdin, and the `OWLERY_` lines of run 1's step 3 in its environment. It prints nothing and exits 0. With `OWLERY_CHAIN` taken out of that environment, and with the lines of step 7, its output opens `IADD core from`.

**The later act.** At the first chain pane Owlery opens on this machine after Claude Code loads the plugin release that carries this work, the owner reads the pane session's transcript: it holds no `SessionStart` output opening `IADD core from`, and steps 5 and 6 of run 1 read as stated there.

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2005 | #2005 changes `agents/inspector.md` step 4, the reading of an open `gaps.md` row that gives a run to the pull request's checks (issue read 2026-12-15; no frame on its branch then). This item's inspection reads that step for the rows its runs leave, and for a row that gives the Linux and Windows legs to the pull request's checks where the build writes one. | #2005 | This item's inspector then reads one rule for those rows, and the milestone's description places #2005 first for that reason (executed: `gh issue view 1691 --json title,body,comments,labels,milestone`). |

#1657's frame, committed on its branch and read on 2026-12-15, changes `docs/method/iadd.md` and `docs/README.md`, and #1554 and #1872, with no frame on their branches then, are read by their issues: a measured run on the framer's and the proofer's reading of a code-review-graph index, and the pull request body's drawing of the path. None of the three changes a file of *Scope*, the core hook or a rule this work reads, so none meets this work.

## Operational impact

- **A new environment variable read.** The plugin's `SessionStart` hook reads `OWLERY_CHAIN`, which Owlery sets (G7). The plugin sets no variable. No migration, dependency or compatibility break: where the variable is absent, the hook prints as before.
- **Failure direction.** A wrong silence, where the variable stands in a session Owlery's chain does not run, leaves that session without the core and its closing line. A wrong print, where Owlery stops setting the variable, leaves a chain pane as it stands at `f0ad3b7a`, held by Owlery's heads alone. Owlery removes the variable from the processes it starts (G7), so the silence is reached only inside a chain pane or a process it starts by hand.
- **Prompt budget.** The change puts no question to a person. Per chain pane, it removes the plugin's routing batch wherever a session would have put it.
- **Platforms.** The read is an environment lookup, the same on macOS, Linux and Windows, and the cases run on each leg of `.github/workflows/test.yml`. Owlery's panes were read on macOS alone, the one platform of this machine.
- **The version** is not moved here (`routing.md`).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back, uncommitted on `f0ad3b7a`: H1 and the real-pane check's runs 1 and 2 answer the first *Done when* line, and the second line's `docs/architecture.md`, which this repository does not hold, stands as `frame/questions.md` Q1 with the opt-in section as its default. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-15 | Which frame statement this corrects: `frame/design.md` *Scope*, which names no change to `tests/skills/test_payload_meter.py` and none to the `start` helper of `tests/hooks/test_core_start.py`. In their place: the case `Test_module::test_a_copy_without_the_scan_exits_2_on_a_run_that_reads_a_claude_md`, which copies a named list of `lib/` files, lists `lib/owl_chain.py` too, its assertions unchanged; and the `start` helper drops `OWLERY_CHAIN` from the suite's own environment, so the hook's cases read the same in a chain pane. | The build filled both gaps (`trail/phases/phase-1.md`): `lib/core.py` now imports the new module, so the copy failed with `ModuleNotFoundError`, and scenario 3 runs the suite with the variable set. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-16 | Which frame statement this corrects: `frame/design.md` *Findings* G2, which cited Owlery's work item's frame as `8f2e6882:` followed by its path. In their place: G2 names the clone, MichaelYcJo/owlery, Owlery's commit `8f2e6882` and the work item's two files apart, with what G2 read of them unchanged. | The broad gate at `a552dab3` failed `tests/text/test_a_cited_commit_outlives_the_squash.py::test_every_cited_commit_outlives_the_squash` on `frame/design.md:18`: the check reads a `<commit>:<path>` token as this repository's commit, and `8f2e6882` is Owlery's, which no ref of this repository holds. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-17 | Which prefix the pull request's title takes: `fix:`. | The plugin's `SessionStart` hook already printed the core into every pane of a marked repository, and the defect is that it also did so in a pane Owlery's chain command already governs, so the person was asked the route twice; the work narrows an existing behaviour and adds none, and milestone 171 is the patch release 0.61.1, where a `feat:` fails the release check. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
