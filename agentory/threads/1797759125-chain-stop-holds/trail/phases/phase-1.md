# Phase 1: 1797759125-chain-stop-holds

## What this phase found

`<root>` below is the repository's checkout, and `<scratch>` is the builder's scratch directory for this phase, `<scratchpad>/1797759125-chain-stop-holds/phase-1/`.

**The frame holds, read against HEAD `2e11da9a5` before the build.** The plan's *Phases* row, *Scope* items 1 to 6, the four operations of `## Rule changes`, the two rows of `## Removes` and H1 to H3 were built as stated, except for the two points below. G9 holds: `agentic close` read one record and no other file at `2e11da9a5`. The search of G12, run again at `2e11da9a5`, prints the places G12 names. `frame/questions.md` holds no open row, and `agentory/follow-up.md` holds no row this work is the prerequisite of. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**A gap of the frame, filled: a directory the command cannot list.** The record's directory is listed to find the other `round-<N>.md` files. S12 and H3 say what happens where a record of the directory cannot be opened, and they say nothing of a directory that cannot be listed. Left alone, the listing would raise and the command would end with a traceback. The build took the reading of S12 and A13 for that case too: the command names the directory on stderr as not read, reads no stop and places the blocks (`skills/implement/scripts/close_blocks.py#_rounds`, case "test_accepts_the_blocks_where_the_directory_cannot_be_listed"). The fourth operation's `to`, written into `docs/running/what-a-script-gates.md` as the design states it, names "a record of the directory it cannot open" and not a directory it cannot list. The orchestrator reads this gap, and the round reads whether the row needs a correction row. Judged against `frame/plan.md` A13 and `frame/design.md` S12.

**A departure in where the reading stands: `lib/chain_stop.py` reads no file.** The third operation's `to` says the command reads the other records, their lines, the severity word and the plan's cells "through `lib/chain_stop.py`". The build keeps the module a judgment over what it is given. `skills/implement/scripts/close_blocks.py` lists the directory, reads each record through `chain_check.py#round_of`, takes each severity word from the finding block the round reader returns, and reads the plan, and then hands all of it to `lib/chain_stop.py#judge`. The grounds: a module under `lib/` imports only its `lib/` neighbours, and the round reader and the plan's reader are scripts of `skills/`. *Scope* item 1 says the same thing in other words: the module "reads the chain through `lib/finding_chain.py` and the records through `chain_check.py`'s reader". The `to` stands in the document as the design states it. Judged against `frame/plan.md` A10 and the docstring of `lib/sibling.py`.

**A decision: the plan is read through `skills/settle/scripts/settle.py#plan_rows`.** `frame/plan.md` *Technical context* names `lib/body_quotes.py` and `lib/tables.py` as the readers of *Judgments of the run*. `lib/body_quotes.py` reads the prefix row alone and refuses where no prefix row stands, so it cannot be reused for another row. `plan_rows` is the reader `agentic correct` reads the same table through. It reads through `lib/tables.py#gfm_table` and names a misspelt heading. As in `agentic correct`, a plan whose headings hold no `## Judgments of the run` is named before `plan_rows` is asked, since `plan_rows` returns no row and no reason for such a plan. Where `plan_rows` names any reason, the plan's rows are not used, and the refusal carries the reason after "was not read". Judged against `skills/core/SKILL.md` *The rule a mechanism is kept against*: a fact has one source.

**A decision: the plan is read only where the record is at or after the stop round read over every round.** A restart row can only move the stop round later, because a chain counted from a later round is no longer than the chain counted over every round. So a record below the stop round read over every round is below every stop round a plan could give, and no row is read for it (S6). Judged against `frame/design.md` S6.

**A14, the places beyond G12 that state or read what this work changes.** Method: the G12 search run again at HEAD; `git grep -n -e "agentic close\b" -e close_blocks -- . ':!agentory/threads'`; and `git grep -n -i severity` over `docs`, `skills`, `agents`, `templates`, `lib`, `CONTRIBUTING.md` and `README.md`, kept to the lines that say which program reads the word. These are searches on words, so the list is a sample. The rewritten places:

