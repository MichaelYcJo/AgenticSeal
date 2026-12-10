# Review round 1: 1796882739-headless-run-stops-after-first-spawn

```iadd
target: 5a0b4df2d against release/next
```

A finding round over the whole build, `9bc64f401..5a0b4df2d`. The base is `origin/release/next` at `9bc64f401`, which is also the merge base, so the range holds no merge of the base. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key. The new cases start the hook's own script and `git`, and drive no window or process the case does not own.

Carried, not re-established: the framer's probes behind G1 to G7 of `frame/design.md` (print mode's ten-minute ceiling, the `Stop` payload's `background_tasks`, `CLAUDE_CODE_SESSION_ATTENDED` reading `0` under `claude -p`, a printed refusal holding the turn, two plugin `Stop` entries both running). The round ran no `claude -p`. It read the transcripts of the orchestrator's real-path sessions `10ccf04b` and `b47f37fb`, which `gaps.md` row 1 names, under `/Users/x/.claude/projects/<scratch-repo>/`. They show what the row claims. In `b47f37fb` the agent `agentic:tracer` was spawned at 06:46:40 and handed back at 06:49:14, 154 seconds later. The session ended at 06:49:56 after three `Stop` refusals carrying the hook's reason, so G8's spelling `agentic:<name>` holds on the real path. In `10ccf04b` the hand-back came 155 seconds after the spawn and was read only when one 540-second wait ended.

The implementer's account, checked against the code. Claimed in `trail/phases/phase-1.md:5`: H1, H2, H3 and the two `chosen` rows were built as stated. Found: they were, with one addition to the reason the frame did not state (*Confirmations*, and finding 1). Claimed in `trail/phases/phase-1.md:13`: after the mutation run, the hook's guards are each held by a case. Found: ten mutants of this round's own over the guards and the reason went red, ten of ten (*Probes*). That says the cases are tested, never that the hook is safe. Claimed in `trail/phases/phase-1.md:7`: the rule's `to` in `## Rule changes` "waits with a foreground command that ends within the harness's limit on one call" is not contradicted by the reason's minute. Found: the claim holds for the rule's reader. That reader is the settle, and `skills/settle/SKILL.md` step 4 has the settle read the code the rule's `check:` names and write what the code does where the code has moved past the decision. The `check:` target, `tests/hooks/test_wait_for_spawned_agents.py:101`, pins `a minute at most`. So no finding stands on the rule's `to`. What the minute does to the cost the frame states is finding 1.

Each new case was read against its group. `tests/hooks/test_wait_for_spawned_agents.py` is the hook's one case module. `agentic layout --pairs` prints no pair that names it. Each case covers a guard or a result no other case covers. The mutation run above backs that reading. `test_each_definition_of_the_plugin_holds_the_turn` (`tests/hooks/test_wait_for_spawned_agents.py:152-160`) says in its docstring that the hook holds for every definition under `agents/`, whichever one runs. It lists the five names `agents/` holds today by hand, so an agent added later is held by the hook's `os.listdir` and by no case. That is a docstring claiming more than its parameters pin, in a case that holds S1, and it is no finding.

The hook repeats `hooks/spawn-marks-orchestrator.py`'s reading of a plugin agent's name. `PREFIX`, `AGENTS`, `DEFINITION`, `OWN_ROOT` and `_agents` at `hooks/wait-for-spawned-agents.py:42-81` are copies of `hooks/spawn-marks-orchestrator.py:36-58`. The round weighed this against `skills/core/SKILL.md` *The rule a mechanism is kept against* ("A fact has one source") and opens no finding. Each module's cases spell `agentic:` and the definition names themselves, so an edit to one copy alone turns its own module's cases red. A later change that moves either reading into `lib/` would make one source.

## Findings

### 1. The frame states the hold's cost as one model turn per refusal, while the build's reason has the orchestrator retry every minute

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796882739-headless-run-stops-after-first-spawn/frame/design.md:104`, `agentory/threads/1796882739-headless-run-stops-after-first-spawn/frame/plan.md:13`
evidence: executed `git grep -n -F 'per refusal' 5a0b4df2d -- .` and `git grep -n -F 'turn of the model' 5a0b4df2d -- .`, which print `frame/design.md:104`, `frame/plan.md:13` and `frame/design.md:71`; read `hooks/wait-for-spawned-agents.py:61-71`, `tests/hooks/test_wait_for_spawned_agents.py:98-101`, `trail/phases/phase-1.md:7`, `docs/running/the-run.md:164`, `CONTRIBUTING.md` *What a change to a gate must carry*, and the transcript of session `b47f37fb`
```

