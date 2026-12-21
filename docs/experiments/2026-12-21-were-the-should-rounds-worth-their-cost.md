# Were the rounds that read only a should's fix worth their cost?

Read on 2026-12-21 for #2068, over this repository's and Owlery's review
rounds since `v0.60.0`. The probe stands in
`2026-12-21-were-the-should-rounds-worth-their-cost/probe.py`, and the owner
runs it again after the release that carries #2068.

## Question

Why does each review round after a work item's first stand, and how many
stand only to read the fix of a `should`? The round records name what a round
found, and none names what the round before it fixed, so only a sort of every
record by its predecessor's closes answers it (#2064, #2068).

## What it established

1. **At the default window, 21 of this repository's 32 rounds after a work
   item's first (66 %) and 93 of Owlery's 184 (51 %) read only a `should`
   fix.** This repository's 63 rounds over 31 work items sort as first 31,
   branch again 1, merge 3, must fix 5, should fix 21, no fix 2. Owlery's 295
   over 112 sort as first 111, branch again 5, merge 40, must fix 40, should
   fix 93, no fix 6.
2. **Findings that carry a `regression:` line: 6 here, 0.19 for each work
   item, and 66 in Owlery, 0.59 for each.** Of them 5 and 52 are `should`
   findings, and 5 + 52 is the 57 that #2068 counts. #2068 sets the 57 against the
   338 `should` findings closed `fixed` (62 + 276), two counts of different
   sets: 45 of the 57 are closed `fixed`.
3. **A chain of findings past its third finding precedes 1 round here and 19
   in Owlery.**

## Method

```
python3 -I docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py <agenticseal clone> <owlery clone> [--since <ISO 8601 time>] [--until <ISO 8601 time>] [--out <dir>]
```

A round is read where its record's first commit falls at or after `--since`
and at or before `--until`, by default `v0.60.0`'s commit time and
2026-12-21T09:00:00+09:00. The probe reads git only: each round takes the first
class of its docstring's order that it meets, and it writes `rounds.tsv` and
`findings.tsv` in `--out`. It exits 2 where a clone cannot be read or a bound
is no time with a zone. The baseline above is the default window, run over the
work item's worktree and Owlery's clone. The probe's cases build small
repositories and run on the suite's cases of `tests/docs/`.

After the release, the reading is the same command with `--since` at the
release's first commit time. It states the share of the non-first rounds that
are `should fix` and the `regression:` lines of each work item, against the
figures above.

## Results

The default window printed 63 rounds over 31 work items here and 295 over 112
in Owlery, none unread, which are the figures of #2064's first comment. That
comment's probe was never pushed, as #2063's branch was deleted, and this
probe is its code with the join of judgments taken out.

## What it did not establish

- Whether a `should` fix that bought a round caught a defect the fix made: the
  `regression:` line is the proofer's judgment, and the sort reads its
  presence.
- The reading after the release. It is the owner's, and no figure of it
  stands here.
- A `rejected` finding in a last record owes a round the sort calls `no fix`,
  2 here and 6 in Owlery.