- `skills/implement/scripts/agentic.py#TOOLS`, the `close` line of `agentic --help`, now names the stop's refusal. Its case `tests/skills/test_agentic.py` was renamed from "test_the_close_line_names_both_refusals" to "test_the_close_line_names_its_refusals". It pins the new words, and no assertion was taken out.
- `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, the reason it gives for `agentic close`, now names the other records of the directory and the plan.
- The docstring of `tests/text/test_review_axes.py#test_the_orchestrator_stops_the_fixes_at_a_chains_third_finding` said whether a chain counts is the orchestrator's to read. It now says the orchestrator judges whether a design change starts the count again, and it names the case file that holds the two rows.
- The docstring and the argparse description of `skills/implement/scripts/close_blocks.py`.

The places read and left as they stand:

- `docs/forms/the-round-record.md`, the paragraph opening **The fix pass appends one close block per finding**. Its sentence names two of the command's refusals and claims no whole list. No operation of `## Rule changes` names it.
- The docstring of `lib/finding_chain.py`. The module still decides nothing, and the orchestrator still judges a design change.
- The `records` paragraph of `skills/code-review/scripts/chain_check.py`'s docstring. The notice stays (A8), and the orchestrator still reads it before a round's fix.
- `docs/checks/the-pull-request-check.md`, the paragraph that says the check reads no severity. The pull request check still reads none.

The orchestrator and the round read this list.

**`lib/chain_stop.py#judge` lost the units that no input of the command tells apart.** The first mutation run, at `1d9fce64d`, left three mutants green. The second stop-round guard, the one after a restart row is read, had no case. "test_accepts_a_record_the_restart_leaves_below_the_new_stop_round" was added for it. A guard that read no restart row from a plan whose section was not read changed nothing, because `close_blocks.py#_plan` gives such a plan no row. An `elif read is None: continue` stood at the loop's end, where the loop ends anyway. `ea8426c62` took out the first guard and rewrote the loop. A second run left one more mutant green: the stop row's guard `read.why is None`, which reads the same plan. The commit after `ea8426c62` took it out. The batch below ran over the result. Judged against `skills/implement/SKILL.md` *Mutation-test every unit that adds behaviour*.

**`seen red`.** The cases of `Test__stop` in `tests/skills/test_close_blocks.py`, against the command and the judgment before the change. 12 cases failed at their assertions of the exit code, the record and the stderr line, and not at an import, since the command at `2e11da9a5` loads no `lib/chain_stop.py`. The 5 cases that pass there assert that a close is let through, and are shown red by the mutation runs below.

```
agentic red --from 2e11da9a5 --tests "bin/test tests/skills/test_close_blocks.py -q -p no:xdist -k Test__stop" skills/implement/scripts/close_blocks.py lib/chain_stop.py
agentic red: red (exit 1 with the paths as 2e11da9a5 holds them, exit 0 at HEAD 1d9fce64d; 1 of 2 paths did not stand at 2e11da9a5, and 1 files of HEAD's were taken out; 1.4s): a file HEAD holds under the paths did not stand at 2e11da9a5, so a case that loads one fails at its import whatever the change did; read the failing line above
```

`seen red`: the cases of S14 in `tests/text/test_the_stop_at_a_chains_third_finding_holds.py`, against the orchestrator's text and the plan's template before the change.

```
agentic red --from 2e11da9a5 --tests "bin/test tests/text/test_the_stop_at_a_chains_third_finding_holds.py -q -p no:xdist" skills/code-review/orchestration.md templates/records/sdd-plan.md
agentic red: red (exit 1 with the paths as 2e11da9a5 holds them, exit 0 at HEAD 1d9fce64d; 0 of 2 paths did not stand at 2e11da9a5, and 0 files of HEAD's were taken out; 0.9s)
```

`seen red`: the case "test_the_close_line_names_its_refusals" of `tests/skills/test_agentic.py`, against the help line before the change.

```
agentic red --from 2e11da9a5 --tests "bin/test tests/skills/test_agentic.py -q -p no:xdist -k close_line" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as 2e11da9a5 holds them, exit 0 at HEAD 1d9fce64d; 0 of 1 paths did not stand at 2e11da9a5, and 0 files of HEAD's were taken out; 1.1s)
```

Mutation claim: each fact the S14 cases pin in the paragraph opening **A chain of findings that reaches its third finding** of `skills/code-review/orchestration.md` was broken in turn. The facts are the command holding the stop, its exit 1, the stop row's opening, the row written before any close of its round, the restart row's opening and when it is written, the stop binding a fix whoever makes it, the orchestrator's own fix and edit, the inspector's fix being no exception, the reverting commit, and the read before the fix.

