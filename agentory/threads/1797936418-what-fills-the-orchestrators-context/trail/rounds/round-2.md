# Review round 2: 1797936418-what-fills-the-orchestrators-context

```aicd
target: 0c0fd1629, fixes 048d56b79..0c0fd1629
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `probe.py:195` takes the two openings for reminders. The probe at the target, run over the same transcript, printed what round 1's patched copy printed, line for line. Item 4 and the two rows of the document, E4 of `frame/design.md` and the measure posted on the issue hold those figures. The 17 pieces still counted as the person's are the person's, so the two openings cover this transcript. The new case fails when either opening is broken.

```aicd
confirms: round-1#2
```
What holds: item 8 of the document, `changelog.md`, the first `chosen` row of `frame/plan.md` and Q1's default in `frame/questions.md` limit the 2.0 % to the cuts weighed. The rows for the rule texts and for the orchestrator's own output read `not measured` in the document and in E8, and the posted measure says the same. A search for the claim's words, a sample, found no statement of the wider claim left in a record a later step acts on.

What matched: what worked before still works. The fix changes one condition of the probe, and outside the notifications and the person's messages its output over the transcript is the same as at 048d56b79.

What matched: the fix touches no seam between modules. The condition it changes stands inside one method of the probe, and the case reaches it through the probe's command line.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a kind is cut | `frame/questions.md`, Q1 | the owner |
| The full suite, the lint and the typecheck at the target | `gaps.md`, row 1 | the orchestrator, by the broad run |

## Probes

`<transcript>` is the session file the measure reads.

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py <transcript> 2026-12-22T09:54:59`, compared with round 1's two outputs | exit 0; the same as round 1's patched probe, and apart from the notifications, reminders and person lines the same as at 048d56b79 |
| `agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py --replace '"The user hasn' '"XThe user hasn' --replace '"Note: "' '"XNote: "' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py -q -p no:xdist"` | 2 mutants, 2 red |
| `git grep -n -E "person's messages\|6,368\|7\.3 %\|84,463\|2\.0 ?%\|largest (single )?(cut\|one)\|could make" -- agentory/threads/1797936418-what-fills-the-orchestrators-context docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md` | outside the round records, none of the old figures, and no wider form of the 2.0 % claim in a record a later step acts on |
