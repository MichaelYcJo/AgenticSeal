# Review round 1: 1797918003-three-pairs-of-policy-sentences-agree

```aicd
target: 1072de6f0 against origin/release/next
```

The round reviewed the branch's own commits from the merge 7bc8b42bc, which are 65abb399e, d58e9cb4d, 24f50b61b and 1072de6f0, and the merge's resolution. The base the target names is the merge's second parent, 06d231f13, so the diff against it holds those commits and the frame's commit 400760f55. This is the work item's first round, so no fact is carried from an earlier record.

## Findings

### 1. The models paragraph states that no definition but the inspector's names a model, a universal about the tree that a later definition change makes false

```aicd
severity: must
kind: unforeseen defect
location: `docs/running/the-agent-set.md:62-63`, `tests/text/test_the_rules_have_one_owner.py:2911`
evidence: executed `git grep -n -F -e "name no model" -e "names no model" -e "sets theirs" -- .`; read `docs/running/the-agent-set.md:56-63`, `agents/crafter.md:1-11`, `agents/framer.md:1-14`, `agents/proofer.md:1-11`
```

Why it matters: the paragraph opening **Each agent's model is stated here** ends with "The other definitions name no model, so the spawn's `model` argument sets theirs." That sentence claims that none of the framer's, the crafter's and the proofer's definitions holds a `model:` field. Contract rule 19 forbids such a universal. A later change that adds a field to `agents/crafter.md` makes the sentence false without editing it. Q2 of `frame/questions.md` names that change as one of its two options. The orchestrator cites this paragraph at each spawn (`skills/implement/orchestration.md`, the paragraph opening **Each spawn runs on the model the agent set states for its agent**), so it is the reader that would act on the stale sentence. `frame/design.md` *Scope* item 8, its fourth bullet, told the build to write the clause ("since their definitions name no model"). This finding is a stage-1 finding on the policy clause, and the frame's coordinate is named here for that reason.

The search printed three statements outside the records: the sentence at `docs/running/the-agent-set.md:63`, the case's fact string at `tests/text/test_the_rules_have_one_owner.py:2911`, and the frame's bullet at `frame/design.md:32`. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it. The frame's bullet states what the build was to write, so the orchestrator corrects it in place. The snippet below covers the other two statements. The new sentence states the rule the harness applies, as `frame/grounding.md` F12 gives it, and not which definitions hold a field.

```markdown
off that phase's row of `frame/plan.md` when it spawns the crafter. The proofer
and the inspector run on Opus. The inspector's model is set by the
`model: opus` field of its definition, `agents/inspector.md`. A spawn's
`model` argument sets the model of an agent whose definition holds no
`model:` field, and overrides a field where one stands.
check: tests/text/test_the_rules_have_one_owner.py
```

```python
        "the spawn's `model` argument sets theirs",  # replace this fact with:
        "A spawn's `model` argument sets the model of an agent whose definition holds no `model:` field",
```

```aicd
verdict: fixed de5a9228d
answer: The paragraph states how a model is set as the rule of the rewritten bullet of `frame/design.md` *Scope* item 8 (ef495c156), not the paste's wording, and names no set of definitions without a field; the case's two fact strings became three, seen red with `agentic red --from ef495c156` on `-k agents_model`; the keep file's changed line follows. After de5a9228d, `git grep -n -F -e "name no model" -e "names no model" -e "sets theirs" -- .` prints only records: `changelog.md:5` and `frame/design.md:34` (the READMEs' parties tables name no model, another fact), `frame/design.md:67` (S5, the orchestrator's two paragraphs name no model, another fact) and this round record, which quotes what the round read. `frame/plan.md`'s row on the definitions' fields and `frame/questions.md` Q2 name the three definitions with no field and stay, as statements of the decision and the question, outside this command's print.
location: `docs/running/the-agent-set.md:56-64`, `tests/text/test_the_rules_have_one_owner.py:2899-2932`, `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/frame/keep-1.txt:2`
```

