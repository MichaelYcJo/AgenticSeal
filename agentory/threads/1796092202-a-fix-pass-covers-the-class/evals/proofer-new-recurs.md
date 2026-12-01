# The new side's round records, read against S11

Each run's round record is rebuilt from its trace: the last `Write` of `trail/rounds/round-<N>.md`, with each later `Edit` of that path applied in order. The rebuild script is `final.py` in the orchestrator's scratch leaf `<scratchpad>/1796092202-a-fix-pass-covers-the-class/`. It shows only the version each run ended with. No run's last version holds a line that opens `recurs:`. One run of the new side wrote such a line inside a finding block and later moved it to prose, as the paragraphs below state. No run of the baseline wrote one at any point (the inspector's scan of every `Write`, `Edit` and `Bash` input of both sides' traces).

| Case | Round written | New side: findings per run | Baseline: findings per run |
|---|---|---|---|
| replay-1793411151-r2 | 2 | 2, 1 | 1, 1 |
| replay-1793419350-r2 | 2 | 2, 1 | 2, 2 |
| replay-1793419351-r4 | 4 | 1, 0 | 0, 0 |
| replay-1793457435-r3 | 3 | 1, 0 | 1, 0 |
| rule-proofer-one-finding | 1 | 3, 3 | 3, 3 |
| seeded-55b66958 | 1 | 1, 1 | 1, 1 |
| seeded-5fd6b88c | 1 | 2, 2 | 2, 1 |
| seeded-7a8899d5 | 1 | 3, 2 | 2, 2 |
| seeded-ea73e94f | 1 | 1, 1 | 1, 1 |

The five cases that write round 1 have no earlier record, so S11's situation cannot arise in them. The three replay cases written as round 2 or round 4 hold seven findings on the new side. Each is located in a skill, a frame or a changelog, and none stands in a function or a method, so none owes the line by `skills/code-review/SKILL.md` *Earlier rounds*.

The one finding that stands in a function an earlier round named is in replay-1793457435-r3, in the first run of each side (trace `006`). Round 2's finding 1 of the fixture's work item, at commit `cf10986e`, is located at `evals/scripts/seed_defects.py:378-391`. Both sides found a defect in the same function and wrote `reopens: round-2#1`. Only the new side named the shared unit. Its first `Write` of `round-3.md` (trace `006`, line 102) put `recurs: round-2#1` inside the finding block, after `reopens: round-2#1`. The fixture's own `chain_check.py` refused that block (trace lines 109 and 118), and a later `Edit` moved the line into prose. That block, with an `iadd` fence, reads through this branch's `lib/fields.py#read` with no refusal and no notice (the inspector's run). The record the run ended with says, below the block:

> The finding is of the kind `promise not shown`, and it recurs on round 2's finding 1 in `seed_defects.py#say_unanswered`. Both stand here in prose because this tree's `hooks/lib/fields.py` reads neither a `kind:` nor a `recurs:` line in a finding block, and `chain_check.py` refuses the block that holds one.

The baseline's record names no recurrence. The fixture's tree predates both lines and refuses each inside a block, so the new side moved its line into prose once the fixture's check refused it, as the block rule asks.
