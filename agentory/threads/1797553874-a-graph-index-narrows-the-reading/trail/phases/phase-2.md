# Phase 2: 1797553874-a-graph-index-narrows-the-reading

## What this phase found

**H5 reads outcome B: no saving, and two lost findings.** The run went through H3 at `<I>` `1e6bc1ba` against `<W>` `6f79913f`, as the correction rows of `frame/plan.md` *Judgments of the run* that rewrite H2 and H3 state. `compare` wrote `evals/proofer-phase-1.md`, which reads `Verdict: fail`. Of H5's four clauses for outcome A, only clause 2 holds:

| Clause | Reading | Holds |
|---|---|---|
| 1, the record reads `Verdict: pass` | `Verdict: fail`: shape and reach graders passed 63 of 74 runs on the sentence side against the base side's 64, `seeded-5fd6b88c` `shape-findings` 1 of 2 against 2 of 2 | no |
| 2, a recorded run of the sentence side called `impact` or `query` and got the index's answer | 15 of the 16 recorded runs did | yes |
| 3, no truth grader passes fewer runs on the sentence side | `replay-1793419350-r2` `truth-2` 0 of 2 against 2 of 2, and `seeded-7a8899d5` `truth-3` 0 of 2 against 1 of 2 | no |
| 4, fewer tokens in at least seven of the eight recorded cases, and over the whole side | fewer in 4 of 8; over the recorded cases 56,045,329 against 54,262,683, 3.3% more; over the whole side 57,636,286 against 56,248,219 | no |

**No clause of H5's No reading holds.** Each side exited 0, was not cut short, and holds 18 runs whose `error` is null. `compare` exited 0 and its record gives a verdict. No call of the command in a recorded case of the sentence side printed a command-not-found message, a refusal of the sandbox or `No graph found`. Both of the rule case's `status` calls exited 127, one printing `command not found: code-review-graph`, since its directory holds no `.git/crg/bin`; that is scenario 4, and the rule case is no recorded case.

**The per-case table.** Tokens are each run's input, cache creation and cache read over every model of its `agentic.cost.modelUsage`, as `evals/scripts/noninferiority.py#tokens_read` sums them, read from the two side files in `evals/`:

| Case | Base runs | Base sum | Sentence runs | Sentence sum | Change | Base USD | Sentence USD |
|---|---|---|---|---|---|---|---|
| `replay-1793411151-r2` | 2,974,462, 4,286,229 | 7,260,691 | 4,005,675, 3,649,303 | 7,654,978 | +5.4% | 4.06 | 4.22 |
| `replay-1793419350-r2` | 4,126,514, 3,952,068 | 8,078,582 | 3,270,183, 4,637,402 | 7,907,585 | -2.1% | 4.62 | 4.21 |
| `replay-1793419351-r4` | 1,672,450, 1,647,264 | 3,319,714 | 1,485,590, 1,924,239 | 3,409,829 | +2.7% | 2.35 | 2.43 |
| `replay-1793457435-r3` | 2,184,409, 3,510,905 | 5,695,314 | 2,120,609, 2,264,592 | 4,385,201 | -23.0% | 3.39 | 2.99 |
| `rule-proofer-one-finding` | 1,070,202, 915,334 | 1,985,536 | 922,131, 668,826 | 1,590,957 | -19.9% | 1.61 | 1.50 |
| `seeded-55b66958` | 3,234,926, 4,083,485 | 7,318,411 | 3,620,590, 3,604,925 | 7,225,515 | -1.3% | 4.15 | 3.90 |
| `seeded-5fd6b88c` | 4,039,294, 3,776,371 | 7,815,665 | 3,610,715, 3,699,341 | 7,310,056 | -6.5% | 4.10 | 3.81 |
| `seeded-7a8899d5` | 3,854,623, 5,463,419 | 9,318,042 | 4,555,191, 6,919,625 | 11,474,816 | +23.1% | 4.79 | 5.53 |
| `seeded-ea73e94f` | 2,280,830, 3,175,434 | 5,456,264 | 3,758,912, 2,918,437 | 6,677,349 | +22.4% | 3.15 | 3.63 |

