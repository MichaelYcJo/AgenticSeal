# Review round 1: 1797936418-what-fills-the-orchestrators-context

```aicd
target: 048d56b79 against ea3793464
```

## Findings

### 1. The probe counts the harness's reminders as the person's messages

```aicd
severity: should
kind: unforeseen defect
location: `docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py:195`, `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:30`, `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:130`, `tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py`
evidence: executed `python3 -I docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py <transcript> 2026-12-22T09:54:59` at the target and with the snippet below; executed `git grep -n -E "person's messages|6,368|7\.3 %|84,463" -- agentory/threads/1797936418-what-fills-the-orchestrators-context docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md`
```

Why it matters: the issue asks for the share of each kind and names the harness's notifications and reminders as one. `Run.inject` takes a text for a reminder only where it opens with `<`, `[` or `Today's date`, and gives every other text to the person. The harness also writes two reminders that open otherwise: the request to say what the session is doing, and the note that a file changed on disk. Of the 48 pieces the document's row *The person's messages* counts, 31 are these two, 26 of the first and 5 of the second. They hold 5,466 of the row's 6,368 tokens.

With the two openings added, the probe printed these figures over the same transcript, and no other line of its output changed:

| Kind | Tokens entered | Context summed | Share | Priced | Share of priced |
|---|---|---|---|---|---|
| Harness notifications and reminders | 89,928 | 10.36 M | 7.6 % | 724 k | 6.8 % |
| The person's messages | 902 | 0.09 M | 0.1 % | 6 k | 0.1 % |

No conclusion of the document turns on the difference. The person's row is about five times too large in context summed, and it is a published figure. No case holds which kind a reminder falls under.

In `probe.py`, in place of the condition at line 195:

```python
        if t.startswith(
            ("<", "[", "Today's date", "The user hasn't heard from you", "Note: ")
        ):
```

The two openings are those this transcript holds, a sample of what the harness can write. The case, for the probe's test file, which needs `import pytest`; it failed for both texts at the target and passed with the snippet:

```python
@pytest.mark.parametrize(
    "text",
    [
        "The user hasn't heard from you in a while: say what you're doing.",
        "Note: a/file.md changed on disk since you last read it.",
    ],
)
def test_a_reminder_of_the_harness_is_no_message_of_the_person(tmp_path, text):
    rows = [
        _blob("h1", "Start the run."),
        _blob("h2", text),
        _request("r1", "h1", keep=0),
        *_call(1, 1_000_000, "r1", 100_000),
        _request("r2", "h2"),
        *_call(2, 1_300_000, "r2", 100_000),
    ]
    done = run_script(SCRIPT, _transcript(tmp_path, rows), END)
    assert done.returncode == 0, done.stderr
    assert re.search(r"^ {3}reminders +1 +200000 ", done.stdout, re.M), done.stdout
```

The document's item 4 then reads 7.6 % and 0.1 %, and its two rows under *By kind* take the figures of the table above. The search also printed `frame/design.md:47` and `frame/design.md:49`, the same two rows of E4. The measure posted on the issue holds both rows too. Those three are the orchestrator's to correct.

```aicd
verdict: fixed 7ac5c6794
answer: The probe takes the two openings for reminders, and the case over both texts read red with the probe as 048d56b79 holds it. The probe in the tree, run again over the same transcript, printed the finding's figures and changed no other line outside those kinds. The document's item 4 and two rows, the same rows of `frame/design.md` and the measure posted on the issue hold them.
```

### 2. The document gives 2.0 % as the most any text of the plugin could save, and the measure does not show that

```aicd
severity: should
kind: unforeseen defect
location: `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:45`, `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:154`, `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:155`, `agentory/threads/1797936418-what-fills-the-orchestrators-context/changelog.md:3`
evidence: read `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:45`, `:112-117`, `:150-156`; executed `git grep -n -E "2\.0 ?%|largest (single )?cut" -- agentory/threads/1797936418-what-fills-the-orchestrators-context docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md`
```

Why it matters: item 8 says "The largest single cut a text of the plugin could make saves at most 2.0 % of the priced tokens". The document's own table shows larger kinds that a text of the plugin shapes: plugin rule texts and skills at 6.4 % of the priced tokens, and text to the person at 8.2 %. For these the document proposes no cut and measured no saving. The rows at lines 154 and 155 then give "none" under *Most it would save, priced*, which reads as a measured zero. So 2.0 % is the largest among the cuts the work weighed, and not a limit on what a text could save.

The owner decides Q1 on this reading, and the changelog's sentence goes into the release note. A reader of either would take the plugin's side of the question as closed at 2.0 %. Leaving those kinds alone is a choice the document may state, and its grounds stand in the table already.

For item 8 of the document:

```markdown
8. **Of the cuts weighed here, the largest single one a text of the plugin could
   make saves at most 2.0 % of the priced tokens**, by ending the inspectors'
   repeat of item 5. No cut of the rule texts, the records or the orchestrator's
   own output was proposed, and none was measured. The table in *Results* gives
   what each cut would save and cost.
