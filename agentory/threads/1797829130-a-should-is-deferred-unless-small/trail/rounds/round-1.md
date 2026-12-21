# Review round 1: 1797829130-a-should-is-deferred-unless-small

```aicd
target: 7be7bda97 against 952dcb9ba
```

The round reviewed `952dcb9ba..7be7bda97` against issue #2068, read through `gh issue view 2068`, by the rules the tree holds at the target. No round ran before this one, so no fact is carried. `<scratch>` below is the round's scratch directory.

## Findings

### 1. *The run* and both READMEs say a `should` is fixed only where the inspector reads its fix, but the rule fixes a small one beside a `must` too

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-run.md:16-17`, `README.md:349-351`, `README.ko.md:348-350`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:100-101`
evidence: executed `git grep -n -F "that row gives its fix to the inspector" -- .`, `git grep -n -F "inspector 가 읽고" -- .`; read `skills/code-review/orchestration.md:336-338`
```

Why it matters: the orchestrator reads *The run* for which `should` fixes are made in the run. `docs/running/the-run.md:16-17` says "only where that row gives its fix to the inspector". The rule it cites, `skills/code-review/orchestration.md:336-338`, has a small `should` ride in an open `must`'s fix pass, where the verifying round reads it, not the inspector. An orchestrator acting on *The run* defers that `should`. `README.md:349-351` and `README.ko.md:348-350` tell the person the same thing ("so the inspector reads it"). The build copied the sentence from operation 2's `to` (`frame/design.md:100-101`), which contradicts the frame's own *Scope* item 1 and S4. The search covers only these words, so it is a sample. It printed the line of the-run.md and the line of the frame, and the round found the two README sentences by reading them.

```text
docs/running/the-run.md:16-17, and the same words in operation 2's `to` of frame/design.md:100-101:
  A `should` is fixed in the run only where its fix is small, and otherwise goes to an issue,

README.md:349-351:
  A `should` is fixed in the run only where its fix is small, and otherwise
  goes to an issue, so no round stands only to read a `should`'s fix.

README.ko.md:348-350:
  `should` 는 고치는 양이 작을 때만 그 실행에서 고치고, 그렇지 않으면 이슈로
  넘기므로, `should` 의 수정만 읽으려는 회차는 돌지 않습니다.
```

```aicd
verdict: deferred #2074
answer: By the rule this work item sets, the paragraph of `skills/code-review/orchestration.md` opening **A `should` is deferred unless its fix is small**: the fix touches `docs/running/the-run.md`, `README.md` and `README.ko.md`, three counted paths, so it is not small, and no open issue owned the ground, so it goes to the one `from-review` issue of this round, #2074, item 1, in the milestone of the next release.
location: `docs/running/the-run.md`, `README.md`, `README.ko.md`
```

### 2. The mechanism paragraph still names a verifying round as the run's last, which the new rule no longer allows

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/orchestration.md:432-433`
evidence: executed `git grep -n -F "as the run's last" -- .`; read `docs/running/the-run.md:11-13`, `skills/code-review/orchestration.md:303-306`
```

Why it matters: the paragraph opening **Where the signal is one mechanism whose edges each fix pass chased** still says "The row that decides either names the next verifying round as the run's last." That sentence relied on the row that judged the run excessive, which this change removes. Without that row, "the run's last" has no rule behind it. The new rule says a round after the first is "owed and never weighed" and that a `must`'s fix pass owes one (`docs/running/the-run.md:11-13`, `skills/code-review/orchestration.md:303-306`). An orchestrator acting on the sentence ends the run after that round even when the round finds a `must`. No case pins the sentence.

```text
skills/code-review/orchestration.md:432-433: delete the sentence
  "The row that decides either names the next verifying round as the run's last."
```

```aicd
verdict: deferred #2074
answer: By the same rule: alone the fix is one sentence of one path, but the orchestrator fixes finding 3 in `docs/running/the-run.md`, and the commits after the round's target stay small by count only with one counted path, so this fix in `skills/code-review/orchestration.md` would take the tail past the bound; it goes to #2074, item 2. Finding 3 was taken first, since the homes table it fixes is the one a deferral reads.
location: `skills/code-review/orchestration.md`
```

### 3. The homes table still says a new issue is not the default, and rung 3 still asks for a party who agreed to act, but every deferred `should` goes there

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-run.md:45-46`, `docs/running/the-run.md:61`
evidence: executed `git grep -n -F "a new issue is not the default" -- .`, `git grep -n -F "names a party who agreed to act on it" -- .`; read `skills/code-review/orchestration.md:311-318`
```

Why it matters: the default (`skills/code-review/orchestration.md:311-318`) closes each `should` that is not small at rung 2 or rung 3, and at rung 3 it opens one new `from-review` issue per round. *The run* still says "a new issue is not the default". It still allows rung 3 only where "the finding names a party who agreed to act on it". Rung 4, the home for a finding that names nobody, is gone. So a deferred `should` that no open issue owns fits no row of the table, and an orchestrator that reads the table finds no rung for it. No case pins either sentence.

```text
docs/running/the-run.md:45-46:
  the rows below; the cheapest home that fits is the one to take, and a new
  issue is taken only where no open issue owns the ground. A `must` takes rung

