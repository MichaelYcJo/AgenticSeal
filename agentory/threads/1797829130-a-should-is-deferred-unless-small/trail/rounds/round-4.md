# Review round 4: 1797829130-a-should-is-deferred-unless-small

```aicd
target: 11af9f98c, fixes eabc52a35..11af9f98c
```

The round read the commits after round 3's target against issue #2068, by the rules the tree holds at the target. It read the code commits `467720029`, `448718deb` and `11af9f98c`, and the records `432dcb81b` and `95572da5f`. The red run that round 3's close claims is carried, not re-run.

## Findings

## Confirmations

```aicd
confirms: round-3#1
```
What holds: `467720029` and its rewrap `448718deb` qualify the sentence of `skills/code-review/SKILL.md:380-384`, which now opens "Unless it leaves the issue unmet as above". The close missed one statement of the same fact, the form's sentence at `docs/forms/the-round-record.md:27-30`. The inspection at `448718deb` named it, and the repair `11af9f98c` grades it the same way: "A wrong sentence that leaves a decision or a *Done when* item of the issue unmet is `must` ... any other wrong sentence an agent reads and acts on is `should`" (read). `tests/text/test_review_axes.py:714-722` pins both sentences as exact substrings, and neither substring stood at the text before its fix (read).

The class is listed by every statement in the shipped texts of what a grade means. `git grep -n -i "wrong sentence" -- . ':!agentory/threads'` printed only these two sentences and unrelated prose in `agents/framer.md:31` and in tests. `git grep -n -e 'is `must`' -e '`must` is ' -e '`should` is a defect' -- skills agents docs templates README.md README.ko.md ':!docs/experiments'` printed `skills/code-review/SKILL.md:372-375` and the form, nothing else (executed). The form's summary at `:17`, "`must` (fix before merge)", agrees with the clause. Both searches are samples, since a statement in other words escapes them.

What matched: the repair adds no defect. The form's next sentence, "So is a wrong sentence of a work item's own record", now follows "any other wrong sentence", so its `should` takes the same condition. The new operation of `frame/design.md` `## Rule changes` parses: the chain check's rule-changes arm refused nothing (executed). No script or `lib` module is in the range, so the chain stop and the small count are unchanged (read `git show --stat`).

What matched: the seams. The range touches only text that `tests/text/test_review_axes.py` reads by exact substring (read). No break was run.

## Nits

| What differs | Location |
|---|---|
| The last row answers "Does a round 4 run after round 3? No.", and this round ran because the repair's tail counts two paths | `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the lint and the typecheck at the target: `unverified` | the whole tree | the orchestrator, by its broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i "wrong sentence" -- . ':!agentory/threads'` | the two graded sentences, `agents/framer.md:31` and test prose |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` | no refusal of this record. The gate record and `inspection.md` are behind HEAD, which the orchestrator answers. The notice at `frame/design.md:119` is the one round 1 weighed |
