# Review round 1: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

```iadd
target: a207f110 against release/next
```

This is the work item's first round, so no fact is carried from an earlier one. The round read the plugin's `skills/`, `agents/` and `templates/` files at the worktree's tree, and not at the installed release's copy. The spawn kept its reads inside the worktree and its scratch directory, and the range changes none of the files the round opened there except the four the diff names.

## Findings

### 1. Rule 23 sends an agent to the `Grep` and `Glob` tools, and the harness that ran this round gives an agent neither

```iadd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:379-381`, `docs/running/the-agent-set.md:38-39`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:117-120`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:36-38`, `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/changelog.md:3`
evidence: read the tool list of this round's own spawn, which holds `Bash`, `Read`, `Edit` and `Write` and no `Grep` or `Glob` tool, against `agents/proofer.md:8`, which lists both; read `skills/agent-contract/SKILL.md:373-381`; executed `git grep -n -F '`Grep` or `Glob`' a207f110 -- .`
```

Why it matters: rule 23 tells every agent that a file outside its worktree, its clone and its scratch directory "is opened with the `Read`, `Grep` or `Glob` tool" (`skills/agent-contract/SKILL.md:379-381`). The proofer's definition lists `Grep` and `Glob` in its `tools:` (`agents/proofer.md:8`), but the harness that spawned this round gave the proofer neither tool. Its function list holds `Bash`, `Read`, `Edit`, `Write` and `ToolSearch`, its deferred tools are `Monitor`, `NotebookEdit`, `TaskStop`, `WebFetch` and `WebSearch`, and its `Bash` tool's description says `find`, `grep` and a built-in `rg` run inside the shell. So in such a harness the rule names, for a search outside the three, tools that the agent does not have. The one search tool left is a shell `grep`, `find` or `rg`, which the rule's first bullet forbids on that path and which `frame/design.md` G3 shows can prompt. An agent that searches a plugin file in a user's repository does one of two things. It looks for a tool it cannot call, or it falls back to the shell read the rule was written to stop. The frame told the build to name all three tools (`frame/design.md` H2, part (b), and its `## Rule changes` `to` value), and the build followed it word for word. G3 and G6 weigh the file tools as a class, and no Grounding row asks which of them a spawned agent holds.

`git grep -n -F '`Grep` or `Glob`' a207f110 -- .` printed the contract's bullet, the policy paragraph of `docs/running/the-agent-set.md`, the case's `FACTS[23]`, `changelog.md:3`, `frame/design.md:89` and `frame/design.md:110`, and two lines of `trail/phases/phase-1.md`. The case's docstring says "three tools" at `tests/text/test_the_agent_contract_holds_the_universal_rules.py:36` without the phrase, and the search did not print that line. The search is a sample, since a statement of the fact in other words escapes it. The snippets below cover the contract, the case and the changelog. The policy paragraph's sentence goes with finding 2's rewrite of that paragraph, which leaves the tools to the contract. Where finding 2 is rejected, the paragraph's sentence takes the snippet below marked for `docs/running/the-agent-set.md`. The two frame lines are the frame's: H2 part (b) and the `to` value of `## Rule changes`, which must match the policy paragraph. The orchestrator corrects them with a correction row. The phase record is the build's account, and no later step acts on it.

```markdown
<!-- skills/agent-contract/SKILL.md, rule 23, the second bullet in place of lines 379-381 -->
- **A file outside the three is opened with the `Read` tool**, the plugin's
  own files and the records root in the git common directory among them.
  `Read` pages a large file by offset and limit. Where your tools hold
  `Grep` or `Glob`, they search such a file too. Where they hold neither, as
  under a harness that runs its search inside the shell tool, a search
  outside the three is a `Read` of the file, and no shell `grep`, `find` or
  `rg` names its path.

<!-- docs/running/the-agent-set.md, lines 38-39, the sentence in place -->
saved one is made again that way. A file outside the three, the plugin's own
among them, is opened with the `Read` tool. The rule stands

<!-- changelog.md:3, the clause in place -->
a file outside them, the plugin's own among them, is opened with `Read`;
```

```python
# tests/text/test_the_agent_contract_holds_the_universal_rules.py, FACTS[23]
    23: (
        "the tool that opens a file outside the worktree, the clone and the "
        "scratch directory, and the redirect that keeps a long output there",
        ("the `Read` tool", '`cmd >"<scratch>/out.txt" 2>&1; echo $?`'),
    ),
# and the docstring, lines 36-38:
# #1883), and rule 23's tool that opens a file outside the three
# directories and the redirect that keeps a long output in the scratch
# directory (#1982). ...
```