```
agentic mutate skills/code-review/orchestration.md --replace '`agentic close` holds the stop' '`agentic close` reads the stop' --replace 'it refuses with exit 1 a' 'it refuses a' --replace '`Which chain of findings stops the fixes:` and holds' '`Which chain stops:` and holds' --replace 'and before any finding of' 'and after any finding of' --replace "\`Which round starts the chain's count" "\`Which round starts the count" --replace 'reviews a new design, of' 'reviews a new design. Of' --replace 'The stop binds a fix whoever makes' 'The stop binds a fix the crafter makes' --replace 'one it makes itself, ' '' --replace 'is no exception' 'is an exception' --replace 'that reverts it' 'that keeps it' --replace 'That read, before the' 'That read, after the' --tests "bin/test tests/text/test_the_stop_at_a_chains_third_finding_holds.py -q -p no:xdist -x" --out <scratch>/mut-orch
agentic mutate: 11 mutants, 11 red, 0 SURVIVED, 0 with no verdict (3.1s)
```

Mutation claim: each of the two openings in `templates/records/sdd-plan.md`.

```
agentic mutate templates/records/sdd-plan.md --replace '"Which chain of findings stops the fixes:", spelt so' '"Which chain of findings stops the fixes:"' --replace "\"Which round starts the chain's count again:\", spelt so" "\"Which round starts the count again:\", spelt so" --tests "bin/test tests/text/test_the_stop_at_a_chains_third_finding_holds.py -q -p no:xdist -x -k template" --out <scratch>/mut-tpl
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

Mutation claim, at HEAD `f77146fe2`: the units of `lib/chain_stop.py`. The breaks are `start`'s opening with blanks dropped, its highest round and its notice; `stop`'s counted rounds, its length of three, its lowest round and its ends of that round; `stands`'s opening and its reference; `judge`'s two stop-round guards, its read of the plan, its `must`, its `should`, its `fixed`, its `continue` after a fix's refusal, its stop row and its two refusals' choice, and its chain's words. The seam into `lib/finding_chain.py#chains` is broken too, its call replaced by an empty result.

```
agentic mutate lib/chain_stop.py --replace 'if not cell.lstrip().startswith(RESTART_OPEN):' 'if not cell.startswith(RESTART_OPEN):' --replace 'return (max(named) if named else None), notices' 'return (min(named) if named else None), notices' --replace 'notices.append(NO_ROUND.format(plan=plan.name, line=line))' 'pass' --replace 'first is None or r.number >= first' 'first is None or r.number > first' --replace 'if len(chain) >= finding_chain.THIRD' 'if len(chain) > finding_chain.THIRD' --replace 'at = ends[0][0]' 'at = ends[-1][0]' --replace 'ends = [key for key in ends if key[0] == at]' 'ends = list(ends)' --replace '        cell.lstrip().startswith(STOP_OPEN)' '        cell.startswith(STOP_OPEN)' --replace 'any((int(n), int(m)) in found.ends for n, m in FINDING_REF.findall(cell))' 'True' --replace $'number < found.round:\n        return [], []' $'number < 0:\n        return [], []' --replace $'number < found.round:\n            return [], notices' $'number < 0:\n            return [], notices' --replace '    if read is not None:' '    if False:' --replace 'if close.severity == MUST:' 'if close.severity == "x":' --replace 'if close.severity != SHOULD:' 'if close.severity == "x":' --replace 'if close.verdict == FIXED:' 'if close.verdict != FIXED:' --replace $'            refusals.append(FIX.format(**said))\n            continue' $'            refusals.append(FIX.format(**said))' --replace 'if read is None or stands(read, found):' 'if read is None:' --replace '        if read.why is None:' '        if True:' --replace '"chain": ", ".join(_ref(n, m) for n, m in found.chain),' '"chain": "",' --replace '    ended = finding_chain.chains(counted)' '    ended = {}' --tests "bin/test tests/lib/test_chain_stop.py tests/skills/test_close_blocks.py -q -p no:xdist -x" --out <scratch>/mut-stop-final
agentic mutate: 20 mutants, 20 red, 0 SURVIVED, 0 with no verdict (7.3s)
```

