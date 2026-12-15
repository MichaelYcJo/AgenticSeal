# Review round 1: 1797303090-the-gate-fails-on-format-after-a-hand-back

```iadd
target: 7d72c1a6 against release/next
```

This is the first round, so no fact is carried from an earlier one. Stage 1 read issue #1981, the diff `ead72190..7d72c1a6` outside the records, and the texts the diff points a builder to. Stage 2 then read the frame, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. No correction row stands in *Judgments of the run*. The plan's last `left to the build` row hands this round the further places that say the run over the tree belongs only to the broad gate. The round searched for them with `git grep -n -i -E "nothing broad|repository-wide lint|no agent runs|Handoff to review|nothing else broad"` outside `agentory/threads`, which is a sample. The only line it printed that the diff left unchanged and that names the lint is the opening of `docs/running/the-broad-gate.md`. That opening calls the repository-wide lint a single act taken once. The paragraph the diff adds lower in the same file states the exception, so a reader of the file is not misled. The nit below covers how G9 accounts for that line.

## Findings

### 1. A layout repair at the hand-back is sent to "the repository's own tool", and no text runs the test files the repair changed

```iadd
severity: should
kind: promise not shown
location: `skills/verify/SKILL.md:229-231`, `tests/text/test_broad_gate_rule.py:481`
evidence: read `skills/verify/SKILL.md:229-231`, `tests/text/test_broad_gate_rule.py:472-487`, `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/design.md:60`
```

Why it matters: acceptance row A3 of `frame/design.md` covers the #1968 case the issue names. A test class that `agentic layout` refuses is repaired by moving its cases as `CONTRIBUTING.md` *The test layout* asks. Then the builder commits and "runs the command again and the test files the repair changed". The paragraph the build wrote, at `skills/verify/SKILL.md:229-231`, keeps only the format half. It has the builder repair "with the repository's own tool". No tool repairs a layout refusal, because `agentic layout` has no fixing mode. The paragraph also drops the run of the test files the repair changed. That run is needed because the repair commit comes after step 7's *Phase boundary* runs, and moving cases between classes can break a file that those runs passed. So a builder that follows the paragraph commits moved cases it never ran, and the broad run is the first to read them. That is the round trip the issue counts. The case pins the sentence as built (`tests/text/test_broad_gate_rule.py:481`), so it holds neither part of A3. The pin's tuple at lines 472-487 holds no other statement of the repair. Nothing else in the diff restates it: `agents/crafter.md` step 7 and `skills/implement/fix-pass.md` say "act on its result", and `templates/setup/config.md` *Fast checks* points to this paragraph.

```markdown
last. On a failure in a path the work item's branch changed since it was cut,
the builder repairs the path, with the repository's own tool where the failing
check has one, such as its formatter, and by hand where it has none, as for a
test class the layout check refuses. It commits the repair as a new commit,
runs the test files the repair changed under their suite, and runs the command
again until it exits 0. A
failure in any other path, such as one a merge of the base brought, the
```

```python
        # The repair the builder makes, and the failure it only names.
        "On a failure in a path the work item's branch changed since it was cut",
        "and by hand where it has none, as for a test class the layout check refuses",
        "runs the test files the repair changed under their suite, and runs the command again until it exits 0",
```

```iadd
verdict: fixed b8f777ae
answer: Wrote the sentence A3 states into `skills/verify/SKILL.md`: the builder repairs a format failure with the formatter and a test class the layout check refuses by hand, moving its cases as `CONTRIBUTING.md` *The test layout* asks, commits, runs the test files the repair changed under their suite, then runs the command again. I wrote the sentence in my own words rather than the paste-ready one, which kept "with the repository's own tool where the failing check has one", because H3 and A2 name the formatter for a format failure and the layout case is by hand. `tests/text/test_broad_gate_rule.py` pins the three parts (formatter and by hand, the layout move, the files run) in place of the old tuple entry. Shown red with `agentic mutate` on the skill: each of those three sentences replaced by its older wording left the case failing (3 mutants, 3 red, 0 SURVIVED), and the same for the layout citation (3 more, 3 red). The narrow set was `tests/text/test_broad_gate_rule.py` and `tests/text/test_the_settings_have_a_front_door.py`, 39 passed; no missing suite command.
```

### 2. A value chained with `&&` stops at its first failing check, and the frame does not say what happens to the checks after a failure the builder may not repair

