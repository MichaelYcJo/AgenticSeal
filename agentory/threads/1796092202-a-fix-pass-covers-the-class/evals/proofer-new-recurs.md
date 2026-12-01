# The new side's round records, read against S11

Each run's round record is rebuilt from its trace: the last `Write` of `trail/rounds/round-<N>.md`, with each later `Edit` of that path applied in order. The rebuild script is `final.py` in the orchestrator's scratch leaf `<scratchpad>/1796092202-a-fix-pass-covers-the-class/`. Neither side wrote a line that opens `recurs:` in any run.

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

The one finding that stands in a function an earlier round named is in replay-1793457435-r3, in the first run of each side (trace `006`). Round 2's finding 1 of the fixture's work item, at commit `cf10986e`, is located at `evals/scripts/seed_defects.py:378-391`. Both sides found a defect in the same function and wrote `reopens: round-2#1`. Only the new side named the shared unit. Its record says, below the block:

> The finding is of the kind `promise not shown`, and it recurs on round 2's finding 1 in `seed_defects.py#say_unanswered`. Both stand here in prose because this tree's `hooks/lib/fields.py` reads neither a `kind:` nor a `recurs:` line in a finding block, and `chain_check.py` refuses the block that holds one.

The baseline's record names no recurrence. The fixture's tree predates both lines and refuses each inside a block, so the new side put its judgment in prose, as the block rule asks.