Why it matters: the frame's `## Removes` is where the owner weighs this hook against the rule in `skills/core/SKILL.md` *The rule a mechanism is kept against*. `agentic pr-body` copies it into the pull request body, as `CONTRIBUTING.md` *What a change to a gate must carry* states. Its sentence at `frame/design.md:104` reads: "What it costs is one process at the end of each turn of every main session where the plugin is enabled, and in a headless run one more turn of the model per refusal (G6)". G6 is the framer's probe F, where one refusal held the session until the agent handed back. The `chosen` row at `frame/plan.md:13` names repeated refusals only as a failure: "An orchestrator that ignores the refusal and keeps trying to end its turn spends one turn of the model per refusal". Its verdict also rests on "one refusal in probe F (G6)".

The build changed what a refusal asks. The reason at `hooks/wait-for-spawned-agents.py:65-68` says: "wait inside it with one short foreground command, a minute at most, then try to end the turn again". `tests/hooks/test_wait_for_spawned_agents.py:101` pins `a minute at most`. Repeated refusal is now the path the hook prescribes, and no longer the failure the `chosen` row names. While one of the plugin's agents runs, each minute costs the orchestrator one wait call and one refused stop. Each is a turn of the model over the orchestrator's whole context. The real path shows it. Session `b47f37fb` held a 154-second agent with three refusals and four `Bash` calls, one of them a `sleep 60` that Claude Code refused. A phase can run for an hour (`docs/running/the-run.md:164`), and one hour of agent run then costs the orchestrator on the order of a hundred and twenty turns of the model. The frame says one turn per refusal and implies one refusal per agent. The owner who reads the pull request body, and whoever reads the re-measurement of #1922 for what headless IADD costs, would take the hold as nearly free. They would keep the mechanism, or read the measured cost, without the term that grows with each minute an agent runs.

The search above is a sample under contract rules 12 and 19, since a statement of the cost in other words escapes it. It printed `frame/design.md:71` too. That is S6, which says each refusal is "one more turn of the model" and states no rate. It stands. The fix below reaches `frame/design.md:104` and `frame/plan.md:13`. Both are the framer's sentences, so the orchestrator folds them (`skills/implement/fold-and-reframe.md`). There is another repair. A fix pass that judges the cost too high could lengthen the wait instead and keep the frame's sentences. It would then also change the reason at `hooks/wait-for-spawned-agents.py:65-68`, the pin at `tests/hooks/test_wait_for_spawned_agents.py:98-101`, `changelog.md:3` ("a foreground command of a minute at most before it tries again to end the turn") and `trail/phases/phase-1.md:7`. It would also have to weigh the 540-second wait of session `10ccf04b`, which the minute was chosen to end.

```markdown
<!-- frame/design.md:104, the last sentence of `why:` -->
What it costs is one process at the end of each turn of every main session where the plugin is enabled, and in a headless run, for each minute one of the plugin's agents runs, one wait call and one refused stop of the orchestrator, each a turn of the model over its whole context, since the refusal asks for a wait of a minute at most and then another try to end the turn: session `b47f37fb` held a 154-second agent with three refusals and four `Bash` calls (`gaps.md`).

<!-- frame/plan.md:13, the second sentence of the Failure scenario cell -->
An orchestrator held in its turn waits a minute at most and then tries again to end the turn, as the refusal asks, so the hold spends a refused stop and a wait call, each a turn of the model, for each minute the agent runs, until the agent leaves `running` (S6)
```

## Confirmations

What matched: H1 word for word. `hooks/hooks.json` holds the new object second in its `Stop` array, after the stamp's, with no matcher and one command hook whose command is the string H1 gives (read, `git diff 9bc64f401...5a0b4df2d -- hooks/hooks.json`).

What matched: H2. `hooks/wait-for-spawned-agents.py:105-134` reads `hook_event_name`, the absence of `agent_id`, `background_tasks` and the `type`, `status` and `agent_type` of each entry, `CLAUDE_CODE_SESSION_ATTENDED` against `0`, and the `cwd`'s root through `lib/optin.py#repo_root` and `lib/optin.py#home_at`. It prints `{"decision": "block", "reason": ...}` or nothing. It ignores `stop_hook_active`, writes no file and exits 0 on every path through its `__main__` block (read). The reason names each kept agent by `description`, `agent_type` and `id`. It says what print mode does and asks for a foreground wait inside the turn and for an agent to be stopped after 30 minutes of a still transcript. It adds the retry of finding 1 (read; executed, the cases under *Probes*).