The pinned spelling `the `Read` tool` stands once in the rewritten body, in the bullet's bold lead. The rule's `Read pages` and `a `Read` of the file` do not hold it, so deleting the lead removes the pin's one occurrence and `test_deleting_a_pinned_phrase_is_caught[23-...]` stays able to fail. The fix pass shows that case red as contract rule 15 asks.

```iadd
verdict: fixed 8b52a23c
answer: Applied the round's snippets to the second bullet of rule 23 in `skills/agent-contract/SKILL.md`, to `FACTS[23]` and the docstring of `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, and to `changelog.md` line 3. Line 9's why now names the incident only, in place of restating the rule's grounds. The pin `the `Read` tool` stands once in the body, and shown red: `agentic mutate` of the bullet's lead to "opened with a tool" failed `test_each_section_holds_its_rule[23]` on `assert ['the `Read` tool'] == []` (1 failed, 33 passed). Other statements of the tool list, by `git grep -n -E 'Grep. or .Glob|three tools'` after the fix: `skills/agent-contract/SKILL.md:382` (the bullet's own sentence on where tools hold them), the frame's H2 and its correction row of `frame/plan.md` (the orchestrator's), and `trail/phases/phase-1.md` lines 10 and 27, which state the phase at `cc7acde2` and stay as they read; HEAD pins `the `Read` tool` in place of the three-tool phrase. That grep is a sample by spelling; the docstring's "three tools" was found by reading it.
```

### 2. The policy paragraph copies rule 23's sentences, so the rule stands in two files

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/frame/design.md:93-112`, `docs/running/the-agent-set.md:26-41`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`; read `skills/agent-contract/SKILL.md:367-388`, `docs/running/the-agent-set.md:26-41`
```

Why it matters: the chain check printed this notice at the `to` value of the frame's one `add`: "this `to` repeats a passage of `skills/agent-contract/SKILL.md`: 20 of its runs of 15 words stand there, one of them "a shell command that reads a path outside the session's working directories can wait for"". The build wrote that `to` into `docs/running/the-agent-set.md` word for word, as `## Rule changes` asked. So the paragraph restates rule 23's grounds sentence, its claim about the session directory and its bullets on the redirect and the three tools. `skills/core/SKILL.md` *The rule a mechanism is kept against* says a fact has one source and every other place links to it. Two statements of the rule are two places the next edit has to find. Finding 1 already shows the cost: its fix must reach the tool list in both files. The paragraph's own job is the reason a person reads, the incident and its cost, and the citation of contract rule 23 carries the rule. The `to` value is a record a later step acts on: the build wrote the copy from it, and the chain check reads the policy paragraph against it.

The paragraph in place of `docs/running/the-agent-set.md:26-41`. The frame's `to` value takes the same text through the orchestrator's correction row, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives the frame's corrections to the orchestrator. The fix pass runs the chain check again and reads that the notice is gone.

```markdown
**Contract rule 23 keeps an agent's shell commands off a path a person must
approve, because a background agent's approval is asked where nobody looks.**
In `release: 0.60.0`, #1938's round 2 proofer read with `sed -n` a file the
harness had saved its own earlier output to, in the session's directory under
the user's application data, and made no progress for 85 minutes. The round
spawned again to read only through its clone and the worktree finished in 11
(#1982). What the rule bars and what it sends the agent to instead stand in
contract rule 23 alone.
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py
```

```iadd
verdict: fixed 8b52a23c
answer: Wrote the new `to` of `frame/design.md` `## Rule changes` into `docs/running/the-agent-set.md` as it stands at `c54fdc26`, the paragraph citing contract rule 23. `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree` after the fix prints no notice of a repeated passage; it prints the two open findings of this record until these blocks, the owed verifying round, and the absent gate record and inspection, which are the orchestrator's.
```

## Confirmations

What matched: the issue's *Done when*, that "the agent's texts keep it from that read". Rule 23's fourth bullet bars every tool from a file the harness saved a result to, and sends the agent to make the call again into its scratch directory or narrowed (`skills/agent-contract/SKILL.md:386-388`). Its third bullet keeps a long output in the scratch directory by the command's own redirect (`skills/agent-contract/SKILL.md:382-385`). Every agent definition preloads the contract through `skills:`, which the round read at `agents/crafter.md`, `agents/framer.md`, `agents/inspector.md`, `agents/proofer.md` and `agents/tracer.md`. Read.

What matched: what worked before still works. The framer's paragraph **Bound each call, not the reading.** keeps `sed -n` and `rule 10`, and its narrowing changes only where the shell form applies (`skills/implement/framing.md:289-296`). The contract's numbering takes 23 after 22, with 8, 16 and 20 still listed as retired (`docs/running/the-agent-set.md:43-50`). `git grep -n -E "rules? 1 to 22|22 rules|rule 22 is the (last|highest)|highest (rule|number)|nineteen rules|19 rules"` over `agents`, `skills`, `docs`, `tests`, `templates` and `CONTRIBUTING.md` printed no count of the contract's rules that rule 23 makes false. Executed.

What matched: the tests protect the change at the seam the diff touches. The diff narrows the framer's shell form, which `tests/text/test_the_handoff_before_round_one.py#test_the_framers_definition_carries_its_opening` holds by `sed -n`. The round broke the form with `agentic mutate`, and that case failed at its line 105 (`## Probes`). The new pins of rule 23 are the build's `seen red` and mutation claims (`trail/phases/phase-1.md:17-29`), read as claims. The phase record's red run against `69582c20` is a contract with no section 23, on which `test_each_section_holds_its_rule[23]` cannot pass. Executed and read.