Mutation claim, under the cases of `tests/skills/test_close_blocks.py` alone, for the cases of `Test__stop` that assert a close is let through. The breaks are `judge`'s `must` guard, its guard below the stop round, its stop row guard, `start`'s round, and the call of `lib/finding_chain.py#chains`. In `<scratch>/mut-stop-close`, these cases failed: "test_accepts_a_fixed_close_of_a_must_past_the_stop" on the first break, "test_accepts_a_close_below_the_stop_round_and_reads_no_row" on the second, the two members of "test_accepts_any_other_close_past_the_stop_once_the_stop_row_stands" on the third, and "test_accepts_a_fix_once_a_restart_row_starts_the_count_after_the_chain" on the fourth.

```
agentic mutate lib/chain_stop.py --replace 'if close.severity == MUST:' 'if close.severity == "x":' --replace $'number < found.round:\n        return [], []' $'number < 0:\n        return [], []' --replace 'if read is None or stands(read, found):' 'if read is None:' --replace 'return (max(named) if named else None), notices' 'return None, notices' --replace '    ended = finding_chain.chains(counted)' '    ended = {}' --tests "bin/test tests/skills/test_close_blocks.py -q -p no:xdist" --out <scratch>/mut-stop-close
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (5.6s)
```

Mutation claim, at `de7241f20`: the units `skills/implement/scripts/close_blocks.py` adds, and the seam that wires the judgment into the command, the call `stopped, said = _stop(rel, asked)` of `close_blocks.py#place`. The breaks cover that call, the refusals and notices it adds, the collection of the closes asked, the severity and verdict words, `_rounds`'s name check, its listing failure, its name filter, its file filter and its unreadable record, `_plan`'s work item check, its absent plan, its undecodable plan, its missing section, its unread table and its `Judgment` cell, and `_stop`'s call of `_plan`.

```
agentic mutate skills/implement/scripts/close_blocks.py --replace 'stopped, said = _stop(rel, asked)' 'stopped, said = [], []' --replace '        refusals += stopped' '        refusals += []' --replace '        notices += said' '        notices += []' --replace 'asked.append(_close(parsed, (first, stop), number, block))' 'pass' --replace 'severity = found.fields[FIELDS.SEVERITY].value' 'severity = "should"' --replace 'verdict = block.fields[FIELDS.VERDICT].value.split(" ", 1)[0]' 'verdict = "fixed"' --replace 'if routing.round_number(os.path.basename(rel)) is None:' 'if False:' --replace $'    except OSError as exc:\n        return None, [UNLISTED.format(path=where, why=exc)]' $'    except KeyError as exc:\n        return None, [UNLISTED.format(path=where, why=exc)]' --replace $'        if routing.round_number(name) is not None\n        and os.path.isfile' $'        if True\n        and os.path.isfile' --replace '        and os.path.isfile(os.path.join(where, name))' '        and True' --replace $'        if text is None:\n            return None, [UNREAD_RECORD' $'        if False:\n            return None, [UNREAD_RECORD' --replace '    if where.replace(os.sep, "/").split("/")[-len(parts) :] != parts:' '    if False:' --replace $'    if not os.path.isfile(name):\n        return None' $'    if False:\n        return None' --replace $'    if text is None:\n        return STOP.Plan(name, [], PLAN_UNREAD' $'    if False:\n        return STOP.Plan(name, [], PLAN_UNREAD' --replace '    if not any(heading == settle.JUDGMENTS for _n, _lv, heading in marks):' '    if False:' --replace '    if unread:' '    if False:' --replace 'name, [(line, judgment) for line, _d, judgment, _g, _a in rows], None' 'name, [(line, _g) for line, _d, judgment, _g, _a in rows], None' --replace 'return STOP.judge(rounds, number, asked, lambda: _plan(rel))' 'return STOP.judge(rounds, number, asked, lambda: None)' --tests "bin/test tests/skills/test_close_blocks.py -q -p no:xdist -x" --out <scratch>/mut-close
agentic mutate: 18 mutants, 18 red, 0 SURVIVED, 0 with no verdict (12.4s)
```

Mutation claim, at `de7241f20`: the seam into the round reader, the call `CHAIN.round_of` of `close_blocks.py#_rounds`. A round that returns no finding in its place made the case "test_refuses_a_fixed_close_past_the_stop_with_or_without_the_stop_row" fail, and the run printed `red: the cases failed against the mutation (exit 1)` first.