docs/running/the-run.md:61:
  | 3 | no open issue owns the ground | a new issue labelled `from-review`, or an `agentory/follow-up.md` row where there is no tracker; the verdict reads `deferred #N` |
```

```aicd
verdict: fixed 4827cb622
answer: The orchestrator made the fix after the round, one counted path, as the record's paste-ready text gave it: the homes take a new issue only where no open issue owns the ground, and rung 3 fits where no open issue owns it. `tests/text/test_review_axes.py::test_a_deferred_should_that_no_open_issue_owns_has_a_rung` pins both; shown red with `agentic red --from 183fdac51 --tests "bin/test tests/text/test_review_axes.py -q -k deferred_should_that_no_open" docs/running/the-run.md`, 1 failed at 183fdac51's text and exit 0 at HEAD. The three nits are fixed in the records, `routing.md`, `frame/plan.md` and `changelog.md`, and the probe case's docstring.
location: `docs/running/the-run.md`, `tests/text/test_review_axes.py`
```

## Confirmations

What matched: the issue's items 1 to 3 and *Done when* 1. A `should` closes `deferred #<N>` by default, and a `should` is fixed only where its fix is small. A `must` keeps its fix pass and its round. The chain stop keeps its facts. Read at `skills/code-review/orchestration.md:303-347` and `:367-412`. `skills/core/SKILL.md`, `lib/chain_stop.py`, `lib/small_change.py` and `skills/code-review/scripts/chain_check.py` are not in the diff (executed `git diff --name-status 952dcb9ba...7be7bda97`).

What matched: *Done when* 2. The probe stands under `docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/`. Run over this repository, it printed the experiment record's figures for this repository (executed, *Probes*).

What matched: what worked before still works. `bin/agentic rules --check` exits 0. The phase 1 search of the old wording prints only the two lines of `frame/keep-1.txt` (executed). The three slices of `tests/behaviour/test_the_inspector_inspects.py` end at the paragraph that now follows the user-flow paragraph (read).

What matched: the seams. The diff's seams are text that the cases of `tests/text` and `tests/behaviour` read, and the mutation runs in `trail/phases/phase-1.md` and `phase-2.md` break them. Each new assertion is a substring check of text the paragraph holds (read). Each removed assertion held a behaviour that a `## Removes` row takes out.

The docstring of `tests/docs/test_2026_12_21_were_the_should_rounds_worth_their_cost_probe.py:3` says the design gives "five scenarios, S1 to S5", and then lists S6.

## Nits

| What differs | Location |
|---|---|
| The **Review** bullet says "with the default of three", and the target removes that default | `agentory/threads/1797829130-a-should-is-deferred-unless-small/routing.md` *Why this way* |
| The reading row says "the route keeps the default of three", and the target removes that default | `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/plan.md` *Judgments of the run* |
| The changelog says the older rows of *Judgments of the run* are ones "which nothing reads", but the settle's dry run prints them (`docs/running/the-run.md` *The run*, the paragraph opening **The orchestrator's judgments of a run**) | `agentory/threads/1797829130-a-should-is-deferred-unless-small/changelog.md` *Changed* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the lint and the typecheck at the target: `unverified` | the whole tree | the orchestrator, by its broad run |
| The probe's Owlery figures: the round ran no Owlery clone | `docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost.md` *What it established* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py <root> <root> --out <scratch>/probe-out` | exit 0; for this repository it printed 63 rounds over 31 work items, 21 of the 32 rounds after a first were `should fix` (66 %), 6 `regression:` lines, none unread |
| `bin/agentic rules --check` | exit 0, "all 233 check lines in 83 rule files hold." |
| `git grep -n -P -e 'run excessive' -e 'one review' -e 'default of three' -e 'three finding rounds' -e 'stop paying' -e 'say why not' -e 'rung 4' -- . ':!agentory/threads' ':!docs/experiments'` | it printed only the two lines of `frame/keep-1.txt` |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` | the notice "a test pins text this operation takes out of `docs/running/the-run.md`: `tests/text/test_review_axes.py:645` holds "a chain of findings joined by `reopens:` or `recurs:` lines", and the `to` does not" at `frame/design.md:118`. It is no finding: that case reads the signals row at `skills/code-review/orchestration.md:365`, which the diff keeps |
