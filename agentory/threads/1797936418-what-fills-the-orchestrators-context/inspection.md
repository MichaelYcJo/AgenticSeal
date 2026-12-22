# Inspection: 1797936418-what-fills-the-orchestrators-context

`<transcript>` is the session file the measure reads, `<probe>` is `docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py`, `<cases>` is `tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py`, and `<scratch>` the inspection's scratch directory. The mutations ran in a clone there, at the audited commit.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The document's figures are what the probe in the tree prints | `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:17-48`, `:100-144` | `python3 -I <probe> <transcript> 2026-12-22T09:54:59` | holds: exit 0; the totals, stretches, kinds, repeats and replay are the document's |
| 507 calls, 136,861,932 tokens, 466,656 at the largest, two compactions, Claude Code 2.1.354 on `claude-opus-5-5`, 82.1 % above 200,000 | the document, lines 3-5 and 17-26 | `python3 -I <scratch>/test_tmp_own.py <transcript>`, a count written apart from the probe | holds: the same figures; the compactions stand at 06:06:51Z and 08:30:36Z |
| The price weights reproduce the harness's cost to the cent | the document, lines 86-88 | the same script, which prints the harness's cost line | holds: at 4 dollars a million input tokens the weights, and 1.25 for a five-minute cache write, give 133.4694 dollars, the recorded cost |
| No kind's share moves by more than 1.0 point at one rate | the document, lines 83-85 | the probe's copy printing the differences to three places | holds: the largest, the session start's, is 1.004 |
| The harness reads the compaction size from `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, which `settings.json` can set under `env` | the document, lines 41-44 | a fetch of `code.claude.com/docs/en/env-vars` | holds: the page states both |
| Cases S2 to S4 seen red under eight breaks | `trail/phases/phase-1.md`, `## What this phase found` | `agentic mutate <probe>` with the record's eight pairs, `--tests "bin/test <cases> -q -p no:xdist"` | holds: eight red, each on the case of the broken behaviour |
| The S5 source case and the S5 output case seen red | `trail/phases/phase-1.md` | `agentic mutate <probe>` with the record's two pairs, the same cases | holds: both red, each on its own case |
| The S1 document case seen red with a heading removed | `trail/phases/phase-1.md` | `agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md --replace '## Method' 'Method'`, the same cases | holds: red on the sections case |
| `run_script` seen red with its arguments dropped | `trail/phases/phase-1.md` | `agentic mutate tests/conftest.py` with the record's pair, over the cases of both probes | holds: red in both files |
| The reminder case seen red against the probe before the fix | `trail/rounds/round-1.md`, finding 1's `answer:` | `agentic red --from 048d56b79 --tests "bin/test <cases> -q -p no:xdist -k reminder_of_the_harness" <probe>` | holds: both texts red at 048d56b79, green at HEAD |
| Each of the two openings is held by a case | `trail/rounds/round-2.md`, `## Probes` | `agentic mutate <probe>` with the record's two pairs, the same cases | holds: two red, each on its own text |
| The Windows and Linux legs passed | `gaps.md`, row 2 | `gh run view 51049098785 --json headSha,conclusion,attempt,jobs` | holds: `success` at 9e7f678e1, attempt 2, each pytest leg and `broad gate` among the passed jobs |
| The runs above leave no path in the tree | the cases the diff adds and changes | `git status --porcelain` in the clone, before and after | holds: both empty |
| 9e7f678e1, which no round read, first judged clause: a test holds the changed behaviour | `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md:51-54` | `git show 9e7f678e1` | holds: outside the records it rewrites one paragraph of a document and changes no behaviour |
| 9e7f678e1, second judged clause: no format another program reads changes | the same paragraph | `git show 9e7f678e1` | holds: the paragraph is prose, and the sections the case reads stand as before |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Asked 1: the transcript read by the kind of bytes, with each kind's share of the summed context | the document, `### By kind` | holds: hand-backs 16.9 %, command and tool output 24.0 %, notifications and reminders 7.6 %, the orchestrator's own output 28.4 %, and the three kinds the issue did not name |
| Asked 2: the kinds a rule or a mechanism could cut, with the priced saving and the cost in rounds or withholds | the document, `### What each kind offers a cut` and `## What it did not establish` | holds: each proposed cut has its saving, and a cost not measured is given as not measured |
| Done when 1: the reading is posted on the issue | the comment on #2133 of 2026-12-22T10:55Z | holds: its figures are the document's, the two corrected rows among them |
| Done when 2: the owner decides which kind is cut, or the work ends at the measure | the comment on #2133 of 2026-12-22T11:44Z, and lines 51-54 of the document | holds: the comment gives the owner's answer as ending at the measure, and the diff changes no text a party acts on |

## Notes

No note.

```aicd
target: a3018423df4d549206bcd9f6ee140b07b7be6cac against 33362c7b54df9deee10aa03af73fcd822d533427
Verdict: cleared
```