```iadd
severity: should
kind: frame gap
location: `skills/verify/SKILL.md:232-238`, `agentory/config.json:6`, `templates/setup/config.md:534`
evidence: read `skills/verify/SKILL.md:232-238`, `agentory/config.json:6`, `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/design.md:61`, `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/design.md:78`
```

Why it matters: H2 and the template's example chain four checks with `&&`, so the shell runs no check after the first one that exits non-zero. H3 and A4 say a failure in a path the branch did not change is named in the hand-back and not repaired. The build follows that at `skills/verify/SKILL.md:232-234`. In that case the builder stops at the failing check, and the checks after it never run. Suppose `uvx ruff check .` fails on a file the base brought, for example after a new `ruff` release, since `uvx` pins no version. Then `ruff format --check`, `agentic layout` and `agentic rules` read nothing. The hand-back still names the run `executed` with exit 1 (`skills/verify/SKILL.md:237-238`). Two readers break on that. The orchestrator reads the hand-back as one failing check outside the work. After that failure is settled, the broad run fails on the builder's own unformatted file. That is the failure #1981's *Done when* excludes. The frame neither decides nor leaves this choice, and no correction row answers it.

```text
The choice the frame leaves open: what the builder does with the checks a
chained value never reached, once a check has failed on a path the branch
did not change. The options seen:
- the builder runs, each on its own, every check the value chains after the
  failing one, and acts on each as H3 states;
- the hand-back names each check after the failing one `unverified`, with
  the orchestrator as its answerer, beside the failure it names;
- the template's criterion asks for a value whose checks all run whatever
  one of them exits, and whose exit is non-zero where any check failed.
```

```iadd
verdict: fixed b8f777ae
answer: Wrote what the correction row of `frame/plan.md` *Judgments of the run* (2026-12-15, finding 2) decides: the builder runs each check a `&&`-chained value never reached on its own after a failure outside the branch's paths, acts on each as H3 states, and names each run with its command and exit code. It stands in `skills/verify/SKILL.md` where H3's handling is stated, and in `templates/setup/config.md` *Fast checks* where the template says how the value is run. Pins: the same verify tuple, and the front door's `Fast checks` case for the template. Shown red with `agentic mutate`: the chained-check sentence and its hand-back clause removed from the skill, and the template's sentence removed, each left a case failing (skill 3 mutants 3 red, template 2 mutants 2 red, 0 SURVIVED).
```

### 3. "The broad run still runs the whole command" is stated in three files, and each statement is pinned

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:240-242`, `templates/setup/config.md:559-561`, `tests/text/test_broad_gate_rule.py:487`, `tests/text/test_the_settings_have_a_front_door.py:142`
evidence: executed `git grep -n -F "whole command" -- . ':!agentory/threads'` at the target
```

Why it matters: `skills/core/SKILL.md` *The rule a mechanism is kept against* says a fact has one source, and every other place links to it. The `add` of `## Rule changes` puts the fact, with its reason, in `docs/running/the-broad-gate.md:47-49`, the document that says what the broad run runs. The build restated it in two more places. One is `skills/verify/SKILL.md:240-242`, with the same reason: a later commit or a merge of the base changes what the broad run reads. The other is `templates/setup/config.md:559-561`. A case pins each statement: `tests/text/test_broad_gate_rule.py:487` and `:503`, and `tests/text/test_the_settings_have_a_front_door.py:142`. So the next change to what the broad run runs has three sentences and three pins to find. A search on the fact's words finds them only while the wording matches. The search above printed these three statements and no other. It is a sample: a statement of the same fact in other words escapes it. The template's sentence also says that no script reads the key, and that fact is the template's own. The fix keeps that part and the gate document's statement.

```markdown
<!-- skills/verify/SKILL.md, the end of the paragraph: drop the sentence -->
as not read, and keeps the suite `unverified` (contract rule 2). Where the
repository declares no key, the builder runs nothing here.
check: tests/text/test_broad_gate_rule.py
```

```markdown
<!-- templates/setup/config.md *Fast checks* -->
**What the builder does with the result is `skills/verify/SKILL.md` *Scope:
cheap and often, broad and once*'s.** `agentic gate` and every other script
read no `Fast checks` key, and what the broad run runs after the hand-back is
`docs/running/the-broad-gate.md` *One act, one owner, and the owner is the
orchestrator*'s.
```

