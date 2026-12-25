# Phase 1: 1798189009-an-unattended-wait-repays-the-context-each-minute

## What this phase found

**The frame held.** No `chosen` row and no handover was built another way.

**A limit of H2, for the round.** A hand-back line is any line of an agent's transcript that holds `Report delivered to your caller`, so an agent that reads a file holding that phrase writes such a line. The phrase stands in `hooks/wait-for-spawned-agents.py` and `tests/hooks/test_wait_for_spawned_agents.py`. A read made after the hook counted ends the wait early, and the next refusal counts that line, so the cost is one extra wake. Built as `frame/design.md` H2 states.

**Unverified, answered by the orchestrator's headless run.** The wait's command reads transcripts outside the session's working directories. Whether an unattended session is permitted that read without a prompt was not run here.

**Choices taken from the `left to the build` rows.** For the reader of the plan's third such row: the hook's cases stand in `tests/hooks/test_wait_for_spawned_agents.py`, the cases on the texts in `tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py`, and S3 keeps the real sleep of 5 seconds, with the hand-back line appended 1 second in. For the reader of its fourth row: the searches of `frame/design.md` printed no statement the tables do not name; `docs/running/what-a-script-gates.md`'s row also gained the entry's `id` and `description`, which the hook reads.

The new cases are seen red against the frame's commit:

```
agentic red --from HEAD~1 --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py -q -p no:xdist" hooks/wait-for-spawned-agents.py docs/running/the-run.md skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md
agentic red: red (exit 1 with the paths as 9848c66f2 holds them, exit 0 at HEAD 3583cac61; 0 of 4 paths did not stand at 9848c66f2, and 0 files of HEAD's were taken out; 31.6s)
```

The units and the seams were broken with `agentic mutate`. The seam between the payload and the command is held by `tests/hooks/test_wait_for_spawned_agents.py` "the refusal gives one wait", and the seam between the command and the shell that runs it by "one command ends at the first of several hand-backs" (the join of the tests) and "the wait ends when the agent hands back" (the comparison and the quoting). The mutant that dropped the object check on a transcript line survived the first run. The lines `7` and a deeply nested one in the S11 case, and a transcript path holding a NUL, were added, and the second run shows that break and the two exception guards red:

```
agentic mutate hooks/wait-for-spawned-agents.py --replace 'or not path.endswith(".jsonl"):' ':' --replace 'if not isinstance(path, str) or' 'if' --replace 'if not isinstance(ident, str) or "/" in ident' 'if "/" in str(ident)' --replace '"/" in ident or "\\" in ident' '"\\" in ident' --replace '"/" in ident or "\\" in ident' '"/" in ident' --replace 'return isinstance(record, dict) and record.get("type") == "user"' 'return isinstance(record, dict)' --replace 'return isinstance(record, dict) and record.get("type") == "user"' 'return record.get("type") == "user"' --replace 'except (ValueError, RecursionError):' 'except RecursionError:' --replace 'except (OSError, ValueError):' 'except ValueError:' --replace 'lines[:last])' 'lines)' --replace 'lines[:last])' 'lines[:0])' --replace 'return SHORT_WAIT' 'continue' --replace '" || ".join(tests)' '" && ".join(tests)' --replace '" || ".join(tests)' 'tests[0]' --replace '-gt {count}' '-ge {count}' --replace 'shlex.quote(file)' 'file' --replace 'BOUND = 540' 'BOUND = 3' --replace 'do sleep {look};' 'do sleep 40;' --replace 'wait=wait(payload.get("transcript_path"), kept),' 'wait=SHORT_WAIT,' --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py -q -x -p no:xdist" --out "<scratch>/mut"
agentic mutate: 19 mutants, 18 red, 1 SURVIVED, 0 with no verdict (336.4s)
agentic mutate hooks/wait-for-spawned-agents.py --replace 'return isinstance(record, dict) and record.get("type") == "user"' 'return record.get("type") == "user"' --replace 'except (ValueError, RecursionError):' 'except ValueError:' --replace 'except (OSError, ValueError):' 'except OSError:' --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py -q -x -p no:xdist" --out "<scratch>/mut2"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (80.7s)
```

`<scratch>` is this phase's scratch directory.

**The account of the search.** The facts: how long an unattended orchestrator waits and how, what the hook reads, what happens to the inspector beside a failed gate, when a transcript's age is read, and in which call the plugin's agents are spawned.

```
git grep -n -i -e 'a minute at most' -e 'between its calls' -e 'between calls, and' -- . ':!agentory/threads'
git grep -n -i -e 'background_tasks' -e 'background tasks' -e '백그라운드 작업' -e 'reads exactly these' -- . ':!agentory/threads'
git grep -n -i -e 'stop the inspector' -e 'inspector beside it is stopped' -e 'reached its$' -e 'before the stop writes' -- . ':!agentory/threads'
git grep -n -i -e 'While an agent runs' -e 'at least every 30' -e 'has not moved for 30' -- . ':!agentory/threads'
git grep -c -i -E 'nobody attends|unattended' -- . ':!agentory/threads'
git grep -c -E 'wait-for-spawned|SESSION_ATTENDED' -- . ':!agentory/threads'
git grep -n -i -E 'run_in_background|foreground (call|spawn|command)|background (agent|spawn)|agent.{0,20}in the background' -- . ':!agentory/threads'
```

Beyond the places the frame's tables mark `stands` and the places the phase wrote, these stand:

- `CONTRIBUTING.md`, the item on the plugin's hooks: it says when the hook refuses, which did not change.
- `README.md`, "keeps an unattended turn going through the refusal it prints": still so.
- `docs/checks/the-stamp.md`, `hooks/hooks.json`, `tests/conftest.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`: they name the hook's registration or the variable.
- `skills/implement/routing-question.md`, `skills/verify/scripts/gate_base.py`, `templates/setup/config.md`, `tests/lib/test_routing.py`: they speak of other things an unattended run does.
- `docs/running/the-agent-set.md`, `skills/agent-contract/SKILL.md` rule 23: a background agent's approval prompt, another subject.
- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*: the orchestrator's own waits on a test run, which `frame/design.md` *Scope* leaves out.
- `tests/behaviour/test_release_hygiene.py`, the print mode's ten minutes: unchanged.
- `tests/behaviour/test_the_inspector_inspects.py`, the inspector's own foreground calls: unchanged.
