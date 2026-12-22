# Review round 1: 1797915867-the-resume-threshold-leaves

```aicd
target: 741a86430 against release/next
```

This is the work item's first round, so no fact is carried from an earlier round. Every verdict below was reached at 741a86430 in a `git clone --no-local` of the branch.

## Findings

### 1. A pre-resume read of the threshold's number, put back without the word "threshold", passes every case

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_a_later_round_resumes_its_agent.py:48`, `skills/code-review/orchestration.md:62-69`
evidence: executed: in the clone, the sentence "Before the act, the orchestrator reads that agent's largest per-turn context on the agent's own transcript, and resumes the agent only while that context is below 806,241 tokens." put into `skills/code-review/orchestration.md` after "resume none of each other's." with the `Edit` tool, then `bin/test tests/text/test_a_later_round_resumes_its_agent.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist` (104 passed, none failed); the patched case below run against the same break (1 failed on `'806,241'`) and at the target (13 passed)
```

Why it matters: `frame/design.md` *Scope* item 2 and its first `## Rule changes` row promise that a verifying round and a later inspection resume their agent with no threshold and no read of the agent's context before it. The case that holds this promise, `test_no_context_threshold_stands_before_a_resume`, forbids three spellings in the section: `threshold`, `agentic cost --segments` and `largest context`. The text the change removed spelt the read as "largest per-turn context", in the bold opening of the fix pass's paragraph and in the rule paragraph. It spelt the number as `806,241`. Neither spelling is among the three. The base held the number by `"806,241" not in rule` in `test_the_rule_names_who_is_resumed_and_under_which_threshold`, and the change removed that assertion. That is a behaviour a case held which the change narrows, so the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names a seam applies. The break above restates both the read and the number in the rule paragraph, and no case of either module fails on it. The phase record's mutation claim holds for the four mutants it ran over `skills/code-review/orchestration.md`. Those mutants kept one of the three forbidden spellings, so they do not reach this break. The tree at the target holds neither `806,241` nor `per-turn context` outside the work item's records (`git grep -n -E '806,241|per-turn context' -- . ':!agentory/threads'`, no line), so adding both to the forbidden spellings refuses nothing at the target. Those two spellings are a sample of the ways the read can be restated, by contract rule 12. The plan's *Overlap with the release* row for #2114 expects a crafter's context threshold within one phase "likely beside the section this work rewrites". That row means the section-wide ban on the word `threshold` would also refuse #2114's sentence, with a message that says the resume waits on it. The fix pass may judge whether to narrow the ban to the resume's paragraphs. That choice does not change the two spellings this finding asks for.

```python
    for gone in (
        "threshold",
        "806,241",
        "agentic cost --segments",
        "largest context",
        "per-turn context",
    ):
        assert gone not in section_text, f"{ORCH}: the resume waits on {gone!r} again"
```

```aicd
verdict: fixed 1e7241115
answer: `test_no_context_threshold_stands_before_a_resume` now also forbids `per-turn context` and any token count in digits (commits 4b6cf4945, 1e7241115). The count is banned by its form and not as the literal of the paste-ready fix, because that literal in a test is a line the plan's *Done when* 1 search prints. Narrowed as the finding's note asks: the bans now cover the span from the paragraph opening **A fix pass resumes the implementer** to the one opening **Every close block the orchestrator writes**, which held each removed statement, and keeps `threshold` there, so a threshold on a crafter's context within one phase can be written above that span without being refused. A resume read restated above that span is not held. `agentic mutate` on `skills/code-review/orchestration.md`, 7 breaks including the finding's own, 7 red.
```

## Confirmations

What matched: the change does what the issue asks. At the target, `git grep -n -E '806[,.]?241|806 ?k|806k' -- . ':!agentory/threads/1797915867-the-resume-threshold-leaves'` printed no line, `CHANGELOG.md` and `docs/experiments/` among the paths searched. `git grep -n -e 'cost --segments' -- .` printed only the command tables of `README.md:527` and `README.ko.md:520`, which describe the command and no resume. `docs/running/measuring-a-run.md:36-43` says the column is measured and that no resume waits on it, and `skills/code-review/orchestration.md:47-80` states no read before any resume, so the two agree.

What matched: what worked before still works. The sentences that cite the section's paragraphs still resolve at the target: `skills/code-review/orchestration.md:213-217` cites the paragraph opening **A fix pass takes a fresh spawn**, and `skills/code-review/orchestration.md:308-312` cites the paragraph opening **A fix pass resumes the implementer**, whose opening still names the fresh spawns by the next paragraph. `skills/code-review/gate-to-pull-request.md:506-510`, `docs/running/the-run.md:8` and `tests/behaviour/test_the_inspector_inspects.py:357` cite opening words the change kept. The fresh-spawn cases are unchanged: a fix pass's fresh spawn at `skills/code-review/orchestration.md:55-60` names the two cases that the remaining bullets at `:71-81` give, and the bullets keep the cost-reading case last, which `:57` cites as "the last case of the paragraph below". `skills/verify/scripts/session_cost.py` and its module docstring give the `context` column no resume purpose, and the comment at `tests/skills/test_session_cost.py:7219-7224` no longer does either.

## Nits

| What differs | Location |
|---|---|
| The fourth and fifth rows name the cases by their names at 23f3c6bc7 and say "the case keeps the pins", while at the target those cases are named `test_the_fix_pass_resumes_the_implementer_and_names_its_records` and `test_the_rule_names_who_is_resumed`, and a new case, `test_no_context_threshold_stands_before_a_resume`, holds the absence; the pull request body copies the section | `agentory/threads/1797915867-the-resume-threshold-leaves/frame/design.md` *Removes* |
| The third row says both documents say the column is measured and gates nothing; at the target the orchestration section names no column and agrees by stating no read, and only `docs/running/measuring-a-run.md` says the column gates nothing | `agentory/threads/1797915867-the-resume-threshold-leaves/frame/design.md` *User scenarios & acceptance* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck), which `gaps.md` leaves open and labelled honestly; the round ran only the two text modules of its breaks | `agentory/threads/1797915867-the-resume-threshold-leaves/gaps.md` *Not verified* | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| Break of the rule paragraph (the read and `806,241` restated without `threshold`, `agentic cost --segments` or `largest context`), then `bin/test tests/text/test_a_later_round_resumes_its_agent.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist` | 104 passed, no case failed |
| The same break with the gone tuple of finding 1 patched in, `bin/test tests/text/test_a_later_round_resumes_its_agent.py -q -p no:xdist` | 1 failed, `test_no_context_threshold_stands_before_a_resume` on `'806,241'`; 12 passed |
| The patched case at the target with no break, the same command | 13 passed; both edits restored and `git status --porcelain` printed nothing |
| `git grep -n -E '806[,.]?241\|806 ?k\|806k' -- . ':!agentory/threads/1797915867-the-resume-threshold-leaves'` and `git grep -n -i -E 'largest (per-turn )?context\|per-turn context\|largest turn\|context column' -- . ':!agentory/threads'` at the target | no line for the number; the second printed only the measurement's own sentences, `skills/verify/scripts/session_cost.py`, its tests, the dated experiment under `docs/experiments/` and the new case's guard |