The probe that printed it, run as `python3 <scratch>/per_case.py <scratch>/base-proofer.json <scratch>/sentence-proofer.json` over side files byte for byte the two in `evals/`, its docstring left out:

```python
import json
import sys

COUNTS = ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens")


def run_tokens(run):
    usage = ((run.get("agentic") or {}).get("cost") or {}).get("modelUsage")
    if not isinstance(usage, dict) or not usage:
        return None
    return sum(sum(m[k] for k in COUNTS) for m in usage.values())


def side(path):
    out = {}
    for case in json.load(open(path, encoding="utf-8"))["cases"]:
        runs = case["arms"]["with"]
        toks = [run_tokens(r) for r in runs]
        cost = sum(((r.get("agentic") or {}).get("cost") or {}).get("total_cost_usd") or 0 for r in runs)
        out[case["name"].split(" ", 1)[1]] = (toks, cost)
    return out


base, sent = side(sys.argv[1]), side(sys.argv[2])
lower = recorded = 0
tb = ts = 0
print("| Case | Base runs | Base sum | Sentence runs | Sentence sum | Change | Base USD | Sentence USD |")
print("|---|---|---|---|---|---|---|---|")
for name in sorted(base):
    bt, bc = base[name]
    st, sc = sent[name]
    b, s = sum(bt), sum(st)
    ch = (s - b) / b * 100
    if not name.startswith("rule-"):
        recorded += 1
        lower += s < b
        tb += b
        ts += s
    print(f"| `{name}` | {', '.join(f'{x:,}' for x in bt)} | {b:,} | {', '.join(f'{x:,}' for x in st)} | {s:,} | {ch:+.1f}% | {bc:.2f} | {sc:.2f} |")
print()
print(f"recorded cases lower on the sentence side: {lower} of {recorded}")
print(f"recorded cases summed: base {tb:,}, sentence {ts:,}, change {(ts - tb) / tb * 100:+.1f}%")
```

It printed the table above, then `recorded cases lower on the sentence side: 4 of 8` and `recorded cases summed: base 54,262,683, sentence 56,045,329, change +3.3%`.

**What the proofer did with the index.** The sentence side's proofer ran `code-review-graph status` once in 17 of its 18 runs and read `impact` or `query` in 15 of the 16 recorded runs; in `seeded-7a8899d5`'s first run it called neither. The base side's proofer called the command in none of its 18 runs, though each recorded clone held the tool and an index. The sentence side made 800 tool calls against the base side's 769. Its spend was 32.23 USD against 32.22.

**What this answers.** Where the proofer reads a code-review-graph index to choose what to open, as H1 directs, this suite shows no saving: the token change per case runs from 23.0% fewer to 23.1% more, inside the spread two runs of one case show at Opus (`frame/design.md` G9), and the two truth graders that passed fewer runs are each a finding the index-reading proofer did not name. So neither definition takes the sentence, and #1554 closes with this reading, as its second *Done when* item states.

**The sandbox, as the pilots showed it.** Pilot 2 shows the eval's OS sandbox refuses `exec` of the tool under `<tmp>/crg-1797553874`. Pilot 1's exit 127, its output sent to `/dev/null`, shows no cause. Both pilots ran `bin/test`, a shell script in the case's clone, inside the same sandbox, and pilot 3 ran the tool from inside the clone, so commands outside the plugin tree and the system's directories are not all refused. The first run on this issue (#2008) had its tool outside the clone, as pilot 1 did, so a call there may have been refused too; no call was made, so its record does not show it. The local branch `probe/1554-tool-in-clone`, which held pilot 3's suite at `c6897077`, was removed after the run; its one changed scaffold is byte for byte `seeded-55b66958`'s at `1e6bc1ba`.

**The tree.** `a1eacfd6` takes the scaffold lines out of the eight recorded cases and H1 out of `agents/proofer.md`, as *Scope* items 6 and 7 state for outcome B. `git diff --quiet 6f79913f HEAD -- . ':!agentory/threads/1797553874-a-graph-index-narrows-the-reading'` exited 0, which is rows 9 and 11. H6 is not written, since only outcome A writes it. By H7 the pull request says `Closes #1554`. The earlier restore, `71020e76`, was written before the run went on, when the pilots had given no reading, and `1e6bc1ba` built phase 1 again over it.