What matched: H3. The case module is `tests/hooks/test_wait_for_spawned_agents.py`, which the `check:` line of the `add` to `docs/running/the-run.md` names (read).

What matched: the subject stands in a module of its own, as *Scope* item 1 and the first `chosen` row place it. No logic of the hook was added to the stamp's script or to another hook. The import of `lib/optin.py` is wiring (read).

What matched: *Scope* items 4 to 6. `tests/behaviour/test_chain_hooks_hardening.py` lists the new entry, file, module and case module. `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` adds the script's path and the variable to `README_FACTS`. `tests/skills/test_stamp.py#stop_command` picks the stamp's entry from the array of two. `README.md`, `README.ko.md`, `SECURITY.md` and `CONTRIBUTING.md` *House rules* each gain the entry, and the sentences on `exit 0` still hold (read). The list of places that name the hooks was built from every file that names any of the four earlier hook scripts (`git grep -l` per script). Each file that names all four now names the new one, and `docs/running/what-a-script-gates.md` gains its row through `## Rule changes` (executed). `SECURITY.md` names no script, so a list that describes the hooks without naming any script is not found by that method. `SECURITY.md` is the one the frame's G10 found.

What matched: `## Rule changes` against the tree. The `from` of the change to `docs/checks/the-stamp.md` stands at its line 104. The row added to `docs/running/what-a-script-gates.md` *The checks* has the five cells of that table. The `add` to *The handoff* lands after the 30-minute paragraph at `docs/running/the-run.md:164`, which is the section's last, so "the paragraph above" names it (read).

What matched: each promise's run. S1 to S8 are held by cases that pass at the target (executed). S1's run on the real path is closed in `gaps.md` row 1 by the orchestrator's sessions, as the phase's *Verified by* cell gives it (read, and the transcripts above). S9 is the owner's in `gaps.md` row 2, as the cell gives it to the re-measurement of #1922. Q1 is the owner's in row 3. The suite over the whole tree, the lint and the typecheck stay `unverified` in row 5 with the orchestrator named, and that label is honest. The round ran only narrow modules.

What matched: the build's `seen red` claims, read as claims. With no script and no entry, every case fails at `test_core_start.py#command`. The mutation runs then hold each guard on its own. This round's ten mutants were all red (executed).

Nothing stays open in this round beyond finding 1. Once it is closed, what comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a wait of a minute at most, against a longer bounded wait, is the right trade between the latency of taking a hand-back and the orchestrator's turns while an agent of an hour runs | `hooks/wait-for-spawned-agents.py:65-68` | the repository owner, at the re-measurement of #1922 |
| The reason at the target names no example command (`6423960a4`) and was not run on the real path. Whether the orchestrator's first wait under it is one Claude Code runs is untested: under the earlier reason, session `b47f37fb` first tried `sleep 60` and was refused | `hooks/wait-for-spawned-agents.py:61-71` | the orchestrator, at its runs on the real path |
| The suite over the whole tree, the repository-wide lint and the typecheck | the branch at `5a0b4df2d` | the orchestrator, in the broad gate |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_wait_for_spawned_agents.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py tests/skills/test_stamp.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q`, in a `--no-local` clone at `5a0b4df2d` | `310 passed` |
| `bin/test tests/hooks -q`, same clone | `136 passed` |
| `bin/agentic mutate hooks/wait-for-spawned-agents.py --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py -q -x -p no:xdist"` with ten `--replace` pairs: drop the `agent_id` test, the `Stop` test, the `0` test, the `running` test and the definition-name test; make the root test read `top` alone; make the prefix test, the `subagent` test, the `id` in the reason and the `description` in the reason always pass or empty | baseline green; `10 mutants, 10 red, 0 SURVIVED` |
| `bin/agentic layout --pairs` and `bin/agentic layout --check tests`, same clone | no pair names the new module; `0 refused` |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <worktree> --worktree`, before this record | exit 0; the routing line for a review chain with no round, and no gate or inspection yet; no notice at a line of `frame/design.md` |