## Confirmations

What matched: whether the change does what the issue asks, for its three pairs and its models. `skills/core/SKILL.md:65-66` states once what a held byte costs. Each place that `frame/design.md` *Scope* item 2 names cites that paragraph, and the paragraphs the phase record adds cite it too. `docs/running/the-run.md:8` now speaks of the rounds and cites `skills/verify/orchestration.md:248` for where the run ends. `docs/running/the-agent-set.md:56-63` states each agent's model, and the inspector's paragraph at `docs/running/the-agent-set.md:251-260` cites it. Phase 1's first search printed only the lines of `frame/keep-1.txt`, and its second search printed nothing (`## Probes`).

What matched: whether what worked before still works. The heading rename and the check id rename each have a reader that refuses a citation or a mark left behind. Breaking each seam once made that reader fail (`## Probes`, the two breaks). No text outside the records cites the old heading or the old id: the second search printed nothing.

What matched: whether the tests protect the change. The seams the diff touches are the cited heading, which `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads, and the `check:` id, which `bin/agentic rules --check` resolves. Each failed against its break. The four new cases at `tests/text/test_the_rules_have_one_owner.py:2829-2939` read the files in the tree. Each assertion that the build's red run did not reach fails by reading when its sentence returns. One is the README rows' model check at `tests/text/test_the_rules_have_one_owner.py:2916-2924`, which fails on "(subagent, Opus)". The other is the audit paragraph's check at `tests/text/test_the_rules_have_one_owner.py:2914-2915`, which fails on "runs on Opus".

What matched: the merge 7bc8b42bc resolved nothing by hand. `git show --remerge-diff 7bc8b42bc` printed no file.

## Nits

| What differs | Location |
|---|---|
| The fourth row says the core's statement is cited by "the two paragraphs" of *What a spawn costs*. Three paragraphs of that section cite it at the target: the one opening **A spawn's payload is measurable**, the one opening **A section marked for one role**, and the one opening **Every agent prints a search over more than one file** | `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/frame/design.md` *Rule changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the owner's rule gives the crafter's step up to Opus as the models paragraph words it: only where a phase leaves real judgment to the builder, read off that phase's row of `frame/plan.md`. No record of the tree holds the owner's rule, since `frame/grounding.md` F13 says it came from the spawn prompt. The *Phases* row of `templates/records/sdd-plan.md` has no cell that says a phase leaves judgment to the builder | `docs/running/the-agent-set.md:58-60` | the orchestrator |
| The full suite, the repository-wide lint and the typecheck over the target. `gaps.md` labels them `unverified`, and the label is honest: no party ran them | `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/gaps.md` *Not verified* | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/agentic rules --check`, with the `check:` line at `docs/running/the-run.md:9` set back to `run-ends-with-verifying-round` | exit 1: "docs/running/the-run.md:9: The run: no test carries the marker `run-ends-with-verifying-round`"; restored after the run |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist`, with the citation at `skills/implement/fix-pass.md:178` set back to *Orchestrator: the run ends with a verifying round* | 2 failed, 42 passed: `test_every_cited_section_stands_in_its_file` and `test_every_cited_section_stands_in_what_the_archive_holds` named the dangling citation; restored after the run |
| phase 1's first search, as `frame/plan.md` *Phases* gives it, its output compared with `frame/keep-1.txt` | the comparison exited 0: the search printed only the kept lines |
| phase 1's second search, as `frame/plan.md` *Phases* gives it | exit 1: no line matched |
| `git show --remerge-diff 7bc8b42bc` | no file was printed, so the merge resolved no conflict |
| `git grep -n -F -e "name no model" -e "names no model" -e "sets theirs" -- .` | `docs/running/the-agent-set.md:63`, `tests/text/test_the_rules_have_one_owner.py:2911`, and the work item's `frame/design.md:32` |
