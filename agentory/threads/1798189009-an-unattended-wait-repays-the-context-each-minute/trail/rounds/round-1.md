# Review round 1: 1798189009-an-unattended-wait-repays-the-context-each-minute

```aicd
target: 274cf0f24 against release/next
```

## Findings

### 1. An agent that has read the hook's file ends every wait at once until its next `user` record, so the orchestrator polls with no sleep

```aicd
severity: should
kind: unforeseen defect
location: `hooks/wait-for-spawned-agents.py:75`, `hooks/wait-for-spawned-agents.py:171`, `tests/hooks/test_wait_for_spawned_agents.py:281`
evidence: executed the hook and its printed command three times over a transcript whose last `user` record quotes the phrase (`## Probes`, row 1); `git grep -n -F 'Report delivered to your caller'`
```

Why it matters: the phase record claims that a line quoting the phrase costs one extra wake, since the next refusal counts it. That holds only once a later `user` record stands in the transcript. Until then the line is the last `user` record, `earlier_hand_backs` leaves it out of the count, and the command ends at its first look. An agent that reads the hook or its cases and then takes one long step, such as a test run of several minutes, writes no `user` record during that step. Each refusal in that time gives a command that returns at once, and each round of refusal and command costs the orchestrator two model calls with no sleep between them. That is faster polling than the wait of a minute this work replaces. Three refusals in a row each printed `-gt 0`, and each command ended in 0.00 seconds.

The reach is narrow, which is why this is a `should`: the agent has to run in the background of an unattended session and has to have read a text that holds the phrase. Outside the work item's records, the search printed the hook and its test module alone.

The defect follows from the frame's definition of a hand-back line, "one that holds `Report delivered to your caller`" (`frame/design.md` H2). The transcript is JSON, so a quotation of the phrase stands inside a string, where a quotation mark is escaped as `\"`. The harness's own line should open a string value with the phrase, as `:"Report delivered to your caller`. Matching those two characters too tells the two apart, in the hook's count and in `grep` alike. With this snippet in the clone the module passed (52 cases), and the new case failed against the hook as the target holds it.

Precondition, which this round did not verify: Claude Code writes the hand-back's result with the phrase first in its string and with no space after the colon. The orchestrator's headless transcript shows it. If the form differs, the wait would run to its bound, so read that line before applying the fix.

The search above is a sample of the fact's statements. The fix also owes the ones the snippet does not cover: `frame/design.md` H2 and the `<test>` of H3, and the paragraph opening "A limit of H2" of `trail/phases/phase-1.md`. The hook's docstring names `HANDED_BACK` and stays true.

```python
# hooks/wait-for-spawned-agents.py, in place of the constant and its comment
# The text Claude Code writes into an agent's transcript when the agent's
# hand-back call succeeds, with the `:"` that opens a JSON string value before
# it. Text that quotes the phrase stands inside a string, where the quote is
# escaped, so an agent that reads this file writes no such line.
HANDED_BACK = ':"Report delivered to your caller'

# tests/hooks/test_wait_for_spawned_agents.py, in place of HAND_BACK
HAND_BACK = json.dumps(
    {"type": "user", "message": "Report delivered to your caller."},
    separators=(",", ":"),
)
# What an agent's transcript holds once the agent has read the hook's file.
QUOTED = json.dumps(
    {"type": "user", "message": 'HANDED_BACK = \':"Report delivered to your caller\''},
    separators=(",", ":"),
)


# and a case beside the one on S4
def test_an_agent_that_read_the_phrase_has_not_handed_back(tmp_path):
    """#2148 S3. The agent's last `user` record quotes the phrase."""
    path = transcript(tmp_path, "a1", ASSISTANT, QUOTED, ASSISTANT)
    waited(command_of(held(tmp_path)), meanwhile=(path, HAND_BACK))
```

```aicd
verdict: fixed 82ec2aeb2
answer: fixed, not with the snippet: its pattern takes a plain quotation mark before the phrase, and `frame/grounding.md` F16 found that 26 of 39 real hand-back lines do not hold it, so the pattern is the escaped form `frame/design.md` H2 fixes, matched with `grep -cF`. The replaced count and grep handled these inputs: a hand-back line (kept; the S3 case, its stand-in now in the real form), an earlier one before a resume (kept; S4), one with no `user` record after it (kept; S11), several agents' lines (kept; S5), an unreadable transcript (kept; S6), and any other line holding the phrase, such as a quotation or a plain-text mention (dropped: that is the defect; S12, over the hook's text and the case module's, with and without a later `user` record). The kept cases passed against the old hook with the new stand-in before the code changed, and S12 failed there where the read is the last `user` record. One mutant survived, the hook counting by the bare phrase while the wait matched the pattern; the S12 variant with a later `user` record turns it red. `git grep -n -F 'Report delivered to your caller'` after the last commit prints `frame/design.md` H2 and H3 and `frame/grounding.md` F7, F16 and its dropped-approach row (frame statements of the phrase), the constant in the hook, and the case module's stand-in. The sentence of `trail/phases/phase-1.md` that put the cost at one extra wake was false of its own commit and is corrected.
location: `hooks/wait-for-spawned-agents.py`, `tests/hooks/test_wait_for_spawned_agents.py`, `agentory/threads/1798189009-an-unattended-wait-repays-the-context-each-minute/trail/phases/phase-1.md`
```

## Confirmations

What matched: the change does what the issue asks. It takes the foreground spawn for every agent of the plugin and a wait that ends at the hand-back for an agent in the background, and `hooks/wait-for-spawned-agents.py:82`, `skills/code-review/gate-to-pull-request.md:187` and `docs/running/the-run.md:229` agree on it. Read. The issue's second *Done when* line is row 2 of `gaps.md`.

What matched: what worked before still works. When the hook refuses, and whom, is unchanged in `main`, an unreadable transcript keeps the wait of a minute, and an attended session still stops the inspector beside a failed gate. Read.

What matched: the tests protect the change. The seams are the payload into the hook, the hook into the transcript's path, and the printed command into the shell. The build's `agentic mutate` runs in `trail/phases/phase-1.md` hold a break of each, over the module that covers them, so this round ran no further break. Read. The gap finding 1 names is the exception.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether S1 to S4 hold under Claude Code | `gaps.md` row 1 | the orchestrator, in its headless run |
| Whether an unattended session is permitted the printed command, which reads transcripts outside its working directories, under a permission mode that does not allow everything. A refused command would leave the orchestrator with a refusal that repeats the same command | `hooks/wait-for-spawned-agents.py:174` | the orchestrator, from its headless run, which should name the permission mode it ran under |
| Whether the harness's hand-back line holds `:"Report delivered to your caller`, the precondition of finding 1's fix | `hooks/wait-for-spawned-agents.py:75` | the orchestrator, from the agent's transcript of the headless run |
| The suite, the repository-wide lint and the typecheck: unverified | `gaps.md` row 3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| the hook, then its printed command under `sh`, three times, over a transcript whose last `user` record quotes the phrase and is followed by an `assistant` record | each refusal printed `-gt 0`, and each command ended in 0.00 seconds |
| the printed command over a transcript whose last line is the hand-back, under zsh, dash, bash and the zsh of Claude Code's Bash tool, with a quotation mark and a space in the path | ended at its first look in each |
| `bin/test tests/hooks/test_wait_for_spawned_agents.py -q` with finding 1's snippet applied in the clone | 52 passed |
| `bin/test tests/hooks/test_wait_for_spawned_agents.py -q -k read_the_phrase` with the new case and the hook as the target holds it | failed: "ended before the hand-back" |