```python
# tests/text/test_broad_gate_rule.py: drop this fact from the verify tuple
        "The broad run still runs the `Broad gate` key's whole command",
# tests/text/test_the_settings_have_a_front_door.py:142, in its place
        "every other script read no `Fast checks` key",
```

```iadd
verdict: fixed b8f777ae
answer: Applied the paste-ready fix. The sentence is dropped from `skills/verify/SKILL.md`, and `templates/setup/config.md` *Fast checks* keeps that no script reads the key and points to `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator*, which holds the statement. The two pins are replaced as the record gave them, and the pin on the gate document stays. Rerun of the finding's evidence command after the last fix commit, `git grep -n -F "whole command" -- . ':!agentory/threads'`, still prints the statements of other facts (`skills/config/SKILL.md:115`, `skills/verify/orchestration.md:73,77`, `skills/verify/scripts/*`, `templates/setup/config.md:362-363,422,464`, the two tests of other rules); the only one of this fact it prints is the gate document's `tests/text/test_broad_gate_rule.py:503`, which stands as the one source. Shown red: the template pin's "every other script read no `Fast checks` key" fails when the sentence is removed (`agentic mutate`, 1 of the 2 template mutants).
```

## Confirmations

What matched: the change answers the issue's *Asked* 1 and its *Done when*, apart from findings 1 and 2. The repository names its fast checks in the `Fast checks` key, which `agentory/config.json:6` declares as `ruff check`, `ruff format --check`, `agentic layout --check tests` and `agentic rules --check`, the checks behind the failures of #1968 and #1926. `agents/crafter.md:89-92` and `skills/implement/fix-pass.md:216-218` place the run before each hand-back, and the test suites stay with the broad run. Read at those lines. This round also ran the two `agentic` parts of the value at the target; they are in `## Probes`.

What matched: what worked before still works. No script reads the new key, and `lib/config.py` keeps no list of allowed keys that an unknown key would fail. `git grep` found the key read nowhere under `lib/` or `skills/*/scripts`, and `skills/verify/scripts/broad_gate.py` is not in the diff. Contract rule 2, `skills/verify/orchestration.md:22-23` and `skills/implement/SKILL.md:382-385` keep the broad gate whole and the orchestrator's. Executed and read.

What matched: the tests can fail. The two new cases are seen red in the phase record, read as a claim and checked against the cases' first assertions. The front door's new `Fast checks` parameter fails where the skill or the template drops the key, read at `tests/text/test_the_settings_have_a_front_door.py:150-158`. The diff touches no seam of the seam row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It wires in no call, and it removes, moves or narrows no assertion. So no break is owed. Read.

## Nits

| What differs | Location |
|---|---|
| G9 counts "`docs/running/the-broad-gate.md` *The broad gate*, its opening" among the lines this work changes. The build left the opening as it stands and added its paragraph under *One act, one owner, and the owner is the orchestrator*, as the `add` names. The phase record says the opening still holds. | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/design.md:27` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `uvx ruff check .`, `uvx ruff format --check .` and the full suite pass over the tree at the target. The round ran `ruff` only on the two test files the diff changes, because the installed contract rule 2 gives the repository-wide lint to the broad gate | the target | the orchestrator, in the broad gate |
| Run (c) of phase 1's *Verified by* cell, a crafter spawned on this branch that names the run of H2 in its hand-back. Its row in `gaps.md` names the orchestrator, as the plan's cell does | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/gaps.md` | the orchestrator, on the real path |

## Probes

| Command | Result |
|---|---|
| `bin/agentic layout --check tests`, from `<root>` | exit 0 in 1.7 s; "200 files read, 0 refused, 83 declare no TARGET" |
| `bin/agentic rules --check`, from `<root>` | exit 0 in 0.4 s; "all 218 check lines in 74 rule files hold", with one line named as not read in `skills/agent-contract/SKILL.md:343`, a line the diff does not touch |
| `uvx ruff check` and `uvx ruff format --check` over `tests/text/test_broad_gate_rule.py` and `tests/text/test_the_settings_have_a_front_door.py` | exit 0 each |
| `git status --porcelain` in `<root>` before and after the runs above | printed nothing both times |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, before this record was written | exit 0; no notice of a test pin or a copy, and no `File length` line |