```
agentic mutate skills/implement/scripts/close_blocks.py --replace 'rounds.append(CHAIN.round_of(text, path, n)[0])' 'rounds.append(CHAIN.Round(path, n, [], set(), [], None))' --tests "bin/test tests/skills/test_close_blocks.py -q -p no:xdist -x"
1 failed, 22 passed in 0.16s
```

**The run on the real path, S1 to S3, at `de7241f20`**, whose code `f77146fe2` holds unchanged: `git diff --stat de7241f20 f77146fe2` names `tests/lib/test_chain_stop.py` and `tests/skills/test_close_blocks.py` alone. A work item's directory was built under `<scratch>/real/` with `git show 27cbc1432:agentory/threads/1797726828-closed-row-from-its-run/<path>` for `trail/rounds/round-1.md`, `round-2.md`, `round-3.md` and `frame/plan.md`. The close block of round 3's finding 1 (`verdict: fixed 4930d9504`) was taken out of the copy. `<item>` below is `agentory/threads/1797726828-closed-row-from-its-run`, and each command ran in `<scratch>/real`. `<scratch>/fixed.md` holds one block, `closes: 1` with `verdict: fixed 4930d9504`. `<scratch>/deferred.md` holds one block, `closes: 1` with `verdict: deferred #2056`. The run with the `fixed` block exited 1. `shasum` of the record printed `7f009ca7b7ea299da851993a43b8a5b39a04be28` before it and after it.

```
<root>/bin/agentic close <item>/trail/rounds/round-3.md <scratch>/fixed.md
agentic close: finding 1: `round-3#1` is a `should` at or after round 3, where a chain of findings joined by reopens: or recurs: lines reached its third finding (`round-1#1`, `round-2#1`, `round-3#1`), so it takes `deferred #<N>` and no fix, and a commit made for it is reverted by a new commit
```

The run with the `deferred #2056` block exited 1, and the record's `shasum` printed the same value after it.

```
<root>/bin/agentic close <item>/trail/rounds/round-3.md <scratch>/deferred.md
agentic close: finding 1: `round-3#1` is a `should` at or after round 3, where a chain of findings joined by reopens: or recurs: lines reached its third finding (`round-1#1`, `round-2#1`, `round-3#1`), so its close waits for the stop row: a row of `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md` *Judgments of the run* whose `Judgment` cell opens with `Which chain of findings stops the fixes:` and holds `round-3#1` between backticks
```

A row was then added to the copy's *Judgments of the run*, its `Judgment` cell reading ``Which chain of findings stops the fixes: `round-3#1`, which ends `round-1#1`, `round-2#1`, `round-3#1`.``. The same block exited 0, and the record then held `verdict: deferred #2056` at the end of finding 1's section.

```
<root>/bin/agentic close <item>/trail/rounds/round-3.md <scratch>/deferred.md
agentic close: placed 1 close block in agentory/threads/1797726828-closed-row-from-its-run/trail/rounds/round-3.md
```

The search of S14, at `f77146fe2`, printed no line and exited 1.

```
git grep -n "rung 2 or rung 3" -- docs
```

**The suites of the *Verified by* cell, at `f77146fe2`.**

```
bin/test tests/lib tests/skills/test_close_blocks.py tests/skills/test_agentic.py tests/skills/test_chain_check.py -q
2713 passed in 51.66s
```

The second command first ran at `de7241f20` and failed 3 files. `tests/text/test_a_cited_commit_outlives_the_squash.py` failed on the commits of #2053 that the new cases named; `f77146fe2` replaced them with stand-ins. `tests/behaviour/test_this_repository_passes_its_own_checks.py` failed on a `rounds` helper that `tests/lib/test_chain_stop.py` defined a second time; `f77146fe2` imports it from `tests/lib/test_finding_chain.py`. `tests/behaviour/test_chain_hooks_hardening.py` failed on the closing memo, which this phase's records commit adds. The run below came after those repairs, with `gaps.md` written.

```
bin/test tests/text tests/behaviour tests/evals -q
2495 passed, 26 skipped, 1 warning in 34.25s
```

The `Fast checks` key's command, over the tree at `f77146fe2` with `gaps.md` written, exited 0. Its last line names, as not read, a `check:` line of `skills/agent-contract/SKILL.md` that this work does not change.

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 233 check lines in 83 rule files hold.
```