```

In the rows *Rule texts, records, CI output* and *The orchestrator's own output*, the third cell reads `not measured` in place of `none`. The last sentence of `changelog.md` becomes:

```markdown
Of the cuts weighed, the largest single one a text of the plugin could make saves at most 2.0 %, and no text a party acts on changes.
```

The same claim stands in two frame statements the search printed, the first `chosen` row at `frame/plan.md:7` and the default of Q1 at `frame/questions.md:11`. The snippets do not cover them, and the orchestrator owes them. The search is on the fact's words, so it is a sample.

```aicd
verdict: fixed 7ac5c6794
answer: The document's item 8, `changelog.md`, the first `chosen` row of `frame/plan.md` and Q1's default in `frame/questions.md` say "of the cuts weighed", and the two rows of the document and of `frame/design.md` E8 read `not measured`. The posted measure says the same of those kinds. The read of the range ran at 7ac5c6794: `bin/agentic range agentory/threads/1797936418-what-fills-the-orchestrators-context --from 048d56b79 --out <scratch>/range.txt` printed `wrote: <scratch>/range.txt, 336 lines`, and the read reached line 336, `<scratch>` being the orchestrator's scratch directory. It left no statement HEAD contradicts. The search for the claim's words is a sample, and a statement of it in other words would stand outside it.
```

## Confirmations

What matched: the change does what the issue asks, findings 1 and 2 apart. The issue holds the posted measure with a share for each kind and a saving and a cost for each proposed cut, and *Done when* 2 is put to the owner as Q1. The probe run at the target printed the document's figures.

What matched: what worked before still works. `tests/conftest.py#run_script` runs the command the removed `_run` ran, with the script passed in, and each call of `_run` in `tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py` passes its script.

What matched: the tests protect the seam the diff touches, the call from the two test files into `run_script`. The build's record holds that break, with the arguments dropped, and its replaced text is the seam.

What matched: four claims the build carried and did not check hold.

- The price weights: the transcript's own cost line for `claude-opus-5-5` reads 133.469425 dollars. Its token counts at 4 dollars a million input tokens, with output 5, cache read 0.05, an hour's write 2 and a five-minute write 1.25, give the same.
- `CLAUDE_CODE_AUTO_COMPACT_WINDOW`: the page `code.claude.com/docs/en/env-vars` describes it as how full the context gets before compaction, in tokens, from 100,000 up.
- The inspections: two in the first stretch, both cleared; ten in the second, one undecided and two withheld; two in the third, one undecided.
- The skill list: the plugin's eight entries hold 2,499 of its 29,682 characters, 8.4 %.

What matched: no report of an agent is hidden in the notifications row. Of its 146 task notifications, 66 hold a result, and each result is a short pointer to the report delivered as a message.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a kind is cut | `frame/questions.md`, Q1 | the owner |
| The full suite, the lint and the typecheck at the target | `gaps.md`, row 1 | the orchestrator, by the broad run |

## Probes

`<transcript>` is the session file the measure reads, and `<scratch>` the round's scratch directory.

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py <transcript> 2026-12-22T09:54:59` | exit 0; 507 calls, 136,861,932 tokens, and the document's tables as printed |
| `python3 -I <scratch>/patched.py <transcript> 2026-12-22T09:54:59`, the probe with finding 1's snippet | exit 0; only the notifications, reminders and person lines differ, with the figures of finding 1 |
| `python3 -I <scratch>/test_tmp_kinds.py <probe> <transcript>` and `python3 -I <scratch>/test_tmp_notif.py <probe> <transcript>`, which sort the probe's own pieces | the piece counts of finding 1, the verdicts of the 14 inspections, the notifications' results and the skill list's share |
| `python3 -I <scratch>/test_tmp_cost.py <transcript>` | the cost line and token counts the price weights were checked against |
| `bin/test tests/docs/test_tmp_reminders.py -q -p no:xdist`, finding 1's case over the target's probe and over the patched one | 2 failed over the target's, 2 passed over the patched one |