Rule 23's redirect form `cmd >"<scratch>/out.txt" 2>&1; echo $?` is a form an agent copies into a shell. The case's docstring gives that as the reason rule 22's forms stand whole on one line, but `test_each_form_of_rule_22_stands_whole_on_one_line` runs `off_one_line` for rule 22 alone (`tests/text/test_the_agent_contract_holds_the_universal_rules.py:276-277`). The form stands on one line at `skills/agent-contract/SKILL.md:384` today, and no case holds that it stays there. No frame sentence states it, so it opens no finding.

## Nits

| What differs | Location |
|---|---|
| The reading's row says "Asked 1 is design G1 to G4", and `frame/questions.md:5` places the issue's first question at G6, the table of the paths an agent reads outside the three. G1 to G4 hold when the harness saves a result and which reads can prompt. | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Scenarios S2 and S3, a background agent of the plugin spawned under the branch's tree that keeps a long output in its scratch directory and opens no saved result. This is the run on the real path that phase 1's *Verified by* cell gives to the orchestrator, and the `gaps.md` row names the orchestrator as the cell does. | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/gaps.md:7` | the orchestrator |
| Whether a `Read` of a plugin file or of the local-mode records root, outside the session's working directories, prompts for a background agent in a mode other than auto mode. Rule 23's second bullet sends the agent there. `frame/design.md` G6 says the documentation is silent on plugin files in Manual mode, and the plan's second *Alternatives considered* row says a file-tool read outside the working directories prompts in Manual mode. | `skills/agent-contract/SKILL.md:379-381` | the orchestrator, by the run on the real path or by `frame/questions.md` Q1's measurement |
| Whether the shell search a harness builds into its `Bash` tool, the `find`, `grep` and `rg` this round's spawn names, prompts on a path outside the working directories. Finding 1 does not stand on it. | `skills/agent-contract/SKILL.md:373-378` | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the typecheck (contract rule 2). The build labels the suite as narrow and the broad gate as the orchestrator's, in `gaps.md:8`, and that label is honest. | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/gaps.md:8` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| ``bin/agentic mutate skills/implement/framing.md --replace "`sed -n '<a>,<b>p'` is the shell form" "a shell read is the form" --tests "bin/test tests/text/test_the_handoff_before_round_one.py -q -x"``, run at `<root>` | red, exit 2, 3.3s: `test_the_framers_definition_carries_its_opening` failed at `tests/text/test_the_handoff_before_round_one.py:105` on `assert "sed -n" in rule`, and 3 passed; `git status --porcelain` printed nothing before and after |
| ``git grep -n -F '`Grep` or `Glob`' a207f110 -- .`` | 8 lines: `skills/agent-contract/SKILL.md:379`, `docs/running/the-agent-set.md:39`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:120`, `changelog.md:3`, `frame/design.md:89`, `frame/design.md:110`, and `trail/phases/phase-1.md:10` and `:27` of the work item |
| ``git grep -n -E "sed -n|`cat |`head |`tail |wc -l|CLAUDE_PLUGIN_ROOT|git-common-dir|tool-results|persisted" -- agents skills templates docs CONTRIBUTING.md hooks bin lib ':!agentory'`` | 69 lines; no text that an agent reads offers a shell read of a path outside the three or the opening of a saved result, beyond the paragraph the diff narrowed. `skills/config/SKILL.md` cites `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` and names no tool, and the other lines are scripts, hooks, experiments and the shell forms of `docs/layout/` and `templates/setup/agentory-README.md` for moving the root. This is a sample by spelling |
